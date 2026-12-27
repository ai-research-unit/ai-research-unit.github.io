# __Duo-Complex Automorphisms and Derivations__

## Introduction

This article computes the algebra automorphisms and the derivations of the duo-complex algebra $\mathcal{D}$, their group structure, the orbits on $\mathcal{D}$, and the inner derivations.

## The Automorphisms

**Every automorphism fixes the character and acts by a shear on the nilpotent coordinate and a nonzero scaling of the nilpotent basis.**

**Theorem (the automorphisms).** The algebra automorphisms of $\mathcal{D}$ are exactly the maps
$$
\digamma_{\mathrm{map}}_{\lambda,\mu}:\mathcal{D}\longrightarrow\mathcal{D},
\qquad
\digamma_{\mathrm{map}}_{\lambda,\mu}(Q_{\mathrm{id}})=Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}},
\qquad
\digamma_{\mathrm{map}}_{\lambda,\mu}(Q_{\mathrm{nil}})=\mu Q_{\mathrm{nil}},
$$
with $\lambda\in\mathbb{C}$ and $\mu\in\mathbb{C}^{\times}$. In coordinates,
$$
\digamma_{\mathrm{map}}_{\lambda,\mu}(Q)
=Q_+Q_{\mathrm{id}}+(\lambda Q_++\mu Q_-)Q_{\mathrm{nil}}.
$$

*Proof.* Let $\digamma_{\mathrm{map}}$ be an automorphism. The element $\digamma_{\mathrm{map}}(Q_{\mathrm{nil}})$ is nilpotent, hence $\mu Q_{\mathrm{nil}}$ for some $\mu\in\mathbb{C}$; bijectivity forces $\mu\neq0$. The element $\digamma_{\mathrm{map}}(Q_{\mathrm{id}})$ is an idempotent, hence by *The Idempotents, the Nilpotents and the Zero Divisors of the Duo-Complex Algebra* it is either $0$ or $Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}}$; bijectivity excludes $0$. The induced map must preserve the two mixed relations:
$$
0=\digamma_{\mathrm{map}}(Q_{\mathrm{id}}Q_{\mathrm{nil}})=\digamma_{\mathrm{map}}(Q_{\mathrm{id}})\digamma_{\mathrm{map}}(Q_{\mathrm{nil}}),
\qquad
\digamma_{\mathrm{map}}(Q_{\mathrm{nil}})=\digamma_{\mathrm{map}}(Q_{\mathrm{nil}}Q_{\mathrm{id}})=\digamma_{\mathrm{map}}(Q_{\mathrm{nil}})\digamma_{\mathrm{map}}(Q_{\mathrm{id}}),
$$
and these hold for the displayed pairs:
$$
(Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}})(\mu Q_{\mathrm{nil}})=0,\qquad
(\mu Q_{\mathrm{nil}})(Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}})=\mu Q_{\mathrm{nil}}.
$$
Conversely, the displayed formula is linear and preserves the basis relations, hence is an algebra homomorphism; its matrix in the Peirce basis is $\begin{pmatrix}1&0\\ \lambda&\mu\end{pmatrix}$, invertible because $\mu\neq0$. ∎

**Corollary (the character is fixed).** Every automorphism fixes the character:
$$
\chi(\digamma_{\mathrm{map}}_{\lambda,\mu}(Q))=Q_+=\chi(Q).
$$

## The Automorphism Group

**The automorphism group is the affine group of the line, of complex dimension two.**

**Theorem (the group law).** The composition of two automorphisms is
$$
\digamma_{\mathrm{map}}_{\lambda,\mu}\circ\digamma_{\mathrm{map}}_{\lambda',\mu'}
=\digamma_{\mathrm{map}}_{\lambda+\lambda'\mu,\ \mu\mu'}.
$$
Thus
$$
\operatorname{Aut}(\mathcal{D})
=\left\{\begin{pmatrix}1&0\\ \lambda&\mu\end{pmatrix}:\lambda\in\mathbb{C},\ \mu\in\mathbb{C}^{\times}\right\}
\cong\mathbb{C}\rtimes\mathbb{C}^{\times},
$$
with $\mathbb{C}^{\times}$ acting on $\mathbb{C}$ by multiplication.

