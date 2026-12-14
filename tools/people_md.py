"""Assemble analysis/people.md (roles and profiles, English and Russian) from analysis/people.json (profiles written
from the digests of tools/people_digest.py) and analysis/participants.json (numbers).

Usage: python tools/people_md.py
"""
import json
from pathlib import Path

A = Path(__file__).resolve().parent.parent / "analysis"


def main():
    prof = {p["name"]: p for p in json.load(open(A / "people.json", encoding="utf-8"))}
    stats = json.load(open(A / "participants.json", encoding="utf-8"))["people"]
    L = ["# People of the X-Ray VSS archive / Участники архива VSS X-Ray", "",
         "Roles and profiles are written from each person's commit messages and statistics "
         "(`tools/people_digest.py`, `tools/participant_stats.py`); people are known only by their VSS logins. "
         "Commits exclude Visual Studio probe check-ins. / Роли и профили написаны по описаниям коммитов и "
         "статистике каждого; люди известны только по логинам VSS.", "",
         "| # | Login | Role | Роль | Period | Commits | Main area |", "|---:|---|---|---|---|---:|---|"]
    for i, s in enumerate(stats, 1):
        p = prof.get(s["name"], {})
        L.append(f"| {i} | [{s['name']}](#{s['name'].lower().replace(' ', '-')}) | {p.get('role_en', '')} | "
                 f"{p.get('role_ru', '')} | {p.get('period', '')} | {s['commits']} | {s['main_area']} |")
    for s in stats:
        p = prof.get(s["name"])
        if not p:
            continue
        L += ["", f"## {s['name']}", "",
              f"**{p['role_en']}** / **{p['role_ru']}** · {p['period']} · {s['commits']} commits ({s['share']} %) · "
              f"{s['active_months']} active months · official builds touched: {s['builds']['count']}", "",
              p["profile_en"], "", p["profile_ru"], ""]
        for w in p.get("main_works", []):
            L.append(f"- {w['when']}: {w['en']} / {w['ru']}")
    (A / "people.md").write_text("\n".join(L) + "\n", "utf-8", newline="\n")
    print(len(prof), "profiles -> people.md")


if __name__ == "__main__":
    main()
