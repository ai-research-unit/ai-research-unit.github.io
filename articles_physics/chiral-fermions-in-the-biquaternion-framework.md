# __Chiral Fermions in the Biquaternion Framework__

----> <a href="../articles_physics_simplified/chiral-fermions-in-the-biquaternion-framework_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A **chiral fermion** is a fermion whose left and right parts carry *inequivalent* representations of the symmetry group. The **vector-like** alternative is a fermion whose two parts carry the same representation; a vector-like fermion may have a mass term that pairs the two parts, and a chiral fermion may not. The distinction is not a technicality: the matter content of the Standard Model is chiral, with the left-handed quarks and leptons in $SU(2)$ doublets and their right-handed partners in singlets, and the immediate kinematic consequence is that no bare fermion mass is invariant. The electron mass appears only after electroweak symmetry breaking, through the coupling of the two parts to the Higgs field, whose vacuum expectation value carries the charge that the mass term lacks.

This article asks what the biquaternion framework, in the notation of the companion articles, supplies for that structure. The presentation is organized around one question — *can the framework distinguish the two parts in a connection interaction?* — and the answer is split, at the outset, into the three categories the corpus uses.

- **Established, and recomputed below.** The state of a fermion is an element of $\mathbb{B}$, and its chirality is a side, of which the subscript records the two values. The values are read from one basis operator, $\xi=-iR_{\mathrm{axf},\vec e_z}$ — a pure right multiplier, hence an example of the right slot — which carries the $L$ part to minus itself and the $R$ part to plus itself. The mass bilinear of the corpus pairs one part of each value and vanishes on an element of one value. A *chiral* abelian local symmetry with independent charges $ϙ_L,ϙ_R$ is consistent: the action $Q\mapsto Qb$ by the charge element $b=\tfrac{ϙ_L+ϙ_R}{2}e_t-\tfrac{i}{2}(ϙ_R-ϙ_L)\vec e_z$ multiplies the two parts by the two charges, the covariant derivative is covariant for arbitrary charges, and the curvature is $\frac{2\pi i}{h}F_{\imath\jmath}Qb$. The mass bilinear is invariant if and only if $ϙ_L=ϙ_R$: a chiral fermion cannot carry a bare Dirac mass.
- **Established from the read list, and sharpened here.** The symmetry group of the biquaternionic abelian minimal coupling is the $*$-unitary part of the centre $\mathbb{B}_{C}$. A group drawn from the centre multiplies the two values alike, so it assigns them equal charges: it is vector-like and cannot be chiral. A chiral abelian group needs a right multiplication by an element off the centre, and $b$ is that element whenever $ϙ_L\neqϙ_R$ — the structure whose algebraic status the connection article leaves open.
- **Gap, left visible.** The algebra's real structure $\flat=-{}^{*}$ supplies the shape of a conjugate pairing with the quantum numbers of a Majorana-type mass, but the single-field equation built on it is not a physical mass: its central-phase plane waves sit on the spacelike locus (the companion *Antilinear Structure and the Two Kinds of Mass* shows this). The operation that exchanges the two values is the coefficient bar, and a physical Majorana pairing must be built on a conjugation of that kind. The parent's own mass term is the linear chiral pair, through which the continuous central phase passes and which conserves the vector $\mathrm{U}(1)$; it is not the antilinear pairing. Whether a given fermion uses the bar is the question of the companion *The Neutrino and Majorana Fermions in Biquaternionic Form*. It is recorded here only for its consequence: the framework's vector-like structure and the real structure's antilinear pairing do not naturally meet.

The article is organized as follows. The next section recalls what operator chirality is, fixes the two components of the pair and what they cost, and separates the value from the eight objects it is routinely attached to. The section after that writes the chiral local symmetry on the element and derives the mass selection rule. A section then determines what the algebra's centre supplies, and why it is vector-like; a section treats the mass term and the algebra's real structure; a section records an external reading of the Majorana condition and the spacetime signs; and a section separates the two values from the material/informational sector split, and what the framework supplies from what it only transcribes. Open questions close the argument, and a last section writes out the matrix display of the five frame basis operators once, for comparison with the literature.

No statement of the body is written with an array. The argument is carried by elements, their products and one basis operator, and an array appears only where the array is the object.

## Operator Chirality and the Subscript

**Chirality is a side.** Operator chirality is the side on which an operator multiplies: the left slot, the right slot, or both. A basis operator is $L_aR_b$, acting $Q\mapsto aQb$, and the sixteen basis operators are a basis of the operators on $\mathbb{B}$. The pure left multipliers form a four-dimensional family, the pure right multipliers another, and the two overlap in the scalar multiples of the identity; every other direction of the operator space carries both slots at once. The article takes the notion from the corpus's operator article (*Operator Chirality on the Biquaternion Algebra*) and adds nothing to it.

**The state is an element.** In this framework the state of a fermion is an element of $\mathbb{B}$, written $\tilde{Ξ}$, and a general element is written $Q$. Every statement below is a statement about elements, their products, and one basis operator.

**One basis operator that carries the split.** That basis operator is

$$
\xi=-iR_{\mathrm{axf},\vec e_z},
\qquad
\xi\,Q=-i\,Q\,\vec e_z ,
$$

a **pure right multiplier**: it multiplies on the right by the third unit, with the phase $-i$. It squares to the identity, has trace zero, and splits the coefficient space two and two. It is not an array: a reader who writes it as a diagonal display is reading it in a basis where it happens to be diagonal.

**The two slots are on opposite sides.** The gradient of the corpus multiplies on the left, and the chirality operator multiplies on the right. That difference of sides is the operator statement of chirality, and no change of basis moves one side into the other.

**The value is the subscript.** The operator acts on an element by $\xi Q=-iQ\vec e_z$, so an element is $L$ when right multiplication by $\vec e_z$ returns $-i$ times it, and $R$ when it returns $+i$ times it: $\tilde{Ξ}_{L},\tilde{Ξ}_{R}$ for a state, $Q_L,Q_R$ for a general element. The letters are the Dirac ones, $L$ is the minus value and $R$ the plus one (*Matrix Representations Conventions*, §*The Subscript on an Element*). The two parts are of two complex dimensions each, every element is one part of each value, and only the zero element is both.

**The rule for products.** A product takes the letter of its right factor, $(QR)\vec e_z=Q(R\vec e_z)$, and a left multiplication keeps the letter, $(aQ)\vec e_z=a(Q\vec e_z)$. Both are the definition applied once, and they are the rule the connection section below runs on: a right multiplication can return two different factors on the two values, a left multiplication applies one element to both.

