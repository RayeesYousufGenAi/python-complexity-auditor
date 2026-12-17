import ast
def estimate_complexity(code: str) -> dict[str, int]:
    tree = ast.parse(code)
    out = {}
    for fn in [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]:
        branches = sum(1 for n in ast.walk(fn) if isinstance(n, (ast.If, ast.For, ast.While, ast.Try)))
        out[fn.name] = 1 + branches
    return out
