# __The Non-Invertible Non-Radial Stratum: Nilpotent Elements (simplified)__

----> <a href="../articles_physics/the-non-invertible-non-radial-stratum-nilpotent-elements.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The stratum $\Sigma_{00}=\{N=0,\ B^{2}=0\}=\{Q_t=0,\ \vec Q^{2}=0\}=\{\tilde Q:\tilde Q^{2}=0\}$ is the one place where both predicates fail at once, and it fails totally and for a single reason — the element is square zero — while keeping a thinner but non-empty structure: a flag, a Jordan block, a shear flow and two annihilators; its material share is the single origin, its physical occupant is the null electromagnetic field, and its state content is a two-rung ladder and no third rung.

**The potency name.** The stratum is the **nilpotent** class, and the name is literal: every element of it is square zero.

**Conventions.** *Invertible* means $N=\langle\tilde Q\rangle_{\natural}\neq0$ and *non-invertible* means $N=0$; *radial* means $B^2=Q_x^2+Q_y^2+Q_z^2\neq0$ and *non-radial* means $B^2=0$.

## The Load-Bearing Ideas

### 1. The stratum, its three descriptions and its one non-nilpotent point

$$
\Sigma_{00}=\mathcal N\cap\mathcal S=\{Q_t=0,\ \vec Q^{2}=0\}=\{\tilde Q:\tilde Q^{2}=0\},
$$

proved by splitting $\tilde Q^{2}=(Q_t^{2}-B^{2})e_t+2Q_t\vec Q$ into central and vector parts: null plus Non-Radial means scalar part zero and isotropic vector part, and that is square zero. It is a cone of real dimension $4$ (complex dimension $2$), smooth off the origin and singular there, with a smooth conic for a projective base — hence $\mathbb{P}^{1}$ — and fibre $\mathbb{C}^{\times}$.

The origin is the only square-zero element that is not a nilpotent (the word is reserved for non-zero elements), so the stratum is the nilpotent cone with its apex adjoined, and the apex behaves differently from every other point.

### 2. The element: a pure isotropic vector, and a defect

Off the origin

$$
\vec\Pi_{\mathrm{nil}}=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,\qquad Q_x^{2}+Q_y^{2}+Q_z^{2}=0,\qquad \vec\Pi_{\mathrm{nil}}^{2}=0,
$$

with spectrum $\{0\}$ and minimal polynomial $X^{2}$: a minimal polynomial of degree two over a one-point spectrum is the definition of a defect — one Jordan block of size two, an eigenspace that does not span, no eigenbasis. Its centraliser is the dual numbers,

$$
\mathbb{C}[\vec\Pi_{\mathrm{nil}}]=\{a\,e_t+b\,\vec\Pi_{\mathrm{nil}}\}\cong\mathbb{C}[\varepsilon]/(\varepsilon^{2}),
$$

so its only idempotents are $0$ and $e_t$ and no non-trivial idempotent commutes with it — the sharpest contrast with the massless stratum, whose centraliser was $\mathbb{C}\oplus\mathbb{C}$ and carried four idempotents.

### 3. Everything fails at once, and what survives

Invertibility, eigenbasis, the corner decomposition attached to the element, the spectral decomposition, the polar word and the logarithm all fail, and they fail for the one reason. The algebra keeps working; it is the element that has collapsed. What survives is a flag $0\subset\mathbb{C}\vec\Pi_{\mathrm{nil}}\subset\ker L_{\tilde Q}\subset\mathbb{B}$, a Jordan block, a flow and two annihilators.

$$
L_{\tilde Q}^{2}=R_{\tilde Q}^{2}=0,\qquad \operatorname{rank}L_{\tilde Q}=\operatorname{rank}R_{\tilde Q}=2,\qquad \operatorname{im}L_{\tilde Q}=\ker L_{\tilde Q},
$$

with $L$ and $R$ the left and right multiplications: the plane that is annihilated is the plane that is reached, where on the massless stratum image and kernel were two different planes, so here one plane remains and the operator shifts the whole algebra into it. The two annihilators are different planes exchanged by conjugation:

$$
\ker L_{\tilde Q}=\tilde Q\mathbb{B},\qquad \ker R_{\tilde Q}=\mathbb{B}\tilde Q,\qquad \ker L_{\tilde Q}\cap\ker R_{\tilde Q}=\mathbb{C}\tilde Q,\qquad (\ker L_{\tilde Q})^{\natural}=\ker R_{\tilde Q}.
$$

