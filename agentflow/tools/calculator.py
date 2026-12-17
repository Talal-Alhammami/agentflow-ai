import ast
import math
import operator

from pydantic import BaseModel, Field


# 1. Validate input
class CalculatorInput(BaseModel):
    expression: str = Field(min_length=1, max_length=100)


# 2. Allowed mathematical operations
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}


# 3. Evaluate mathematical expression and execute allowed operations
def evaluate(node):

    if isinstance(node, ast.Constant):
        if type(node.value) in (int, float):
            if not math.isfinite(node.value) or abs(node.value) > 1e12:
                raise ValueError("Number too large")
            return node.value

    if isinstance(node, ast.BinOp):
        op = OPERATORS.get(type(node.op))

        if op is None:
            raise ValueError("Unsupported operator")

        left = evaluate(node.left)
        right = evaluate(node.right)

        result = op(left, right)

        if not math.isfinite(result) or abs(result) > 1e12:
            raise ValueError("Result too large")

        return result

    if isinstance(node, ast.UnaryOp):
        if isinstance(node.op, ast.USub):
            return -evaluate(node.operand)

        if isinstance(node.op, ast.UAdd):
            return evaluate(node.operand)

    raise ValueError("Invalid expression")


# 4. Main calculator tool
def calculator(expression: str) -> str:
    # class to validate input and ensure expression meets requirements
    data = CalculatorInput(expression=expression)
    # parse the expression into an abstract syntax tree (AST)
    tree = ast.parse(data.expression, mode="eval")
    # evaluate the parsed AST to compute the result

    result = evaluate(tree.body)

    return str(result)