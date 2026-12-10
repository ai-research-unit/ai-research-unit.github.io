# __The Chirality of a Rotor in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-chirality-of-a-rotor-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The chirality of a rotor is the side on which it multiplies.** A biquaternion has exactly three places in a product — left, right, both — and each is an operator built from the rotor alone. That is the whole of chirality. A rotation of space is the two-sided operator, the propagation of a free field is a left multiplication, and a right multiplication is the only thing that can tell the two sides apart. Nothing else in the algebra is a chirality, and this article says so with a list.

**Why the dimensions matter.** The three operations are not three names for one thing: the left multiplications form a four-dimensional subspace of the operator algebra, the right multiplications another, and they meet only in the centre. A rotor that is not a number has two distinct chiral incarnations.

**What the article does use.** The polar word, for one: the modulus, the phase, the Hermitian factor and the unit quaternion are elements of the algebra, each with a left action and a right action, and the word is a theorem about the element that goes into the slot. An element is not a side and a side is not an element; that distinction is the article, and the factors are kept, with their own two sides each.

**Scope and sources.** The mathematics is [Chirality Is a Side of the Rotor](../articles_maths/chirality-is-a-side-of-the-rotor.html), and nothing here is proved twice. The physical reading of the sides is [Biquaternion Physical Interpretation of Operator Chirality](biquaternion-physical-interpretation-of-operator-chirality.html), and the obstruction a left-acting gauge group meets is [Chiral Fermions in the Biquaternion Framework](chiral-fermions-in-the-biquaternion-framework.html).

## The Field, and the Three Actions of One Rotor

**The field is one element.** The free Dirac field is $\tilde\Xi\in\mathbb{B}$, unconstrained beyond its equation, four complex coefficients in the basis $e_t,\vec e_x,\vec e_y,\vec e_z$. It is not a column and not a matrix: the column is its coordinates once a basis is fixed, and a basis is a printing device.

**The rotor.** The Lorentz rotors are the unit elements, the group $\mathbb{B}^\times_1\cong SL(2,\mathbb{C})$ of [Biquaternion Rotations and Lorentz Transformations](../articles_maths/biquaternion-rotations-and-lorentz-transformations.html). Its compact part is $S^3=\mathrm{Spin}(3)$, the unit quaternions.

| Action | Definition | Slot | Where it appears in the physics |
|---|---|---|---|
| $L(\tilde\Lambda)$ | $\tilde X\mapsto\tilde\Lambda\tilde X$ | left | the rotor acting on a field, and the propagation of the free equation |
| $R(\tilde\Lambda)$ | $\tilde X\mapsto\tilde X\tilde\Lambda$ | right | the bearing of a frame datum |
| $\mathrm{Sd}_{\tilde\Lambda}$ | $\tilde X\mapsto\tilde\Lambda\tilde X\tilde\Lambda^{-1}$ | both | the rotation of space |

The third is the composite of the first two, $\mathrm{Sd}_{\tilde\Lambda}=L(\tilde\Lambda)R(\tilde\Lambda^{-1})$, because the slots commute. **Space takes the two-sided row and the field takes the left row**, and that difference is what the word *field* means here: an object one element multiplies on one side alone. A rotation must be two-sided because a relabelling must preserve the product of the algebra, and one-sided multiplication is multiplicative only for the identity.

**Left and right are different operators on every rotor.** $L(\tilde a)=R(\tilde a)$ holds exactly when $\tilde a$ is a central scalar, so for every rotor that is not a number the two sides are two genuinely distinct operators. The left multiplications form a complex four-dimensional subspace of the operator algebra, the right multiplications another, their sum is seven-dimensional and their intersection is the one complex dimension of the centre.

**The rotor is not one-sided.** Since a rotation of space is $\mathrm{Sd}$ and the field is acted on by $L$, the rotor multiplies the field on the left and the frame on both sides. Its chirality is which of the three operators is meant, and a rotor by itself has no chirality: the element enters a slot, and the slot is the chirality.

## The Polar Factors, and Where They Belong

**The word.** Every invertible element factors as $\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ by [The Complete Polar Decomposition of an $n$-Regular Biquaternion](../articles_maths/the-complete-polar-decomposition-of-an-n-regular-biquaternion.html): a modulus, a phase, a Hermitian positive factor of norm one, and a unit real quaternion.

**Each factor is an element, so each factor has two sides.** The modulus and the phase are central, so their left and right actions coincide and they sit in the intersection of the two subspaces of operators. The unit quaternion is the compact factor: it generates $S^3$, and the label $\tfrac12$ is a label of that group and of the states it acts on, so the rotor carries the spin. The Hermitian factor is what an indefinite form needs in order to be a form; it lies outside $S^3$, it is the datum of a frame, and it too has a left action and a right action.

