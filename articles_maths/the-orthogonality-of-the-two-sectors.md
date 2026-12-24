# __The Orthogonality of the Two Sectors__

## Introduction

If the involution is an isometry of a quadratic form, the two sectors are orthogonal for its polar form. For the positive definite form $H$ the check is two lines; for the norm $N$ the same computation gives $A^{+}\perp_{N}A^{-}$ when $N$ is real-valued and $\sigma$-invariant, and in a complex-valued instance with the matching conjugation it gives a weaker statement: the two sectors are orthogonal for the real part of $N$ but not for $N$, with the cross polar values purely imaginary. It is in [Foundations of Informational-Material Theory: The Common Setting](foundations-of-informational-material-theory.html). This article states the two lemmas, the failure without the invariance, the additivity of dimensions and inertias across the orthogonal sum, and the biquaternion comparison.

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{\pm}$ are the sectors, $N$ is a non-degenerate quadratic form on $A$ and $H$ is a positive definite quadratic form on $A$. The polar form of a quadratic form $q$ is $b_{q}(x,y)=\tfrac12(q(x+y)-q(x)-q(y))$.

## The Two Lemmas

**Proposition (the orthogonal decomposition).** Assume (H-iso): $H(\sigma x,\sigma y)=H(x,y)$ for all $x,y\in A$. Then $A^{+}\perp_{H}A^{-}$, and
$$
A=A^{+}\oplus_{H}A^{-}
$$
is an orthogonal sum of two positive definite subspaces; in particular $H=H^{+}\oplus H^{-}$ and $\dim A=\dim A^{+}+\dim A^{-}$.

*Proof.* Let $x\in A^{+}$ and $y\in A^{-}$. Then $\sigma x=x$ and $\sigma y=-y$, so
$$
H(x,y)=H(\sigma x,\sigma y)=H(x,-y)=-H(x,y),
$$
hence $H(x,y)=0$. The restriction of a positive definite form to a subspace is positive definite, so both summands are positive definite and non-degenerate, and the dimensions add because $A=A^{+}\oplus A^{-}$ as vector spaces. $\square$

**Proposition (the orthogonal decomposition for $N$).** Assume $N$ is real-valued and (N-iso) holds: $N(\sigma x)=N(x)$ for all $x\in A$. Then $A^{+}\perp_{N}A^{-}$. If in addition $N$ is non-degenerate, then the restrictions $N^{+}$ and $N^{-}$ are non-degenerate and
$$
\operatorname{inertia}(N)=\operatorname{inertia}(N^{+})+\operatorname{inertia}(N^{-}).
$$

*Proof.* For $x\in A^{+}$ and $y\in A^{-}$ one has $\sigma(x+y)=x-y$ and hence $N(x+y)=N(x-y)$. Writing the polarity,
$$
N(x)+2b_{N}(x,y)+N(y)=N(x)-2b_{N}(x,y)+N(y),
$$
so $4b_{N}(x,y)=0$ and, since $2$ is invertible in $\mathbb R$, $b_{N}(x,y)=0$. Thus $A^{+}\perp_{N}A^{-}$. If $N$ is non-degenerate and $v\in A^{+}$ lies in the radical of $N^{+}$, then $b_{N}(v,w)=0$ for all $w\in A^{+}$ by assumption and for all $w\in A^{-}$ by orthogonality, hence $v\in\operatorname{rad}(N)=\{0\}$; the same for $A^{-}$. The inertia of an orthogonal sum of non-degenerate forms is the sum of the inertias by Sylvester's law. $\square$

In both lemmas the invariance is a hypothesis on the form, not a consequence of $\sigma$ being an involution. The positive definite form $H$ and the algebra norm $N$ of the quadratic instances are $\sigma$-invariant, but a general pair $(N,H)$ need not be.

## The Complex Case and the Failure of Orthogonality

**Proposition (the complex-valued case).** Suppose $N$ is complex-valued and satisfies $N(\sigma x)=\overline{N(x)}$ for all $x\in A$. Then $N$ is real on each sector, $\operatorname{Re}N$ is a real-valued quadratic form invariant under $\sigma$, and
$$
A^{+}\perp_{\operatorname{Re}N}A^{-},\qquad
b_{N}(A^{+},A^{-})\subseteq i\mathbb R.
$$
The inertia of $\operatorname{Re}N$ is the sum of the inertias of its restrictions to the two sectors.

