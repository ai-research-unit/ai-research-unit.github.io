# __The Four Field Strengths: One Kinetic Piece per Gauge Field__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-four-field-strengths-one-kinetic-piece-per-gauge-field_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The first four pieces of the list are the squared curvatures of the four gauge fields, $-\tfrac14\sum_{a}\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}$, $-\tfrac14\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}F_{\imath\jmath}F_{\imath\jmath}$, $-\tfrac14\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}Z_{\imath\jmath}Z_{\imath\jmath}$ and $-\tfrac12\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}W_{+,\imath\jmath}W_{-,\imath\jmath}$. One piece per field, no cross terms, and three of the four are not linear in the fields.

**The answer.**

$$
\boxed{\;\mathcal{L}_{\mathrm{con}}=-\tfrac14\sum_{a}\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}G_{a,\imath\jmath}G_{a,\imath\jmath}-\tfrac14\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}F_{\imath\jmath}F_{\imath\jmath}-\tfrac14\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}Z_{\imath\jmath}Z_{\imath\jmath}-\tfrac12\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}W_{+,\imath\jmath}W_{-,\imath\jmath}\;}
$$

Why four and not two. A reader who expects a Yang–Mills term for the gluons and a Maxwell term for the photon will count two. There are four, because the electroweak sector has two neutral fields and one charged pair after the rotation, and each is a separate gauge field with its own curvature.

**The standing.** All four pieces are standard. The corpus's own derivation of the connection action is [The Lagrangian and the Electroweak Theory](the-lagrangian-and-the-electroweak-theory.html) and [The Lagrangian and Quantum Chromodynamics](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html); this article writes the four mass-basis pieces and states the one structural difference between them.

**The block.** These four rows are $\mathcal L_1$, the spin-1 block, in [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html).

## Conventions

The metric and the indices. The standard reference writes these pieces with its indefinite metric $\operatorname{diag}(1,-1,-1,-1)$ and one index raised. The corpus writes the same pieces with every index low and the weight written out, $\sum_{\imath}\varepsilon_{\imath}X_{\imath}Y_{\imath}$ with $\varepsilon=(1,-1,-1,-1)$; the dictionary is that one line, and it is stated in [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html).

The covariant derivative on the charged field. On $W_{+,\imath}$,

$$
D_{\imath}W_{+,\jmath}=\bigl(\partial_{\imath}+ieA_{\imath}+ig\cos\theta_{W}\,Z_{\imath}\bigr)W_{+,\jmath} ,
$$

and on $W_{-,\imath}$ the same with the signs reversed. The two coefficients follow from the charge of the field and its isospin: the photon couples to $Q=+1$ with $e$, and the $Z$ couples to $T_3=+1$ with $g\cos\theta_W$.

The sign of the kinetic terms. Each is negative, so that the Hamiltonian is positive. This is the same choice the corpus makes for its curvature term, and the sign is unchanged by the dictionary because the weight over two indices cancels the flip.

## The Four Curvatures

Three are written with a commutator and one is not.

$$
G_{a,\imath\jmath}=\partial_{\imath}G_{a,\jmath}-\partial_{\jmath}G_{a,\imath}+g_{s}\sum_{b,c}f_{abc}G_{b,\imath}G_{c,\jmath} ,
$$

$$
W_{a,\imath\jmath}=\partial_{\imath}W_{a,\jmath}-\partial_{\jmath}W_{a,\imath}+g\sum_{b,c}\varepsilon_{abc}W_{b,\imath}W_{c,\jmath} ,
\qquad
B_{\imath\jmath}=\partial_{\imath} B_{\jmath}-\partial_{\jmath} B_{\imath} .
$$

The rotation and the two neutral curvatures. With $W_{3,\imath}=\cos\theta_{W}Z_{\imath}+\sin\theta_{W}A_{\imath}$ and $B_{\imath}=-\sin\theta_WZ_{\imath}+\cos\theta_WA_{\imath}$,