**What the value is not.** The letter is a name and not a quantity. It is read from one operator, not from a sign carried by the algebra: a $\mathbb{Z}/2$ grading would need a multiplicative functional, and the two families of multipliers overlap in the scalars, which have no side. The value is likewise not a root, an idempotent, a Peirce decomposition or a Peirce basis, a spinor, a Pauli array, an ideal or a Clifford algebra, and none of the eight enters this article. They touch it at one point, and the coincidence is stated because the corpus is full of it: the Peirce sign of the third axis is $P=R_{i\vec e_z}=iR_{\vec e_z}=-\xi$, so for that root, and for no other, the Peirce projector is $\tfrac12(I-\xi)$.

**The value is not a property of the massless limit.** The chirality operator commutes with each of the six Lorentz basis operators, so the value is Lorentz invariant with or without a mass; what the mass does is make the two parts visible to each other, and that is a statement about the equation and not about the invariance of the label. The warrant is one line and it is a statement about sides: $\xi$ is a pure right multiplier, a bivector basis operator is $L_aR_b$ with $b$ in the span of $e_t$ and $\vec e_z$, and right multiplications commute with one another. So the two operators occupy the same slot and cannot obstruct each other.

**What the pair costs.** The operator names one unit, $\vec e_z$, because a basis operator multiplies by invertibles. A right multiplication by another unit gives another basis operator and another pair of values, so the pair is a property of the declared frame and not a direction in space; the article uses the pair the corpus fixes, and no statement below needs a second one.

**The two conjugations and the two values.** The coefficient bar exchanges them: $\xi(\overline Q)=-\overline{\xi(Q)}$, so $\overline{Q_L}$ has the value $R$ and $\overline{Q_R}$ the value $L$. The warrant is the definition of $\xi$: the bar conjugates its $i$ and leaves its unit alone, so the two signs are opposite. The Hermitian conjugation preserves neither value: it fixes $e_t+i\vec e_z$, whose value is $L$, and it carries $\vec e_x-i\vec e_y$, whose value is $L$, into $-\vec e_x-i\vec e_y$, whose value is $R$. One conjugation exchanges the two values, the other mixes them, and the sections below use both facts.

## Chiral Local Symmetry on the Element

**The charge element.** A chiral abelian symmetry assigns two charges, $ϙ_L$ and $ϙ_R$. The element that carries them is

$$
b=\tfrac{ϙ_L+ϙ_R}{2}\,e_t-\tfrac{i}{2}(ϙ_R-ϙ_L)\,\vec e_z ,
$$

and the symmetry acts by the right multiplication

$$Q^{2}\,\longmapsto\,e^{i\theta_{\mathrm{cph}}},Q_{L}\,e^{i\theta_{\mathrm{cph}}}=e^{i\theta_{\mathrm{cph}}}\,Q_{L},Q_{R}\,e^{i\theta_{\mathrm{cph}}}=e^{i\theta_{\mathrm{cph}}}\,Q_{R}.
$$

The two identities are the definition of the value read twice. For a part of value $L$ one has $Q\vec e_z=-iQ$, so

$$
Qb=\tfrac{ϙ_L+ϙ_R}{2}Q-\tfrac{i}{2}(ϙ_R-ϙ_L)Q\vec e_z
=\tfrac{ϙ_L+ϙ_R}{2}Q-\tfrac{i}{2}(ϙ_R-ϙ_L)(-iQ)=ϙ_LQ,
$$

and for a part of value $R$ one has $Q\vec e_z=+iQ$ and the same line returns $ϙ_RQ$. Repeated, it returns $Qb^n=ϙ_{L,R}^{\,n}Q$, so the exponential returns the phase of the same charge on each part. No matrix and no charge symbol is needed: the two charges are the two coefficients of one element, and the value selects which of the two the multiplication returns.

The angle is $\theta_{\mathrm{cph}}$, the integrated phase function over $\frac{h}{2\pi}$: the charge and the potential are real, so the angle is real.

**Vector-like is the case of one factor.** The element $b$ is central if and only if its $\vec e_z$ coefficient vanishes, that is, if and only if $ϙ_L=ϙ_R$; the action is then a central phase and both parts read the same coefficient, $ϙ_L=ϙ_R=ϙ$.

**Why the action is written on the right.** A left multiplication keeps the letter of both parts, so an action $Q\mapsto aQ$ applies one element to the two parts and can give them no separate charges, whatever $a$ is. Independent charges therefore need the right slot. They also need an element of two unequal parts, because a right multiplication by an element of a single value multiplies both parts by the same factor. The two conditions are one: the element $b$ has two unequal parts exactly when $ϙ_L\neqϙ_R$.

**The covariant derivative.** With the connection $A_{\imath}$ and the transformation

$$
D_{\imath} Q=\frac{\partial Q}{\partial R_{\imath}}+\frac{2\pi i}{h}A_{\imath}\,Q\,b,
\qquad
A_{\imath}\longmapsto A_{\imath}-\frac{\partial\Gamma}{\partial R_{\imath}},
$$

one has $(D_{\imath} Q)'=D_{\imath}\,Q\,e^{i\theta_{\mathrm{cph}}}$ for arbitrary $ϙ_L,ϙ_R$. The warrant is that the derivative of the transformation is $\frac{2\pi i}{h}\bigl(\partial\Gamma/\partial R_{\imath}\bigr)\,b$ times the same factor, since $b$ commutes with the exponential it generates; the term that would spoil the covariance then cancels against the shift of $A_{\imath}$, which is also on the right.

**The curvature.** The element $b$ is constant, and left and right multiplications commute, so $b$ factors out on the right and the commutator acts on the scalar alone:

$$
[D_{\imath},D_{\jmath}]Q=\frac{2\pi i}{h}F_{\imath\jmath}\,Q\,b,
\qquad
F_{\imath\jmath}=\frac{\partial A_{\jmath}}{\partial R_{\imath}}-\frac{\partial A_{\imath}}{\partial R_{\jmath}},
$$

an identity for arbitrary $ϙ_L,ϙ_R$.

**The side of the multiplication.** The charge element multiplies on the right, and the connection of the parent minimal coupling multiplies on the left; the two coincide only in the central case, that is, only when $ϙ_L=ϙ_R$. A reader who compares the two forms compares them at equal charges.

**One connection per charge.** The curvature of this construction is the single two-form $F_{\imath\jmath}$ of the parent minimal coupling. The construction therefore supplies one abelian connection per independent charge and does not unify the two into a simple group: the algebra supplies the element $b$ and the two connections, not a group that contains both.

## The Letter Law as an Obstruction

**A chiral non-abelian action would need the two values to see different matrices.** That is the whole of what the word *chiral* asks of a symmetry group: a transformation $g$ acting as $g_L$ on $Q_L$ and as $g_R$ on $Q_R$, with $g_L$ and $g_R$ inequivalent. The Standard Model's $SU(2)_L$ takes $g_R=1$ and $g_L$ the doublet action, and every statement about weak isospin presupposes that a group can be told to act on one value only.

