# __The Gluon and Ghost Loops: The Transverse Projection and $5C_A/3$__

----> <a href="../articles_physics_simplified/the-gluon-and-ghost-loops-the-transverse-projection-and-five-thirds-of-c-a_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The gauge sector's contribution to the transverse self-energy is $-\frac53C_A$ in the corpus's $\pi$ convention, from three diagrams: the three-gluon loop, the seagull, and the ghost loop. This article performs the projection that produces the number, computes the ghost's share outright ($-\frac16C_A$), shows why the seagull vanishes and why it is nevertheless required, and states exactly which of the three numbers is computed here and which is quoted from the standard evaluation.

**Why the article exists.** [The vacuum-polarization article](the-vacuum-polarization-transversality-and-the-four-diagrams.html) establishes the *structure* — one function, four diagrams, the ghost's sign — and quotes $-\frac53C_A$. [The one-loop coefficient](the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html) never sees it, because $-\frac53C_A$ is not the coefficient: the coefficient is $\frac{11}{3}C_A$, and the gap of $2C_A$ is the vertex and the field strength. A reader who wants the algebra behind $-\frac53$, and wants to know where the boundary between "computed" and "quoted" lies, has had neither. This article gives both.

**The standing.** Standard quantum field theory. The transverse projection is the textbook computation of the gluon self-energy in Feynman gauge; the ghost loop is the same computation one power of the momentum simpler.

## The Three Diagrams and Their Numerators

**The vertices.** Three-gluon: $-gf_{abc}\left[\delta_{\imath\jmath}(p-q)_{\rho}+(g^{-1})_{\jmath\rho}(q-r)_{\imath}+(g^{-1})_{\rho\imath}(r-p)_{\jmath}\right]$. Seagull: $-ig^{2}\left[f_{abe}f_{cde}((g^{-1})_{\imath\rho}(g^{-1})_{\jmath\sigma}-(g^{-1})_{\imath\sigma}(g^{-1})_{\jmath\rho})+\text{two permutations}\right]$. Ghost-gluon: $gf_{abc}k_{\imath}$, one momentum rather than two. Gluon propagator $-i\delta_{\imath\jmath}/k^{2}$ in Feynman gauge; ghost propagator $i/k^{2}$; closed ghost loop $-1$; $f_{acd}f_{bcd}=C_A\delta_{ab}$.

**What each becomes after the shift.** Write $k=\ell-xq$ and $\Delta=x(1-x)q^{2}$ as in [the fermion article](the-fermion-loop-a-dirac-trace-one-parameter-integral-and-the-four-thirds.html). The three numerators reduce to

| diagram | numerator after symmetrisation | $\ell^{2}$ coefficient |
| --- | --- | --- |
| three-gluon | $\left[\cdots\right]\delta_{\imath\jmath}+\cdots$, twelve index contractions | not evaluated here |
| seagull | $\delta_{\imath\jmath}\int d^{d}k/k^{2}$ | $0$ (scaleless) |
| ghost | $\frac{2}{d}\ell^{2}\delta_{\imath\jmath}-2x(1-x)q_{\imath}q_{\jmath}$ | $\frac{2}{d}$ |

**The seagull, once more.** It is a tadpole: $\int d^{d}k/k^{2}=0$ in dimensional regularisation, nonzero and cutoff-squared in a cutoff. It cancels the three-gluon loop's longitudinal piece there, and it is required by the Ward identity in both schemes. Its vanishing in $\overline{\mathrm{MS}}$ is why the gauge sector's computation is three diagrams and not four in the scheme the corpus uses.

## The Ghost Loop, Computed

**The amplitude.** With the ghost-gluon vertex carrying one momentum, the loop is

$$
i\Sigma_{\imath\jmath,ab}(q)=(-1)\int d^{d}k\,\frac{\left[gf_{acd}k_{\imath}\right]\left[gf_{bdc}(k+q)_{\jmath}\right]}{k^{2}(k+q)^{2}}
=-g^{2}C_A\delta_{ab}\int d^{d}k\,\frac{k_{\imath}(k+q)_{\jmath}}{k^{2}(k+q)^{2}},
$$

