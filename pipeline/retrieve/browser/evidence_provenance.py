"""Common cited paths for field evidence and followed references."""


def hop(relationship, subject, source, via=None):
    step = {"relationship": relationship, "subject": subject, "source": source}
    if via:
        step["via"] = via
    return step


def proof(scope, subject, why, path, alternatives=()):
    # Ambiguity and alternative supporting paths are separate. A single
    # declaration can reach the same passage through several legitimate routes.
    assert path and path[0]["relationship"] == "selected declaration"
    value = {"scope": scope, "subject": subject, "why_included": why, "path": path}
    if alternatives:
        value["alternative_paths"] = list(alternatives)
    return value


def branch_sources(item):
    return (step["source"] for step in item["steps"])


class CitationOrigins:
    def __init__(self, items, sources, locations):
        self.origins = {}
        self.sources = sources
        self.locations = locations
        for item in items:
            if item["scope"] == "possible":
                continue
            anchor = item.get("matched_step", item.get("source"))
            for source in item.get("steps", ()):
                loc = source["source"]
                self.add(loc, item, loc == anchor)
            if anchor:
                self.add(anchor, item, True)

    def add(self, source, item, exact):
        span = self.sources[source]
        priority = (not exact, item["scope"] != "selected_field", len(item["path"]))
        for line in self.locations.get(span["clause_id"], ()):
            if not span["start_line"] <= line <= span["end_line"]:
                continue
            key = span["clause_id"], line
            self.origins.setdefault(key, []).append((priority, item))

    def paths(self, clause_id, line):
        candidates = sorted(self.origins.get((clause_id, line), ()), key=lambda row: row[0])
        found = []
        for _, item in candidates:
            for path in [item["path"], *item.get("alternative_paths", ())]:
                if path not in found:
                    found.append(path)
                    yield path, item

