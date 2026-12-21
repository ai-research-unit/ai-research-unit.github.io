# __The Scalar Loop and Its Seagull: $T_Sn_s/6$, and the Factor of Four Against a Fermion__

----> <a href="../articles_physics_simplified/the-scalar-loop-and-its-seagull-one-sixth-and-the-factor-of-four_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** One complex scalar in a representation $R$ contributes $-\frac13T_R$ to the coefficient, and one real scalar $-\frac16T_R$. The integrals give $\frac13$ and not something else because the numerator $(2k+q)_{\imath}(2k+q)_{\jmath}$ produces a $\frac1d\ell^{2}\delta_{\imath\jmath}$ with coefficient $4$ — no Dirac trace, no $\delta_{\imath\jmath}k^{2}$ subtraction — and the projection's $(d-1)$ cancels against the same $(d-1)$ as in the fermion loop. The scalar therefore screens a quarter as much as a Dirac fermion at equal index, and the factor $\frac14$ is the whole of the difference between the two loops.

**Why the article exists.** $\frac16$ is the smallest of the three coefficients and the one most often got wrong, because the scalar's two diagrams — the loop and the seagull — look like one diagram and a correction. They are not: the seagull is required by gauge invariance, it vanishes as a scaleless integral in dimensional regularisation, and it is what makes the loop's longitudinal piece cancel in a cutoff. A reader who computes only the loop in a cutoff obtains a gauge-dependent answer and concludes that the coefficient depends on the gauge. [The matter article](the-fermion-and-scalar-loops-weyl-dirac-majorana-and-the-count-of-states.html) states $\frac16$ and the three failure signatures; this article produces it.

**The standing.** Standard quantum field theory. The computation is the scalar-QED vacuum polarization, twice (once per real component), with the corpus's index convention $T_Sn_s=\sum_{\text{real }i}T(R_i)$.

## The Two Diagrams

**The rules.** For a complex scalar with $D_{\imath}=\partial_{\imath}-igA_{\imath,a}t_{a}$: the three-point vertex is $ig(2k+q)_{\imath}t_{a}$, the four-point (seagull) vertex is $2ig^{2}\delta_{\imath\jmath}t_{a}t_{b}$, the propagator is $i/k^{2}$, and a closed scalar loop carries no minus sign. The index trace is $\operatorname{tr}(t_{a}t_{b})=T_R\delta_{ab}$.

**The amplitude, both diagrams.**

$$
i\Sigma_{\imath\jmath,ab}(q)=\underbrace{\int d^{d}k\,\frac{\left[ig(2k+q)_{\imath}t_{a}\right]\left[ig(2k+q)_{\jmath}t_{b}\right]}{k^{2}(k+q)^{2}}}_{\text{loop}}
+\underbrace{\int d^{d}k\,\frac{2ig^{2}\delta_{\imath\jmath}\,T_R\delta_{ab}}{k^{2}}}_{\text{seagull}} .
$$

The loop's two vertices give $(ig)^{2}=-g^{2}$ and there is no loop minus to cancel it, so the loop enters with $-g^{2}T_R$ — the same prefactor as the fermion's, which is the reason the two coefficients differ only by the numerator.

**The seagull is zero, and must be kept anyway.** $\int d^{d}k/k^{2}=0$ in dimensional regularisation: the integral has no scale, so it vanishes. It is not zero in a cutoff, where it is quadratic in the cutoff and cancels the longitudinal part of the loop. Keeping it costs nothing in $\overline{\mathrm{MS}}$ and is the reason the computation is gauge invariant there; dropping it from a cutoff computation gives a result that depends on $\xi$. This is the same statement [the vacuum-polarization article](the-vacuum-polarization-transversality-and-the-four-diagrams.html) makes for the gluon's seagull, and the two are the same diagram with different colour factors.

## The Numerator

**Expanding.** With $\ell=k+xq$, so that $(2k+q)_{\imath}=\left(2\ell+(1-2x)q\right)_{\imath}$,

$$
(2k+q)_{\imath}(2k+q)_{\jmath}\;\longrightarrow\;\frac{4}{d}\ell^{2}\delta_{\imath\jmath}+(1-2x)^{2}q_{\imath}q_{\jmath},
$$

where the cross terms vanish under the symmetric $\ell$-integral and the $q_{\imath}q_{\jmath}$ coefficient is $(1-2x)^{2}$ — which vanishes at $x=\frac12$ and is the signature of the two-momentum vertex. Projecting with $P_{\imath\jmath}$, the $q_{\imath}q_{\jmath}$ term contributes nothing ($P_{\imath\jmath}q_{\imath}q_{\jmath}=0$) and the $\ell^{2}$ term contributes

$$
P_{\imath\jmath}\left[\frac{4}{d}\ell^{2}\delta_{\imath\jmath}\right]=\frac{4}{d}\ell^{2}q^{2}(d-1)\;\longrightarrow\;-8x(1-x)q^{4}\,\frac{d-1}{d},
$$

the last step using $\ell^{2}\to-2\Delta=-2x(1-x)q^{2}$ at the pole.

**Compare the fermion, term by term.** The fermion's numerator had the extra $-\ell^{2}\delta_{\imath\jmath}$ from $-\delta_{\imath\jmath}(k^{2}+k\cdot q)$ and the extra $+x(1-x)q^{2}\delta_{\imath\jmath}$ from the same subtraction, and those two conspired to give the bracket $\frac{3d-4}{d}$. Here there is no subtraction: the bracket is $1$, the coefficient is $\frac{4}{d}$ rather than $\frac{2(3d-4)}{d}$, and at $d=4$ the ratio is $\frac{1}{3}$ to $\frac{4}{3}$.

## The Result

