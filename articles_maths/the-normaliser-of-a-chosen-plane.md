# __The Normaliser of a Chosen Plane__

## Introduction

The plane of a chosen axis is kept by some unitaries and moved by the rest. This article computes the group of unitaries that send the plane to itself: the two-dimensional torus
of the diagonal phases, extended by one coset that exchanges the two projectors. The exchange is the rotation by $\pi$ about any direction perpendicular to the axis, and on the plane it is
the tessarine sign. The article also states the orbit of the plane and the infinitesimal version.

**Question.** Which unitaries keep the plane of a chosen axis, what group do they form, and what does the discrete part do?

**Answer.** $N(\mathbb{A}_{\vec u_{\mathrm r}})=\mathbb{T}^{2}\rtimes\mathbb{Z}_{2}$, where the torus is $\{d_+\tilde\Pi_{\mathrm{id},++}+d_-\tilde\Pi_{\mathrm{id},--}:\ |d_\pm|=1\}$ and the second coset is
$(i\nu)$ times the torus for any real unit pure $\nu$ perpendicular to $\vec u_{\mathrm r}$; the exchange swaps the two projectors and acts on the plane as the tessarine sign; the plane is
stabilised by a two-real-dimensional Lie algebra, the skew-Hermitian part of the plane itself; and the group transitively moves the plane over the axes.

## The Normaliser

**Definition.** Let $\mathbb{A}=\mathbb{A}_{\vec u_{\mathrm r}}$ and let
$$
U(\mathbb{B})=\{U\in\mathbb{B}:\ U^{*}U=e_t\}
$$
be the unitary group. The **normaliser of the plane** is
$$
N(\mathbb{A}):=\{U\in U(\mathbb{B}):\ U\mathbb{A}U^{*}=\mathbb{A}\}.
$$

**Remark (the two projectors are intrinsic).** The idempotents of $\mathbb{A}$ are $0,e_t,\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$. A unitary $U$ with $U\mathbb{A}U^{*}=\mathbb{A}$ permutes the
idempotents, fixes $0$ and $e_t$, and therefore permutes the unordered pair $\{\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}\}$; equivalently $USU^{*}=\pm S$.

## The Torus and the Exchange

**Theorem (the torus).** Let $\mathbb{T}:=\{d_+\tilde\Pi_{\mathrm{id},++}+d_-\tilde\Pi_{\mathrm{id},--}:\ d_\pm\in\mathbb{C},\ |d_+|=|d_-|=1\}$. Then $\mathbb{T}$ is an abelian subgroup of $U(\mathbb{B})$, a
two-torus, it lies in $N(\mathbb{A})$, and it acts on the plane fixing each element:
$$
D\,\tilde X\,D^{*}=\tilde X\quad\text{for all }D\in\mathbb{T},\ \tilde X\in\mathbb{A}.
$$
*Proof.* $D^{*}=\bar d_+\tilde\Pi_{\mathrm{id},++}+\bar d_-\tilde\Pi_{\mathrm{id},--}$ and $D^{*}D=(|d_+|^2)\tilde\Pi_{\mathrm{id},++}+(|d_-|^2)\tilde\Pi_{\mathrm{id},--}=e_t$; the product of two such elements is
again of the same form, with the phases multiplied. For an element of the plane, $D(a_+\tilde\Pi_{\mathrm{id},++}+a_-\tilde\Pi_{\mathrm{id},--})D^{*}=a_+\tilde\Pi_{\mathrm{id},++}+a_-\tilde\Pi_{\mathrm{id},--}$.

**Theorem (the exchange).** Let $\nu$ be a real unit pure element perpendicular to $\vec u_{\mathrm r}$ and let $W=i\nu$. Then $W\in U(\mathbb{B})$, $W^{*}=W$, $W^{2}=e_t$, and
$$
W\tilde\Pi_{\mathrm{id},++}W^{*}=\tilde\Pi_{\mathrm{id},--},\qquad WS W^{*}=-S,\qquad W\tilde\Pi_{\mathrm{id},--}W^{*}=\tilde\Pi_{\mathrm{id},++} .
$$
*Proof.* $W^{*}=\bar{(i\nu)^{\natural}}=\bar{-i\nu}=i\nu=W$; $W^{2}=i^{2}\nu^{2}=-(-e_t)=e_t$; so $W$ is Hermitian and unitary. For the conjugation of $S$: for two real unit pure elements that
are perpendicular, $\nu\vec u_{\mathrm r}\nu=\vec u_{\mathrm r}$ (the reflection formula), hence
$WSW^{*}=i\nu\,i\vec u_{\mathrm r}\,i\nu=i^{3}(\nu\vec u_{\mathrm r}\nu)=-i\vec u_{\mathrm r}=-S$; the two projectors are exchanged because $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm S)$.

