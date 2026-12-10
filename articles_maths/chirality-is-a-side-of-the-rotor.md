# __Chirality Is a Side of the Rotor__

## Introduction

**Chirality is the side on which the rotor multiplies, and it is nothing else.** The biquaternion algebra offers an element exactly three places in a product: on the left, on the right, or on both sides at once. Those three places are the whole of what the word names, and each of them is an operator built from the rotor and from nothing else. This article defines the three operations, states what they are, and records the dimensions that separate them.

**Why the dimensions matter.** The three operations are not three names for one thing. The left multiplications form a four-dimensional subspace of the operator algebra, the right multiplications another four-dimensional subspace, and the two meet only in the one dimension of the centre. A rotor that is not a number therefore has two distinct chiral incarnations, and the fourth case of the classification, *neither side*, is what the composite occupies.

**The one identity that carries the positive part.** Left and right multiplications commute,
$$[L(a),R(b)]=0\qquad\text{for all }a,b\in\mathbb{B},$$
because $a(Xb)=(aX)b$. It is associativity, and it is all that is needed: it makes $L$ and $R$ commuting operators, it makes the pair $(L,R)$ a pair of independent sides, and it makes the two-sided operator their product. Nothing about a basis, an idempotent or an eigenvalue enters it.

**Scope.** The word *chirality* is used in the operator sense of [Operator Chirality on the Biquaternion Algebra](operator-chirality-on-the-biquaternion-algebra.html): a membership in $L(\mathbb{B})$, in $R(\mathbb{B})$, in their intersection, or in neither. The four cases are the four cases of that classification and no fifth exists.

## The Three Operations of the Rotor

**The algebra.** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with unit $e_t$ and vector units $\vec e_x,\vec e_y,\vec e_z$ of square $-e_t$, so that $\mathbb{B}\cong M_2(\mathbb{C})$ and $\dim_{\mathbb{C}}\mathbb{B}=4$. For $\tilde b\in\mathbb{B}$, $R(\tilde b)$ is the right multiplication $\tilde X\mapsto\tilde X\tilde b$ and $L(\tilde a)$ the left multiplication $\tilde X\mapsto\tilde a\tilde X$.

**The rotor.** The Lorentz rotors are the unit elements, the group $\mathbb{B}^\times_1\cong SL(2,\mathbb{C})$ of [Biquaternion Rotations and Lorentz Transformations](biquaternion-rotations-and-lorentz-transformations.html); its compact part is $S^3=\mathrm{Spin}(3)$.

**The three operations.** For an invertible $\tilde\Lambda$:

| Operation | Definition | Slot | The chirality |
|---|---|---|---|
| $L(\tilde\Lambda)$ | $\tilde X\mapsto\tilde\Lambda\tilde X$ | left | the left side |
| $R(\tilde\Lambda)$ | $\tilde X\mapsto\tilde X\tilde\Lambda$ | right | the right side |
| $\mathrm{Sd}_{\tilde\Lambda}$ | $\tilde X\mapsto\tilde\Lambda\tilde X\tilde\Lambda^{-1}$ | both | no single side |

The third is the composite of the first two, $\mathrm{Sd}_{\tilde\Lambda}=L(\tilde\Lambda)\,R(\tilde\Lambda^{-1})$, because the slots commute; it is the conjugation that carries a vector to a vector and a scalar to a scalar, and it is the operator by which a rotation of space acts. **A rotor has exactly these three operator incarnations**, and its chirality is which one is meant.

**The dimensions, and they are four.** The left multiplications form a subspace of $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$ of complex dimension $4$, the right multiplications another of complex dimension $4$, their sum has dimension $7$, and their intersection has dimension $1$:

$$
\dim L(\mathbb{B})=4,
\qquad
\dim R(\mathbb{B})=4,
\qquad
\dim\bigl(L(\mathbb{B})+R(\mathbb{B})\bigr)=7,
\qquad
L(\mathbb{B})\cap R(\mathbb{B})=\mathbb{C}e_t .
$$

The intersection is the centre: the operators that are a left and a right multiplication at once are exactly those of a central scalar. That single element is the degenerate case of the classification and the only one.

