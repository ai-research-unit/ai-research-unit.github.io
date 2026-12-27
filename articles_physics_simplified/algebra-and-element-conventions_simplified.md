# __Algebra and Element Conventions (simplified)__

----> <a href="../articles_physics/algebra-and-element-conventions.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The series fixes its conventions once, at the base: the biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with basis $e_t=1,\vec e_x,\vec e_y,\vec e_z$, its elements written with a case and a tilde, its coefficients split as $Q_{\imath}=q_{\imath}+iq'_{\imath}$ into eight real parameters, its three conjugations plus one sign, and its remarkable subspaces carrying the two sector names — and these are conventions, not theorems, whose only non-negotiable part is consistency, since a local-looking change of a sign or a factor of $i$ propagates into a dozen dependent articles.

Two examples fix the point that a reader will repeatedly meet things that look wrong and are not: the series takes the anti-Hermitian subspace as the material sector, where a more familiar convention would take the Hermitian one; and the series' d'Alembertian carries a sign opposite to that of the Weyl-spinor articles. In both cases it is the "correction" that is the error. Where a convention is instead *forced* — where the alternative leads to a demonstrable contradiction — the article says so, and that is the difference between a convention and a result.

## The Load-Bearing Ideas

### 1. The algebra, the basis, and the eight parameters

$$
\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H},\qquad \tilde Q=Q_t e_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,
$$

with $e_t=1$, $\vec e_x^{2}=\vec e_y^{2}=\vec e_z^{2}=-e_t$ and $\vec e_x\vec e_y=-\vec e_y\vec e_x=\vec e_z$ (and cyclically, the space index running over $k=x,y,z$). The four coefficients $Q_{\imath}$ are complex, and the scalar imaginary $i$ is the complex unit of the complexification, $i^{2}=-1$. Writing each coefficient as a real part plus $i$ times a real part, $Q_t=q_t+iq'_t$, $Q_x=q_x+iq'_x$, $Q_y=q_y+iq'_y$, $Q_z=q_z+iq'_z$ with $q_{\imath},q'_{\imath}\in\mathbb{R}$, gives eight real parameters: $q_{\imath}$ is the real part of $Q_{\imath}$ (the coefficient of $e_{\imath}$) and $q'_{\imath}$ its imaginary part (the coefficient of $ie_{\imath}$).

The prime stays on the parameter letter and the slot goes into the subscript: the coefficient is $q'_t$, never a primed slot written as a superscript. All four coefficients are lengths, with no factor on any of them — the temporal slot is a length like the three spatial ones. Their physical readings, stated once: the informational time $q_t=h_t$, the material time $q'_t=r'_t$, the material space $q_{\imath}=r_{\imath}$, the informational space $q'_{\imath}=h'_{\imath}$. As a real vector space $\mathbb{B}$ is eight-dimensional. The only conversion in the scheme is $c$, between the length coordinate and the second; there is no dictionary, because the parameters *are* the coordinates and the physical reading names them once.

Two structural facts follow. The scalar unit $i$ is central — it commutes with everything, belonging to the $\mathbb{C}$ factor — so multiplication by a central phase $\exp(i\theta_{\mathrm{pha}})$ (the phase angle $\theta_{\mathrm{pha}}$) commutes with every operator built from the algebra, in particular with the biquaternionic gradient; that is why the central phase is the algebra's natural continuous symmetry. The phase is carried by the first coordinate: $\tilde Q\mapsto\exp(i\theta_{\mathrm{cen}})\tilde Q$ rotates $q_t$ and $q'_t$ on the centre and multiplies the other three coefficients by the same factor, so it is fixed by its value on one coordinate and there is no second choice. The element carries one complex structure, $J=L_{ie_t}$ (left multiplication by $ie_t$), of which the phase is the exponential; a second exists in the double $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{B}_{\mathbb{R}}$ and in no element of $\mathbb{B}$.

The role split belongs to the two tensor factors and cannot be exchanged: the central $i$ is the scalar imaginary (it enters the phase and multiplies from inside the centre) and the three $\vec e_{\imath}$ are the vector directions (relativistic and rotational structure, entering through the quaternion factor). So no product may read $i$ through a quaternion direction, or an invertible element through the scalar.