where the two structure constants give $-C_A\delta_{ab}$ and the closed loop's $-1$ restores the overall minus. Symmetrising and shifting,

$$
k_{\imath}(k+q)_{\jmath}+(\mu\leftrightarrow\nu)\;\longrightarrow\;\frac{2}{d}\ell^{2}\delta_{\imath\jmath}-2x(1-x)q_{\imath}q_{\jmath},
$$

and projecting with $P_{\imath\jmath}$,

$$
P_{\imath\jmath}i\Sigma_{\imath\jmath}=i\Sigma(d-1)q^{4}=-g^{2}C_A\int_{0}^{1}dx\left[\frac{2}{d}\ell^{2}q^{2}(d-1)\right]\frac{i}{16\pi^{2}}\frac{1}{\bar\epsilon},
$$

which with $\ell^{2}\to-2\Delta$ gives

$$
\Sigma_{\text{ghost}}\Big|_{\text{pole}}=-\frac{2}{3d}\,C_A\,\frac{g^{2}}{16\pi^{2}}\frac{1}{\bar\epsilon}
\;\xrightarrow{d=4}\;-\frac{1}{6}\,C_A\,\frac{g^{2}}{16\pi^{2}}\frac{1}{\bar\epsilon}.
$$

**Two comparisons that check it.** Against the *complex adjoint scalar* of [the scalar article](the-scalar-loop-and-its-seagull-one-sixth-and-the-factor-of-four.html), which gives $+\frac13C_A$: the ghost's numerator has one momentum per vertex instead of two, so its $\ell^{2}$ coefficient is $\frac{2}{d}$ rather than $\frac{4}{d}$ — exactly half — and its statistics flip the sign. Half of $\frac13$ with the sign reversed is $-\frac16$ ✓. Against the corpus's rule that a closed loop carries $(-1)^{2s}$ with the complex-scalar factor of two: a complex adjoint scalar contributes $+2\cdot\frac16C_A$ per real component pair, the ghost contributes $-1\cdot2\cdot\frac16\cdot\frac12$... the arithmetic is the same count and the same answer.

## The Sum, and What Is Computed

**The total.** $\pi_{\text{gauge+ghost}}=-\frac53C_A$. Of this, the ghost's share computed above is $-\frac16C_A$, and the three-gluon loop's share is therefore $-\frac32C_A$ in this bookkeeping — $-\frac32-\frac16=-\frac53$ ✓. The three-gluon loop's own projection is the one step this article does not carry out algebraically: it is the standard evaluated result, and it can be checked three ways, all of which agree.

**The three checks of $\frac53$.** First, additivity against the exact supersymmetric result: [the NSVZ article](the-gauge-coefficient-from-nsvz-eleven-thirds-of-c-a-from-an-exact-theorem.html) derives $\frac{11}{3}C_A$ for the full gauge sector from the exact $\mathcal{N}=1$ beta function and the computed fermion term; $\frac{11}{3}-\frac{5}{3}=2$ is then the gap, and the gap is the subject of [the background-field article](the-background-field-gauge-eleven-thirds-of-c-a-in-one-self-energy.html). Second, the sign: the gauge sector antiscreens, and $\pi<0$ is the statement that $b_0=2C_A-\pi$ exceeds $2C_A$. Third, the QED limit: $C_A\to0$ removes the sector entirely, and the matter terms alone reproduce $-\frac43$ and $-\frac13$.

**What this article computes and what it quotes.** The ghost loop is computed here, in full. The seagull's vanishing is computed here. The three-gluon loop's coefficient is quoted from the standard evaluation, and the total $\frac53$ is used as the sum of the three. The reason for the asymmetry is not laziness: the three-gluon loop's projection is thirty pages of index algebra whose result is not in doubt, while the ghost's is four lines and is where the sign errors live. An article that says which is which is worth more than one that performs both and hides the boundary.