**Theorem (the normaliser).**
$$
N(\mathbb{A})=\mathbb{T}\ \cup\ W\mathbb{T}=\mathbb{T}\rtimes\mathbb{Z}_{2},
$$
and the second coset is independent of the choice of $\nu$: for $\nu'$ another real unit pure element perpendicular to $\vec u_{\mathrm r}$ there is $D\in\mathbb{T}$ with $i\nu'=WD$ (take $\nu'=\cos\theta\,\nu+\sin\theta\,(\vec u_{\mathrm r}\times\nu)$; then $i\nu'=i\nu\,(\cos\theta\,e_t-\sin\theta\,\vec u_{\mathrm r})$ and the second factor lies in $\mathbb{T}$).
*Proof.* From the remark, $U\mathbb{A}U^{*}=\mathbb{A}$ gives $USU^{*}=S$ or $USU^{*}=-S$. In the first case $U\tilde\Pi_{\mathrm{id},\pm}U^{*}=\tilde\Pi_{\mathrm{id},\pm}$; expanding $U=U\tilde\Pi_{\mathrm{id},++}+U\tilde\Pi_{\mathrm{id},--}$ gives
$U=d_+\tilde\Pi_{\mathrm{id},++}+d_-\tilde\Pi_{\mathrm{id},--}$ with $d_\pm$ the eigenvalues of $U$ in the corners, and the unitarity of $U$ is $|d_\pm|=1$. In the second case $WU$ fixes $S$ by the
exchange theorem, so $WU\in\mathbb{T}$ and $U\in W\mathbb{T}$. Independence of $\nu$: if $\nu'=\cos\theta\,\nu+\sin\theta\,(u_{\mathrm r}\times\nu)$, then $i\nu'=i\nu\,(\cos\theta\,e_t-\sin\theta\,\vec u_{\mathrm r})$
and the second factor lies in $\mathbb{T}$.

**Theorem (the exchange is the tessarine sign on the plane).** For $D\in\mathbb{T}$ and $A=a_+\tilde\Pi_{\mathrm{id},++}+a_-\tilde\Pi_{\mathrm{id},--}\in\mathbb{A}$,
$$
(WD) A (WD)^{*}=a_+\tilde\Pi_{\mathrm{id},--}+a_-\tilde\Pi_{\mathrm{id},++}=A_{\mathrm{ts}},
$$
the tessarine sign of the plane. The exchange is the unique non-identity automorphism of $\mathbb{B}_{\mathrm{red}}$ met in [The Plane of a Chosen Axis: The Copy of the Reduced
Algebra](the-plane-of-a-chosen-axis-the-copy-of-the-reduced-algebra.html).
*Proof.* $D$ fixes $A$ and $W$ swaps the projectors; the exchange of the two idempotent coordinates is the tessarine sign, which negates the axis line and fixes the scalar line.

## The Orbit and Transitivity

**Theorem (the orbit of the plane).** The unitary group acts transitively on the axes: for two axes $\vec u_{\mathrm r},\vec u'_{\mathrm r}$ with $\vec u'_{\mathrm r}\neq\pm\vec u_{\mathrm r}$ let
$\alpha$ be the angle from $\vec u_{\mathrm r}$ to $\vec u'_{\mathrm r}$, let $n=(\vec u'_{\mathrm r}\times\vec u_{\mathrm r})/\sin\alpha$ be the real unit pure element perpendicular to both, and put
$$
U=\cos\tfrac{\alpha}{2}\,e_t-\sin\tfrac{\alpha}{2}\,n\in U(\mathbb{B}),\qquad USU^{*}=S',\qquad \mathbb{A}_{\vec u'_{\mathrm r}}=U\mathbb{A}_{\vec u_{\mathrm r}}U^{*}.
$$
The orbit of the plane over all axes is $\mathbb{RP}^2$, and its stabiliser at a point is $N(\mathbb{A})$.

