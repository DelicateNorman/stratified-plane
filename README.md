# The first small gain in a stratified fluid

[Fourteen-page proof](proof.pdf) · [Source text](proof.md) · [Literature and checks](log.md) · [Selected actions](trace.jsonl)

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST), equal proposers, 50% each including supervision and computing resources. Research notes for review, 26 December 2026. The open problem comes from the literature, as detailed on pages 1 and 14.

The question is uniform global small-data H² stability on the plane for horizontal viscosity and vertical thermal diffusion. Our partial result controls the first fractional gain in the Bessel H² norm. At fixed positive transport coefficients, for every sufficiently small fixed fraction β, the shortest time to that gain among data of size δ is comparable to β δ⁻⁴ for all sufficiently small δ depending on β. This is compatible with uniform global stability with a larger constant.

![Packet and slow projected production](packet.png)

## Reproduce the coefficient checks

Use Python 3.12 with assertions enabled. The exact script needs only SymPy; NumPy and Matplotlib are for the independent numerical diagnostic.

```sh
python -m pip install sympy==1.14.0 numpy==2.5.5 matplotlib==3.11.2
python moments.py
python spectral.py
```

- [moments.py](moments.py) integrates polynomial Gaussian products exactly and compares the four symbolic coefficients with Section 11. It checks the curl expression and the primitive signs, then rejects four altered tuples. At A=8, B=1 the two positive margins divided by π are 979702255/248832 and 1141743733/62208.
- [spectral.py](spectral.py) independently samples the initial stream function, uses Fourier multipliers to obtain the velocity, derivatives and a vertical primitive, and integrates on a large periodic square. The primitive has zero mean for the specified exact profiles. The script prints the largest absolute discrepancy divided componentwise by max(1, absolute reference value), checks a finite-width instantaneous production diagnostic and regenerates the figure. Finite-box and grid errors are not rigorous bounds. There is no numerical time integration.
- The two final numbers in the Fourier check differ deliberately. The instantaneous rate has no thermal subtraction at zero initial temperature. The slow projection includes that subtraction. For unit coefficients and multiplier 8, after removing π, the limiting instantaneous rate is about 1460216.75 and the projected surplus is 1426614.50.
- The PDE arguments, including all quantifiers, require mathematical review. These programs do not decide global stability.

To rebuild the PDF with Pandoc and TeX Live:

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=0.91in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

Text and data: CC BY 4.0. Code: Apache-2.0. Referenced works retain their own terms.
