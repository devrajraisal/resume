# Research: what the best resume repos do (19 Dec 2026)

Built for Devraj Raisal. Goal: a resume repo that a recruiter, an ATS parser,
and a phone-only student can all use without friction.

## The landscape

| Repo / project | Type | Signal | Lesson |
|---|---|---|---|
| `jakegut/resume` (Jake's Resume) | LaTeX template, MIT | Most recommended SWE template on r/cscareerquestions and r/EngineeringResumes; parsed 98/98 in an independent ATS parse test | Single column, standard headings, tight spacing, `\pdfgentounicode=1` so the PDF text layer is machine readable |
| `sb2nov/resume` | LaTeX template, MIT | ~7k stars, ~1.9k forks; Jake's is a refinement of it | One page, one column, text reads top to bottom with nothing to reorder |
| `posquit0/Awesome-CV` | LaTeX template | ~28.7k stars, most popular by stars | Looks excellent, but icon headers and soft-hyphen date encoding cost it ATS points (53/98 in the same parse test). Popularity is not parse safety |
| `deedy/Deedy-Resume` | Two-column LaTeX | ~5k stars | Two asymmetric columns fail ATS parsing. Human-only design |
| RenderCV | YAML-as-code CLI, MIT | ~17.7k stars | Separate career data from presentation; generate PDF from structured data |
| Reactive Resume | GUI builder, MIT | ~44k stars | Great editor, but a hosted app is not a version-controlled source of truth |
| JSON Resume | JSON schema + themes | Community standard schema | One `resume.json` can render HTML, PDF, TXT and Markdown |
| Resume-as-code repos (e.g. JSON -> LaTeX -> PDF with Actions) | Git workflow | Edit JSON, push, Actions compiles PDF and attaches it to a Release | Zero local setup; works from a phone browser editor |

Sources checked 19 Dec 2026: ATS template comparisons (atsresumeai, mirrai.careers,
resumematcher.fyi open-source builder survey with GitHub API star counts), an
independent parse test of Jake's vs Awesome-CV vs moderncv (dev.to), and
resume-as-code workflow write-ups (JSON -> Jinja2/LaTeX -> PDF via GitHub Actions;
versioning-your-resume-like-code guide with page-count and `pdftotext` ATS checks).

## Decisions for this repo

1. **PDF design = Jake's / sb2nov pattern.** Single column, standard section
   names (Profile, Experience, Projects, Education, Technical Skills), real
   text only, no icons, no tables for layout, `\pdfgentounicode=1`.
2. **Source of truth = `resume.json`** (JSON Resume schema). A stdlib-only
   Python script renders HTML, TXT and Markdown from it, so edits made on a
   phone in the GitHub web editor still rebuild everything in CI.
3. **CI does the heavy lifting.** GitHub Actions compiles the LaTeX PDF,
   extracts its text with `pdftotext`, and fails if name/email/Experience do
   not survive parsing. It reports page count and uploads artifacts. Releases
   carry the permanent PDF download link; GitHub Pages serves the web version.
4. **README is the resume.** Recruiters landing on the repo read the full
   resume immediately, with download links at the top. The README resume
   section is generated from `resume.json` between markers, so it cannot drift.
5. **Honesty rules baked in.** Only verified facts; every project links to a
   live demo or code; in-progress certificates are labelled "Currently
   Studying"; no phone number or date of birth in the public repo; no invented
   metrics. A private application copy can add phone details when a form asks.
6. **Tailoring without chaos.** `variants/` holds per-track emphasis notes
   (frontend, full-stack, master's/research). For a specific application, tag
   the commit (`app/<company>-<date>`) so the exact sent version is recoverable.

## What was deliberately not copied

- Awesome-CV's icon header and color blocks: ATS risk, and Devraj's audience
  includes strict portals (universities, Erasmus Mundus) where plain wins.
- Two-column layouts: parse order breaks.
- A GUI builder as the source of truth: not diffable, not phone-friendly
  offline, and exports drift from the repo.
- AI auto-tailoring that rewrites bullets: useful later, but dates, employers
  and titles must stay immutable and human-approved. This repo keeps judgment
  with the owner and automates only formatting.
