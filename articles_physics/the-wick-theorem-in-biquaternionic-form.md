# __The Wick Theorem in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-wick-theorem-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The **Wick theorem** is the identity that reduces the vacuum expectation value of a time-ordered product of fields to a sum over products of two-point functions. It is the reason Feynman diagrams exist: the Dyson series of the S-matrix can be contracted term by term into propagators joined at vertices, and the perturbation series of a field theory becomes a sum over graphs. The theorem is standard, and this article does not re-derive it for fields. It asks instead what the biquaternion algebra $\mathbb{B}$ contributes to it.

The contributions are three, and they are of different kinds.

- **Established, and recomputed below.** For a **single fermionic mode** the Wick theorem is not an approximation or a statement about vacuum expectation values in a large space; it is an **exact operator identity** in a four-real-dimensional subalgebra of $\mathbb{B}$, and it can be proved by exhibiting both sides. Since the mode operators satisfy $\vec\Pi_{\mathrm{nil},+-}^2 = 0$ and $(\vec\Pi_{\mathrm{nil},-+})^2 = 0$, every product of more than two mode operators reduces to a word of at most two, and the four-point and six-point contractions reduce to products of the two-point contraction $\langle\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\rangle_t = 1$ with the fermionic signs. The identity
$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+} = \,:\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}: \,+\, \langle \vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\rangle_t\,e_t,
\qquad
:\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}: \,=\, -\tfrac12\bigl(e_t-i\vec u_{\mathrm r}\bigr),
$$
holds as an identity in $\mathbb{B}$, not merely in expectation.
- **Established (algebra).** The operators $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ generate a **real form** of $\mathbb{B}$: a four-real-dimensional subalgebra isomorphic to $\mathrm{Cl}_{1,1}\cong M_2(\mathbb{R})$, with basis $\{e_t, i\vec u_{\mathrm r1}, \vec u_{\mathrm r2}, i\vec u_{\mathrm r}\}$, whose complexification is all of $\mathbb{B}$. The fermionic contraction is thus a statement inside a genuine subalgebra, and the fermionic sign is the algebra's own. The fermion-parity operator $(-1)^F = i\vec u_{\mathrm r}$ is an element of it, and it is what implements the sign on exchanging two mode operators.
- **Standard, and transcribed.** For a field the theorem is the standard one: the time-ordered product of fields equals the normal-ordered product plus all contractions, with a minus sign for every exchange of two fermionic operators, and the contractions are the Feynman propagators of *The Feynman Propagator in Biquaternionic Form*. The algebra does not supply that theorem; it supplies the notation, the sign, and the one-mode truncation. The **gap**, inherited from the Fock article, is that the field's Fock space is a module over $\mathbb{B}$ and the fermion-parity operator is not an element of $\mathbb{B}$ for more than one mode.

**The theorem is general; the contraction is the rung's two-point function.** The identity holds for any field, and what the rung supplies is what the contraction *is*: a number in the scalar column, a matrix of propagators in the internal space at the Dirac, Proca and matrix rungs. **The exact one-mode identity below is the algebra's own and is written for the scalar and single-fermion-mode columns**; a reader who carries it to a rung with an index should read every contraction as that rung's two-point function and keep the index, and the fermionic sign as the grading's and not the mode's.

The article proceeds as follows. The next section states the standard theorem and its fermionic sign. A section defines normal ordering and contraction. A section exhibits the one-mode subalgebra and computes its products. A section proves and verifies the one-mode Wick identity, with a table of all low-order contractions. Sections then identify the contraction with the propagator and the sign with the grading, and state the field case and its gap. A section separates what is established from what is interpretation, and the article closes with open questions.

## The Wick Theorem in the Standard Theory