*Proof.* Apply $\digamma_{\mathrm{map}}_{\lambda,\mu}$ to the images under $\digamma_{\mathrm{map}}_{\lambda',\mu'}$:
$$
Q_{\mathrm{id}}\longmapsto Q_{\mathrm{id}}+\lambda'Q_{\mathrm{nil}}
\longmapsto Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}}+\lambda'\mu Q_{\mathrm{nil}},
$$
and $Q_{\mathrm{nil}}\mapsto\mu'Q_{\mathrm{nil}}\mapsto\mu\mu'Q_{\mathrm{nil}}$. ∎

**The subgroup of shears.** The automorphisms with $\mu=1$ are the **shears** $Q_{\mathrm{id}}\mapsto Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}}$, $Q_{\mathrm{nil}}\mapsto Q_{\mathrm{nil}}$; they form the additive group $\mathbb{C}$. The automorphisms with $\lambda=0$ scale the nilpotent basis and form $\mathbb{C}^{\times}$. The shear subgroup is normal, and the quotient is $\mathbb{C}^{\times}$.

**The matrix group.** In the Peirce basis the automorphism is the lower triangular matrix $\begin{pmatrix}1&0\\ \lambda&\mu\end{pmatrix}$; it is the subgroup of $\mathrm{GL}_2(\mathbb{C})$ fixing the line $\mathbb{C}Q_{\mathrm{id}}$ and acting as the identity on the quotient $\mathcal{D}/\mathbb{C}Q_{\mathrm{nil}}$.

## The Orbits

**The orbits are the zero, the nonzero nilpotents, and each nonzero fiber of the character.**

**Theorem (the orbits).** Let $\digamma_{\mathrm{map}}_{\lambda,\mu}$ act as above.

1. The orbit of $0$ is $\{0\}$.
2. The orbit of a nonzero nilpotent $Q_-Q_{\mathrm{nil}}$ with $Q_-\neq0$ is
$$
\mathbb{C}^{\times}Q_{\mathrm{nil}}=\{cQ_{\mathrm{nil}}:c\in\mathbb{C}^{\times}\},
$$
the nilradical line minus the origin.
3. For $c\in\mathbb{C}^{\times}$ the orbit of any element with $Q_+=c$ is the whole fiber
$$
\{cQ_{\mathrm{id}}+wQ_{\mathrm{nil}}:w\in\mathbb{C}\}.
$$

*Proof.* The formulas are $\digamma_{\mathrm{map}}_{\lambda,\mu}(Q)=Q_+Q_{\mathrm{id}}+(\lambda Q_++\mu Q_-)Q_{\mathrm{nil}}$. The coefficient $Q_+$ is invariant. If $Q_+=0$, then the second coefficient is multiplied by $\mu\in\mathbb{C}^{\times}$, giving the punctured line for $Q_-\neq0$ and the origin for $Q=0$. If $Q_+=c\neq0$, then for any target coefficient $w\in\mathbb{C}$ choose $\mu=1$ and $\lambda=(w-Q_-)/c$; this shows transitivity on the fiber. ∎

**The quotient by the orbits** is the character line $\mathbb{C}$, with the origin splitting into $\{0\}$ and $\mathbb{C}^{\times}Q_{\mathrm{nil}}$ and the nonzero points remaining as the nonzero fibers.

## The Derivations

**Every derivation is determined by two complex numbers, and every derivation is inner.**

**Definition.** A **derivation** of $\mathcal{D}$ is a $\mathbb{C}$-linear map $\delta:\mathcal{D}\to\mathcal{D}$ satisfying the Leibniz rule
$$
\delta(QR)=\delta(Q)R+Q\delta(R).
$$

