"""AxiomAI v0.1 - szuk reszhalmaz ellenorzo (jelenetek, go-to-scene, elerhetoseg).
NEM az Axiom hivatalos validatora."""
import json, sys
from pathlib import Path
import yaml

def diag(error_type, severity, source_file, entity_id, message, **extra):
    d = {"errorType": error_type, "severity": severity, "sourceFile": source_file,
         "entityId": entity_id, "message": message}
    d.update(extra)
    return d

def collect_targets(actions):
    out = []
    for a in actions or []:
        if not isinstance(a, dict):
            continue
        args = a.get("arguments") or {}
        if a.get("action") == "go-to-scene" and isinstance(args, dict):
            out.append(args.get("sceneId"))
        if a.get("action") == "multiple" and isinstance(args, dict):
            out += collect_targets(args.get("actions"))
    return out

def empty(module_dir, issues):
    return {"module": str(module_dir), "startScene": None, "sceneCount": 0,
            "endingCandidates": [], "reachableEndings": [], "issues": issues}

def check_module(module_dir):
    module_dir = Path(module_dir)
    issues, scenes, edges = [], {}, {}
    if not module_dir.is_dir():
        return empty(module_dir, [diag("path", "error", str(module_dir), None,
            "A megadott mappa nem letezik. Masold ki az utvonalat az Explorerbol, idezojelek kozott.")])
    mfile = module_dir / "module.yml"
    if not mfile.is_file():
        return empty(module_dir, [diag("path", "error", str(module_dir), None,
            "A mappaban nincs module.yml - nem modulmappa.")])
    start = None
    try:
        start = (yaml.safe_load(mfile.read_text(encoding="utf-8-sig")) or {}).get("startScene")
    except Exception as e:
        issues.append(diag("syntax", "error", "module.yml", None, f"module.yml nem olvashato: {e}"))
    if not start:
        issues.append(diag("schema", "error", "module.yml", None, "Hianyzik a startScene."))

    for f in sorted((module_dir / "scenes").glob("*.yml")):
        name = f"scenes/{f.name}"
        try:
            data = yaml.safe_load(f.read_text(encoding="utf-8-sig"))
        except yaml.YAMLError as e:
            issues.append(diag("syntax", "error", name, None, f"Ervenytelen YAML: {e}"))
            continue
        if not isinstance(data, dict) or not data.get("id"):
            issues.append(diag("schema", "error", name, None, "Hianyzik a jelenet id mezoje."))
            continue
        sid = data["id"]
        if sid in scenes:
            issues.append(diag("schema", "error", name, sid,
                f"Duplikalt jelenetazonosito (mar: {scenes[sid]['file']})."))
            continue
        scenes[sid] = {"file": name, "data": data}
        targets = []
        for ch in data.get("choices") or []:
            targets += [(ch.get("id"), t) for t in collect_targets(ch.get("actions"))]
        edges[sid] = targets

    ids = set(scenes)
    if start and start not in ids:
        issues.append(diag("reference", "error", "module.yml", start,
                           f"A startScene ('{start}') nem letezo jelenetre mutat."))
    for sid, targets in edges.items():
        for choice_id, t in targets:
            if t not in ids:
                issues.append(diag("reference", "error", scenes[sid]["file"], sid,
                    f"A '{choice_id}' valasztas nem letezo jelenetre ('{t}') mutat.",
                    violatedProperty="go-to-scene.sceneId letezik"))
    reach = set()
    if start in ids:
        stack = [start]
        while stack:
            s = stack.pop()
            if s in reach:
                continue
            reach.add(s)
            stack += [t for _, t in edges.get(s, []) if t in ids]
        for sid in sorted(ids - reach):
            issues.append(diag("reachability", "warning", scenes[sid]["file"], sid,
                f"A '{sid}' jelenet a kezdojelenetbol nem erheto el."))
    endings = sorted(s for s in ids if not edges.get(s))
    return {"module": str(module_dir), "startScene": start, "sceneCount": len(ids),
            "endingCandidates": endings,
            "reachableEndings": sorted(e for e in endings if e in reach),
            "issues": issues}

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print('Hasznalat: py src/checker.py "modulmappa"  (szokozos utvonalat idezojelbe tegyel)')
        sys.exit(2)
    rep = check_module(sys.argv[1])
    print(json.dumps(rep, ensure_ascii=False, indent=2))
    sys.exit(1 if any(i["severity"] == "error" for i in rep["issues"]) else 0)
