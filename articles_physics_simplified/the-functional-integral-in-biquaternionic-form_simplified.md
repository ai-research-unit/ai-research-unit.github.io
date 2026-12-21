# __The Functional Integral in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-functional-integral-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** What the biquaternion algebra contributes to the functional integral is the scalar extraction — the real part of the trace, $\langle\tilde Q,\tilde Q_{1}\rangle_{\mathbb{R}}=2\,\mathrm{Re}\,\mathrm{Sc}(\tilde Q^{*}\tilde Q_{1})$, which turns an algebra-valued Lagrangian into a number — and with it an exact real Gaussian on the field's eight real dimensions, a factorization of the free integral over the two sectors, and a Euclidean rotation that is a relabeling inside the algebra; the measure, the configuration space and the regulator it does not supply.

## The Load-Bearing Ideas

### 1. The field, the sector split, and why the action must be a scalar

The field is a map $\tilde\Xi:\mathbb{B}_{\Phi}\to\mathbb{B}$ with four complex coefficients — eight real components — at every point, split as $\tilde\Xi=\tilde\Xi_{-}+\tilde\Xi_{+}$ with $\tilde\Xi_{-}=\tfrac12(\tilde\Xi+\tilde\Xi^{\flat})\in\mathbb{B}_{\Phi}$ and $\tilde\Xi_{+}=\tfrac12(\tilde\Xi-\tilde\Xi^{\flat})\in\mathbb{B}_{\Psi}$, where $\flat=-{}^{*}$ is anti-Hermitian conjugation. A biquaternion is not a number, so a Lagrangian built from $\tilde\Xi$ is not automatically an action; the extraction is the trace, whose $e_{t}$ coefficient $\mathrm{Sc}(\tilde Q)=Q_{t}$ is the scalar part, and since that is complex the physical action is its real part, equivalently the real bilinear form $\langle\tilde Q,\tilde Q_{1}\rangle_{\mathbb{R}}=2\,\mathrm{Re}\,\mathrm{Sc}(\tilde Q^{*}\tilde Q_{1})$ — twice the real part of the corpus's Hermitian form with the slots read in the other order, and distinct from the sign split of the biquaternion norm $\langle\cdot\rangle_{\natural}$. Hence for the central kinetic operator $W_{\mathrm{kinetic}}=\Box_{\Phi}-4\pi^{2}\nu_{m}^{2}$ (with $\Box_{\Phi}=\tilde\nabla_{\Phi}(\tilde\nabla_{\Phi})^{\natural}=\sum_{\imath}\partial^{2}/\partial R_{\imath}^{2}$ and $\nu_{m}=m$ the mass wave number),

$$
S[\tilde\Xi]=\tfrac12\int d^{4}r\,\bigl\langle\tilde\Xi,W_{\mathrm{kinetic}}\tilde\Xi\bigr\rangle_{\mathbb{R}}+S_{\mathrm{int}}[\tilde\Xi]=\int d^{4}r\,\mathrm{Sc}\bigl(\tilde\Xi^{*}W_{\mathrm{kinetic}}\tilde\Xi\bigr)+S_{\mathrm{int}}[\tilde\Xi].
$$

Three properties follow: the integrand is the real part of a trace, hence a number; the quadratic term is invariant under left and right multiplication by unit real quaternions, $\tilde\Xi\mapsto\tilde U\tilde\Xi$ and $\tilde\Xi\mapsto\tilde\Xi\tilde u$ with $\langle\tilde U\rangle_{\natural}=\langle\tilde u\rangle_{\natural}=e_{t}$, so the free field carries an $SU(2)\times SU(2)$ global symmetry at the quadratic level (what survives interactions is a question about $S_{\mathrm{int}}$); and a central $W_{\mathrm{kinetic}}$ is sector-blind, not mixing $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$. The Dirac mass is the exception: it is linear, value-mixing ($\tilde\nabla_{\Phi}\tilde\Xi_{R}=2\pi\nu_{m}\tilde\Xi_{L}$, $(\tilde\nabla_{\Phi})^{\natural}\tilde\Xi_{L}=2\pi\nu_{m}\tilde\Xi_{R}$) and acts as a *right* multiplication, which is what lets it relate the two values; the scalar mass term above is central and sector-diagonal, carrying each sector into itself, and the difference is exactly whether $W_{\mathrm{kinetic}}$ is central.

### 2. The Gaussian is the *real* Gaussian, on eight real dimensions