**The letter law forbids it, and the forbidding is one line of arithmetic on sides.** The law for products is $(QR)\vec e_z=Q(R\vec e_z)$: a left multiplication keeps the letter of its argument. So for any element $a$, $(aQ)_{L}=aQ_{L}$ and $(aQ)_{R}=aQ_{R}$ — one operator, applied identically to both values. No choice of $a$ makes the two actions inequivalent, because the action does not read the subscript at all. A left multiplication is therefore vector-like by construction, and the framework's only chiral action is the right multiplication by the charge element $b$ of §*Chiral Local Symmetry on the Element*, which is abelian.

**This is a statement about the carrier and not about the work.** [The Connection Carrier of the Material Sector: Why the Action Is One-Sided](the-connection-carrier-of-the-material-sector-why-the-action-is-one-sided.html) collects the reason: the carrier is a minimal left ideal, a left ideal is preserved by left multiplications and by no right multiplication, so the action that carries the spinor is one-sided by necessity. A one-sided action cannot distinguish the two values, and the chirality of a non-abelian factor would require precisely that distinction. The failure is structural: it survives any amount of further computation on the same carrier.

**The same fact read positively.** Restricted to the rotation group, the left action is the **spin representation** on a minimal left ideal — [The One-Sided Action and the Spin Representation](../articles_maths/the-one-sided-action-and-the-spin-representation.html) states it and proves it. So the framework does have an irreducible carrier for spin-half matter, and what it lacks is a second one, or a second action on the same one, that would let a non-abelian group see one value and not the other. [Representation Is a Function of Spin](representation-is-a-function-of-spin.html) states the general form: representation is a function of spin, so the spinor module comes with the spinor's spin and not with a symmetry label attached.

**A third reading, and the shortest one: one phase and its inverse.** Write the left action of a rotor — an element of $\mathrm{SU}(2)=\mathrm{Spin}(3)$, the unit real quaternions — on the ideal in the Peirce basis of an axis $\vec u_{\mathrm r}$. A unit rotor $\tilde u=\cos\tfrac{\omicron_{\mathrm{ang}}}{2}+\sin\tfrac{\omicron_{\mathrm{ang}}}{2}\vec u$ acts there as

$$
L_{\tilde u}\big|_{S_+(\vec u_{\mathrm r})}=\operatorname{diag}\bigl(e^{-i\omicron_{\mathrm{ang}}/2},\,e^{+i\omicron_{\mathrm{ang}}/2}\bigr),
$$

a single rotation of the plane whose two entries are one phase and the reciprocal of that phase. The determinant is one, the trace is $2\cos\tfrac{\omicron_{\mathrm{ang}}}{2}$, and the two numbers a chiral theory would want to be independent — the charges of the two values — are here the same number with opposite signs. A chiral action needs instead

$$
\tilde\Xi\ \longmapsto\ \Lambda\tilde\Xi_L+\tilde\Xi_R,\qquad \Lambda=\exp\Bigl(\frac{2\pi i}{h}\textstyle\sum_a\Gamma_aT_a\Bigr),
$$

in which $\Lambda$ reaches one value and not the other. The missing object is therefore not a matrix and not a normalisation: it is a **second slot**. Left multiplication has one slot, and a connection that carries two unrelated slots is not $\mathbb{B}$-valued — it is a pair of elements with no relation between them, which is the two-sided operator $\mathrm{Sd}$ only when the dagger ties the pair, and the tie is what removes the independence again.

**What would lift it.** A carrier that is not a left ideal — a two-slot structure, or an enlarged algebra on which the left action and the letter are independent — which is the route named in *Electroweak Theory in the Biquaternion Framework: The U(2) Reach and the Chiral Wall*. Nothing smaller lifts it: on a left ideal the letter is a right-multiplication eigenvalue, and left multiplications commute with right multiplications up to the letter they preserve.

## What the Centre Supplies: A Vector-Like Abelian Sector

The symmetry group of the biquaternionic abelian minimal coupling is not chosen; it is the **$*$-unitary part of the centre** of the algebra (*The Minimal Coupling in Biquaternionic Form*), the complex line $\mathbb{B}_{C}=\mathrm{span}_{\mathbb{R}}\{e_t,ie_t\}$ whose $*$-unitary part is a circle. The article takes that result as given and reads its consequence for the two values.

A central element is scalar, so it is a left multiplier and a right multiplier at once, and its coefficient of $\vec e_z$ is zero: the two parts read the same factor. Every group drawn from the centre therefore assigns the two parts the same charge. Such a group cannot distinguish $\tilde{Ξ}_{L}$ from $\tilde{Ξ}_{R}$, and the abelian sector the framework supplies canonically is **vector-like**.

**The axial rotation is off the centre.** The chirality operator generates a one-parameter group by its exponential: $\tilde{Ξ}\mapsto e^{i\theta_{\mathrm{axr}}\xi}\tilde{Ξ}$, which is the right multiplication $\tilde{Ξ}\mapsto\tilde{Ξ}\,e^{\theta_{\mathrm{axr}}\vec e_z}$ (*Anomalies and Anomaly Cancellation: Four Conditions Become None*, where the identity is used). Its family is a family of right multiplications, and it multiplies the $L$ part by $e^{-i\theta_{\mathrm{axr}}}$ and the $R$ part by $e^{+i\theta_{\mathrm{axr}}}$: it is genuinely axial, and its generator $\vec e_z$ is not central, so the group it generates is not a subgroup of the centre.

**The qualification.** The centre can act axially, but only with the two charges locked. A central phase $\digamma_{\mathrm{cph}}$ applied after the bar multiplies $\bar Q$ by $\bar\digamma_{\mathrm{cph}}$, and the bar exchanges the two values, so the two parts receive opposite phases: the ratio $ϙ_R=-ϙ_L$, and no other. Independent charges need the element $b$ off the centre. The implication is what the article uses: the centre can act axially, but never with independent charges, so a non-central element is the prerequisite for a general chiral sector. There the gap of the connection article is that the Lie algebra of $\mathbb{B}$ read as an associative algebra is $\mathfrak{gl}(2,\mathbb{C})$, whose traceless part is not compact, so that a reality and tracelessness condition must select a compact algebra before a Yang–Mills structure can be claimed. The present article inherits that gap and sharpens its meaning: without those conditions the framework has no chiral symmetry group at all, because the only symmetry group it supplies canonically is the scalar centre.

## The Mass Term and the Real Structure

The biquaternion Dirac equation of the parent is a pair of one-sided equations,

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R}=2\pi\nu_m\,\tilde{Ξ}_{L},
\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=2\pi\nu_m\,\tilde{Ξ}_{R} .
$$

Here $\nu_m=\frac{mc}{h}$ is the mass wave number, the inverse of the mass length.

The first is the equation of the $R$ part and the second of the $L$ part. They are the two lines of one chiral pair, not two independent dynamics: eliminating one part gives the massive Klein–Gordon equation, and in the massless case the lines decouple into $\tilde\nabla_\Phi\tilde{Ξ}_{R}=0$ and $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=0$. The pair is complete as written, both lines acting from the left, and $\natural$ is the conjugation that separates them (*Operator and Calculus Conventions*, §*The Two Sides and the Renaming Theorem*).

