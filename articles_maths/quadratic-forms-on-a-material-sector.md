# __Quadratic Forms on a Material Sector__

## Introduction

The forms of the general theory are the restrictions to the material sector $A^{-}$ of the quadratic forms $N$ and $H$ carried by the algebra. This article defines the restrictions and their polar forms, describes the radical and the non-degeneracy of each, records the signature rules, and states the identities that hold when $N$ and $H$ are tied to the algebra's product. It introduces no third form: in the biquaternion instance the four forms of the algebra collapse on the material sector to $H$ and $N$ and their signs, and the general theory treats only the two independent quadratics. The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra (or a finite-dimensional real algebra with involution in the real-type case), viewed as a real vector space. $N$ is a non-degenerate quadratic form on $A$ and $H$ is a positive definite quadratic form on $A$. Their restrictions to $A^{-}$ are written $N^{-}$ and $H^{-}$; when no confusion is possible the superscript is omitted. The polar form of a quadratic form $q$ is $b_q(x,y)=\tfrac12(q(x+y)-q(x)-q(y))$. The forms considered here are the restrictions of forms on $A$; $H$ is positive definite on $A$ while $N$ is in general indefinite; neither is the positive cone $C_+$ of $A$, and $C_+\cap A^{-}=\{0\}$ in a $\mathrm{C}^{*}$-algebra. The material sector carries no cone of its own; a form of signature $(p,q)$ with $q>0$ is indefinite, not positive.

## Restrictions and Polar Forms

**Definition.** The **material norm** and the **material definite form** are the restrictions
$$
N^{-}=N|_{A^{-}},\qquad H^{-}=H|_{A^{-}},
$$
with polar forms $b_{N^{-}}$ and $b_{H^{-}}$ obtained by restricting the polar forms of $N$ and $H$.

**Proposition.** The polar form of a restriction is the restriction of the polar form: $b_{N^{-}}(x,y)=b_N(x,y)$ for $x,y\in A^{-}$, and similarly for $H$. If $2$ is invertible in $\mathbb R$, the quadratic map $q\mapsto b_q$ is a bijection between the quadratic forms on $A^{-}$ and the symmetric bilinear forms on $A^{-}$.

*Proof.* The polarisation formula uses only the vector-space structure and the restriction, so it commutes with restriction; the bijection is [Quadratic Forms and Polarisation](quadratic-forms-and-polarisation.html), §*The Polar Form*.

**Remark (invariant forms and the bracket).** The forms $N$ and $H$ are carried by the algebra and its product; they are not constructed from the commutator bracket, and their polar forms need not be invariant under the adjoint action. In finite dimension the invariant symmetric bilinear forms on a reductive material algebra form a space of dimension $r+\frac{d(d+1)}{2}$, where $r$ is the number of simple ideals of the derived algebra and $d=\dim\mathfrak z$; for $\mathfrak u(2)$ the space is two-dimensional, spanned by $\operatorname{tr}(XY)$ and $\operatorname{tr}X\operatorname{tr}Y$, and the Killing form is the combination $4\operatorname{tr}(XY)-2\operatorname{tr}X\operatorname{tr}Y$ with radical the centre. In the biquaternion instance the polar forms on $\mathbb B_{\Phi}$ are
$$
b_{H^{-}}(X,Y)=-\tfrac12\operatorname{tr}(XY),\qquad
b_{N^{-}}(X,Y)=-\tfrac12\operatorname{tr}(XY)+\tfrac12\operatorname{tr}X\operatorname{tr}Y,
$$
which are invariant symmetric forms, and $K=-4(b_{H^{-}}+b_{N^{-}})$; this is an instance check, not a general identity. The invariant forms, their non-degeneracy conditions and the Casimir are in [Invariant Forms and the Casimir of a Material Lie Algebra](invariant-forms-and-the-casimir-of-a-material-lie-algebra.html).

**The radical.** The radical of $N^{-}$ is
$$
\operatorname{rad}(N^{-})=\{x\in A^{-}:b_N(x,y)=0\ \text{for all}\ y\in A^{-}\}=A^{-}\cap (A^{-})^{\perp_N}.
$$
$N^{-}$ is non-degenerate exactly when this intersection is zero. $H^{-}$ is non-degenerate because $H$ is positive definite. The radical of $N^{-}$ may be non-zero even when $N$ is non-degenerate on $A$: non-degeneracy of the ambient form does not pass to a subspace unless the subspace is non-degenerate for the polar form.

**The orthogonality.** The $N$-orthogonal complement of $A^{-}$ in $A$ is $(A^{-})^{\perp_N}$; if $A^{-}$ is non-degenerate, then $A=A^{-}\oplus(A^{-})^{\perp_N}$. The complement need not be $A^{+}$ unless the involution is compatible with $N$ in the sense that $A^{+}$ and $A^{-}$ are $N$-orthogonal. In the biquaternion instance the sectors are orthogonal for $\operatorname{Re}N$ only: $b_N(A^{+},A^{-})\subseteq i\mathbb R$ and $b_N(e_t,ie_t)=i\neq0$, so they are not $N$-orthogonal for the complex-valued $N$ ([The Orthogonality of the Two Sectors](the-orthogonality-of-the-two-sectors.html)).