### 2. One metric, and no raised indices

The word *metric* has one meaning in the series and there is one metric: the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$ — diagonal, all four coefficients $+1$, the matrix of the interval $\sum_{\imath}Q_{\imath}^{2}$. A frame carries a coordinate, not a metric. The minus of the material sector is not a metric: it is the square of the $i$ in $Q_t=iq'_t$, made once on the time slot. And no contravariant index appears anywhere in the series: a metric that is the identity raises nothing, so a raised index would name the same index twice; every coefficient is written low, every contraction as a sum with the weight $\sum_{\imath}\varepsilon_{\imath}$ (with $\varepsilon_{\imath}$ the sign of the slot), and no letter carries a raised spacetime index in a display, a table or a definition.

### 3. The remarkable subspaces, and which one is material

The centre is $\mathbb{B}_{C}=\mathrm{span}_{\mathbb{R}}\{e_t,ie_t\}$ (two real dimensions); the vector subspace is its complement on the axis directions. The coefficient split gives the two halves — the word is reserved for these two: the quaternion subspace $\mathbb{B}_{H}$ carried by $e_t,\vec e_x,\vec e_y,\vec e_z$, and the antiquaternion subspace $\mathbb{B}_{iH}$ carried by $ie_t,i\vec e_x,i\vec e_y,i\vec e_z$.

Without qualification, *the sectors* are the Hermitian and anti-Hermitian subspaces,

$$
\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi},\qquad \tilde Q=\tilde Q_{\Psi}+\tilde Q_{\Phi},\qquad \tilde Q_{\Psi}=q_t e_t+i\left(q'_x\vec e_x+q'_y\vec e_y+q'_z\vec e_z\right),\qquad \tilde Q_{\Phi}=iq'_t e_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z .
$$

$\tilde Q_\Psi$ is the informational half (real scalar slot, imaginary vector slots) and $\tilde Q_{\Phi}$ the material half (imaginary scalar slot, real vector slots). The informational observable is $\tilde H_{\Psi}=h_t e_t+i\vec h_{\Psi}$ and the material four-position is $\tilde R_{\Phi}=ir'_t e_t+\vec r_{\Phi}$; neither is the generic half of the other. The primed set therefore holds the material time $r'_t$ and the three informational spaces $h'_{\imath}$; the unprimed set holds the informational time $h_t$ and the three material spaces $r_{\imath}$. The sectors are the $\pm1$ eigenspaces of the Hermitian conjugation, and multiplication by $i$ is the bijection between them that fixes the two readings' names: the informational reading of a material element is $i\tilde Q_\Phi$. The letters $\Phi$ (material) and $\Psi$ (informational) are reserved and serve twice — as the subscript of the sector and as the sector label of any glyph whose sector is fixed, standing first, as in $\tilde S_{\Psi,\mathrm{tot},k}$ (sector, role, index). A glyph whose sector depends on its value takes no label, and the reader computes the sector from the line.

The split is not written on the element. No definition, field or carrier is written as a sum of two ideals; a decomposition of the algebra into two minimal left ideals is *the polarization*, a point of the projective line of directions, and the two carriers it selects are *the two planes* at $\vec u$ — not halves, not fixed, and never named without their direction. The word *halves* belongs only to $\mathbb{B}_{H}$ and $\mathbb{B}_{iH}$, so a sector-restricted object is not automatically a cheap or a simple one.

### 4. The conjugations: three marks and one sign

| Map | Mark | What it is |
|---|---|---|
| Complex conjugation | $\bar{\cdot}$ | The involution of the base, extended to the element |
| Quaternion conjugation | ${}^{\natural}$ | The intrinsic conjugate: fixes the scalars, negates the vectors |
| Hermitian conjugation | ${}^{*}$ | The involution of the algebra, $\bar{\cdot}\circ{}^{\natural}$ |
| Anti-Hermitian conjugation | ${}^{\flat}=-{}^{*}$ | The negative of the star |

Which marks have a sense depends on the system, since a mark degenerates wherever the structure it conjugates is absent. On $\mathbb{C}$ only the bar: $\bar Q=q-iq'$. On $\mathbb{H}$ only the quaternion sign: $\tilde q^{\natural}=q_t e_t-q_x\vec e_x-q_y\vec e_y-q_z\vec e_z$. On $\mathbb{B}$ all four:

$$
\bar{\tilde Q}=\bar Q_t e_t+\bar Q_x\vec e_x+\bar Q_y\vec e_y+\bar Q_z\vec e_z,\qquad \tilde Q^{\natural}=Q_t e_t-Q_x\vec e_x-Q_y\vec e_y-Q_z\vec e_z,
$$
$$
\tilde Q^{*}=\overline{\tilde Q^{\natural}}=\bar Q_t e_t-\bar Q_x\vec e_x-\bar Q_y\vec e_y-\bar Q_z\vec e_z,\qquad \tilde Q^{\flat}=-\tilde Q^{*}.
$$

The fourth mark is a sign, not a fourth conjugation. It reverses products with a twist, $(\tilde Q_1\tilde Q_2)^{\flat}=-\tilde Q_2^{\flat}\tilde Q_1^{\flat}$, and is an involution only of the underlying real space, not of the ring. Its fixed space is the material sector $\mathbb{B}_{\Phi}$, and the sector split is its work; it is retained for that split, for the bilinear pairings built on it, and for the real-form question of Dirac against Majorana fermions. It is not the mass, and not the charge conjugation of the module.

The quaternion sign carries the biquaternion norm

$$
\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2},
$$

