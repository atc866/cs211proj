"""Deterministic joins to supplied reference JSON. No LLM or network calls."""
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import unicodedata


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def normalize(value):
    value = unicodedata.normalize('NFKC', value)
    value = ''.join('-' if unicodedata.category(c) == 'Pd' else c for c in value)
    value = value.translate(str.maketrans({'’': "'", '‘': "'", '“': '"', '”': '"'}))
    return ' '.join(value.lower().split())


def spec_number(value):
    match = re.search(r'(\d{2,3})\.(\d{3})', value or '')
    if not match:
        return ''
    return f'{int(match[1]) % 100:02d}.{match[2]}'


def version_number(value):
    match = re.search(r'V?(\d+\.\d+\.\d+)', value or '', re.I)
    return match[1] if match else ''


def json_evidence(path, pointer, text):
    return {'evidence_id': 'J-' + fingerprint([str(path), pointer, text])[:16],
            'kind': 'json_definition', 'file': str(path), 'json_pointer': pointer, 'text': text}


class ReferenceFiles:
    def __init__(self, directory):
        directory = Path(directory).resolve()
        files, self.sources = {}, {}
        for name in ('ie.json', 'definition.json', 'index.json'):
            path = directory / name
            raw = path.read_bytes()
            files[name] = json.loads(raw.decode('utf-8-sig'))
            self.sources[name] = {'file': str(path), 'sha256': hashlib.sha256(raw).hexdigest()}
        self.ie = {r['id']: r for r in files['ie.json']['entries']}
        self.defs = {r['id']: r for r in files['definition.json']['entries']}
        self.ie_positions = {r['id']: i for i, r in enumerate(files['ie.json']['entries'])}
        self.def_positions = {r['id']: i for i, r in enumerate(files['definition.json']['entries'])}
        self.index = defaultdict(set)
        for key, ids in files['index.json']['index'].items():
            self.index[normalize(key)].update(ids)
        self.ie_names = defaultdict(list)
        for row in self.ie.values():
            self.ie_names[row['name']].append(row['id'])

    def lookup(self, name):
        ids = self.index.get(normalize(name), set())
        # The supplied index is preferred; exact-name fallback is explicitly recorded.
        field_ids = sorted(i for i in ids if i in self.ie and self.ie[i]['name'] == name)
        fallback = not field_ids and bool(self.ie_names.get(name))
        return field_ids or sorted(self.ie_names.get(name, [])), fallback

    def path(self, name):
        return self.sources[name]['file']


def datatype_compatible(row, entry):
    generic = {'ENUMERATED': ('enumeratedType',), 'SEQUENCE': ('sequenceType', 'sequenceOfType'),
               'CHOICE': ('choiceType',), 'INTEGER': ('integerType',), 'BOOLEAN': ('booleanType',),
               'NULL': ('nullType',), 'BIT': ('bitStringType',), 'OCTET': ('octetStringType',)}
    requested = row['datatype']
    actual = entry.get('datatype', '')
    if requested == 'SEQUENCE' and actual.startswith('SEQUENCE OF '):
        member = actual[len('SEQUENCE OF '):].strip()
        declarations = '\n'.join(e['text'] for e in row.get('evidence', [])
                                 if e['kind'] in ('declaration', 'field_index'))
        if re.search(r'\bOF\s+' + re.escape(member) + r'(?![\w-])', declarations):
            return True
    if actual == requested or actual in generic.get(requested, ()):
        return True
    return any(r.get('name') == requested for r in entry.get('type_refs', []))


def parent_matches(row, entry, refs, spec, version):
    wanted = [row['structure']] + row['field_path'].split('.')
    paths = [p for p in entry.get('ancestor_paths', []) if p[-len(wanted):] == wanted]
    if paths:
        return paths, 'exact structure and nested field path'
    # Ancestor paths may omit assignment/type names. Direct parent IDs provide
    # independent evidence for non-inline fields; do not infer missing nested paths.
    if '.' not in row['field_path']:
        parents = [refs.ie[i] for i in entry.get('parents', []) if i in refs.ie]
        parents = [p for p in parents if p['name'] == row['structure']
                   and spec_number(p.get('source', {}).get('spec')) == spec
                   and version_number(p.get('source', {}).get('version', '')) in ('', version)]
        if parents:
            return [[row['structure'], row['field']]], 'exact direct parent ID'
    return [], ''