Let $\xi_{\mathrm{fop},i} = \xi_{\mathrm{fop}}(x_i)$ be free fields, bosonic or fermionic, and let $T$ denote time ordering. The **Wick theorem** states that
$$
T\big\{\xi_{\mathrm{fop},1}\xi_{\mathrm{fop},2}\cdots\xi_{\mathrm{fop},n}\big\}
\;=\;
:\!\xi_{\mathrm{fop},1}\xi_{\mathrm{fop},2}\cdots\xi_{\mathrm{fop},n}\!:
\;+\;
\sum_{\text{single contractions}} :\!\cdots\!:
\;+\;
\sum_{\text{double contractions}} :\!\cdots\!:
\;+\;\cdots\;+\;
\sum_{\text{complete contractions}} .
$$
The terms are indexed by the number of **contractions**: a complete contraction of $n$ fields is a partition of the $n$ labels into $n/2$ unordered pairs, each pair replaced by its two-point function. Odd $n$ has no complete contraction, and the sum terminates at the largest even number. Taking the vacuum expectation value kills every normal-ordered term, since $:\!\cdots\!:$ is defined to have vanishing vacuum expectation, leaving
$$
\big\langle T\big\{\xi_{\mathrm{fop},1}\cdots\xi_{\mathrm{fop},n}\big\}\rangle_{\mathrm{vac}}
\;=\;
\sum_{\text{complete pairings}}
(\pm)\prod_{\text{pairs}}\big\langle T\big\{\xi_{\mathrm{fop},i}\xi_{\mathrm{fop},j}\big\}\rangle_{\mathrm{vac}} .
$$
The two-point function is the **Feynman propagator**, and the product over pairs is the product of propagators joining the points. This is the content of the theorem in the form in which perturbation theory uses it.

**The fermionic sign.** For fermionic fields the time-ordered product carries a graded sign: the product is defined with a minus sign for every transposition of two fermionic factors needed to bring them into time order, and the contraction of two fermionic fields may equivalently be read off from the ordinary product plus the anticommutator. For Grassmann-valued or operator-valued fermions the definition is
$$
T\big\{\tilde{Ξ}_{\mathrm{fop},i}\tilde{Ξ}_{\mathrm{fop},j}\big\} = \Theta(r'_{t,i}-r'_{t,j})\,\tilde{Ξ}_{\mathrm{fop},i}\tilde{Ξ}_{\mathrm{fop},j} - \Theta(r'_{t,j}-r'_{t,i})\,\tilde{Ξ}_{\mathrm{fop},j}\tilde{Ξ}_{\mathrm{fop},i} ,
$$
with the minus sign present for fermions and absent for bosons. The relative sign between the possible complete pairings of a $2m$-point function is the **parity of the permutation** that realizes the pairing, which is why the fermionic Wick theorem is the bosonic one multiplied by the sign of the pairing:
$$
\big\langle T\,\xi_{\mathrm{fop},1}\cdots\xi_{\mathrm{fop},2m}\big\rangle_t
= \sum_{\text{pairings } \pi} \mathrm{sgn}(\pi)\prod_{(i,j)\in\pi}\big\langle T\,\xi_{\mathrm{fop},i}\xi_{\mathrm{fop},j}\big\rangle_t ,
$$
with $\mathrm{sgn}(\pi)=+1$ for bosons. The theorem is proved by induction on $n$ from the canonical (anti)commutation relations, and it is standard; it is cited as such and used below.

## Normal Ordering and Contraction

Two definitions make the theorem precise.

**Contraction.** The contraction of two fields is their time-ordered vacuum expectation value,
$$
\mathcal{G}_{ij} \;\equiv\; \big\langle T\,\xi_{\mathrm{fop},i}\xi_{\mathrm{fop},j}\rangle_{\mathrm{vac}} ,
$$
the Feynman propagator from $x_i$ to $x_j$. For the biquaternion Dirac field on its spinor module this is the spinor propagator $S_F$, and for the scalar example it is $D_F$; both are constructed in *The Feynman Propagator in Biquaternionic Form*, and their biquaternion content is the wave biquaternion $\tilde P_{\Phi} = i(E)e_t+\vec p_\Phi$ with $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}= -m^{2}$ on the mass shell. The article does not rebuild them.

**Normal ordering.** The normal-ordered product $:\!\xi_{\mathrm{fop},1}\cdots\xi_{\mathrm{fop},n}\!:$ is defined by moving every creation operator to the left of every annihilation operator, with a minus sign for each transposition of two fermionic operators, and then subtracting the vacuum expectation value of the resulting product. Equivalently, and more usefully for the algebra, normal ordering is fixed by the two requirements
$$
\big\langle :\!\xi_{\mathrm{fop},1}\cdots\xi_{\mathrm{fop},n}\!:\rangle_{\mathrm{vac}} = 0,
\qquad
\xi_{\mathrm{fop},i}\xi_{\mathrm{fop},j} = \,:\!\xi_{\mathrm{fop},i}\xi_{\mathrm{fop},j}\!:\, + \, \mathcal{G}_{ij}\,e_t ,
$$
for $n=2$, together with linearity. The second equation is the theorem at $n=2$, and it shows that the two definitions of normal ordering differ by the contraction.

