# __Special Element and Peirce Conventions (simplified)__

----> <a href="../articles_physics/special-element-and-peirce-conventions.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The central map is one $\mathbb{C}$-linear map — multiplication by the scalar imaginary $i$ — whose restrictions to the remarkable subspaces are read under four names, and the special glyphs ($\tilde{Ζ}$ for a root, $\tilde Q_{\mathrm{id}}$ for an idempotent, $\tilde Q_{\mathrm{nil}}$ or $\tilde q_{\mathrm{nil}}$ for a nilpotent, plus the chirality operator, spin and the two spinors) are notational: each records what the element is known to be at the point of use, not a different kind of object from a generic $\tilde Q$. Potency is a lowercase class tag written as an optional subscript on the generic element, never a separate element glyph.

No contravariant index appears in this article or anywhere in the series; the one metric is the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$, which raises nothing.

**Scope, and the reading that is not fixed here.** This file fixes glyphs, case and indices. The passage from one declared direction to the oriented orthonormal basis and the basis of the two projectors is stated once in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html), and this file legislates nothing about it.

## The Load-Bearing Ideas

### 1. One central generator, four names

The scalar imaginary $i$ is central, so multiplication by it is one $\mathbb{C}$-linear map of the algebra. The generator satisfies $(ie_t)^{2}=-e_t$, so its powers close on four values, and the group $\exp(i\theta_{\mathrm{cen}})e_t$ of the centre (with $\theta_{\mathrm{cen}}$ the central phase, the argument of a unit complex number, hence real) interpolates between them.

| Subspace | Action of $i\,\cdot$ | The name |
|---|---|---|
| $\mathbb{B}_{C}$, the complex time sector | Itself | The global phase |
| $\mathbb{B}_{V}$, the complex space sector | Itself | The duality rotation |
| $\mathbb{B}_{H}$ and $\mathbb{B}_{iH}$ | Each other | The Wick rotation |
| $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$ | Each other | The material–informational exchange |

The rule tying the names is about the *generator*, not the subspaces: the map is central, so it acts the same way in every subspace and acts through the centre, never through the quaternion directions; a non-central generator would give one rotation per carrier. It is a rotation, not a projection, a collapse or a measurement — a loss of information is a non-invertible map and belongs to the operator articles. Two things must not be confused with it: the coordinate continuation $r'_t\mapsto-i\tau$ is a relabelling of one coordinate, and although it shares the generator and the temporal sign flip with the sector exchange it is not the same map; and the phase gate of the gate articles is a rotation about $\vec e_z$, a non-central generator, which is never the central rotation.

### 2. Element Potencies: the class tags, the exact tags and the optional subscript

**Potency is a tag on the generic element, not a separate element.** The generic element is the Q family, and a potency is a lowercase subscript on that glyph, written only when the class is relevant. Potency is nothing else: the coefficient $\alpha$ and the **rescaling scalar** $\alpha^{-1}$ are defined only on the two scaled classes, not the potency. The four are the four class potencies.

Four classes partition $\mathbb{B}$:

| tag | class | definition | equivalent condition |
|---|---|---|---|
| $\mathrm{apo}$ | apotent | no non-zero scalar multiple is a nilpotent, an idempotent or a unipotent | $N\neq0$, $B^2\neq0$ |
| $\mathrm{nil}$ | nilpotent | $\tilde Q^2=0$ | $N=0$, $B^2=0$ |
| $\mathrm{sid}$ | scaled idempotent | $\tilde Q=\alpha p$, $\alpha\in\mathbb{C}^\times$, $p^2=p$, $p\notin\{0,e_t\}$ | $N=0$, $B^2\neq0$ |
| $\mathrm{sun}$ | scaled unipotent | $\tilde Q=\alpha u$, $\alpha\in\mathbb{C}^\times$, $(u-e_t)^2=0$ | $N\neq0$, $B^2=0$ |

The tags $\mathrm{id}$ and $\mathrm{uni}$ are the **exact potencies**, the shapes at $\alpha=1$ inside the two scaled classes: $\tilde Q^2=\tilde Q$ with $\tilde Q\notin\{0,e_t\}$ for $\mathrm{id}$, and $(\tilde Q-e_t)^2=0$ for $\mathrm{uni}$. Thus $0$ is class $\mathrm{nil}$, not $\mathrm{id}$; $e_t$ is class $\mathrm{sun}$ and may be tagged $\mathrm{uni}$; there is no scaled-nilpotent tag. The tags are written as optional subscripts on the generic element, $\tilde Q_{\mathrm{apo}}$, $\tilde Q_{\mathrm{nil}}$, $\tilde Q_{\mathrm{sid}}$, $\tilde Q_{\mathrm{sun}}$, $\tilde Q_{\mathrm{id}}$, $\tilde Q_{\mathrm{uni}}$, in the order **sector, potency, sign, index**, and never on a coordinate.

