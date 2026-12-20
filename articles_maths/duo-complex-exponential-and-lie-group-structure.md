# __Duo-Complex Exponential and Lie Group Structure__

## Introduction

The duo-complex algebra $\mathcal{D}$ has no unit, so the exponential of an element of $\mathcal{D}$ is taken in the unitisation $T_2(\mathbb{C})$. This article writes the exponential in the triangular model, the group of units of the unitisation, the Lie algebra, and the restriction to the algebra.

## The Exponential in the Unitisation

**The exponential of a lower triangular matrix is read from the two diagonal entries and one divided difference.**

**Theorem (the exponential formula).** Let
$$
X=\begin{pmatrix}\rho&0\\ \sigma&\tau\end{pmatrix}\in T_2(\mathbb{C}).
$$
Then
$$
\exp X=\sum_{n=0}^{\infty}\frac{X^{n}}{n!}
=\begin{pmatrix}e^{\rho}&0\\ \sigma\,\varphi(\rho,\tau)&e^{\tau}\end{pmatrix},
$$
where
$$
\varphi(\rho,\tau)=\begin{cases}
\dfrac{e^{\rho}-e^{\tau}}{\rho-\tau},&\rho\neq\tau,\\[6pt]
e^{\rho},&\rho=\tau.
\end{cases}
$$

*Proof.* The powers are
$$
X^{n}=\begin{pmatrix}\rho^{n}&0\\ \sigma\sum_{k=0}^{n-1}\rho^{k}\tau^{n-1-k}&\tau^{n}\end{pmatrix}
\quad(n\ge1),
$$
as one checks by induction. Summing with the factors $1/n!$ gives the two diagonal entries $e^{\rho}$ and $e^{\tau}$ and the off-diagonal entry
$$
\sigma\sum_{n\ge1}\frac{1}{n!}\sum_{k=0}^{n-1}\rho^{k}\tau^{n-1-k}.
$$
For $\rho\neq\tau$ the inner sum is $(\rho^{n}-\tau^{n})/(\rho-\tau)$, so the series is $(e^{\rho}-e^{\tau})/(\rho-\tau)$; for $\rho=\tau$ it is $n\rho^{n-1}/n!$, summing to $e^{\rho}$. ∎

**The special case $\tau=0$.** For $X$ in the image of $\mathcal{D}$ in the unitisation,
$$
X=\begin{pmatrix}Q_{\mathrm{id}}&0\\ Q_{\mathrm{nil}}&0\end{pmatrix},
$$
the formula gives
$$
\exp X=\begin{pmatrix}e^{Q_{\mathrm{id}}}&0\\ Q_{\mathrm{nil}}\,\varphi(Q_{\mathrm{id}},0)&1\end{pmatrix},
\qquad
\varphi(\rho,0)=\begin{cases}\dfrac{e^{\rho}-1}{\rho},&\rho\neq0,\\[4pt]1,&\rho=0.\end{cases}
$$
In the basis $\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}},1$ this is
$$
\exp Q=(e^{Q_{\mathrm{id}}}-1)\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\varphi(Q_{\mathrm{id}},0)\Pi_{\mathrm{nil}}+1.
$$
The map $Q\mapsto\exp Q$ is a holomorphic embedding of $\mathcal{D}$ into the group of units of $T_2(\mathbb{C})$ with image the matrices whose lower-right entry is $1$.

**The components of the exponential.** The first diagonal entry is $e^{Q_{\mathrm{id}}}$ and the second is $1$; the lower-left entry is $Q_{\mathrm{nil}}(e^{Q_{\mathrm{id}}}-1)/Q_{\mathrm{id}}$ when $Q_{\mathrm{id}}\neq0$ and $Q_{\mathrm{nil}}$ when $Q_{\mathrm{id}}=0$.

## The Group of Units

**The group of units of the unitisation is the lower triangular Borel subgroup.**