For an operator algebra generated by modes, normal ordering is an operation on the algebra, and this is where the biquaternion framework can say something exact rather than transcribed. In the one-mode truncation the operation is realized by an element of $\mathbb{B}$: the normal-ordered product is obtained by **anticommuting past** $\tilde\Pi_{\mathrm{id},--}$, whose idempotent nature makes the result a finite polynomial.

## The One-Mode Subalgebra

The mode operators $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ generate a subalgebra of $\mathbb{B}$, and it is useful to exhibit it. The mode is prepared on the particular spatial direction $\vec u_{\mathrm r}$ — the state's own axis, supplied by the apparatus and not by the algebra, which singles out no direction since a rotation of $\vec u_{\mathrm r}$ is an automorphism — with the ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. Every structural statement below is made at that axis; the coordinate computation that follows each one is the worked example $\vec u_{\mathrm r1}=\vec e_x$, $\vec u_{\mathrm r2}=\vec e_y$, $\vec u_{\mathrm r}=\vec e_z$, and it is labelled where it occurs.

**Generators.** Writing out the real and imaginary parts,
$$
\vec\Pi_{\mathrm{nil},+-} + \vec\Pi_{\mathrm{nil},-+} = i\vec u_{\mathrm r1},
\qquad
\vec\Pi_{\mathrm{nil},+-} - \vec\Pi_{\mathrm{nil},-+} = -\vec u_{\mathrm r2},
$$
so the real-linear span of the generators and the identity contains $i\vec u_{\mathrm r1}$ and $\vec u_{\mathrm r2}$; and the number operator supplies
$$
2\tilde\Pi_{\mathrm{id},--} - e_t = -i\vec u_{\mathrm r} \quad\Longrightarrow\quad i\vec u_{\mathrm r} = e_t-2\tilde\Pi_{\mathrm{id},--} = (-1)^F .
$$
Hence
$$
\mathcal{A}_{\mathrm{tr}} \;=\; \mathrm{span}_{\mathbb{R}}\big\{e_t,\; i\vec u_{\mathrm r1},\; \vec u_{\mathrm r2},\; i\vec u_{\mathrm r}\big\}
$$
is contained in the algebra generated by $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$; the reverse inclusion is the observation that
$$
\vec\Pi_{\mathrm{nil},+-} = \tfrac12\big(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}\big),
\qquad
\vec\Pi_{\mathrm{nil},-+} = \tfrac12\big(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2}\big)
$$
are themselves real combinations of $i\vec u_{\mathrm r1}$ and $\vec u_{\mathrm r2}$. So the generated algebra is exactly $\mathcal{A}_{\mathrm{tr}}$, and its definition moves with the axis: rotate $\vec u_{\mathrm r}$ and the same four-dimensional real form is relabelled, not changed.

