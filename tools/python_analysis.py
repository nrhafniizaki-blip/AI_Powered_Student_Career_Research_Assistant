from langchain_core.tools import tool
import pandas as pd


@tool
def python_data_analysis(data: str, operation: str) -> str:
    """
    Perform basic data analysis on comma-separated numerical data.

    Supported operations:
    - mean
    - median
    - sum
    - min
    - max
    - count

    Example:
    data="10,20,30,40,50"
    operation="mean"
    """

    try:
        numbers = [
            float(x.strip())
            for x in data.split(",")
            if x.strip()
        ]

        if not numbers:
            return "Error: No valid numerical data provided."

        series = pd.Series(numbers)

        if operation.lower() == "mean":
            result = series.mean()

        elif operation.lower() == "median":
            result = series.median()

        elif operation.lower() == "sum":
            result = series.sum()

        elif operation.lower() == "min":
            result = series.min()

        elif operation.lower() == "max":
            result = series.max()

        elif operation.lower() == "count":
            result = series.count()

        else:
            return (
                "Unsupported operation. "
                "Use mean, median, sum, min, max, or count."
            )

        return f"{operation.title()} = {result:.2f}"

    except Exception as e:
        return f"Data analysis error: {e}"