**Theorem (the unit group).** Write $T_2(\mathbb{C})^{\times}$ for the invertible elements of $T_2(\mathbb{C})$. Then
$$
T_2(\mathbb{C})^{\times}
=\left\{\begin{pmatrix}\rho&0\\ \sigma&\tau\end{pmatrix}:\rho,\tau\in\mathbb{C}^{\times},\ \sigma\in\mathbb{C}\right\}.
$$
The group law in the coordinates $(\rho,\sigma,\tau)$ is
$$
(\rho,\sigma,\tau)(\rho',\sigma',\tau')
=(\rho\rho',\ \sigma\rho'+\tau\sigma',\ \tau\tau').
$$

*Proof.* The determinant is $\rho\tau$, so invertibility is exactly $\rho\neq0$ and $\tau\neq0$. Matrix multiplication gives the group law. ∎

**The structure of the group.** The projection $(\rho,\sigma,\tau)\mapsto(\rho,\tau)$ is a group homomorphism onto $(\mathbb{C}^{\times})^{2}$ with kernel
$$
\left\{\begin{pmatrix}1&0\\ \sigma&1\end{pmatrix}:\sigma\in\mathbb{C}\right\}\cong(\mathbb{C},+).
$$
Thus $T_2(\mathbb{C})^{\times}$ is an extension of the torus $(\mathbb{C}^{\times})^{2}$ by the additive group $\mathbb{C}$; it is a three-complex-dimensional solvable Lie group, the lower triangular Borel subgroup of $\mathrm{GL}_2(\mathbb{C})$.

**The exponential is surjective onto the unit group.** Every element $M=\begin{pmatrix}\rho_0&0\\ \sigma_0&\tau_0\end{pmatrix}$ with $\rho_0,\tau_0\in\mathbb{C}^{\times}$ and $\sigma_0\in\mathbb{C}$ is $\exp X$ for some $X\in T_2(\mathbb{C})$. Choose logarithms $\rho,\tau$ of $\rho_0,\tau_0$, taking $\rho=\tau$ when $\rho_0=\tau_0$; then $\varphi(\rho,\tau)\neq0$, and
$$
X=\begin{pmatrix}\rho&0\\ \sigma_0/\varphi(\rho,\tau)&\tau\end{pmatrix}
$$
satisfies $\exp X=M$. The exponential is locally a biholomorphism near the identity, with derivative $d\exp_0=\mathrm{id}$.

## The Lie Algebra

**The Lie algebra of the unit group is $T_2(\mathbb{C})$ with the commutator.**

**Theorem (the Lie algebra).** The Lie algebra of $T_2(\mathbb{C})^{\times}$ is $T_2(\mathbb{C})$ with the bracket
$$
[X,Y]=XY-YX.
$$
For $X=\begin{pmatrix}\rho&0\\ \sigma&\tau\end{pmatrix}$ and $Y=\begin{pmatrix}\rho'&0\\ \sigma'&\tau'\end{pmatrix}$,
$$
[X,Y]
=\begin{pmatrix}\rho&0\\ \sigma&\tau\end{pmatrix}\begin{pmatrix}\rho'&0\\ \sigma'&\tau'\end{pmatrix}
-\begin{pmatrix}\rho'&0\\ \sigma'&\tau'\end{pmatrix}\begin{pmatrix}\rho&0\\ \sigma&\tau\end{pmatrix}
=\begin{pmatrix}0&0\\ \sigma\rho'+\tau\sigma'-\sigma'\rho-\tau'\sigma&0\end{pmatrix}.
$$

*Proof.* Direct subtraction of the two lower triangular products. ∎

**The Lie algebra is solvable and non-nilpotent.** The subspace of strictly lower triangular matrices $\mathfrak{n}=\{X:\rho=\tau=0\}$ is a one-dimensional abelian ideal, and the quotient is the abelian algebra $\mathbb{C}^{2}$; the derived algebra is $\mathfrak{n}$ and $\mathfrak{n}$ is central.

**The exponential and the Lie algebra.** The differential of the exponential at the origin is the identity on $T_2(\mathbb{C})$; hence the exponential is a local biholomorphism from a neighbourhood of $0$ onto a neighbourhood of the identity in $T_2(\mathbb{C})^{\times}$.

## The Duo-Complex Elements in the Lie Group

**The image of $\mathcal{D}$ in the unit group is the nilpotent subgroup with diagonal part $(e^{Q_{\mathrm{id}}},1)$.**

**Proposition.** The map
$$
\Phi:\mathcal{D}\longrightarrow T_2(\mathbb{C})^{\times},\qquad
Q\longmapsto\exp\begin{pmatrix}Q_{\mathrm{id}}&0\\ Q_{\mathrm{nil}}&0\end{pmatrix}
$$
is a holomorphic embedding with image
$$
\left\{\begin{pmatrix}\rho&0\\ \sigma&1\end{pmatrix}:\rho\in\mathbb{C}^{\times},\ \sigma\in\mathbb{C}\right\}.
$$
It is not a group homomorphism from the additive group of $\mathcal{D}$.

*Proof.* The matrix has the displayed form with $\rho=e^{Q_{\mathrm{id}}}$ and $\sigma=Q_{\mathrm{nil}}\varphi(Q_{\mathrm{id}},0)$; the map is injective because $Q_{\mathrm{id}}$ is recovered from $\rho$ and $Q_{\mathrm{nil}}$ from $\sigma$ and $\rho$. The exponential of a sum is not the product of exponentials unless the matrices commute, and the matrices $L_Q$ do not all commute; hence $\Phi$ is not additive. ∎

**The subgroup generated by the image.** The image is not a subgroup, but the subgroup it generates is all of $T_2(\mathbb{C})^{\times}$: products of exponentials of $L_Q$ and their inverses give all lower triangular units. The one-parameter subgroups are $t\mapsto\exp(tX)$ for $X\in T_2(\mathbb{C})$.

## The Exponential of a Nilpotent

**On the nilradical the exponential is linear.**

**Proposition.** If $Q=Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}$ lies in the nilradical, then $Q^{2}=0$ and
$$
\exp Q=1+Q.
$$
In the unitisation this is the unipotent matrix $\begin{pmatrix}1&0\\ Q_{\mathrm{nil}}&1\end{pmatrix}$.

