# __Chiral Fermions in the Biquaternion Framework (simplified)__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics/chiral-fermions-in-the-biquaternion-framework.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A chiral fermion is one whose left and right parts carry inequivalent representations of the symmetry group, and in this framework chirality is a side — read from one basis operator, the pure right multiplier $\xi=-iR_{\mathrm{axf},\vec e_z}$ with $\xi Q=-iQ\vec e_z$ — so the framework can supply a chiral *abelian* coupling, through a non-central charge element $b$, and can never supply a chiral non-abelian one, because a left multiplication applies the same element to both values.

## The Load-Bearing Ideas

### 1. Chirality is a side, and the letter is the subscript

Operator chirality is the side on which an operator multiplies: the left slot, the right slot, or both. A basis operator is $L_aR_b$ acting $Q\mapsto aQb$, the sixteen of them form a basis of the operators on $\mathbb{B}$, the pure left multipliers form a four-dimensional family and the pure right multipliers another, overlapping in the scalar multiples of the identity. The state of a fermion is an element $\tilde\Xi$ of $\mathbb{B}$, and every statement below is a statement about elements, their products and one basis operator.

The operator that carries the split is $\xi=-iR_{\mathrm{axf},\vec e_z}$, a pure right multiplier that squares to the identity, has trace zero and splits the coefficient space two and two; a reader who writes it as a diagonal display is reading it in a basis where it happens to be diagonal. The gradient of the corpus multiplies on the left and the chirality operator on the right: that difference of sides is the operator statement of chirality, and no change of basis moves one side into the other.

The value is the subscript: an element is $L$ when right multiplication by $\vec e_z$ returns $-i$ times it and $R$ when it returns $+i$ times it, written $\tilde\Xi_L,\tilde\Xi_R$ for a state and $Q_L,Q_R$ for a general element — the Dirac letters, $L$ the minus value and $R$ the plus one. The rule for products: a product takes the letter of its right factor, $(QR)\vec e_z=Q(R\vec e_z)$, and a left multiplication keeps the letter, $(aQ)\vec e_z=a(Q\vec e_z)$ — which is one sentence that decides the whole connection question, since a right multiplication can return two different factors on the two values and a left multiplication applies one element to both.

The letter is a name and not a quantity: it is not a root, an idempotent, a Peirce decomposition, a spinor, a Pauli array, an ideal or a Clifford algebra, and a $\mathbb{Z}/2$ grading would need a multiplicative functional, which the two overlapping multiplier families forbid. It is also not a property of the massless limit: the chirality operator commutes with each of the six Lorentz basis operators, so the value is Lorentz invariant with or without a mass, and what a mass does is make the two parts visible to each other. The pair costs one unit: a right multiplication by another unit gives another basis operator and another pair of values, so the pair is a property of the declared frame and not a direction in space. The coefficient bar exchanges the two values, $\xi(\overline Q)=-\overline{\xi(Q)}$, so $\overline{Q_L}$ has value $R$; the Hermitian conjugation preserves neither.

### 2. The letter law is the obstruction to a chiral non-abelian action

A chiral non-abelian action would need the two values to see different matrices: a transformation acting as $g_L$ on $Q_L$ and $g_R$ on $Q_R$ with $g_L$ and $g_R$ inequivalent — the Standard Model's $\mathrm{SU}(2)_L$ takes $g_R=1$ and $g_L$ the doublet action. The letter law forbids it in one line of arithmetic on sides: for any element $a$, $(aQ)_L=aQ_L$ and $(aQ)_R=aQ_R$ — one operator applied identically to both values, and no choice of $a$ makes the two actions inequivalent, because the action does not read the subscript.

This is a statement about the carrier and not about the work: the carrier is a plane invariant under one circle, its first closure is a minimal left ideal, a left ideal is preserved by left multiplications and by no right multiplication, so the action that carries the spinor is one-sided by necessity. Read positively, restricted to the rotation group the left action is the spin representation on a minimal left ideal, so the framework does have an irreducible carrier for spin-half matter, and what it lacks is a second one.

The shortest reading is one phase and its inverse: a unit rotor $\tilde u=\cos\tfrac{\omicron_{\mathrm{ang}}}{2}+\sin\tfrac{\omicron_{\mathrm{ang}}}{2}\vec u$ acts, in the idempotent basis of an axis $\vec u_{\mathrm r}$, as

