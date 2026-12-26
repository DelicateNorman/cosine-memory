# Diffusive rotors with cubic memory

[15-page analysis](proof.pdf) · [Text](proof.md) · [Research checks](log.md)

Can a positive bounded solution defined for every real time do anything other than remain uniform? The all-time question is posed for a circle and fixed cubic feedback. The note also establishes growth regimes for the specified power family and a separable extension. It does not settle the general all-time question.

![Finite forward examples: alignment sharpens a single peak, while the half-period perturbation relaxes](rotors.png)

The left and right plots illustrate two **forward** initial value calculations with zero initial memory. Neither is offered as a bounded complete nonuniform solution.

## Reproduce

Use Python 3.12 from this directory, without optimization flags.

```
python3 -B gap.py
python3 -B audit.py
python3 -B compare.py
python3 -B diagram.py
```

- **gap.py** uses only the standard library, with rational bounds on pi, the two eigenvalues and the estimate in Section 10. The ratio is 173114/182505 at amplitude 1/4. An optional rational amplitude can be given as an argument. Larger inputs can fail the strict inequality; this is a failure of this particular estimate, not a counterexample.
- **audit.py** uses mpmath 1.3.0 at 50 decimal digits for an independent gain computation and semicircle integrals. It tests rejection at 1/3, 0 and 1.
- **compare.py** uses NumPy and SciPy to compare two Fourier cutoffs with a conservative grid calculation. The code uses the actual Fourier coefficients of u normalized by the circle length, but the memory integral has no such division. **diagram.py** also uses Matplotlib. These are numerical diagnostics, not estimates on an infinite time interval.

Build the paper with Pandoc and TeX Live including the packages in [layout.tex](layout.tex):

```
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=0.91in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

Equal proposer shares including supervision and computing resources by Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST). See the log for OpenAI Codex (gpt-6.3-astra xhigh) and other tools.
