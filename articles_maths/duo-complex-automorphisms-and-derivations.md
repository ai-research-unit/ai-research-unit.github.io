# __Duo-Complex Automorphisms and Derivations__

## Introduction

This article computes the algebra automorphisms and the derivations of the duo-complex algebra $\mathcal{D}$, their group structure, the orbits on $\mathcal{D}$, and the inner derivations.

## The Automorphisms

**Every automorphism fixes the character and acts by a shear on the nilpotent coordinate and a nonzero scaling of the nilpotent basis.**

**Theorem (the automorphisms).** The algebra automorphisms of $\mathcal{D}$ are exactly the maps
$$
\phi_{\lambda,\mu}:\mathcal{D}\longrightarrow\mathcal{D},
\qquad
\phi_{\lambda,\mu}(\Pi_{\mathrm{id}})=\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}},
\qquad
\phi_{\lambda,\mu}(\Pi_{\mathrm{nil}})=\mu\Pi_{\mathrm{nil}},
$$
with $\lambda\in\mathbb{C}$ and $\mu\in\mathbb{C}^{\times}$. In coordinates,
$$
\phi_{\lambda,\mu}(Q)
=Q_{\mathrm{id}}\Pi_{\mathrm{id}}+(\lambda Q_{\mathrm{id}}+\mu Q_{\mathrm{nil}})\Pi_{\mathrm{nil}}.
$$

*Proof.* Let $\phi$ be an automorphism. The element $\phi(\Pi_{\mathrm{nil}})$ is nilpotent, hence $\mu\Pi_{\mathrm{nil}}$ for some $\mu\in\mathbb{C}$; bijectivity forces $\mu\neq0$. The element $\phi(\Pi_{\mathrm{id}})$ is an idempotent, hence by *The Idempotents, the Nilpotents and the Zero Divisors of the Duo-Complex Algebra* it is either $0$ or $\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}}$; bijectivity excludes $0$. The induced map must preserve the two mixed relations:
$$
0=\phi(\Pi_{\mathrm{id}}\Pi_{\mathrm{nil}})=\phi(\Pi_{\mathrm{id}})\phi(\Pi_{\mathrm{nil}}),
\qquad
\phi(\Pi_{\mathrm{nil}})=\phi(\Pi_{\mathrm{nil}}\Pi_{\mathrm{id}})=\phi(\Pi_{\mathrm{nil}})\phi(\Pi_{\mathrm{id}}),
$$
and these hold for the displayed pairs:
$$
(\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}})(\mu\Pi_{\mathrm{nil}})=0,\qquad
(\mu\Pi_{\mathrm{nil}})(\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}})=\mu\Pi_{\mathrm{nil}}.
$$
Conversely, the displayed formula is linear and preserves the basis relations, hence is an algebra homomorphism; its matrix in the Peirce basis is $\begin{pmatrix}1&0\\ \lambda&\mu\end{pmatrix}$, invertible because $\mu\neq0$. ∎

**Corollary (the character is fixed).** Every automorphism fixes the character:
$$
\chi(\phi_{\lambda,\mu}(Q))=Q_{\mathrm{id}}=\chi(Q).
$$

## The Automorphism Group

**The automorphism group is the affine group of the line, of complex dimension two.**

**Theorem (the group law).** The composition of two automorphisms is
$$
\phi_{\lambda,\mu}\circ\phi_{\lambda',\mu'}
=\phi_{\lambda+\lambda'\mu,\ \mu\mu'}.
$$
Thus
$$
\operatorname{Aut}(\mathcal{D})
=\left\{\begin{pmatrix}1&0\\ \lambda&\mu\end{pmatrix}:\lambda\in\mathbb{C},\ \mu\in\mathbb{C}^{\times}\right\}
\cong\mathbb{C}\rtimes\mathbb{C}^{\times},
$$
with $\mathbb{C}^{\times}$ acting on $\mathbb{C}$ by multiplication.