The mass term is **linear** in the field and it **pairs the two values**, one part of each. The same equation, read on the whole algebra, has the two-sided form

$$
(\tilde\nabla_\Phi)^{\natural}F=m\,\xi(\bar F)=-im\,\bar F\,\vec e_z ,
$$

in which the derivative acts from the left and the mass from the right through the chirality operator, the conjugation supplying the antilinear part (Kravchenko's dictionary; the companion *The Dirac Equation in Biquaternionic Form*). The pair is linear in the field and the two-sided equation is antilinear in its mass term, so they are different operators, and the pair is the definition.

**The bilinear.** The mass bilinear of the corpus is the Dirac bilinear $\tilde{Ξ}^{\dagger}iR_{\mathrm{axf},\vec e_x}\tilde{Ξ}$. The basis operator in it is the timelike frame basis operator, a pure right multiplier by $\vec e_x$, and $\vec e_x\vec e_z=-\vec e_z\vec e_x$: the basis operator therefore carries a part of one value into a part of the other, so the bilinear pairs the $L$ part with the $R$ part and never a part with itself. Two consequences are one line each. Under the discrete transformation $\tilde{Ξ}\mapsto\xi\tilde{Ξ}$ the bilinear changes sign, so it is odd in the value; and on an element of one value it vanishes, because the second value is absent. A single-valued element has no Dirac mass bilinear at all, which is the precise sense in which a lone Weyl field cannot carry a **Dirac** mass. It is not a statement that such a field is massless: a Majorana mass pairs the field with its own conjugate and needs no second value.

**The vector phase and the axial rotation.** Both parts carry the phase $\digamma_{\mathrm{cph}}$ under the central phase $Q\mapsto\digamma_{\mathrm{cph}} Q$, and the phases $e^{-i\theta_{\mathrm{axr}}}$ and $e^{+i\theta_{\mathrm{axr}}}$ under the axial rotation $Q\mapsto Qe^{\theta_{\mathrm{axr}}\vec e_z}$. The bilinear pairs one part with the other, so the two phases enter it as a product: the amplitude the mass term is built from carries the phase $e^{2i\theta_{\mathrm{axr}}}$, and the term is invariant exactly when $e^{2i\theta_{\mathrm{axr}}}=1$, that is for $\theta_{\mathrm{axr}}\in\pi\mathbb{Z}$, the sign $\tilde{Ξ}\mapsto-\tilde{Ξ}$. The mass term therefore conserves the vector $\mathrm{U}(1)$ and breaks the axial one; the survival of $\theta_{\mathrm{axr}}\in\pi\mathbb{Z}$ is the statement that a bilinear is even in the field. The axial current, built from $\xi$ in the companion *Anomalies and Anomaly Cancellation: Four Conditions Become None*, consequently has a divergence proportional to the mass bilinear and vanishes only at $m=0$; the vector current is conserved at every $m$.

**The real structure.** The algebra's antilinear involution is the real structure $\tilde{Ξ}^{\flat}=-\tilde{Ξ}^*$. It pairs an element with its conjugate, it is $\mathbb{C}$-antilinear and order-reversing with a sign, its fixed space is $\mathbb{B}_{\Phi}$, and a central scalar multiplies it by the conjugate, $(\digamma_{\mathrm{cph}} F)^{\flat}=\bar\digamma_{\mathrm{cph}} F^{\flat}$. Its single-field equation $\tilde\nabla_\Phi\tilde{Ξ}=2\pi\nu_m\tilde{Ξ}^{\flat}$ is therefore not invariant under the continuous central phase, and its plane waves are spacelike, so it is not a physical mass (the companion *Antilinear Structure and the Two Kinds of Mass*). It neither preserves nor exchanges the two values — it mixes them, as the star does — and it preserves the sector split, so the operation that exchanges the values is the bar and not $\flat$. That is the precise difference between a Majorana-type pairing and an ordinary Dirac mass.

**The price of the antilinear mass term.** Under $F\mapsto\digamma_{\mathrm{cph}} F$ the derivative term is multiplied by $\digamma_{\mathrm{cph}}$ and the conjugated term by $\bar\digamma_{\mathrm{cph}}$, so the two-sided equation holds for every field only for real $\digamma_{\mathrm{cph}}$. The two-sided form is thus the place where the continuous central phase is broken to a sign, and the one-sided pair, which is linear, is the place where it is conserved.

## What the Invariant Form Does Between the Two Values

**The form the algebra supplies.** $\langle X,Y\rangle_{\natural}=\mathrm{Sc}(X^{\natural}Y)$ is invariant under the Lorentz action — only the norm-one condition is used, so the invariance holds for the **whole group** and not for a subgroup of it — and it is invariant under the conjugate action as well. There are four forms available in the corpus's conventions and **none of them is antisymmetric**; the invariant bilinear form is the quaternionic one, it is symmetric, and the antisymmetric contraction of the older calculus is a property of the carrier and not one of the four.

**What it does between the values, and this is the load-bearing fact.** Two elements of the **same** value are never paired: $\mathrm{Sc}(X^{\natural}Y)=0$ whenever $X$ and $Y$ carry the same value. On the pair (one value, the other) the form is **nondegenerate**: at $\vec u=\vec e_z$ the minus value is spanned by $e_t+i\vec e_z$ and $\vec e_x-i\vec e_y$, the plus value by $e_t-i\vec e_z$ and $\vec e_x+i\vec e_y$, and the form takes the value $2$ on each pair of corresponding elements and $0$ across.

**So the form pairs one chirality with the other and pairs neither with itself.** A nondegenerate invariant form carries a value onto the dual of the other, and by symmetry onto its own dual too; hence **each value is self-dual**.

**But self-duality is not self-conjugacy, and the difference is the whole point.** The conjugate action is a **different action**, and a value is not its conjugate; the two are related by the conjugation identity of the algebra and by nothing weaker. A reader who identifies the two is reading one action twice and will conclude that the values coincide, which they do not. **The form's self-duality is a statement about the pairing; self-conjugacy would be a statement about the action**; only the first is true, and it is what makes an invariant contraction between the two halves possible.

**The four-vector from a pair.** For two elements of one value, $\tilde Q=w\,v^{*}$ transforms as $U(wv^{*})U^{*}$, and it is Hermitian **if and only if** $w$ and $v$ are proportional by a real factor. In general the relevant object is the symmetrised

$$
H(w,v)=\tfrac12\bigl(w\,v^{*}+v\,w^{*}\bigr)\in\mathbb{B}_{\Psi},
\qquad
V(w,v)=i\,H(w,v)\in\mathbb{B}_{\Phi},
$$

where the inclusion uses $i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$. **The symmetrisation is not cosmetic**: the parent's unsymmetrised $\tilde Q$ lands in the full algebra $\mathbb{B}$ and not in the Hermitian subspace, so it is a four-vector only in the degenerate case $v=\pm w$. For $v=w$ one has $H=ww^{*}$, whose quaternionic norm vanishes, so **a single element of one value determines a null four-vector — its flag direction**; the explicit check at $\vec u=\vec e_z$ gives $w=\tfrac12(e_t+i\vec e_z)$, $H=\tfrac12(e_t+i\vec e_z)$, $V=\tfrac i2e_t-\tfrac12\vec e_z$ with $\langle V\rangle_{\natural}=0$.

**Why the two must share a value.** For $w$ and $v$ of one value the product $wv^{*}$ is of **rank one**; for two general elements it is of rank two. **The shared value is what makes the product rank one**, and that is why the four-vector map is defined on a pair of one value rather than on two arbitrary elements: the rank is the count of directions the product can carry, and a rank-two product carries a plane rather than a direction.

## An External Reading of the Majorana Condition and the Spacetime Signs

An external source reaches this article's own question — which mass terms the algebra allows, and on which sign pattern — from a direction that shares none of the corpus's conventions, and it is worth recording because it exhibits the dependence on the signs independently. D. J. Cirilo-Lombardo (*Algebraic structures, physics and geometry from a Unified Field Theoretical framework*, arXiv:1411.5493v3 [hep-th], 2015) performs Majorana's 1937 transformation on the structural group of his own unified field theory, and states his aim in the terms this article uses: to obtain a transformation for which the Dirac equation becomes real-coefficient and symmetric "for both: fermions and antifermions."

**The algebraic core is one sign flip.** The input of that construction is a triple with one square flipped. In the framework's language the three elements $i\vec e_x$, $\vec e_y$ and $i\vec e_z$ have the squares $+e_t$, $-e_t$ and $+e_t$, and they close on one another up to signs, $(i\vec e_x)\vec e_y=i\vec e_z$, $\vec e_y(i\vec e_z)=i\vec e_x$ and $(i\vec e_z)(i\vec e_x)=-\vec e_y$; that is the split form of the three-dimensional triple, and it is what the source's transformation uses. The move is a change of the sign of one unit in the norm condition, from $a_0^2+a_1^2+a_2^2+a_3^2=1$ to $a_0^2+a_1^2-a_2^2+a_3^2=1$, and it is a structural choice and not a consequence of the algebra. What the source derives from it — that the transformed group is real and symmetric, hence that a Majorana condition is available — is recorded as the source's result and not re-derived here.

**What was verified, and what was not.** Three printed slips are recorded with it, and all three concern the source's own displays rather than the transformation: the source's set of four is not a quaternionic set until a sign is restored, the time-like member being opposite to the scalar one; one entry of the printed transformed group carries the wrong sign in one of its combinations; and the sentence that the transformed group and its transpose multiply to the identity does not reproduce — the identity that holds is the quaternionic one *before* the transformation. The full record is in *The Biquaternion Basis of a Unified-Field Fibre Bundle*.

**The dependence on the signs, and what it does not add.** The source asserts that the availability of a Majorana representation is tied to the spacetime signs, and here the corpus has already said more: in *Real Spinors and Reality Conditions on the Biquaternion Algebra with Hermitian Adjoint* the reality type of the spinor representation is a function of the signs modulo eight, and the four-dimensional carrier does carry a real structure in these signs. That classification is what this article's third open question reflects: a Majorana-type coupling must be built on an antilinear structure of the carrier, and cannot be manufactured inside one value. The source states the dependence and gives no table; the corpus's table is the contribution, and the source's Section V is an external worked instance of it.

**The non-Hermitian claim, kept apart.** The source also reports **non-Hermitian** dynamic operators as a structural feature. The corpus's translation separates two things: the source's own structural object is Hermitian — it is an element of $\mathbb{B}_{\Psi}$ — and the non-Hermiticity the paper flags belongs to the *generalized momentum* of its second sector, where the paper itself notes that $E^2+H^2$ can be negative. So the claim does not put a non-Hermitian generator into the chirality structure this article uses; the Born weight here is still the Hermitian form of a Hermitian element, read through the trace, and the assertion is recorded as one about that other sector rather than about the algebra. Its algebraic engine is the same one-sign flip of the triple, and it is the same move that separates the algebra's real structure $\flat$ from its compact conjugations.

Nothing here changes this article's findings or its open questions. The source is recorded as an independent instance of the same sign-dependent classification, not as support for any interpretation of the framework.

## Chirality Is Not the Sector Split

Two decompositions of the framework are in play in this article and its parents, and they must not be conflated.

- The **value decomposition** is the split of an element by the chirality operator into its $L$ and $R$ parts, one of two complex dimensions each. It is the subject of this article.
- The **sector decomposition** is the split of the algebra by the Hermitian conjugation into the anti-Hermitian $\mathbb{B}_{\Phi}$ and the Hermitian $\mathbb{B}_{\Psi}$.

Neither decomposition contains the other, and each direction has a one-line witness.

The sector decomposition does not refine the value decomposition: $e_t+i\vec e_z$ is fixed by the star — it is Hermitian — and its value is $L$, so an element of one sector is not a sum of parts of one sector. The value decomposition does not refine the sector decomposition either: the star carries $\vec e_x-i\vec e_y$, whose value is $L$, into $-\vec e_x-i\vec e_y$, whose value is $R$, so the star does not act within the two values.

A statement about the two values is therefore not a statement about the sectors, and the temptation to read the material/informational split as a chirality is without algebraic support. This is the electron article's two findings, "chirality is not the same as the sector split" and "the two decompositions share no part", in the form the subscript gives them, and this article inherits them unchanged.

## What the Framework Supplies, Transcribes, and Does Not Supply

**What it supplies.**

- *The two-valued structure and its invariance.* Every element carries the subscript; the value is Lorentz invariant with or without a mass; the bar exchanges the two values and the star does not preserve them.
- *The oddness of the mass.* The Dirac bilinear is odd in the value and vanishes on an element of one value; the parent's mass term is the linear chiral pair, the operation that exchanges the values is the bar, and $\flat$ neither preserves nor exchanges them. This is established.
- *The chiral covariant derivative on the element.* For independent charges $ϙ_L,ϙ_R$ the action $Q\mapsto Qe^{i\theta_{\mathrm{cph}}}$ and the derivative $D_{\imath} Q=\partial  Q/\partial R_{\imath}+\frac{2\pi i}{h}A_{\imath} Qb$ are covariant, with curvature $\frac{2\pi i}{h}F_{\imath\jmath}Qb$. The charge element multiplies on the right, so the parent's left-multiplied form is recovered only in the vector-like case.
- *The mass selection rule.* A bare Dirac mass is invariant if and only if $ϙ_L=ϙ_R$; a chiral fermion is massless in the unbroken phase. This is established by direct computation and is the algebraic content of the Standard Model's need for a Higgs field.
- *The vector-like character of the centre.* The only canonically available abelian symmetry group is the scalar centre, which cannot be chiral.

**What it only transcribes.**

- *The global-to-local connection argument itself.* The localization of a phase and the appearance of a connection are the read-list minimal coupling's; the chiral variation above is that argument run with the charge element $b$ instead of a scalar charge $ϙ$.
- *The Higgs requirement.* That a chiral fermion needs a compensating scalar field is read off the selection rule; the mechanism by which the scalar acquires its expectation value is the subject of the companion *The Higgs Mechanism in Biquaternionic Form*, for the abelian case. The Yukawa coupling that would convert the vacuum value into a fermion mass is not constructed there either, so the fermion mass itself is not supplied.
- *The Weyl/Dirac split.* The two-component equations of the massless limit, and the helicity–chirality locking, are worked in the exercise articles of the read list; this article uses them and does not re-derive them.

**What it does not supply.**

- *A chiral symmetry group.* The centre is scalar and vector-like; a non-central structure, and with it the reality and compactness conditions that would select a compact algebra, are not derived. This is the principal gap.
- *The value of the charges.* $ϙ_L$ and $ϙ_R$ are parameters, exactly as $ϙ$ is in the abelian minimal coupling; the algebra does not fix them.
- *The resolution of the real structure's pairing.* The parent's mass term is the linear chiral pair and conserves fermion number. The algebra's $\flat$ supplies the shape of a conjugate pairing of Majorana type, but its single-field equation is not a physical mass; whether a given fermion uses the bar is open, and is the pivot on which the framework's chiral sector turns.
- *Anomaly cancellation for a chiral spectrum.* The framework's own structure is anomaly-free, and not by a nontrivial cancellation: it is vector-like, so the left and right spectra coincide and the triangle coefficients vanish identically. The axial density itself is computed from the chirality operator in the companion *Anomalies and Anomaly Cancellation: Four Conditions Become None*. What is not supplied here is a cancellation condition for a chiral non-central group, since no such group is supplied.
- *Empirical contact.* As everywhere in the framework, no prediction distinguishing it from the standard chiral connection theory is offered.

## Open Questions

1. **Can the framework host a chiral symmetry group?** The centre supplies only a scalar, vector-like abelian group. The two values need a non-central action, hence a symmetry group beyond the scalar centre; the read-list connection article's reality and scalar-freeness conditions are the prerequisite, and whether they admit a compact simple algebra inside the biquaternion algebra is not settled.

2. **Which interpretation of the phase is physical?** A central phase multiplies the two values alike; applied after the bar it multiplies them with opposite signs. Whether the physical field is read as it stands or through the bar decides between the vector-like and the axial reading, and this article does not decide it.

3. **What is the physical status of the real structure's pairing?** The parent's mass term is the linear chiral pair, through which the continuous central phase passes, so the framework's fermion number is conserved by it. The algebra's $\flat=-{}^{*}$ gives the shape of a conjugate pairing of Majorana type, but the single-field equation $\tilde\nabla_\Phi\tilde{Ξ}=2\pi\nu_m\tilde{Ξ}^{\flat}$ has spacelike plane waves and is not a physical mass (the companion *Antilinear Structure and the Two Kinds of Mass*). A physical Majorana mass must be carried by an antilinear conjugation that exchanges the two values, which in this article's language is the coefficient bar; whether a given fermion — the neutrino in particular — uses it is the companion's question.

4. **Where does the Higgs field enter?** The selection rule identifies the quantum numbers a compensating scalar must carry, and the companion *The Higgs Mechanism in Biquaternionic Form* carries out the abelian mechanism: the central scalar, its circle of minima, and the connection mass from the scalar kinetic term. The Yukawa coupling of that scalar to the two parts — the step that would give the fermion its mass — is not constructed there, and is the open end of this question.

5. **Anomalies.** The companion *Anomalies and Anomaly Cancellation: Four Conditions Become None* computes the axial density from the chirality operator and states the cancellation as a condition on the spectrum, and it shows that the framework's own structure passes the test identically because it is vector-like. What remains open is the conditional: if a non-central chiral symmetry group is ever supplied (question 1), whether the algebra's representation theory would make any of the cancellation conditions automatic.

6. **The two decompositions.** The value decomposition and the sector decomposition are genuinely different splits of one algebra, and each witnesses the other's independence. The group acting on the elements and the algebra's own structure are both built from $\mathbb{B}$: is there a deeper relation, or are they independent structures that happen to coexist in one algebra?

7. **Which value is left.** The coefficient bar exchanges the two values, and it commutes with the axial rotation, so the two names enter the algebra symmetrically; the naming of $L$ as the minus value is the corpus's convention. Whether a physical process fixes the naming independently of that convention is not decided here.

8. **Empirical contact.** Does any of the chiral structure above yield a prediction distinguishing the framework from standard chiral connection theory? As always, this is the central unresolved question.

## The Legacy Pauli Gamma Formulation

The Pauli and gamma formulation is legacy: the reasons are explained in the article *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*. The generators carry no frame label: $\gamma_{\imath}$ is one set of matrices, $\gamma_0^2=I_4$ and $\gamma_{\imath}^2=-I_4$. The frame belongs to the coordinate, not to the array.

The gammas are a frame of $\mathrm{Cl}_{1,3}(\mathbb{C})\cong M_4(\mathbb{C})$, not a different algebra. In basis operator notation,

$$
\gamma_0=iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x},\qquad
\gamma_1=iL_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y},
$$