**It is closed.** At the worked example $\vec u_{\mathrm r1}=\vec e_x$, $\vec u_{\mathrm r2}=\vec e_y$, $\vec u_{\mathrm r}=\vec e_z$ — the frame in which the corpus prints the table, and one point of the sphere of admissible ones — check the products of the three non-identity basis elements $\vec q_x = i\vec e_x$, $\vec q_y = \vec e_y$, $\vec q_z = i\vec e_z$:
$$
\vec q_x^2 = e_t,
\qquad
\vec q_y^2 = -e_t,
\qquad
\vec q_z^2 = e_t,
\qquad
\vec q_x\vec q_y = \vec q_z,
\qquad
\vec q_y\vec q_z = \vec q_x,
\qquad
\vec q_z\vec q_x = -\vec q_y ,
$$
using $\vec e_x \vec e_y=\vec e_z$, $\vec e_y \vec e_z=\vec e_x$, $\vec e_z \vec e_x=\vec e_y$ and their antisymmetric partners. Every product is again in $\mathcal{A}_{\mathrm{tr}}$; for instance $\vec q_x\vec q_y = i\,\vec e_x \vec e_y = i\vec e_z = \vec q_z$, and $\vec q_y\vec q_z = i\,\vec e_y \vec e_z = i\vec e_x = \vec q_x$, while $\vec q_z\vec q_x = i^2 \vec e_z \vec e_x = -\vec e_y = -\vec q_y$. So
$$
\boxed{\;\mathcal{A}_{\mathrm{tr}} \cong \mathrm{Cl}_{1,1} \cong M_2(\mathbb{R}),
\qquad
\mathcal{A}_{\mathrm{tr}}\otimes_\mathbb{R}\mathbb{C} = \mathbb{B}\;}.
$$
The one-mode truncation is therefore a **real form** of the biquaternion algebra, the one fixed by a Majorana-like reality condition on the module rather than by retaining the complex ladder: its generators are the two anticommuting real combinations of the ladder $\vec q_x=\vec\Pi_{\mathrm{nil},+-}+\vec\Pi_{\mathrm{nil},-+}=i\vec e_x$ and $\vec q_y=\vec\Pi_{\mathrm{nil},y-}\vec\Pi_{\mathrm{nil},+-}=\vec e_y$, with $\vec q_x^2=+e_t$ and $\vec q_y^2=-e_t$. This matches the general statement that $\mathbb{B}\cong M_2(\mathbb{C})$ has real forms determined by the reality condition imposed on the module.

A numerical check over the products confirms closure: every product of the basis elements $\vec q_x,\vec q_y,\vec q_z$ lies in the real span of $\{e_t,\vec q_x,\vec q_y,\vec q_z\}$ with a residual below $10^{-16}$, and the coefficient vectors are exactly those of the table above — in particular $\vec q_x \vec q_y = \vec q_z$ with coordinates $(0,0,0,1)$ and $\vec q_y^2 = -e_t$ with coordinates $(-1,0,0,0)$ in the basis $(e_t,\vec q_x,\vec q_y,\vec q_z)$. The dimension count is $4$ over $\mathbb{R}$, as $\mathrm{Cl}_{1,1}$ requires.

**The vacuum in the subalgebra.** The vacuum idempotent is $\tilde\Pi_{\mathrm{id},++}=e_t-\tilde\Pi_{\mathrm{id},--}$, which lies in $\mathcal{A}_{\mathrm{tr}}$ because $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec u_{\mathrm r})$, the state's own axis and its Bloch vector. So the one-mode GNS vacuum of the previous articles is an element of the same four-dimensional real algebra, and the vacuum expectation value is an $\mathbb{R}$-linear functional on it:
$$
\langle \tilde{Q}\rangle_t = 2\,\mathrm{Sc}\big(\tilde\Pi_{\mathrm{id},++}\tilde{Q}\big) = 2\,\mathrm{Sc}\big(\tilde\Pi_{\mathrm{id},++}\tilde{Q}\big),
\qquad \tilde{Q}\in\mathcal{A}_{\mathrm{tr}} .
$$

## The One-Mode Wick Identity

Because the generators are nilpotent, the one-mode theorem can be stated and proved exactly.

> **Theorem (one-mode Wick).** In $\mathcal{A}_{\mathrm{tr}}$,
>$$
> \vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+} = \,:\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}: \,+\, \langle \vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\rangle_t\,e_t,
> \qquad
> :\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}: \,=\, -\tilde\Pi_{\mathrm{id},--},
> \qquad
> \langle \vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\rangle_t = 1 ,
>$$
> and for every product $\tilde{Q}_1\cdots\tilde{Q}_{2m}$ of mode operators,
>$$
> \boxed{\;\langle \tilde{Q}_1\cdots\tilde{Q}_{2m}\rangle_t
> = \sum_{\text{complete pairings}} \mathrm{sgn}(\pi)\prod_{(i,j)}\langle \tilde{Q}_i\tilde{Q}_j\rangle_t\;}.
>$$

