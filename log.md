# Status and independent checks · 26 December 2026

## Source of the question

- [Du and Wan, 2612.15214v1, PDF page 3](https://arxiv.org/pdf/2612.15214v1#page=3), 9 December, explicitly single out horizontal velocity dissipation with vertical thermal diffusion on the plane as unresolved. This appears in the directional dissipation discussion, not the theorem on vertical damping in both equations.
- [Du, Li and Wan, 2612.33394v1, PDF page 4](https://arxiv.org/pdf/2612.33394v1#page=4), 20 December, make the same distinction after discussing the strip and torus. Their decay theorem treats the reverse pair. We matched current and versioned PDF bytes for these two references, [the torus paper](https://arxiv.org/abs/2612.00915) and [the 3D result](https://arxiv.org/abs/2612.03895). Version and hash checks appear in the technical extracts.
- We use uniform control by a constant times the initial size, as in (V0) of [Gao, Wu and Zheng](https://arxiv.org/pdf/2612.00915v1). We do not add the torus mean restrictions, a uniform decay estimate or extra spatial localization to the question.
- For the earlier [strip result](https://doi.org/10.1007/s00030-022-00773-4) we checked the journal metadata and the accounts in the two status papers and [Kang, Lee and Nguyen, stability table Case 4](https://arxiv.org/pdf/2306.08286v3). We did not independently audit the journal proof. Their Case 2 with vertical diffusion and component-dependent viscosity is distinct: the horizontal velocity there has vertical viscosity. [Chen and Liu](https://arxiv.org/abs/1609.08261) study a different well-posedness question. [Wu, Yan and Zhu](https://arxiv.org/abs/2607.19071) treat horizontal dissipation in both equations with different data requirements.

## Search and overlap

We checked indexed titles, abstracts where accessible, bibliographies and the specific passages above, using arXiv, Crossref, DataCite, Semantic Scholar and OpenAlex. Search terms included Boussinesq and the alternate spelling Boussineq, hydrostatic equilibrium, the two orientations of mixed dissipation, stability, mixed partial viscosity, vertical thermal diffusion, whole space and the preprint numbers. OpenAlex listed the December decay paper as a citation of the torus paper. Recent work may be unindexed; some requests were rate-limited or gave metadata without full text. No claim of exhaustive priority is made.

Catalog searches included 85 and 11,043 problem records and 4,897 entries in the contributions solution collection, with overlaps; we also screened 8,265 archived issues through #8466 and overlapping recent GitHub windows through #9077. PC-724 asks about inviscid Boussinesq regularity. PC-1639 and PC-2734 concern different stratified turbulence observables. We found no matching whole-plane stability question or later resolution.

## Tests of the partial result

1. Separate the ordered Hessian norm, temperature commutators and the curl equation. Check the two horizontal temperature products by vertical integration by parts. Check the lifespan estimate with the exact norm rather than changing the norm by uncontrolled equivalence constants.
2. Recompute the scaled system by balancing the two velocities separately. In the vertical momentum equation inertia and viscosity have the same small prefactor. Retain the endpoint of the integrated temperature test; discard it only at fixed slow time as the horizontal scale grows.
3. Test the signs by commuting a vertical derivative with transport, by exact Gaussian integration, and by independent discrete Fourier differentiation and antidifferentiation. Setting either Hermite component to zero removes the cubic term. Reversing the sign of the second amplitude reverses the gain. Five profiles at 96, 160 and 256 nodes per axis gave a maximum normalized discrepancy below 6e-13 in our run.
4. Check that the norm-size polynomial is strictly increasing and the allowed smallness of the data can depend on the requested fraction. The proof gives no iterative gain and no unbounded amplification.

[Technical extracts](trace.jsonl) are selected UTC tool records, not a transcript. PDF text excerpts may lose superscripts; use the linked originals. Tools included OpenAI Codex (gpt-6.3-astra xhigh), Python, SymPy, NumPy, Matplotlib, Ruff, Pandoc, TeX Live, Poppler, ImageMagick, curl, Git and GitHub CLI.