*Proof.* $U^{*}=\cos\tfrac{\alpha}{2}\,e_t+\sin\tfrac{\alpha}{2}\,n$ and
$U^{*}U=\cos^{2}\tfrac{\alpha}{2}\,e_t-\sin^{2}\tfrac{\alpha}{2}\,n^{2}=\cos^{2}\tfrac{\alpha}{2}\,e_t+\sin^{2}\tfrac{\alpha}{2}\,e_t=e_t$, so $U$ is unitary. For $n$ perpendicular to $\vec u_{\mathrm r}$,
$$
\Bigl(\cos\tfrac{\alpha}{2}-\sin\tfrac{\alpha}{2}n\Bigr)(i\vec u_{\mathrm r})\Bigl(\cos\tfrac{\alpha}{2}+\sin\tfrac{\alpha}{2}n\Bigr)
=\cos\alpha\,i\vec u_{\mathrm r}+\sin\alpha\,i(\vec u_{\mathrm r}\times n),
$$
because $n\vec u_{\mathrm r}n=\vec u_{\mathrm r}$ and $\vec u_{\mathrm r}n-n\vec u_{\mathrm r}=2(\vec u_{\mathrm r}\times n)$; and $\vec u_{\mathrm r}\times n=\vec u'_{\mathrm r}-\cos\alpha\,\vec u_{\mathrm r}$ since
$\vec u_{\mathrm r}\times(\vec u'_{\mathrm r}\times\vec u_{\mathrm r})=\vec u'_{\mathrm r}-(\vec u_{\mathrm r}\cdot\vec u'_{\mathrm r})\vec u_{\mathrm r}$. The two terms combine to $i\vec u'_{\mathrm r}=S'$. The map
$U\mapsto U\mathbb{A}U^{*}$ has image the axes by the previous sentence and fibre $N(\mathbb{A})$ by definition.

**Consequence (no axis is canonical, restated).** Every axis is reached from $\vec e_z$ by such a $U$; the algebra alone names none.

## Infinitesimal

**Theorem (the Lie algebra of the stabiliser).** A skew-Hermitian element $K$ ($K^{*}=-K$) satisfies $[K,S]=0$ if and only if $K\in\mathbb{A}$; that is, the skew-Hermitian part of the plane,
$\{i(a e_t+b S):\ a,b\in\mathbb{R}\}$, of real dimension two.
*Proof.* $[K,S]=0$ says $K\in C(S)=\mathbb{A}$; a skew-Hermitian element of the plane is $a e_t+b S$ with $\bar a=-a$ and $\bar b=-b$, that is $a=i\alpha$, $b=i\beta$ with real $\alpha,\beta$.

**The exchange in the Lie algebra.** The exchange is the discrete part $\mathbb{Z}_2$ of the normaliser: it lies in the second coset $W\mathbb{T}$ and not in the identity component
$\mathbb{T}$, the two components of [The Normaliser: The Unitaries That Keep One Axis](the-normaliser-the-unitaries-that-keep-one-axis.html). It is not an isolated element of the ambient group, which is
connected: the one-parameter subgroup $U(t)=\cos t\,e_t+\sin t\,\vec\nu$ of rotations about a perpendicular direction passes through $\vec\nu$ at $t=\pi/2$, and $\vec\nu$ lies in the exchange
coset ($\vec\nu=(-i e_t)W$ with $-i e_t\in\mathbb{T}$: $\vec\nu\tilde\Pi_{\mathrm{id},\pm}\vec\nu^{*}=\tilde\Pi_{\mathrm{id},\mp}$). What no one-parameter subgroup does is keep the projectors
for every $t$: the condition $[\tilde H,S]=0$, the corpus's generator condition, is exactly that its Hermitian generator lies in the plane, and its solutions lie in the torus.

## Summary

- $N(\mathbb{A})=\mathbb{T}\rtimes\mathbb{Z}_2$ with $\mathbb{T}=\{d_+\tilde\Pi_{\mathrm{id},++}+d_-\tilde\Pi_{\mathrm{id},--}:|d_\pm|=1\}$; the torus fixes the plane's elements pointwise.
- The exchange is $W=i\nu$, $\nu\perp\vec u_{\mathrm r}$ real unit pure: $W\tilde\Pi_{\mathrm{id},\pm}W^{*}=\tilde\Pi_{\mathrm{id},\mp}$, $WSW^{*}=-S$; on the plane it is the tessarine sign.
- $\nu$ may be changed without changing the coset: $i\nu'=WD$.
- The unitary group is transitive on the axes; the orbit of the plane is $\mathbb{RP}^2$; the stabiliser is $N(\mathbb{A})$.
- Infinitesimally the stabiliser is the skew-Hermitian part of the plane, real dimension two.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $N(\mathbb{A})$ | the normaliser of the plane in $U(\mathbb{B})$ |
| $\mathbb{T}$ | the diagonal torus of phases |
| $W=i\nu$ | the exchange, $\nu$ a real unit pure element perpendicular to $\vec u_{\mathrm r}$ |
| $A_{\mathrm{ts}}$ | the tessarine sign of $A$ |

## Further Reading

- [The Normaliser of a Chosen Peirce Family](the-normaliser-of-a-chosen-peirce-family.html), the same normaliser for a general Peirce family.
- [The Centraliser in the Biquaternion Algebra](the-centraliser-in-the-biquaternion-algebra.html), the centraliser used in the proof.
- [The Two Involutions and the Group of Involutions](the-two-involutions-and-the-group-of-involutions.html), the tessarine sign.
- [The Plane of a Chosen Axis: The Copy of the Reduced Algebra](the-plane-of-a-chosen-axis-the-copy-of-the-reduced-algebra.html), the plane whose normaliser this is.
- [The Space of the Reductions](the-space-of-the-reductions.html), the next article.