which is multiplicative, complex-valued in general, and not an analytic norm.

### 5. Naming rules that prevent misreading

- The base letter is $e$ and the unit-element letter is $u$; the two are never exchanged. The base units carry $e$, so $e$ is not available for the exponential, which is written $\exp(\cdot)$; a unit element of a layer carries $\tilde u$ or $\tilde Q$.
- Hamilton's $i,j,k$ are replaced by the base, because $i$ is the central imaginary and $j$ belongs to the split-complex layer, and because the labels $t,x,y,z$ name spacetime directions directly and spend no digit, leaving $Q_1,Q_2$ free to count generic objects.
- The generic element belongs to the $Q$ family and no other letter: $\tilde q$ the quaternion or split-quaternion element, $\tilde Q$ the biquaternion or split-biquaternion one. The generic field belongs to the $\xi$ family, with case carrying the coefficient ($\xi$ real, $\Xi$ complex) and the tilde carrying the vector part. A field that stays in the centre carries no vector part and so takes no tilde. Only an element carries the tilde: a matrix and a tensor carry none, a pure element carries the arrow and no tilde, and the reduced layers are tilde-free; no glyph is invented for an operator.
- The opposite algebra is $\mathbb{B}_{\mathrm{opp}}$ with $a\cdot_{\mathrm{opp}}b=ba$; the superscript marks an algebra, never an operator. Operators are named $L_{\tilde Q}$ (left multiplication), $R_{\tilde Q}$ (right multiplication), $L_{\tilde Q_1}R_{\tilde Q_2}$, and carry no $\mathrm{opp}$.
- A trace is a cyclic linear functional, $\tau(xy)=\tau(yx)$; the matrix trace $\operatorname{tr}X=\sum_{\imath}X_{\imath\imath}$ is its standard carrier, named in the sentence. An element is read in $\mathrm{Sc}$, the operator and the tensor in the matrix that represents them, and the module in its pairing; *scalar-free* replaces *traceless* on an element and *derived* on an operator.
- A determinant is the multiplicative norm of the algebra, and the matrix determinant is its standard carrier, named in the sentence: exponent $1$ on the $2\times2$ image, $\det\mathsf M_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}$, and $2$ on the regular representation. The functional determinant, the determinant line, the determinant character and the Study and Dieudonné determinants are other objects that carry the word.
- Where a letter is taken, the neighbouring discipline's object is written as a roman word: $\mathrm{Ric}_{\imath\jmath}$, $\mathrm{Riem}_{\imath\jmath\rho\sigma}$, $\mathrm{Lag}$ (the Lagrangian, with the field density $\mathcal{L}$, so $\mathrm{Lag}=\int d^{3}r\,\mathcal{L}$), and $\mathrm{lor}$ (the Lorentz rotor). Rank decides between the curvature words: four indices is $\mathrm{Riem}$, two is $\mathrm{Ric}$, and a traced pair takes both indices with it, $\delta_{\rho\sigma}\mathrm{Riem}_{\imath\rho\jmath\sigma}=\mathrm{Ric}_{\imath\jmath}$. A roman word is never a mark on a biquaternion.
- Pure elements (no scalar part) are written $\vec Q$ with the arrow and without the tilde. A point of $\mathbb{C}^2$ is $Q=(Q_1,Q_2)$, a pair of complex coordinates with no product; a duo-complex element is $Q=Q_{++}\Pi_{\mathrm{id},++}+Q_{--}\Pi_{\mathrm{id},--}$; and the reduced biquaternion is $\breve Q = Q_t + Q_r\vec u_{\mathrm r}$, a different commutative algebra on the same carrier with declared axis $\vec u_{\mathrm r}$ and $\vec u_{\mathrm r}^{2}=-1$.
- The angle is one real letter $\theta$ with a naming subscript, the $i$ of a rotation sitting in the exponential: the central phase is the real argument, a boost the imaginary one, $i\theta_{\mathrm{rap}}$.

