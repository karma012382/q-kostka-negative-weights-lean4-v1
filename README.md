# Negative weights of Q-Kostka polynomials and two-column Macdonald coefficients

Kangsu Kim · KΛRMA Research · ORCID [0009-0003-3133-8151](https://orcid.org/0009-0003-3133-8151) · [KARMA082@proton.me](mailto:KARMA082@proton.me)

Version 1.0.0 | 29 December 2026

[PDF](MANUSCRIPT.pdf) · [Markdown](MANUSCRIPT.md) · [TeX source](MANUSCRIPT.tex)

Negative Q-Kostka coefficients occur exactly at weights 35, 36 and every weight from 44 onward. The proof combines the finite calculation in Appendix A with a common first-part insertion. The paper also gives a first-part correction, a nonnegativity proof for inputs of length at most three, a hook bound and two-column Macdonald coefficient formulas.

The correction refers to arXiv:2304.07439v1, which carries the journal reference. [Jing and Liu, Theorem B](https://arxiv.org/abs/2612.36091v1) gives the weight-35 example.

## Reproduce the checks

Run these commands in an extracted copy with Python 3.10 or later. Only the standard library is required. Each run of `verify.py` takes about 1.5 minutes, depending on the machine.

```sh
python -I -B -X utf8 verify.py
python -I -B -X utf8 verify.py --force-fail
```

The first run ends with `BAD=0` and status 0. The second changes the expected coefficient at weight 35 from -4 to -3. It must report a negative coefficient mismatch and exit with status 1. Both runs cover all 14,897,066 ordered pairs through weight 44. The remaining checks are finite tests of the formulas proved in the paper.

## Lean supplement

Place the Lean 4.35.0 executables, including leanchecker, leanexport and nanoda_bin, on PATH. Use a writable copy for the generated files. The Lean replay takes about 12 minutes, depending on the machine.

```sh
python -I -B -X utf8 lean/replay.py
```

The Grade C supplement checks the recurrence model at the negative examples and the weight-nine boundary pair. Appendix B gives its scope. The 22 declarations include definitions. The nanoda configuration permits no axioms.

## Build and integrity

With pdfLaTeX, run the following commands from the package root. The second pass resolves cross-references. The manifest covers all distributed files except itself. Check it before rebuilding.

```sh
sha256sum -c SHA256SUMS.txt
pdflatex -interaction=nonstopmode -halt-on-error MANUSCRIPT.tex
pdflatex -interaction=nonstopmode -halt-on-error MANUSCRIPT.tex
```

## AI-Assistance Disclosure

Large language models (Claude Opus, Gemini, and GPT/Codex) were used in proof search, exact-integer verification, Lean 4 formalization, and drafting. KΛRMA Research directed the research, set the verification standards, reviewed all results, and takes full responsibility for the content.