The origin is scalar, central, semisimple, of rank zero, with minimal polynomial $X$, spectrum $\{0\}$ without defect, both multiplications the zero map, and every idempotent commuting with it — the only element of the stratum admitting a spectral decomposition, the one-term $0=0\cdot e_t$. It lies in the closure of every stratum, because every stratum is invariant under $\tilde Q\mapsto\digamma_{\mathrm{scl}}\tilde Q$ for $\digamma_{\mathrm{scl}}\neq0$, so every punctured neighbourhood of the origin meets all four: the origin is the point at which the four regimes touch.

### 4. The flow is a shear, and no nilpotent is an exponential

$$
e^{\theta\tilde Q}=e_t+\theta\tilde Q,\qquad N\bigl(e^{\theta\tilde Q}\bigr)=1,\qquad \bigl\langle e^{\theta\tilde Q}\bigr\rangle_{*}=1+\theta^{2}\lVert\vec\Pi_{\mathrm{nil}}\rVert^{2},
$$

the exponential truncating after one term. The matrix is unipotent — every eigenvalue $1$, determinant $1$, not the identity — so the flow is a shear and not a rotation, invertible at every parameter, and the Hermitian norm grows without bound polynomially, never exponentially. No nilpotent is an exponential: every exponential has norm $e^{2X_t}$ and every element of the stratum has norm zero, so the stratum is disjoint from the image of the exponential and no nilpotent has a logarithm.

### 5. Products: null always, light-ray almost always

$$
\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil}}=-\vec\Pi_{\mathrm{nil},-}\cdot\vec\Pi_{\mathrm{nil}}+\vec\Pi_{\mathrm{nil},-}\times\vec\Pi_{\mathrm{nil}},\qquad \Sigma_{00}\cdot\Sigma_{00}\subseteq\{0\}\cup\Sigma_{01}.
$$

The right-hand side is the nilpotent stratum $\Sigma_{00}$ together with the scaled idempotent stratum $\Sigma_{01}$: the product is zero exactly when the two isotropic vectors are proportional and otherwise a light-ray element; its scalar part is minus the bilinear pairing and its vector square minus the square of that pairing. So the product of two nilpotents is null in every case and Non-Radial in none but the proportional case — the stratum is not closed under multiplication.

### 6. The ladder needs a pair, and it has two rungs and no third

A single nilpotent is a direction and not yet a state, and the direction is the particular spatial direction $\vec u_{\mathrm r}$ — the axis the state is prepared on, supplied by the state and not by the algebra — with an ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$:

$$
\vec\Pi_{\mathrm{nil},+}=\tfrac12\bigl(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}\bigr),\qquad \vec\Pi_{\mathrm{nil},-}=\tfrac12\bigl(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2}\bigr),\qquad \{\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}\}=e_t,
$$

with the anticommutator exact. Their products are the two rungs,

$$
\tilde\Pi_{\mathrm{id},+}=\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tfrac12\bigl(e_t+i\vec u_{\mathrm r}\bigr),\qquad \tilde\Pi_{\mathrm{id},-}=\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\tfrac12\bigl(e_t-i\vec u_{\mathrm r}\bigr),
$$

(Take the axis $\vec u_{\mathrm r}=\vec e_z$, the third vector of the coordinate frame; nothing above depends on the choice, since a rotation of $\vec u_{\mathrm r}$ is an automorphism. The completion is $\vec u_{\mathrm r1}=\vec e_x$, $\vec u_{\mathrm r2}=\vec e_y$.)

idempotent, orthogonal, summing to $e_t$, of vector square $-\tfrac14$ — so the rungs are not in the stratum but in the massless stratum next door: the ladder straddles the two degenerate strata, its operators here and its states there. Since the algebra is a full matrix algebra on a two-dimensional module, there are exactly two rungs and no third.

### 7. The null field: the stratum's occupant, and its two numbers

$$
\tilde F=i\vec E-\vec B,\qquad \tilde F^{2}=\bigl(I_1+2iI_2\bigr)e_t,\qquad I_1=\vec E^{2}-\vec B^{2},\quad I_2=\vec E\cdot\vec B,
$$

checked over fifty random real fields to $4.0\times10^{-15}$. The stratum's condition on a real field is therefore the classical nullness condition:

$$
\tilde F^{2}=0\iff\lvert\vec E\rvert=\lvert\vec B\rvert\ \text{and}\ \vec E\cdot\vec B=0,
$$

both directions checked, one hundred constructed null pairs — equal magnitudes and perpendicular halves — giving a vanishing square in all one hundred. The dictionary is a bijection, $\vec E=\operatorname{Im}\tilde F$, $\vec H=-\operatorname{Re}\tilde F$, so nothing is lost and nothing added, and the inverse is the same two lines. A member: $\tilde F=iV(\vec e_x+i\vec e_y)$ with $V>0$ gives $\vec E=V\vec e_x$, $\vec B=V\vec e_y$, perpendicular with $\lvert\vec B\rvert=\lvert\vec E\rvert$, and the square vanishes because $(\vec e_x+i\vec e_y)^{2}=0$.

