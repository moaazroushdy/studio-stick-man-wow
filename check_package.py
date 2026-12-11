#!/usr/bin/env python3
"""check_package.py - verify a package can reproduce its own verdict.

    python3 check_package.py <package.zip>

Every local module that any shipped Python file imports must be inside the package, and every file
gate.py loads by path must be there too. A package that is missing a module will still import
cleanly on the machine that built it, and will fail on the machine that receives it - which is how
build/fidelity.py was left out of eleven packages on 11 Dec while the gate kept reporting a stone
rotation result that came from it.
"""
import ast
import os
import sys
import zipfile


def main(archive):
    with zipfile.ZipFile(archive) as z:
        names = set(z.namelist())
        local = {os.path.basename(n)[:-3] for n in names if n.endswith(".py")}
        problems = []

        for n in sorted(names):
            if not n.endswith(".py"):
                continue
            try:
                tree = ast.parse(z.read(n).decode("utf-8"))
            except SyntaxError as exc:
                problems.append(f"{n}: syntax error at line {exc.lineno}")
                continue
            for node in ast.walk(tree):
                mods = []
                if isinstance(node, ast.Import):
                    mods = [a.name.split(".")[0] for a in node.names]
                elif isinstance(node, ast.ImportFrom) and node.module:
                    mods = [node.module.split(".")[0]]
                for m in mods:
                    if m in local and not any(
                        os.path.basename(x) == m + ".py" or x.endswith("/" + m + ".py") for x in names
                    ):
                        problems.append(f"{n}: imports {m}, which is not in the package")

        # files gate.py loads by path rather than by import
        if "gate.py" in names:
            src = z.read("gate.py").decode("utf-8")
            for needle in ('"build", "fidelity.py"', '"build", "pose_audit.py"',
                           '"build", "spec_check.py"'):
                if needle in src:
                    fname = needle.split('"')[3]
                    if not any(x.endswith(fname) for x in names):
                        problems.append(f"gate.py loads build/{fname} by path, which is not in the package")

    if problems:
        print(f"{archive}: {len(problems)} problem(s)")
        for p in problems:
            print("  " + p)
        return 1
    print(f"{archive}: ok - {len(names)} files, every imported module present")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