The same in the axis-free display:

$$
\gamma_0=iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_x},\qquad
\gamma_1=iL_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y},
$$

$$
\gamma_2=iL_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y},\qquad
\gamma_3=iL_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y},\qquad
\gamma_5=-iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z}=\xi .
$$

In the axis-free display:

$$
\gamma_2=iL_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_y},\qquad
\gamma_3=iL_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_y},\qquad
\gamma_5=-iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z}=\xi .
$$

A single basis operator $L_aR_b$ is a pure tensor of $\mathbb{B}\otimes\mathbb{B}_{\mathrm{opp}}$, of tensor rank one; as an operator on $\mathcal{S}_{\mathrm{rep}}$ its rank is four whenever $a$ and $b$ are invertible, so the two ranks must not be confused. The pure basis operators form the seven-dimensional cone of rank at most one, and a general element is a sum of at most four of them. Two basis operators multiply by $L_aR_b\,L_cR_d=L_{ac}R_{db}$, the right factors in reverse order, and the products of the four frame basis operators $\gamma_0,\dots,\gamma_3$ give the usual sixteen-element Clifford basis. Every sign among them comes from $i^2=-1$ together with $\vec e_{\imath}^2=-e_t$: for instance $\gamma_0\gamma_1=i^2L_{\mathrm{pau},e_t\vec e_x}R_{\mathrm{pau},\vec e_y\vec e_x}=-L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y\vec e_x}$, and the same four steps give $\gamma_0\gamma_1\gamma_2\gamma_3=-i\xi$, that is $\gamma_5=i\gamma_0\gamma_1\gamma_2\gamma_3$.

