#!/usr/bin/env python3
"""
Builds site/graph-data.json (for the interactive GitHub Pages Graph & Mindmap)
and updates the static Mermaid graph in README.md from notes/*.md frontmatter.

Uses only the Python 3 standard library so it runs anywhere with zero setup.
"""

from __future__ import annotations

import datetime as dt
import json
import pathlib
import re
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parent.parent
NOTES_DIR = ROOT / "notes"
SITE_DIR = ROOT / "site"
README_PATH = ROOT / "README.md"
REPO_BLOB_BASE = "https://github.com/InMatrix/human-factors-ai-formal-methods/blob/main"

THEMES = [
    {
        "id": "specification-bottleneck",
        "label": "1. Specification Bottleneck & Redundancy",
        "short": "Spec Bottleneck",
        "color": "#2563eb",
        "bg": "#eff6ff",
        "file": "themes/01-specification-bottleneck.md",
    },
    {
        "id": "judgment-and-overreliance",
        "label": "2. Human Judgment, Bias & Overconfidence",
        "short": "Judgment & Bias",
        "color": "#dc2626",
        "bg": "#fef2f2",
        "file": "themes/02-judgment-and-overreliance.md",
    },
    {
        "id": "hitl-spec-elucidation",
        "label": "3. HITL Spec Elucidation & Interaction",
        "short": "HITL Elucidation",
        "color": "#059669",
        "bg": "#ecfdf5",
        "file": "themes/03-hitl-spec-elucidation.md",
    },
    {
        "id": "cognitive-foundations",
        "label": "4. Cognitive Foundations & Misconceptions",
        "short": "Cognitive Foundations",
        "color": "#7c3aed",
        "bg": "#f5f3ff",
        "file": "themes/04-cognitive-foundations.md",
    },
    {
        "id": "workflows-and-adoption",
        "label": "5. Verification Workflows & Adoption",
        "short": "Workflows & Adoption",
        "color": "#d97706",
        "bg": "#fffbeb",
        "file": "themes/05-workflows-and-adoption.md",
    },
]
THEME_BY_ID = {t["id"]: t for t in THEMES}


def _parse_scalar(val: str) -> Any:
    val = val.strip()
    if not val:
        return ""
    if (val.startswith('"') and val.endswith('"')) or (
        val.startswith("'") and val.endswith("'")
    ):
        return val[1:-1]
    if val.lower() == "true":
        return True
    if val.lower() == "false":
        return False
    if val.startswith("[") and val.endswith("]"):
        inner = val[1:-1].strip()
        if not inner:
            return []
        return [_parse_scalar(item) for item in inner.split(",")]
    if re.fullmatch(r"-?\d+", val):
        return int(val)
    return val


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    """Parse lightweight YAML frontmatter without external dependencies."""
    if not text.startswith("---"):
        return {}, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text
    raw_yaml, body = parts[1], parts[2].lstrip("\n")

    data: dict[str, Any] = {}
    current_key: str | None = None
    current_dict_item: dict[str, Any] | None = None

    for raw_line in raw_yaml.splitlines():
        line = raw_line.rstrip()
        if not line.strip() or line.strip().startswith("#"):
            continue

        # Nested key inside list-of-dicts item (e.g. "    type: stress-tests")
        if current_dict_item is not None and re.match(r"^\s{4,}\w+:", line):
            k, _, v = line.strip().partition(":")
            current_dict_item[k.strip()] = _parse_scalar(v)
            continue

        # List item under current_key
        if re.match(r"^\s+-\s+", line) and current_key is not None:
            item_str = re.sub(r"^\s+-\s+", "", line)
            if ":" in item_str and not item_str.startswith(("http://", "https://")):
                k, _, v = item_str.partition(":")
                current_dict_item = {k.strip(): _parse_scalar(v)}
                data.setdefault(current_key, []).append(current_dict_item)
            else:
                current_dict_item = None
                data.setdefault(current_key, []).append(_parse_scalar(item_str))
            continue

        # Top-level key: value
        current_dict_item = None
        if ":" in line:
            k, _, v = line.partition(":")
            key = k.strip()
            val_str = v.strip()
            if val_str == "":
                data[key] = []
                current_key = key
            else:
                data[key] = _parse_scalar(val_str)
                current_key = None

    return data, body