**Proof of the two-point identity.** The contraction is, by the anticommutator,
$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+} = e_t - \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-} = e_t - \tilde\Pi_{\mathrm{id},--} = \tilde\Pi_{\mathrm{id},++},
$$
whose vacuum expectation is $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}^2)=2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++})=1$. Normal ordering moves the creation operator to the left and produces $:\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}:\,=-\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=-\tilde\Pi_{\mathrm{id},--}$. Adding back the contraction gives $-\tilde\Pi_{\mathrm{id},--}+e_{t}=e_t-\tilde\Pi_{\mathrm{id},--}$, which is the left-hand side.

**Why the higher identities are exact.** No induction is needed. The identities $\vec\Pi_{\mathrm{nil},+-}^2=0$ and $(\vec\Pi_{\mathrm{nil},-+})^2=0$ say that any word in the mode operators that contains two adjacent equal letters vanishes; and any word in which the letters alternate can be reduced by the anticommutator to a word with a repeated adjacent pair plus a contraction times a shorter word:
$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+} = e_t - \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-},
\qquad
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-} = e_t - \vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+} .
$$
Iterating this reduction produces exactly the sum over complete pairings with the fermionic signs, and the vacuum expectation kills the normally ordered remainder. The one-mode theorem is thus the algebraic skeleton of the field theorem, with the reduction by anticommutation playing the role of the induction.

**The contractions explicitly.** The two nonvanishing elementary contractions are
$$
\boxed{\;\langle \vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\rangle_t = 1,
\qquad
\langle \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}\rangle_t = 0,
\qquad
\langle \vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},+-}\rangle_t = \langle \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},-+}\rangle_t = 0\;}.
$$
The complete table of the four-point function is the following, in which each entry was computed twice: directly as $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}\tilde{Q}_1\tilde{Q}_2\tilde{Q}_3\tilde{Q}_4)$ using explicit $2\times2$ complex matrices, and by the pairing sum. All entries agree to machine precision.

| $\langle\,\cdot\,\rangle_t$ | direct | pairing sum |
|---|---|---|
| $\langle \vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\rangle_{*}$ | $1$ | $1\cdot 1 = 1$ |
| $\langle \vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}\rangle$ | $0$ | $1\cdot 0 = 0$ |
| $\langle \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}\rangle$ | $0$ | $0\cdot 0 = 0$ |
| $\langle \vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},-+}\rangle$ | $0$ | $1\cdot 1 - 1\cdot 1 = 0$ |
| $\langle \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},+-}\rangle$ | $0$ | $0$ |
| $\langle \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\rangle$ | $0$ | $0$ |

Two entries carry the sign. For $\langle\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},-+}\rangle$ the two complete pairings are $(1,3)(2,4)$ and $(1,4)(2,3)$, with relative sign $-1$: in the expansion of the theorem the contraction $\langle \tilde{Q}_1\tilde{Q}_3\rangle\langle \tilde{Q}_2\tilde{Q}_4\rangle$ carries the minus and $\langle \tilde{Q}_1\tilde{Q}_4\rangle\langle \tilde{Q}_2\tilde{Q}_3\rangle$ the plus, since the pairing $(1,3)(2,4)$ requires a single transposition of the four fermionic factors while $(1,4)(2,3)$ is even. Their values are $1\cdot1$ and $1\cdot1$, so the sum is $-1+1=0$, in agreement with the direct value $\vec\Pi_{\mathrm{nil},+-}^2=0$. For $\langle\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\rangle$ the only surviving pairing is $(1,2)(3,4)$, of value $1$, and the direct value is $\tilde\Pi_{\mathrm{id},++}^2=\tilde\Pi_{\mathrm{id},++}$ with vacuum expectation $1$.

**The six-point function.** The six-point contraction $\langle(\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+})^3\rangle_t$ is $1$: $(\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+})^3 = \tilde\Pi_{\mathrm{id},++}^3=\tilde\Pi_{\mathrm{id},++}$, and the pairing sum has the single nonvanishing complete pairing $(1,2)(3,4)(5,6)$ with sign $+1$ and value $1$. The six-point contractions with any pair in the reversed order vanish, as the direct computation confirms. The pattern is the general one: in the one-mode algebra the only nonvanishing contractible word is the alternating one beginning with $\vec\Pi_{\mathrm{nil},+-}$, and its value is the product of contractions.

## The Contraction Is the Propagator