$\gamma_5$ is the reference-frame representative of the chirality operator. The abstract central grading $\xi_{\mathrm{ad}}=i\tilde{Ζ}_{\mathrm{ad}}$ — the difference of the two central idempotents of the complexified algebra, with $\xi_{\mathrm{ad}}^2=e_t$ — is a different object; on the Dirac module it is represented by the frame basis operator $\gamma_5=\xi$. The distinction is the one between the abstract central sign and its representative.

The basis operator dictionary is complex-linear; over $\mathbb{R}$ the products span $\mathrm{Cl}_{1,3}(\mathbb{R})\cong M_2(\mathbb{H})$ and the basis operators span $\mathrm{Cl}_{3,1}(\mathbb{R})\cong M_4(\mathbb{R})$.

**The identities the bodies cite.** In the $\gamma$ reading, with $\varepsilon_{\mathrm{sgn}}=(1,-1,-1,-1)$ the sign vector of the basis operators,
$$
\{\gamma_{\imath},\gamma_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}I_4,\qquad
(\gamma_{\imath})^2=-I_4,\qquad
\gamma_5^2=I_4,\qquad
\{\gamma_{\imath},\gamma_5\}=0,
$$
$$
[\gamma_{\imath},\gamma_{\jmath}]=2\gamma_{\imath}\gamma_{\jmath}\quad(\imath\ne\jmath),\qquad
[\gamma_a,S_{cd}]=\varepsilon_a\delta_{ac}\gamma_d-\varepsilon_a\delta_{ad}\gamma_c,\qquad
S_{cd}=\tfrac14[\gamma_c,\gamma_d],
$$
$$
\mathrm{tr}(\gamma_{\imath}\gamma_{\jmath})=4\varepsilon_{\imath}\delta_{\imath\jmath},\qquad
\mathrm{tr}(\gamma_5\gamma_{\imath}\gamma_{\jmath}\gamma_\rho\gamma_\sigma)=-4i\,\epsilon_{\imath\jmath\rho\sigma},
$$
$$
\mathrm{tr}(\gamma_{\imath}\gamma_{\jmath}\gamma_\rho\gamma_\sigma)
=4\bigl(\varepsilon_{\imath}\delta_{\imath\jmath}\varepsilon_\rho\delta_{\rho\sigma}
-\varepsilon_{\imath}\delta_{\imath\rho}\varepsilon_{\jmath}\delta_{\jmath\sigma}
+\varepsilon_{\imath}\delta_{\imath\sigma}\varepsilon_{\jmath}\delta_{\jmath\rho}\bigr).
$$
The contraction sums follow from the squares. No index is raised: the summed index carries the weight $\varepsilon_{\imath}$, so that $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_{\imath}=4I_4$, $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\alpha\gamma_{\imath}=-2\gamma_\alpha$, $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\alpha\gamma_\beta\gamma_{\imath}=4\varepsilon_\alpha\delta_{\alpha\beta}I_4$ and $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\gamma\gamma_\beta\gamma_\alpha\gamma_{\imath}=2\gamma_\gamma\gamma_\beta\gamma_\alpha$.