*Proof.* If $x\in A^{+}$ then $N(x)=N(\sigma x)=\overline{N(x)}$, so $N(x)\in\mathbb R$; the same on $A^{-}$, since $x\mapsto -x$ changes nothing. For $x\in A^{+}$ and $y\in A^{-}$, the computation of the real case with $N(\sigma(x+y))=N(x-y)=\overline{N(x+y)}$ gives
$$
N(x)-2b_{N}(x,y)+N(y)=\overline{N(x)+2b_{N}(x,y)+N(y)}
=N(x)+2\overline{b_{N}(x,y)}+N(y),
$$
so $b_{N}(x,y)=-\overline{b_{N}(x,y)}$, that is $b_{N}(x,y)\in i\mathbb R$. Hence $\operatorname{Re}b_{N}(x,y)=0$, and $\operatorname{Re}N$ is invariant under $\sigma$ and real-valued; the lemma for a real-valued invariant form applies to $\operatorname{Re}N$. $\square$

**The biquaternion instance.** For $A=\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ with $\sigma={}^{*}$ and $N(\tilde Q)=\mathrm{Sc}(\tilde Q^{\natural}\tilde Q)$, the norm is complex-valued on $\mathbb B$ and satisfies $N(\sigma\tilde Q)=\overline{N(\tilde Q)}$. The two sectors are $\mathbb B_\Psi$ and $\mathbb B_\Phi$, and
$$
b_{N}(e_t,i e_t)=\tfrac12\bigl(N((1+i)e_t)-N(e_t)-N(ie_t)\bigr)
=\tfrac12\bigl((1+i)^{2}-1-i^{2}\bigr)=i\ne0,
$$
so $\mathbb B_\Psi$ and $\mathbb B_\Phi$ are not $N$-orthogonal on the full complex algebra. They are orthogonal for $\operatorname{Re}N$, and the inertia of $\operatorname{Re}N$ is $(4,4)$, the sum of $(1,3)$ on $\mathbb B_\Psi$ and $(3,1)$ on $\mathbb B_\Phi$. On each real sector the restriction of $N$ is real-valued, so each restriction is a genuine real quadratic form with its own polar form and inertia; the failure is only the cross term of the complex-valued form.

*Proof.* Under $\mathbb B\cong M_2(\mathbb C)$ the sectors are the Hermitian and anti-Hermitian matrices. Reading $N$ in the coordinates of $\mathbb B_\Psi$ and $\mathbb B_\Phi$ gives $N=q_t^{2}-|\vec q'|^{2}$ and $N=-(q'_t)^{2}+|\vec q|^{2}$, hence the inertias $(1,3)$ and $(3,1)$; on $\mathbb B_\Psi$ the element $e_t$ has $N=1$, while $ie_t\in\mathbb B_\Phi$ has $N=-1$, and the complex cross polar value is $i$. Therefore $\operatorname{Re}N$ has inertia $(4,4)$, the sum of the two restricted inertias. $\square$

**Failure without invariance: an example.** Let $A=M_{2}(\mathbb R)$ with the involution $\sigma(X)=SX^{\mathsf T}S^{-1}$ where $S=\operatorname{diag}(1,-1)$, that is
$$
\sigma\begin{pmatrix}a&b\\c&d\end{pmatrix}=\begin{pmatrix}a&-c\\-b&d\end{pmatrix}.
$$
Then $A^{+}=\left\{\begin{pmatrix}a&b\\-b&d\end{pmatrix}\right\}$ and $A^{-}=\left\{\begin{pmatrix}0&b\\b&0\end{pmatrix}\right\}$. Let $S_0=\begin{pmatrix}1&1\\1&2\end{pmatrix}$ and $N(X)=\operatorname{tr}(S_0X^{2})$. The polar form is $b_{N}(X,Y)=\tfrac12\operatorname{tr}\bigl(S_0(XY+YX)\bigr)$, and $N$ is non-degenerate because $S_0$ is positive definite, so $X\mapsto\tfrac12(S_0X+XS_0)$ is invertible. The involution does not preserve $N$: for $X=\begin{pmatrix}1&0\\1&0\end{pmatrix}$ one has $N(X)=2$ and $N(\sigma X)=0$. And the sectors are not orthogonal: $E_{11}\in A^{+}$ and $Y=\begin{pmatrix}0&1\\1&0\end{pmatrix}\in A^{-}$, while
$$
b_{N}(E_{11},Y)=\tfrac12\operatorname{tr}\bigl(S_0(E_{11}Y+YE_{11})\bigr)=\tfrac12\operatorname{tr}\left(\begin{pmatrix}1&1\\1&2\end{pmatrix}\begin{pmatrix}0&1\\1&0\end{pmatrix}\right)=\tfrac12\operatorname{tr}\begin{pmatrix}1&1\\2&1\end{pmatrix}=1\ne0.
$$
The example shows that the invariance hypotheses in the two lemmas cannot be omitted.