The count is the stratum's dimension in field letters: six real components of $(\vec E,\vec B)$, two real conditions, four left — the amplitude, the direction of propagation (two angles) and one angle placing the pair inside the transverse plane, $1+2+1$. The complex scale has two exact readings, $\tilde F=\digamma_{\mathrm{scl}}\tilde F_0$: the modulus is the amplitude, since for a null field $\lVert\tilde F\rVert^{2}=\lvert\vec E\rvert^{2}+\lvert\vec B\rvert^{2}=2\lvert\vec E\rvert^{2}$ and $\lvert\digamma_{\mathrm{scl}}\rvert^{2}=\lVert\tilde F\rVert^{2}/(2\epsilon)$, and the argument is the duality angle, turning $\vec E$ into $\vec B$ and back,

$$
\vec E'=\vec E\cos\omicron_{\mathrm{ang}}-\vec B\sin\omicron_{\mathrm{ang}},\qquad \vec B'=\vec B\cos\omicron_{\mathrm{ang}}+\vec E\sin\omicron_{\mathrm{ang}},
$$

checked over fifty random null fields and angles to $4.4\times10^{-16}$, preserving $\lvert\vec E\rvert=\lvert\vec B\rvert$ and $\vec E\cdot\vec B=0$. The field straddles the two elementary strata — the real part $-\vec B$ anti-Hermitian, the imaginary part $i\vec E$ Hermitian — so it lies in neither $\mathbb{B}_\Phi$ nor $\mathbb{B}_\Psi$, and neither stratum contains a non-zero nilpotent because a real vector part has a positive-definite square and an imaginary one a negative-definite square, while the stratum needs an isotropic one.

### 8. Where each reading lives, and the spin

The label *the vacuum and the ladder* has two halves: the vacuum is the material share, the single origin, and the ladder is the pair of ideal lines and is not material.

| Reading | Where it lives | Share of the stratum |
|---|---|---|
| the vacuum | $\mathbb{B}_\Phi$ and the centre | the apex, real dimension $0$ |
| the ladder | the two minimal left ideals | two complex lines, real dimension $2$ each |
| the null field | neither elementary stratum | the whole stratum, real dimension $4$ |

The material share is a single point: for $\tilde Q=iq'_te_t+\vec r$ real, $B^{2}=\lvert\vec r\rvert^{2}$ and $N=-q_t'^{2}+\lvert\vec r\rvert^{2}$, so both conditions force $\vec r=0$ and $q_t'=0$; a definite form has no non-zero isotropic vector, one hundred random material elements gave none in the stratum, and the only material elements with $B^{2}=0$ are on the scalar line, where the norm vanishes only at the origin. Hence $\Sigma_{00}\cap\mathbb{B}_\Phi=\{0\}$, and the same for the centre and the informational sector. Only the minimal left ideals reach it, on one line each: $\Sigma_{00}\cap S_{\pm}=\mathbb{C}(\vec e_x\mp i\vec e_y)$, real dimension $2$. The field is the only one of the three readings that fills the stratum, and that is structural: it is the only object that is neither Hermitian nor anti-Hermitian, so its vector part is free to be isotropic. The word *vacuum* names exactly the zero four-momentum, the single point at which the material chart touches the stratum.

An element has no spin; a carrier does. Under the adjoint action $\mathbb{B}=Z\oplus V$ with $Z=\mathbb{C}e_t$ of spin $0$ and $V=\operatorname{span}_{\mathbb{C}}\{\vec e_x,\vec e_y,\vec e_z\}$ of spin $1$, and $Q_t=0$ puts the whole stratum in $V$: the stratum is a spin-one object and its defining condition removes the singlet. Under left multiplication the algebra is two spin-half amplitudes of weights $\pm\tfrac12$, each twice, and a nilpotent is a weight vector only in the special case $i\vec e_z\tilde Q=\tilde Q$, that is $\tilde Q=\vec a+i\vec e_z\vec a$ with $\vec a\perp\vec e_z$, a two-real-parameter family; a general nilpotent is a sum of both weights. The rotation group acts transitively on the non-zero nilpotents, so the invariant data are nullity and the free scale, and the stratum fixes the carrier's spin and never a value inside it: a null field is spin one, its two circular polarisations are both null, and the stratum is blind to the dual.

## The Two Halves of the Stratum