## Summary

A chiral fermion is one whose two parts carry inequivalent symmetry representations. In the biquaternion framework the two parts are read from one operator and named by one subscript. Operator chirality is the side on which an operator multiplies, and the state is an element of $\mathbb{B}$; the subscript takes the values $L$ and $R$, $L$ being the minus value and $R$ the plus one; and the operator is the frame's chirality operator $\xi=-iR_{\mathrm{axf},\vec e_z}$, a pure right multiplier acting $\xi Q=-iQ\vec e_z$ and carrying $Q_L$ to $-Q_L$ and $Q_R$ to $+Q_R$. Every element is one part of each value and only zero is both; a product takes the letter of its right factor, and a left multiplication keeps the letter; the value is Lorentz invariant with or without a mass, because $\xi$ commutes with the six Lorentz basis operators; the coefficient bar exchanges the two values, and the Hermitian conjugation preserves neither of them.

The Dirac mass bilinear pairs one part of each value, because the timelike frame basis operator it carries anticommutes with $\xi$; it changes sign under $\tilde{Ξ}\mapsto\xi\tilde{Ξ}$ and vanishes on an element of one value. The phases enter it as a product, so the mass term is invariant under the central phase and, under the axial rotation, only for $\theta_{\mathrm{axr}}\in\pi\mathbb{Z}$: it conserves the vector $\mathrm{U}(1)$ and breaks the axial one.

A chiral abelian local symmetry with independent charges is consistent. The charge element $b=\tfrac{ϙ_L+ϙ_R}{2}e_t-\tfrac{i}{2}(ϙ_R-ϙ_L)\vec e_z$ multiplies the two parts by the two charges; the action $Q\mapsto Qe^{i\theta_{\mathrm{cph}}}$ and the covariant derivative $D_{\imath} Q=\partial  Q/\partial R_{\imath}+\frac{2\pi i}{h}A_{\imath} Qb$ satisfy $(D_{\imath} Q)'=D_{\imath}\,Q\,e^{i\theta_{\mathrm{cph}}}$ for arbitrary charges, with curvature $[D_{\imath},D_{\jmath}]Q=\frac{2\pi i}{h}F_{\imath\jmath}Qb$. The element $b$ is central only when $ϙ_L=ϙ_R$, and then the action coincides with the parent's left multiplication. That is also the condition for the mass bilinear to be invariant, and the two occurrences of it — one for the mass, one for the side of the connection — are one statement seen twice.

The framework's own abelian symmetry group is the $*$-unitary part of the centre, and a central element multiplies the two parts alike. The canonically available abelian sector is therefore **vector-like** and cannot be chiral; a chiral symmetry group needs a right multiplication by an element off the centre. The axial rotation $e^{\theta_{\mathrm{axr}}\vec e_z}$ is such an element, but it is not central, and the centre can act axially only with the charges locked in the ratio $ϙ_R=-ϙ_L$.