For the field the contraction is the **Feynman propagator**, and this is the point at which the one-mode result connects to the field theory. On the spinor module, the representative of the chiral pair $\tilde\nabla_\Phi\tilde{Ξ}_{R}=2\pi\nu_m\tilde{Ξ}_{L}$, $(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=2\pi\nu_m\tilde{Ξ}_{R}$, the propagator of the biquaternion Dirac field satisfies
$$
\big(\mathcal{D} - m\big) S_F(x-y) = \delta^{(4)}(x-y),
$$
and the biquaternion content of $S_F$ is the same as that of the scalar $D_F$: its four-momentum-space form is a function of the wave biquaternion $\tilde P_{\Phi} = i(E)e_t+\vec p_\Phi$, and its pole sits on the mass shell $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural} = -m^{2}$, in the $i r'_t$ coordinate. The propagator article's finding carries over verbatim: the algebra names the wave biquaternion and the axis of the $i\epsilon$ deformation — the $i r'_t$ direction of $\mathbb{B}_{\Phi}$ — but it does not choose the orientation of the deformation, which is the choice of Feynman contour. The Wick theorem uses the propagator; it does not produce it. Here $\nu_m=m$ is the mass wave number, the inverse of the mass length.

Within the one-mode truncation, the contraction is a **central scalar** times $e_t$: $\langle\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\rangle_t = 1$ is an element of $\mathbb{B}_{C}$. This is the algebraic shadow of the field statement that a contraction is a $c$-number, and it is why the contracted products in the table are scalars. The mode algebra's contractions are the entries of a positive semidefinite matrix — the covariance of the state — and the alternating structure of the one-mode contractions is the $\mathbb{Z}_2$-graded version of the bosonic Gaussian form.

## The Fermionic Sign and the Grading

The relative sign in the fermionic Wick theorem is implemented by the **fermion-parity grading**
$$
(-1)^F = i\vec u_{\mathrm r} = \tilde\Pi_{\mathrm{id},++} - \tilde\Pi_{\mathrm{id},--} = e_t - 2\tilde\Pi_{\mathrm{id},--} ,
$$
The operator $(-1)^F$ is Hermitian, squares to $e_t$, and satisfies
$$
(-1)^F\,\vec\Pi_{\mathrm{nil},+-}\,(-1)^F = -\vec\Pi_{\mathrm{nil},+-},
\qquad
(-1)^F\,\vec\Pi_{\mathrm{nil},-+}\,(-1)^F = -\vec\Pi_{\mathrm{nil},-+} .
$$
The sign in the Wick theorem is the statement that exchanging two odd operators produces a minus sign, which is the eigenvalue of $(-1)^F$ on the odd sector: the anticommutator of two odd elements is even, and the transposition sign is the image of that parity. In the one-mode algebra this is exact and can be written as an element; the contraction table above is its consequence.

**The field case.** For a field the fermion-parity operator is the infinite tensor product of one-mode parities (up to a regularization), and it is **not** an element of $\mathbb{B}$: it acts on the Fock space, which is a module over $\mathbb{B}$ rather than a subalgebra of it. This is the same gap that the Fock and S-matrix articles record. What survives is the algebraic content of the sign — the $\mathbb{Z}_2$ grading of the operator algebra into even and odd parts — and the one-mode realization above, which exhibits the grading concretely for the only mode the algebra contains.

**The Dyson series.** The S-matrix of *The S-Matrix in Biquaternionic Form* is the time-ordered exponential
$$
S = T\exp\!\left(-i\int d^4r\,\mathcal{H}_I(x)\right),
$$
and its expansion is contracted by precisely the theorem above: each term of the Dyson series is a time-ordered product of interaction Hamiltonians, each built from fields, and the vacuum expectation of each term is a sum over pairings. The $\mathbb{Z}_2$ grading supplies the fermionic signs of the contractions between different field operators, and the one-mode table above is the smallest nontrivial case of that contraction. Nothing in the Dyson series requires a biquaternion-specific theorem; the algebra's contribution is the sign, the central scalar nature of the contraction, and the one-mode exactness.

## What Is Established and What Is Interpretation