For $\xi\in\mathbb{R}^{n}$ and real symmetric positive-definite $A$, $\int d^{n}\xi\,e^{-\frac12\xi^{T}A\xi+J^{T}\xi}=(2\pi)^{n/2}(\det A)^{-1/2}e^{\frac12J^{T}A^{-1}J}$ with $W[J]-W[0]=\tfrac12J^{T}A^{-1}J$; for a complex field and Hermitian $K$ the standard form carries no $\tfrac12$ and reads $(2\pi)^{n}(\det K)^{-1}e^{J^{\dagger}K^{-1}J}$ with $W[J]-W[0]=J^{\dagger}K^{-1}J$ — the two differ by a factor $2$ in the exponent and a factor $2$ in the power of $2\pi$. The biquaternion integral is the *real* one, because its quadratic form is built from $\langle\cdot,\cdot\rangle_{\mathbb{R}}$ and not from a complex inner product, and the count is eight real components, not the two complex dimensions of the minimal left ideal $\mathbb{B}\tilde Q_{\mathrm{id}}(\vec u)\cong\mathbb{C}^{2}$, which is the chiral value of the field and not the field: the determinant is taken on the eight real dimensions, so a central operator contributes the per-mode power $W_{\mathrm{kinetic}}^{-4}$ for the field and $W_{\mathrm{kinetic}}^{-2}$ for one sector. In the Euclidean reading the operator is $-\Box_{\Phi}+4\pi^{2}\nu_{m}^{2}$, whose value on a mode is $4\pi^{2}(\nu_{\mathrm{eu}}^{2}+\nu_{m}^{2})$; the Lorentzian $W_{\mathrm{kinetic}}$ is its negative, and the sign leaves the determinant unchanged because the dimension, eight, is even.

### 3. The finite-dimensional verification

The real identity was checked on a real symmetric matrix $A_{\mathrm{cph}}$ — the matrix of the quadratic form in a real basis, which for the field is $W_{\mathrm{kinetic}}$ on the eight real components:

$$
A_{\mathrm{cph}}=\begin{pmatrix}2&0.5&0\\0.5&1.5&0.3\\0&0.3&1.2\end{pmatrix},\qquad \det A_{\mathrm{cph}}=3.12 ,
$$

giving $Z_{0}=(2\pi)^{3/2}(\det A_{\mathrm{cph}})^{-1/2}=8.9165$ and, for $J=(0.4,-0.7,1.1)$, $Z[J]=Z_{0}\exp(\tfrac12J^{T}A_{\mathrm{cph}}^{-1}J)=23.964$, both to the accuracy shown; the complex form gives the correspondingly larger prefactor $79.5$ for the same matrix, and in one dimension $W[J]-W[0]=J^{2}/(2a)$ was checked at $a=1.7$, $J=0.9$, giving $0.23824$. The source-dependent part of the free energy is the free action evaluated at $\xi=A^{-1}J$, with the factor $\tfrac12$ that the real Gaussian produces.

### 4. Sector factorization: the cross term is purely imaginary

Expanding the real form on $\tilde\Xi=\tilde\Xi_{-}+\tilde\Xi_{+}$ gives two sector norms and two cross terms, and the cross terms vanish identically:

$$
2\,\mathrm{Re}\,\mathrm{Sc}\bigl(\tilde\Xi_{-}^{*}W_{\mathrm{kinetic}}\tilde\Xi_{+}\bigr)=0=2\,\mathrm{Re}\,\mathrm{Sc}\bigl(\tilde\Xi_{+}^{*}W_{\mathrm{kinetic}}\tilde\Xi_{-}\bigr)
\qquad\text{for all }\tilde\Xi_{-}\in\mathbb{B}_{\Phi},\ \tilde\Xi_{+}\in\mathbb{B}_{\Psi}.
$$

The proof is one line of conjugation: for $a\in\mathbb{B}_{\Phi}$ and $b\in\mathbb{B}_{\Psi}$ one has $a^{*}=-a$ and $b^{*}=b$, so $(ab)^{*}=b^{*}a^{*}=-ba$, and since the scalar part is symmetric, $\mathrm{Sc}(ab)=\mathrm{Sc}(ba)=-\overline{\mathrm{Sc}(ab)}$ — the scalar part of the cross product is purely imaginary and its real part is exactly zero; a central real $W_{\mathrm{kinetic}}$ commutes with the conjugation and changes nothing. The statement was also checked on the four units: with $Q_{t}=iq'_{t}$, $Q_{\imath}=q_{\imath}$ in the material sector and $Q_{t}=q_{t}$, $Q_{\imath}=iq'_{\imath}$ in the informational one, each term is $2\,\mathrm{Re}\,\mathrm{Sc}(e_{\imath}^{*}W_{\mathrm{kinetic}}e_{\jmath})$ times a product of one material and one informational coordinate, and that product is purely imaginary on all $4\times4=16$ pairs. The free quadratic form is therefore block diagonal and the free integral factorizes,