def extract_reading_guide(body: str) -> dict[str, Any]:
    """Extract Why, Questions, and Skim/Read guidance from the Reading Guide section."""
    guide: dict[str, Any] = {"why": "", "questions": [], "focus": ""}
    match = re.search(
        r"##\s+Reading Guide.*?\n(.*?)(?:\n##\s+|\Z)", body, flags=re.DOTALL
    )
    if not match:
        return guide
    section = match.group(1)

    why_m = re.search(r"\*\*Why this is in the core list:\*\*\s*(.+)", section)
    if why_m:
        guide["why"] = why_m.group(1).strip()

    focus_m = re.search(r"\*\*What to skim vs\. read closely:\*\*\s*(.+)", section)
    if focus_m:
        guide["focus"] = focus_m.group(1).strip()

    questions = re.findall(r"^\s*\d+\.\s+(.+)$", section, flags=re.MULTILINE)
    guide["questions"] = [q.strip() for q in questions]
    return guide


def build_mindmap_markdown(nodes: list[dict[str, Any]]) -> str:
    """Build Markmap-compatible hierarchical Markdown grouped by theme."""
    lines = ["# Human Factors in AI-Assisted Formal Methods", ""]
    status_icon = {"read": "✅", "reading": "📖", "to-read": "🔖"}

    for theme in THEMES:
        lines.append(f"## {theme['label']}")
        theme_nodes = [
            n for n in nodes if n["primary_theme"] == theme["id"]
        ]
        theme_nodes.sort(key=lambda n: (not n["starting_point"], -n["year"], n["id"]))
        for n in theme_nodes:
            star = "⭐ " if n["starting_point"] else ""
            icon = status_icon.get(n["status"], "🔖")
            url = n["paper_url"] or n["note_github_url"]
            lines.append(f"### {icon} {star}[{n['short_title']}]({url})")
            if n["reading_guide"]["why"]:
                why_clean = re.sub(r"\[([^\]]+)\]\([^\)]+\)", r"\1", n["reading_guide"]["why"])
                lines.append(f"- {why_clean}")
            if n["concepts"]:
                tags = " · ".join(f"`{c}`" for c in n["concepts"][:4])
                lines.append(f"- Concepts: {tags}")
            if n["talk_url"]:
                lines.append(f"- [🎥 Recorded Talk / Media]({n['talk_url']})")
        lines.append("")

    return "\n".join(lines).strip() + "\n"


# ---------------------------------------------------------------------------
# Relation consolidation
#
# Notes declare relations from their own point of view, so the same link is
# often written twice (A "builds-on" B in A's note, B "motivates" A in B's
# note) or with inverse verbs ("stress-tests" / "stress-tested-by"). Rendering
# every declaration produced ~47 overlapping edges for 15 papers. We collapse
# them into ONE canonical edge per paper pair, grouped into a small set of
# categories, while keeping every original declaration for the detail panel.
# ---------------------------------------------------------------------------

# relation type -> (category, forward?)  forward=True means source -> target
# already reads in the canonical direction; False means it must be flipped.
# None means the relation is symmetric (undirected).
RELATION_CANON: dict[str, tuple[str, bool | None]] = {
    "motivates": ("influences", True),
    "builds-on": ("influences", False),
    "motivated-by": ("influences", False),
    "extends": ("influences", False),
    "inspired-by": ("influences", False),
    "explains": ("explains", True),
    "explained-by": ("explains", False),
    "stress-tests": ("challenges", True),
    "stress-tested-by": ("challenges", False),
    "nuances": ("challenges", True),
    "critiques": ("challenges", True),
    "contrasts-with": ("challenges", None),
    "complements": ("complements", None),
    "relates-to": ("complements", None),
}

