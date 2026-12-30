# __The Material Layer at a Declared Axis: The Plane, the Two Rays and the Cartan Subalgebra__

## Introduction

A declared axis $\vec u_{\mathrm r}$ is a real unit pure element, $\vec u_{\mathrm r}^{2}=-e_t$. It fixes the Hermitian involution $S=i\vec u_{\mathrm r}$ and the declared context $\mathbb{A}_{\vec u_{\mathrm r}}=\mathbb C e_t\oplus\mathbb C(i\vec u_{\mathrm r})$. The context is complex-linear and two-dimensional over $\mathbb C$; over $\mathbb R$ it splits into two planes, one in each sector, and the plane in the material sector is the object of this article.

**Question.** What is $\mathbb{A}_{\vec u_{\mathrm r}}\cap\mathbb B_\Phi$, what does the norm do on it, which of its elements are $N$-null, and what is its place in the material Lie algebra?

**Answer.** $\mathcal M_{\vec u_{\mathrm r}}:=\mathbb{A}_{\vec u_{\mathrm r}}\cap\mathbb B_\Phi=\operatorname{span}_{\mathbb R}\{ie_t,\vec u_{\mathrm r}\}$: a real two-plane, abelian, on which $B^{2}=b^{2}$ and $N=-a^{2}+b^{2}$ of inertia $(1,1)$; its $N$-null set is the four rays $\pm\tfrac12(ie_t\mp\vec u_{\mathrm r})=\pm i\tilde\Pi_{\mathrm{id},\pm\pm}$, the two null rays of the declared axis and their negatives; and it is a Cartan subalgebra of $\mathbb B_\Phi\cong\mathfrak u(2)$. The family $\{\mathcal M_{\vec u_{\mathrm r}}\}$ is indexed by the axis family $\mathbb{RP}^{2}$.

## The Split of a Context into Two Planes

**Definition.** For a declared axis $\vec u_{\mathrm r}$,
$$
\mathcal H_{\vec u_{\mathrm r}}:=\mathbb A_{\vec u_{\mathrm r}}\cap\mathbb B_\Psi,
\qquad
\mathcal M_{\vec u_{\mathrm r}}:=\mathbb A_{\vec u_{\mathrm r}}\cap\mathbb B_\Phi .
$$
The first is the **Hermitian plane** of the context — the plane that contains the state segment — and the second is the **material layer**.

**Theorem (the two planes).** With $\vec u_{\mathrm r}$ a real unit pure element,
$$
\mathcal H_{\vec u_{\mathrm r}}=\operatorname{span}_{\mathbb R}\{e_t,i\vec u_{\mathrm r}\},
\qquad
\mathcal M_{\vec u_{\mathrm r}}=\operatorname{span}_{\mathbb R}\{ie_t,\vec u_{\mathrm r}\},
\qquad
\mathbb A_{\vec u_{\mathrm r}}=\mathcal H_{\vec u_{\mathrm r}}\oplus\mathcal M_{\vec u_{\mathrm r}} .
$$
*Proof.* An element of the context is $c_1e_t+c_2(i\vec u_{\mathrm r})$ with $c_1,c_2\in\mathbb C$. Since $(i\vec u_{\mathrm r})^{*}=i\vec u_{\mathrm r}$ and $e_t^{*}=e_t$, the star acts on the two coefficients by conjugation and leaves both generators fixed; so the Hermitian part is $c_1,c_2\in\mathbb R$ and the anti-Hermitian part is $c_1,c_2\in i\mathbb R$: $ia\,e_t+ic\,(i\vec u_{\mathrm r})=ia\,e_t-c\,\vec u_{\mathrm r}$ with $a,c\in\mathbb R$. The sum is direct because $\mathbb B=\mathbb B_\Psi\oplus\mathbb B_\Phi$.

