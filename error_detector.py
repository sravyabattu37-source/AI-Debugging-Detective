
import ast


def detect_errors(code):
    """Detect syntax errors and common Python code issues."""

    errors = []

    try:
        tree = ast.parse(code)
        compile(tree, "<user_code>", "exec")

    except SyntaxError as error:
        errors.append({
            "type": "Syntax Error",
            "line": error.lineno,
            "message": error.msg
        })
        return errors

    for node in ast.walk(tree):

        if isinstance(node, ast.Call):

            if isinstance(node.func, ast.Name):
                if node.func.id == "eval":
                    errors.append({
                        "type": "Security Warning",
                        "line": node.lineno,
                        "message": "Avoid using eval() with untrusted input."
                    })

        if isinstance(node, ast.ExceptHandler):
            if node.type is None:
                errors.append({
                    "type": "Code Quality Warning",
                    "line": node.lineno,
                    "message": "Bare except clause detected."
                })

        if isinstance(node, ast.Compare):
            if isinstance(node.left, ast.Constant):
                if node.left.value is None:
                    for operator in node.ops:
                        if isinstance(operator, (ast.Eq, ast.NotEq)):
                            errors.append({
                                "type": "Code Quality Warning",
                                "line": node.lineno,
                                "message": "Use 'is None' or 'is not None' instead."
                            })

    return errors
