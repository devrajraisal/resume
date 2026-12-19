# Devraj Raisal — Resume

**Frontend and Full-Stack Developer** · Khairpur, Sindh, Pakistan

[![Build Resume](https://github.com/devrajraisal/resume/actions/workflows/build-resume.yml/badge.svg)](https://github.com/devrajraisal/resume/actions/workflows/build-resume.yml)

**[Download PDF](https://github.com/devrajraisal/resume/releases/latest/download/Devraj_Raisal_Resume.pdf)** ·
**[Web version](https://devrajraisal.github.io/resume/)** ·
**[Plain text / ATS view](resume.txt)** ·
**[Portfolio](https://devrajraisal.dev)** ·
**[GitHub](https://github.com/devrajraisal)**

This repo is my resume as code. One source file, [`resume.json`](resume.json), generates every format, so the PDF, web page and plain-text version can never drift apart:

| Format | File | Use it for |
|---|---|---|
| PDF (ATS-safe, single column) | `Devraj_Raisal_Resume.pdf` from Actions / Releases | Job applications |
| Web resume | [`docs/index.html`](docs/index.html) via GitHub Pages | Sharing a link |
| Plain text | [`resume.txt`](resume.txt) | Checking what an ATS parser reads |
| Markdown | [`resume.md`](resume.md) | Pasting into forms and profiles |
| LaTeX source | [`resume.tex`](resume.tex) | Editing the PDF design |
| Data | [`resume.json`](resume.json) (JSON Resume schema) | Single source of truth |

## How it works

1. Edit `resume.json` (or `resume.tex` for PDF-only wording).
2. Push to `main`. GitHub Actions rebuilds the HTML, TXT, Markdown and PDF.
3. The workflow runs ATS checks: it extracts the PDF text with `pdftotext` and fails the build if my name, email or Experience section does not survive parsing. It also reports the page count.
4. Tag a release (`v1.0.0`, `v1.1.0`, ...) to attach the PDF to a GitHub Release with a permanent download link.

Local build, no dependencies beyond Python 3:

```bash
python3 scripts/build.py   # writes docs/index.html, resume.txt, resume.md
make pdf                   # needs pdfLaTeX locally; Actions does it for you
```

## Design choices (research-backed)

- **Single column, standard headings, real text.** Jake's Resume and sb2nov are the most recommended software-engineer templates because parsers read them cleanly. Two-column and icon-heavy designs (Deedy, Awesome-CV headers) look good to humans and break in ATS software.
- **`\pdfgentounicode=1` in the LaTeX source**, so the PDF text layer maps correctly for parsers.
- **Data separated from design** (the RenderCV / JSON Resume idea): change a fact once in JSON, every format updates.
- **Proof policy:** only verified facts are listed. Every project links to a live demo or code. Certificates in progress are labelled "Currently Studying", never claimed as earned. No phone number or date of birth in this public repo.

Full research notes: [`RESEARCH.md`](RESEARCH.md). Tailoring guide for different roles: [`variants/`](variants/).

---

<!-- RESUME:START -->

# Devraj Raisal

**Frontend and Full-Stack Developer**

Khairpur, Sindh, Pakistan · [raisalengr2developer@gmail.com](mailto:raisalengr2developer@gmail.com)

[GitHub](https://github.com/devrajraisal) · [LinkedIn](https://www.linkedin.com/in/devraj-raisal-208b53288) · [Portfolio](https://devrajraisal.dev) · [Hashnode](https://devrajbuilds.hashnode.dev) · [DEV](https://dev.to/devrajraisal)

## Profile

Final-year B.E. Software Engineering student at MUET SZAB Khairpur (graduating May 2027) and Frontend Developer at Orbixedge, a Karachi-based custom software company working worldwide. Builds complete web products with React, TypeScript and Node.js, including Orbixedge CRM, a live customer, order and dues manager for shops that sell on credit. A B2B sales and marketing background shapes how he builds: for the customer, not only the screenshot. Open to remote paid internships and junior roles.

## Experience

### Frontend Developer — Orbixedge (2025-10 - Present)
- Built and launched Orbixedge CRM, live at orbixedge-crm.vercel.app (React, TypeScript, Vite, Zustand): customers, orders, part payments and a ranked follow-up list for credit-based shops.
- Building Khata Agent, an AI-assisted bookkeeping helper that reads daily khata entries, flags dues and drafts WhatsApp follow-up messages for owner approval. Live demo available.
- Leads Orbixedge Instagram content (@orbixedge): a 20-reel motion series explaining real client systems in plain language.

### Digital Marketer (self-employed) — Freelance (2025-02 - Present)
- Runs Meta Ads campaigns and SEO for small-business clients.

### Development Intern — IMUN (International Model United Nations) (2025-01 - 2025-03)
- Built frontend features and improved pages and flows for an international remote team.

### Sales Consultant — TechBytes Studio (2024-07 - 2024-12)
- B2B sales and lead generation for web and software services; learned how small businesses actually run, which now drives his product decisions.

## Projects

### [Orbixedge CRM](https://orbixedge-crm.vercel.app)
*React, TypeScript, Vite, Zustand*
Live CRM for shops that run on credit: customers, orders, part payments, who owes what, and who to follow up first.

### [Khata Agent](https://khata-agent-demo.vercel.app)
*React, TypeScript, AI-assisted*
AI-assisted bookkeeping helper: reads daily khata entries, works out dues, flags quiet accounts and drafts the follow-up message; the shopkeeper decides.

### [Synthetic Ultra-Low-Field Brain MRI Dataset Generator (Final-Year Project)](https://github.com/devrajraisal/fyp-synthetic-ultralowfield-mri)
*Medical imaging, Synthetic data, U-Net evaluation*
Configurable synthetic low-field MRI datasets for training models without scarce real scans, with controllable conditions, degradation modelling and a U-Net evaluation design (SSIM/PSNR/MAE/NMSE). MUET Group 10, Assistant Group Leader. Supervisor: Engr. Naveed Ahmed Shaikh.

### JobTrail
*React, Express, SQLite, JWT Auth*
Full-stack job application tracker with secure login, a stage pipeline from wishlist to offer, and response-rate statistics.

### CampaignHQ
*React, Express, SQLite*
Marketing campaign analytics with a KPI engine (CTR, CPC, ROAS), CSV metric import, and insights that flag wasted spend.

### AdLens
*React, TypeScript, Vite*
Private, in-browser dashboard that turns an ad campaign CSV into KPIs, insights and charts. Data never leaves the browser.

## Education

**B.E. Software Engineering** — Mehran University of Engineering and Technology (MUET), SZAB Campus Khairpur (2023 - 2027-05), CGPA 3.22 / 4.00 (Semesters 1-6)

## Skills

- **Development:** React, TypeScript, JavaScript, Tailwind CSS, Node.js, Express, REST APIs, SQLite, Python, SQL, Vitest, Git, GitHub, Vercel, Figma
- **Data:** Relational databases, DynamoDB modelling, SQLite
- **Marketing and Sales:** Meta Ads, SEO, Content Strategy, B2B Sales, Lead Generation

## Publications

- [Modelling Shop-Credit Data in DynamoDB: Customers, Orders and Dues from a Real Ledger App](https://devrajbuilds.hashnode.dev/modelling-shop-credit-data-in-dynamodb-customers-orders-and-dues-from-a-real-ledger-app) (Hashnode and DEV, 2026-12-18)
- [I Built a Live CRM as a Final-Year Student: Here Is What Shopkeepers Taught Me](https://devrajbuilds.hashnode.dev/i-built-a-live-crm-as-a-final-year-student-here-is-what-shopkeepers-taught-me) (Hashnode and DEV, 2026-12)

## Community and Recognition

- **Millennium Fellow, Class of 2026** (Millennium Campus Network and UN Academic Impact): Digital-literacy project serving 100+ students in rural Sindh.
- Microsoft Student Ambassadors, Registered Member
- GDG Live Pakistan and GDG Kolachi member
- AWS Builder Center profile (@devrajraisal)
- OpenSSF LFX mentorship applicant (three applications under review, decisions January 2027)
- Winter of Code Social contributor (WorkSphere issue assigned, first PR in progress)
- Preparing for Google Summer of Code 2027

## Currently Studying

- Cisco Introduction to Data Science (6h)
- IBM SkillsBuild AI Fundamentals (10h)
- Saylor Academy MA121 Introduction to Statistics (15h)
- AWS Educate Databases and Storage badges
- University of Helsinki Elements of AI
- MongoDB University Introduction to MongoDB path

## Languages

Sindhi (Native) · Urdu (Fluent) · English (Professional working (degree taught in English))

<!-- RESUME:END -->

---

*Built with a resume-as-code workflow. Template code is MIT licensed; resume content is © Devraj Raisal.*