$$
Z_{0}[\tilde J_{\Phi}]=Z_{-}[J_{-}]\,Z_{+}[J_{+}],
$$

each factor a Gaussian on one sector's four real dimensions with prefactor power $-2$, the two adding to the field's $-4$; the sectors are coupled only through an interaction $S_{\mathrm{int}}$ that is not sector-diagonal, a central kinetic operator being unable to couple them while a value-mixing Dirac mass can. Consistently, for block-diagonal $W_{\mathrm{kinetic}}=\mathrm{diag}(K_{-},K_{+})$ one has $\det W_{\mathrm{kinetic}}=\det K_{-}\det K_{+}$, so $(\det K_{-})^{-1/2}(\det K_{+})^{-1/2}=(\det W_{\mathrm{kinetic}})^{-1/2}$, and the linear change of variable to the pair contributes a constant Jacobian absorbed in the measure.

### 5. The free scalar field, and what the determinant gives

After the Wick rotation the free action of a real scalar is

$$
S_{E}[\xi]=\tfrac12\int d^{4}r_{E}\,\xi\bigl(-\Box_{\Phi}+4\pi^{2}\nu_{m}^{2}\bigr)\xi ,
$$

with kinetic operator $4\pi^{2}\nu_{\mathrm{eu}}^{2}+4\pi^{2}\nu_{m}^{2}$ in wave-number space, since $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}=N$ becomes $4\pi^{2}\nu_{\mathrm{eu}}^{2}$ after the rotation; the mass enters only through $\nu_{m}=m$, with no factor of the speed in the operator. Then

$$
Z_{0}[J]=\exp\Bigl(\tfrac12\int d^{4}\nu_{\mathrm{eu}}\,\frac{J(-\nu)J(\nu)}{4\pi^{2}(\nu_{\mathrm{eu}}^{2}+\nu_{m}^{2})}\Bigr),
\qquad
\langle\xi(x)\xi(y)\rangle=\int d^{4}\nu_{\mathrm{eu}}\,\frac{e^{2\pi i\,\nu_{\mathrm{eu}}\cdot(x-y)}}{4\pi^{2}(\nu_{\mathrm{eu}}^{2}+\nu_{m}^{2})}\to D_{F}(x-y),
$$

the Feynman propagator, whose pole in the Lorentzian continuation sits at $\nu_{t}^{\prime2}-\nu_{\Phi}^{2}=\nu_{m}^{2}$ with the $i\epsilon$ shifting it along the $i r'_{t}$ axis — so the integral reproduces the propagator from the quadratic action and the algebra's role is confined to naming the central scalar and the axis of the continuation. The free determinant is $\prod_{\text{modes}}(4\pi^{2}(\nu_{\mathrm{eu}}^{2}+\nu_{m}^{2}))^{8}$ with prefactor $\prod_{\text{modes}}(4\pi^{2}(\nu_{\mathrm{eu}}^{2}+\nu_{m}^{2}))^{-4}$ — one inverse power per two real dimensions — and the one-loop free energy is

$$
\Gamma_{1}=4\sum_{\text{modes}}\log\bigl(4\pi^{2}(\nu_{\mathrm{eu}}^{2}+\nu_{m}^{2})\bigr),
$$

eight times that of a real scalar and four times that of a complex one; this determinant is divergent and requires regularization, which the functional-determinant and conformal-anomaly articles treat — here only the reduction is recorded. Note that the sectors are *not* independent fields: they are related by multiplication by the central $i$, $\mathbb{B}_{\Phi}=i\mathbb{B}_{\Psi}$, so the split is a decomposition of one field into graded parts and not a doubling of content.

### 6. The Euclidean rotation is a relabeling, and the measure is the gap

The rotation replaces material time by imaginary time, $r'_{t}\mapsto-i\tau$, in the framework the identification $\mathbb{B}_{\Phi}\to\mathbb{B}_{H}$ with $ir'_{t}e_{t}\mapsto \tau e_{t}$ — the relabeling $i(-i\tau)=\tau$ — under which $Q_{t}=iq'_{t}$ becomes the real $Q_{t}=\tau$, the interval $-r_{t}^{\prime2}+r_{x}^{2}+r_{y}^{2}+r_{z}^{2}$ becomes the sum of squares $\sum_{\imath}Q_{\imath}^{2}$, and

$$
e^{iS[\tilde\Xi]}\to e^{-S_{E}[\tilde\Xi]},\qquad
S_{E}[\tilde\Xi]=\int d^{4}r_{E}\,\mathrm{Sc}\bigl(\tilde\Xi^{*}(-\Box_{\Phi}+4\pi^{2}\nu_{m}^{2})\tilde\Xi\bigr)\ge0
$$

