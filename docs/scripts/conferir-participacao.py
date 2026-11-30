#!/usr/bin/env python3
"""Conferência do Fator de Participação da Sprint 2 (#97).

`coletar` grava um snapshot imutável (git log de origin/main, PRs, commits dos PRs
e reviews) com manifesto e SHA-256. `apurar` lê só o snapshot, sem rede, e calcula
as quatro condições de AVALIACAO.md, seção 3.2, por integrante.
"""

import argparse
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
import hashlib
import json
import math
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[2]
REPO = "AndreMattheus/FrioVax"
FUSO = timezone(timedelta(hours=-3))  # America/Fortaleza, sem horário de verão
INICIO = datetime(2026, 11, 1, tzinfo=FUSO)  # intervalo [INICIO, FIM)
FIM = datetime(2026, 12, 1, tzinfo=FUSO)
PREPARO = datetime(2026, 10, 21, tzinfo=FUSO)  # contribuições preparatórias, à parte
INTEGRANTES = ["arthurFeijo", "biancammedeiros", "leonardonadson", "AndreMattheus"]
# E-mails conhecidos de cada conta; o arquivo do snapshot guarda só o login mapeado.
EMAILS = {
    "72714982+leonardonadson@users.noreply.github.com": "leonardonadson",
    "leonardo.medeiros@agiltec.com": "leonardonadson",
    "120437232+arthurFeijo@users.noreply.github.com": "arthurFeijo",
    "93006697+biancammedeiros@users.noreply.github.com": "biancammedeiros",
    "biancamm0107@gmail.com": "biancammedeiros",
    "andre.mattheusc@gmail.com": "AndreMattheus",
}
# Estados de review que contam: decisão ou parecer submetido. PENDING não foi enviado.
ESTADOS_REVIEW = {"APPROVED", "CHANGES_REQUESTED", "COMMENTED", "DISMISSED"}


def dt(s):
    t = datetime.fromisoformat(s.replace("Z", "+00:00"))
    if t.utcoffset() is None:
        raise ValueError(f"Instante sem fuso: {s}")
    return t


def na_sprint(s):
    return INICIO <= dt(s) < FIM


def no_preparo(s):
    return PREPARO <= dt(s) < INICIO


def semanas():
    """Semanas civis (segunda a domingo) que intersectam [INICIO, FIM)."""
    d = INICIO.date() - timedelta(days=INICIO.date().weekday())
    ultimo = (FIM - timedelta(microseconds=1)).date()
    out = []
    while d <= ultimo:
        fim = d + timedelta(days=6)
        parcial = d < INICIO.date() or fim > ultimo
        out.append({"inicio": d.isoformat(), "fim": fim.isoformat(), "parcial": parcial})
        d += timedelta(days=7)
    return out


def semana(s):
    d = dt(s).astimezone(FUSO).date()
    return (d - timedelta(days=d.weekday())).isoformat()


def rel(p):
    return p.relative_to(ROOT).as_posix() if p.is_relative_to(ROOT) else str(p)


def run(*args):
    return subprocess.run(args, cwd=ROOT, check=True, capture_output=True, text=True).stdout


def gh(path):
    saida = run("gh", "api", "--paginate", "--slurp", path)
    return [x for pagina in json.loads(saida) for x in pagina]


def git_log():
    fmt = "COMMIT%x09%H%x09%aI%x09%aE%x09%cI%x09%P%x09%(trailers:key=Co-authored-by,valueonly,separator=%x2C)"
    commits, atual = [], None
    for linha in run("git", "log", "origin/main", "--no-merges", f"--format={fmt}", "--numstat").splitlines():
        if linha.startswith("COMMIT\t"):
            _, sha, autoria, email, integracao, _pais, co = (linha.split("\t") + [""])[:7]
            atual = {"sha": sha, "autoria": autoria, "integracao": integracao,
                     "autor": EMAILS.get(email.lower(), EMAILS.get(email, "desconhecido")),
                     "coautores": sorted({EMAILS.get(c.split("<")[-1].rstrip(">").strip(), "desconhecido")
                                          for c in co.split(",") if "<" in c}),
                     "adicoes": 0, "remocoes": 0, "binarios": 0}
            commits.append(atual)
        elif linha.strip():
            a, r, _ = linha.split("\t", 2)
            if a == "-":
                atual["binarios"] += 1
            else:
                atual["adicoes"] += int(a)
                atual["remocoes"] += int(r)
    return commits