*Proof.* Apply $\phi_{\lambda,\mu}$ to the images under $\phi_{\lambda',\mu'}$:
$$
\Pi_{\mathrm{id}}\longmapsto\Pi_{\mathrm{id}}+\lambda'\Pi_{\mathrm{nil}}
\longmapsto\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}}+\lambda'\mu\Pi_{\mathrm{nil}},
$$
and $\Pi_{\mathrm{nil}}\mapsto\mu'\Pi_{\mathrm{nil}}\mapsto\mu\mu'\Pi_{\mathrm{nil}}$. ∎

**The subgroup of shears.** The automorphisms with $\mu=1$ are the **shears** $\Pi_{\mathrm{id}}\mapsto\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}}$, $\Pi_{\mathrm{nil}}\mapsto\Pi_{\mathrm{nil}}$; they form the additive group $\mathbb{C}$. The automorphisms with $\lambda=0$ scale the nilpotent basis and form $\mathbb{C}^{\times}$. The shear subgroup is normal, and the quotient is $\mathbb{C}^{\times}$.

**The matrix group.** In the Peirce basis the automorphism is the lower triangular matrix $\begin{pmatrix}1&0\\ \lambda&\mu\end{pmatrix}$; it is the subgroup of $\mathrm{GL}_2(\mathbb{C})$ fixing the line $\mathbb{C}\Pi_{\mathrm{id}}$ and acting as the identity on the quotient $\mathcal{D}/\mathbb{C}\Pi_{\mathrm{nil}}$.

## The Orbits

**The orbits are the zero, the nonzero nilpotents, and each nonzero fiber of the character.**

**Theorem (the orbits).** Let $\phi_{\lambda,\mu}$ act as above.

1. The orbit of $0$ is $\{0\}$.
2. The orbit of a nonzero nilpotent $Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}$ with $Q_{\mathrm{nil}}\neq0$ is
$$
\mathbb{C}^{\times}\Pi_{\mathrm{nil}}=\{c\Pi_{\mathrm{nil}}:c\in\mathbb{C}^{\times}\},
$$
the nilradical line minus the origin.
3. For $c\in\mathbb{C}^{\times}$ the orbit of any element with $Q_{\mathrm{id}}=c$ is the whole fiber
$$
\{c\Pi_{\mathrm{id}}+w\Pi_{\mathrm{nil}}:w\in\mathbb{C}\}.
$$

*Proof.* The formulas are $\phi_{\lambda,\mu}(Q)=Q_{\mathrm{id}}\Pi_{\mathrm{id}}+(\lambda Q_{\mathrm{id}}+\mu Q_{\mathrm{nil}})\Pi_{\mathrm{nil}}$. The coefficient $Q_{\mathrm{id}}$ is invariant. If $Q_{\mathrm{id}}=0$, then the second coefficient is multiplied by $\mu\in\mathbb{C}^{\times}$, giving the punctured line for $Q_{\mathrm{nil}}\neq0$ and the origin for $Q=0$. If $Q_{\mathrm{id}}=c\neq0$, then for any target coefficient $w\in\mathbb{C}$ choose $\mu=1$ and $\lambda=(w-Q_{\mathrm{nil}})/c$; this shows transitivity on the fiber. ∎

**The quotient by the orbits** is the character line $\mathbb{C}$, with the origin splitting into $\{0\}$ and $\mathbb{C}^{\times}\Pi_{\mathrm{nil}}$ and the nonzero points remaining as the nonzero fibers.

## The Derivations

**Every derivation is determined by two complex numbers, and every derivation is inner.**

**Definition.** A **derivation** of $\mathcal{D}$ is a $\mathbb{C}$-linear map $\delta:\mathcal{D}\to\mathcal{D}$ satisfying the Leibniz rule
$$
\delta(QR)=\delta(Q)R+Q\delta(R).
$$

**Theorem (the derivations).** Every derivation $\delta$ has the form
$$
\delta(\Pi_{\mathrm{id}})=\beta\Pi_{\mathrm{nil}},\qquad
\delta(\Pi_{\mathrm{nil}})=d\Pi_{\mathrm{nil}},
\qquad \beta,d\in\mathbb{C}.
$$
In coordinates,
$$
\delta(Q)=\bigl(\beta Q_{\mathrm{id}}+d Q_{\mathrm{nil}}\bigr)\Pi_{\mathrm{nil}}.
$$
Thus $\operatorname{Der}(\mathcal{D})$ has complex dimension $2$.

