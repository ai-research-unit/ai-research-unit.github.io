# __The Fermion Loop: A Dirac Trace, One Parameter Integral, and the $4/3$__

----> <a href="../articles_physics_simplified/the-fermion-loop-a-dirac-trace-one-parameter-integral-and-the-four-thirds_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** One Dirac fermion in a representation $R$ contributes $-\frac43T_R$ to the one-loop coefficient, and the $\frac43$ is arithmetic rather than convention: it is a Dirac trace's four, a $1/d$ from the angular average of the loop momentum, and $\int_0^1x(1-x)\,dx=\frac16$, with the projection's factor $(d-1)$ cancelling between the two sides of the equation. This article performs that computation once, in full, and states which step fixes which number.

**Why the article exists.** [The fermion-and-scalar-loops article](the-fermion-and-scalar-loops-weyl-dirac-majorana-and-the-count-of-states.html) states $+\frac43T_RN_f$ and then spends its length on the counting of states, which is where the factors of two go wrong. [The one-loop coefficient](the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html) lists $\frac43$ as one of three universal numbers. Neither integrates. Until this article, a reader who asked where $\frac43$ comes from was handed the literature's answer; here is the integral.

**The standing.** Standard quantum field theory, and the computation every textbook performs for QED. The corpus's contribution is to do it in its own normalisation and to separate the three things that can be checked — the trace, the parameter integral, the projection — so that the same three steps can be read again for the scalar (next article) and recognised in the gauge sector (two articles further on).

## The Amplitude

**The conventions, once.** Propagator $i\,\bigl(i\sum_{\imath}k_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\bigr)/k^{2}$ for a massless fermion; vertex $g\,L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}t_{a}$; a closed fermion loop carries $-1$; $\operatorname{tr}(t_{a}t_{b})=T_R\delta_{ab}$. The amplitude for the vacuum polarization with one Dirac field in the loop is

$$
i\Sigma_{\imath\jmath,ab}(q)=(-1)\int d^{d}k\,\operatorname{tr}\left[g\,L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}t_{a}\,\frac{i\bigl(\bigl(i\sum_{\imath}k_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\bigr)+\bigl(i\sum_{\imath}q_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\bigr)\bigr)}{(k+q)^{2}}\,g\,L_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}t_{b}\,\frac{i\,\bigl(i\sum_{\imath}k_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\bigr)}{k^{2}}\right],
$$

and the three signs multiply to one: $(-ig)^{2}=-g^{2}$ from the vertices, $(i)^{2}=-1$ from the two propagators, $-1$ from the closed loop, and $(-g^{2})(-1)(-1)=-g^{2}$. Hence

$$
i\Sigma_{\imath\jmath,ab}(q)=-g^{2}T_R\delta_{ab}\int d^{d}k\,\frac{\operatorname{tr}\left[L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\bigl(\bigl(i\sum_{\imath}k_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\bigr)+\bigl(i\sum_{\imath}q_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\bigr)\bigr)L_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\bigl(i\sum_{\imath}k_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\bigr)\right]}{k^{2}(k+q)^{2}} .
$$

**The trace.** With $\operatorname{tr}[iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\,iL_{e_{\alpha}}R_{\vec e_{\mathrm{spt}(\alpha)}}\,iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\,iL_{e_{\beta}}R_{\vec e_{\mathrm{spt}(\beta)}}]=4((g^{-1})_{\imath\alpha}(g^{-1})_{\jmath\beta}-\delta_{\imath\jmath}(g^{-1})_{\alpha\beta}+(g^{-1})_{\imath\beta}(g^{-1})_{\jmath\alpha})$,

$$
\operatorname{tr}\left[L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\bigl(\bigl(i\sum_{\imath}k_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\bigr)+\bigl(i\sum_{\imath}q_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\bigr)\bigr)L_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\bigl(i\sum_{\imath}k_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\bigr)\right]
=4\left[(k+q)_{\imath}k_{\jmath}+(k+q)_{\jmath}k_{\imath}-\delta_{\imath\jmath}(k^{2}+k\cdot q)\right].
$$

The $4$ is the spinor dimension and it is the first of the three factors in $\frac43$; the bracket's last term, proportional to $\delta_{\imath\jmath}$, is what distinguishes this loop from a scalar's, and it is why the two coefficients differ by a factor of four rather than by a factor of two.

## The Shift, the Projection, and the Two Integrals

**The shift.** Combine the denominators with one Feynman parameter,
$$
\frac{1}{k^{2}(k+q)^{2}}=\int_{0}^{1}\frac{dx}{\left[\ell^{2}+\Delta\right]^{2}},\qquad \ell=k+xq,\qquad \Delta=x(1-x)q^{2},
$$
and use $\ell_{\imath}\ell_{\jmath}\to\frac1d\ell^{2}\delta_{\imath\jmath}$ under the symmetric integral. With $k=\ell-xq$ the bracket of the trace becomes

