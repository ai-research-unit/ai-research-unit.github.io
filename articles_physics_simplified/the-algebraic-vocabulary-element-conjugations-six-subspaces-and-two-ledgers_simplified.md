# __The Algebraic Vocabulary: Element, Conjugations, Six Subspaces and Two Ledgers (simplified)__

----> <a href="../articles_physics/the-algebraic-vocabulary-element-conjugations-six-subspaces-and-two-ledgers.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** One biquaternion element $\tilde Q$ (an element of $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$) carries eight real coordinates that read as two ledgers at once — a material four-coordinate $\tilde R_\Phi$ and an informational label $\tilde H_\Psi$, which are exactly its two Hermitian projections — and the four conjugations cut the algebra into six remarkable subspaces whose inertias give the Lorentzian sign pattern, with the norm separating invertibles from zero divisors and the square and the roots adding two more readings of the same element.

## The Load-Bearing Ideas

### 1. The element and its three writings

The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, of complex dimension four and real dimension eight, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$ ($\vec e_{\imath}^{2}=-e_t$, $\vec e_x\vec e_y=\vec e_z$ cyclic), an associative non-commutative product, unit $e_t$, and centre the complex line $\mathbb{C}e_t$ of real dimension two spanned by $e_t$ and $ie_t$.

$$
\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z=\vec q+i\vec q'=\tilde q+i\tilde q' ,
$$

with $Q_{\imath}=q_{\imath}+iq'_{\imath}$. The first writing is four complex coordinates, the second eight real coordinates on $e_{\imath},ie_{\imath}$, the third two real quaternions. The scalar part is $Q_te_t$, the vector part $\vec Q$, and the complex length of the vector part is $B$ with $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}=(\vec Q,\vec Q)$. The quaternionic norm

$$
N(\tilde Q)=\langle\tilde Q\rangle_{\natural}=\sum_{\imath}Q_{\imath}^{2}=Q_t^{2}+B^{2}
$$

is a complex quadratic form, not a positive one, and its vanishing is a condition and not a wall. Multiplication by the central $i$ is the real-linear map $J(\tilde Q)=i\tilde Q$ with $J^{2}=-\mathrm{id}$, commuting with everything because $i$ is central, and it reverses the sign of both bilinear norms.

### 2. The four conjugations, and the Klein four

| Map | Formula | $\mathbb{C}$-linearity | Fixed space | Anti-fixed space |
|---|---|---|---|---|
| $\bar{\cdot}$ | $Q_{\imath}\mapsto\bar Q_{\imath}$ | antilinear | $\mathbb{B}_{H}$ | $\mathbb{B}_{iH}$ |
| ${}^{\natural}$ | $Q_te_t-\sum Q_{\imath}\vec e_{\imath}$ | linear | $\mathbb{B}_{C}$ | $\mathbb{B}_{V}$ |
| ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ | $\bar Q_te_t-\sum\bar Q_{\imath}\vec e_{\imath}$ | antilinear | $\mathbb{B}_{\Psi}$ | $\mathbb{B}_{\Phi}$ |
| $\flat=-{}^{*}$ | $-\bar Q_te_t+\sum\bar Q_{\imath}\vec e_{\imath}$ | antilinear | $\mathbb{B}_{\Phi}$ | $\mathbb{B}_{\Psi}$ |

The first three, with the identity, form a Klein four-group; the fourth is minus the third and so not a group element. Each map is an involution, so each cuts the algebra into a fixed and an anti-fixed space, and each of the four preserves all six subspaces. The orbit of an element under the group has size one (the real line $\mathbb{R}e_t$), two (an element of $\mathbb{B}_C$, $\mathbb{B}_H$ or $\mathbb{B}_\Psi$ off that line) or four (the generic case).

**Why the field's count differs, and why neither count is wrong.** The field's discrete symmetries have $C$ as a *generator* beside $P$ and $T$, and that is not a contradiction: the table above is a table of **coefficient maps**, whose $C$ is $\flat=-{}^{*}$ with $\flat^{2}=+1$, while the field's $C$ is a **different map** that also *exchanges the two value entries* — and no multiplication by a constant element can permute the pair, since a multiplication is diagonal on the entries. So $C$ is a sign on the coefficients and a new direction on the field. **The square is the diagnostic**: $\flat^2=+1$ on the coefficients, $C^{2}=-e_t$ on the field, the latter being the fermionic sign. And the price is closure only up to sign — $CP=-PC$ rather than $+PC$ — so the eight operations are $\{1,P,T,PT,C,CP,CT,CPT\}/\{\pm1\}\cong\mathbb{Z}_2\times\mathbb{Z}_2\times\mathbb{Z}_2$, a group of eight classes and not of eight involutions. *Exactly three, and no fourth* counts involutions **of the algebra**; *three generators* counts operations on the **field**, one of which the algebra does not contain.