# Higher number wins when a pair carries several categories.
CATEGORY_PRIORITY = {"challenges": 4, "explains": 3, "influences": 2, "complements": 1}

EDGE_CATEGORIES = [
    {
        "id": "influences",
        "label": "Influences",
        "description": "Earlier work motivates / is built on by later work (builds-on, motivates)",
        "directed": True,
    },
    {
        "id": "explains",
        "label": "Explains",
        "description": "Theory that explains another paper's findings",
        "directed": True,
    },
    {
        "id": "challenges",
        "label": "Challenges",
        "description": "Stress-tests, nuances, or contrasts with another paper's claims",
        "directed": True,
    },
    {
        "id": "complements",
        "label": "Complements",
        "description": "Related work on a similar question (undirected)",
        "directed": False,
    },
]


def _orient(decl: dict[str, Any], nodes_by_id: dict[str, dict[str, Any]]) -> tuple[str, str, bool]:
    """Return (source, target, directed) for one declaration in canonical form."""
    a, b = decl["source"], decl["target"]
    _, forward = RELATION_CANON.get(decl["type"], ("complements", None))
    if forward is None:
        # Undirected: orient older -> newer only for stable rendering order.
        ya, yb = nodes_by_id[a]["year"], nodes_by_id[b]["year"]
        src, tgt = (a, b) if (ya, a) <= (yb, b) else (b, a)
        return src, tgt, False
    return (a, b, True) if forward else (b, a, True)


def consolidate_edges(
    raw_edges: list[dict[str, Any]], nodes_by_id: dict[str, dict[str, Any]]
) -> list[dict[str, Any]]:
    """Merge duplicate / inverse relation declarations into one edge per pair.

    Each edge gets a ``directed`` flag. Symmetric relations (e.g.
    ``contrasts-with``) stay undirected so the site never implies that one
    paper acts on the other unless a note actually declares a direction.
    """
    pairs: dict[tuple[str, str], dict[str, Any]] = {}

    for e in raw_edges:
        a, b = e["source"], e["target"]
        if a == b or a not in nodes_by_id or b not in nodes_by_id:
            continue
        category, _ = RELATION_CANON.get(e["type"], ("complements", None))
        key = tuple(sorted((a, b)))
        decl = {"source": a, "target": b, "type": e["type"]}
        cur = pairs.setdefault(key, {"category": category, "relations": []})
        if decl not in cur["relations"]:
            cur["relations"].append(decl)
        if CATEGORY_PRIORITY[category] > CATEGORY_PRIORITY[cur["category"]]:
            cur["category"] = category

    edges: list[dict[str, Any]] = []
    for e in pairs.values():
        same_cat = [
            r for r in e["relations"]
            if RELATION_CANON.get(r["type"], ("complements",))[0] == e["category"]
        ]
        # Prefer a directed declaration in the winning category, if any.
        oriented = [(r, *_orient(r, nodes_by_id)) for r in same_cat]
        best, src, tgt, directed = next(
            (o for o in oriented if o[3]), oriented[0]
        )
        e.update(source=src, target=tgt, directed=directed, type=best["type"])
        edges.append(e)

    edges.sort(key=lambda x: (x["source"], x["target"]))
    return [
        {k: e[k] for k in ("source", "target", "category", "type", "directed", "relations")}
        for e in edges
    ]