**Established (algebra).**
- The mode operators generate the four-real-dimensional subalgebra $\mathcal{A}_{\mathrm{tr}} = \mathrm{span}_{\mathbb{R}}\{e_t,i\vec u_{\mathrm r1},\vec u_{\mathrm r2},i\vec u_{\mathrm r}\}\cong\mathrm{Cl}_{1,1}\cong M_2(\mathbb{R})$, a real form of $\mathbb{B}$ at the declared axis; it is closed under multiplication, and the vacuum idempotent lies in it.
- The one-mode Wick identity $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+} = \,:\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}:\,+\langle\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\rangle_t e_t$, with $:\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}:\,=-\tilde\Pi_{\mathrm{id},--}$ and $\langle\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\rangle_t=1$, holds as an identity in $\mathbb{B}$, and every $2m$-point one-mode contraction equals the signed sum over complete pairings.
- The fermionic sign is implemented by $(-1)^F=i\vec u_{\mathrm r}\in\mathcal{A}_{\mathrm{tr}}$, with $(-1)^F\vec\Pi_{\mathrm{nil},+-}(-1)^F=-\vec\Pi_{\mathrm{nil},+-}$.

**Standard, and transcribed.**
- The field Wick theorem, its inductive proof from the (anti)commutation relations, the fermionic transposition sign, and the identification of contractions with Feynman propagators. These are cited as standard.
- The Dyson-series contraction that turns S-matrix elements into Feynman diagrams.

**Interpretation.**
- Reading the relative sign of the fermionic pairing sum as the image of the algebra's $\mathbb{Z}_2$ grading under the one-mode realization is the interpretive step that links the algebra to the sign; the sign itself is standard.

**Open.**
- Whether the fact that the one-mode contraction algebra is a *real* form of $\mathbb{B}$ (rather than the complex algebra itself) has consequences for the framework's treatment of Majorana fields is not settled here.
- The gap for the field — the absence of $(-1)^F$ and of the mode algebra in $\mathbb{B}$ beyond one mode — is inherited and not closed.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. Here the contractions are products in the algebra, and the display separates the two values into which a contraction falls.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector, and they are the coordinates in which this article's objects are printed. A contraction is a product of two elements, and its value is the value of the right factor; the display prints the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

For a single fermionic mode the Wick theorem is an exact identity in a four-real-dimensional subalgebra of $\mathbb{B}$. The mode operators generate
$$
\mathcal{A}_{\mathrm{tr}} = \mathrm{span}_{\mathbb{R}}\{e_t,i\vec u_{\mathrm r1},\vec u_{\mathrm r2},i\vec u_{\mathrm r}\} \cong \mathrm{Cl}_{1,1}\cong M_2(\mathbb{R}),
\qquad
\mathcal{A}_{\mathrm{tr}}\otimes_\mathbb{R}\mathbb{C} = \mathbb{B},
$$
which is a real form of the biquaternion algebra, and the vacuum idempotent $\tilde\Pi_{\mathrm{id},++}=e_t-\tilde\Pi_{\mathrm{id},--}$ lies in it. The nilpotency of the ladder makes the contraction exact:
$$
\boxed{\;\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+} = -\,\tilde\Pi_{\mathrm{id},--} + e_t = \tilde\Pi_{\mathrm{id},++},
\qquad
\langle \vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\rangle_t = 1,
\qquad
\langle \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}\rangle_t = 0\;},
$$
and every $2m$-point one-mode contraction is the signed sum over complete pairings, with the relative sign supplied by the parity of the pairing. The four-point table and the six-point value were recomputed directly in the matrix representation and agree with the pairing sums to machine precision; the nonzero entries are $\langle(\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+})^k\rangle_t=1$, and the alternating word is the only contractible one.

