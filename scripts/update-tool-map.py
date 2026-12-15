#!/usr/bin/env python3
"""Rewrites references/tool-stage-map.json from the Adneuron server's published tool list.

Usage: scripts/update-tool-map.py <tools.json>

<tools.json> is the server's tool list: a JSON list (or an object with "top_level_tools") of
{"name", "platform", "contract", "published"} entries, where contract is "read", "write" or
"destructive". Unpublished tools are left out. Tools already in the map keep their stage; new
ones get a stage from their name. Check the new stages and the diff before committing.
"""

import json
import re
import sys
from datetime import date
from pathlib import Path

MAP = Path(__file__).resolve().parent.parent / "references" / "tool-stage-map.json"
PLATFORMS = {"google_ads": "google", "amazon_ads": "amazon", None: "shared"}
# Tools the server lists as reads that still change something, so they need the user's yes.
CONSEQUENTIAL = {"connect_account", "sync_account_data", "submit_feedback"}


def stage(name: str, contract: str) -> str:
    if contract != "read" or name in CONSEQUENTIAL:
        if name.startswith("upload_"):
            return "assets_approval"
        if name in CONSEQUENTIAL:
            return "account_or_admin"
        return "approved_execution"
    if re.search(r"pixel|conversion_tag|conversion_action|conversion_sharing", name):
        return "tracking_readiness"
    if re.search(r"library|video_status|_pins$|_boards$|identit|discover_|ad_copy_context|"
                 r"lead_forms|_assets$|catalogs$|products$", name):
        return "assets"
    if re.search(r"performance|analyze|detect|find_|waste|insights|trends|forecast|optimize|"
                 r"explain|top_performers|summary|tacos|total_sales|brand_metrics|search_terms|"
                 r"store_insights|leads$|lead_submissions|budget_usage|fatigue|compare", name):
        return "reporting_optimization"
    if re.search(r"search_|research_|browse_|recommendation|bid_floors|estimate|targeting|"
                 r"keywords", name):
        return "configuration"
    return "review_or_discovery"


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    data = json.loads(Path(sys.argv[1]).read_text())
    rows = data.get("top_level_tools", data) if isinstance(data, dict) else data
    old = {t["tool"]: t for t in json.loads(MAP.read_text())["tools"]}
    tools = []
    for row in sorted((r for r in rows if r.get("published", True)), key=lambda r: r["name"]):
        name, contract = row["name"], row["contract"]
        writes = contract != "read" or name in CONSEQUENTIAL
        tools.append({
            "tool": name,
            "platform": PLATFORMS.get(row.get("platform"), row.get("platform")),
            "stage": old[name]["stage"] if name in old else stage(name, contract),
            "mode": "write_requires_approval" if writes else "read_only",
        })
    added = sorted({t["tool"] for t in tools} - set(old))
    removed = sorted(set(old) - {t["tool"] for t in tools})
    MAP.write_text(json.dumps({
        "source": f"Adneuron MCP server's published tools, {date.today():%B %-d, %Y}. "
        "Informational only: it registers no tools; the live MCP server is the source of truth "
        "for schemas, availability, permissions and write behavior.",
        "tool_count": len(tools),
        "tools": tools,
    }, indent=2, ensure_ascii=False) + "\n")
    print(f"{len(tools)} tools; added {len(added)}: {', '.join(added) or '-'}; "
          f"removed {len(removed)}: {', '.join(removed) or '-'}")


if __name__ == "__main__":
    main()