**Dividing by the projection.** $P_{\imath\jmath}i\Sigma_{\imath\jmath}=i\Sigma(d-1)q^{4}$ again, so

$$
\Sigma(q^{2})\Big|_{\text{pole}}=-\frac{1}{(d-1)q^{4}}\cdot g^{2}T_R\int_{0}^{1}dx\left(-8x(1-x)q^{4}\frac{d-1}{d}\right)\frac{i}{16\pi^{2}}\frac{1}{\bar\epsilon}
=\frac{4}{3d}\,T_R\,\frac{g^{2}}{16\pi^{2}}\frac{1}{\bar\epsilon},
$$

and at $d=4$

$$
\boxed{\;\Sigma_{\text{complex scalar}}\Big|_{\text{pole}}=+\frac{1}{3}\,T_R\,\frac{g^{2}}{16\pi^{2}}\frac{1}{\bar\epsilon}
\qquad\text{that is}\qquad
\frac{1}{6}\ \text{per real scalar}\;}
$$

**The factor of four, exactly.** $\frac{1/3}{4/3}=\frac14$: a complex scalar screens a quarter as much as a Dirac fermion of the same index. The four is not a parameter — it is $\frac{4}{d}$ against $\frac{2(3d-4)}{d}$, i.e. $\frac{4}{2\cdot2}$ at $d=4$ — and it is the number that makes a scalar-heavy phase stay asymptotically free where a fermion-heavy one would not.

**Real against complex.** A real scalar is half a complex one, because a complex field is two real fields and the loop is additive over the components. Hence $T_Sn_s=\sum_{\text{real}}T(R_i)$ and the entry $+\frac16T_Sn_s$ in $\pi$, $-\frac16T_Sn_s$ in $b_0$. The corpus's Hermitian $4\times4$ is $\mathbf{15}\oplus\mathbf{1}$ with $T_Sn_s=4+0=4$, giving $-\frac23$; the trap is to use the sixteen real components as though the index were the dimension, which would give $-\frac{16}{6}=-\frac83$ and $b_0=\frac{28}{3}$.

## Checks

1. **The parameter integral.** $\int_0^1x(1-x)\,dx=\frac16$ — the same sixth as the fermion's, which is why the two coefficients differ only by the numerator's factor.
2. **The projection.** $\frac{4}{d}\ell^{2}q^{2}(d-1)\big/(d-1)q^{4}$ at $\ell^{2}=-2\Delta$ is $-\frac{8}{d}x(1-x)$; the loop's prefactor $-g^{2}$ makes it $+\frac{8}{6d}=\frac{4}{3d}$ ✓.
3. **The value at $d=4$.** $\frac{4}{12}=\frac13$ ✓.
4. **The ratio.** $\frac{1/3}{4/3}=\frac14$ ✓, and this ratio is what the Standard Model's $\frac{19}{6}$ tests: $C_A=2$, twelve Weyl doublets ($N_f=6$), one complex Higgs doublet ($T_Sn_s=1$): $\frac{22}{3}-4-\frac16=\frac{19}{6}$ ✓.
5. **Scalar QED.** One complex scalar of unit charge: $b_0=-\frac13$, the standard result for scalar electrodynamics, and a quarter of QED's $-\frac43$ with one Dirac ✓.
6. **The seagull.** Zero in $\overline{\mathrm{MS}}$, quadratic in a cutoff, and required in both: omitting it in a cutoff leaves a $\xi$-dependent coefficient, which is the observable signature of the error.
7. **The composition.** A complex adjoint scalar of $\mathrm{SU}(N)$: $T_Sn_s=2C_A$, entry $-\frac13C_A$, which is the value used in [the NSVZ article](the-gauge-coefficient-from-nsvz-eleven-thirds-of-c-a-from-an-exact-theorem.html)'s $\mathcal{N}=2$ check.

## Summary

The scalar loop's transverse pole is $+\frac13T_R$ per complex scalar times $g^{2}/16\pi^{2}\bar\epsilon$ — a sixth per real component — and every ingredient is the fermion's except one: there is no Dirac trace and no $\delta_{\imath\jmath}k^{2}$ subtraction, so the numerator's $\ell^{2}$ coefficient is $+4$ rather than $\frac{2-d}{d}$-weighted, and the bracket is $1$ rather than $\frac{3d-4}{d}$. The projection's $(d-1)$ cancels as before.

The seagull is the article's other content. It vanishes in dimensional regularisation, it is required by gauge invariance in every scheme, and it is the reason the two-diagram computation is the one to trust rather than the one-diagram approximation that a cutoff makes tempting.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $T_Sn_s$ | $\sum_{\text{real scalars }i}T(R_i)$, the summed index over real components |
| $(2k+q)_{\imath}$ | the scalar-gauge three-point vertex, $ig(2k+q)_{\imath}t_{a}$ |
| $2ig^{2}\delta_{\imath\jmath}t_{a}t_{b}$ | the seagull vertex |
| $\frac13$, $\frac16$ | the per-complex and per-real coefficients |

## Further Reading

- [The Fermion Loop](the-fermion-loop-a-dirac-trace-one-parameter-integral-and-the-four-thirds.html). The same three steps at spin one half, and the $\frac43$ this number is a quarter of.
- [The Fermion and Scalar Loops](the-fermion-and-scalar-loops-weyl-dirac-majorana-and-the-count-of-states.html). The result in use, with the failure signatures.
- [The Group Theory the Coefficient Needs](the-group-theory-the-coefficient-needs-casimirs-indices-and-the-adjoint-trace.html). Why the adjoint scalar's index is $C_A$ and not the dimension.
- [The Vacuum Polarization](the-vacuum-polarization-transversality-and-the-four-diagrams.html). The seagull's vanishing, stated for the gluon.