**Corollary (the switch of the two planes).** $i\mathcal H_{\vec u_{\mathrm r}}=\mathcal M_{\vec u_{\mathrm r}}$ and $i\mathcal M_{\vec u_{\mathrm r}}=\mathcal H_{\vec u_{\mathrm r}}$, and $\mathbb A_{\vec u_{\mathrm r}}=\mathbb C\cdot\mathcal M_{\vec u_{\mathrm r}}=\mathcal M_{\vec u_{\mathrm r}}\oplus i\mathcal M_{\vec u_{\mathrm r}}$.
*Proof.* $i\cdot\operatorname{span}_{\mathbb R}\{e_t,i\vec u_{\mathrm r}\}=\operatorname{span}_{\mathbb R}\{ie_t,-\vec u_{\mathrm r}\}=\mathcal M_{\vec u_{\mathrm r}}$ and back; $\mathbb C\cdot\mathcal M=\mathcal M+i\mathcal M=\mathcal M\oplus\mathcal H=\mathbb A$.

**Remark (the layer determines the context).** By the corollary a material layer and its context determine one another; the map $\vec u_{\mathrm r}\mapsto\mathcal M_{\vec u_{\mathrm r}}$ loses only the sign of $\vec u_{\mathrm r}$, since $\mathcal M_{-\vec u_{\mathrm r}}=\mathcal M_{\vec u_{\mathrm r}}$. The index set of the layers is therefore the projective plane $\mathbb{RP}^{2}$, the index set of the axes.

**Remark (what the layer is not).** $\mathcal M_{\vec u_{\mathrm r}}$ is a real two-plane of the complex line $\mathbb A_{\vec u_{\mathrm r}}$, with $\mathbb C\cdot\mathcal M_{\vec u_{\mathrm r}}=\mathbb A_{\vec u_{\mathrm r}}$. It is not a complex subspace: multiplication by the central $i$ carries it to $\mathcal H_{\vec u_{\mathrm r}}$ and not to itself. It carries no complex structure of its own, and it is not an ideal of $\mathbb B$.

## The Norm on the Layer

**Proposition (the two predicates).** For $\tilde Q=a\,ie_t+b\,\vec u_{\mathrm r}$ with $a,b\in\mathbb R$,
$$
Q_t=ia,\qquad \vec Q=b\,\vec u_{\mathrm r},\qquad B^{2}=b^{2},\qquad N(\tilde Q)=-a^{2}+b^{2}.
$$
The restriction $N|_{\mathcal M}=-a^{2}+b^{2}$ has real inertia $(1,1)$; the restriction $N|_{\mathcal H}=t^{2}-s^{2}$ to $y=te_t+s(i\vec u_{\mathrm r})$ has the same inertia, and $N(iX)=-N(X)$ exchanges them.
*Proof.* $\vec Q=b\,\vec u_{\mathrm r}$ is a real vector of length $\lvert b\rvert$, so $B^{2}=\vec Q\cdot\vec Q=b^{2}$; $Q_t=ia$, so $Q_t^{2}=-a^{2}$; hence $N=Q_t^{2}+B^{2}=-a^{2}+b^{2}$. On $\mathcal H$, $\vec Q=s\,i\vec u_{\mathrm r}$ gives $B^{2}=-s^{2}$ and $N=t^{2}-s^{2}$.

**Remark (sign).** $N$ is indefinite on both planes and vanishes on non-zero elements of each; neither plane is a positive cone, and $\mathcal M_{\vec u_{\mathrm r}}\cap\mathbb B_\Psi=\{0\}$, so the positive cone of the algebra meets the layer only at $0$.

## The Two Null Rays and Their Negatives