**Hermitian ($\mathbb{B}_{\Psi}$).** $B^2=-|\vec q|^2$ forces $\vec q=0$, and $N=0$ then forces $q_t=0$: the origin is the only Hermitian nilpotent.

**Anti-Hermitian ($\mathbb{B}_{\Phi}$).** $B^2=|\vec r|^2$ forces $\vec r=0$, and $N=0$ then forces $r_t=0$: the origin is the only anti-Hermitian nilpotent. Every non-zero nilpotent is mixed.

Multiplication by $i$ fixes the origin and preserves the stratum: $N(i\tilde Q)=-N(\tilde Q)$, $B^2(i\tilde Q)=-B^2(\tilde Q)$.

**The two slices.** The material share of the stratum is the origin alone, and so is the informational share.

## What the Article Does Not Claim

- No dynamics: a field equation, a propagation law, a Lagrangian and a variational principle are extra structure, and a null field satisfying the stratum's condition and no field equation is a legitimate point of the stratum.
- No statistics: the two-rung ladder is the algebraic form of a mode with two values, and the reading of it as a fermionic mode is a reading; there is no many-particle space, no sign under interchange, no anticommutation among field operators — "exclusion" names the square zero and is not a theorem about particles.
- No arrow: image-equals-kernel is a statement about one linear map, not a decay, a dissipation or a direction of time; the shear is reversible at every parameter, since $e_t-\theta\tilde Q$ inverts $e_t+\theta\tilde Q$ exactly.
- No radiation: the condition is algebraic and pointwise; null everywhere, null at one point and null along a congruence are three different conditions and only the first is a statement about a wave.
- No topology beyond the base: a sphere for a base, a contractible fibre, no winding number, no instanton charge; the single orbit is transitivity and not a classification.
- No scale is fixed: the stratum is a cone and the amplitude of a null field is free.
- The four strata are strata of one algebra; a statement holding here and not elsewhere is a statement about the cell.
- The ladder is not material: the material share is the apex alone.

## Five-Sentence Summary

1. The doubly degenerate stratum is the square-zero set $\{Q_t=0,\ \vec Q^{2}=0\}$, of real dimension four, smooth off the origin, consisting of the origin together with the non-zero pure nilpotents of index two.
2. Everything fails at once for the single reason that the element is square zero, yet a flag, a Jordan block, a shear flow and two conjugation-exchanged annihilators survive, with image equal to kernel and both multiplications square zero of rank two.
3. The flow is a unipotent shear, $e^{\theta\tilde Q}=e_t+\theta\tilde Q$, no nilpotent is an exponential, and the product of two nilpotents is always null and only proportional cases degenerate further.
4. Two nilpotents with anticommutator $e_t$ give exactly two idempotent rungs that lie in the massless stratum, so the ladder needs a pair and has no third rung.
5. The null electromagnetic field is the stratum's full occupant — $\tilde F=i\vec E-\vec B$ with $\tilde F^{2}=0$ exactly when $\lvert\vec E\rvert=\lvert\vec B\rvert$ and $\vec E\cdot\vec B=0$, its modulus the amplitude and its argument the duality angle — while the material share is the single origin and the spin is one.

## One-Sentence Version

The stratum where mass and the eigenbasis fail together is the square-zero cone, and its content is that a total algebraic collapse still leaves a shear flow, two annihilators and a two-rung ladder, with the null field as its only full occupant.

## What This Simplification Omits

- The Jordan-basis construction and the Peirce data, the detailed flag and annihilator derivations, the Scalar Line section, the readings I.10.as to I.10.bd, the Summary of Notation and Further Reading.

Kept: the three descriptions with the $\tilde Q^{2}$ identity; the dimension, smoothness, base and fibre; the apex and the definition of nilpotent; the element, its spectrum, minimal polynomial, Jordan block, and dual-number centraliser with the contrast to the massless stratum; the failure list and the surviving flag; the two multiplication ranks and image-equals-kernel with the plane contrast; both annihilators and their conjugation; the origin's five properties and its closure in every stratum; the truncated exponential with $N=1$ and $1+\theta^{2}\lVert\vec\Pi\rVert^{2}$; the shear reading and the polynomial growth; the no-exponential argument; the product formula with both outcomes; the ladder pair, its anticommutator, both rungs, their idempotence and vector square, and the two-rung theorem; the field with both invariants, the $4.0\times10^{-15}$ check, the nullness equivalence, the hundred-pair check, the bijection, the worked member, the $1+2+1$ count, the amplitude factor $2\epsilon$, the duality rotation with its $4.4\times10^{-16}$ check, and the stratum-straddling; the readings table with the material-share proof and the hundred-element check; the ideal intersections; the adjoint and left-multiplication spin readings and the transitivity.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*