$$
L_{\tilde u}\big|_{S_+(\vec u_{\mathrm r})}=\operatorname{diag}\bigl(e^{-i\omicron_{\mathrm{ang}}/2},\,e^{+i\omicron_{\mathrm{ang}}/2}\bigr),
$$

a single rotation of the plane whose two entries are one phase and its reciprocal — determinant one, trace $2\cos\tfrac{\omicron_{\mathrm{ang}}}{2}$ — so the two numbers a chiral theory would want independent, the charges of the two values, are here one number with opposite signs. The missing object is therefore not a matrix and not a normalisation but a second slot: left multiplication has one slot, and a connection carrying two unrelated slots is not $\mathbb{B}$-valued. What would lift it is a carrier that is not a left ideal — a two-slot structure, or an enlarged algebra on which the left action and the letter are independent — and nothing smaller lifts it, since on a left ideal the letter is a right-multiplication eigenvalue and left multiplications commute with right multiplications.

### 3. What the centre supplies: a vector-like abelian sector

The symmetry group of the biquaternionic abelian minimal coupling is not chosen; it is the $*$-unitary part of the centre, the complex line $\mathbb{B}_C=\mathrm{span}_{\mathbb{R}}\{e_t,ie_t\}$ whose $*$-unitary part is a circle. A central element is scalar, so it is a left multiplier and a right multiplier at once with zero coefficient of $\vec e_z$, and the two parts read the same factor: every group drawn from the centre assigns the two parts the same charge and cannot distinguish $\tilde\Xi_L$ from $\tilde\Xi_R$ — the abelian sector the framework supplies canonically is vector-like.

The qualification: the centre can act axially, but only with the two charges locked. A central phase $\digamma_{\mathrm{cph}}$ applied after the bar multiplies $\overline Q$ by $\bar\digamma_{\mathrm{cph}}$, and the bar exchanges the two values, so the two parts receive opposite phases — the ratio $q_R=-q_L$ and no other. Independent charges need the element $b$ off the centre.

### 4. The chiral abelian action, on the element

A chiral abelian symmetry assigns two charges, $q_L$ and $q_R$, and the element that carries them is

$$
b=\tfrac{q_L+q_R}{2}\,e_t-\tfrac{i}{2}(q_R-q_L)\,\vec e_z ,
$$

acting by right multiplication: for a part of value $L$, $Q\vec e_z=-iQ$, so

$$
Qb=\tfrac{q_L+q_R}{2}Q-\tfrac{i}{2}(q_R-q_L)(-iQ)=q_LQ,
$$

and for a part of value $R$, $Q\vec e_z=+iQ$ and the same line returns $q_RQ$; repeated, $Qb^n=q_{L,R}^{\,n}Q$, so the exponential returns the phase of the same charge on each part. No matrix and no charge symbol is needed: the two charges are the two coefficients of one element, and the value selects which multiplication returns. The element $b$ is central if and only if its $\vec e_z$ coefficient vanishes, that is if and only if $q_L=q_R$, and the action is then a central phase with both parts reading the same coefficient.

Why the right: a left multiplication keeps the letter of both parts, so $Q\mapsto aQ$ applies one element to the two parts and can give them no separate charges, whatever $a$ is; independent charges therefore need the right slot, and they need an element of two unequal parts, since a right multiplication by an element of a single value multiplies both by the same factor. The covariant derivative follows,

$$
D_{\imath}Q=\frac{\partial Q}{\partial R_{\imath}}+2\pi iA_{\imath}\,Q\,b,\qquad A_{\imath}\longmapsto A_{\imath}-\frac{\partial\Gamma}{\partial R_{\imath}},
$$

with $(D_{\imath}Q)'=D_{\imath}Q\,e^{i\theta_{\mathrm{cph}}}$ for arbitrary $q_L,q_R$, because $b$ commutes with the exponential it generates and the offending term cancels the shift of $A_{\imath}$; and the curvature is

