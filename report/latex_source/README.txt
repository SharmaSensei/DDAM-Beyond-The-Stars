Group 13 - Beyond the Stars - report source

Compile: upload this folder to Overleaf (or run latexmk -pdf main.tex). Compiler: pdfLaTeX. Title page: title.tex.
Before submitting: replace the placeholder in \repourl (main.tex) with the GitHub link; it shows on the title page.

Figures: the notebook title line was cropped from the top of most figures, so the LaTeX
caption is the only label. To use a higher-resolution figure from the repository, copy it
into figures/ with the same name and run:
    python tools/crop_titles.py figures/<name>.png 1
(use 2 instead of 1 for a1_1_ceiling, a1_2_b_rank and a1_5_visitors_locals, which have a
subtitle line too). Do not crop a3_1a_gaps.png, a3_2_fade_fine_bins.png or the data_/clean_ figures.
