# __The Replacement $\partial\to D$: Five Blocks and Nothing Else (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-replacement-of-the-derivative-five-blocks-and-nothing-else.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Replacing the ordinary derivative by the covariant one is the operation that produces every interaction in the list, and applied to the broken content it produces five derivative blocks and nothing else — QCD, QED, the charged current, the neutral current, and the scalar's derivative block — which contain nine rows, while the other thirty-eight rows of the forty-seven come from the field strengths, the fermion kinetic term, the potential and the Yukawa term:

$$
9=\underbrace{1}_{\text{QCD}}+\underbrace{1}_{\text{QED}}+\underbrace{2}_{\text{CC}}+\underbrace{1}_{\text{NC}}+\underbrace{4}_{|DH|^2},\qquad 47=38+9.
$$

The word block here is the **derivative block**, not the spin block. The density's five spin blocks are $\mathcal L_1$, $\mathcal L_{1/2}$, $\mathcal L_0$, $\mathcal L_{1/2\otimes0}$ and $\mathcal L_{1,\mathrm{top}}$; the replacement's five are the five derivative interactions inside $\mathcal L_{1/2}$ and $\mathcal L_0$, and they carry nine rows. The fifth derivative block is the one a reader is most likely to forget: $|D_{\imath} H|^2$ produces the two $hVV$ and the two $hhVV$ rows, and those four are interactions in exactly the sense the others are — a count that names only QCD, QED and the two weak currents is counting the derivative on the fermions and forgetting it on the scalar.

## The Load-Bearing Ideas

### 1. One derivative, one connection per factor

Before the rotation,

$$
\partial_{\imath}\longrightarrow D_{\imath}=\partial_{\imath}+ig_s\sum_aG_{a,\imath}T_a+ig\sum_aW_{a,\imath}T_a+ig_{\mathrm Y}B_{\imath} Y,
$$

with $T_a$ the group generators, $Y$ the hypercharge and $g_s$, $g$, $g_{\mathrm Y}$ the three couplings; and in the mass basis, with $W_{3}=\cos\theta_WZ+\sin\theta_WA$ and $B=-\sin\theta_WZ+\cos\theta_WA$,

$$
D_{\imath}=\partial_{\imath}+ig_s\sum_aG_{a,\imath}T_a+ieQA_{\imath}+i\frac{g}{\cos\theta_W}\Bigl(T_3-Q\sin^2\theta_W\Bigr)Z_{\imath}+i\frac{\hat g}{\sqrt2}\bigl(T_+W_{+,\imath}+T_-W_{-,\imath}\bigr),
$$

with $Q$ the charge, $T_3$ the weak isospin and $T_\pm$ the ladder combinations.

Each term in the derivative is one block: colour gives QCD, charge gives QED, the ladder gives the charged current, the diagonal combination gives the neutral current, and the scalar carries the same derivative, its block being the fifth. The two rotated couplings are not extra entries: $e=g\sin\theta_W$ and $g_{\mathrm Y}=\hat g\cos\theta_W$ are the two unbroken couplings written in the rotated basis, and the replacement is the same replacement.

### 2. The five derivative blocks, with the rows they produce

| Block | Acted on | Rows | Coefficient |
|---|---|---|---|
| QCD | quarks | $1$ | $g_s$ |
| QED | every charged field | $1$ | $e$ |
| charged current | left-handed doublets | $2$ | $\hat g/\sqrt2$ |
| neutral current | every fermion | $1$ | $\hat g/\cos\theta_W$ |
| scalar derivative | $H$ | $4$ | $g$, $g_{\mathrm Y}$, $v$ |

The charged current is two rows and the others one because the quark term carries the mixing matrix and the lepton term does not, so the two terms have different coefficients and are two pieces; the other three blocks each have one coefficient for all species, so each is one row with a sum inside it.

The scalar block is four rows because the square $(v+h)^2$ has three levels and two vectors: the linear level gives $hWW$ and $hZZ$, the quadratic gives $hhWW$ and $hhZZ$, and the constant level gives the two Proca masses, which are the rows outside the forty-seven. The nine rows are QCD, QED, the two charged currents, the neutral current, $hWW$, $hZZ$, $hhWW$ and $hhZZ$ — exactly the rows whose coefficient carries a coupling rather than a mass.

