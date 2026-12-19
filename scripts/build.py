#!/usr/bin/env python3
"""Build web, text and markdown resumes from resume.json.

Stdlib only, so it runs anywhere: GitHub Actions, Codespaces, or a phone
browser editor followed by CI. One source of truth, every format stays in sync.
"""
import html
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "resume.json").read_text(encoding="utf-8"))


def esc(text):
    return html.escape(str(text or ""))


def date_range(item):
    start = item.get("startDate", "")
    end = item.get("endDate", "Present")
    return f"{start} - {end}" if start else end


def build_html():
    b = DATA["basics"]
    profiles = " &middot; ".join(
        f'<a href="{esc(p["url"])}">{esc(p["network"])}</a>' for p in b.get("profiles", [])
    )
    work = ""
    for job in DATA.get("work", []):
        highlights = "".join(f"<li>{esc(h)}</li>" for h in job.get("highlights", []))
        work += f"""
        <article>
          <div class="row"><h3>{esc(job['position'])}</h3><span>{esc(date_range(job))}</span></div>
          <p class="org">{esc(job['name'])} &middot; {esc(job.get('location',''))}</p>
          <ul>{highlights}</ul>
        </article>"""
    projects = ""
    for p in DATA.get("projects", []):
        link = f' &middot; <a href="{esc(p["url"])}">Live / Code</a>' if p.get("url") else ""
        projects += f"""
        <article>
          <h3>{esc(p['name'])}{link}</h3>
          <p class="tech">{esc(', '.join(p.get('keywords', [])))}</p>
          <p>{esc(p.get('description',''))}</p>
        </article>"""
    skills = "".join(
        f"<p><strong>{esc(s['name'])}:</strong> {esc(', '.join(s.get('keywords', [])))}</p>"
        for s in DATA.get("skills", [])
    )
    edu = ""
    for e in DATA.get("education", []):
        edu += f"""
        <article>
          <div class="row"><h3>{esc(e['studyType'])} {esc(e['area'])}</h3><span>{esc(date_range(e))}</span></div>
          <p class="org">{esc(e['institution'])} &middot; {esc(e.get('score',''))}</p>
          <p class="tech">Relevant coursework: {esc(', '.join(e.get('courses', [])))}</p>
        </article>"""
    pubs = "".join(
        f'<li><a href="{esc(p["url"])}">{esc(p["name"])}</a> ({esc(p["publisher"])}, {esc(p["releaseDate"])})</li>'
        for p in DATA.get("publications", [])
    )
    awards = "".join(
        f"<li><strong>{esc(a['title'])}</strong> ({esc(a['awarder'])}): {esc(a['summary'])}</li>"
        for a in DATA.get("awards", [])
    )
    community = "".join(f"<li>{esc(c)}</li>" for c in DATA.get("x-community", []))
    studying = "".join(f"<li>{esc(s)}</li>" for s in DATA.get("x-studying", []))
    languages = " &middot; ".join(
        f"{esc(l['language'])} ({esc(l['fluency'])})" for l in DATA.get("x-languages", [])
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(b['name'])} - {esc(b['label'])}</title>
<meta name="description" content="{esc(b['summary'][:160])}">
<style>
  :root {{ --ink:#14213d; --accent:#0b6e99; --muted:#5b6b82; --line:#d9e2ec; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family: "Segoe UI", system-ui, -apple-system, Arial, sans-serif; color:var(--ink); background:#f4f7fa; }}
  main {{ max-width:860px; margin:32px auto; background:#fff; padding:48px 56px; box-shadow:0 8px 32px rgba(20,33,61,.08); }}
  h1 {{ margin:0; font-size:34px; letter-spacing:.5px; }}
  .label {{ color:var(--accent); font-weight:700; margin:6px 0 10px; font-size:18px; }}
  .contact, .profiles {{ color:var(--muted); font-size:14px; }}
  a {{ color:var(--accent); text-decoration:none; }} a:hover {{ text-decoration:underline; }}
  h2 {{ font-size:15px; text-transform:uppercase; letter-spacing:1.6px; border-bottom:2px solid var(--accent); padding-bottom:5px; margin:30px 0 14px; }}
  h3 {{ margin:0 0 2px; font-size:16px; }}
  .row {{ display:flex; justify-content:space-between; gap:16px; align-items:baseline; }}
  .row span {{ color:var(--muted); font-size:13px; white-space:nowrap; }}
  .org {{ color:var(--muted); margin:0 0 6px; font-size:14px; }}
  .tech {{ color:var(--accent); font-size:13px; margin:0 0 4px; }}
  p, li {{ font-size:14.5px; line-height:1.55; }}
  ul {{ margin:6px 0 14px; padding-left:20px; }}
  article {{ margin-bottom:16px; }}
  .actions {{ display:flex; gap:10px; flex-wrap:wrap; margin:18px 0 4px; }}
  .btn {{ border:1px solid var(--accent); padding:8px 14px; border-radius:8px; font-weight:600; font-size:14px; }}
  .btn.primary {{ background:var(--accent); color:#fff; }}
  footer {{ color:var(--muted); font-size:12.5px; margin-top:36px; border-top:1px solid var(--line); padding-top:12px; }}
  @media (max-width:640px) {{ main {{ margin:0; padding:28px 20px; }} .row {{ flex-direction:column; gap:0; }} }}
  @media print {{ body {{ background:#fff; }} main {{ box-shadow:none; margin:0; max-width:none; padding:12mm; }} .actions {{ display:none; }} a {{ color:var(--ink); }} }}
</style>
</head>
<body>
<main>
  <h1>{esc(b['name'])}</h1>
  <p class="label">{esc(b['label'])}</p>
  <p class="contact">{esc(b['location']['city'])}, {esc(b['location']['region'])}, Pakistan &middot; <a href="mailto:{esc(b['email'])}">{esc(b['email'])}</a></p>
  <p class="profiles">{profiles}</p>
  <div class="actions">
    <a class="btn primary" href="../Devraj_Raisal_Resume.pdf">Download PDF</a>
    <a class="btn" href="https://github.com/devrajraisal/resume">Resume repo (source)</a>
    <a class="btn" href="../resume.txt">Plain text (ATS view)</a>
  </div>
  <h2>Profile</h2>
  <p>{esc(b['summary'])}</p>
  <h2>Experience</h2>{work}
  <h2>Projects</h2>{projects}
  <h2>Education</h2>{edu}
  <h2>Skills</h2>{skills}
  <h2>Publications</h2><ul>{pubs}</ul>
  <h2>Community and Recognition</h2><ul>{awards}{community}</ul>
  <h2>Currently Studying</h2><ul>{studying}</ul>
  <h2>Languages</h2><p>{languages}</p>
  <footer>Built from resume.json in the resume repo. Every claim links to live proof. Certificates in progress are labelled as studying, never as earned.</footer>
</main>
</body>
</html>
"""


def build_txt():
    b = DATA["basics"]
    lines = [
        b["name"].upper(),
        b["label"],
        f"{b['location']['city']}, {b['location']['region']}, Pakistan | {b['email']}",
        " | ".join(p["url"] for p in b.get("profiles", [])),
        "",
        "PROFILE",
        b["summary"],
        "",
        "EXPERIENCE",
    ]
    for job in DATA.get("work", []):
        lines.append(f"{job['position']} - {job['name']} ({date_range(job)})")
        lines += [f"- {h}" for h in job.get("highlights", [])]
        lines.append("")
    lines.append("PROJECTS")
    for p in DATA.get("projects", []):
        lines.append(f"{p['name']} [{', '.join(p.get('keywords', []))}] {p.get('url','')}")
        lines.append(p.get("description", ""))
        lines.append("")
    lines.append("EDUCATION")
    for e in DATA.get("education", []):
        lines.append(f"{e['studyType']} {e['area']} - {e['institution']} ({date_range(e)}), {e.get('score','')}")
    lines += ["", "SKILLS"]
    for s in DATA.get("skills", []):
        lines.append(f"{s['name']}: {', '.join(s.get('keywords', []))}")
    lines += ["", "PUBLICATIONS"]
    for p in DATA.get("publications", []):
        lines.append(f"- {p['name']} ({p['publisher']}, {p['releaseDate']}) {p['url']}")
    lines += ["", "COMMUNITY AND RECOGNITION"]
    for a in DATA.get("awards", []):
        lines.append(f"- {a['title']} ({a['awarder']}): {a['summary']}")
    lines += [f"- {c}" for c in DATA.get("x-community", [])]
    lines += ["", "CURRENTLY STUDYING"]
    lines += [f"- {s}" for s in DATA.get("x-studying", [])]
    lines += ["", "LANGUAGES", " | ".join(f"{l['language']} ({l['fluency']})" for l in DATA.get("x-languages", []))]
    return "\n".join(lines) + "\n"


def build_readme_resume():
    b = DATA["basics"]
    out = [f"# {b['name']}", "", f"**{b['label']}**", "",
           f"{b['location']['city']}, {b['location']['region']}, Pakistan · [{b['email']}](mailto:{b['email']})", "",
           " · ".join(f"[{p['network']}]({p['url']})" for p in b.get("profiles", [])), "",
           "## Profile", "", b["summary"], "", "## Experience", ""]
    for job in DATA.get("work", []):
        out.append(f"### {job['position']} — {job['name']} ({date_range(job)})")
        out += [f"- {h}" for h in job.get("highlights", [])]
        out.append("")
    out.append("## Projects\n")
    for p in DATA.get("projects", []):
        title = f"[{p['name']}]({p['url']})" if p.get("url") else p["name"]
        out.append(f"### {title}")
        out.append(f"*{', '.join(p.get('keywords', []))}*")
        out.append(p.get("description", ""))
        out.append("")
    out.append("## Education\n")
    for e in DATA.get("education", []):
        out.append(f"**{e['studyType']} {e['area']}** — {e['institution']} ({date_range(e)}), {e.get('score','')}")
    out.append("\n## Skills\n")
    for s in DATA.get("skills", []):
        out.append(f"- **{s['name']}:** {', '.join(s.get('keywords', []))}")
    out.append("\n## Publications\n")
    for p in DATA.get("publications", []):
        out.append(f"- [{p['name']}]({p['url']}) ({p['publisher']}, {p['releaseDate']})")
    out.append("\n## Community and Recognition\n")
    for a in DATA.get("awards", []):
        out.append(f"- **{a['title']}** ({a['awarder']}): {a['summary']}")
    out += [f"- {c}" for c in DATA.get("x-community", [])]
    out.append("\n## Currently Studying\n")
    out += [f"- {s}" for s in DATA.get("x-studying", [])]
    out.append("\n## Languages\n")
    out.append(" · ".join(f"{l['language']} ({l['fluency']})" for l in DATA.get("x-languages", [])))
    return "\n".join(out) + "\n"


def main():
    (ROOT / "docs" / "index.html").write_text(build_html(), encoding="utf-8")
    (ROOT / "resume.txt").write_text(build_txt(), encoding="utf-8")
    resume_md = build_readme_resume()
    (ROOT / "resume.md").write_text(resume_md, encoding="utf-8")
    # Keep the README resume section in sync between its markers.
    readme_path = ROOT / "README.md"
    if readme_path.exists():
        readme = readme_path.read_text(encoding="utf-8")
        start, end = "<!-- RESUME:START -->", "<!-- RESUME:END -->"
        if start in readme and end in readme:
            head, rest = readme.split(start, 1)
            _, tail = rest.split(end, 1)
            readme_path.write_text(f"{head}{start}\n\n{resume_md}\n{end}{tail}", encoding="utf-8")
    # ATS sanity checks: name, email and key sections must survive plain text.
    txt = (ROOT / "resume.txt").read_text(encoding="utf-8")
    for needle in ["DEVRAJ RAISAL", DATA["basics"]["email"], "EXPERIENCE", "PROJECTS", "EDUCATION"]:
        if needle not in txt:
            print(f"ATS CHECK FAILED: missing {needle}", file=sys.stderr)
            return 1
    print("Built docs/index.html, resume.txt, resume.md. ATS text check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