**The correct sentence about them.** A factor is an element, an element supplies an operator when it is put into a slot, and the slot is the chirality. The polar word decomposes the element that goes into the slot, not the slot. So the factors are good objects and none of them is a chirality, and the two statements do not conflict.

**The pair $\rho,\bar\rho$.** The defining representation and its Hermitian dual agree exactly on the compact group and differ away from it by $\tilde\Lambda^{\dagger}\tilde\Lambda$; they are inequivalent over $\mathbb{C}$, and the equivalence that exists is antilinear and built from the star. That is a theorem about the pairings a mass needs, and it is a good theorem. It is not a statement about a side.

## What the Algebra Does Not Supply

**A chiral gauge action.** A left-acting group applies $L(g)$ to the field, and $L(g)$ has one slot only: it sees no side to distinguish. A group that saw one side and not the other would have to act on the right, and a right multiplication is not the action that propagates a field. The wall is a corollary of the commutation identity, not an accident of a particular group.

**A mass that distinguishes sides.** A term that distinguishes sides must contain a right multiplication. A central number has none, so a mass coefficient that is a number acts alike on the two sides of the equation, and the algebra's own side distinction is a right multiplication by a frame element.

## Verification

Frobenius residuals on the real eight-dimensional form of $\mathbb{B}$ with $\vec e_k\mapsto-i\sigma_k$.

| statement | quantity | value |
|---|---|---|
| the commutation identity | $\max\lVert L(a)R(b)-R(b)L(a)\rVert$, $300$ random pairs | $<10^{-14}$ |
| the left side has complex dimension four | $\dim_{\mathbb{C}}L(\mathbb{B})$ | $4$ |
| the right side has complex dimension four | $\dim_{\mathbb{C}}R(\mathbb{B})$ | $4$ |
| their sum and their intersection | $\dim(L+R)$, $\dim(L\cap R)$ | $7$, $1$ |
| the intersection is the centre | solutions of $L(a)=R(b)$ | $a=b=\lambda\in\mathbb{C}e_t$ |
| left and right differ on a rotor | $\min\lVert L(\tilde\Lambda)-R(\tilde\Lambda)\rVert$ over $200$ non-central unit rotors | $1.706>0$ |
| the two-sided operator is the composite | $\mathrm{Sd}_{\tilde\Lambda}$ against $L(\tilde\Lambda)R(\tilde\Lambda^{-1})$ | $<10^{-14}$ |
| a rotation is not one-sided | multipliers $a$ with $aXY=aXaY$ for all $X,Y$ | $a=e_t$ only |

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## Summary

The chirality of a rotor is the side on which it multiplies: the left for a field, the two-sided for space, the right for a frame datum. Left and right multiplications commute by associativity, they coincide only for a central scalar, and the left side, the right side and their sum have dimensions four, four and seven with the centre as intersection. The polar factors are used as what they are: elements, each with its own two sides, the word decomposing the element and never the slot.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}$ | the biquaternion algebra, $\mathbb{C}\otimes\mathbb{H}\cong M_2(\mathbb{C})$ |
| $\tilde\Xi$ | the Dirac field, one element of $\mathbb{B}$ |
| $L(\tilde a),\ R(\tilde b)$ | left and right multiplication |
| $\mathrm{Sd}_{\tilde\Lambda}$ | the two-sided action, the rotor's conjugation |
| $\tilde\Lambda$ | a rotor, an element of $\mathbb{B}^\times_1\cong SL(2,\mathbb{C})$ |
| $S^3=\mathrm{Spin}(3)$ | the compact part, the unit quaternions |
| $\varrho,\ e^{i\theta_{\mathrm{pha}}},\ \tilde U_{\mathrm b},\ \tilde u_{\mathrm r}$ | the four polar factors |
| $\rho,\ \bar\rho$ | the defining representation and its Hermitian dual |

## Further Reading

- [Chirality Is a Side of the Rotor](../articles_maths/chirality-is-a-side-of-the-rotor.html), for the three operations, their dimensions, and the approaches not used.
- [From the Spin Group to the Spin of a Single Rotor](../articles_maths/from-the-spin-group-to-the-spin-of-a-single-rotor.html), for why a rotation must be two-sided and a field cannot be.
- [Biquaternion Physical Interpretation of Operator Chirality](biquaternion-physical-interpretation-of-operator-chirality.html), for the sides read into a field equation.
- [Chiral Fermions in the Biquaternion Framework](chiral-fermions-in-the-biquaternion-framework.html), for the two-component notation, the chiral gauge wall and the charge element.
- [The Complete Polar Decomposition of an $n$-Regular Biquaternion](../articles_maths/the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the word and its four factors.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the rotor acting by multiplication on a side.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), for multiplication on one side as the action on a field.