An idempotent satisfies $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$; one fixed by the star, $\tilde Q_{\mathrm{id}}^{*}=\tilde Q_{\mathrm{id}}$, is a Hermitian idempotent, and the rank-one Hermitian idempotents of $\mathbb{B}_{\Psi}$ are the pure states of the informational sector. A non-zero idempotent generates the minimal left ideal $\mathbb{B}\tilde Q_{\mathrm{id}}$, the state module.

A nilpotent satisfies $\tilde q_{\mathrm{nil}}^{2}=0$. The square is read in a named product — the algebra product unless the statement names another — so the class is relative to the product. A nilpotent is never a Hermitian idempotent (a Hermitian nilpotent being zero) and never a state; it is the idempotent's partner in a minimal left ideal, $\mathbb{B}\vec\Pi_{\mathrm{nil},-+}=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$.

**The glyph $\Pi$ is the Peirce-basis glyph and nothing else.** In the sign pair its idempotent units are $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ and its mixed units are $\vec\Pi_{\mathrm{nil},+-}$ and $\vec\Pi_{\mathrm{nil},-+}$ where pure; a general family writes $\Pi_{n,ab}$ with family and member labels. A bare $\Pi$ is forbidden, and no arbitrary idempotent or nilpotent, pure state, measurement member or operator projection uses the glyph.

The case rule splits the free elements and the basis, and the tilde is the mark of the quaternion and biquaternion layers only: $\tilde Q_{\mathrm{id}}$, $\tilde Q_{\mathrm{nil}}$ in $\mathbb{B}$ and $\mathbb{B}_{\mathrm{spl}}$; $\tilde q_{\mathrm{id}}$, $\tilde q_{\mathrm{nil}}$ in $\mathbb{H}$ and $\mathbb{H}_{\mathrm{spl}}$; plain $Q_{\mathrm{id}}$, $Q_{\mathrm{nil}}$ in $\mathbb{C}$ and the dual numbers; and the plain capital with the idempotent corners present, $\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}$, in the split-complex and reduced-biquaternion layers; the complex and dual layers write no sign-pair basis. A pure member carries the arrow and no tilde, so the pure nilpotent is $\vec Q_{\mathrm{nil}}$ or $\vec q_{\mathrm{nil}}$; an idempotent has no pure form, and no arrowed idempotent exists. The subscript reads sector, potency, sign, index, so $\tilde\Pi_{\mathrm{id},++}$ is a sign-pair member and a general-family corner is $\Pi_{n,ab}$; a complete pair satisfies $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$.

The standard pair of nilpotents is the Peirce pair exchanged by the star, and it is pure, hence arrowed:

$$
\vec\Pi_{\mathrm{nil},+-}=\tfrac12\left(i\vec e_x-\vec e_y\right),\qquad \vec\Pi_{\mathrm{nil},-+}=\tfrac12\left(i\vec e_x+\vec e_y\right),
$$

**The pair at a state's axis, and the frame phase.** The two are the pair at the axis $\vec u_{\mathrm r}$ printed by *The Particular Spatial Direction*, $\tfrac12(\pm\vec u_{\mathrm r1}+i\vec u_{\mathrm r2})$, written in the frame representative: the corners are the same, with $\vec\Pi_{\mathrm{nil},+-}$ here $= +i$ times that file's $\vec\Pi_{\mathrm{nil},+-}$ and $\vec\Pi_{\mathrm{nil},-+}$ here $= -i$ times that file's $\vec\Pi_{\mathrm{nil},-+}$, and the two frame phases are opposite, so the products $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, the star exchange and the four identity displays are the same in both. A file that quotes both names the one it uses, and no result is carried across without the exchange.

written $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ and never with a tilde; the tilde is kept for a general nilpotent, which may carry a scalar part. This is the truncated ladder of the vacuum and Fock articles, those articles keeping the ladder letters for the abstract operators.

### 3. The root convention

A root of $1$ is an element $\tilde{Ζ}$ with $\tilde{Ζ}^{2}=1$; more generally a root of a central value $Q_t$ has $\tilde{Ζ}^{2}=Q_te_t$. The series uses the roots of $1$; the roots of a general element, and of the values $-1,0,+1$, belong to the mathematical corpus. The square is read in a named product, so the class is again relative to the product. The case rule splits the glyph: $\tilde{Ζ}$ (upper-case tilde) in the biquaternion and split-biquaternion layers, $\tilde\zeta$ (lower-case tilde) in the quaternion and split-quaternion ones, and the plain capital $Ζ$ in the complex, split-complex, dual and reduced-biquaternion layers, no tilde being written where there is no quaternionic factor. Coordinates carry the root's letter: in $\mathbb{B}$, $\tilde{Ζ}=Ζ_te_t+Ζ_x\vec e_x+Ζ_y\vec e_y+Ζ_z\vec e_z$ with $Ζ_{\imath}=\zeta_{\imath}+i\zeta'_{\imath}$ and vector part $\vec{Ζ}=\vec\zeta+i\vec\zeta'$.

