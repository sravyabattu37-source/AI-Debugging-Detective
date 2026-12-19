
import ast


def analyze_code(code):
    """Analyze Python source code without executing it."""

    result = {
        "total_lines": len(code.splitlines()),
        "functions": [],
        "classes": [],
        "imports": [],
        "issues": [],
        "syntax_valid": True
    }

    try:
        tree = ast.parse(code)

        for node in ast.walk(tree):

            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                result["functions"].append(node.name)

            elif isinstance(node, ast.ClassDef):
                result["classes"].append(node.name)

            elif isinstance(node, ast.Import):
                for item in node.names:
                    result["imports"].append(item.name)

            elif isinstance(node, ast.ImportFrom):
                result["imports"].append(node.module or "Unknown")

            if isinstance(node, ast.FunctionDef):
                if len(node.body) > 30:
                    result["issues"].append(
                        f"Function '{node.name}' is long."
                    )

        result["imports"] = sorted(set(result["imports"]))

    except SyntaxError as error:
        result["syntax_valid"] = False
        result["issues"].append(
            f"Syntax error at line {error.lineno}: {error.msg}"
        )

    return result