def count_occurrences(entry):
    return max(entry.get('occurrence_count', 1), entry.get('occurrences', 1))


def find_field(row, refs):
    ids, fallback = refs.lookup(row['field'])
    spec, version = spec_number(row['specification']), version_number(row['specification'])
    matches, rejected = [], []
    for ident in ids:
        item = refs.ie[ident]
        source = item.get('source', {})
        item_spec, item_ver = spec_number(source.get('spec')), version_number(source.get('version', ''))
        reason = ''
        if not spec or item_spec != spec:
            reason = 'different or unknown specification'
        elif item_ver and version and item_ver != version:
            reason = 'different specification version'
        elif item.get('roles') and 'field' not in item['roles']:
            reason = 'record is a type/assignment, not a field'
        paths, basis = parent_matches(row, item, refs, spec, version) if not reason else ([], '')
        if not reason and not paths:
            reason = 'containing structure / nested path not verified'
        if not reason and not datatype_compatible(row, item):
            reason = 'datatype does not match declaration'
        if reason:
            rejected.append({'id': ident, 'spec': source.get('spec', ''),
                             'version': source.get('version', ''), 'reason': reason})
        else:
            matches.append({'id': ident, 'basis': basis, 'matching_paths': paths,
                            'version_status': 'verified' if item_ver and version else 'not recorded in JSON'})
    status = ('matched' if len(matches) == 1 else 'ambiguous' if len(matches) > 1 else
              'not found' if not ids else 'needs context check')
    result = {'status': status, 'lookup_name': row['field'], 'lookup_source': 'exact-name fallback' if fallback else 'index.json',
              'matched_records': matches, 'rejected_records': rejected,
              'description': '', 'description_status': 'not available', 'relationships': {},
              'notes': [], 'glossary': [], 'glossary_omitted': 0}
    if len(matches) != 1:
        result['notes'].append('No single reliable field match; no JSON description was attached.')
        return result
    match = matches[0]
    item = refs.ie[match['id']]
    merged = count_occurrences(item) > 1
    source = item.get('source', {})
    result['notes'].append('Match uses specification, structure/path and datatype, not the name alone.')
    if match['version_status'] != 'verified':
        result['notes'].append('JSON omits the field version; verify against the inventory version.')
    if item.get('ancestor_paths_truncated'):
        result['notes'].append('The JSON reports truncated ancestor paths.')
    if merged:
        result['notes'].append('This JSON record merges multiple occurrences; its description and relationships may belong to other occurrences.')
    # Preserve all relationships for inspection, but label their scope honestly.
    def links(key):
        return [{'id': ident, 'name': refs.ie.get(ident, {}).get('name', '?')}
                for ident in item.get(key, [])]
    result['relationships'] = {'scope': 'aggregated across occurrences' if merged else 'matched field record',
        'parents': links('parents'), 'children': links('children'),
        'type_references': item.get('type_refs', []), 'matching_paths': match['matching_paths'],
        'source': source, 'record_pointer': f"/entries/{refs.ie_positions[item['id']]}"}
    text = item.get('definition')
    if text:
        method = source.get('definition_method', '')
        if merged or item.get('definition_candidates') or method != 'field_description_table':
            result['description_status'] = 'needs description scope check'
            result['possible_description'] = text
            result['notes'].append('Possible description retained for inspection, excluded from classification evidence.')
        elif match['version_status'] != 'verified':
            result['description_status'] = 'needs description version check'
            result['possible_description'] = text
        else:
            result['description'], result['description_status'] = text, 'source-scoped description'
            ev = json_evidence(refs.path('ie.json'), f"/entries/{refs.ie_positions[item['id']]}/definition", text)
            row['evidence'].append(ev)
            result['description_evidence_id'] = ev['evidence_id']
    return result