*Proof.* Let $\delta(\Pi_{\mathrm{id}})=x_{\mathrm{id}}\Pi_{\mathrm{id}}+x_{\mathrm{nil}}\Pi_{\mathrm{nil}}$ and $\delta(\Pi_{\mathrm{nil}})=y_{\mathrm{id}}\Pi_{\mathrm{id}}+y_{\mathrm{nil}}\Pi_{\mathrm{nil}}$. Apply $\delta$ to $\Pi_{\mathrm{id}}^{2}=\Pi_{\mathrm{id}}$:
$$
x_{\mathrm{id}}\Pi_{\mathrm{id}}+x_{\mathrm{nil}}\Pi_{\mathrm{nil}}
=\delta(\Pi_{\mathrm{id}})\Pi_{\mathrm{id}}+\Pi_{\mathrm{id}}\delta(\Pi_{\mathrm{id}})
=x+x_{\mathrm{id}}\Pi_{\mathrm{id}}.
$$
Comparing coefficients gives $x_{\mathrm{id}}=0$. Apply $\delta$ to $\Pi_{\mathrm{id}}\Pi_{\mathrm{nil}}=0$:
$$
0=\delta(\Pi_{\mathrm{id}})\Pi_{\mathrm{nil}}+\Pi_{\mathrm{id}}\delta(\Pi_{\mathrm{nil}})
=x_{\mathrm{nil}}\Pi_{\mathrm{nil}}\Pi_{\mathrm{nil}}+y_{\mathrm{id}}\Pi_{\mathrm{id}}
=y_{\mathrm{id}}\Pi_{\mathrm{id}},
$$
so $y_{\mathrm{id}}=0$. The remaining relations are then satisfied automatically: $\delta(\Pi_{\mathrm{nil}}\Pi_{\mathrm{id}})=d\Pi_{\mathrm{nil}}=y\Pi_{\mathrm{id}}+\Pi_{\mathrm{nil}}x=y$ since $x$ has no idempotent part, and $\delta(\Pi_{\mathrm{nil}}^{2})=d\Pi_{\mathrm{nil}}^{2}+\Pi_{\mathrm{nil}}d\Pi_{\mathrm{nil}}=0$. Conversely, the displayed formulas define derivations by direct verification. ∎

## The Inner Derivations

**Every derivation is an inner derivation by an element of the algebra.**

**Theorem (inner derivations).** For $R=r_{\mathrm{id}}\Pi_{\mathrm{id}}+r_{\mathrm{nil}}\Pi_{\mathrm{nil}}$, the inner derivation
$$
\operatorname{ad}_{R}(Q)=RQ-QR
$$
satisfies
$$
\operatorname{ad}_{R}(\Pi_{\mathrm{id}})=r_{\mathrm{nil}}\Pi_{\mathrm{nil}},
\qquad
\operatorname{ad}_{R}(\Pi_{\mathrm{nil}})=-r_{\mathrm{id}}\Pi_{\mathrm{nil}}.
$$
Consequently every derivation is inner, and the map
$$
\mathcal{D}\longrightarrow\operatorname{Der}(\mathcal{D}),\qquad R\longmapsto\operatorname{ad}_{R}
$$
is an isomorphism of vector spaces.

*Proof.* Compute:
$$
R\Pi_{\mathrm{id}}-\Pi_{\mathrm{id}}R=R-r_{\mathrm{id}}\Pi_{\mathrm{id}}=r_{\mathrm{nil}}\Pi_{\mathrm{nil}},
$$
and
$$
R\Pi_{\mathrm{nil}}-\Pi_{\mathrm{nil}}R=0-r_{\mathrm{id}}\Pi_{\mathrm{nil}}=-r_{\mathrm{id}}\Pi_{\mathrm{nil}}.
$$
Comparing with the form of a derivation gives $\beta=r_{\mathrm{nil}}$ and $d=-r_{\mathrm{id}}$, so every pair $(\beta,d)$ is produced; the map is injective because the centre is zero and surjective by the two displayed formulas. ∎

