"""Report whether a submission's placement.py came from reference/placement.py.

Run from the project root:   python scripts/check_reference_use.py

Compares src/placement.py against reference/placement.py after stripping
comments, docstrings and blank lines, so light edits -- renaming a variable,
reflowing a line, deleting the header -- do not hide a copy. Prints a
similarity percentage and the verdict. This does not depend on a fellow
remembering to declare it.
"""
import ast
import difflib
import pathlib
import sys


def normalize(path):
    """Source with comments, docstrings and blank lines removed."""
    tree = ast.parse(path.read_text())
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef,
                             ast.AsyncFunctionDef)):
            body = node.body
            if (body and isinstance(body[0], ast.Expr)
                    and isinstance(body[0].value, ast.Constant)
                    and isinstance(body[0].value.value, str)):
                node.body = body[1:] or [ast.Pass()]
    return ast.unparse(ast.fix_missing_locations(tree))


def main():
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    submitted = root / "src" / "placement.py"
    reference = root / "reference" / "placement.py"

    for f in (submitted, reference):
        if not f.exists():
            print(f"missing: {f}")
            return 2

    a, b = normalize(submitted), normalize(reference)
    ratio = difflib.SequenceMatcher(None, a, b).ratio()
    pct = round(ratio * 100, 1)

    if a == b:
        verdict = "IDENTICAL to the reference, ignoring comments and docstrings"
    elif ratio > 0.95:
        verdict = "almost certainly the reference with cosmetic edits"
    elif ratio > 0.80:
        verdict = "substantially the reference -- read it alongside"
    else:
        verdict = "looks like their own work"

    print(f"src/placement.py vs reference/placement.py: {pct}% -- {verdict}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
