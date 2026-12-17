"""CLI for ARA 1190."""
import json, sys
from .core import DEMO, analyze, chart_svg

def show(s, lang):
    title = {"pt": "ARA 1190 — Companheiro de Relações Saudáveis (demo, 2026-12-17)",
              "es": "ARA 1190 — Compañero de Relaciones Saludables (demo, 2026-12-17)"}.get(
        lang, "ARA 1190 — Healthy Relationships Companion (demo, 2026-12-17)")
    print(title)
    print(f"{s['done']}/{s['total']} routines done ({s['completion']*100:.0f}%) · {s['total_minutes']} planned minutes/week · spread {s['spread_minutes']} min")
    for name, v in s["by_relationship"].items():
        print(f"- {name:<12} {v['done']}/{v['total']} done · {v['minutes']} min · {v['pending']} pending")
    for o in s["overdue"]:
        print(f"overdue {o['kind']}: {o['relationship']} — {o['task']}")
    if s["next_up"]:
        n = s["next_up"]
        print(f"next up: {n['relationship']} — {n['task']} (weekday {n['weekday']} {n['time']})")
    print(f"suggestion: {s['suggestion']}")
    print("Note: private organizer, not therapy/mediation; if a relationship involves violence or fear, seek specialized local support.")

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = args[args.index("--lang") + 1] if "--lang" in args else "en"
    cmd = args[0] if args else "demo"
    if cmd in ("--version", "version"):
        print("ara1190 1.0.0")
    elif cmd == "demo":
        show(analyze(DEMO), lang)
    elif cmd in ("relationships", "relacoes"):
        with open(args[1], encoding="utf-8") as fh:
            show(analyze(json.load(fh)), lang)
    elif cmd == "grafico":
        out = args[1] if len(args) > 1 else "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(chart_svg())
        print("wrote", out)
    elif cmd == "serve":
        from .server import serve
        serve()
    else:
        print("commands: demo | relationships <file.json> | grafico [out.svg] | serve | --version [--lang en|pt|es]", file=sys.stderr)
        return 2
    return 0
