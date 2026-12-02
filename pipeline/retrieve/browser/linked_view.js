// Embedded by build_tree.py so the viewer can run from a local file.
const graph = model.graph;
const neighborhood = document.getElementById("neighborhood");
const categories = ["Definition", "Applicability", "Usage", "Nearby rule", "Declaration", "Lead"];
const packRoles = new Map([
  ["field mention", "Usage"], ["qualified field mention", "Usage"],
]);
const graphNodeLimit = 350;
let searchDepth = 2;

function nodeLabel(id) {
  return graph.nodes[id].label;
}

function routeButton(id, label, candidate) {
  const button = element("button", label, "route-button");
  button.type = "button";
  button.addEventListener("click", () => {
    const [linkedCandidate] = graph.nodes[id].candidates;
    if (linkedCandidate) selectField(linkedCandidate, undefined, id);
    else showNeighborhood(candidate, [id]);
    neighborhood.querySelector("h3")?.focus({preventScroll: true});
  });
  return button;
}

function evidenceFor(node) {
  const text = [...node.text];
  for (const candidate of node.candidates) {
    const original = model.candidates[candidate].evidence;
    const parents = new Map();
    for (const [id, annotation] of original) {
      const [role, basis] = model.annotations[annotation];
      if (role !== "enclosing procedure step") continue;
      const match = basis.match(/for line (\d+)$/);
      if (!match) continue;
      const key = model.passages[id][0] + ":" + match[1];
      if (!parents.has(key)) parents.set(key, []);
      parents.get(key).push(id);
    }
    for (const [id, annotation] of original) {
      const [role, basis] = model.annotations[annotation];
      if (!packRoles.has(role)) continue;
      const [clause, line] = model.passages[id];
      text.push([id, packRoles.get(role), basis, "Week 6 field match", parents.get(clause + ":" + line) || []]);
    }
  }
  return text;
}

function searchNeighborhood(roots, depth) {
  const queues = Array.from({length: depth + 1}, () => []);
  queues[0] = roots.map(id => ({id, depth: 0, route: [], origin: id}));
  const distances = new Map(roots.map(id => [id, 0]));
  const visited = new Set();
  const hits = [];
  let moreDepth = false;
  let moreNodes = false;
  for (const queue of queues) {
    for (const current of queue) {
      if (visited.has(current.id) || distances.get(current.id) < current.depth) continue;
      if (visited.size >= graphNodeLimit) {
        moreNodes = true;
        break;
      }
      visited.add(current.id);
      const node = graph.nodes[current.id];
      for (const item of evidenceFor(node)) hits.push({...current, item});
      for (const edge of node.edges) {
        if (!edge.target || visited.has(edge.target)) continue;
        const target = graph.nodes[edge.target];
        const distance = current.depth + (target.kind !== "type" || edge.relation === "explicit IE reference" ? 1 : 0);
        if (distance >= (distances.get(edge.target) ?? Infinity)) continue;
        if (distance > depth) {
          moreDepth = true;
          continue;
        }
        distances.set(edge.target, distance);
        queues[distance].push({id: edge.target, origin: current.origin, depth: distance, route: [...current.route, edge]});
      }
    }
  }
  return {hits, visited: visited.size, moreDepth, moreNodes};
}

function passageCoverage(candidate) {
  const byClause = new Map();
  for (const [id] of model.candidates[candidate].evidence) {
    const [clause, start, end] = model.passages[id];
    if (!byClause.has(clause)) byClause.set(clause, []);
    byClause.get(clause).push([start, end]);
  }
  return id => {
    const [clause, start, end] = model.passages[id];
    return (byClause.get(clause) || []).some(([a, b]) => a <= start && b >= end);
  };
}