**Left and right never coincide on a rotor.** For $\tilde a\in\mathbb{B}$,
$$L(\tilde a)=R(\tilde a)\iff \tilde a\in\mathbb{C}e_t,$$
since $L(\tilde a)=R(\tilde a)$ says $\tilde a\tilde X=\tilde X\tilde a$ for every $\tilde X$, which is centrality. So for every rotor that is not a central scalar the two sides give two different operators, and the difference is large: on random rotors of unit norm the gap $\lVert L(\tilde\Lambda)-R(\tilde\Lambda)\rVert$ is of order unity and never small. A rotor therefore has two genuinely distinct chiral incarnations, not one and its relabelling.

**Why space takes the two-sided one.** A rotation of space is a relabelling of the algebra, and a relabelling must preserve its product. One-sided multiplication does not: if $\Lambda(X)=aX$ were multiplicative, then $aXY=aXaY$ for all $X,Y$, and $Y=e_t$ gives $aX=aXa$, so $X=Xa$ for every $X$ and $a=e_t$. Two-sided multiplication does, by associativity. So a rotor acts on space by $\mathrm{Sd}$ and on a state by $L$, and **that difference is what a state is**: an object one element multiplies on one side alone, because it cannot be an algebra. The proposition is the one of [From the Spin Group to the Spin of a Single Rotor](from-the-spin-group-to-the-spin-of-a-single-rotor.html), and its proof is the line just given.

## The Polar Factors, and Where They Belong

**The word.** Every invertible element factors as $\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ by [The Complete Polar Decomposition of an $n$-Regular Biquaternion](the-complete-polar-decomposition-of-an-n-regular-biquaternion.html): a positive real modulus, a phase, a Hermitian positive factor of norm one, and a unit real quaternion. This is a theorem about elements, and it is useful exactly because each factor is itself an element and therefore has its own three operations.

**Each factor has both sides.** That is the point, and it is why the factors are good objects rather than suspects. $\varrho$ is a positive real number, so $L(\varrho)=R(\varrho)$ and it sits in the intersection $\mathbb{C}e_t$; the phase is central for the same reason. $\tilde u_{\mathrm r}$ is a unit real quaternion, and it has a left action $L(\tilde u_{\mathrm r})$ and a right action $R(\tilde u_{\mathrm r})$ that are different operators; it is the compact factor, it generates $S^3$, and the label $\tfrac12$ is a label of that group and of the states it acts on. $\tilde U_{\mathrm b}$ is the Hermitian factor: it is what an indefinite form needs in order to be a form, it lies outside $S^3$, it is the datum of a frame, and it too has both a left and a right action.

**The correct statement about them.** A factor is an element, an element supplies an operator when it is put into a slot, and the slot is the chirality. The polar word decomposes the *element*, which is the thing put into the slot; it does not decompose the *slot*. A factor therefore never is a chirality, and it never fails to be a legitimate object either. The two statements are different and the corpus keeps them apart: the factors are good, and the chirality is the side.

**The pair $\rho,\bar\rho$.** Two representations are often written for one rotor, $\rho(\tilde\Lambda)=\tilde\Lambda$ and $\bar\rho(\tilde\Lambda)=\tilde\Lambda^{-\dagger}$, the defining one and its Hermitian dual. They agree exactly on the compact group, differ away from it by $\tilde\Lambda^{\dagger}\tilde\Lambda$, and are inequivalent over $\mathbb{C}$: a linear intertwiner would force $\tilde\Lambda^{\dagger}\tilde\Lambda=e_t$, and the equivalence that exists is antilinear and made of the star. This is a theorem about one element at a time and about the pairings a mass needs, and it is a good theorem. It is not a statement about a side, and the two representations are not two chiralities.

## Consequences

**For a gauge group.** A left-acting group applies $L(g)$ to the state, and $L(g)$ has one slot only: there is no second side for it to distinguish. A chiral gauge action would need the group to act differently according to a side, and the left slot carries no side to act on. The wall is a corollary of the commutation identity and not an accident of a particular group; the physics is in [Chiral Fermions in the Biquaternion Framework](../articles_physics/chiral-fermions-in-the-biquaternion-framework.html).

**For the mass.** A term that distinguishes sides must contain a right multiplication; a central number has none, so a mass coefficient that is a number acts alike on the two sides of the equation. The algebra's own side distinction is a right multiplication.

