"""Rebuild the CV PDF from src/_data/site.yaml:  pip install reportlab pyyaml && python make_cv.py
To use your own CV instead, just overwrite src/assets/Jobayer_Alam_CV.pdf."""
import yaml
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle as S
from reportlab.platypus import SimpleDocTemplate, Paragraph as P, HRFlowable

d = yaml.safe_load(open("src/_data/site.yaml", encoding="utf-8"))
navy = "#172B46"
body = S("b", fontName="Times-Roman", fontSize=11, leading=13.5)
name = S("n", parent=body, fontName="Times-Bold", fontSize=20, leading=24, textColor=navy)
head = S("h", parent=body, fontName="Times-Bold", fontSize=12.5, textColor=navy, spaceBefore=8, spaceAfter=2)
story = []
def line(t, st=body): story.append(P(t, st))
def section(t):
    line(t, head); story.append(HRFlowable(width="100%", thickness=0.6, color="#638B88", spaceAfter=3))
def join(*parts): return ", ".join(escape(x) for x in parts if x)

p, l = d["profile"], d["links"]
line(escape(p["name"]), name)
line(join(p["role"], p["institution"]))
contact = join(l["email"], l["phone"], l["linkedin"])
if contact: line(contact)
section("Research Interests"); line(join(*d["interests"]))
section("Education")
for e in d["education"]: line(f"<b>{escape(e['degree'])}</b>, {join(e['place'], e['period'], e['result'])}")
section("Research")
for x in d["publications"]:
    if x["category"] == "conference": line(f"{escape(x['authors'])}. \u201c{escape(x['title'])}\u201d. {escape(x['venue'])}.")
for r in d["field_research"]: line(f"<b>{escape(r['title'])}</b>, {join(r['org'], r['period'])}")
for title, key in (("Professional Experience", "experience"), ("Leadership", "leadership")):
    section(title)
    for r in d[key]:
        line(f"<b>{escape(r['title'])}</b>, {join(r['org'], r['period'])}")
        for i in r["responsibilities"] + r["achievements"]: line("\u2022 " + escape(i))
section("Conferences, Workshops and Training")
for e in d["engagements"]: line(f"<b>{e['label']}</b>: {escape(e['title'])}" + (f" ({e['date']})" if e["date"] and e["date"] not in e["title"] else ""))
section("Activities")
for a in d["activities"]:
    for i in a["items"]: line("\u2022 " + escape(i))
section("Skills")
for s in d["skills"]: line(f"<b>{escape(s['group'])}</b>: {join(*s['items'])}")
SimpleDocTemplate("src/assets/Jobayer_Alam_CV.pdf", pagesize=A4, leftMargin=50, rightMargin=50, topMargin=40, bottomMargin=40,
                  title=p["name"] + " - CV", author=p["name"]).build(story)
