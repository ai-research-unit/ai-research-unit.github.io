# __The Functional Determinant in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-functional-determinant-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion algebra's determinant of a single element is the biquaternion norm, $\det\mathsf{M}_{2}(\tilde Q)=\mathrm{Sc}(\tilde Q\tilde Q^{\natural})=\langle\tilde Q\rangle_{\natural}$, so a zero determinant is a zero divisor, and left and right multiplication on the algebra both have determinant $\langle\tilde Q\rangle_{\natural}^{2}$; the further powers on an ideal and on the field's fibre ($\kappa^{2}$ and $\kappa^{4}$) are the algebra's, while the regularization that gives the divergent product its meaning is not.

## The Load-Bearing Ideas

### 1. The fundamental determinant is the norm

For $\tilde Q\in\mathbb{B}$ with $\mathsf{M}_{2}$ the isomorphism onto $M_{2}(\mathbb{C})$ and $\langle\cdot\rangle_{\natural}$ the biquaternion norm,

$$
\det\mathsf{M}_{2}(\tilde Q)=\mathrm{Sc}\bigl(\tilde Q\tilde Q^{\natural}\bigr)=\langle\tilde Q\rangle_{\natural},
$$

a central scalar: both sides are polynomial in the four coefficients, they agree on the basis ($\mathsf{M}_{2}(e_{t})=I_{2}$ gives $1$; $\mathsf{M}_{2}(\vec e_{\imath})=-i\sigma_{\imath}$ has $\det=1$ and $\langle\vec e_{\imath}\rangle_{\natural}=-\vec e_{\imath}^{2}=e_{t}$, also $1$), and both are multiplicative, since $\langle\tilde Q_{3}\tilde Q_{1}\rangle_{\natural}=\tilde Q_{3}\langle\tilde Q_{1}\rangle_{\natural}\tilde Q_{3}^{\natural}=\langle\tilde Q_{3}\rangle_{\natural}\langle\tilde Q_{1}\rangle_{\natural}$ by the centrality of the norm. This is the same object that supplies the Minkowski interval.

### 2. Left and right multiplication have the square

Regarded as a four-complex-dimensional space, the algebra's left and right multiplications have equal determinants:

$$
\det L_{\tilde Q}=\det R_{\tilde Q}=\langle\tilde Q\rangle_{\natural}^{2}.
$$

Under $\mathsf{M}_{2}$, left multiplication becomes $P\otimes I_{2}$ in the matrix-unit basis with $P=\mathsf{M}_{2}(\tilde Q)$ and determinant $(\det P)^{2}$; right multiplication becomes $I_{2}\otimes P^{T}$, with the same determinant — so both are the square of the fundamental one, and there is no separate "left determinant" and "right determinant". Numerically, for $\tilde Q=(0.7+0.2i)e_{t}+(0.3-0.5i)\vec e_{x}+(-0.2+0.4i)\vec e_{y}+(0.1+0.6i)\vec e_{z}$ one finds $\det\mathsf{M}_{2}(\tilde Q)=-0.180000-0.060000\,i=\mathrm{Sc}(\tilde Q\tilde Q^{\natural})$ to the accuracy shown, and the $4\times4$ multiplication matrices give

$$
\det L_{\tilde Q}=0.0288000+0.0216000\,i=\det R_{\tilde Q}=\bigl(\det\mathsf{M}_{2}(\tilde Q)\bigr)^{2},
$$

the eigenvalues of $\mathsf{M}_{2}(\tilde Q)$ being $1.520333+0.407233i$ and $-0.120333-0.007233i$, whose product is $-0.18-0.06i$ as required. The interpretation: a vanishing determinant is a vanishing norm, an element of the zero-divisor cone; in the material reading $Q_{t}=ir'_{t}$ that condition is $-r_{t}^{\prime2}+r_{x}^{2}+r_{y}^{2}+r_{z}^{2}=0$, the light cone, so there the singular locus and the light cone coincide — but over the whole algebra $Q_{t}^{2}+Q_{x}^{2}+Q_{y}^{2}+Q_{z}^{2}=0$ has real solutions forming a six-real-dimensional set for general complex coefficients, strictly larger than the three-dimensional light cone, which is the material-sector section of the zero-divisor cone.