def coletar(destino):
    instante = datetime.now(timezone.utc)
    pasta = destino / instante.strftime("%Y%m%dT%H%M%SZ")
    pasta.mkdir(parents=True)
    run("git", "fetch", "origin", "--quiet")
    head = run("git", "rev-parse", "origin/main").strip()
    pulls = gh(f"repos/{REPO}/pulls?state=all&base=main&per_page=100")
    resumo = [{"numero": p["number"], "autor": p["user"]["login"], "estado": p["state"],
               "criado": p["created_at"], "fechado": p["closed_at"], "integrado": p["merged_at"],
               "url": p["html_url"]} for p in pulls]
    reviews, commits_pr = {}, {}
    for p in resumo:
        if p["integrado"] or p["estado"] == "open":
            reviews[p["numero"]] = [{"id": r["id"], "revisor": (r.get("user") or {}).get("login"),
                                     "tipo": (r.get("user") or {}).get("type"), "estado": r["state"],
                                     "enviado": r.get("submitted_at"), "url": r["html_url"]}
                                    for r in gh(f"repos/{REPO}/pulls/{p['numero']}/reviews?per_page=100")]
        if p["integrado"]:
            commits_pr[p["numero"]] = [{"sha": c["sha"], "login": (c.get("author") or {}).get("login"),
                                        "email": EMAILS.get(c["commit"]["author"]["email"], "desconhecido"),
                                        "autoria": c["commit"]["author"]["date"]}
                                       for c in gh(f"repos/{REPO}/pulls/{p['numero']}/commits?per_page=100")]
    arquivos = {"git-log.json": git_log(), "pulls.json": resumo,
                "reviews.json": reviews, "commits-pr.json": commits_pr}
    consultas = []
    for nome, dados in arquivos.items():
        b = (json.dumps(dados, ensure_ascii=False, indent=1, sort_keys=True) + "\n").encode()
        (pasta / nome).write_bytes(b)
        consultas.append({"arquivo": nome, "sha256": hashlib.sha256(b).hexdigest(), "registros": len(dados)})
    manifesto = {"instante": instante.isoformat().replace("+00:00", "Z"), "repositorio": REPO,
                 "origin_main": head, "consultas": consultas, "resultado": "completo"}
    (pasta / "manifesto.json").write_text(json.dumps(manifesto, indent=1) + "\n", encoding="utf-8")
    print(rel(pasta))


def ler(pasta):
    m = json.loads((pasta / "manifesto.json").read_text(encoding="utf-8"))
    dados = {}
    for q in m["consultas"]:
        b = (pasta / q["arquivo"]).read_bytes()
        if hashlib.sha256(b).hexdigest() != q["sha256"]:
            raise ValueError(f"Hash divergente: {q['arquivo']}")
        dados[q["arquivo"]] = json.loads(b)
    return m, dados