function orderedHits(hits, inOriginal) {
  const variants = new Map();
  for (const hit of hits) {
    const [id, category] = hit.item;
    if (!variants.has(id)) variants.set(id, []);
    variants.get(id).push({...hit, original: inOriginal(id), category});
  }
  function rank(hit) {
    return [
      hit.category === "Lead" ? 1 : 0,
      hit.route.length ? 1 : 0,
      categories.indexOf(hit.category),
      hit.depth,
      hit.item[4].length ? 0 : 1,
    ];
  }
  function compare(a, b) {
    const right = rank(b);
    const difference = rank(a).map((value, index) => value - right[index]).find(Boolean);
    return difference || a.item[0] - b.item[0];
  }
  const results = [];
  for (const items of variants.values()) {
    items.sort(compare);
    const preferred = items[0];
    preferred.item = [...preferred.item.slice(0, 4),
      [...new Set(items.filter(hit => hit.id === preferred.id).flatMap(hit => hit.item[4]))]];
    results.push(preferred);
  }
  return results.sort(compare);
}

function showRoute(parent, hit, candidate) {
  const route = element("ol", undefined, "evidence-route");
  route.append(element("li", nodeLabel(hit.origin)));
  for (const edge of hit.route) {
    const step = element("li");
    step.append(element("span", edge.relation + " → "));
    step.append(routeButton(edge.target, nodeLabel(edge.target), candidate));
    fold("Source for this link", step, body => {
      const quote = passage(edge.citation);
      body.append(element("p", quote.citation, "muted"), element("pre", quote.text));
    });
    route.append(step);
  }
  parent.append(route);
}

function showHit(parent, hit, candidate) {
  const [id, category, basis, zone, conditions] = hit.item;
  const excerpt = passage(id);
  const card = element("article", undefined, "search-hit");
  card.dataset.passage = id;
  card.dataset.fieldNode = hit.id;
  card.append(element("strong", category + " · " + zone),
    element("p", hit.original ? "In this candidate’s Week 6 pack" : "New to this candidate’s Week 6 pack",
      hit.original ? "muted" : "new-passage"),
    element("p", hit.route.length ? "Context reached through " + nodeLabel(hit.id) : "Matched at " + nodeLabel(hit.id)),
    element("p", basis, "muted"),
    element("p", excerpt.citation, "muted"),
    element("pre", excerpt.text));
  if (hit.route.length) fold("How this passage was reached", card, body => showRoute(body, hit, candidate));
  if (zone === "Around this field") {
    const siblings = graph.nodes[hit.id].edges.filter(edge =>
      edge.target && edge.relation === "shared text" && edge.citation === id);
    for (const edge of siblings) {
      const link = element("p");
      link.append(element("span", "Same-level field named by this rule · "),
        routeButton(edge.target, nodeLabel(edge.target), candidate));
      card.append(link);
    }
  }
  for (const condition of conditions) {
    const context = passage(condition);
    fold("Enclosing procedure step · " + context.citation, card, body => {
      body.append(element("pre", context.text));
    });
  }
  fullClause(card, excerpt.clauseId, "Full extracted clause");
  parent.append(card);
}

function showHitGroup(parent, label, hits, candidate, previewCount) {
  const section = element("section");
  section.append(element("h4", label + " (" + hits.length + ")"));
  const preview = [];
  if (previewCount) {
    for (const category of categories) {
      const match = hits.find(hit => hit.category === category);
      if (match && preview.length < previewCount) preview.push(match);
    }
    for (const hit of hits) {
      if (preview.length === previewCount) break;
      if (!preview.includes(hit)) preview.push(hit);
    }
  }
  for (const hit of preview) showHit(section, hit, candidate);
  const remaining = hits.filter(hit => !preview.includes(hit));
  if (remaining.length) {
    fold("Show " + remaining.length + " more", section, body => {
      for (const hit of remaining) showHit(body, hit, candidate);
    });
  }
  parent.append(section);
}