**Theorem (the derivations).** Every derivation $\delta$ has the form
$$
\delta(Q_{\mathrm{id}})=\beta Q_{\mathrm{nil}},\qquad
\delta(Q_{\mathrm{nil}})=dQ_{\mathrm{nil}},
\qquad \beta,d\in\mathbb{C}.
$$
In coordinates,
$$
\delta(Q)=\bigl(\beta Q_++d Q_-\bigr)Q_{\mathrm{nil}}.
$$
Thus $\operatorname{Der}(\mathcal{D})$ has complex dimension $2$.

*Proof.* Let $\delta(Q_{\mathrm{id}})=x_+Q_{\mathrm{id}}+x_-Q_{\mathrm{nil}}$ and $\delta(Q_{\mathrm{nil}})=y_+Q_{\mathrm{id}}+y_-Q_{\mathrm{nil}}$. Apply $\delta$ to $Q_{\mathrm{id}}^{2}=Q_{\mathrm{id}}$:
$$
x_+Q_{\mathrm{id}}+x_-Q_{\mathrm{nil}}
=\delta(Q_{\mathrm{id}})Q_{\mathrm{id}}+Q_{\mathrm{id}}\delta(Q_{\mathrm{id}})
=x+x_+Q_{\mathrm{id}}.
$$
Comparing coefficients gives $x_+=0$. Apply $\delta$ to $Q_{\mathrm{id}}Q_{\mathrm{nil}}=0$:
$$
0=\delta(Q_{\mathrm{id}})Q_{\mathrm{nil}}+Q_{\mathrm{id}}\delta(Q_{\mathrm{nil}})
=x_-Q_{\mathrm{nil}}Q_{\mathrm{nil}}+y_+Q_{\mathrm{id}}
=y_+Q_{\mathrm{id}},
$$
so $y_+=0$. The remaining relations are then satisfied automatically: $\delta(Q_{\mathrm{nil}}Q_{\mathrm{id}})=dQ_{\mathrm{nil}}=yQ_{\mathrm{id}}+Q_{\mathrm{nil}}x=y$ since $x$ has no idempotent part, and $\delta(Q_{\mathrm{nil}}^{2})=dQ_{\mathrm{nil}}^{2}+Q_{\mathrm{nil}}dQ_{\mathrm{nil}}=0$. Conversely, the displayed formulas define derivations by direct verification. ∎

## The Inner Derivations

**Every derivation is an inner derivation by an element of the algebra.**

**Theorem (inner derivations).** For $R=r_+Q_{\mathrm{id}}+r_-Q_{\mathrm{nil}}$, the inner derivation
$$
\operatorname{ad}_{R}(Q)=RQ-QR
$$
satisfies
$$
\operatorname{ad}_{R}(Q_{\mathrm{id}})=r_-Q_{\mathrm{nil}},
\qquad
\operatorname{ad}_{R}(Q_{\mathrm{nil}})=-r_+Q_{\mathrm{nil}}.
$$
Consequently every derivation is inner, and the map
$$
\mathcal{D}\longrightarrow\operatorname{Der}(\mathcal{D}),\qquad R\longmapsto\operatorname{ad}_{R}
$$
is an isomorphism of vector spaces.

*Proof.* Compute:
$$
RQ_{\mathrm{id}}-Q_{\mathrm{id}}R=R-r_+Q_{\mathrm{id}}=r_-Q_{\mathrm{nil}},
$$
and
$$
RQ_{\mathrm{nil}}-Q_{\mathrm{nil}}R=0-r_+Q_{\mathrm{nil}}=-r_+Q_{\mathrm{nil}}.
$$
Comparing with the form of a derivation gives $\beta=r_-$ and $d=-r_+$, so every pair $(\beta,d)$ is produced; the map is injective because the centre is zero and surjective by the two displayed formulas. ∎