**Corollary (the Lie algebra of derivations).** The commutator of inner derivations is inner:
$$
[\operatorname{ad}_{R},\operatorname{ad}_{S}]=\operatorname{ad}_{[R,S]},
$$
and $\operatorname{Der}(\mathcal{D})\cong\mathcal{D}$ as Lie algebras, with bracket
$$
[\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}}]=-\Pi_{\mathrm{nil}}.
$$
This is the two-dimensional nonabelian Lie algebra.

## Summary

The automorphisms of $\mathcal{D}$ are
$$
\phi_{\lambda,\mu}(\Pi_{\mathrm{id}})=\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}},\qquad
\phi_{\lambda,\mu}(\Pi_{\mathrm{nil}})=\mu\Pi_{\mathrm{nil}},
\qquad \lambda\in\mathbb{C},\ \mu\in\mathbb{C}^{\times},
$$
with composition $\phi_{\lambda,\mu}\circ\phi_{\lambda',\mu'}=\phi_{\lambda+\lambda'\mu,\mu\mu'}$, forming $\mathbb{C}\rtimes\mathbb{C}^{\times}$. The orbits are $\{0\}$, $\mathbb{C}^{\times}\Pi_{\mathrm{nil}}$, and the fibers $\{Q:Q_{\mathrm{id}}=c\}$ for $c\in\mathbb{C}^{\times}$. The derivations are
$$
\delta(\Pi_{\mathrm{id}})=\beta\Pi_{\mathrm{nil}},\qquad
\delta(\Pi_{\mathrm{nil}})=d\Pi_{\mathrm{nil}},
\qquad \beta,d\in\mathbb{C},
$$
and every derivation is inner, with $\operatorname{ad}_{R}(\Pi_{\mathrm{id}})=r_{\mathrm{nil}}\Pi_{\mathrm{nil}}$ and $\operatorname{ad}_{R}(\Pi_{\mathrm{nil}})=-r_{\mathrm{id}}\Pi_{\mathrm{nil}}$. Hence $\operatorname{Der}(\mathcal{D})\cong\mathcal{D}$ as Lie algebras, with $[\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}}]=-\Pi_{\mathrm{nil}}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\phi_{\lambda,\mu}$ | the automorphism fixing $\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}}$ and scaling $\Pi_{\mathrm{nil}}\mapsto\mu\Pi_{\mathrm{nil}}$ |
| $\mathbb{C}\rtimes\mathbb{C}^{\times}$ | the automorphism group, with composition $(\lambda,\mu)(\lambda',\mu')=(\lambda+\lambda'\mu,\mu\mu')$ |
| $\mathbb{C}^{\times}\Pi_{\mathrm{nil}}$ | orbit of a nonzero nilpotent |
| $\delta(\Pi_{\mathrm{id}})=\beta\Pi_{\mathrm{nil}}$, $\delta(\Pi_{\mathrm{nil}})=d\Pi_{\mathrm{nil}}$ | the general derivation |
| $\operatorname{ad}_{R}$ | the inner derivation $Q\mapsto RQ-QR$ |
| $[\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}}]=-\Pi_{\mathrm{nil}}$ | the Lie bracket on $\operatorname{Der}(\mathcal{D})\cong\mathcal{D}$ |

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Algebra Axioms of the Duo-Complex Algebra](the-algebra-axioms-of-the-duo-complex-algebra.html), for the centre and the identities.
- [The Idempotents, the Nilpotents and the Zero Divisors of the Duo-Complex Algebra](the-idempotents-the-nilpotents-and-the-zero-divisors-of-the-duo-complex-algebra.html), for the classification of the idempotents and nilpotents.
- [The Operators of the Duo-Complex Algebra](the-operators-of-the-duo-complex-algebra.html), for the commutator.
