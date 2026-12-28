# TeX sources for the Arthur volumes

[Four volumes](../) · [English guide](../README-EN.md) · [中文导读](../PROOF-GUIDE.md) · [Finite checks](../checks/)

Each volume has a cover, a main TeX file and individual chapters. Run XeLaTeX three times on the main file from the corresponding directory. The supplied TeX uses Fandol when the optional Noto fonts are absent. Different fonts can change the page breaks. The page references in the guides refer to the published PDFs.

| Volume | Main file | Reading order |
| --- | --- | --- |
| I | [Arthur-I/volume.tex](Arthur-I/volume.tex) | [Statement](Arthur-I/01-statement.tex), [characteristic bound](Arthur-I/158-uniform-bound.tex), [proof](Arthur-I/159-proof-of-the-formula.tex) and [quaternionic appendix](Arthur-I/159-z-quaternion-multiplicities.tex) |
| II | [Arthur-II/volume.tex](Arthur-II/volume.tex) | [Local guide](Arthur-II/00-guide-and-index.tex) and Chapters 1–140 |
| III | [Arthur-III/volume.tex](Arthur-III/volume.tex) | [Spectral geometry](Arthur-III/00-readme.tex), including G1–G19 |
| IV | [Arthur-IV/volume.tex](Arthur-IV/volume.tex) | [Trace formulas](Arthur-IV/foreword.tex), with independent lettered numbering |

The two syntheses have separate sources. [N140](../outer-and-small-characteristic/N140.tex) treats outer forms in sufficiently large characteristic. [N222](../outer-and-small-characteristic/N222.tex) treats every positive characteristic under the hypotheses in §3. Compile either file with XeLaTeX twice. The PDF links lead to the numbered arguments on GitHub.