**Corollary (the Lie algebra of derivations).** The commutator of inner derivations is inner:
$$
[\operatorname{ad}_{R},\operatorname{ad}_{S}]=\operatorname{ad}_{[R,S]},
$$
and $\operatorname{Der}(\mathcal{D})\cong\mathcal{D}$ as Lie algebras, with bracket
$$
[Q_{\mathrm{id}},Q_{\mathrm{nil}}]=-Q_{\mathrm{nil}}.
$$
This is the two-dimensional nonabelian Lie algebra.

## Summary

The automorphisms of $\mathcal{D}$ are
$$
\digamma_{\mathrm{map}}_{\lambda,\mu}(Q_{\mathrm{id}})=Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}},\qquad
\digamma_{\mathrm{map}}_{\lambda,\mu}(Q_{\mathrm{nil}})=\mu Q_{\mathrm{nil}},
\qquad \lambda\in\mathbb{C},\ \mu\in\mathbb{C}^{\times},
$$
with composition $\digamma_{\mathrm{map}}_{\lambda,\mu}\circ\digamma_{\mathrm{map}}_{\lambda',\mu'}=\digamma_{\mathrm{map}}_{\lambda+\lambda'\mu,\mu\mu'}$, forming $\mathbb{C}\rtimes\mathbb{C}^{\times}$. The orbits are $\{0\}$, $\mathbb{C}^{\times}Q_{\mathrm{nil}}$, and the fibers $\{Q:Q_+=c\}$ for $c\in\mathbb{C}^{\times}$. The derivations are
$$
\delta(Q_{\mathrm{id}})=\beta Q_{\mathrm{nil}},\qquad
\delta(Q_{\mathrm{nil}})=dQ_{\mathrm{nil}},
\qquad \beta,d\in\mathbb{C},
$$
and every derivation is inner, with $\operatorname{ad}_{R}(Q_{\mathrm{id}})=r_-Q_{\mathrm{nil}}$ and $\operatorname{ad}_{R}(Q_{\mathrm{nil}})=-r_+Q_{\mathrm{nil}}$. Hence $\operatorname{Der}(\mathcal{D})\cong\mathcal{D}$ as Lie algebras, with $[Q_{\mathrm{id}},Q_{\mathrm{nil}}]=-Q_{\mathrm{nil}}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\digamma_{\mathrm{map}}_{\lambda,\mu}$ | the automorphism fixing $Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}}$ and scaling $Q_{\mathrm{nil}}\mapsto\mu Q_{\mathrm{nil}}$ |
| $\mathbb{C}\rtimes\mathbb{C}^{\times}$ | the automorphism group, with composition $(\lambda,\mu)(\lambda',\mu')=(\lambda+\lambda'\mu,\mu\mu')$ |
| $\mathbb{C}^{\times}Q_{\mathrm{nil}}$ | orbit of a nonzero nilpotent |
| $\delta(Q_{\mathrm{id}})=\beta Q_{\mathrm{nil}}$, $\delta(Q_{\mathrm{nil}})=dQ_{\mathrm{nil}}$ | the general derivation |
| $\operatorname{ad}_{R}$ | the inner derivation $Q\mapsto RQ-QR$ |
| $[Q_{\mathrm{id}},Q_{\mathrm{nil}}]=-Q_{\mathrm{nil}}$ | the Lie bracket on $\operatorname{Der}(\mathcal{D})\cong\mathcal{D}$ |

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Algebra Axioms of the Duo-Complex Algebra](the-algebra-axioms-of-the-duo-complex-algebra.html), for the centre and the identities.
- [The Idempotents, the Nilpotents and the Zero Divisors of the Duo-Complex Algebra](the-idempotents-the-nilpotents-and-the-zero-divisors-of-the-duo-complex-algebra.html), for the classification of the idempotents and nilpotents.
- [The Operators of the Duo-Complex Algebra](the-operators-of-the-duo-complex-algebra.html), for the commutator.