### 3. On an ideal and on the field's fibre the powers are two and four

A field's fluctuation operator $S^{(2)}$ acts on the algebra's four complex dimensions — eight real — per mode, and the algebra is the direct sum of two minimal left ideals, each $\mathbb{B}\tilde Q_{\mathrm{id}}(\vec u)\cong\mathbb{C}^{2}$; for a central $S^{(2)}=\kappa e_{t}$ (for instance the free kinetic operator at a mode, $\kappa=N(\tilde Q_{\Phi})+4\pi^{2}\nu_{m}^{2}=\mathcal{M}(\tilde Q_{\Phi})$) the central eigenvalue contributes once per complex dimension and the second ideal doubles the count:

$$
\det\bigl(\kappa e_{t}\bigr)\big|_{\text{ideal}}=\kappa^{2},\qquad
\det\bigl(\kappa e_{t}\bigr)\big|_{\mathbb{B}}=\kappa^{4}.
$$

The framework's determinant is defined once the fibre is chosen, and the fibre is the algebra on which the field takes its values; when $S^{(2)}$ is not central — the value-mixing Dirac mass is the example — the two values mix and the determinant does not factor.

### 4. In the Gaussian integral the two counts agree, and that is the check

For the quadratic action the Gaussian leaves $(\det W_{\mathrm{kinetic}})^{-1/2}$ with the determinant on the field's eight real dimensions; since a central operator's determinant there is the eighth power of its value, the inverse square root is the fourth power, $\kappa^{-4}$ per mode, which is four real dimensions per sector at power $-2$ multiplied together. Both routes must agree: the complex Gaussian on four complex dimensions gives $1/\det W=\kappa^{-4}$ with $\Gamma_{1}=\log\det W=4\log\kappa$, and the real Gaussian on eight real dimensions gives $(\kappa^{8})^{-1/2}=\kappa^{-4}$ with $\Gamma_{1}=\tfrac12\log\kappa^{8}=4\log\kappa$, identical because $(\det_{\mathbb{R}})^{-1/2}=\lvert\det_{\mathbb{C}}\rvert^{-1}$ for a central positive operator; only the intermediate powers differ, and only in the normalisation of $Z_{0}$. What would *not* be consistent is $\kappa^{2}$ beside $\tfrac12\log\kappa^{2}$ — that is the count of the centre, and the field is not the centre. So the one-loop effective action

$$
\Gamma_{1}[\tilde\Xi_{\mathrm{cl}}]=\tfrac12\,\mathrm{tr}\log S^{(2)}[\tilde\Xi_{\mathrm{cl}}]
$$

and the determinant are the same object, and for the free scalar $\Gamma_{1}=\tfrac12\sum_{\text{modes}}\log(\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}+4\pi^{2}\nu_{m}^{2})^{8}=4\sum_{\text{modes}}\log(4\pi^{2}\nu_{\mathrm{eu}}^{2}+4\pi^{2}\nu_{m}^{2})$ in the Euclidean case — eight times the free energy of a real scalar and four times that of a complex one.

### 5. Regularization is transcribed, and only ratios are meaningful

The determinant is a divergent product, so its regularized value is defined by

$$
\zeta_{S^{(2)}}(s)=\sum_{n}\eta_{n}^{-s},\qquad \log\det S^{(2)}=-\left.\frac{d\zeta_{S^{(2)}}}{ds}\right|_{s=0},
$$