$$
\frac{1}{4}\operatorname{tr}\left[\dots\right]\;\longrightarrow\;\frac{2-d}{d}\,\ell^{2}\delta_{\imath\jmath}-x(1-x)\left(2q_{\imath}q_{\jmath}-q^{2}\delta_{\imath\jmath}\right).
$$

Two lines of algebra produce it: $2k_{\imath}k_{\jmath}\to2\left(\frac1d\ell^{2}\delta_{\imath\jmath}+x^{2}q_{\imath}q_{\jmath}\right)$, the cross terms give $-2xq_{\imath}q_{\jmath}$, and the $\delta_{\imath\jmath}$ piece gives $-\ell^{2}-(x^{2}-x)q^{2}$.

**The projection.** Contract with $P_{\imath\jmath}=q^{2}\delta_{\imath\jmath}-q_{\imath}q_{\jmath}$, the transverse projector. Three contractions are needed and each is one line:
$$
P_{\imath\jmath}q_{\imath}q_{\jmath}=0,\qquad P_{\imath\jmath}\delta_{\imath\jmath}=q^{2}(d-1),\qquad P_{\imath\jmath}\ell_{\imath}\ell_{\jmath}=q^{2}\ell^{2}-(\ell\cdot q)^{2}\longrightarrow q^{2}\ell^{2}\frac{d-1}{d}.
$$
So

$$
P_{\imath\jmath}\operatorname{tr}\left[\dots\right]=4q^{2}(d-1)\left[\ell^{2}\frac{2-d}{d}+x(1-x)q^{2}\right].
$$

**The two scalar integrals, at the pole.** In $d=4-2\epsilon$,

$$
\int d^{d}\ell\,\frac{1}{(\ell^{2}+\Delta)^{2}}=\frac{i}{16\pi^{2}}\frac{1}{\bar\epsilon},
\qquad
\int d^{d}\ell\,\frac{\ell^{2}}{(\ell^{2}+\Delta)^{2}}=-\frac{2\Delta\,i}{16\pi^{2}}\frac{1}{\bar\epsilon}.
$$

The second follows from the first and the identity $\ell^{2}=(\ell^{2}+\Delta)-\Delta$ with $\int d^{d}\ell/(\ell^{2}+\Delta)$ carrying the pole $-\Delta/\bar\epsilon$: the two halves add to $-2\Delta$, and the $-2$ is not a convention but the price of the quadratic divergence's disappearance in dimensional regularisation.

**The bracket, evaluated.** With $\Delta=x(1-x)q^{2}$,

$$
\ell^{2}\frac{2-d}{d}+x(1-x)q^{2}\;\longrightarrow\;x(1-x)q^{2}\left[-\frac{2(2-d)}{d}+1\right]=x(1-x)q^{2}\,\frac{3d-4}{d}.
$$

## The Result

**The two sides.** On one side $P_{\imath\jmath}i\Sigma_{\imath\jmath}=i\Sigma\,P_{\imath\jmath}P_{\imath\jmath}=i\Sigma\,(d-1)q^{4}$, because $P_{\imath\jmath}P_{\imath\jmath}=(d-1)q^{4}$. On the other, the three ingredients above. Dividing,

$$
\Sigma(q^{2})\Big|_{\text{pole}}=-\frac{4T_R}{d-1}\cdot\frac{1}{6}\cdot\frac{3d-4}{d}\cdot\frac{g^{2}}{16\pi^{2}}\frac{1}{\bar\epsilon}
=-\frac{2}{3}\,\frac{3d-4}{d}\,T_R\,\frac{g^{2}}{16\pi^{2}}\frac{1}{\bar\epsilon}.
$$

The $(d-1)$ of the projection cancels against nothing on the right until it is divided out of the left-hand side, and that cancellation is the computation's one non-obvious step: keep it and the answer is $d$-dependent, drop it and the answer is right. At $d=4$, $\frac{3d-4}{d}=\frac84=2$ and

$$
\boxed{\;\Sigma_{\text{fermion}}\Big|_{\text{pole}}=-\frac{4}{3}\,T_R\,\frac{g^{2}}{16\pi^{2}}\frac{1}{\bar\epsilon}\;}
$$

**The three factors, named.** $\frac43=\frac{4\cdot 2}{6}$: the trace's $4$, the projection's $2=\frac{3d-4}{d}\big|_{d=4}$, and $\frac16$ from $\int_0^1x(1-x)$. Nothing else enters. The $1/d$ of the angular average, the $(d-1)$ of the projector and the $(d-1)$ of the left-hand side have all cancelled, and their cancellation is why the coefficient is a rational number rather than a function of the regularisation.

