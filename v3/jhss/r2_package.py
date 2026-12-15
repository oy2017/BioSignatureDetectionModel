"""Build the files of the second resubmission into jhss/submission_r2/ and report their sizes.

Runs, in order: r2_assemble.py (manuscript_r2.md), r2_supplement_new.py, r2_build_supplement.py and r2_finalize_supplement.py
(supplement_r2_final.md), r2_build_response.py (response_round2.md); then renders each with build_manuscript.py and gives the outputs the
names the journal's system expects:
  original_article_manuscript.docx/.pdf, original_article_figure_legends.docx, Figure_N.jpg (one per main-text figure, 300 dpi, no legend),
  supplementary_material.docx/.pdf, response_to_reviewer_comments.docx/.pdf, cover_letter.docx.
Each document is rendered in its own temporary directory, because build_manuscript.py writes a figure-legends file for any source with
figures and the supplement's would overwrite the main text's. Nothing outside submission_r2/ is written by the rendering.

Stops with an error if a [[TODO: ...]] marker or an unresolved [[...]] tag is left in any of the four sources, unless --draft is given.

Usage: python r2_package.py [--draft]
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "submission_r2"); PY = sys.executable
FIGROOT = os.path.join(os.path.dirname(HERE), "results")


def run(args, env=None):
    r = subprocess.run([PY] + args, cwd=HERE, env={**os.environ, **(env or {})}, capture_output=True, text=True)
    if r.returncode: print(r.stdout[-2000:], r.stderr[-2000:]); sys.exit(f"failed: {' '.join(args)}")
    return r.stdout


def render(src, names):
    """Render src (.md in HERE) to docx and pdf in a temporary directory; copy the outputs listed in names {built name: name in OUT}."""
    with tempfile.TemporaryDirectory() as tmp:
        run(["build_manuscript.py", "both", src], env={"MANUSCRIPT_OUT": tmp})
        for built, final in names.items(): shutil.copy(os.path.join(tmp, built), os.path.join(OUT, final))


def pdf_pages(path, heads):
    from pypdf import PdfReader
    r = PdfReader(path); at = {}
    for i, pg in enumerate(r.pages):
        t = pg.extract_text() or ""
        for h in heads:
            if h not in at and re.search(r"(^|\n)\s*" + re.escape(h), t): at[h] = i + 1
    return len(r.pages), at


def main():
    draft = "--draft" in sys.argv; os.makedirs(OUT, exist_ok=True)
    print(run(["r2_assemble.py"]).split("\n")[0])
    run(["r2_supplement_new.py"]); run(["r2_build_supplement.py"]); print(run(["r2_finalize_supplement.py"] + (["--draft"] if draft else [])).strip().split("\n")[0])
    print(run(["r2_build_response.py"]).strip().split("\n")[-1][:120])
    import json; title = json.load(open(os.path.join(HERE, "r2_numbers.json")))["title"]
    cover = open(os.path.join(HERE, "cover_letter_r2.md"), encoding="utf-8").read().replace("{{TITLE}}", title); open(os.path.join(HERE, "cover_letter_r2_built.md"), "w", encoding="utf-8").write(cover)
    left = {}
    for f in ("manuscript_r2.md", "supplement_r2_final.md", "response_round2.md", "cover_letter_r2_built.md"):
        s = open(os.path.join(HERE, f), encoding="utf-8").read(); left[f] = re.findall(r"\[\[[^\]]*\]\]|\{\{[^}]*\}\}", s)
        print(f"{f}: {len(left[f])} markers left")
    if any(left.values()) and not draft:
        for f, t in left.items(): [print("  ", f, x[:100]) for x in t]
        sys.exit("markers left; nothing rendered (use --draft to render anyway)")
    render("manuscript_r2.md", {"manuscript_r2.docx": "original_article_manuscript.docx", "manuscript_r2.pdf": "original_article_manuscript.pdf", "original_article_figure_legends.docx": "original_article_figure_legends.docx"})
    render("supplement_r2_final.md", {"supplement_r2_final.docx": "supplementary_material.docx", "supplement_r2_final.pdf": "supplementary_material.pdf"})
    render("response_round2.md", {"response_round2.docx": "response_to_reviewer_comments.docx", "response_round2.pdf": "response_to_reviewer_comments.pdf"})
    render("cover_letter_r2_built.md", {"cover_letter_r2_built.docx": "cover_letter.docx"}); os.remove(os.path.join(HERE, "cover_letter_r2_built.md"))
    from PIL import Image
    man = open(os.path.join(HERE, "manuscript_r2.md"), encoding="utf-8").read(); figs = re.findall(r"^!\[Figure (\d+)\]\(([^)]+)\)", man, re.M)
    for old in [f for f in os.listdir(OUT) if re.match(r"Figure_\d+\.jpg$", f)]: os.remove(os.path.join(OUT, old))
    for n, rel in figs: Image.open(os.path.join(FIGROOT, rel)).convert("RGB").save(os.path.join(OUT, f"Figure_{n}.jpg"), quality=95, dpi=(300, 300))
    n, at = pdf_pages(os.path.join(OUT, "original_article_manuscript.pdf"), ["1. Introduction", "3. Results", "4. Discussion", "5. Conclusion", "Acknowledgements", "Abbreviations and notation", "References"])
    end = at.get("Acknowledgements", at.get("References", n))
    print(f"main text PDF: {n} pages; Introduction on page {at.get('1. Introduction')}, Results {at.get('3. Results')}, Discussion {at.get('4. Discussion')}, Conclusion {at.get('5. Conclusion')}, "
          f"Acknowledgements {at.get('Acknowledgements')}, References {at.get('References')}; title page to end of Conclusion = {end} pages")
    ab = re.search(r"## Abstract\n\n(.*?)\n\n", man, re.S); print(f"abstract: {len(ab.group(1).split()) if ab else 0} words; main-text figures exported: {len(figs)}")
    sn, _ = pdf_pages(os.path.join(OUT, "supplementary_material.pdf"), []); rn, _ = pdf_pages(os.path.join(OUT, "response_to_reviewer_comments.pdf"), []); print(f"supplement: {sn} pages; response: {rn} pages")
    print("files in", OUT); [print("  ", f) for f in sorted(os.listdir(OUT))]


if __name__ == "__main__":
    main()