## Signatures and the Orthogonal Decomposition

Let $m=\dim_{\mathbb R}A^{-}$ and let $r=\dim\operatorname{rad}(N^{-})$. By Sylvester's law of inertia, on a complement of the radical with an $N^{-}$-orthogonal basis,
$$
N^{-}(x)=\sum_{i=1}^{p}x_i^{2}-\sum_{j=1}^{q}x_j^{2},\qquad p+q=m-r,
$$
with $(p,q)$ the inertia of $N^{-}$. The signature is $p-q$. The definite form $H^{-}$ has inertia $(m,0)$. The orthogonal decomposition, the hyperbolic planes, the Witt index and the classification of the real forms are in [The Signature and the Orthogonal Decomposition](the-signature-and-the-orthogonal-decomposition.html).

**The two forms together.** When both forms are non-degenerate, the operator $(H^{-})^{-1}N^{-}$ is $H^{-}$-self-adjoint, so the pair is simultaneously diagonalisable over $\mathbb R$ in an $H$-orthogonal basis; the single orthogonal decomposition is the one adapted to $H$. The general identities that recover coordinates from $H$ and $N$ hold only in the presence of a chosen decomposition of $A^{-}$ compatible with the algebra; the biquaternion identities $H(\tilde Q)=q'_t{}^2+|\vec q|^{2}$, $N(\tilde Q)=-q'_t{}^2+|\vec q|^{2}$ and $H\pm N=2|\vec q|^{2},2q'_t{}^2$ are instances of that situation.

## The Four Forms of the Biquaternion Instance

On $A=\mathbb B$ and $\sigma={}^{*}$, the four forms of the algebra restrict to $A^{-}$ as
$$
H(\tilde Q)=q'_t{}^2+|\vec q|^{2},\qquad
P(\tilde Q)=-H(\tilde Q),\qquad
N(\tilde Q)=-q'_t{}^2+|\vec q|^{2},\qquad
\mathrm{Kr}(\tilde Q)=-N(\tilde Q).
$$
Thus $P=-H$ and $\mathrm{Kr}=-N$ on the material sector. The general theory does not assume the existence of $P$ or $\mathrm{Kr}$: it starts with $N$ and $H$, and the collapse of the fourth form to $\pm N$ is a property of the biquaternion (and more generally of a quadratic algebra with a second involution). The general discussion of the Krein companion is [The Krein Form and the Fundamental Symmetry](the-krein-form-and-the-fundamental-symmetry.html).

## Multiplicativity and Definiteness

When $N$ is an algebra norm, it is multiplicative, $N(xy)=N(x)N(y)$. In the division and central simple cases its zero set on $A$ is the set of non-invertible elements; in a product algebra such as the split-biquaternion algebra the norm can be anisotropic while the algebra has zero divisors, so the zero set need not coincide with the non-units. Its restriction $N^{-}$ is the criterion of regularity used in the strata: $x\in A^{-}$ is regular exactly when $N^{-}(x)\neq0$. The definite form $H$ is not in general multiplicative; it carries the Euclidean topology and the norm but not the invertibility criterion. The separation of the two roles is stated in the lead and developed in [The Definite and Indefinite Forms of a Material Sector](the-definite-and-indefinite-forms-of-a-material-sector.html).

## Summary

The material forms are the restrictions $N^{-}=N|_{A^{-}}$ and $H^{-}=H|_{A^{-}}$ with their restricted polar forms. $H^{-}$ is positive definite and non-degenerate; $N^{-}$ may be degenerate, with radical $A^{-}\cap (A^{-})^{\perp_N}$. In an orthogonal basis $N^{-}$ has inertia $(p,q)$ and $H^{-}$ has inertia $(m,0)$. On the biquaternion material sector the four forms collapse to $H$, $P=-H$, $N$ and $\mathrm{Kr}=-N$; the general theory uses only the two independent quadratics $N$ and $H$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $N^{-},H^{-}$ | restrictions of $N,H$ to $A^{-}$ |
| $b_q$ | polar form of the quadratic form $q$ |
| $\operatorname{rad}(N^{-})$ | radical of $N^{-}$ on $A^{-}$ |
| $(p,q)$ | inertia of $N^{-}$ in an orthogonal basis |
| $P,\mathrm{Kr}$ | the plain and Krein forms of the biquaternion instance |

## Further Reading

- [Quadratic Forms and Polarisation](quadratic-forms-and-polarisation.html). Quadratic forms, polar forms, diagonalisation and Sylvester's law.
- [Bilinear Forms](bilinear-forms.html). Bilinear forms, Gram matrices and radicals.
- [The Indefinite Case and the Signature](the-indefinite-case-and-the-signature.html). Indefinite forms, signature and the biquaternion caution.
- [The Definite and Indefinite Forms of a Material Sector](the-definite-and-indefinite-forms-of-a-material-sector.html). The pair $(H^{-},N^{-})$ and its sign table.