### 3. The six subspaces and exactly three decompositions

The eight coordinates group into four blocks: $A_1=\mathbb{R}e_t$, $A_2=\mathbb{R}(ie_t)$, $B_1=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}$, $B_2=\operatorname{span}_{\mathbb{R}}\{i\vec e_x,i\vec e_y,i\vec e_z\}$ — two scalar blocks of dimension one and two vector blocks of dimension three — and every remarkable subspace is the sum of two blocks.

| Subspace | Condition | Blocks | $\dim_{\mathbb{R}}$ | Inertia of $N$ |
|---|---|---|---|---|
| $\mathbb{B}_{C}$ | $\tilde Q^{\natural}=\tilde Q$ | $A_1\oplus A_2$ | $2$ | complex-valued |
| $\mathbb{B}_{V}$ | $\tilde Q^{\natural}=-\tilde Q$ | $B_1\oplus B_2$ | $6$ | complex-valued |
| $\mathbb{B}_{H}$ | $\bar{\tilde Q}=\tilde Q$ | $A_1\oplus B_1$ | $4$ | $(4,0)$ |
| $\mathbb{B}_{iH}$ | $\bar{\tilde Q}=-\tilde Q$ | $A_2\oplus B_2$ | $4$ | $(0,4)$ |
| $\mathbb{B}_{\Psi}$ | $\tilde Q^{*}=\tilde Q$ | $A_1\oplus B_2$ | $4$ | $(1,3)$ |
| $\mathbb{B}_{\Phi}$ | $\tilde Q^{*}=-\tilde Q$ | $A_2\oplus B_1$ | $4$ | $(3,1)$ |

Two are complex subspaces, stable under $J$; four are real-type, and $J$ carries each to its complement. Two distinct subspaces meet in a block or in zero, so an intersection has dimension zero, one or three. The three decompositions pair the four blocks in the only three ways there are: ${}^{\natural}$ separates the scalar blocks from the vector blocks (preserved by a spatial rotation), $\bar{\cdot}$ the definite from the anti-definite (phase conjugation), ${}^{*}$ the Hermitian from the anti-Hermitian (Lorentz transformation). There are exactly three and no fourth, because a four-element set of blocks has exactly three pairings into two pairs.

### 4. One element, two ledgers — and the norm does not split

The generic material and informational parts are