which for a single mode with eigenvalue $\eta$ reduces to the ordinary logarithm; the zeta function is evaluated from the heat kernel, $\zeta(s)=\tfrac{1}{\Gamma(s)}\int_{0}^{\infty}dr'_{t}\,r_{t}^{\prime s-1}G_{\mathrm{prop}}(r'_{t})$ with $G_{\mathrm{prop}}(r'_{t})=\mathrm{tr}\,e^{-r'_{t}S^{(2)}}$, whose small-$r'_{t}$ expansion $G_{\mathrm{prop}}\sim(4\pi r'_{t})^{-d/2}\sum_{n}a_{n}r_{t}^{\prime n}$ gives $\zeta(0)$ and the derivative at $0$ through the Seeley–DeWitt coefficients. Different schemes (zeta, proper time with a cutoff, dimensional regularization) differ by local counterterms, so only *ratios* of determinants of operators of the same type are scheme-independent; in the framework such a statement compares two determinants on the same module — the fibre's dimension cancels — and the variation $\tfrac{\delta}{\delta\xi}\log\det S^{(2)}=\mathrm{tr}((S^{(2)})^{-1}\delta S^{(2)}/\delta\xi)$ is the practical route, computing the propagator and integrating the trace rather than the product.

### 6. The fermionic determinant, its phase, and the conformal variation

Integrating out a fermion gives a determinant rather than an inverse square root: $\int\mathcal{D}\tilde\Xi^{\natural}\mathcal{D}\tilde\Xi\,e^{-\tilde\Xi^{\natural}\mathcal{F}\tilde\Xi}=\det\mathcal{F}$ with, for the chiral pair's module representative,

$$
\mathcal{F}=\begin{pmatrix}-2\pi\nu_{m}&\mathcal{F}_{R}\\ \mathcal{F}_{L}&-2\pi\nu_{m}\end{pmatrix},
$$

so the mass acts within each block and the derivative terms carry one block into the other and the two values are coupled; for scalar blocks the determinant is the elementary $4\pi^{2}\nu_{m}^{2}-\mathcal{F}_{R}\mathcal{F}_{L}$, checked at $2\pi\nu_{m}=1.3$, $\mathcal{F}_{R}=0.7+0.4i$, $\mathcal{F}_{L}=0.9-0.2i$, giving

$$
\det\mathcal{F}=0.980000-0.220000\,i=4\pi^{2}\nu_{m}^{2}-\mathcal{F}_{R}\mathcal{F}_{L}.
$$

In general $\det\mathcal{F}=\det(\mathcal{F}_{L}\mathcal{F}_{R}-4\pi^{2}\nu_{m}^{2})$ up to a sign fixed by the dimension; in the massless case the block formula $\det\begin{pmatrix}0&A\\B&0\end{pmatrix}=(-1)^{n}\det A\det B$ holds, checked at $n=2$ with $A=\begin{pmatrix}1&2i\\0.5&3\end{pmatrix}$, $B=\begin{pmatrix}2&0.1\\0.3&i\end{pmatrix}$ giving $1.91000+6.03000\,i=\det A\det B$ — so the determinant factorizes over the chiralities only when massless, and the mass term, being the right-multiplication operator that relates the ideals, is exactly what spoils the factorization, the same non-centrality that broke the sector factorization of the free integral. If $\mathcal{F}$ is Hermitian the determinant is real and its sign is physical (the fermion sign problem); if not — generic for a chiral or $\theta$-dependent operator — it is complex, $\det\mathcal{F}=\lvert\det\mathcal{F}\rvert e^{i\theta_{\mathrm{pha},\mathcal{F}}}$, and along a family interpolating between Hermitian endpoints the phase is the eta invariant,

$$
\theta_{\mathrm{pha},\mathcal{F}(r'_{t})}=\frac{\pi}{2}\,\digamma_{\mathrm{fac}}\bigl(\mathcal{F}(r'_{t})\bigr)+\text{const},
\qquad \digamma_{\mathrm{fac}}=\zeta_{\mathcal{F}}(0),\quad \zeta_{\mathcal{F}}(s)=\sum_{n}\mathrm{sign}(\eta_{n})\lvert\eta_{n}\rvert^{-s},
$$