def glossary_for(row, refs):
    info = row['json_enrichment']
    # Search exact row names and case-sensitive acronyms occurring in local evidence.
    # Do not search an entire source-entry chapter and attach hundreds of terms.
    texts = [info.get('description', ''), row['inventory_group']]
    for ev in row['evidence']:
        if ev['kind'] == 'entry_context':
            continue
        texts.append(ev['text'])
    text = '\n'.join(texts)
    terms = {row['field'], row['structure'], row['datatype']}
    terms.update(re.findall(r'\b[A-Z][A-Z0-9-]{1,}(?:s)?\b', text))
    results = []
    for term in sorted(terms):
        ids = refs.index.get(normalize(term), set())
        # Standard plural acronym spelling, e.g. SRBs -> SRB.
        if term.endswith('s') and term[:-1].isupper():
            ids = ids | refs.index.get(normalize(term[:-1]), set())
        ids = sorted(i for i in ids if i in refs.defs)
        if not ids:
            continue
        options = []
        for ident in ids:
            entry = refs.defs[ident]
            options.append({'id': ident, 'name': entry['name'], 'abbreviations': entry.get('abbr', []),
                'definitions': entry.get('definitions', []), 'file': refs.path('definition.json'),
                'json_pointer': f'/entries/{refs.def_positions[ident]}'})
        results.append({'term': term, 'status': 'multiple glossary matches' if len(ids)>1 else 'glossary lookup',
                        'options': options})
    # Definitions keep their original spec/version; they are explanations, not
    # normative field evidence and do not make an ambiguous field match reliable.
    info['glossary'] = results[:12]
    info['glossary_omitted'] = max(0, len(results)-12)


def suggest_groups(rows):
    buckets = defaultdict(list)
    for row in rows:
        buckets[('same structure', row['structure'])].append(row)
        if row['source_entry']:
            buckets[('same source entry (broad)', row['source_entry'])].append(row)
        # Built-ins such as INTEGER/CHOICE are too broad to be meaningful groups.
        if row['datatype'][:1].isupper() and not row['datatype'].isupper():
            buckets[('same declared named type', row['datatype'])].append(row)
    groups = []
    for (basis, value), members in sorted(buckets.items()):
        if len(members) < 2:
            continue
        ident = 'GROUP-' + fingerprint([basis, value])[:12]
        groups.append({'group_id': ident, 'label': value, 'basis': basis,
            'status': 'suggested; not semantically reviewed', 'member_count': len(members),
            'candidate_ids': [r['candidate_id'] for r in members]})
        for row in members:
            row['suggested_groups'].append({'group_id': ident, 'label': value, 'basis': basis})
    return groups


def readable_glossary(terms):
    parts = []
    for term in terms:
        options = []
        for item in term['options']:
            lines = [f"{term['term']} → {item['name']} [{item['id']}] ({term['status']})"]
            if not item['definitions']:
                lines.append('No definition text recorded; name/abbreviation only.')
            for definition in item['definitions']:
                source = definition.get('source', {})
                lines.append(str(definition.get('definition') or 'No definition text recorded.'))
                lines.append('Source: ' + ' / '.join(str(source.get(k, '')) for k in ('spec', 'version', 'clause')))
            lines.append(item['file'] + '#' + item['json_pointer'])
            options.append('\n'.join(lines))
        parts.extend(options)
    return '\n\n'.join(parts)


def enrich(data, directory):
    refs = ReferenceFiles(directory)
    for row in data['candidates']:
        # Re-enrichment is idempotent; do not duplicate old JSON evidence.
        row['evidence'] = [e for e in row['evidence'] if e['kind'] != 'json_definition']
        row['json_enrichment'] = find_field(row, refs)
        row['suggested_groups'] = []
        glossary_for(row, refs)
    groups = suggest_groups(data['candidates'])
    data['suggested_groups'] = groups
    statuses = Counter(r['json_enrichment']['status'] for r in data['candidates'])
    descriptions = Counter(r['json_enrichment']['description_status'] for r in data['candidates'])
    data['json_enrichment_report'] = {'sources': refs.sources, 'match_counts': dict(statuses),
        'description_counts': dict(descriptions), 'suggested_group_count': len(groups),
        'fields_with_glossary_terms': sum(bool(r['json_enrichment']['glossary']) for r in data['candidates']),
        'limits': ['Names alone never establish a field match.',
                   'Missing field versions are flagged; descriptions without a verified version are not promoted.',
                   'Merged/unscoped/ambiguous descriptions are excluded from classification evidence.',
                   'Glossary definitions retain their own sources and do not establish field behavior.',
                   'Groups are structural suggestions, not reviewed functional/procedural comparisons.']}
    data['review_source_hash'] = fingerprint([data['source_sha256'], refs.sources])
    return data