One identification is used constantly: as a complex algebra $\mathbb{B}\cong M_2(\mathbb{C})$, fixed by a single isomorphism $\mathsf{M}_2$ whose four basis images and whose rule that neither the factor $i$ nor the sign is free are stated in the matrix-representation articles. Its two carriers (the minimal left ideals) are two copies of the spinor module $S$ — a copy index, not a chirality; chirality is the side on which an operator multiplies.

## Five-Sentence Summary

1. The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with basis $e_t=1$ and $\vec e_{\imath}$ squaring to $-e_t$, over complex coefficients whose real and imaginary parts give eight real parameters, all four slots being lengths.
2. The one metric is the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$, no index is ever raised, and the minus of the material sector is the square of the $i$ in $Q_t=iq'_t$, not a metric.
3. The sectors are the Hermitian and anti-Hermitian subspaces, informational and material respectively, the material one being the fixed space of $\flat=-{}^{*}$, while *halves* names only the quaternion and antiquaternion subspaces and the polarization's parts are *planes* at a direction.
4. The conjugations are the bar, ${}^{\natural}$, ${}^{*}$ and the sign $\flat$, and the quaternion sign carries the multiplicative, generally complex-valued norm $\langle\tilde Q\rangle_{\natural}=\sum_{\imath}Q_{\imath}^{2}$.
5. The naming rules — $e$ against $u$, the $Q$ and $\xi$ families, $\mathrm{opp}$ for algebras only, roman words for Ricci, Riemann, the Lagrangian and the Lorentz rotor — exist so that a local-looking change cannot propagate silently.

## One-Sentence Version

The series' base conventions fix one algebra, one basis, eight real parameters with the prime on the parameter rather than the slot, one unit metric with no raised indices, two sectors named from the Hermitian conjugation with the material one anti-Hermitian, three conjugations plus one sign, and a set of naming rules — all conventions rather than theorems, and all load-bearing.

## What This Simplification Omits

- The full treatment of the parametrisations, the coordinate and parameter tables, the sector label's idempotence, the carrier and chirality discussion, and the conventions of the eight companion articles (products and forms, norms and pairings, special elements, frames, matrix models, operators and calculus, indices and notation, physical units, reserved letters).
- The detailed proofs of the subspace statements and the Summary of Notation.

Kept: the basis relations, the four conjugations and $\flat=-{}^{*}$ with its product rule, the norm, the sector split with the informational and material readings, the unit metric, the eight-dimensionality, the $\mathbb{B}\cong M_2(\mathbb{C})$ identification, and the naming rules.

