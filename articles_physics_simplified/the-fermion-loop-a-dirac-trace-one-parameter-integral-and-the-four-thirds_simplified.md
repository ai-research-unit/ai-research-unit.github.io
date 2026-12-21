# __The Fermion Loop: A Dirac Trace, One Parameter Integral, and the $4/3$ (simplified)__

----> <a href="../articles_physics/the-fermion-loop-a-dirac-trace-one-parameter-integral-and-the-four-thirds.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** One Dirac fermion in a representation $R$ contributes $-\frac43T_R$ to the coefficient, and the $\frac43$ is arithmetic: the Dirac trace's four, the projection's two, and $\int_0^1x(1-x)\,dx=\frac16$. This article does the integral.

## The Load-Bearing Ideas

### 1. The amplitude and its three signs

$$
i\Sigma_{\imath\jmath,ab}=-g^{2}T_R\delta_{ab}\int d^{d}k\,\frac{\operatorname{tr}\left[\mathbf{g}_{\imath}\bigl(\mathbf{g}_{\alpha}k_{\alpha}+\mathbf{g}_{\alpha}q_{\alpha}\bigr)\mathbf{g}_{\jmath}\mathbf{g}_{\beta}k_{\beta}\right]}{k^{2}(k+q)^{2}},
$$

from $(ig)^{2}=-g^{2}$ at the vertices, $(i)^{2}=-1$ from the propagators, and $-1$ from the closed loop.

### 2. The trace

$$
\operatorname{tr}\left[\mathbf{g}_{\imath}\bigl(\mathbf{g}_{\alpha}k_{\alpha}+\mathbf{g}_{\alpha}q_{\alpha}\bigr)\mathbf{g}_{\jmath}\mathbf{g}_{\beta}k_{\beta}\right]=4\left[(k+q)_{\imath}k_{\jmath}+(k+q)_{\jmath}k_{\imath}-(g^{-1})_{\imath\jmath}(k^{2}+k\cdot q)\right].
$$

The $4$ is the spinor dimension; the $(g^{-1})_{\imath\jmath}$ subtraction is what a scalar loop does not have, and it is the whole difference between $\frac43$ and $\frac13$.

### 3. The shift, and what the numerator becomes

With $\ell=k+xq$, $\Delta=x(1-x)q^{2}$, and $\ell_{\imath}\ell_{\jmath}\to\frac1d\ell^{2}(g^{-1})_{\imath\jmath}$:

$$
\frac14\operatorname{tr}[\dots]\;\longrightarrow\;\frac{2-d}{d}\ell^{2}(g^{-1})_{\imath\jmath}-x(1-x)\left(2q_{\imath}q_{\jmath}-q^{2}(g^{-1})_{\imath\jmath}\right).
$$

### 4. The projection and the two integrals

$P_{\imath\jmath}=q^{2}g_{\imath\jmath}-q_{\imath}q_{\jmath}$ with $P_{\imath\jmath}q_{\imath}q_{\jmath}=0$, $P_{\imath\jmath}(g^{-1})_{\imath\jmath}=q^{2}(d-1)$, $P_{\imath\jmath}\ell_{\imath}\ell_{\jmath}\to q^{2}\ell^{2}\frac{d-1}{d}$. At the pole,

$$
\int d^{d}\ell\,\frac{1}{(\ell^{2}+\Delta)^{2}}=\frac{i}{16\pi^{2}}\frac{1}{\bar\epsilon},
\qquad
\int d^{d}\ell\,\frac{\ell^{2}}{(\ell^{2}+\Delta)^{2}}=-\frac{2\Delta\,i}{16\pi^{2}}\frac{1}{\bar\epsilon}.
$$

### 5. The result

$$
\Sigma\Big|_{\text{pole}}=-\frac{2}{3}\,\frac{3d-4}{d}\,T_R\,\frac{g^{2}}{16\pi^{2}}\frac{1}{\bar\epsilon}
\;\xrightarrow{d=4}\;-\frac43\,T_R\,\frac{g^{2}}{16\pi^{2}}\frac{1}{\bar\epsilon}.
$$

$\frac43=\frac{4\cdot2}{6}$: trace, projection at $d=4$, parameter integral. The $(d-1)$ of the projector cancels the $(d-1)$ on the other side; forgetting the division gives $4$ instead of $\frac43$ — a factor-three error that names itself.

### 6. From the pole to the coefficient

The matter Ward identity makes the quark–gluon vertex constant equal the quark field's, so $Z_g=Z_3^{-1/2}$ and the fermion's entry in $b_0$ is $-\frac43T_RN_f$. The sign — screening — is not in the integral; it is QED's measured running.

## Five-Sentence Summary

1. The fermion loop's transverse pole is $-\frac43T_R$ times $g^{2}/16\pi^{2}\bar\epsilon$.
2. The $\frac43$ is the trace's four times the projection's two divided by the parameter integral's sixth.
3. The $d$-dependence of the angular average and of the projector cancels exactly, which is why the coefficient is rational and scheme-independent.
4. The $(g^{-1})_{\imath\jmath}(k^{2}+k\cdot q)$ subtraction is the difference from the scalar loop, and it is worth a factor of four.
5. The sign is fixed by QED: one Dirac of unit charge gives $b_0=-\frac43$, measured.

## One-Sentence Version

A Dirac trace's four, a projector's two and a sixth: $-\frac43T_R$, computed and not quoted.

## What This Simplification Omits

- The full expansion of the numerator, the derivation of the second scalar integral from the first, and the notation table.
- The check list is folded into the six ideas.

Kept: the rules with the three signs; the trace; the shift and the numerator's two structures; the projector's three contractions and both pole integrals; the result with its $(d-1)$ cancellation and the factor-three error; the Ward-identity step to $b_0$; and the QED anchor.
