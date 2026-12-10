# -*- coding: utf-8 -*-
"""Generate CV_HaVanDung_{vi,en,ja}.tex from the shared content modules."""
import io, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cvdata import CONTACT, LABELS, NAME, TITLE, SUMMARY, exp
from cvdata2 import projects, EDU, ACH, SKILLS, LANGS

MAIN = {"vi": "Inter", "en": "Inter", "ja": "Noto Sans CJK JP"}

PREAMBLE = r"""\documentclass[10pt,a4paper]{article}
\usepackage[top=1.05cm,bottom=1.15cm,left=1.15cm,right=1.15cm]{geometry}
\usepackage{fontspec}
\usepackage{enumitem}
\usepackage{titlesec}
\usepackage{xcolor}
\usepackage{hyperref}
\usepackage{fancyhdr}
\usepackage{lastpage}
\usepackage{microtype}

\setmainfont{@@MAINFONT@@}[Ligatures=TeX]
@@CJK@@

\definecolor{ink}{HTML}{14192A}
\definecolor{accent}{HTML}{3B3BB5}
\definecolor{muted}{HTML}{5A657A}
\definecolor{rule}{HTML}{C9D1DE}

\hypersetup{colorlinks=true, urlcolor=accent, linkcolor=accent,
  pdftitle={@@PDFTITLE@@}, pdfauthor={Ha Van Dung}}

\setlength{\parindent}{0pt}\setlength{\parskip}{0pt}
\setlength{\emergencystretch}{3em}
\raggedbottom \raggedright
\color{ink}
\linespread{1.04}

\pagestyle{fancy}\fancyhf{}
\renewcommand{\headrulewidth}{0pt}\renewcommand{\footrulewidth}{0.3pt}
\fancyfoot[L]{\scriptsize\color{muted}Ha Van Dung \textbar{} Fullstack Engineer, AI Applications}
\fancyfoot[R]{\scriptsize\color{muted}@@PAGE@@ \thepage/\pageref*{LastPage}}
\setlength{\footskip}{16pt}

\titleformat{\section}{\normalsize\bfseries\color{accent}}{}{0pt}{}
  [{\vspace{1.5pt}\color{rule}\titlerule[0.6pt]}]
\titlespacing*{\section}{0pt}{13pt}{5pt}

% Gap between two entries inside a section. Entries are dense blocks, so they
% need clearly more air between them than between their own lines, otherwise
% one project runs straight into the next.
\newcommand{\blockgap}{\vspace{8pt}}

\newcommand{\entry}[4]{%
  \textbf{#1}\hfill\textbf{\color{muted}\small #3}\par\vspace{1pt}
  {\color{accent}\small #2}\hfill{\color{muted}\scriptsize #4}\par\vspace{2.5pt}}
\newcommand{\stackline}[2]{{\scriptsize\color{muted}\textbf{#1:} #2}\par\vspace{2pt}}
\newenvironment{pts}{\begin{itemize}[leftmargin=12pt,label=\textcolor{accent}{\scriptsize\textbullet},
  itemsep=2.2pt,topsep=3pt,parsep=0pt,partopsep=0pt]}{\end{itemize}}
"""

CJK_EXTRA = r"""\XeTeXlinebreaklocale "ja"
\XeTeXlinebreakskip = 0pt plus 1pt minus 0.1pt"""


def build(lang):
    L, lab = lang, LABELS[lang]
    loc = CONTACT[f"loc_{lang}"]
    pre = (PREAMBLE
           .replace("@@MAINFONT@@", MAIN[lang])
           .replace("@@CJK@@", CJK_EXTRA if lang == "ja" else "")
           .replace("@@PDFTITLE@@", "Ha Van Dung - Fullstack Engineer CV (%s)" % lang.upper())
           .replace("@@PAGE@@", lab["page"]))
    out = [pre]
    a = out.append
    a(r"\begin{document}")
    a(r"\begin{center}")
    a(r"{\fontsize{19}{21}\selectfont\bfseries\color{ink}%s}\par\vspace{2pt}" % NAME[lang])
    a(r"{\normalsize\bfseries\color{accent}%s}\par\vspace{3pt}" % TITLE[lang])
    a(r"{\small %s \textbar{} \href{tel:%s}{%s} \textbar{} \href{mailto:%s}{%s}}\par\vspace{1pt}" % (
        loc, CONTACT["tel"], CONTACT["phone"], CONTACT["email"], CONTACT["email"]))
    a(r"{\small \href{https://%s}{%s} \textbar{} \href{https://%s}{%s} \textbar{} \href{https://%s}{%s}}" % (
        CONTACT["site"], CONTACT["site"], CONTACT["github"], CONTACT["github"],
        CONTACT["linkedin"], CONTACT["linkedin"]))
    a(r"\end{center}\vspace{2pt}")

    a(r"\section{%s}" % lab["summary"])
    a(r"{\small %s}" % SUMMARY[lang])

    a(r"\section{%s}" % lab["exp"])
    entries = exp(lang)
    for i, e in enumerate(entries):
        a(r"\entry{%s}{%s}{%s}{%s}" % (e["org"], e["role"], e["period"], e["meta"]))
        a(r"\stackline{%s}{%s}" % (lab["stack"], e["stack"]))
        a(r"\begin{pts}\small")
        for b in e["bullets"]:
            a(r"\item %s" % b)
        a(r"\end{pts}")
        if i < len(entries) - 1:
            a(r"\blockgap")

    a(r"\section{%s}" % lab["proj"])
    projs = projects(lang)
    for i, p in enumerate(projs):
        a(r"\entry{%s}{%s}{}{}" % (p["name"], p["meta"]))
        a(r"\stackline{%s}{%s}" % (lab["stack"], p["stack"]))
        if p["links"]:
            parts = " \\textbar{} ".join(r"\href{%s}{%s}" % (u, t) for t, u in p["links"])
            a(r"\stackline{%s}{%s}" % (lab["links"], parts))
        a(r"\begin{pts}\small")
        for b in p["bullets"]:
            a(r"\item %s" % b)
        a(r"\end{pts}")
        if i < len(projs) - 1:
            a(r"\blockgap")

    deg, uni, yr, th = EDU[lang]
    a(r"\section{%s}" % lab["edu"])
    a(r"\entry{%s}{%s}{%s}{}" % (deg, uni, yr))
    a(r"{\small %s}" % th)

    a(r"\section{%s}" % lab["ach"])
    a(r"\begin{pts}\small")
    for x in ACH[lang]:
        a(r"\item %s" % x)
    a(r"\end{pts}")

    a(r"\section{%s}" % lab["skills"])
    for k, v in SKILLS[lang]:
        a(r"\stackline{%s}{%s}" % (k, v))

    a(r"\section{%s}" % lab["langs"])
    a(r"{\small %s}" % LANGS[lang])
    a(r"\end{document}")
    return "\n".join(out)


if __name__ == "__main__":
    dest = sys.argv[1]
    for lang in ("vi", "en", "ja"):
        path = os.path.join(dest, f"CV_HaVanDung_{lang.upper()}.tex")
        io.open(path, "w", encoding="utf-8").write(build(lang))
        print("wrote", path)