**For the classification.** The four cases of [Operator Chirality on the Biquaternion Algebra](operator-chirality-on-the-biquaternion-algebra.html) — left only, right only, both, neither — are exhaustive for operators, and a rotor realises the first three. No fourth case is supplied by any decomposition.

## Verification

Frobenius residuals on the real eight-dimensional form of $\mathbb{B}$ with $\vec e_k\mapsto-i\sigma_k$.

| statement | quantity | value |
|---|---|---|
| the commutation identity | $\max\lVert L(a)R(b)-R(b)L(a)\rVert$, $300$ random pairs | $<10^{-14}$ |
| the left side has dimension four | $\dim_{\mathbb{C}}L(\mathbb{B})$ | $4$ |
| the right side has dimension four | $\dim_{\mathbb{C}}R(\mathbb{B})$ | $4$ |
| their sum and their intersection | $\dim(L+R)$, $\dim(L\cap R)$ | $7$, $1$ |
| the intersection is the centre | solutions of $L(a)=R(b)$ | $a=b=\lambda\in\mathbb{C}e_t$ |
| left and right differ on a rotor | $\min\lVert L(\tilde\Lambda)-R(\tilde\Lambda)\rVert$ over $200$ non-central unit rotors | $1.706>0$ |
| the two-sided operator is the composite | $\mathrm{Sd}_{\tilde\Lambda}$ against $L(\tilde\Lambda)R(\tilde\Lambda^{-1})$ | $<10^{-14}$ |
| a rotation is not one-sided | multipliers $a$ with $aXY=aXaY$ for all $X,Y$ | $a=e_t$ only |

## Summary

Chirality is the side on which the rotor multiplies: $L(\tilde\Lambda)$ on the left, $R(\tilde\Lambda)$ on the right, $\mathrm{Sd}_{\tilde\Lambda}=L(\tilde\Lambda)R(\tilde\Lambda^{-1})$ on both. The three are distinct operators, the left and right multiplications commute by associativity, and they coincide on a rotor only when the rotor is a central scalar. The polar factors are not set aside: they are elements, each with its own two sides, and the polar word decomposes the element that goes into the slot, never the slot itself.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}$ | the biquaternion algebra, $\mathbb{C}\otimes\mathbb{H}\cong M_2(\mathbb{C})$ |
| $L(\tilde a)$ | left multiplication $\tilde X\mapsto\tilde a\tilde X$ |
| $R(\tilde b)$ | right multiplication $\tilde X\mapsto\tilde X\tilde b$ |
| $\mathrm{Sd}_{\tilde\Lambda}$ | the two-sided action $\tilde X\mapsto\tilde\Lambda\tilde X\tilde\Lambda^{-1}$ |
| $\tilde\Lambda$ | a rotor, an element of $\mathbb{B}^\times_1\cong SL(2,\mathbb{C})$ |
| $S^3$ | the compact part, the unit quaternions |
| $\varrho,\ e^{i\theta_{\mathrm{pha}}},\ \tilde U_{\mathrm b},\ \tilde u_{\mathrm r}$ | the four polar factors |
| $\rho,\ \bar\rho$ | the defining representation and its Hermitian dual |
| $\lVert\cdot\rVert_{\mathrm F}$ | the Frobenius norm of an operator on the real algebra |

## Further Reading

- [Operator Chirality on the Biquaternion Algebra](operator-chirality-on-the-biquaternion-algebra.html), for the two slots, the four labels, and the dimensions.
- [From the Spin Group to the Spin of a Single Rotor](from-the-spin-group-to-the-spin-of-a-single-rotor.html), for the reason one-sided multiplication is not multiplicative and the two-sided action is forced on space.
- [The Complete Polar Decomposition of an $n$-Regular Biquaternion](the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the word and its four factors.
- [Biquaternion Rotations and Lorentz Transformations](biquaternion-rotations-and-lorentz-transformations.html), for the rotor as the unit element and the compact part.
- [Biquaternion Physical Interpretation of Operator Chirality](../articles_physics/biquaternion-physical-interpretation-of-operator-chirality.html), for the sides read into a field equation.
- [Chiral Fermions in the Biquaternion Framework](../articles_physics/chiral-fermions-in-the-biquaternion-framework.html), for the two-component notation, the commutation identity as the obstruction to a chiral gauge action, and the charge element.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), for multiplication on one side as the action on a field.