a spectral asymmetry in the Atiyah–Patodi–Singer sense; the $\pi/2$ with the plus sign is the convention in which $\det\mathcal{F}=\lvert\det\mathcal{F}\rvert e^{i\pi\eta/2}$, the opposite convention writing $-i\pi\eta/2$, and the additive constant absorbing the scheme-dependent part — and this eta invariant is the analytic home of the $\theta_{\mathrm{vac}}$ vacuum, the biquaternion content being that the asymmetry counted is the two-minimal-left-ideal structure and the mass term is the right-multiplication operator between them. Finally, under a Weyl rescaling $g_{\imath\jmath}\to e^{2\sigma}g_{\imath\jmath}$ the regularized determinant is not invariant even for a classically conformal theory, $\delta_{\sigma}\log\det S^{(2)}\neq0$, with $\langle\sum_{\imath}\varepsilon_{\imath}T_{\imath\imath}\rangle=-\tfrac{1}{\sqrt{g}}\sum_{\imath,\jmath}g_{\imath\jmath}\delta\Gamma_{1}/\delta g_{\imath\jmath}$ — the conformal anomaly, whose coefficient is the Seeley–DeWitt coefficient $a_{d/2}$ (in $d=4$ the standard combination of $C^{2}$, $E$ and $\Box R$), carrying the fibre's dimension and the sector structure. The magnitude's conformal variation and the phase's nontriviality are two faces of the same configuration-space topology: the anomaly and the $\theta_{\mathrm{vac}}$ vacuum.

## What the Article Does Not Claim

- It does not supply the regularization: zeta functions, heat kernels and proper time are standard and transcribed; the algebra supplies only the operator they act on.
- It does not claim the unnormalised determinant is physical: it diverges, and only ratios on a fixed fibre are scheme-independent.
- It does not claim the fermionic determinant factors: the mass couples the values, and factorization holds only in the massless case.
- It does not claim the zero-divisor cone is the light cone: it is six-real-dimensional in general, the light cone being the material-sector section.
- It does not compute the anomaly or the $\theta_{\mathrm{vac}}$ vacuum, which are referred to the companion articles.

## Five-Sentence Summary

1. The determinant of a single biquaternion is the scalar part of its norm, so a vanishing determinant means a zero divisor.
2. Left and right multiplication on the algebra have equal determinants, the square of that norm.
3. On one minimal ideal a central operator contributes $\kappa^{2}$ and on the field's fibre $\kappa^{4}$, which reproduces the Gaussian power $\kappa^{-4}$ on eight real dimensions.
4. The determinant is a divergent product regularized by the zeta function of the operator, with only ratios scheme-independent.
5. The fermionic determinant does not factor because the mass couples the values, and its phase and conformal variation are the eta invariant and the anomaly.

## One-Sentence Version

The biquaternion algebra's determinant is its norm — squared for the regular representation, and raised to the ideal and fibre dimensions for field operators — while every regularization step that makes the divergent product finite, and every consequence drawn from it, is standard field theory transcribed into the framework's notation.

## What This Simplification Omits

- The introduction's survey of findings, the mode-product and Ray–Singer torsion discussion, the propagator-variation identity's derivation, the section separating established results from interpretation, the summary, the summary of notation, and the further reading.

Kept: the norm proposition with its basis-and-multiplicativity proof; the regular-representation proposition with both matrices and all the numerical values ($-0.180000-0.060000i$, $0.0288000+0.0216000i$, both eigenvalues); the zero-divisor and light-cone reading with the six-real-dimensional caveat; the $\kappa^{2}/\kappa^{4}$ powers; the two-route agreement in the Gaussian with $\Gamma_{1}$ and the free case; the zeta and heat-kernel formulas with scheme dependence; the fermionic determinant with both numerical checks ($0.980000-0.220000i$, $1.91000+6.03000i$) and the massless factorization; the eta-invariant phase with its convention; and the conformal variation with $a_{d/2}$.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the operator's eigenbasis, and the projection read is the mode's weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