$$
\tilde Q_\Phi=iq'_te_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z,\qquad
\tilde Q_\Psi=q_te_t+i(q'_x\vec e_x+q'_y\vec e_y+q'_z\vec e_z),
$$

an imaginary time with real space, and a real time with imaginary space; the element is their sum, $\tilde Q=\tilde Q_\Psi+\tilde Q_\Phi$, and each part is the other's label. The material coordinate $\tilde R_\Phi=i r'_t e_t+\vec r_\Phi$ and the observable $\tilde H_\Psi=h_t e_t+i\vec h_\Psi$ are two particular elements of the two sectors, read in these slots; they are not the parts of a general element. The two ledgers are the two projections of one element, not two elements: the split is the Hermitian split, exact and linear, the projections $\tfrac12(\tilde Q\pm\tilde Q^{*})$ recovering both parts with no information lost. A reader who reads the element as an event does not discard the state label; he reads one projection and calls the other the label of the event.

The boundary is that the two ledgers do not split the norm. The form is complex bilinear, so

$$
N(\tilde Q_\Psi+\tilde Q_\Phi)=N(\tilde Q_\Psi)+N(\tilde Q_\Phi)+2i\bigl(q_tq'_t+\vec q'\cdot\vec q\bigr),
$$

and the cross term is generally non-zero; the interval of an element is not the sum of the intervals of its parts, and an argument treating the two ledgers as independent contributions to one invariant is wrong.

The imaginary time is the sign pattern. The factor $i$ in $ir'_t$ makes the temporal displacement count with the opposite sign, because $i^{2}=-1$, so the Lorentzian sign pattern of the material sector is not an independent axiom but what the norm becomes on the slice that carries the central $i$ in its time slot: one form on four slices, $\mathbb{B}_H:(4,0)$, $\mathbb{B}_{iH}:(0,4)$, $\mathbb{B}_\Psi:(1,3)$, $\mathbb{B}_\Phi:(3,1)$. A causal cone exists on a slice exactly when its inertia is indefinite, and the cone's opening is the sign of the time direction. The inertia selects a real slice but does not by itself select matter rather than information — that identification is the corpus's convention.

### 5. The square, the cone and the roots

The square is the one operation read twice. With $\tilde Q=Q_te_t+\vec Q$,

$$
\tilde Q^{2}=\bigl(Q_t^{2}-B^{2}\bigr)e_t+2Q_t\vec Q .
$$

The vector part of the square is a complex multiple of the vector part of the element, so squaring does not turn the direction; the square is central exactly when $Q_t=0$ or $\vec Q=0$, and $\vec Q^{2}=-B^{2}e_t$, so the square of a pure element is central and negative. The isotropic cone is $B^{2}=0$: in real coordinates the pair $(\vec q,\vec q)=(\vec q',\vec q')$ and $(\vec q,\vec q')=0$, two equations in six real coordinates, hence a cone of real dimension four; the square-zero elements are its pure points, $Q_t=0$ and $B^{2}=0$.

The norm decides invertibility: $\tilde Q$ is invertible iff $Q_t^{2}+B^{2}\neq0$ and a zero divisor iff $Q_t^{2}+B^{2}=0$. The criterion is not a normalisation — the complex length alone does not decide, since $e_t+\vec e_x+i\vec e_y$ has $B^{2}=0$ and is invertible; the sum decides. The zero-divisor set is a complex cone of real dimension six with a pure subcone of real dimension four, and a product with a zero divisor is never invertible, so reaching the cone is irreversible.

Two further readings of one element: for a material element $\tilde R_\Phi=ir'_te_t+\vec r$ with $\vec r$ real, $N(\tilde R_\Phi)=-r_t^{\prime\,2}+\lvert\vec r\rvert^{2}$ and $\operatorname{Sc}(\tilde R_\Phi^{2})=-(r_t^{\prime\,2}+\lvert\vec r\rvert^{2})$, so the norm is the Lorentzian interval and the square is minus the Euclidean length; and the square of an element of either sector is Hermitian — since ${}^{*}$ reverses a product, $(\tilde Q^{2})^{*}=(\tilde Q^{*})^{2}$, which is fixed for $+$ and for $-$ alike — so the material sector is not closed under squaring and the informational one is.

The roots, every element in exactly one row: four roots when $\vec Q\neq0$, $(\vec Q,\vec Q)\neq0$, $n\neq0$; two when $\vec Q\neq0$, $(\vec Q,\vec Q)\neq0$, $n=0$; two when $\vec Q\neq0$, $(\vec Q,\vec Q)=0$, $Q_t\neq0$; none when $\vec Q\neq0$, $n=0$, $Q_t=0$; a four-parameter family when $\vec Q=0$. The generic case is four roots in pairs $\pm\tilde Z$ (a choice of frame, not of physics), and the rootless row is exact and matters: a pure element on the isotropic cone has no square root at all, a set of real dimension four in which no half-angle exists. The three central values reproduce the degenerate cases: the roots of $-e_t$ are the roots of $-1$, of $0$ the nilpotents, of $+e_t$ the non-trivial roots of $+1$.

### 6. The discrete labels and what is convention

| Map | Sign pattern on $(A_1,A_2,B_1,B_2)$ | Name |
|---|---|---|
| $1$ | $(+,+,+,+)$ | the identity |
| ${}^{\natural}$ | $(+,+,-,-)$ | parity $P$: fixes both times, negates both spaces |
| $\bar{\cdot}$ | $(+,-,+,-)$ | time reversal $T$: negates the material time, fixes the material space |
| ${}^{*}$ | $(+,-,-,+)$ | the full reflection $PT$ |
| $\flat=-{}^{*}$ | $(-,+,+,-)$ | charge conjugation $C$: fixes the material sector, negates the informational one |

The linearity matches the symmetry: parity is $\mathbb{C}$-linear, the algebraic form of its unitarity, and time reversal antilinear, the algebraic form of its anti-unitarity. Charge conjugation is not a fourth group element — it is minus the third, so it is not a character of the group and does not join $\{1,P,T,PT\}$ as an independent factor; it is the sign that turns $PT$ into its negative. The orbit size counts descriptions, not states: size four is four describings of one element, carrying no statistics, and is not the $2s+1$ of a multiplet, which counts states of a carrier. The assignment of $P$, $T$, $PT$, $C$ to the four maps is a labelled interpretation and not a theorem; the Clifford-algebra literature uses the transpose dictionary, both are labelled and neither is proved.

The central $i$ is one generator with four names, because it is central and acts through the centre in every subspace: the global phase on $\mathbb{B}_C$, the duality rotation (electric for magnetic) on $\mathbb{B}_V$, the Wick rotation between $\mathbb{B}_H$ and $\mathbb{B}_{iH}$, and the material–informational exchange between $\mathbb{B}_\Psi$ and $\mathbb{B}_\Phi$. It is invertible, so it is not a measurement or a collapse, and it reverses the sign of the norms, so it is not an isometry; the sector exchange is a change of writing and not a process with dynamics or coupling.

### 7. Two posits, and everything else derived

The framework posits the quaternion algebra and its complexification, and nothing else. Relative to that base an object is **derived** if a construction produces it and every symmetry of the base fixes it, and **fundamental** if two structures agreeing on the base can disagree on it. On that criterion the quaternion conjugation is rigidly derived, the complex conjugation is derived from the complexification, Hermitian and anti-Hermitian conjugation follow, the two-sector split is the eigenspace split of a derived involution, and the norm and scalar functional are rigidly derived. Only the sign of $i$ is left as a **presentation**. So the sector split cannot be used as independent evidence for the physics: it is the algebra's own involution read on its eigenspaces.

## What the Article Does Not Claim

- The entry reads the linear structure and the two operations; it does not read the product's full table, the spectrum, the norms beyond their definitions, the topology or the analysis.
- The name "material" for the anti-Hermitian half is a convention inherited by the whole series: a reader who restores the Hermitian convention finds the entire dictionary inverted and nothing else changed.
- "Observable" means only Hermitian, which is what $\mathbb{B}_\Psi$ is; nothing is said about which Hermitian element a measurement realises or about expectation values.
- A root of an element is not a mass: the mass reading is an extra identification licensed on the four-momentum chart, and the algebra supplies the level set and no number.

## Five-Sentence Summary

1. The element has three writings over eight real coordinates, its norm $N=Q_t^{2}+B^{2}$ is a complex quadratic form, and the central $i$ acts as $J$ with $J^{2}=-\mathrm{id}$.
2. Four conjugations cut the algebra into six subspaces, the first three forming a Klein four-group while $\flat=-{}^{*}$ falls outside it.
3. The six subspaces have dimensions $2,6,4,4,4,4$ and inertias complex, complex, $(4,0)$, $(0,4)$, $(1,3)$, $(3,1)$, and they admit exactly three decompositions, one per pairing of the four coordinate blocks.
4. The element is the sum of its two Hermitian projections — a material four-coordinate and an informational label — and the norm does not split between them, because a cross term $2i(h_tr'_t+\vec h'\cdot\vec r)$ survives.
5. The square of a sector element is Hermitian, the norm's zero set is the zero-divisor cone that is the light cone on the material sector, and the roots are four, two or none by an exact classification whose rootless row is the pure isotropic cone.

## One-Sentence Version

One element, two Hermitian ledgers and six subspaces: the conventions fix which projection is the event and which is its label, and the algebra then forces the sign pattern, the cone and the root count without further choice.

## What This Simplification Omits

- The full source table of seven mathematical articles; the readings I.1.d (the six subspaces as six physical objects), I.1.f's orbit discussion, I.1.l (the intersection table) and the remaining boundary remarks on phase, generators and the complex space sector.
- The Summary of Notation and the Further Reading.

Kept: the algebra and the three writings with $B^{2}$; $N$ as a complex form and $J^{2}=-\mathrm{id}$ with its sign reversal of the norms; the four-conjugation table with fixed and anti-fixed spaces; the Klein four and the status of $\flat$; the reconciliation of the algebra's three with the field's three generators — coefficient map against field operation, $\flat^2=+1$ against $C^2=-e_t$, and $\mathbb{Z}_2^3$ only modulo sign; the six-subspace table with blocks, dimensions and inertias; the exactly-three decompositions with their preserving operations; the two ledgers, the projection formulas and the non-splitting cross term; the imaginary-time sign pattern and the four inertias; the square formula, the isotropic cone in two real equations, the invertibility criterion with $e_t+\vec e_x+i\vec e_y$, the irreversibility of the cone, the norm-versus-square contrast, the Hermitian square of a sector element and the root classification with its rootless row; and the $P$, $T$, $PT$, $C$ sign patterns with the orbit-as-description caution and the two labelled conventions.