function showEdges(container, id, path, candidate) {
  for (const edge of graph.nodes[id].edges) {
    const target = graph.nodes[edge.target];
    const cycle = path.includes(edge.target);
    let status = "";
    if (!target) status = edge.alternatives.length ? " · ambiguous" : " · unresolved";
    if (cycle) status = " · already on this branch";
    fold(edge.relation + " · " + edge.label + status, container, body => {
      const source = passage(edge.citation);
      body.append(element("p", source.citation, "muted"), element("pre", source.text));
      if (target) {
        body.append(routeButton(edge.target, "Search from " + target.label, candidate));
        const declaration = passage(target.declaration);
        if (target.kind === "clause") fullClause(body, declaration.clauseId, "Open referenced clause");
        else fold("Show declaration · " + declaration.citation, body,
          content => content.append(element("pre", declaration.text)));
        if (!cycle && target.edges.length) {
          fold("Expand " + target.edges.length + " relationships", body,
            next => showEdges(next, edge.target, [...path, edge.target], candidate));
        }
      } else {
        for (const alternative of edge.alternatives) {
          const declaration = passage(graph.nodes[alternative].declaration);
          body.append(element("p", nodeLabel(alternative) + " · " + declaration.citation));
        }
      }
    });
  }
}

function showNeighborhood(candidate, roots) {
  neighborhood.replaceChildren();
  const heading = element("h3", "Find evidence through the tree");
  heading.tabIndex = -1;
  neighborhood.append(heading);
  if (!roots.length) {
    neighborhood.append(element("p", "This field has no verified declaration path. See the original pack for search leads."));
    return;
  }

  const controls = element("div", undefined, "search-controls");
  const label = element("label", "Field search depth");
  label.htmlFor = "field-depth";
  const select = element("select");
  select.id = "field-depth";
  for (let depth = 0; depth <= 6; depth++) select.append(new Option(String(depth), String(depth)));
  select.value = searchDepth;
  select.addEventListener("change", () => {
    searchDepth = Number(select.value);
    resultsPanel.replaceChildren();
    showSearchResults(resultsPanel, roots, candidate);
  });
  controls.append(label, select);
  neighborhood.append(controls, element("p", "Starting at " + roots.map(nodeLabel).join(" or "), "muted"));
  neighborhood.append(element("p", "Depth counts steps to other fields or cited clauses. Named types open the way to their members.", "muted"));
  if (roots.some(id => graph.nodes[id].edges.length)) {
    fold("Explore connected fields and definitions", neighborhood, body => {
      for (const id of roots) {
        if (roots.length > 1) body.append(element("h4", nodeLabel(id)));
        showEdges(body, id, [id], candidate);
      }
    });
  }
  const resultsPanel = element("div");
  resultsPanel.setAttribute("aria-label", "Evidence search results");
  neighborhood.append(resultsPanel);
  showSearchResults(resultsPanel, roots, candidate);
}

function showSearchResults(container, roots, candidate) {
  const result = searchNeighborhood(roots, searchDepth);
  const hits = orderedHits(result.hits, passageCoverage(candidate));
  const scoped = hits.filter(hit => hit.category !== "Lead");
  const newLinked = scoped.filter(hit => hit.route.length && !hit.original && hit.category !== "Declaration");
  const direct = scoped.filter(hit => !hit.route.length);
  const remainder = scoped.filter(hit => hit.route.length && (hit.original || hit.category === "Declaration"));
  const leads = hits.filter(hit => hit.category === "Lead");
  const note = result.moreNodes ? " · reached the " + graphNodeLimit + "-node search limit" :
    result.moreDepth ? " · more branches at greater depth" : "";
  container.append(element("p", result.visited + " source nodes searched" + note, "muted"));
  if (newLinked.length) showHitGroup(container, "New evidence through links", newLinked, candidate, 3);
  if (direct.length) showHitGroup(container, "On or around the starting field", direct, candidate, 4);
  if (remainder.length) showHitGroup(container, "Other evidence along the branch", remainder, candidate, 0);
  if (leads.length) showHitGroup(container, "Search leads to verify", leads, candidate, 0);
  if (!scoped.some(hit => !hit.route.length && ["Definition", "Applicability", "Usage"].includes(hit.category))) {
    container.append(element("p", "The retrieved text leaves the starting field’s direct role unresolved.", "muted"));
  }
}

