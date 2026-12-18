"""Static check of downstream code (input: a folder files/<owner>/<repo>/<path> with the Python files that a
GitHub code search for iminuit.cost returned, and allowed.json with the attributes each class can still store): what would break if LeastSquares, BinnedNLL, ExtendedBinnedNLL and Template
lose their instance __dict__ (and with it __weakref__)?"""
import ast, json, pathlib, collections, sys
ROOT = pathlib.Path("files")
allowed = {k: set(v["settable"]) for k, v in json.load(open("allowed.json")).items()}
FOUR = {"LeastSquares", "BinnedNLL", "ExtendedBinnedNLL", "Template"}
ALL = FOUR | {"UnbinnedNLL", "ExtendedUnbinnedNLL", "NormalConstraint", "CostSum", "Constant"}

def dotted(node):
    if isinstance(node, ast.Name): return node.id
    if isinstance(node, ast.Attribute):
        b = dotted(node.value); return None if b is None else b + "." + node.attr
    return None

stats = collections.Counter(); per_repo = collections.defaultdict(collections.Counter); findings = []; subclasses = []
for path in sorted(ROOT.rglob("*.py")):
    repo = "/".join(path.relative_to(ROOT).parts[:2]); rel = "/".join(path.relative_to(ROOT).parts[2:])
    src = path.read_text(errors="replace")
    try: tree = ast.parse(src)
    except SyntaxError:
        stats["unparsable"] += 1; continue
    stats["files"] += 1
    cls_alias = {}   # local name -> class name
    mod_alias = set()  # dotted names that mean iminuit.cost
    for n in ast.walk(tree):
        if isinstance(n, ast.ImportFrom) and n.module == "iminuit.cost":
            for a in n.names:
                if a.name in ALL: cls_alias[a.asname or a.name] = a.name
                if a.name == "*":
                    for c in ALL: cls_alias[c] = c
        elif isinstance(n, ast.ImportFrom) and n.module == "iminuit":
            for a in n.names:
                if a.name == "cost": mod_alias.add(a.asname or "cost")
        elif isinstance(n, ast.Import):
            for a in n.names:
                if a.name == "iminuit.cost": mod_alias.add(a.asname or "iminuit.cost")
                if a.name == "iminuit": mod_alias.add((a.asname or "iminuit") + ".cost")
    def cls_of(call):
        if not isinstance(call, ast.Call): return None
        d = dotted(call.func)
        if d is None: return None
        if d in cls_alias: return cls_alias[d]
        for m in mod_alias:
            if d.startswith(m + ".") and d[len(m) + 1:] in ALL: return d[len(m) + 1:]
        return None
    inst = {}  # dotted target -> class
    for n in ast.walk(tree):
        if isinstance(n, ast.Call):
            c = cls_of(n)
            if c: per_repo[repo][c] += 1
        if isinstance(n, (ast.Assign, ast.AnnAssign)):
            value = n.value; c = cls_of(value) if value is not None else None
            if c:
                for t in (n.targets if isinstance(n, ast.Assign) else [n.target]):
                    d = dotted(t)
                    if d: inst[d] = c
        if isinstance(n, ast.ClassDef):
            for b in n.bases:
                d = dotted(b); c = cls_alias.get(d) if d else None
                if c is None and d:
                    for m in mod_alias:
                        if d.startswith(m + ".") and d[len(m) + 1:] in ALL: c = d[len(m) + 1:]
                if c:
                    has_slots = any(isinstance(s, ast.Assign) and any(dotted(t) == "__slots__" for t in s.targets) for s in n.body)
                    subclasses.append((repo, rel, n.lineno, n.name, c, has_slots))
    if not inst: continue
    lines = src.splitlines()
    for n in ast.walk(tree):
        tgts = []
        if isinstance(n, ast.Assign): tgts = n.targets
        elif isinstance(n, (ast.AugAssign, ast.AnnAssign)): tgts = [n.target]
        for t in tgts:
            for e in (t.elts if isinstance(t, (ast.Tuple, ast.List)) else [t]):
                if isinstance(e, ast.Attribute):
                    base = dotted(e.value)
                    if base in inst:
                        c = inst[base]; ok = e.attr in allowed.get(c, set())
                        stats["attribute assignments on cost objects"] += 1
                        if c in FOUR and not ok:
                            findings.append(("SET", repo, rel, n.lineno, c, f"{base}.{e.attr}", lines[n.lineno - 1].strip()[:110]))
                        elif c in FOUR:
                            stats[f"allowed: .{e.attr}"] += 1
        if isinstance(n, ast.Call):
            f = dotted(n.func) or ""
            args = [dotted(a) for a in n.args]
            if f in ("setattr",) and args and args[0] in inst and inst[args[0]] in FOUR:
                findings.append(("SETATTR", repo, rel, n.lineno, inst[args[0]], args[0], lines[n.lineno - 1].strip()[:110]))
            if f in ("vars",) and args and args[0] in inst and inst[args[0]] in FOUR:
                findings.append(("VARS", repo, rel, n.lineno, inst[args[0]], args[0], lines[n.lineno - 1].strip()[:110]))
            if ("weakref" in f or f.endswith("WeakMethod") or f.endswith("proxy")) and any(a in inst and inst[a] in FOUR for a in args if a):
                findings.append(("WEAKREF", repo, rel, n.lineno, "", f, lines[n.lineno - 1].strip()[:110]))
        if isinstance(n, ast.Attribute) and n.attr == "__dict__":
            base = dotted(n.value)
            if base in inst and inst[base] in FOUR:
                findings.append(("DICT", repo, rel, n.lineno, inst[base], base, lines[n.lineno - 1].strip()[:110]))
users = {r: c for r, c in per_repo.items() if any(k in FOUR for k in c)}
print("files parsed:", stats["files"], "| unparsable:", stats["unparsable"], "| repositories:", len({"/".join(p.relative_to(ROOT).parts[:2]) for p in ROOT.rglob("*.py")}))
print("repositories that create one of the four classes:", len(users), "| calls:", {k: sum(c[k] for c in per_repo.values()) for k in sorted(ALL)})
print("attribute assignments on tracked cost objects:", stats["attribute assignments on cost objects"], "| allowed ones on the four:", {k: v for k, v in stats.items() if k.startswith("allowed")})
print("FINDINGS:", len(findings))
for f in findings: print("  ", *f, sep=" | ")
print("subclasses of iminuit cost classes:", len(subclasses))
for s in subclasses: print("  ", *s, sep=" | ")
json.dump({"users": {r: dict(c) for r, c in users.items()}, "per_repo": {r: dict(c) for r, c in per_repo.items()}, "findings": findings, "subclasses": subclasses}, open("result.json", "w"), indent=1)
