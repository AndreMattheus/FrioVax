#!/usr/bin/env python3
"""Start date e Finished date dos cartões da milestone Sprint 2 (#97).

Calcula as datas por fontes rastreáveis do GitHub e grava um CSV com a fonte de
cada uma. Só preenche campos vazios; datas já registradas pela equipe são mantidas
e, se divergirem do cálculo, aparecem no CSV. Com `--aplicar`, grava no Project.

- Start date: primeira mudança do cartão para `Em Progresso`. Sem esse evento,
  abertura do PR integrado que fecha a issue (aproximação, como em metricas-02.md).
  Histórias agregadoras sem evento usam a menor Start date das subtarefas.
- Finished date: merge do PR integrado que fecha a issue (DoD com PR integrado).
  Sem PR, data de fechamento como concluída (histórias e itens de processo).
- Issues fechadas como não planejadas e issues abertas não recebem datas.
"""

import argparse
import csv
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[2]
OWNER, REPO, MILESTONE = "AndreMattheus", "FrioVax", 3
PROJECT = "PVT_kwHOCrfrY84Bifhr"
CAMPOS = {"Start date": "PVTF_lAHOCrfrY84BifhrzhhXaYg", "Finished date": "PVTF_lAHOCrfrY84Bifhrzhm-fnY"}
FUSO = timezone(timedelta(hours=-3))  # America/Fortaleza

CONSULTA = """
query($n:Int!){repository(owner:"%s",name:"%s"){issue(number:$n){
 number state stateReason closedAt milestone{number}
 subIssues(first:50){nodes{number}}
 closedByPullRequestsReferences(first:10,includeClosedPrs:true){nodes{number createdAt mergedAt}}
 timelineItems(first:100,itemTypes:[PROJECT_V2_ITEM_STATUS_CHANGED_EVENT]){nodes{
  ... on ProjectV2ItemStatusChangedEvent{createdAt status project{id}}}}
 projectItems(first:5){nodes{id project{id}
  s:fieldValueByName(name:"Start date"){... on ProjectV2ItemFieldDateValue{date}}
  f:fieldValueByName(name:"Finished date"){... on ProjectV2ItemFieldDateValue{date}}}}
}}}""" % (OWNER, REPO)


def gh(*args):
    return json.loads(subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout)


def dia(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(FUSO).date().isoformat()


def numeros():
    issues = gh("api", "--paginate", "--slurp",
                f"repos/{OWNER}/{REPO}/issues?milestone={MILESTONE}&state=all&per_page=100")
    return sorted(i["number"] for p in issues for i in p if "pull_request" not in i)


def calcular():
    dados = {n: gh("api", "graphql", "-F", f"n={n}", "-f", f"query={CONSULTA}")["data"]["repository"]["issue"]
             for n in numeros()}
    linhas = {}
    for n, i in dados.items():
        item = next((x for x in i["projectItems"]["nodes"] if x["project"]["id"] == PROJECT), None)
        prs = [p for p in i["closedByPullRequestsReferences"]["nodes"] if p["mergedAt"]]
        mov = sorted(e["createdAt"] for e in i["timelineItems"]["nodes"]
                     if e.get("status") == "Em Progresso" and e["project"]["id"] == PROJECT)
        l = {"issue": n, "estado": f"{i['state']}/{i['stateReason']}", "item": item and item["id"],
             "start_atual": item and (item["s"] or {}).get("date"),
             "finished_atual": item and (item["f"] or {}).get("date"),
             "subissues": [s["number"] for s in i["subIssues"]["nodes"]]}
        if mov:
            l["start"], l["fonte_start"] = dia(mov[0]), f"Em Progresso em {mov[0]}"
        elif prs:
            p = min(prs, key=lambda p: p["createdAt"])
            l["start"], l["fonte_start"] = dia(p["createdAt"]), f"aproximação: abertura do PR #{p['number']} em {p['createdAt']}"
        if prs:
            p = max(prs, key=lambda p: p["mergedAt"])
            l["finished"], l["fonte_finished"] = dia(p["mergedAt"]), f"merge do PR #{p['number']} em {p['mergedAt']}"
        elif i["stateReason"] == "COMPLETED":
            l["finished"], l["fonte_finished"] = dia(i["closedAt"]), f"fechamento como concluída em {i['closedAt']}"
        linhas[n] = l
    for l in linhas.values():  # histórias: menor início das subtarefas
        if "start" not in l and l["subissues"]:
            ini = [(linhas[s].get("start_atual") or linhas[s].get("start"), s) for s in l["subissues"] if s in linhas]
            ini = [x for x in ini if x[0]]
            if ini:
                d, s = min(ini)
                l["start"], l["fonte_start"] = d, f"menor Start date das subtarefas (#{s})"
    for l in linhas.values():
        if l["estado"] != "CLOSED/COMPLETED":
            for k in ("start", "finished"):
                l.pop(k, None)
            l["fonte_start"] = l["fonte_finished"] = f"sem datas: {l['estado']}"
    return [linhas[n] for n in sorted(linhas)]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--saida", type=Path, default=ROOT / "docs/evidencias/sprint-2/datas-project.csv")
    ap.add_argument("--aplicar", action="store_true")
    a = ap.parse_args()
    linhas = calcular()
    cab = ["issue", "estado", "start_atual", "start_calculado", "fonte_start", "start_aplicado",
           "finished_atual", "finished_calculado", "fonte_finished", "finished_aplicado"]
    with a.saida.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cab)
        for l in linhas:
            aplicar = {}
            for campo, chave in (("Start date", "start"), ("Finished date", "finished")):
                if l.get(chave) and not l[f"{chave}_atual"] and l["item"]:
                    aplicar[campo] = l[chave]
            if a.aplicar:
                for campo, data in aplicar.items():
                    gh("api", "graphql", "-f", "query=mutation($p:ID!,$i:ID!,$f:ID!,$d:Date!){"
                       "updateProjectV2ItemFieldValue(input:{projectId:$p,itemId:$i,fieldId:$f,value:{date:$d}})"
                       "{projectV2Item{id}}}", "-f", f"p={PROJECT}", "-f", f"i={l['item']}",
                       "-f", f"f={CAMPOS[campo]}", "-f", f"d={data}")
            w.writerow([l["issue"], l["estado"], l["start_atual"] or "", l.get("start", ""), l.get("fonte_start", ""),
                        aplicar.get("Start date", ""), l["finished_atual"] or "", l.get("finished", ""),
                        l.get("fonte_finished", ""), aplicar.get("Finished date", "")])
    print(a.saida)


if __name__ == "__main__":
    main()
