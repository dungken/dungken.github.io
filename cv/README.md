# CV sources

Three languages built from one shared content file, so the facts can never
drift apart between versions.

    cvdata.py    contact, summary, work experience
    cvdata2.py   projects, education, achievements, skills, languages
    buildcv.py   renders CV_HaVanDung_{VI,EN,JA}.tex

Rebuild:

    python3 buildcv.py .
    for l in VI EN JA; do xelatex "CV_HaVanDung_$l.tex"; xelatex "CV_HaVanDung_$l.tex"; done
    cp CV_HaVanDung_*.pdf ..

Needs XeLaTeX plus the fonts `Inter` (VI/EN) and `Noto Sans CJK JP` (JA).