def apurar(pasta):
    m, d = ler(pasta)
    log, pulls, reviews, commits_pr = d["git-log.json"], d["pulls.json"], d["reviews.json"], d["commits-pr.json"]
    sem = semanas()
    metade = math.ceil(len(sem) / 2)
    main = [c for c in log if na_sprint(c["autoria"])]
    total_main = len(main)
    linhas = {k: sum(c["adicoes"] + c["remocoes"] for c in main if c["autor"] == k) for k in INTEGRANTES}
    total_linhas = sum(c["adicoes"] + c["remocoes"] for c in main)
    integrados = [p for p in pulls if p["integrado"] and na_sprint(p["integrado"])]
    # Commits originais dos PRs integrados na sprint, antes do squash.
    originais = [dict(c, pr=p["numero"]) for p in integrados for c in commits_pr.get(str(p["numero"]), [])
                 if na_sprint(c["autoria"])]
    for c in originais:
        c["autor"] = c["login"] if c["login"] in INTEGRANTES else c["email"]
    total_orig = len(originais)
    autores = {p["numero"]: p["autor"] for p in pulls}
    linhas_out = []
    for k in INTEGRANTES:
        cm = [c for c in main if c["autor"] == k]
        co = [c for c in originais if c["autor"] == k]
        sem_k = sorted({semana(c["autoria"]) for c in cm} | {semana(c["autoria"]) for c in co})
        prs = sorted(p["numero"] for p in integrados if p["autor"] == k)
        revs = sorted({(int(n), r["id"], r["estado"], r["enviado"]) for n, rs in reviews.items() for r in rs
                       if r["revisor"] == k and r["tipo"] != "Bot" and r["estado"] in ESTADOS_REVIEW
                       and r["enviado"] and na_sprint(r["enviado"]) and autores.get(int(n)) != k})
        pct_main = 100 * len(cm) / total_main if total_main else 0
        pct_orig = 100 * len(co) / total_orig if total_orig else 0
        pct_linhas = 100 * linhas[k] / total_linhas if total_linhas else 0
        c1 = pct_main >= 15 or pct_orig >= 15 or pct_linhas >= 15
        c2 = len(sem_k) >= metade
        c3 = bool(prs)
        c4 = bool(revs)
        linhas_out.append({
            "integrante": k,
            "commits_main": len(cm), "pct_commits_main": round(pct_main, 1),
            "commits_originais_prs": len(co), "pct_commits_originais": round(pct_orig, 1),
            "linhas_alteradas_main": linhas[k], "pct_linhas": round(pct_linhas, 1),
            "coautorias_recebidas": sum(1 for c in main if k in c["coautores"] and c["autor"] != k),
            "semanas": sem_k, "prs_integrados": prs,
            "reviews": [{"pr": n, "id": i, "estado": e, "enviado": s} for n, i, e, s in revs],
            "condicoes": {"commits_ou_linhas": c1, "metade_semanas": c2, "pr_integrado": c3, "review": c4},
            "fator": {4: 1.0, 3: .85, 2: .7, 1: .5, 0: 0}[sum([c1, c2, c3, c4])],
        })
    preparo = {k: {"commits_main": sum(1 for c in log if no_preparo(c["autoria"]) and c["autor"] == k),
                   "prs_integrados": sorted(p["numero"] for p in pulls
                                            if p["integrado"] and no_preparo(p["integrado"]) and p["autor"] == k)}
               for k in INTEGRANTES}
    divergencias = [c["sha"][:7] for c in main if not na_sprint(c["integracao"])]
    return {
        "snapshot": rel(pasta), "origin_main": m["origin_main"], "coletado": m["instante"],
        "periodo": {"inicio": INICIO.isoformat(), "fim": FIM.isoformat(), "intervalo": "[inicio, fim)"},
        "semanas": sem, "minimo_semanas": metade,
        "totais": {"commits_main": total_main, "commits_originais_prs": total_orig,
                   "linhas_alteradas_main": total_linhas, "prs_integrados": len(integrados)},
        "desconhecidos": sorted({c["autor"] for c in main + originais if c["autor"] not in INTEGRANTES}),
        "autoria_vs_integracao_divergente": divergencias,
        "integrantes": linhas_out, "preparo_21_31_10": preparo,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("coletar")
    c.add_argument("--destino", type=Path, default=ROOT / "docs/evidencias/sprint-2/participacao")
    a = sub.add_parser("apurar")
    a.add_argument("snapshot", type=Path)
    args = ap.parse_args()
    if args.cmd == "coletar":
        coletar(args.destino.resolve())
    else:
        r = apurar(args.snapshot.resolve())
        saida = args.snapshot / "resultado.json"
        b = (json.dumps(r, ensure_ascii=False, indent=1) + "\n").encode()
        saida.write_bytes(b)
        (args.snapshot / "resultado.sha256").write_text(f"{hashlib.sha256(b).hexdigest()}  resultado.json\n")
        for i in r["integrantes"]:
            print(i["integrante"], f"{sum(i['condicoes'].values())}/4", i["fator"])


if __name__ == "__main__":
    main()