on the dominating configurations, so the Gaussian weight is bounded and the finite-dimensional integrals converge. This is a relabeling *within the algebra*, not a rotation of a real time axis into an imaginary one — the imaginary unit is already present, and the rotation moves the coefficient between the anti-Hermitian and real-quaternion subspaces; that is why the $i\epsilon$ prescription and the Wick rotation locate the same axis. The measure is a product over sites or modes of eight real differentials per site (four per sector), $\mathcal{D}\tilde\Xi=\prod_{x}\prod_{\imath}d(\mathrm{Re}\,\Xi_{\imath})\,d(\mathrm{Im}\,\Xi_{\imath})$, and the algebra fixes only the *number* of components and the fact that the measure is the module's volume form. The gap: the algebra does not supply the space of field configurations (infinite-dimensional, outside a finite-dimensional algebra), the action beyond its quadratic part, the choice of regulator, or the definition of the continuum measure — these are transcribed analytic data. For fermions, on the spinor-module representative, the Grassmann integral returns a determinant rather than an inverse square root, $\int\mathcal{D}\tilde\Xi^{\dagger}\mathcal{D}\tilde\Xi\,e^{-\tilde\Xi^{\dagger}iR_{\mathrm{axf},\vec e_{x}}\mathcal{F}\tilde\Xi}=\det\mathcal{F}$ with $\mathcal{F}=\begin{pmatrix}-2\pi\nu_{m}&\mathcal{F}_{R}\\ \mathcal{F}_{L}&-2\pi\nu_{m}\end{pmatrix}$, so $\det\mathcal{F}=4\pi^{2}\nu_{m}^{2}-\mathcal{F}_{R}\mathcal{F}_{L}$ for scalar blocks, the biquaternion content being the module and the right-multiplication form of the mass.

## What the Article Does Not Claim

- It does not supply the measure, the configuration space, the action beyond quadratic order, the regulator, or the continuum measure; the gap is stated, not closed.
- It does not claim the two sectors are independent fields: they are related by the central $i$, so the split is a decomposition, not a doubling.
- It does not compute the functional determinant: it is divergent, and regularization, its dependence, and the conformal anomaly belong to the companion articles.
- It does not claim the biquaternion field integral is the complex Gaussian: it is the real one, and the complex display is recorded only for comparison.
- It does not claim the Wick rotation rotates a real axis: it relabels a coefficient already inside the algebra.

## Five-Sentence Summary

1. A biquaternion Lagrangian becomes an action only through the scalar extraction, the real part of the trace, so the quadratic action is $\tfrac12\int\langle\tilde\Xi,W_{\mathrm{kinetic}}\tilde\Xi\rangle_{\mathbb{R}}$.
2. Because that form is real, the biquaternion Gaussian is the real Gaussian on eight real dimensions, with determinant power $-4$ for the field and $-2$ per sector.
3. The cross terms between the two sectors have purely imaginary scalar part, so the free quadratic form is block diagonal and the free integral factorizes.
4. The Gaussian reproduces the Feynman propagator from the quadratic action and gives a one-loop free energy four times that of a complex scalar.
5. The Euclidean rotation is a relabeling inside the algebra that makes the weight decaying, while the measure and configuration space remain outside it.

## One-Sentence Version

The biquaternion algebra's contribution to the functional integral is the scalar extraction that makes the weight a number, and from it follow a real Gaussian on eight real dimensions, an exact sector factorization of the free theory, and a Euclidean rotation that is a relabeling rather than a rotation.

## What This Simplification Omits

- The extended comparison of the functional integral with the path integral and with Dirac's generalized transformation function, the $SU(2)\times SU(2)$ discussion beyond one line, the section on localization to a causally complete region (causal complements, the double light cone, the wedge, isotony and Einstein causality), the section separating established results from interpretation, the open questions, the summary, the summary of notation, and the further reading.

Kept: the field with its four complex coefficients and sector split; the scalar extraction with both forms of the action, the $SU(2)\times SU(2)$ invariance and the central-versus-right-multiplication mass distinction; both Gaussian forms with the real-versus-complex factor counting and the eight-dimension determinant powers; the numerical verification ($3.12$, $8.9165$, $23.964$, $79.5$, $1.7$, $0.9$, $0.23824$); the factorization with the one-line conjugation proof and the $16$-pair check; the free scalar action, generating functional, propagator and $\Gamma_{1}$; the rotation formulas; the measure count; and the Grassmann determinant.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the source's projection, and the projection read is the correlator.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
