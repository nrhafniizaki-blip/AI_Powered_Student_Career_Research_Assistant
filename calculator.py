import ast
import operator
from langchain_core.tools import tool


# Allowed mathematical operations
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def safe_calculate(node):
    """Safely evaluate a mathematical expression."""

    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError("Only numbers are allowed.")

    if isinstance(node, ast.BinOp):
        operation = OPERATORS.get(type(node.op))

        if operation is None:
            raise ValueError("Unsupported mathematical operation.")

        left = safe_calculate(node.left)
        right = safe_calculate(node.right)

        return operation(left, right)

    if isinstance(node, ast.UnaryOp):
        operation = OPERATORS.get(type(node.op))

        if operation is None:
            raise ValueError("Unsupported operation.")

        return operation(safe_calculate(node.operand))

    raise ValueError("Invalid mathematical expression.")


@tool
def calculator(expression: str) -> str:
    """
    Calculate a mathematical expression safely.

    Use this tool for calculations, percentages,
    averages, and numerical operations.

    Example:
    expression="15 / 100 * 500"
    """

    try:
        expression = expression.replace(",", "")

        tree = ast.parse(
            expression,
            mode="eval"
        )

        result = safe_calculate(tree.body)

        return str(result)

    except Exception as e:
        return f"Error calculating expression: {e}"