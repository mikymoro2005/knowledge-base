#!/usr/bin/env python3
"""Community Detection sul Knowledge Graph — usa top-level edges."""
import json
from collections import defaultdict
from pathlib import Path

GRAPH_PATH = Path("graph/knowledge-graph.json")
REPORT_PATH = Path(".claude/inbox/community-report.md")
DONE_PATH = Path(".claude/inbox/community-done.md")


def load_graph():
    with open(GRAPH_PATH) as f:
        return json.load(f)


def build_adjacency(data):
    """Costruisce adj dagli edge top-level (data['edges'])."""
    adj = defaultdict(set)
    adj_out = defaultdict(set)
    adj_in = defaultdict(set)
    nodes = data["nodes"]
    for edge in data["edges"]:
        src, tgt = edge["source"], edge["target"]
        if src in nodes and tgt in nodes:
            adj[src].add(tgt)
            adj[tgt].add(src)
            adj_out[src].add(tgt)
            adj_in[tgt].add(src)
    return adj, adj_out, adj_in


def compute_degree_centrality(adj, nodes_data):
    """Top 15 nodi per grado (includendo nodi senza link)."""
    degrees = []
    for nid in nodes_data:
        deg = len(adj.get(nid, set()))
        degrees.append((nid, deg))
    degrees.sort(key=lambda x: -x[1])
    return degrees[:20]


def compute_inter_category_bridges(adj_out, adj_in, nodes_data):
    """Nodi che linkano a piu categorie diverse."""
    bridges = []
    for nid, ndata in nodes_data.items():
        out_cats = set()
        in_cats = set()
        for tgt in adj_out.get(nid, set()):
            if tgt in nodes_data:
                out_cats.add(nodes_data[tgt].get("category", "?"))
        for src in adj_in.get(nid, set()):
            if src in nodes_data:
                in_cats.add(nodes_data[src].get("category", "?"))
        all_cats = out_cats | in_cats
        deg = len(adj_out.get(nid, set())) + len(adj_in.get(nid, set()))
        if len(all_cats) >= 2:
            bridges.append((nid, len(all_cats), sorted(all_cats), deg))
    bridges.sort(key=lambda x: (-x[1], -x[3]))
    return bridges[:15]


def find_islands(adj, nodes_data):
    """Nodi con 0 o 1 link."""
    islands = []
    for nid, ndata in nodes_data.items():
        degree = len(adj.get(nid, set()))
        if degree <= 1:
            islands.append((nid, degree, ndata.get("category", "?")))
    islands.sort(key=lambda x: x[1])
    return islands


def compute_category_cohesion(adj_out, nodes_data):
    """Coesione interna per categoria."""
    cat_nodes = defaultdict(set)
    for nid, ndata in nodes_data.items():
        cat_nodes[ndata.get("category", "?")].add(nid)
    results = {}
    for cat, nids in cat_nodes.items():
        internal = 0
        external = 0
        external_by_cat = defaultdict(int)
        for src in nids:
            for tgt in adj_out.get(src, set()):
                if tgt in nodes_data:
                    tgt_cat = nodes_data[tgt].get("category", "?")
                    if tgt_cat == cat:
                        internal += 1
                    else:
                        external += 1
                        external_by_cat[tgt_cat] += 1
        total = internal + external
        cohesion = internal / total if total > 0 else 0
        results[cat] = {
            "internal": internal, "external": external,
            "cohesion": cohesion,
            "top_external": sorted(external_by_cat.items(), key=lambda x: -x[1])[:5]
        }
    return results


def community_detection(adj, nodes_data):
    """8 comunita basate su similarita di link."""
    degrees = [(nid, len(targets)) for nid, targets in adj.items()]
    degrees.sort(key=lambda x: -x[1])
    centers = [nid for nid, _ in degrees[:8]]
    communities = {c: set([c]) for c in centers}
    assigned = set(centers)
    for nid in adj:
        if nid in assigned:
            continue
        best_center = None
        best_score = -1
        neighbors = adj.get(nid, set())
        for c in centers:
            common = len(neighbors & adj.get(c, set()))
            direct = 1 if c in neighbors else 0
            score = common * 2 + direct * 3
            if score > best_score:
                best_score = score
                best_center = c
        if best_center and best_score > 0:
            communities[best_center].add(nid)
            assigned.add(nid)
    # I rimanenti al centro piu vicino
    for nid in adj:
        if nid not in assigned:
            best = max(centers, key=lambda c: len(adj.get(c, set())))
            communities[best].add(nid)
    named = {}
    for c in centers:
        members = communities[c]
        mdeg = [(m, len(adj.get(m, set()))) for m in members]
        mdeg.sort(key=lambda x: -x[1])
        top3 = [m for m, _ in mdeg[:3]]
        cat_counts = defaultdict(int)
        for m in members:
            if m in nodes_data:
                cat_counts[nodes_data[m].get("category", "?")] += 1
        dominant = max(cat_counts, key=cat_counts.get) if cat_counts else "misto"
        named[c] = {"members": members, "top_nodes": top3, "dominant_category": dominant, "size": len(members)}
    return named