$$
F_{\imath\jmath}=\sin\theta_W\,W_{3,\imath\jmath}+\cos\theta_W\,B_{\imath\jmath},
\qquad
Z_{\imath\jmath}=\cos\theta_W\,W_{3,\imath\jmath}-\sin\theta_W\,B_{\imath\jmath},
$$

and since the rotation is constant, no derivative acts on it. Both neutral curvatures are linear in the fields.

**The charged curvature.** With $W_{\pm,\imath}=(W_{1,\imath}\mp iW_{2,\imath})/\sqrt2$ and the $W_{3}$ curvature of the display above,

$$
W_{+,\imath\jmath}=\partial_{\imath}W_{+,\jmath}-\partial_{\jmath}W_{+,\imath}+i g\bigl(W_{3,\imath}W_{+,\jmath}-W_{3,\jmath}W_{+,\imath}\bigr),
\qquad
W_{3,\imath\jmath}=\partial_{\imath}W_{3,\jmath}-\partial_{\jmath}W_{3,\imath}+i g\bigl(W_{-,\imath}W_{+,\jmath}-W_{+,\imath}W_{-,\jmath}\bigr).
$$

The second of these two lines is the one that is usually left out. It carries the $W_{+}W_{-}$ bilinear in the neutral curvature, and that bilinear is where the four-vector vertex lives. A treatment that writes only $|D_{\imath} W_{+,\jmath}-D_{\jmath} W_{+,\imath}|^2$ with an $A$–$Z$ background will miss the $W_{+}W_{-}W_{+}W_{-}$ structure entirely, because the structure comes from the neutral curvature and not from the charged one. [The Gauge Self-Interactions](the-gauge-self-interactions-two-triple-vertices-and-four-quartic-vertices.html) enumerates all six.

Why the $Z$ curvature has no commutator of its own and still produces self-interactions. The neutral field's non-abelian self-coupling is carried by the covariant derivative of the charged field and by the commutator in $W_{3,\imath\jmath}$. A commutator written directly in $Z_{\imath\jmath}$ would require $Z$ to rotate into something, and in the mass basis the residual group is $U(1)_{\mathrm{em}}$, under which $Z$ is neutral and inert. The self-interactions are still there; they have moved into the charged sector.

## The Four Pieces

**Normalisation.** The charged piece carries $\tfrac12$ and the neutral ones $\tfrac14$, because $W_{+,\imath\jmath}W_{-,\imath\jmath}$ counts the two real components of the complex field twice.

| Piece | Field | Linearity | Self-interactions |
|---|---|---|---|
| $-\tfrac14\sum_{a}G_{a}G_{a}$ | gluon | non-abelian | three-gluon, four-gluon |
| $-\tfrac14FF$ | photon | abelian | none |
| $-\tfrac14ZZ$ | $Z$ | linear in the mass basis | none, in this piece |
| $-\tfrac12W_{+}W_{-}$ | $W_{\pm}$ | non-abelian | the six structures, with the neutral curvature |

The splitting of the neutral kinetic terms. Before the rotation the two neutral pieces are $-\tfrac14\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}W_{3,\imath\jmath}W_{3,\imath\jmath}-\tfrac14\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}B_{\imath\jmath}B_{\imath\jmath}$ and no mixed term exists. After it the same two pieces are $-\tfrac14\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}F_{\imath\jmath}F_{\imath\jmath}-\tfrac14\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}Z_{\imath\jmath}Z_{\imath\jmath}$, because the rotation is orthogonal. The absence of a $\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}Z_{\imath\jmath}F_{\imath\jmath}$ piece is the orthogonality of the rotation, not a separate dynamical statement.

No cross term between different fields. A term $\sum_{a}\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}G_{a,\imath\jmath}W_{a,\imath\jmath}$ is forbidden by colour, and $\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}W_{+,\imath\jmath}F_{\imath\jmath}$ by charge. The four pieces are separate because the residual group is a product and each curvature transforms in a different representation.