def build_mermaid_fallback(nodes: list[dict[str, Any]], edges: list[dict[str, Any]]) -> str:
    """Build a static Mermaid flowchart for GitHub README rendering.

    Only directed relations (influences / explains / challenges) are drawn to
    keep the static map readable; "complements" links live on the interactive site.
    """
    lines = ["```mermaid", "flowchart LR"]
    for theme in THEMES:
        tid = theme["id"].replace("-", "_")
        lines.append(f'  subgraph {tid}["{theme["label"]}"]')
        t_nodes = [n for n in nodes if n["primary_theme"] == theme["id"]]
        for n in sorted(t_nodes, key=lambda x: (-x["year"], x["id"])):
            nid = n["id"].replace("-", "_")
            star = "⭐ " if n["starting_point"] else ""
            label = f"{star}{n['short_title']}".replace('"', "'")
            lines.append(f'    {nid}["{label}"]')
        lines.append("  end")

    arrows = {"influences": "-->", "explains": "==>", "challenges": "-.->"}
    undirected = {"influences": "---", "explains": "===", "challenges": "-.-"}
    for e in edges:
        if e["category"] not in arrows:
            continue
        src = e["source"].replace("-", "_")
        tgt = e["target"].replace("-", "_")
        if e.get("directed", True):
            lines.append(f'  {src} {arrows[e["category"]]}|"{e["category"]}"| {tgt}')
        else:
            label = e["type"].replace("-", " ")
            lines.append(f'  {src} {undirected[e["category"]]}|"{label}"| {tgt}')

    lines.append("```")
    return "\n".join(lines)


def main() -> None:
    nodes: list[dict[str, Any]] = []
    raw_edges: list[dict[str, Any]] = []

    for md_path in sorted(NOTES_DIR.glob("*.md")):
        if md_path.name.startswith("_"):
            continue
        text = md_path.read_text(encoding="utf-8")
        fm, body = parse_frontmatter(text)
        if not fm.get("id"):
            continue

        themes = fm.get("themes") or ["specification-bottleneck"]
        primary_theme = themes[0] if isinstance(themes, list) and themes else "specification-bottleneck"
        reading_guide = extract_reading_guide(body)

        node = {
            "id": fm["id"],
            "title": fm.get("title", fm["id"]),
            "short_title": fm.get("short_title", fm.get("title", fm["id"])),
            "authors": fm.get("authors", []),
            "year": fm.get("year", 2026),
            "venue": fm.get("venue", ""),
            "type": fm.get("type", ""),
            "status": fm.get("status", "to-read"),
            "starting_point": bool(fm.get("starting_point", False)),
            "themes": themes,
            "primary_theme": primary_theme,
            "concepts": fm.get("concepts", []),
            "paper_url": fm.get("paper_url", ""),
            "blog_url": fm.get("blog_url", ""),
            "talk_url": fm.get("talk_url", ""),
            "note_path": f"notes/{md_path.name}",
            "note_github_url": f"{REPO_BLOB_BASE}/notes/{md_path.name}",
            "reading_guide": reading_guide,
        }
        nodes.append(node)

        for rel in fm.get("relations", []):
            if isinstance(rel, dict) and rel.get("target"):
                raw_edges.append(
                    {
                        "source": fm["id"],
                        "target": rel["target"],
                        "type": rel.get("type", "relates-to"),
                    }
                )

    nodes_by_id = {n["id"]: n for n in nodes}
    edges = consolidate_edges(raw_edges, nodes_by_id)

    mindmap_md = build_mindmap_markdown(nodes)
    payload = {
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "themes": THEMES,
        "edge_categories": EDGE_CATEGORIES,
        "nodes": nodes,
        "edges": edges,
        "mindmap_md": mindmap_md,
    }

    SITE_DIR.mkdir(parents=True, exist_ok=True)
    out_path = SITE_DIR / "graph-data.json"
    out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {out_path} ({len(nodes)} nodes, {len(edges)} edges)")

    if README_PATH.exists():
        readme = README_PATH.read_text(encoding="utf-8")
        if "<!-- MAP_START -->" in readme and "<!-- MAP_END -->" in readme:
            mermaid_block = build_mermaid_fallback(nodes, edges)
            updated = re.sub(
                r"<!-- MAP_START -->.*?<!-- MAP_END -->",
                f"<!-- MAP_START -->\n{mermaid_block}\n<!-- MAP_END -->",
                readme,
                flags=re.DOTALL,
            )
            README_PATH.write_text(updated, encoding="utf-8")
            print(f"Updated Mermaid map in {README_PATH}")


if __name__ == "__main__":
    main()
