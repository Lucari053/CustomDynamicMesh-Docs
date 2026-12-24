"""Writes docs/reference/*.md from the plugin's public headers: every Blueprint-visible class, struct, enum, function
and property with its comment. Run it again whenever a header changes:  npm run reference
Comments that are missing or wrong in the headers are completed by tools/overrides.json ("Class.Member": "text")."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT.parent / "NewPlugins/Plugins/CustomDynamicMesh/Source/CustomDynamicMesh/Public")
OUT = ROOT / "docs" / "reference"
FIX = json.loads((ROOT / "tools" / "overrides.json").read_text(encoding="utf-8"))
OVER, SPELL = FIX["text"], FIX["spelling"]
used, missing = set(), []

# page file, title, intro, headers, [types to put on it]
PAGES = [
 ("meshlet-component", "Meshlet Component", ["Components/MeshletComponent.h", "Components/MeshletActor.h"], ["UMeshletComponent", "AMeshletActor"]),
 ("triangle-array", "Triangle Array", ["Core/MeshletTriangleArray.h"], ["UMeshletTriangleArray"]),
 ("blade", "Blade Component", ["CutPl/MeshletBladeComponent.h"], ["UMeshletBladeComponent", "FMeshletCutHit", "EMeshletBladeKind"]),
 ("boolean-slice", "Booleans, Slices and Separation", ["CutPl/MeshletBoolean.h", "CutPl/MeshletSlice.h", "Components/MeshletSeparateAsync.h"],
   ["UMeshletBooleanLibrary", "UMeshletSliceLibrary", "UMeshletSeparateAsync", "EMeshletBoolOp"]),
 ("trace", "Line Trace", ["Physics/MeshletTrace.h", "Spatial/FMeshletBVH4.h"], ["UMeshletTraceLibrary", "FMeshletHitResult"]),
 ("files", "Import and Export", ["Formats/MeshletFileLibrary.h", "Formats/MeshletImportAsync.h"], ["UMeshletFileLibrary", "UMeshletImportAsync", "EMeshletFileAxes"]),
 ("crowd", "Crowd", ["Components/MeshletCrowd.h"], ["UMeshletCrowdSubsystem", "FMeshletCrowdConfig", "FMeshletCrowdBand", "EMeshletCrowdBodies"]),
 ("data-asset", "Data Asset and Conversion", ["Asset/MeshletDataAsset.h", "Asset/ConverterUtility.h"],
   ["UMeshletDataAsset", "UConverterUtility", "FMeshletRepairSettings", "EMeshletRepairMerge"]),
 ("types", "Shared Types", ["Components/MeshletComponentTypes.h", "Core/MeshletTriangleArray.h", "Asset/MeshletDataAsset.h"],
   ["EMeshletSpace", "EMeshletSelect", "FMeshletBoneWeight", "FMeshletNestedSlot"]),
]

def close(s, i, a="(", b=")"):
    """Index just past the bracket matching the one at i, strings skipped."""
    n = 0
    while i < len(s):
        c = s[i]
        if c == '"':
            i += 1
            while s[i] != '"': i += 2 if s[i] == "\\" else 1
        elif c == a: n += 1
        elif c == b:
            n -= 1
            if not n: return i + 1
        i += 1
    raise ValueError("unbalanced")

def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("{{", "{ {")

def spell(t):
    for a, b in SPELL.items(): t = re.sub(rf"\b{re.escape(a)}\b", b, t)
    return re.sub(r"  +", " ", t)

def comment(raw):
    """Text, params, return and note of a /** */ block."""
    if not raw: return {"text": "", "params": {}, "ret": "", "note": ""}
    L = [re.sub(r"^\s*\*? ?", "", l).rstrip() for l in re.sub(r"^/\*\*?|\*/$", "", raw.strip()).split("\n")]
    out, cur, key = {"text": "", "params": {}, "ret": "", "note": ""}, "text", None
    for l in L:
        m = re.match(r"\s*@(param|return|retrun|note)\s*(.*)", l)
        if m:
            cur = {"param": "params", "return": "ret", "retrun": "ret", "note": "note"}[m[1]]
            l = m[2]
            if cur == "params":
                key, _, l = l.partition(" "); out["params"][key] = l.strip(); continue
        if cur == "params": out["params"][key] = (out["params"][key] + " " + l.strip()).strip()
        else: out[cur] = (out[cur] + " " + l.strip()).strip()
    return {"text": spell(out["text"]), "params": {k: spell(v) for k, v in out["params"].items()}, "ret": spell(out["ret"]), "note": spell(out["note"])}

def before(s, i):
    m = re.search(r"(/\*\*(?:(?!\*/).)*\*/)\s*$", s[:i], re.S)
    return m[1] if m else None

def split(args):
    parts, n, cur = [], 0, ""
    for c in args:
        if c in "(<{": n += 1
        if c in ")>}": n -= 1
        if c == "," and not n: parts.append(cur); cur = ""
        else: cur += c
    return [p.strip() for p in parts + [cur] if p.strip()]

def clean(t):
    t = re.sub(r"TObjectPtr<(\w+)>", r"\1*", re.sub(r"\s+", " ", t).strip())
    return re.sub(r"\b(class|struct) (?=[UAF])", "", t)

ARTICLES = ("In", "As", "To", "Or", "At", "On", "If", "Be", "By", "The", "For", "And", "With", "When", "From")

def node(name, bool_=False):
    """The name the editor shows, by the rules of FName::NameToDisplayString."""
    if bool_: name = re.sub(r"^b(?=[A-Z])", "", name)
    out, run, space, num = "", False, False, False
    for i, c in enumerate(name):
        up, dig = c.isupper(), c.isdigit()
        if (up or dig) and not run and not num:
            if out and not space: out += " "; space = True
            run = True
        if c.islower(): run = False
        if c == "_": c = " "; run = True
        if not out: c = c.upper()
        elif not dig and space:
            c = c.lower() if any(name.startswith(a, i) and len(name) > i + len(a) and not name[i + len(a)].islower() for a in ARTICLES) else c.upper()
        space, num = c == " ", dig
        out += c
    return out

# C++ type -> name shown on a Blueprint pin, and the pin's color (class of BpGraph.vue)
BP = {"bool": ("Boolean", "bool"), "int32": ("Integer", "int"), "int64": ("Integer64", "int"), "uint8": ("Byte", "byte"), "float": ("Float", "float"), "double": ("Float", "float"),
  "FName": ("Name", "name"), "FString": ("String", "string"), "FText": ("Text", "text"), "FVector": ("Vector", "vector"), "FRotator": ("Rotator", "rotator"), "FTransform": ("Transform", "transform"),
  "FIntVector": ("Int Vector", "struct"), "ETraceTypeQuery": ("Trace Type Query", "byte"), "EDrawDebugTrace::Type": ("Draw Debug Trace", "byte")}
SHOWN = {}   # class -> display name of its UCLASS

plural = lambda n: n if n.endswith("s") else n + "s"

def bptype(t):
    """(name, color, container) of a C++ type in Blueprint."""
    t = re.sub(r"\bconst\b|&", "", t).strip()
    m = re.match(r"(TArray|TSet)<(.*)>$", t)
    if m:
        n, k, _ = bptype(m[2]); return (("Array of " if m[1] == "TArray" else "Set of ") + plural(n), k, "array" if m[1] == "TArray" else "set")
    m = re.match(r"TMap<(.*)>$", t)
    if m:
        a, b = split(m[1]); return (f"Map of {plural(bptype(a)[0])} to {plural(bptype(b)[0])}", bptype(a)[1], "map")
    m = re.match(r"TSubclassOf<(\w+)>$", t)
    if m: return (f"{SHOWN.get(m[1], node(m[1][1:]))} Class", "class", "")
    if t in BP: return (*BP[t], "")
    if t.endswith("*"): n = t[:-1].strip(); return (SHOWN.get(n, node(n[1:])), "object", "")
    if t[:1] == "E": return (node(t[1:]), "byte", "")
    return (node(t[1:]), "struct", "")

LINKS = {}   # C++ type -> page#anchor
def linked(t):
    n = bptype(t)[0]; m = re.findall(r"\b[UAFE][A-Z]\w+", t)
    return f"[{n}]({LINKS[m[-1]]})" if m and m[-1] in LINKS else n

VALUES = {}  # "EEnum::Value" -> display name
def pinvalue(v, t):
    v = v.strip()
    c = re.sub(r"\bconst\b|&", "", t).strip()
    if not v and c[:1] == "E": return {"ETraceTypeQuery": "Visibility", "EDrawDebugTrace::Type": "None"}.get(c) or next((d for k, d in VALUES.items() if k.startswith(c + "::")), "")
    if not v: return {"bool": "false", "int32": "0", "float": "0.0", "FVector": "0, 0, 0", "FRotator": "0, 0, 0", "FVector2D": "0, 0", "FName": "None"}.get(re.sub(r"\bconst\b|&", "", t).strip(), "")
    if v in VALUES: return VALUES[v]
    if v == "nullptr": return ""
    m = re.match(r"F\w+\(([^,()]*)\)$", v)
    if m and "FVector" in t: v = ", ".join([m[1]] * (2 if "2D" in t else 3))
    v = re.sub(r"^F\w+\((.*)\)$", r"\1", v); v = re.sub(r"^\w+::", "", v)
    v = v.replace("ZeroVector", "0, 0, 0").replace("ZeroRotator", "0, 0, 0"); v = re.sub(r"(?<=\d)\.?f\b", "", v)
    return v + ".0" if c in ("float", "double") and "." not in v else v

def pins(f, t, deleg):
    """The Blueprint node of a function: its title, target, kind and pins."""
    P = lambda n, ty, d=None: {"n": n, "k": bptype(ty)[1], "c": bptype(ty)[2], **({"v": pinvalue(d, ty)} if d is not None else {})}
    exec_ = lambda n="": {"n": n, "k": "exec", "c": ""}
    ev = [p for p in t["props"] if p["event"]] if f["ret"] == t["name"] + "*" and f["static"] else []
    i, o = [], []
    if not f["pure"]: i.append(exec_()); o.append(exec_())
    if not f["static"]: i.append({"n": "Target", "k": "object", "c": ""})
    for a in f["args"]:
        out = "&" in a["type"] and not re.search(r"\bconst\b", a["type"])
        (o if out else i).append({**P(node(a["name"], a["type"] == "bool"), a["type"], None if out else a["def"]), **({"a": 1} if a["name"] in f["adv"].replace(" ", "").split(",") else {})})
    if ev:
        o += [exec_(node(p["name"])) for p in ev] + [P(node(n), ty) for ty, n in deleg.get(ev[0]["type"], [])]
    elif f["ret"] != "void": o.append(P("Return Value", f["ret"]))
    return {"title": f["node"], "sub": "" if f["static"] else f"Target is {SHOWN.get(t['name'], node(t['name'][1:]))}", "kind": "async" if ev else "pure" if f["pure"] else "call", "in": i, "out": o}

def meta(spec, key):
    m = re.search(rf'\b{key}\s*=\s*"([^"]*)"', spec); return m[1] if m else ""

def describe(owner, name, c):
    k = f"{owner}.{name}"
    if k in OVER: used.add(k); c["text"] = OVER[k]
    if not c["text"]: missing.append(k)
    return c

def parse(path):
    s = (SRC / path).read_text(encoding="utf-8").replace("\r\n", "\n")
    types, delegates = {}, {}
    for m in re.finditer(r"DECLARE_DYNAMIC_MULTICAST_DELEGATE_\w+\(([^;]*)\);", s):
        a = split(m[1]); delegates[a[0]] = [(clean(a[i]), a[i + 1]) for i in range(1, len(a) - 1, 2)]
    for m in re.finditer(r"\b(UCLASS|USTRUCT|UENUM)\s*\(", s):
        e = close(s, m.end() - 1)
        d = re.compile(r"\s*(?:enum class|class|struct)\s+(?:\w+_API\s+)?(\w+)[^{;]*\{").match(s, e)
        if not d: continue
        body = s[d.end(): close(s, d.end() - 1, "{", "}") - 1]
        SHOWN[d[1]] = meta(s[m.end(): e], "DisplayName") or node(d[1][1:])
        t = {"kind": m[1], "head": path, "name": d[1], "doc": comment(before(s, m.start())), "funcs": [], "props": [], "values": []}
        if m[1] == "UENUM": t["values"] = enum(body, d[1])
        else: members(body, t, m[1] == "UCLASS")
        types[d[1]] = t
    return types, delegates

def enum(body, owner):
    out, pend = [], ""
    for m in re.finditer(r"/\*\*(.*?)\*/|//([^\n]*)|(\w+)((?:\s*UMETA\((?:[^()]|\([^)]*\))*\))?)\s*(?:=\s*\w+)?\s*(,|$|(?=\s*//)|(?=\s*$))", body, re.S):
        if m[1] is not None: pend = comment("/**" + m[1] + "*/")["text"]
        elif m[2] is not None:
            if out and not out[-1][2]: out[-1][2] = spell(m[2].strip())
        elif m[3]:
            out.append([m[3], meta(m[4] or "", "DisplayName") or node(m[3]), pend]); pend = ""
    for v in out: VALUES[f"{owner}::{v[0]}"] = v[1]
    for v in out: v[2] = describe(owner, v[0], {"text": v[2]})["text"]
    return out

def members(body, t, is_class):
    access = [(m.start(), m[1]) for m in re.finditer(r"^\s*(public|private|protected)\s*:", body, re.M)]
    def visible(i):
        a = "private" if is_class else "public"
        for p, k in access:
            if p < i: a = k
        return a == "public"
    for m in re.finditer(r"\b(UFUNCTION|UPROPERTY)\s*\(", body):
        if not visible(m.start()): continue
        e = close(body, m.end() - 1); spec = body[m.end(): e - 1]
        cat = (re.search(r'\bCategory\s*=\s*"([^"]*)"', spec) or [0, ""])[1]
        doc = comment(before(body, m.start()))
        if m[1] == "UFUNCTION":
            if not re.search(r"\bBlueprint(Callable|Pure)\b", spec): continue
            p = body.index("(", e); q = close(body, p)
            head = clean(body[e:p]); name = head.split()[-1].lstrip("*&"); ret = clean(re.sub(r"\b(static|virtual)\b", "", head[:head.rindex(name)]))
            args = []
            for a in split(body[p + 1: q - 1]):
                a = re.sub(r"\bUPARAM\s*\((?:[^()]|\([^()]*\))*\)\s*", "", a); dec, _, dv = a.partition("="); x = re.match(r"(.*?[\s*&])(\w+)$", dec.strip(), re.S)
                args.append({"type": clean(x[1]), "name": x[2], "def": dv.strip() or meta(spec, x[2])})
            wc = meta(spec, "WorldContext")
            t["funcs"].append({"name": name, "ret": ret, "args": [a for a in args if a["name"] != wc], "static": bool(re.search(r"\bstatic\b", head)), "pure": "BlueprintPure" in spec,
                "node": meta(spec, "DisplayName") or node(name), "cat": cat, "doc": describe(t["name"], name, doc), "adv": meta(spec, "AdvancedDisplay")})
        else:
            if not re.search(r"\b(Edit\w+|Visible\w+|BlueprintRead\w+|BlueprintAssignable|Config)\b", spec): continue
            q = body.index(";", e); dec, _, dv = body[e:q].partition("=")
            x = re.match(r"(.*?[\s*&>])(\w+)$", clean(dec), re.S)
            if not x: continue
            if "FORCEINLINE" in dec: continue
            t["props"].append({"name": x[2], "type": clean(x[1]), "def": re.sub(r"\s+", " ", dv.strip()), "cat": cat, "event": "BlueprintAssignable" in spec,
                "access": "Editor" if not re.search(r"\bBlueprintRead", spec) else "Read only" if "BlueprintReadWrite" not in spec else "",
                "unit": meta(spec, "Units"), "min": meta(spec, "ClampMin"), "max": meta(spec, "ClampMax"), "doc": describe(t["name"], x[2], doc)})

def default(v):
    v = re.sub(r"(?<=\d)\.?f\b", "", v); v = re.sub(r"\b(\d+)\.0+\b", r"\1", v)
    return v.replace("FVector::ZeroVector", "(0, 0, 0)").replace("FString()", "")

def short(cat): return cat.split("|")[-1] if cat else "General"

def cpp(lines, head):
    return ["::: details C++", "```cpp", f'#include "{head}"', "", *lines, "```", ":::", ""]

def write_func(f, t):
    owner = t["name"]
    arg = lambda a: f"{a['type']} {a['name']}" + (f" = {a['def']}" if a["def"] else "")
    sig = f"{'static ' if f['static'] else ''}{f['ret']} {f['name']}(" + ", ".join(map(arg, f["args"])) + ")"
    if len(sig) > 100: sig = sig[:sig.index("(")] + "(\n    " + ",\n    ".join(map(arg, f["args"])) + ")"
    o = [f"### {f['node']} {{#{f['name'].lower()}}}", "", esc(f["doc"]["text"]), "", "```bp", f"{owner}.{f['name']}", "```", ""]
    P = f["doc"]["params"]; low = {k.lower().replace("out", "", 1) if k.lower().startswith("out") else k.lower(): v for k, v in P.items()}
    rows, outs = [], []
    for a in f["args"]:
        k = a["name"].lower(); k = k[3:] if k.startswith("out") else k
        d = OVER.get(f"{owner}.{f['name']}.{a['name']}", "") or P.get(a["name"]) or low.get(k, "") or OVER.get(f"*.{a['name']}", "")
        if f"{owner}.{f['name']}.{a['name']}" in OVER: used.add(f"{owner}.{f['name']}.{a['name']}")
        if f"*.{a['name']}" in OVER: used.add(f"*.{a['name']}")
        out = "&" in a["type"] and not re.search(r"\bconst\b", a["type"])
        if not d: missing.append(f"{owner}.{f['name']}.{a['name']}")
        (outs if out else rows).append((node(a["name"], a["type"] == "bool"), linked(a["type"]), d))
    ev = [p for p in t["props"] if p["event"]] if f["ret"] == owner + "*" and f["static"] else []
    if ev: outs = [(node(p["name"]), "Exec", p["doc"]["text"]) for p in ev] + outs
    elif f["ret"] != "void":
        k = f"{owner}.{f['name']}.return"
        if k in OVER: used.add(k); f["doc"]["ret"] = OVER[k]
        if not f["doc"]["ret"]: missing.append(k)
        outs.append(("Return Value", linked(f["ret"]), f["doc"]["ret"]))
    for name, R in (("Input", rows), ("Output", outs)):
        if R: o += [f"| {name} | Type | Description |", "| --- | --- | --- |"] + [f"| **{n}** | {ty} | {esc(d)} |" for n, ty, d in R] + [""]
    if f["doc"]["note"]: o += [f"> {esc(f['doc']['note'])}", ""]
    return o + cpp([sig + ";"], t["head"])

def write_props(P, t):
    o = ["| Property | Type | Default | Description |", "| --- | --- | --- | --- |"]
    for p in P:
        lim = [x for x in (f"Unit: {p['unit']}." if p["unit"] else "", f"From {p['min']} to {p['max']}." if p["min"] and p["max"] else (f"At least {p['min']}." if p["min"] else ""),
            {"Read only": "Read only.", "Editor": "Details panel only, not in Blueprint graphs."}.get(p["access"], "")) if x]
        o.append(f"| **{node(p['name'], p['type'] == 'bool')}** | {linked(p['type'])} | {pinvalue(p['def'], p['type']) if p['def'] else ''} | {esc(' '.join([p['doc']['text']] + lim))} |")
    return o + [""] + cpp([f"{p['type']} {p['name']}" .replace("* ", "* ") + (f" = {p['def']}" if p["def"] else "") + ";" for p in P], t["head"])

def write_event(p, a, t):
    o = [f"### {node(p['name'])} {{#{t['name'].lower()}-{p['name'].lower()}}}", "", esc(p["doc"]["text"]), "", "```bp", f"{t['name']}.{p['name']}", "```", ""]
    if a: o += ["| Output | Type |", "| --- | --- |"] + [f"| **{node(n)}** | {linked(ty)} |" for ty, n in a] + [""]
    return o

def main():
    OUT.mkdir(parents=True, exist_ok=True); index = []
    cache = {}; counts = [0, 0]; nodes = {}
    for file, _, heads, names in PAGES:
        for h in heads:
            if h not in cache: cache[h] = parse(h)
        for n in names: LINKS[n] = f"./{file}#{n.lower()}" if len(names) > 1 else f"./{file}"
    for file, title, heads, names in PAGES:
        types, deleg = {}, {}
        for h in heads:
            if h not in cache: cache[h] = parse(h)
            types.update(cache[h][0]); deleg.update(cache[h][1])
        o = ["---", "outline: [2, 3]", "---", "", f"# {title}", "", "<!-- Written by tools/reference.py from the plugin's headers: do not edit by hand. -->", ""]
        for n in names:
            t = types[n]; one = len(names) == 1
            for f in t["funcs"]: nodes[f"{n}.{f['name']}"] = pins(f, t, deleg)
            for p in t["props"]:
                if p["event"] and not n.endswith("Component"): nodes[f"{n}.{p['name']}"] = {"title": f"Bind Event to {node(p['name'])}", "sub": f"Target is {SHOWN[n]}", "kind": "call",
                    "in": [{"n": "", "k": "exec", "c": ""}, {"n": "Target", "k": "object", "c": ""}, {"n": "Event", "k": "delegate", "c": ""}], "out": [{"n": "", "k": "exec", "c": ""}]}
                elif p["event"]: nodes[f"{n}.{p['name']}"] = {"title": f"{node(p['name'])} ({n[1:].removesuffix('Component')})", "sub": "", "kind": "event", "in": [],
                    "out": [{"n": "", "k": "exec", "c": ""}] + [{"n": node(x), "k": bptype(ty)[1], "c": bptype(ty)[2]} for ty, x in deleg.get(p["type"], [])]}
            text = OVER.get(n, t["doc"]["text"]); used.add(n) if n in OVER else None
            if not text and n not in OVER: missing.append(n)
            index.append((file, t, text))
            anchor = n.lower()
            if n != names[0] or len(names) > 1: o += [f"## {SHOWN[n]} {{#{anchor}}}", ""]
            o += [esc(text), "", f"C++: `{n}`", ""]
            if t["values"]:
                o += ["| Value | Description |", "| --- | --- |"] + [f"| **{v[1]}** | {esc(v[2])} |" for v in t["values"]] + [""]
            H = "## " if one or n == names[0] else "### "
            H2 = H if len(names) == 1 or n == names[0] else "### "
            groups = {}
            for p in t["props"]:
                if not p["event"]: groups.setdefault(short(p["cat"]), []).append(p)
            ev = [p for p in t["props"] if p["event"]]
            if groups:
                o += [f"{H2}Properties {{#{anchor}-properties}}", ""]
                for g, P in groups.items():
                    if len(groups) > 1: o += [f"#### {g}", ""]
                    o += write_props(P, t)
            if ev and not any(f["ret"] == n + "*" and f["static"] for f in t["funcs"]):
                o += [f"{H2}Events {{#{anchor}-events}}", ""]
                for p in ev: o += write_event(p, deleg.get(p["type"], []), t)
            fg = {}
            for f in t["funcs"]: fg.setdefault(short(f["cat"]), []).append(f)
            for g, F in fg.items():
                if len(fg) > 1: o += [f"## {g} {{#{anchor}-{g.lower().replace(' ', '-')}}}", ""]
                elif one or n == names[0]: o += ["## Functions", ""] if one else []
                for f in F: o += write_func(f, t)
            counts[0] += len(t["funcs"]); counts[1] += len(t["props"])
        (OUT / f"{file}.md").write_text("\n".join(o), encoding="utf-8", newline="\n")
    o = ["# Blueprint Reference", "", "Every node, property and event of the plugin, as the Blueprint editor shows them. The C++ declaration is folded under each one.", "", "To use the plugin from C++, add `\"CustomDynamicMesh\"` to the dependencies of your module's `Build.cs`.", ""]
    for file, title, _, _ in PAGES:
        o += [f"## {title}", "", "| Type | Description |", "| --- | --- |"]
        for f, t, text in index:
            if f == file: o.append(f"| [{SHOWN[t['name']]}](./{f}#{t['name'].lower() if len([1 for x in index if x[0] == f]) > 1 else ''}) | {esc(re.split(r'(?<=[.]) ', text)[0])} |")
        o.append("")
    (OUT / "index.md").write_text("\n".join(o).replace("#)", ")"), encoding="utf-8", newline="\n")
    (ROOT / "docs" / ".vitepress" / "nodes.json").write_text(json.dumps(nodes, indent=1), encoding="utf-8", newline="\n")
    print(f"{len(PAGES) + 1} pages, {counts[0]} functions, {counts[1]} properties")
    shown = {n for p in PAGES for n in p[3]}; missing[:] = [m for m in missing if m.split(".")[0] in shown]
    if missing: print(f"{len(missing)} without a description:", *missing, sep="\n  ")
    stale = [k for k in OVER if k not in used]
    if stale: print("overrides no member uses any more:", *stale, sep="\n  ")

main()
