"""Build response_round2.md from response_round2_src.md: the reviewer's paragraphs are inserted verbatim from decision_2026-12-13.md
({{R0}} to {{R13}}), the title and the table and figure numbers come from r2_numbers.json (written by r2_assemble.py).
Usage: python r2_assemble.py; python r2_build_response.py; then python build_manuscript.py docx response_round2.md"""
import json
import os
import re

os.chdir(os.path.dirname(os.path.abspath(__file__)))
D = open("decision_2026-12-13.md").read(); N = json.load(open("r2_numbers.json")); S = open("response_round2_src.md").read()
P = {int(k): v.strip() for k, v in re.findall(r"\*\*\[R(\d+)\]\*\* (.+?)(?=\n\n\*\*\[R|\Z)", D, re.S)}
P[13] = P[13].replace("\n\n", "\"*\n\n*\"")          # the closing paragraph is quoted with R13
for k, v in P.items(): S = S.replace("{{R%d}}" % k, v)
S = S.replace("{{TITLE}}", N["title"]); S = re.sub(r"\{\{(Table|Figure):([^}]+)\}\}", lambda m: f"{m.group(1)} {N[m.group(1)].get(m.group(2), '[' + m.group(2) + ']')}", S)
left = re.findall(r"\{\{[^}]+\}\}", S); todo = re.findall(r"\[\[TODO[^\]]*\]\]", S); open("response_round2.md", "w").write(S)
print("response_round2.md:", len(S.split()), "words;", len(left), "unfilled placeholders", left, ";", len(todo), "TODOs")
