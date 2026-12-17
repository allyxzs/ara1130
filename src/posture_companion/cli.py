import argparse
import json
import sys

from .core import REGIONS, analyze, chart_svg, demo_records
from .server import serve

TEXT = {
    "en": {
        "title": "ARA 1130 — Posture Companion (demo, 2026-12-17)",
        "days": "days", "adherence": "adherence", "checks": "checks",
        "breaks": "breaks", "streak": "streak", "score": "care score",
        "region": {"neck": "neck", "shoulders": "shoulders",
                   "back": "back", "hips": "hips"},
        "discomfort": "discomfort avg", "trend": "trend",
        "sitting": "sitting avg", "min_day": "min/day",
        "reminder": "suggested reminder every", "minutes": "min",
        "break_of": "break of", "recommendations": "recommendations",
        "limits": "Not medical advice or diagnosis. Persistent pain, tingling, "
                  "weakness or worsening pain: see a health professional.",
    },
    "pt": {
        "title": "ARA 1130 — Companheiro de Postura (demo, 2026-12-17)",
        "days": "dias", "adherence": "adesão", "checks": "checks",
        "breaks": "pausas", "streak": "sequência", "score": "índice de cuidado",
        "region": {"neck": "pescoço", "shoulders": "ombros",
                   "back": "costas", "hips": "quadril"},
        "discomfort": "desconforto médio", "trend": "tendência",
        "sitting": "sentado médio", "min_day": "min/dia",
        "reminder": "lembrete sugerido a cada", "minutes": "min",
        "break_of": "pausa de", "recommendations": "recomendações",
        "limits": "Não é aconselhamento médico nem diagnóstico. Dor persistente, "
                  "formigamento, fraqueza ou dor que piora: procure um "
                  "profissional de saúde.",
    },
    "es": {
        "title": "ARA 1130 — Compañero de Postura (demo, 2026-12-17)",
        "days": "días", "adherence": "adherencia", "checks": "controles",
        "breaks": "pausas", "streak": "racha", "score": "índice de cuidado",
        "region": {"neck": "cuello", "shoulders": "hombros",
                   "back": "espalda", "hips": "cadera"},
        "discomfort": "malestar medio", "trend": "tendencia",
        "sitting": "sentado medio", "min_day": "min/día",
        "reminder": "recordatorio sugerido cada", "minutes": "min",
        "break_of": "pausa de", "recommendations": "recomendaciones",
        "limits": "No es consejo médico ni diagnóstico. Dolor persistente, "
                  "hormigueo, debilidad o dolor que empeora: consulta a un "
                  "profesional de salud.",
    },
}


def show(summary, lang="en"):
    t = TEXT.get(lang, TEXT["en"])
    print(t["title"])
    print(f"{summary['days']} {t['days']} ({summary['from']}..{summary['to']}) · "
          f"{t['adherence']} {summary['adherence_pct']}% "
          f"({t['checks']} {summary['check_adherence_pct']}% · "
          f"{t['breaks']} {summary['break_adherence_pct']}%) · "
          f"{t['streak']} {summary['streak_days']}d · "
          f"{t['score']} {summary['care_score']}")
    for region in REGIONS:
        r = summary["regions"][region]
        print(f"- {t['region'][region]:<10} {r['done']}/{r['days']}  "
              f"{r['pct']}%  [{r['status']}]")
    d = summary["discomfort"]
    s = summary["suggestion"]
    print(f"{t['discomfort']} {d['average']}/10 · {t['trend']} {d['trend']} "
          f"({d['delta']:+}) · {t['sitting']} "
          f"{summary['sitting']['average_minutes']} {t['min_day']}")
    print(f"{t['reminder']} {s['reminder_every_minutes']} {t['minutes']} · "
          f"{t['break_of']} {s['break_minutes']} {t['minutes']}")
    print(f"{t['recommendations']}: {', '.join(summary['recommendations'])}")
    print(t["limits"])


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1130 1.0.0")
        return 0
    parser = argparse.ArgumentParser(prog="ara1130")
    parser.add_argument("cmd", nargs="?", default="demo",
                        choices=["demo", "postura", "grafico", "serve"])
    parser.add_argument("arg", nargs="?")
    parser.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    args = parser.parse_args(argv)
    if args.cmd == "demo":
        show(analyze(demo_records()), args.lang)
        return 0
    if args.cmd == "postura":
        if not args.arg:
            print("usage: ara1130 postura exemplo/registros.json", file=sys.stderr)
            return 2
        with open(args.arg, encoding="utf-8") as fh:
            data = json.load(fh)
        records = data["records"] if isinstance(data, dict) else data
        show(analyze(records), args.lang)
        return 0
    if args.cmd == "grafico":
        out = args.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(chart_svg(demo_records()))
        print("wrote", out)
        return 0
    if args.cmd == "serve":
        serve()
        return 0
    return 2