### 4. Chirality: the operator's side, the spinor's value

The word has two subjects and they are not rivals. Operator chirality is the *side* on which an operator multiplies — the left slot for a pure left multiplier $\,L_{\tilde Q}$, the right slot for a pure right multiplier $\,R_{\tilde P,\Phi}$, both slots for a basis operator with both multipliers occupied. It is read from the basis operator and from nothing else: no root, idempotent, ideal, spinor or Clifford relation enters it. Spinor chirality is the *value*: which eigenspace of the chirality operator an element occupies, left- or right-handed. A field's spinor chirality is read with the operator chirality of the operator that splits it — the side says how it acts, the value says which half the field lives in — and a value needs a declared axis $\vec u$, because the eigenspaces are the ideals of that $\vec u$, while a side needs none.

One basis operator realises the split: for any scalar-free $u$ with $u^{2}=-e_t$, the pure right multiplier $-iR_u$ acting by $\tilde Q\mapsto-i\tilde Qu$ squares to the identity, has zero scalar part, and its two eigenspaces are of equal size — so it is an example of the right slot, and an example is never the definition of the label. Choose another $u$ and the basis operator changes while every label stays where it was. The glyph $\mathsf{V}_{\mathrm{vol}}=-iR_{\vec e_z}$ names one such operator for the third direction, and $\mathsf{V}_{\mathrm{vol}}$ prints the same operator inside one display, that index belonging to that display and no other. On an element, whose spectrum is $+1,+1,-1,-1$, the subscript takes the values $L$ and $R$: $\tilde Q_L$ is the $-1$ part and $\tilde Q_R$ the $+1$ part, in the Dirac letters; a product takes the letter of its right factor, and left multiplication keeps the letter. The subscript is a function of the element and of the chosen basis operator, and the choice fixes *which* operator, not which value is called left.

What chirality is not: not the central form of the double (a sign of an adjoined layer), not a Peirce sign such as $R_{\mathrm{axf},i\vec e_z}=iR_{\mathrm{axf},\vec e_z}$ (a copy index of two ideals), and not the basis operator itself (an example of a side). The agreements between them are coincidences where the same element is used twice.

### 5. Spin and the two spinors

