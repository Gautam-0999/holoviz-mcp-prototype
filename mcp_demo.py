from pathlib import Path

import hvplot
import hvplot.pandas  # noqa: F401  (registers the .hvplot accessor on DataFrames)
import pandas as pd
from fastmcp import FastMCP

mcp = FastMCP("holoviz-demo")

CHART_PATH = Path("chart.html")


@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


@mcp.tool
def make_chart(values: list[float], title: str = "Chart") -> str:
    """Plot the values as a line chart and return the path of the saved HTML file."""
    if not values:
        raise ValueError("values must not be empty")
    df = pd.DataFrame({"value": values})
    plot = df.hvplot.line(y="value", title=title)
    path = CHART_PATH.resolve()
    hvplot.save(plot, str(path))
    return str(path)


@mcp.resource("chart://latest", mime_type="text/html")
def latest_chart() -> str:
    """Return the HTML of the chart most recently saved by make_chart."""
    if not CHART_PATH.exists():
        raise FileNotFoundError("No chart yet: call make_chart first")
    return CHART_PATH.read_text(encoding="utf-8")


if __name__ == "__main__":
    mcp.run()