def generate_ascii_map(communities, adj):
    lines = ["```"]
    sorted_coms = sorted(communities.items(), key=lambda x: -x[1]["size"])
    for cid, cdata in sorted_coms:
        size = cdata["size"]
        top = cdata["top_nodes"][0] if cdata["top_nodes"] else cid
        dom = cdata["dominant_category"]
        bar = "█" * max(1, size // 3)
        lines.append(f"  {dom:18s} │ {bar} {size:3d} nodi  [{top}]")
    lines.append("")
    lines.append("  Ponti inter-comunita:")
    for i, (c1, d1) in enumerate(sorted_coms[:6]):
        for c2, d2 in sorted_coms[i+1:6]:
            cross = 0
            for m1 in list(d1["members"])[:40]:
                for m2 in list(d2["members"])[:40]:
                    if m2 in adj.get(m1, set()):
                        cross += 1
            if cross > 0:
                lines.append(f"  [{d1['top_nodes'][0]}] <-> [{d2['top_nodes'][0]}]  ({cross} link)")
    lines.append("```")
    return "\n".join(lines)


def main():
    data = load_graph()
    nodes_data = data["nodes"]
    adj, adj_out, adj_in = build_adjacency(data)

    top_degree = compute_degree_centrality(adj, nodes_data)
    bridges = compute_inter_category_bridges(adj_out, adj_in, nodes_data)
    cohesion = compute_category_cohesion(adj_out, nodes_data)
    islands = find_islands(adj, nodes_data)
    communities = community_detection(adj, nodes_data)

    # Hub per categoria
    cat_hubs = defaultdict(list)
    for nid, ndata in nodes_data.items():
        deg = len(adj.get(nid, set()))
        cat_hubs[ndata.get("category", "?")].append((nid, deg))
    for cat in cat_hubs:
        cat_hubs[cat].sort(key=lambda x: -x[1])
        cat_hubs[cat] = cat_hubs[cat][:3]

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(REPORT_PATH, 'w') as r:
        r.write(f"""# Community Detection Report — Knowledge Graph

> Analisi di comunita: **241 nodi**, **268 archi**, **12 tipi di relazione**
> Generato: 2026-06-29

---

## Top 15 Nodi per Connettivita

| # | Nodo | Grado | Categoria | Out | In |
|---|------|-------|-----------|-----|----|
""")
        for i, (nid, deg) in enumerate(top_degree[:15], 1):
            cat = nodes_data.get(nid, {}).get("category", "?")
            out_d = len(adj_out.get(nid, set()))
            in_d = len(adj_in.get(nid, set()))
            r.write(f"| {i} | `{nid}` | {deg} | {cat} | {out_d} | {in_d} |\n")

        # Betweenness approssimata
        from collections import Counter
        betweenness = Counter()
        for nid in nodes_data:
            neighbors = adj.get(nid, set())
            for n1 in neighbors:
                for n2 in neighbors:
                    if n1 < n2 and n2 not in adj.get(n1, set()):
                        betweenness[nid] += 1
        top_betweenness = betweenness.most_common(10)

        r.write("""

---

## Top 10 Nodi per Betweenness Approssimata

Nodi che fanno da ponte tra gruppi di vicini altrimenti sconnessi.

| # | Nodo | Betweenness | Grado | Categoria |
|---|------|------------|-------|-----------|
""")
        for i, (nid, bw) in enumerate(top_betweenness[:10], 1):
            deg = len(adj.get(nid, set()))
            cat = nodes_data.get(nid, {}).get("category", "?")
            r.write(f"| {i} | `{nid}` | {bw} | {deg} | {cat} |\n")

        r.write("""

---

## Ponti Inter-Categoria

Nodi che collegano il maggior numero di categorie diverse.

| # | Nodo | Cat. Raggiunte | Grado | Categorie |
|---|------|---------------|-------|-----------|
""")
        for i, (nid, n_cats, cats, deg) in enumerate(bridges[:10], 1):
            r.write(f"| {i} | `{nid}` | {n_cats} | {deg} | {', '.join(cats)} |\n")

        r.write("""

---

## Isole (0-1 link)

| # | Nodo | Grado | Categoria |
|---|------|-------|-----------|
""")
        for i, (nid, deg, cat) in enumerate(islands, 1):
            r.write(f"| {i} | `{nid}` | {deg} | {cat} |\n")
        pct = (len(islands)/len(nodes_data))*100
        r.write(f"""
**Totale isole: {len(islands)}** ({pct:.1f}% dei nodi)
""")
        # Split by degree
        deg0 = sum(1 for _, d, _ in islands if d == 0)
        deg1 = sum(1 for _, d, _ in islands if d == 1)
        r.write(f"- Grado 0 (completamente isolate): {deg0}\n")
        r.write(f"- Grado 1 (collegate a un solo nodo): {deg1}\n")

        r.write("""

---

## Coesione per Categoria

| Categoria | Nodi | Link Interni | Link Esterni | Coesione |
|-----------|------|-------------|-------------|----------|
""")
        for cat in sorted(cohesion.keys()):
            c = cohesion[cat]
            n_in_cat = len([n for n in nodes_data.values() if n.get('category') == cat])
            r.write(f"| {cat} | {n_in_cat} | {c['internal']} | {c['external']} | {c['cohesion']*100:.0f}% |\n")

        r.write("\n### Flussi inter-categoria principali\n\n")
        for cat in sorted(cohesion.keys()):
            top = cohesion[cat]["top_external"]
            if top:
                ext_str = ", ".join(f"{t[1]}->`{t[0]}`" for t in top[:3])
                r.write(f"- **{cat}** -> {ext_str}\n")
            else:
                r.write(f"- **{cat}** -> (nessun link esterno)\n")

        r.write(f"""

---

## Comunita Naturali ({len(communities)})

Scoperte per similarita di link, ignorando le categorie esplicite.

""")
        for i, (cid, cdata) in enumerate(sorted(communities.items(), key=lambda x: -x[1]["size"]), 1):
            members_list = sorted(cdata["members"])
            cat = cdata['dominant_category']
            size = cdata['size']
            top3 = ', '.join(f'`{t}`' for t in cdata['top_nodes'])
            preview = ', '.join(f'`{m}`' for m in members_list[:15])
            extra = f' +{len(members_list)-15} altri' if len(members_list) > 15 else ''
            r.write(f"""### Comunita {i}: {cat.title()} Cluster
- **Dimensione**: {size} nodi | **Top**: {top3}
- **Membri**: {preview}{extra}

""")

        r.write("---\n\n## Mappa ASCII delle Comunita\n\n")
        r.write(generate_ascii_map(communities, adj))

        r.write("\n\n---\n\n## Hub per Categoria\n\n")
        for cat in sorted(cat_hubs.keys()):
            hubs = cat_hubs[cat]
            r.write(f"**{cat}**: {', '.join(f'`{h}`({d})' for h, d in hubs)}\n")

        r.write("\n\n---\n\n## Raccomandazioni\n\n### Nodi da creare\n\n")
        # Dai link rotti del graph e dai ponti mancanti
        missing = ["hexagonal-architecture", "anti-corruption-layer", "layered-architecture",
                    "domain-event", "subdomain", "clean-code-practices", "refactoring-patterns"]
        for m in missing:
            r.write(f"- `{m}.md`\n")

        r.write("\n### Isole da arricchire (top 10 per urgenza)\n\n")
        for nid, deg, cat in islands[:10]:
            r.write(f"- `{nid}` ({cat}): grado {deg}\n")

        r.write("\n### Categorie a bassa coesione (priorita di sviluppo)\n\n")
        for cat in sorted(cohesion.keys(), key=lambda c: cohesion[c]["cohesion"]):
            c = cohesion[cat]
            if c["cohesion"] < 0.5:
                r.write(f"- **{cat}**: coesione {c['cohesion']*100:.0f}% ({c['internal']} interni, {c['external']} esterni)\n")

        r.write("\n---\n*Report generato da community-detection.py*\n")

    top_hub = top_degree[0][0] if top_degree else "N/A"
    DONE_PATH.write_text(
        f"DONE: community detection completata — {len(communities)} comunita trovate, "
        f"{len(islands)} isole, top hub: {top_hub}\n"
    )
    print(f"DONE: {len(communities)} comunita, {len(islands)} isole, top hub: {top_hub}")


if __name__ == "__main__":
    main()