### 3. What the replacement does not produce

The absences are as informative as the presences, each being a statement about a quantum number of the broken content:

- no gluon–photon coupling, because the gluon is electrically neutral, $Q=0$ on the adjoint of colour;
- no gluon–$Z$ coupling, for the same reason: $T_3=0$ and $Q=0$ on a colour octet;
- no photon–neutrino coupling, because the neutrino is neutral, $Q=0$;
- no right-handed charged current, since there is no $\nu_R$ and the ladder acts only on left-handed doublets;
- no flavour-changing neutral current, because $T_3$ and $Q$ are diagonal in the mass basis;
- no $hAA$ or $hZ\gamma$ row, because the photon is the combination that annihilates the vacuum.

The first three are one statement: a gauge field couples only to the quantum number it gauges, and a field carrying none of it does not couple — the gluon gauges colour so it couples to colour and nothing else, the photon gauges charge so it couples to charge and nothing else.

The fourth is a statement about the content: the charged current is purely left-handed because the only right-handed fields in the content are colour triplets and charged-lepton singlets, and neither carries the weak isospin the ladder needs. The fifth is a statement about the basis: the replacement is written in the mass basis, where the neutral generators are diagonal — in a general flavour basis there would be off-diagonal entries, and the rotation that diagonalises the masses is the same rotation that removes them, which is why the neutral current is diagonal and the charged current is not.

### 4. Why nothing else

Every other row of the forty-seven comes from a different ancestor: the four field strengths give the four kinetic rows, the fermion kinetic term gives twelve, the potential gives the scalar mass and the two self-pieces, and the Yukawa term gives nine masses and nine $h\bar ff$ — none of them involves the replacement. The count in one line is $47=38+9$, with the thirty-eight equal to $4+12+1+1+1+1+9+9$: four curvatures, twelve fermion kinetics, the $h$ kinetic, the $h$ mass, the two self-pieces, nine masses and nine $h\bar ff$.

A reader who wants a sixth derivative block will find it in a different derivative: a second scalar doublet would give a charged-current block on the scalars, a right-handed neutrino a neutral-current block on it, and a colour-octet fermion a different QCD representation — the five derivative blocks are five because the content has five kinds of charge carrier.

## Five-Sentence Summary

1. The single replacement $\partial\to D$ produces five derivative blocks — QCD, QED, the charged current, the neutral current and the scalar derivative — containing nine rows of the forty-seven.
2. Each term of the covariant derivative is one block, and the rotated couplings $e=g\sin\theta_W$ and $g_{\mathrm Y}=\hat g\cos\theta_W$ are the same two couplings in another basis rather than new entries.
3. The charged current is two rows because the quark and lepton terms carry different coefficients, and the scalar block is four rows because $(v+h)^2$ has three levels against two vectors.
4. The replacement produces nothing else — no gluon–photon, gluon–$Z$ or photon–neutrino coupling, no right-handed charged current, no flavour-changing neutral current, no $hAA$ or $hZ\gamma$ row — each absence being a statement about a quantum number.
5. The remaining thirty-eight rows come from other ancestors, $38=4+12+1+1+1+1+9+9$, so $47=38+9$ and a sixth derivative block would require a different content.

## One-Sentence Version

One replacement of the derivative by the covariant one yields exactly five derivative blocks and nine rows, with every absence in the list traceable to a quantum number the content does not carry.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, and the cross-references to the complete-Lagrangian, coefficient and charged-current articles.

Kept: the claim with both boxed counts; the fifth-block warning; the standing; both forms of the covariant derivative in full, with every generator and coupling named; the one-term-one-block reading; the two-couplings-are-one remark; the full five-row block table; the two-rows and four-rows explanations with the three levels of $(v+h)^2$; the nine-row listing; all six absences with their reasons; the three-are-one-statement grouping; the content and basis arguments for the fourth and fifth; the ancestor accounting with $4+12+1+1+1+1+9+9$ and $47=38+9$; and the sixth-block remark.