## Checks

1. The count. Four pieces, twelve fields, and one piece per field type.
2. The linearity. $F_{\imath\jmath}$ and $Z_{\imath\jmath}$ are linear in the fields; $G_{a,\imath\jmath}$ and $W_{a,\imath\jmath}$ are not.
3. The rotation's orthogonality. $\sin^2\theta_W+\cos^2\theta_W=1$, so the neutral quadratic form is preserved and no mixed piece appears.
4. The charged curvature's charge. $W_{+,\imath\jmath}$ carries $Q=+1$: the covariant derivative's photon term is $+ieA_{\imath}$, and the $W_{3}$ term is neutral, so the charge is the field's.
5. The coupling ratio. The $Z$ coefficient of the charged field is $g\cos\theta_W$ and its photon coefficient is $e=g\sin\theta_W$, so the ratio is $\cot\theta_W$.
6. The $W$-only quartic. Setting $A=Z=0$ in the two curvature displays leaves the $W_{3}$ commutator, which squares to the four-$W$ structure; setting $W_{\pm}=0$ leaves nothing, which is why there is no three-$W$ vertex.
7. The degree-of-freedom count. Twelve massless fields times two polarisations is twenty-four, before the masses are added.
8. The sign. Each piece is negative, and each gives a positive energy density after the Legendre transform.

## Summary

The four kinetic pieces are the squared curvatures of the four gauge fields, with coefficients $-\tfrac14$ for the three real fields and $-\tfrac12$ for the complex pair. The gluon and the charged field have non-abelian curvatures; the photon and the $Z$ have linear ones, because the rotation to the mass basis is constant and the residual group is abelian.

The charged curvature carries the $A$ and $Z$ couplings through a covariant derivative, and the neutral curvature carries a $W_{+}W_{-}$ bilinear. The second fact is the one a shortened treatment drops, and dropping it loses the four-$W$ vertex.

No cross term exists between the four pieces, for reasons of colour and charge. The absence of a $\sum_{\imath}\varepsilon_{\imath}\sum_{\jmath}\varepsilon_{\jmath}Z_{\imath\jmath}F_{\imath\jmath}$ piece is the orthogonality of the rotation and not a separate assumption.

The four pieces are the first four rows of the forty-seven and the beginning of the lineage: they descend from two ancestors, the strong kinetic term and the two electroweak kinetic terms.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $G_{a,\imath\jmath}$ | Gluon curvature, adjoint of $SU(3)_c$ |
| $F_{\imath\jmath}$ | Photon curvature of $U(1)_{\mathrm{em}}$ |
| $Z_{\imath\jmath}$ | $Z$ curvature, linear in the mass basis |
| $W_{\pm,\imath\jmath}$ | Charged curvature, with the $A$ and $Z$ couplings |
| $W_{3,\imath\jmath}$ | Neutral $SU(2)$ curvature, carrying the $W_{+}W_{-}$ bilinear |
| $f_{abc}$, $\varepsilon_{abc}$ | Structure constants of the two non-abelian factors |
| $\theta_W$ | The rotation angle between $(W_{3},B)$ and $(Z,A)$ |

## Further Reading

- [The Lagrangian and the Electroweak Theory](the-lagrangian-and-the-electroweak-theory.html). The connection action before the rotation.
- [The Lagrangian and Quantum Chromodynamics: The Triplet, the Octet and the Feynman Rules](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html). The strong curvature and its two self-interactions.
- [The Minimal Coupling in Biquaternionic Form](the-minimal-coupling-in-biquaternionic-form.html). The curvature as the vector part of a product.
- [The Weinberg Angle and the Three Neutral States](the-weinberg-angle-and-the-three-neutral-states.html). The rotation used above.
- [The Gauge Self-Interactions](the-gauge-self-interactions-two-triple-vertices-and-four-quartic-vertices.html). The six structures contained in these four pieces.
