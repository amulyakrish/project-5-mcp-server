# tools/analyst.py
import statistics


def calculate(expression: str) -> float:
    """Evaluates a math expression safely."""
    try:
        allowed = {
            "__builtins__": {},
            "abs": abs,
            "round": round,
            "pow": pow,
        }
        result = eval(expression, allowed)
        return float(result)
    except Exception as e:
        return f"Error: {str(e)}"


def get_statistics(data: list[float], metric: str) -> float:
    """Returns a statistical metric for a dataset."""
    try:
        if metric == "mean":
            return statistics.mean(data)
        elif metric == "median":
            return statistics.median(data)
        elif metric == "stdev":
            return statistics.stdev(data)
        elif metric == "variance":
            return statistics.variance(data)
        else:
            return f"Unknown metric: {metric}"
    except Exception as e:
        return f"Error: {str(e)}"


def filter_data(data: list[float], operator: str, value: float) -> list[float]:
    """Filters a list by condition."""
    try:
        ops = {
            "gt":  lambda x: x > value,
            "lt":  lambda x: x < value,
            "gte": lambda x: x >= value,
            "lte": lambda x: x <= value,
            "eq":  lambda x: x == value,
        }
        if operator not in ops:
            return f"Unknown operator: {operator}"
        return [x for x in data if ops[operator](x)]
    except Exception as e:
        return f"Error: {str(e)}"


def sort_data(data: list[float], order: str = "asc") -> list[float]:
    """Sorts a list ascending or descending."""
    try:
        return sorted(data, reverse=(order == "desc"))
    except Exception as e:
        return f"Error: {str(e)}"


def find_max_min(data: list[float]) -> dict:
    """Finds max and min values with positions."""
    try:
        return {
            "max": max(data),
            "min": min(data),
            "max_index": data.index(max(data)),
            "min_index": data.index(min(data)),
        }
    except Exception as e:
        return f"Error: {str(e)}"