*Proof.* The series $\exp Q=1+Q$ terminates because $Q^{2}=0$; the matrix formula gives the same with $\rho=0$, $\sigma=Q_{\mathrm{nil}}$, $\tau=0$, where $\varphi(0,0)=1$. ∎

**The exponential map is therefore the identity to first order on the nilradical, and the nilpotent subgroup generated by $\mathbb{C}\Pi_{\mathrm{nil}}$ is $\{1+\mathbb{C}\Pi_{\mathrm{nil}}\}$.**

## Summary

In the unitisation $T_2(\mathbb{C})$, for a lower triangular matrix $X=\begin{pmatrix}\rho&0\\ \sigma&\tau\end{pmatrix}$,
$$
\exp X=\begin{pmatrix}e^{\rho}&0\\ \sigma\varphi(\rho,\tau)&e^{\tau}\end{pmatrix},
\qquad
\varphi(\rho,\tau)=\frac{e^{\rho}-e^{\tau}}{\rho-\tau}\ (\rho\neq\tau),\quad \varphi(\rho,\rho)=e^{\rho}.
$$
The group of units is the lower triangular Borel subgroup, of complex dimension three, with Lie algebra $T_2(\mathbb{C})$ and commutator bracket. On the image of $\mathcal{D}$ the exponential is the embedding
$$
Q\longmapsto\begin{pmatrix}e^{Q_{\mathrm{id}}}&0\\ Q_{\mathrm{nil}}\varphi(Q_{\mathrm{id}},0)&1\end{pmatrix},
$$
and on the nilradical it is $Q\mapsto1+Q$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\varphi(\rho,\tau)$ | the divided difference $(e^{\rho}-e^{\tau})/(\rho-\tau)$, with $\varphi(\rho,\rho)=e^{\rho}$ |
| $T_2(\mathbb{C})^{\times}$ | the group of invertible lower triangular matrices |
| $(\rho,\sigma,\tau)(\rho',\sigma',\tau')=(\rho\rho',\sigma\rho'+\tau\sigma',\tau\tau')$ | the group law |
| $[X,Y]=XY-YX$ | the Lie bracket on $T_2(\mathbb{C})$ |
| $\mathfrak{n}=\{X:\rho=\tau=0\}$ | the one-dimensional abelian ideal |
| $\exp Q=1+Q$ for $Q\in\mathbb{C}\Pi_{\mathrm{nil}}$ | the exponential on the nilradical |

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Unitisation and the Matrix Model of the Duo-Complex Algebra](the-unitisation-and-the-matrix-model-of-the-duo-complex-algebra.html), for $T_2(\mathbb{C})$.
- [Duo-Complex Analysis](duo-complex-analysis.html), for the power-series calculus.
- [Duo-Complex Automorphisms and Derivations](duo-complex-automorphisms-and-derivations.html), for the structure group of the algebra.
