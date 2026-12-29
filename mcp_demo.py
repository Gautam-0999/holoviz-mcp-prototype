from pathlib import Path

import hvplot
import hvplot.pandas  # noqa: F401  (registers the .hvplot accessor on DataFrames)
import pandas as pd
from fastmcp import FastMCP

mcp = FastMCP("holoviz-demo")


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
    path = Path("chart.html").resolve()
    hvplot.save(plot, str(path))
    return str(path)


if __name__ == "__main__":
    mcp.run()