## The Dimensions and Inertias

When (H-iso) and (N-iso) hold, the decomposition of $A$ into sectors is orthogonal for both forms and the invariants add. On each sector:
- $H^{\pm}$ is positive definite of inertia $(\dim A^{\pm},0)$;
- $N^{\pm}$ is non-degenerate of inertia $(p_{\pm},q_{\pm})$, and the inertia of $N$ on $A$ is $(p_{+}+p_{-},q_{+}+q_{-})$;
- the signature of $N$ is the sum of the signatures of the restrictions.

The additivity is the statement that the two sector problems are independent once the involution is an isometry. Without the invariance the restrictions may still be examined separately, but the ambient form carries cross terms between the sectors and its inertia is not the sum of the restricted inertias. The signature and the orthogonal decomposition are developed in [The Signature and the Orthogonal Decomposition](the-signature-and-the-orthogonal-decomposition.html); the restrictions are computed in [Quadratic Forms on a Material Sector](quadratic-forms-on-a-material-sector.html) and [The Definite and Indefinite Forms of a Material Sector](the-definite-and-indefinite-forms-of-a-material-sector.html).

## Summary

If $\sigma$ is an isometry of $H$, then $A^{+}\perp_{H}A^{-}$ and $A=A^{+}\oplus_{H}A^{-}$ with both summands positive definite. If $N$ is real-valued and $\sigma$-invariant, then $A^{+}\perp_{N}A^{-}$; for non-degenerate $N$ the restrictions are non-degenerate and the inertias add. In a complex-valued instance with $N(\sigma x)=\overline{N(x)}$, the sectors are orthogonal for $\operatorname{Re}N$ and $b_{N}(A^{+},A^{-})\subseteq i\mathbb R$; on the full biquaternion algebra $b_{N}(e_t,ie_t)=i\ne0$. Without invariance the sectors can fail to be orthogonal for $N$ at all, as the $M_2(\mathbb R)$ example shows.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $b_q$ | polar form of the quadratic form $q$ |
| $A^{+}\perp_{q}A^{-}$ | orthogonality of the sectors for $b_q$ |
| (H-iso), (N-iso) | the isometry hypotheses for $H$ and $N$ |
| $\operatorname{Re}N$ | real part of a complex-valued quadratic form |
| $\operatorname{inertia}(q)$ | inertia $(p,q)$ of the quadratic form |

## Further Reading

- [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html). The eigenspace decomposition.
- [The Signature and the Orthogonal Decomposition](the-signature-and-the-orthogonal-decomposition.html). Inertia, hyperbolic planes and Witt index.
- [Quadratic Forms on a Material Sector](quadratic-forms-on-a-material-sector.html). The restrictions to $A^{-}$ and their radicals.
- [The Krein Form and the Fundamental Symmetry](the-krein-form-and-the-fundamental-symmetry.html). The companion form and the fundamental symmetry.
- [The Forms and Norms of the Two Sectors Compared](the-forms-and-norms-of-the-two-sectors-compared.html). The restrictions and the companions on both sectors.
- [The Inertias and Signatures of the Two Sectors](the-inertias-and-signatures-of-the-two-sectors.html). The inertias of the restrictions.