**From the pole to the coefficient.** In the corpus's convention $Z_3=1-\pi a/\bar\epsilon$ with $a=g^{2}/16\pi^{2}$, and $b_0=2C_A-\pi$. For the matter sector the Ward identity sets the quark–gluon vertex constant equal to the quark field's ($Z_{\text{matter},1}=Z_2$), so $g_0=Z_1(Z_2Z_3^{1/2})^{-1}g$ collapses to $Z_g=Z_3^{-1/2}$ and only the self-energy survives: the fermion's entry in $\pi$ is $+\frac43T_RN_f$, and its entry in $b_0$ is $-\frac43T_RN_f$. The overall sign — screening rather than antiscreening — is fixed below by QED and not by the integral, which computes a magnitude.

## Checks

1. **The parameter integral.** $\int_0^1x(1-x)\,dx=\frac16$; two lines by parts, and the only transcendental-free integral in the computation.
2. **The projector.** $P_{\imath\jmath}P_{\imath\jmath}=(q^{2}\delta_{\imath\jmath}-q_{\imath} q_{\jmath})(q^{2}\delta_{\imath\jmath}-q_{\imath}q_{\jmath})=q^{4}d-2q^{4}+q^{4}=(d-1)q^{4}$ ✓.
3. **The cancellation.** The projected numerator carries a $(d-1)$ from $P_{\imath\jmath}P_{\imath\jmath}$ and the same $(d-1)$ sits in the denominator; the quotient is $d$-independent in that factor. A computation that forgets to divide gives $4T_R$ at $d=4$ instead of $\frac43$ — a factor three too large, which names the error.
4. **The value.** $\frac43=\frac{4\cdot2}{6}$ ✓, and $\frac{3d-4}{d}\big|_{d=4}=2$ ✓.
5. **QED.** $T_R=1$, $N_f=1$, one Dirac of unit charge: $b_0=-\frac43$, which is the measured running's slope in the form $\frac{1}{\alpha(\mu)}=\frac{1}{\alpha(\mu_0)}-\frac{2}{3\pi}\ln\frac{\mu}{\mu_0}$ ✓.
6. **Per Weyl field.** Half a Dirac: $\frac23$, which is the number [the matter article](the-fermion-and-scalar-loops-weyl-dirac-majorana-and-the-count-of-states.html) uses to get $-\frac83$ from eight Weyl fields by the second route ✓.
7. **The ratio to the scalar.** The next article obtains $\frac13$ for a complex scalar: the ratio is $4$, and the Standard Model's $\frac{19}{6}$ is only reproduced with it.

## Summary

The fermion loop's transverse pole is $-\frac43T_R$ times $g^{2}/16\pi^{2}\bar\epsilon$, and the $\frac43$ is three numbers multiplied: the trace's four, the projection's two, and the parameter integral's sixth. The $d$-dependence of the angular average and of the projector cancels exactly, and that cancellation — not the value at $d=4$ — is what makes the coefficient a rational number the same in every scheme that keeps the symmetry.

The sign is not in the integral. The integral gives a magnitude; the statement that this magnitude screens rather than antiscreens is QED's measured running, and the corpus uses that measurement as the anchor for the whole matter sector. [The scalar article](the-scalar-loop-and-its-seagull-one-sixth-and-the-factor-of-four.html) performs the same three steps for a spin-zero field and obtains $\frac13$ per complex scalar, a quarter of this number.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Sigma_{\imath\jmath,ab}$ | the one-loop vacuum polarization, $i\delta_{ab}(q^{2}\delta_{\imath\jmath}-q_{\imath}q_{\jmath})\Sigma$ |
| $P_{\imath\jmath}$ | the transverse projector $q^{2}\delta_{\imath\jmath}-q_{\imath}q_{\jmath}$ |
| $\Delta$ | $x(1-x)q^{2}$, the parameter integral's denominator |
| $\bar\epsilon$ | $1/\bar\epsilon=1/\epsilon-\gamma_E+\ln4\pi$ |
| $\frac43$ | the coefficient, $\frac{4\cdot2}{6}$ |

## Further Reading

- [The One-Loop Coefficient](the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html). The formula these five articles prove.
- [The Fermion and Scalar Loops](the-fermion-and-scalar-loops-weyl-dirac-majorana-and-the-count-of-states.html). The result, used, and the counting of states.
- [The Scalar Loop and Its Seagull](the-scalar-loop-and-its-seagull-one-sixth-and-the-factor-of-four.html). The same three steps at spin zero.
- [The Gluon and Ghost Loops](the-gluon-and-ghost-loops-the-transverse-projection-and-five-thirds-of-c-a.html). The same projector at spin one.
- [The Gauge Coefficient from NSVZ](the-gauge-coefficient-from-nsvz-eleven-thirds-of-c-a-from-an-exact-theorem.html). What this number is used to prove.