For a field the theorem is standard and transcribed: time-ordered products equal normal-ordered products plus all contractions, the contractions are the Feynman propagators of *The Feynman Propagator in Biquaternionic Form*, and the fermionic sign is implemented by the $\mathbb{Z}_2$ grading whose one-mode realization is $(-1)^F=i\vec u_{\mathrm r}$. The field's fermion parity and its mode algebra lie outside $\mathbb{B}$, in the module on which the field acts; that gap is inherited from the Fock article and is not closed here.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Scalar imaginary, central |
| $\mathbb{B}_{\Phi},\mathbb{B}_{\Psi}$ | Material and informational sectors |
| $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_x-\vec e_y)$, $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_x+\vec e_y)$ | Single-mode ladder |
| $\tilde\Pi_{\mathrm{id},--}=\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tfrac12(e_t-i\vec u_{\mathrm r})$ | Number operator |
| $\tilde\Pi_{\mathrm{id},++}=e_t-\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t+i\vec u_{\mathrm r})$ | One-mode vacuum idempotent |
| $\mathcal{A}_{\mathrm{tr}}=\mathrm{span}_\mathbb{R}\{e_t,i\vec u_{\mathrm r1},\vec u_{\mathrm r2},i\vec u_{\mathrm r}\}\cong\mathrm{Cl}_{1,1}\cong M_2(\mathbb{R})$ | One-mode real form of $\mathbb{B}$ at the declared axis |
| $(-1)^F=i\vec u_{\mathrm r}=e_t-2\tilde\Pi_{\mathrm{id},--}$ | Fermion-parity grading |
| $T\{\cdots\}$, $:\!\cdots\!:$ | Time ordering, normal ordering |
| $\langle \tilde{Q}_i\tilde{Q}_j\rangle_t$ | Contraction (two-point function) |
| $D_F$, $S_F$ | Feynman propagators (scalar, spinor) |
| $\tilde P_{\Phi}=i(E)e_t+\vec p_\Phi$, $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}= -m^{2}$ | Wave biquaternion; mass shell |
| $\mathrm{sgn}(\pi)$ | Fermionic sign of a complete pairing |
| $\mathcal{H}_I$, $S=T\exp(-i\theta_{\mathrm{act}})$, $\theta_{\mathrm{act}}=\int\mathcal{H}_I$ | Interaction Hamiltonian; Dyson series, with the interaction angle real |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}$ | the general quaternionic bilinear form, $\mathrm{Sc}(\tilde{Q}_1^{\natural}\tilde{Q}_2)$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{\natural}=\langle\tilde{Q}_2\rangle_{\natural}$ |

## Further Reading

- G. C. Wick, "The evaluation of the collision matrix," *Physical Review* **80** (1950) 268–272, for the original theorem and its application to the S-matrix.
- F. J. Dyson, "The radiation theories of Tomonaga, Schwinger, and Feynman," *Physical Review* **75** (1949) 486–502, for the operator formulation in which Wick's theorem is used.
- J. D. Bjorken and S. D. Drell, *Relativistic Quantum Fields* (McGraw-Hill, 1965), for the fermionic Wick theorem with the transposition signs.
- C. Itzykson and J.-B. Zuber, *Quantum Field Theory* (McGraw-Hill, 1980), for normal ordering, contractions, and the reduction of correlation functions.
- M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the theorem in the convention used here and its diagrammatic translation.
- S. Weinberg, *The Quantum Theory of Fields*, Vol. 1 (Cambridge, 1995), for the derivation from the canonical (anti)commutation relations.
- J. W. Negele and H. Orland, *Quantum Many-Particle Systems* (Addison-Wesley, 1988), for the finite-mode form of Wick's theorem and the covariance matrix of a fermionic state.
- N. N. Bogoliubov and D. V. Shirkov, *Introduction to the Theory of Quantized Fields* (Interscience, 1959), for the classical presentation of contractions and pairings.
- P. Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the classification of the real form $\mathrm{Cl}_{1,1}\cong M_2(\mathbb{R})$ inside the complex algebra.
- F. R. Gantmacher, *The Theory of Matrices*, Vol. II (Chelsea, 1959), for the algebra structure of $\mathrm{Cl}_{1,1}$ and its complexification.
- Companion articles: [Fock Space and Creation/Annihilation Operators in Biquaternionic Form](fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html), for the one-mode ladder, the grading, and the module structure; [The Feynman Propagator in Biquaternionic Form](the-feynman-propagator-in-biquaternionic-form.html), for the contractions as propagators; [The S-Matrix in Biquaternionic Form](the-s-matrix-in-biquaternionic-form.html), for the Dyson series contracted by this theorem; [The Biquaternion Vacuum as a Minimal Idempotent](the-biquaternion-vacuum-as-a-minimal-idempotent.html), for the vacuum expectation value and the idempotent $\tilde\Pi_{\mathrm{id},++}$.
