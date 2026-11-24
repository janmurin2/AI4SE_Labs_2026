"""Minimal local MCP server (stdio) with one tool: week_points."""

import re
from pathlib import Path

from mcp.server.fastmcp import FastMCP

ROOT = Path(__file__).resolve().parents[3]
mcp = FastMCP("lab-tools")


@mcp.tool()
def week_points(week: str) -> str:
    """Sum the points of all tasks in a lab week, e.g. week='08'."""
    rows, total = [], 0.0
    for f in sorted(ROOT.glob(f"Week_{week}_*/**/*Task_*.md")):
        m = re.search(r"POINTS AWARDED.*?:\s*([\d.]+)", f.read_text(encoding="utf-8"))
        if m:
            pts = float(m.group(1))
            total += pts
            rows.append(f"{f.stem}: {pts}")
    return "\n".join(rows + [f"TOTAL: {total}"]) if rows else f"No tasks found for week {week}"


if __name__ == "__main__":
    mcp.run()  # stdio transport