Spin is the intrinsic angular momentum of a particle. In the rest frame the one-particle states satisfy $\tilde S_{\Psi}^{2}=\frac{1}{4\pi^{2}}s(s+1)$ and $\tilde S_{\Psi,z}=\frac{1}{2\pi}s_z$ (with $h$ Planck's constant, $s$ an integer or half-integer, $s_z=-s,\dots,s$); relativistically $s$ labels the little-group $SU(2)$ representation, and for a massless particle the label is helicity. The algebra supplies the rotation action and the weights of its generator on a representation, but neither the rest-frame one-particle space nor the unit $\frac{1}{2\pi}$. Algebraically, on an irreducible unitary representation of the rotation algebra generated by $\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_{\imath}$, the operator $\rho(\vec u\cdot\vec S)$ is self-adjoint with $\vec u$-independent spectrum, so the carrier has one spin and not one per axis:

$$
s=2\pi\max\operatorname{spe}\bigl(\rho(\vec u\cdot\vec S)\bigr)\in\tfrac12\mathbb{Z}_{\ge0},
$$

a scalar label, equal to the dimension $2s+1$ of the representation space. A classical vector is a *spin vector* and the continuous $2+1$ parameter a *statistics parameter*; neither is a second definition.

Elementary spinor: an element of a complex two-dimensional space on which the left multiplications act irreducibly with weights $+\tfrac12$ and $-\tfrac12$, so that a rotation through $\theta_{\mathrm{cen}}$ about $\vec u$ multiplies it by $\exp\left(-2\pi i\theta_{\mathrm{cen}}\vec u\cdot\vec S\right)$. In $\mathbb{B}$ the carrier is a plane whose first closure is a minimal left ideal,

$$
S_+(\vec u)=\mathbb{B}\tilde\Pi_{\mathrm{id},++}(\vec u),\qquad \tilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12\left(e_t+ i\vec u\right),
,\qquad 
S_-(\vec u)=\mathbb{B}\tilde\Pi_{\mathrm{id},--}(\vec u),\qquad \tilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac12\left(e_t- i\vec u\right),
$$

of complex dimension two and spin $\tfrac12$, with the unit real vector $\vec u$ part of the datum; an element is $d_0\tilde\Pi_{\mathrm{id},++}(\vec u)+d_1\mathrm{spt}(\vec u)$ with $d_0,d_1\in\mathbb{C}$, so an elementary spinor is a pair of complex numbers in a chosen module.

Dirac spinor: an element $\tilde{Ξ}=\tilde{Ξ}_{L}+\tilde{Ξ}_{R}$ of $\mathbb{B}$, its two parts being the components in the decomposition $\mathbb{B}=S_+(\vec u)\oplus S_-(\vec u)$ for a declared unit imaginary direction $\vec u$. Every element of the algebra is a Dirac spinor and only zero has both parts zero, so the definition costs one declared axis and nothing else. The basis operator $-iR_{\vec u}$ is $-1$ on $S_+(\vec u)$ and $+1$ on $S_-(\vec u)$, so $\tilde{Ξ}_{L}\in S_+(\vec u)$ and $\tilde{Ξ}_{R}\in S_-(\vec u)$; exchanging the two letters is the substitution $\vec u\mapsto-\vec u$, since $\tilde\Pi_{\mathrm{id},++}(\vec u)=\tilde\Pi_{\mathrm{id},--}(-\vec u)$ — the pair is unordered and the definition orders it only to name the parts. A column is a writing, not a definition: two components is an elementary spinor in a chosen carrier, four is a Dirac spinor in a matrix model, one pair per part, and the count $4=2\times2$ multiplies the spin dimension by the number of parts, the two factors having different origins.

## Five-Sentence Summary

1. Multiplication by the central $i$ is one map whose restrictions carry four names — global phase on the centre, duality rotation on the complex space sector, Wick rotation between the quaternion and antiquaternion halves, material–informational exchange between the two sectors — and it is a rotation, not a projection, and not the non-central phase gate.
2. The potency tags $\mathrm{apo}$, $\mathrm{nil}$, $\mathrm{sid}$ and $\mathrm{sun}$ partition the algebra and are written as optional subscripts on the generic $Q$ family, with the exact tags $\mathrm{id}$ and $\mathrm{uni}$ inside the two scaled classes; idempotents generate minimal left ideals and, when Hermitian and rank-one in $\mathbb{B}_{\Psi}$, are the pure states, while nilpotents are never states and are their ideal partners, with the Peirce pair $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_x-\vec e_y)$ and $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_x+\vec e_y)$ arrowed and tilde-free; the glyph $\Pi$ is reserved for Peirce-basis units only.
3. Roots are elements with $\tilde{Ζ}^{2}=Q_te_t$, the series using the roots of $1$, and every special glyph is split by the case rule with the tilde marking only the quaternionic layers.
4. Chirality names the operator's side and the spinor's value, one basis operator such as $\mathsf{V}_{\mathrm{vol}}=-iR_{\vec e_z}$ being an example of a side rather than its definition, with $\tilde Q_L$ the $-1$ and $\tilde Q_R$ the $+1$ part of an element.
5. Spin is a scalar label $s\in\tfrac12\mathbb{Z}_{\ge0}$ fixed by the representation's spectrum, an elementary spinor is a two-complex-dimensional minimal left ideal $S_+(\vec u)=\mathbb{B}\tilde\Pi_{\mathrm{id},++}(\vec u),\quad S_-(\vec u)=\mathbb{B}\tilde\Pi_{\mathrm{id},--}(\vec u)$, and a Dirac spinor is an element of $\mathbb{B}$ split into an $L$ and an $R$ part for a declared axis.

## One-Sentence Version

One central generator read under four names, idempotents and nilpotents as the two ends of one Peirce structure with tilde-and-case glyphs, roots as square roots of a central value, chirality as an operator's side against a spinor's value, and spin as one scalar label per carrier — these are the special-element conventions, and each glyph promises only what it records.

## What This Simplification Omits

- The coordinate expansions of the idempotent and nilpotent glyphs, the subscript and numbering rules in full, the classification of idempotents, the polarisation identity and Peirce decomposition.
- The spin table and the mathematical-corpus cross-references, the Summary of Notation and the Further Reading.

Kept: the four names of the central map with its subspace table, the rotation-not-projection and phase-gate warnings, the idempotent and nilpotent definitions with the Hermitian-idempotent and pure-state facts, the case-rule table in prose, the standard arrowed nilpotent pair with its values, the root definitions and layer glyphs, both chiralities with $\mathsf{V}_{\mathrm{vol}}$ and the $L$/$R$ assignment, and the spin and spinor definitions with $S_\pm(\vec u)$, $\tilde\Pi_{\mathrm{id},++}(\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)$, and $4=2\times2$.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*