**Theorem (the null set of the layer).** The $N$-null elements of $\mathcal M_{\vec u_{\mathrm r}}$ are
$$
\mathcal M_{\vec u_{\mathrm r}}\cap\mathcal N_\Phi=\{\pm\tfrac12(ie_t-\vec u_{\mathrm r}),\ \pm\tfrac12(ie_t+\vec u_{\mathrm r})\}
=\{\pm i\tilde\Pi_{\mathrm{id},++},\ \pm i\tilde\Pi_{\mathrm{id},--}\},
$$
that is, the four rays $a(ie_t\pm\vec u_{\mathrm r})$, $a\in\mathbb R^\times$, solved by $|a|=|b|$: two future rays ($q'_t=\tfrac12>0$) and their two negatives.
*Proof.* $N=-a^{2}+b^{2}=0$ gives $b=\pm a$; $\tfrac12(ie_t-\vec u_{\mathrm r})=\tfrac12(ie_t-i^{2}\vec u_{\mathrm r})=i\cdot\tfrac12(e_t+i\vec u_{\mathrm r})=i\tilde\Pi_{\mathrm{id},++}$, and $\tfrac12(ie_t+\vec u_{\mathrm r})=i\tilde\Pi_{\mathrm{id},--}$. The two future rays are those of [One Axis in the Two Sectors](one-axis-in-the-two-sectors-projectors-and-null-rays.html): anti-Hermitian, $N$-null, of trace $i$, with $q'_t=\tfrac12$ and $\vec q=\mp\tfrac12\vec u_{\mathrm r}$.

**Remark (no idempotent, no ray that is a state).** $\mathbb B_\Phi$ has no non-zero idempotent: from $e^{2}=e$ and $e^{*}=-e$ one gets $e^{2}=e^{*}=(-e)^{2}=e$, so $e=-e$ and $e=0$. The rays of the layer are $i$ times projectors, not projectors; they are the same datum read in the two sectors.

## The Layer Is Abelian and the Product Leaves It

**Proposition (commutativity).** For $\tilde Q=a\,ie_t+b\,\vec u_{\mathrm r}$ and $\tilde Q'=a'\,ie_t+b'\,\vec u_{\mathrm r}$,
$$
[\tilde Q,\tilde Q']=0,\qquad
\tilde Q\tilde Q'=-(aa'+bb')e_t+i(ab'+ba')\,\vec u_{\mathrm r}\in\mathcal H_{\vec u_{\mathrm r}} .
$$
*Proof.* $(ie_t)^{2}=-e_t$, $(ie_t)\vec u_{\mathrm r}=\vec u_{\mathrm r}(ie_t)=i\vec u_{\mathrm r}$, $\vec u_{\mathrm r}^{2}=-e_t$, so
$$
\tilde Q\tilde Q'=-(aa'+bb')\,e_t+i(ab'+ba')\,\vec u_{\mathrm r},
\qquad
\tilde Q'\tilde Q=-(aa'+bb')\,e_t+i(a'b+b'a)\,\vec u_{\mathrm r},
$$
and the two right-hand sides coincide because $ab'+ba'=a'b+b'a$.

**Corollary (the symmetric product is a form on the layer).** The symmetrized product $\tilde Q\bullet\tilde Q'=\tfrac12(\tilde Q\tilde Q'+\tilde Q'\tilde Q)$ sends $\mathcal M_{\vec u_{\mathrm r}}\times\mathcal M_{\vec u_{\mathrm r}}$ into $\mathcal H_{\vec u_{\mathrm r}}$ and vanishes nowhere except at the origin: $\tilde Q^{2}=-(a^{2}+b^{2})e_t+2ab\,(i\vec u_{\mathrm r})$.

**Remark.** This is one instance of the sector rule $[\mathbb B_\Phi,\mathbb B_\Phi]\subset\mathbb B_\Phi$, $\mathbb B_\Phi\bullet\mathbb B_\Phi\subset\mathbb B_\Psi$; on the layer the alternating part vanishes identically and the layer is therefore abelian of real dimension two.

## The Cartan Subalgebra

**Theorem (the centraliser of a layer element).** Let $\tilde Q=a\,ie_t+b\,\vec u_{\mathrm r}$ with $a,b\in\mathbb R$, $b\neq0$. Then $C_{\mathbb B_\Phi}(\tilde Q)=\mathcal M_{\vec u_{\mathrm r}}$.
*Proof.* $\tilde Q$ is not scalar (its vector part is $b\vec u_{\mathrm r}\neq0$) and has two distinct eigenvalues $i(a\mp b)$; its centraliser in $\mathbb B$ is therefore the commutative two-dimensional algebra $\mathbb C[\tilde Q]=\operatorname{span}_{\mathbb C}\{e_t,\tilde Q\}=\mathbb A_{\vec u_{\mathrm r}}$ (the centraliser of a non-scalar element), and intersecting with $\mathbb B_\Phi$ gives $\mathcal M_{\vec u_{\mathrm r}}$ by the theorem on the two planes.

**Theorem (the layer is a Cartan subalgebra).** $\mathcal M_{\vec u_{\mathrm r}}$ is a Cartan subalgebra of $\mathbb B_\Phi\cong\mathfrak u(2)$: abelian, equal to its own normaliser, of real dimension two, so of rank two.
*Proof.* The layer is abelian by the proposition and of real dimension two. If $X=\alpha\,ie_t+\vec w\in\mathbb B_\Phi$ commutes with the layer, it commutes with $\vec u_{\mathrm r}$; the centraliser of the non-scalar Hermitian element $i\vec u_{\mathrm r}$ in $\mathbb B$ is $\mathbb A_{\vec u_{\mathrm r}}$, so $X\in\mathbb A_{\vec u_{\mathrm r}}\cap\mathbb B_\Phi=\mathcal M_{\vec u_{\mathrm r}}$; the layer is its own centraliser in $\mathbb B_\Phi$. If $X$ normalises the layer, then $[X,\vec u_{\mathrm r}]=2\,\vec w\times\vec u_{\mathrm r}\in\operatorname{span}\{\vec u_{\mathrm r}\}$; a vector perpendicular to $\vec u_{\mathrm r}$, it must vanish, so $\vec w\parallel\vec u_{\mathrm r}$ and $X\in\mathcal M_{\vec u_{\mathrm r}}$. In the compact algebra $\mathfrak u(2)$ a Cartan subalgebra is a maximal abelian subalgebra, and the layer is one, of rank two.

**Theorem (the family of the Cartan subalgebras).** The map $\vec u_{\mathrm r}\mapsto\mathcal M_{\vec u_{\mathrm r}}$ is a bijection from the sphere of unit pure elements modulo sign, that is from $\mathbb{RP}^{2}$, onto the set of Cartan subalgebras of $\mathbb B_\Phi$. For two axes, $\mathcal M_{\vec u}\cap\mathcal M_{\vec v}=i\mathbb R e_t$ whenever $\vec v\neq\pm\vec u$.
*Proof.* $\mathbb B_\Phi=\mathbb R(ie_t)\oplus\mathbb R^{3}$, with centre $\mathbb R\,ie_t$ and commutator $[\vec v,\vec w]=2\,\vec v\times\vec w$ on $\mathbb R^{3}$. Let $\mathfrak h$ be a Cartan subalgebra, i.e. a maximal abelian subalgebra. Its projection to $\mathbb R^{3}$ is abelian; two linearly independent vectors of $\mathbb R^{3}$ do not commute, so that projection has dimension at most one, and it is not zero (otherwise $\mathfrak h\subset\mathbb R\,ie_t$). So the projection is a line $\mathbb R\vec v$ with $\vec v\neq0$, the kernel of the projection is the centre, and $\mathfrak h=\mathbb R\,ie_t\oplus\mathbb R\vec v$. Conversely every such space is maximal abelian: if $X=\alpha\,ie_t+\vec w$ commutes with $\vec v$, then $\vec w\times\vec v=0$ and $\vec w\in\mathbb R\vec v$. Normalising $\vec v$ to the unit $\vec u_{\mathrm r}$, $\mathfrak h=\mathcal M_{\vec u_{\mathrm r}}$, and $\vec v$ and $-\vec v$ give the same line: the family is indexed by the lines of $\mathbb R^{3}$, that is by $\mathbb{RP}^{2}$. The intersection $\mathcal M_{\vec u}\cap\mathcal M_{\vec v}=\mathbb R\,ie_t\oplus(\mathbb R\vec u\cap\mathbb R\vec v)$ is the centre when the directions are not parallel.

**Remark (the Cartan subalgebra of the Cartan article).** At $\vec u_{\mathrm r}=\vec e_z$ the layer is $\operatorname{span}_{\mathbb R}\{ie_t,\vec e_z\}$, the diagonal torus $\mathfrak h$ of [The Cartan Subalgebras, the Roots and the Real Forms of a Material Lie Algebra](the-cartan-subalgebras-the-roots-and-the-real-forms-of-a-material-lie-algebra.html), with $\mathsf M_2(ie_t)=iI$ and $\mathsf M_2(\vec e_z)=\operatorname{diag}(-i,i)$. That article writes the member at the direction $\vec e_z$; the family over the axes is the present object.

## Summary

- $\mathcal M_{\vec u_{\mathrm r}}=\mathbb A_{\vec u_{\mathrm r}}\cap\mathbb B_\Phi=\operatorname{span}_{\mathbb R}\{ie_t,\vec u_{\mathrm r}\}$; $\mathbb A_{\vec u_{\mathrm r}}=\mathcal H_{\vec u_{\mathrm r}}\oplus\mathcal M_{\vec u_{\mathrm r}}$ and $i$ exchanges the two planes.
- On the layer $B^{2}=b^{2}$ and $N=-a^{2}+b^{2}$, of inertia $(1,1)$; the layer is abelian and the product of two of its elements lands in $\mathcal H_{\vec u_{\mathrm r}}$.
- The $N$-null set of the layer is the four rays $\pm i\tilde\Pi_{\mathrm{id},\pm\pm}$: the two null rays of the declared axis and their negatives.
- The layer is a Cartan subalgebra of $\mathbb B_\Phi\cong\mathfrak u(2)$; the family of the layers is the axis family $\mathbb{RP}^{2}$, and two different layers share exactly the centre $i\mathbb R e_t$.
- The Cartan subalgebra of the material Lie algebra in the corpus is the member of this family at $\vec u_{\mathrm r}=\vec e_z$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\vec u_{\mathrm r}$ | a declared axis: real, unit, pure |
| $\mathbb A_{\vec u_{\mathrm r}}$ | the declared context $\mathbb C e_t\oplus\mathbb C(i\vec u_{\mathrm r})$ |
| $\mathcal H_{\vec u_{\mathrm r}}$ | $\mathbb A_{\vec u_{\mathrm r}}\cap\mathbb B_\Psi=\operatorname{span}_{\mathbb R}\{e_t,i\vec u_{\mathrm r}\}$ |
| $\mathcal M_{\vec u_{\mathrm r}}$ | $\mathbb A_{\vec u_{\mathrm r}}\cap\mathbb B_\Phi=\operatorname{span}_{\mathbb R}\{ie_t,\vec u_{\mathrm r}\}$; $\tilde Q=a\,ie_t+b\,\vec u_{\mathrm r}$ |
| $\mathcal N_\Phi$ | the $N$-null cone of $\mathbb B_\Phi$ |
| $\tilde\Pi_{\mathrm{id},\pm\pm}$ | the two projectors $\tfrac12(e_t\pm i\vec u_{\mathrm r})$ |
| $C_{\mathbb B_\Phi}(\tilde Q)$ | the centraliser in the material sector |

## Further Reading

- [One Axis in the Two Sectors: The Projectors and the Null Rays](one-axis-in-the-two-sectors-projectors-and-null-rays.html), the null rays and the switch between the sectors.
- [The Reduced Material Theory on Biquaternions: A Declared Axis and Its Material Layer](the-reduced-material-theory-on-biquaternions-a-declared-axis-and-its-material-layer.html), the section lead.
- [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html), the sector and its forms.
- [The Cartan Subalgebras, the Roots and the Real Forms of a Material Lie Algebra](the-cartan-subalgebras-the-roots-and-the-real-forms-of-a-material-lie-algebra.html), the Cartan subalgebra $\mathfrak h=\operatorname{span}_{\mathbb R}\{ie_t,\vec e_z\}$.
- [The Centraliser in the Biquaternion Algebra](the-centraliser-in-the-biquaternion-algebra.html), the centraliser of a general element.
- [The Two Sectors and Informational-Material Relations on Biquaternions](the-two-sectors-and-informational-material-relations-on-biquaternions.html), the comparison series.
- [Material Theory on Reduced Biquaternions: The Material Sector, Forms and Strata](material-theory-on-reduced-biquaternions-the-material-sector-forms-and-strata.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
