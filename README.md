# Rattle the Doors

**ServiceNow configuration security, and how to prove your instance holds**

*By Edward Ravn · Part of The ServiceNow Platform Series · December 2026*

[![Text licence: CC BY 4.0](https://img.shields.io/badge/text-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![Code licence: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE-CODE)

<img src="covers/rattle-the-doors.png" alt="Cover of Rattle the Doors" width="300" align="right">

Most ServiceNow breaches and near misses don't come from a missing feature. They come from **configuration**: an access control left open, a public widget, a Script Include that trusted the browser, an AI agent that could do more than the person asking, an integration user with too much, a property changed years ago and never reviewed.

*Rattle the Doors* is a free, open book about those configuration-related vulnerabilities, and about one skill that ties them together: **proving, rather than assuming, that a control holds.** It takes the attacker's techniques and turns them into a defender's test plan, which is what a purple team does. Every chapter comes with a safe way to test the control it describes, a read-only audit script where one helps, common mistakes, a model interview answer, and a security lens that includes physical and building security.

It is written for ServiceNow administrators, developers, platform owners, architects and security staff.

## Read or download

- **PDF:** download it from the [Releases](https://github.com/edwardravn/rattle-the-doors/releases) page. An optional zip archive ("Rattle_the_Doors_Appendix_C.zip") contains the scripts in Appendix C as text files.
- **Source:** the whole book is one Markdown file, [`book/rattle-the-doors.md`](book/rattle-the-doors.md). GitHub renders it, though the coloured callout boxes appear as plain paragraphs marked `:::`, so the PDF is nicer to read.

## What's inside

- **Start here:** about the book, the rules for testing, and ten ideas that run through it
- **Part I: Foundations:** 1. The browser is not a security boundary · 2. Proving it safely: rules of engagement
- **Part II: The client side:** 3. UI policies, client scripts and the console
- **Part III: The front door:** 4. Public pages, portals and widgets · 5. UI pages, UI macros and Jelly
- **Part IV: Access control:** 6. How ACLs can unintentionally grant access · 7. Custom tables and field-level gaps · 8. Inference: counts, Count(er) Strike and the newer ACLs
- **Part V: The call surface:** 9. Client-callable Script Includes and GlideAjax · 10. Scripted REST and the Table API · 11. GraphQL · 12. AI agents and assistants as a call surface
- **Part VI: Roles, properties and the rest:** 13. Roles, elevation and least privilege · 14. System properties and hardening · 15. Keys, certificates and secrets · 16. MID Servers, the ECC queue and listeners · 17. A field guide to other misconfigurations
- **Part VII: The boundaries between controls:** 18. Workflow Studio and privileged automation · 19. UI Builder, workspaces and data resources · 20. Domain separation and cross-domain security · 21. Foundational data and approval integrity · 22. Outbound integrations and server-side request security
- **Part VIII: Putting it together:** 23. Building with AI without reopening the doors · 24. A configuration-security review
- **Part IX: Reference:** Appendix A: How GraphQL queries work · Appendix B: A browser-console proving toolkit · Glossary · Sources and further reading

## Test only what you are authorised to test

This book describes techniques an attacker would use so that a defender can run them first. That only works inside clear rules:

- **Authorisation in writing,** with scope and dates, from the platform owner and the security team.
- **Sub-production where you can:** a cleaned, production-like clone with masked data.
- **Your own test accounts and test records.** Never read, change or export real people's data to prove a point.
- **Prove, do not exploit.** Stop at evidence, record it, and hand the finding to its owner.

Used any other way, the same steps are an attack, and often a crime. The audit scripts in the book are read-only, but their output is a map of your weakest doors: keep it with your security team.

## Accuracy

Product facts, property names, table names and defaults were checked against public ServiceNow documentation and security research in December 2026, when the generally available release family was **Australia** and **Brazil** was arriving. These change often, and many behaviours differ by release, plugin and configuration. **Confirm everything against your own instance before relying on it.** Corrections are very welcome (see [Contributing](CONTRIBUTING.md)).

## Building from source

The PDF and EPUB are built from the Markdown source with [pandoc](https://pandoc.org/).

**Requirements**

- pandoc 3.x
- For the PDF: XeLaTeX from TeX Live (with the `tcolorbox`, `fvextra`, `eso-pic` and `newunicodechar` packages), the **TeX Gyre Termes**, **TeX Gyre Heros** and **DejaVu Sans Mono** fonts, `img2pdf`, and `pdfunite` from poppler-utils
- Optional, to regenerate the cover: Python 3 with Pillow and the TeX Gyre Adventor and Heros fonts

On Debian or Ubuntu, for example:

```bash
sudo apt install pandoc texlive-xetex texlive-latex-extra texlive-fonts-extra \
                 fonts-dejavu-core img2pdf poppler-utils
```

**Build**

```bash
./build.sh          # PDF and EPUB into dist/
./build.sh epub     # EPUB only (needs only pandoc)
./build.sh pdf      # PDF only
python3 tools/make_cover.py covers/rattle-the-doors.png   # optional: regenerate the cover
```

**Repository layout**

| Path | What it is |
|---|---|
| `book/rattle-the-doors.md` | The book (pandoc Markdown, British English) |
| `book/metadata.yaml` | Title, author, date and rights metadata |
| `build/epub.css` | EPUB stylesheet, including the callout boxes |
| `build/preamble.tex`, `build/boxes.lua` | PDF styling: LaTeX callout boxes and a pandoc filter |
| `covers/rattle-the-doors.png` | Cover image |
| `tools/make_cover.py` | Cover generator |
| `build.sh` | Build script; output goes to `dist/` (not committed) |

## Licence

- **Text, cover and images:** © 2026 Edward Ravn (e.ravn@pseudonymic.com), licensed under the [Creative Commons Attribution 4.0 International licence](LICENSE) (CC BY 4.0). You may share and adapt the book, including commercially, provided you give appropriate credit, link to the licence and indicate if you made changes. A suggested credit: *"Rattle the Doors" by Edward Ravn, https://github.com/edwardravn/rattle-the-doors, licensed under CC BY 4.0.*
- **Code:** the code examples in the book, the build script, the pandoc filter, the stylesheets and the cover generator are additionally licensed under the [MIT licence](LICENSE-CODE), so you may use them under either licence.

## Trademarks and disclaimer

ServiceNow and the names of ServiceNow products are trademarks of ServiceNow, Inc. This book is independent: it is not affiliated with, sponsored by or endorsed by ServiceNow. **Harborline Health**, the example company used throughout, and every person and event involving it, are fictional.

The book is provided as is, without warranty of any kind. It is guidance, not a substitute for your own testing, your organisation's policies or professional advice.

## The ServiceNow Platform Series

*Rattle the Doors* refers to the other books in the series, which cover secure platform architecture (*Designing Within the Walls*), governance, risk and compliance (*Show Your Work*), ServiceNow's AI platform (*Trust, but Verify*), performance (*Keeping It Fast*), and the CMDB and foundational data (*Knowing What You Have* and *Data You Can Trust*).

Copyright © 2026 e.ravn@pseudonymic.com