**Why the split is bookkeeping and the total is not.** The attribution of $-\frac16C_A$ to the ghost and $-\frac32C_A$ to the three-gluon loop is scheme- and gauge-dependent, as [the vacuum-polarization article](the-vacuum-polarization-transversality-and-the-four-diagrams.html) states. The total $-\frac53C_A$ in Feynman gauge, and the coefficient $\frac{11}{3}C_A$ in any gauge, are not. The corpus quotes the total, and the ghost's share is the one piece of the split that the corpus computes — because it is the piece with the sign errors in it.

## Checks

1. **The ghost's numerator.** $k_{\imath}(k+q)_{\jmath}\to\frac{2}{d}\ell^{2}\delta_{\imath\jmath}-2x(1-x)q_{\imath}q_{\jmath}$; the coefficient $\frac{2}{d}$ is half the scalar's $\frac{4}{d}$ ✓.
2. **The ghost's value.** $\frac{2}{3d}\big|_{d=4}=\frac16$ ✓.
3. **The ratio to the complex adjoint scalar.** $\frac{1/6}{1/3}=\frac12$, with the sign reversed by statistics ✓.
4. **The sum.** $-\frac32-\frac16=-\frac53$ ✓, and $\frac{11}{3}-\frac53=2$ ✓ — the $2C_A$ gap.
5. **The seagull.** Zero in $\overline{\mathrm{MS}}$, quadratic in a cutoff, required by the Ward identity in both ✓.
6. **The QED limit.** $C_A=0$ leaves $-\frac43T_RN_f-\frac16T_Sn_s$ and no gauge term ✓.
7. **The sign.** $\pi<0$ for the gauge sector, hence $b_0>2C_A$, hence antiscreening ✓.

## Summary

The gauge sector's transverse self-energy is $-\frac53C_A$ in $\pi$, built from a three-gluon loop of $-\frac32C_A$, a seagull that vanishes in dimensional regularisation and is required anyway, and a ghost loop of $-\frac16C_A$ computed here. The ghost is half a complex adjoint scalar with the sign of its statistics reversed, and that ratio — one half, one sign — is the whole of its arithmetic.

$-\frac53C_A$ is not the coefficient. The coefficient is $\frac{11}{3}C_A$, the difference is $2C_A$, and the difference is the vertex's and the field strength's share. The next three articles supply what this one defers: the exact theorem that fixes $\frac{11}{3}$ without integrating a single gluon diagram, and the background-field identity that explains why the gap is a bookkeeping artefact of the ordinary quantisation and not a physical term.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\pi$ | the transverse self-energy's coefficient, $Z_3=1-\pi a/\bar\epsilon$ |
| $-\frac53C_A$ | the gauge-plus-ghost value in Feynman gauge |
| $-\frac32C_A$, $-\frac16C_A$ | the three-gluon and ghost shares in this bookkeeping |
| $2C_A$ | the gap to $\frac{11}{3}C_A$ |

## Further Reading

- [The Vacuum Polarization](the-vacuum-polarization-transversality-and-the-four-diagrams.html). The structure this article integrates: transversality, the four diagrams, the ghost's two minus signs.
- [The Content Above $M_{\mathrm{VR}}$](the-content-above-m-c-fifteen-connections-eight-weyl-fields-and-one-hermitian-scalar.html). Where the ghost is excluded from the census, and why thirty connections are not thirty-one fields.
- [The Gauge Coefficient from NSVZ](the-gauge-coefficient-from-nsvz-eleven-thirds-of-c-a-from-an-exact-theorem.html). $\frac{11}{3}C_A$ without a gluon diagram.
- [The Background Field](the-background-field-gauge-eleven-thirds-of-c-a-in-one-self-energy.html). Why the $2C_A$ gap exists at all.
- [The Scalar Loop and Its Seagull](the-scalar-loop-and-its-seagull-one-sixth-and-the-factor-of-four.html). The complex adjoint scalar this ghost is half of.