$$
[D_{\imath},D_{\jmath}]Q=2\pi iF_{\imath\jmath}\,Q\,b,\qquad F_{\imath\jmath}=\frac{\partial A_{\jmath}}{\partial R_{\imath}}-\frac{\partial A_{\imath}}{\partial R_{\jmath}},
$$

an identity for arbitrary charges. The charge element multiplies on the right and the parent connection on the left; the two coincide only in the central case $q_L=q_R$, and a reader comparing the two forms compares them at equal charges.

### 5. The mass term, and the selection rule

The biquaternion Dirac equation is a pair of one-sided equations,

$$
\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\,\tilde\Xi_L,\qquad(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\,\tilde\Xi_R,
$$

with $\nu_m=m$ the mass wave number, the inverse mass length; the two lines are one chiral pair and not two independent dynamics, since eliminating one part gives the massive Klein–Gordon equation, and in the massless case the lines decouple. The mass term is *linear* in the field and *pairs the two values*, one part of each.

The bilinear is $\tilde\Xi^{\dagger}iR_{\mathrm{axf},\vec e_x}\tilde\Xi$, whose basis operator is a pure right multiplier by $\vec e_x$, and since $\vec e_x\vec e_z=-\vec e_z\vec e_x$ it carries a part of one value into a part of the other — so the bilinear pairs $L$ with $R$ and vanishes on an element of one value. The selection rule: a bare Dirac mass is invariant if and only if $q_L=q_R$, so a chiral fermion is massless in the unbroken phase — established by direct computation, and the algebraic content of the Standard Model's need for a Higgs field. The real structure $\tilde\Xi^{\flat}=-\tilde\Xi^{*}$ is $\mathbb{C}$-antilinear and order-reversing with fixed space $\mathbb{B}_\Phi$, and a central scalar multiplies it by the conjugate, $(\digamma_{\mathrm{cph}}F)^{\flat}=\bar\digamma_{\mathrm{cph}}F^{\flat}$; its price is that the two-sided equation holds for every field only for real $\digamma_{\mathrm{cph}}$, so the two-sided form is where the continuous central phase is broken to a sign.

### 6. What the invariant form does between the two values

$\langle X,Y\rangle_{\natural}=\mathrm{Sc}(X^{\natural}Y)$ is invariant under the **whole** Lorentz group (only norm one is used) and under the conjugate action; **none of the four corpus forms is antisymmetric**. It **vanishes between two elements of the same value**, and between the values it is nondegenerate — value $2$ on corresponding pairs at $\vec u=\vec e_z$. So **the form pairs one value with the other and pairs neither with itself**, and each value is **self-dual**.

**Self-duality is not self-conjugacy.** The conjugate action is a *different* action, and a value is not its conjugate; identifying the two makes the values coincide, which they do not. Only the pairing's self-duality holds, and it is what allows the invariant contraction between halves.

**The four-vector needs symmetrising.** $wv^{*}$ is Hermitian only if $w,v$ are proportional by a real factor; in general the four-vector is $V=iH$ with $H=\tfrac12(wv^{*}+vw^{*})\in\mathbb{B}_{\Psi}$, since $i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$. The parent's unsymmetrised $\tilde Q$ lands in $\mathbb{B}$ and not in the Hermitian subspace. For $v=w$, $H=ww^{*}$ has zero norm, so **a single element of one value gives a null four-vector — its flag direction**. And the two must **share a value** because $wv^{*}$ is then rank one, where two general elements give rank two — a plane rather than a direction.

### 7. The chirality operator is not the sector split

Two decompositions are in play and must not be conflated: the value decomposition splits an element by the chirality operator into its $L$ and $R$ parts; the sector decomposition splits the algebra by the Hermitian conjugation into the anti-Hermitian $\mathbb{B}_\Phi$ and the Hermitian $\mathbb{B}_\Psi$. Neither contains the other, and each direction has a one-line witness: $e_t+i\vec e_z$ is fixed by the star — Hermitian — and its value is $L$, so a sector element is not a sum of parts of one sector; and the star carries $\vec e_x-i\vec e_y$, whose value is $L$, into $-\vec e_x-i\vec e_y$, whose value is $R$. A statement about the two values is therefore not a statement about the sectors, and reading the material/informational split as a chirality is without algebraic support.

### 8. The ledger

| Item | Status |
|---|---|
| The two-valued structure and its Lorentz invariance | supplied |
| The oddness of the mass, the bilinear, the bar as exchanger | supplied |
| The chiral covariant derivative with curvature $2\pi iFQb$ | supplied |
| The mass selection rule: invariant iff $q_L=q_R$ | supplied |
| The vector-like character of the centre | supplied |
| The global-to-local connection argument itself | transcribed |
| The Higgs requirement and the Weyl/Dirac split | transcribed |
| A chiral symmetry group | not supplied — the principal gap |
| The values of $q_L$, $q_R$ | not supplied: parameters, as $q$ is |
| A physical Majorana-type mass from $\flat$ | not supplied: the single-field equation has spacelike plane waves |
| Anomaly cancellation for a chiral spectrum | not supplied: the structure is vector-like, so the triangle coefficients vanish identically |
| Empirical contact | not supplied: no prediction distinguishes the framework from standard chiral connection theory |

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** The direction is the article's own: it is named above, supplied by nothing in the algebra, and this section reads that same direction and introduces no second axis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the equation is printed; the mass is the off-diagonal entry.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Five-Sentence Summary

1. Chirality in this framework is a side, read from the pure right multiplier $\xi=-iR_{\mathrm{axf},\vec e_z}$ into the values $L$ and $R$, and Lorentz invariant with or without mass.
2. A left multiplication keeps the letter and applies one element to both values, so no non-abelian connection can be chiral — the rotor acts on the ideal as one phase and its reciprocal, and the missing object is a second slot, not a matrix.
3. The centre is scalar, so the canonical abelian group is vector-like, and the only axial action the centre permits locks the charges at $q_R=-q_L$.
4. A non-central charge element $b=\tfrac{q_L+q_R}{2}e_t-\tfrac{i}{2}(q_R-q_L)\vec e_z$ does give independent charges, with a covariant derivative $D_{\imath}Q=\partial_{\imath}Q+2\pi iA_{\imath}Qb$ and curvature $2\pi iF_{\imath\jmath}Qb$.
5. The mass term is a linear chiral pair, so a bare Dirac mass survives only when $q_L=q_R$ and a chiral fermion is massless in the unbroken phase — the algebraic content of the Higgs requirement — while a chiral symmetry group, the charge values, a physical Majorana mass and empirical contact are all still missing.

## One-Sentence Version

Because chirality is a side that left multiplication cannot read, the framework gives a chiral abelian coupling through a non-central element and never a chiral non-abelian one, which is why its canonical symmetry is vector-like and its chiral fermions are massless until a scalar supplies the pairing.

## What This Simplification Omits

- The summary, notation table, further reading, the eight open questions, and the whole external reading of the Majorana condition and spacetime signs (Cirilo-Lombardo's construction, its verified slips and its non-Hermitian claim).

Kept: the claim and the definition of chiral versus vector-like; the sixteen basis operators and the two four-dimensional multiplier families; the chirality operator with its square, trace and $2+2$ split; the sides argument; the $L$/$R$ definition; both product rules; the is-not list; the Lorentz-invariance remark with the six basis operators; the frame-dependence of the pair; the bar exchange and the star's failure; the non-abelian obstruction with $(aQ)_L=aQ_L$; the carrier and minimal-ideal reason; the spin-representation reading; the Peirce display with determinant one and trace $2\cos\tfrac{\omicron_{\mathrm{ang}}}{2}$; the second-slot argument and its lifting route; the centre as $*$-unitary part of $\mathbb{B}_C$; the vector-like conclusion; the axial locking $q_R=-q_L$; the charge element with both evaluations and the power law; the centrality criterion; the right-slot argument; the covariant derivative with its transformation; the curvature identity; the right-versus-left comparison; the Dirac pair with $\nu_m=m$; the two-sided form and the antilinearity; the bilinear with $\vec e_x\vec e_z=-\vec e_z\vec e_x$; the selection rule; the real structure with its central-scalar law and the real-phase price; the two decompositions with both witnesses; and the full twelve-row ledger.

*The frame is a double cover: a rotation by $2\pi$ is $U(2\pi)=-e_t$, which acts as $-1$ in the left slot and $+1$ in the right slot.*

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*
