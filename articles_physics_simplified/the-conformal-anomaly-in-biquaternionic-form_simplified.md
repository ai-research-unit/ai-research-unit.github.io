# __The Conformal Anomaly in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-conformal-anomaly-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A classically scale-invariant theory responds to a local stretching of its arena at the quantum level, and the response $\mathcal{A}_{\mathrm{cfa}}=\sum_{\imath,\jmath}g_{\imath\jmath}T_{\imath\jmath}$ (the diagonal sum of the stress-tensor components) is fixed by the regulated determinant — specifically by the heat-kernel coefficient $a_{d/2}$ — so that the biquaternion framework contributes to the conformal anomaly only the multiplicity of the fibre: four complex (eight real) components per field, multiplying per-component weights the algebra does not fix.

## The Load-Bearing Ideas

### 1. The response, and what the classical theory says

A rescaling is the local stretch $g_{\imath\jmath}\to\exp(2\sigma(x))g_{\imath\jmath}$ with $\delta_{\sigma}g_{\imath\jmath}=2\sigma g_{\imath\jmath}$ of the arena metric $g_{\imath\jmath}$ (an object the article writes and declares once: the algebra's own metric is the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$), and the response is

$$
\delta_{\sigma}S=\int d^{d}x\sqrt{\lvert g\rvert}\,\sigma\,\mathcal{A}_{\mathrm{cfa}},\qquad
\mathcal{A}_{\mathrm{cfa}}=\sum_{\imath,\jmath}g_{\imath\jmath}T_{\imath\jmath},
$$

with $T_{\imath\jmath}$ the stress tensor taken with both indices low. On an arena whose metric is diagonal in the coordinates used this is the sum of the four diagonal entries, each with its weight. Weyl invariance is $\mathcal{A}_{\mathrm{cfa}}=0$.

For a massless scalar at the conformal coupling, the massless Dirac field and the Maxwell field in $d=4$, $\mathcal{A}_{\mathrm{cfa}}=0$ on shell. A mass term, a curvature coupling with non-critical coefficient and a dimensionful coupling break the invariance *explicitly*, and such breakings are not anomalous — they are present classically and their coefficients are fixed by the action rather than by the regulator. The anomaly is the part that cannot be removed. One normalisation must be got right: for the scalar the canonical tensor is not response-free even at the conformal coupling, and the improvement

$$
T_{\mathrm{imp},\imath\jmath}=T_{\mathrm{can},\imath\jmath}+\zeta\bigl(g_{\imath\jmath}\Box_{\Phi}-\nabla_{\imath}\nabla_{\jmath}\bigr)\xi^{2},\qquad \zeta=\frac{d-2}{4(d-1)},
$$

gives $\mathcal{A}_{\mathrm{cfa}}=0$ on shell: the added response is $\zeta(d-1)\Box_{\Phi}\xi^{2}$, which on shell is $2\zeta(d-1)\sum_{\imath}(\partial\xi/\partial R_{\imath})^{2}$ because $\Box_{\Phi}\xi^{2}=2\sum_{\imath}(\partial\xi/\partial R_{\imath})^{2}+2\xi\Box_{\Phi}\xi$ and the second term vanishes for a massless field, while the canonical response is $-\tfrac{d-2}{2}\sum_{\imath}(\partial\xi/\partial R_{\imath})^{2}$ — cancelling at $\zeta=(d-2)/(4(d-1))$, which is $\zeta=\tfrac16$ at $d=4$. A calculation that omits the improvement reports the canonical value and calls it the anomaly.

### 2. The quantum response is a property of the determinant

The one-loop contribution is $\Gamma_{1}[\xi;g]=\tfrac12\log\det S^{(2)}[\xi;g]$, with $S^{(2)}$ the second variation of the classical action about the background, and its response is

$$
\mathcal{A}_{\mathrm{cfa}}\big|_{\text{one loop}}=\frac{2}{\sqrt{\lvert g\rvert}}\sum_{\imath,\jmath}g_{\imath\jmath}\frac{\delta\Gamma_{1}}{\delta g_{\imath\jmath}},
$$

which is non-zero for a classically invariant theory — in path-integral language, the measure $\mathcal{D}\Xi$ is not invariant under the stretch, equivalently the regulated determinant is not.

Written as a sum over the spectrum, each eigenvalue $\eta$ of $S^{(2)}$ counted with its multiplicity, $\Gamma_{1}=-\tfrac12\int_{0}^{\infty}\frac{d\tau}{\tau}\sum_{\imath}e^{-\tau\eta}$ up to a divergent constant. Regulating with a proper-time cutoff, the heat kernel expands as

$$
\sum_{\imath}e^{-\tau\eta}\sim\frac{1}{(4\pi\tau)^{d/2}}\sum_{k\ge0}\tau^{k}\int d^{d}x\sqrt{\lvert g\rvert}\,a_{\imath},
$$

with $a_{\imath}$ the Seeley–DeWitt coefficient of order $k$, the first being $a_{0}=1$ for the minimal operator. Only $k=d/2$ survives renormalisation, because $\tau^{k-d/2}$ is logarithmically divergent exactly there, so

$$
\delta_{\sigma}\Gamma_{1}=\frac{1}{(4\pi)^{d/2}}\int d^{d}x\sqrt{\lvert g\rvert}\,\sigma\,a_{d/2}:
$$

the response is local and proportional to the single coefficient $a_{d/2}$, which is why the anomaly is a one-loop, one-coefficient statement rather than a tower of terms — $a_{d/2}$ is local and the higher coefficients are not. For a central operator the biquaternion coefficient is the scalar problem's coefficient times the dimension of the fibre; the operator's geometry supplies the curvature invariants, the algebra supplies only the dimension.

### 3. The multiplicity: four complex, eight real — and what it is not

A biquaternion field is an element of $\mathbb{B}$ at each point: four complex coefficients, eight real components, four per sector, and $\dim_{\mathbb{C}}\mathbb{B}=4$ is the multiplicity of the field space. When the fluctuation operator is central, each scalar eigenvalue occurs once per complex coordinate, so the coefficient of the response is four times the scalar one, eight in a real counting. When the operator is not central the four coordinates mix, each scalar eigenvalue being replaced by the four eigenvalues of a $4\times4$ matrix at each point; the coefficient is then read on the endomorphism of the fibre, and the dimension fixes only the leading term.

The derived forms, read off the multiplication of the units with $L(a)$, $R(b)$ the left and right multiplications on $\mathbb{B}$ as a complex vector space:

$$
\det L(a)=\langle a\rangle_{\natural}^{2},\qquad
\det\bigl(L(a)R(b)\bigr)=\langle a\rangle_{\natural}^{2}\langle b\rangle_{\natural}^{2},\qquad
\det(cI_{4})=c^{4}
$$

for central $c$ — verified on $100$ random complex pairs with residual below $2\times10^{-11}$ on every pair, the third exact to machine precision. A central multiplier acts on the fibre as one scalar, four times; a general two-sided operator mixes the coordinates and its determinant is the product of the two norms, not a fourth power of a scalar part.

The finite-dimensional shadow: for a complex $K$ on a space of dimension $n$, $\det(e^{s}K)=e^{ns}\det K$, hence $\partial_{s}\log\det(e^{s}K)|_{s=0}=n$ and $\partial_{s}\det(e^{s}K)|_{s=0}=n\det K$ — the first exact, so the others exact, a central difference with $h=10^{-6}$ returning the dimension to ten digits and, on a space of dimension four, returning $4$. The number two is not this field: $2\,\mathrm{Sc}\tilde Q$ is the scalar part of one element with the factor of the $2\times2$ image, and the state pairing $2\,\mathrm{Sc}(\tilde\zeta_{\Psi}\tilde H_{\Psi})$ counts nothing and regulates nothing — no determinant is taken with it.

### 4. The coefficients in two and four dimensions

In two dimensions, for a massless scalar,

$$
\mathcal{A}_{\mathrm{cfa}}=\frac{c_{\mathrm{2d}}}{24\pi}R,
$$

with $c_{\mathrm{2d}}=1$ for a real scalar and $2$ for a complex one, additive over decoupled fields; the coefficient is the Seeley–DeWitt value $a_{1}=R/6$ of the minimal scalar, since $\frac{1}{4\pi}a_{1}=R/(24\pi)$. A biquaternion scalar field carries eight real components and so contributes eight times the per-component number — a count of one field's components, not a claim that the field is eight independent scalars.

In four dimensions the response of a free field is

$$
\mathcal{A}_{\mathrm{cfa}}=\frac{1}{(4\pi)^{2}}\bigl(c\,W^{2}-a\,E_{4}+b\,\Box_{\Phi}R\bigr),
$$

with $E_{4}=\sum R_{\imath\jmath\rho\sigma}R_{\imath\jmath\rho\sigma}-4\sum R_{\imath\jmath}R_{\imath\jmath}+R^{2}$ (the Euler density) and $W^{2}$ the Weyl square; the minus on $E_{4}$ is Duff's convention, so a text writing $+aE_{4}$ defines $a$ with the opposite sign. With $n_{s}$ real scalars, $n_{f}$ Dirac fermions and $n_{v}$ vector fields,

$$
a=\frac{1}{90}\bigl(n_{s}+11n_{f}+62n_{v}\bigr),\qquad
c=\frac{1}{120}\bigl(n_{s}+6n_{f}+12n_{v}\bigr),
$$

both additive over decoupled fields and independent of the renormalised coupling. **The normalisation:** $a$'s $\frac{1}{90}$ is four times Duff's review's $\frac{1}{360}$, so corpus $a$'s are four times the review's and $a/c$ is untouched; $c$'s $\frac{1}{120}$ is the review's own. The per-field values:

| field | $n_{s}$ | $n_{f}$ | $n_{v}$ | $a$ | $c$ |
|---|---|---|---|---|---|
| real scalar | $1$ | $0$ | $0$ | $\tfrac{1}{90}$ | $\tfrac{1}{120}$ |
| Dirac fermion | $0$ | $1$ | $0$ | $\tfrac{11}{90}$ | $\tfrac{1}{20}$ |
| vector | $0$ | $0$ | $1$ | $\tfrac{62}{90}$ | $\tfrac{1}{10}$ |

The weights stand in the ratio $1:11:62$ for $a$ and $1:6:12$ for $c$; neither ratio is the algebra's — they are the spin weights of the standard heat kernel, and the algebra multiplies them by the fibre dimension. Two warnings: the symbol $c$ here is the Weyl-square coefficient, not the two-dimensional $c_{\mathrm{2d}}$ (the two share a letter in the literature and nothing else), and the $\Box_{\Phi}R$ term is the exception to scheme independence, its coefficient movable by a finite local counterterm, so only $a$ and $c$ are predictions of the field content.

### 5. Rescaling at the three levels, and what it is not

At level 1 the form is the biquaternion norm with metric $\delta_{\imath\jmath}$, and the rescaling is a change of its normalisation; it is not a change of the algebra, the basis or the sector split. At level 2 the same form is read on the material sector with $Q_{t}=iq'_{t}$, $Q_{\imath}=q_{\imath}$; the stretch rescales the level-1 form and the level-2 coefficients with it but does not change the $i r'_{t}$ assignment or the sector split — the minus of the material $\Box_{\Phi}$ coming from $i^{2}=-1$ in $\partial/\partial ir'_{t}$ and from nothing else, so no sign in the coefficients above is to be corrected on the basis of the level-1 form. Level 3 is the legacy array display, entering only as the standard transcription of the four-dimensional coefficients. A rescaling is not a coordinate transformation (it changes distances without changing coordinates), is not the Wick rotation (which rotates rather than rescales), and is not a Lorentz transformation (which preserves the level-1 form).

### 6. Relation to the beta function, and why one loop is final

For a coupling $g$ multiplying a marginal operator the response is proportional to the beta function, $\mathcal{A}_{\mathrm{cfa}}\supset\frac{\beta(g)}{2g}O$: the anomaly and the beta function are the same coefficient read in two ways, which is why the anomaly cannot be removed by a counterterm — removing it would contradict the running. In a conformal theory the anomaly is one-loop exact: higher loops add no new term of the anomalous form, because $a_{d/2}$ is local and the variation of the determinant is exhausted by it (Adler–Bardeen non-renormalisation) — so a one-loop anomaly computed here is not a first approximation.

Where the operator is massive with a mass term carrying one chirality into the other, the determinant does not factor and acquires a phase (the eta invariant of the operator family); the anomaly remains the curvature statement and the phase is its topological partner, which is what the $\theta$ vacuum reads. The mass term is right multiplication $\tilde\Xi\mapsto\nu_{m}\tilde\Xi(i\vec e_{x})$ with $\nu_{m}=mc/h$, and since the chirality basis operator multiplies on the right too and the two basis operators anticommute ($\vec e_{x}\vec e_{z}=-\vec e_{z}\vec e_{x}$), it exchanges $\tilde\Xi_{L}$ (the $-1$ chirality part) with $\tilde\Xi_{R}$ (the $+1$ part). The gradient multiplies on the left, where it commutes with the chirality operator, so the free pair is central; the massive operator is not block-diagonal, its determinant is not the product of the two free determinants, and the multiplicity of four is exact only for the free operator and the leading term of the massive one.

Finally, the cutoff: a proper-time cutoff at $\tau=\Lambda^{-2}$ makes the $k=d/2$ term diverge logarithmically, and a local counterterm built from curvature invariants absorbs it. The subtraction does not remove the response, because every such counterterm's own variation under the stretch is a local density of the same shape; what remains is the coefficient fixed by the field content — in four dimensions the Euler density and the Weyl square being the two surviving structures, which is why $a$ and $c$ are predictions while $\Box_{\Phi}R$ is not.

## What the Article Does Not Claim

- It does not attribute the anomaly to the algebra: the response is a property of the regulated determinant of $S^{(2)}$, and the algebra contributes neither the regulation nor the divergence.
- It does not claim the biquaternion scalar *is* a collection of independent complex scalars: the multiplicity is a count of one field's components.
- It does not claim the two-dimensional count two, or the state pairing, is the fibre count.
- It does not treat the $\Box_{\Phi}R$ coefficient as a prediction: it is scheme-dependent, unlike $a$ and $c$.
- It does not claim a rescaling is the Wick rotation, a coordinate change, or a Lorentz transformation.

## Five-Sentence Summary

1. A classically scale-invariant action has vanishing response $\mathcal{A}_{\mathrm{cfa}}=\sum g_{\imath\jmath}T_{\imath\jmath}$, the quantum regulated determinant does not, and the residue is the conformal anomaly.
2. The response is local and proportional to the single heat-kernel coefficient $a_{d/2}$, so the anomaly is one-loop exact and one coefficient.
3. A biquaternion field's fibre has complex dimension four and real dimension eight, so on a central operator the coefficient is four (eight) times the scalar one, with $\det L(a)=\langle a\rangle_{\natural}^{2}$ and $\det(cI_{4})=c^{4}$.
4. In four dimensions the coefficients $a=(n_{s}+11n_{f}+62n_{v})/90$ and $c=(n_{s}+6n_{f}+12n_{v})/120$ are additive and scheme-independent, their weights $1:11:62$ and $1:6:12$ coming from the standard heat kernel, not the algebra.
5. A rescaling touches only the level-1 form — not the algebra, the $ir'_{t}$ assignment or the sector split — and the response is the same coefficient as the beta function, with the massive non-central case leaving a phase for the $\theta$ vacuum.

## One-Sentence Version

The conformal anomaly in the biquaternion framework is the variation of the regulated determinant under a local stretch, fixed by the heat-kernel coefficient $a_{d/2}$ and weighted only by the four-complex-dimensional fibre, with the standard scalar, fermion and vector weights left untouched.

## What This Simplification Omits

- The introduction's five-point programme and its comparison with the $\theta$-vacuum article, the detailed conventions discussion of the arena metric and of the word "trace", the derivation of the gradient-square identity and the mixed-term remark, the itemized accounting of established versus interpretation, the summary, the summary of notation, and the further reading.

Kept: the stretch and response with the improvement term and $\zeta=\tfrac16$; the one-loop determinant, the spectral sum, the heat-kernel expansion with $a_{d/2}$; the centrality condition and the fibre count; all three determinant identities with the $2\times10^{-11}$ residual and the $h=10^{-6}$ check; the two- and four-dimensional boxed formulas with the convention warning; the coefficient formulas, the weights table and the $\Box_{\Phi}R$ caveat; the three levels and the three non-equivalences; the beta-function proportionality and one-loop exactness; the mass term and the phase; and the proper-time cutoff with the reason the response survives subtraction.