Two gaps are left visible. Without a non-central structure the framework has no chiral symmetry group. And the algebra's $\flat$ supplies the shape of a conjugate pairing, but its single-field equation is spacelike and not a physical mass; whether a given fermion uses the bar is open. The chiral structure itself — the two values, the oddness of the mass, the selection rule — is established and exact.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t=1,\ \vec e_x,\ \vec e_y,\ \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$, $\vec e_x\vec e_y=\vec e_z$ |
| $i$ | Scalar imaginary, $i^2=-1$ |
| $\mathbb{B}_{\Psi},\ \mathbb{B}_{\Phi}$ | Informational (Hermitian) and material (anti-Hermitian) sectors |
| $\mathbb{B}_{C}=\mathrm{span}_{\mathbb{R}}\{e_t,ie_t\}$ | The centre of the algebra; its $*$-unitary part is the abelian symmetry group |
| $\tilde{Ξ},\ Q$ | The state, an element of $\mathbb{B}$, and a general element |
| $Q_L,\ Q_R$; $\tilde{Ξ}_{L},\ \tilde{Ξ}_{R}$ | The two components of the pair; $L$ is the minus value; $(QR)$ takes the letter of $R$, and a left multiplication keeps the letter |
| $\xi=-iR_{\mathrm{axf},\vec e_z}$ | One basis operator that carries the split, a pure right multiplier, $\xi Q=-iQ\vec e_z$, $\xi^2=I$, trace $0$; a **pure right multiplier**, so Lorentz invariant; not central |
| $\bar Q$ | Coefficient conjugation; exchanges the two values |
| $\tilde{Ξ}^{\dagger}iR_{\mathrm{axf},\vec e_x}\tilde{Ξ}$ | Dirac mass bilinear; pairs one part of each value; odd in the value |
| $\natural$ | Quaternion conjugation; the conjugation that separates the two lines of the pair |
| $\tilde\nabla_\Phi,\ (\tilde\nabla_\Phi)^{\natural}$ | The biquaternionic gradient and its quaternion conjugate, read on the material chart |
| $ϙ_L,\ ϙ_R$ | The two charges (parameters) |
| $b=\tfrac{ϙ_L+ϙ_R}{2}e_t-\tfrac{i}{2}(ϙ_R-ϙ_L)\vec e_z$ | Charge element; central if and only if $ϙ_L=ϙ_R$ |
| $Q\mapsto Qe^{i\theta_{\mathrm{cph}}}$ | Chiral local transformation, a right multiplication |
| $D_{\imath} Q=\partial  Q/\partial R_{\imath}+\frac{2\pi i}{h}A_{\imath} Qb$ | Chiral covariant derivative |
| $A_{\imath}\mapsto A_{\imath}-\partial\Gamma/\partial R_{\imath}$ | Transformation of the abelian connection |
| $F_{\imath\jmath}=\partial A_{\jmath}/\partial R_{\imath}-\partial A_{\imath}/\partial R_{\jmath}$ | Abelian curvature |
| $[D_{\imath},D_{\jmath}]Q=\frac{2\pi i}{h}F_{\imath\jmath}Qb$ | Chiral curvature identity |
| $e^{\theta_{\mathrm{axr}}\vec e_z}$ | Axial rotation; $L\mapsto e^{-i\theta_{\mathrm{axr}}}$, $R\mapsto e^{+i\theta_{\mathrm{axr}}}$ |
| $\tilde{Ξ}^{\flat}=-\tilde{Ξ}^*$ | Anti-Hermitian conjugation; the algebra's real structure, which preserves $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ and mixes the two values |
| $iR_{\mathrm{axf},\vec e_x}$ | Timelike frame basis operator; anticommutes with $\xi$, so it carries each value into the other |
## Further Reading

- [The AXF Matrices: Axis-Free, Integer Entries](the-axf-matrices-axis-free-integer-entries.html#why-the-pauli-and-the-gamma-displays-are-refused), for the reasons the AXF matrices replace the Pauli and gamma matrices.
- Roger Penrose and Wolfgang Rindler, *Spinors and Space-Time*, Vol. 1 (Cambridge, 1984), for the two-component spinor calculus, the Weyl spinors, and the chiral decomposition of the Dirac field.
- Steven Weinberg, *The Quantum Theory of Fields*, Vol. 1 (Cambridge, 1995), for the construction of the Dirac spinor from two Weyl spinors, the chiral gauge interactions, and the Standard Model's need for a Higgs field to give mass to chiral fermions.
- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the $V-A$ structure, the mass selection rule, and the electroweak chiral assignments.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the Clifford-algebra construction of spinors from idempotents and the chirality operator.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the rotor formulation of the Lorentz group and the relation between spinors and four-vectors.
- Walter Greiner and Berndt Müller, *Gauge Theory of Weak Interactions* (Springer, 2000), for the chiral structure of the electroweak theory and the generation of fermion masses.
- D. J. Cirilo-Lombardo, "Algebraic structures, physics and geometry from a Unified Field Theoretical framework," arXiv:1411.5493v3 [hep-th] (2015), for the external interpretation recorded in *An External Reading of the Majorana Condition and the Spacetime Signs*: Majorana's 1937 transformation applied to a structural group, the verified real-symmetric result, the assertion that a Majorana representation is tied to the signs, and the non-Hermitian operators of the source's separate $(2{+}2)$ sector. Cited for the independent instance of the sign-dependent classification, with the source's printed slips noted and its programme not endorsed.
- Companion articles: [The Spinor Module in Biquaternionic Form and Its Lorentz Action](the-spinor-module-in-biquaternionic-form-and-its-lorentz-action.html); [The Dirac Equation in Biquaternionic Form](../articles_internal/archives/Relativistic%20Quantum%20Theory/the-dirac-equation-in-biquaternionic-form.html); [The Minimal Coupling in Biquaternionic Form](the-minimal-coupling-in-biquaternionic-form.html); [Anomalies and Anomaly Cancellation: Four Conditions Become None](anomalies-and-anomaly-cancellation.html); [Exercise: Chirality and the Weyl Spinors](the-spinor-module-in-biquaternionic-form-and-its-lorentz-action.html); [Exercise: Plane-Wave Solutions of the Biquaternion Dirac Equation](../articles_internal/archives/Relativistic%20Quantum%20Theory/exercise-plane-wave-solutions-of-the-biquaternion-dirac-equation.html); [The Electron in Biquaternionic Form](what-the-biquaternion-algebra-cannot-do-a-catalogue-of-algebraic-obstructions.html); [The Lorentz Group in Biquaternionic Form: Structure and Representations](the-lorentz-group-in-biquaternionic-form-structure-and-representations.html); [Four-Vectors and the Interval](four-vectors-and-the-interval.html); [States, Observables and the Born Weight](states-observables-and-the-born-weight.html); [Antilinear Structure and the Two Kinds of Mass in Biquaternionic Form](../articles_internal/archives/Relativistic%20Quantum%20Theory/antilinear-structure-and-the-two-kinds-of-mass-in-biquaternionic-form.html); [The Neutrino and Majorana Fermions in Biquaternionic Form](the-neutrino-and-majorana-fermions-in-biquaternionic-form.html); [The Higgs Mechanism in Biquaternionic Form](the-higgs-mechanism-in-biquaternionic-form.html); [The Biquaternion Basis of a Unified-Field Fibre Bundle](the-biquaternion-basis-of-a-unified-field-fibre-bundle.html).
