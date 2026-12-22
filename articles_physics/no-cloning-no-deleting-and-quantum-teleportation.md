# __No-Cloning, No-Deleting and Quantum Teleportation in Finite Dimensions__

----> <a href="../articles_physics_simplified/no-cloning-no-deleting-and-quantum-teleportation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This article proves three elementary linear-algebraic facts about a finite-dimensional complex Hilbert space $H$ of dimension $d\ge2$: no linear map clones every unit vector, no isometry deletes one copy of every pure tensor, and a maximally entangled vector together with an orthonormal basis of $H\otimes H$ transfers an arbitrary vector to a second system by a unitary depending on the basis label. The objects are vectors, linear maps, inner products and traces; no physical interpretation and no model of an experiment is assumed. The biquaternion ($d=2$) case is *Biquaternion Information Protocols: No-Cloning, Teleportation and Error Correction* in Part VIII.

## No-Cloning

**Theorem (no linear cloning map).** Let $H$ have dimension $d\ge2$. There is no linear map $L:H\to H\otimes H$ such that $L\psi=\psi\otimes\psi$ for every unit vector $\psi\in H$.

*Proof.* Choose orthogonal unit vectors $x,y\in H$. Then $z=(x+y)/\sqrt2$ is a unit vector, and the required property gives

$$
Lz=\frac1{\sqrt2}\bigl(x\otimes x+y\otimes y\bigr)
$$

by linearity, while also

$$
Lz=z\otimes z=\frac12\bigl(x\otimes x+x\otimes y+y\otimes x+y\otimes y\bigr).
$$

Comparing the coefficient of $x\otimes x$ gives $1/\sqrt2=1/2$, a contradiction. $\square$

**Proposition (no isometric cloning).** In particular there is no linear isometry $V:H\to H\otimes H$ with $V\psi=\psi\otimes\psi$ for all unit $\psi$. More directly, if $V$ is an isometry and $\langle x,y\rangle=t$ for unit vectors $x,y$, then

$$
\langle Vx,Vy\rangle=\langle x,y\rangle=t,
\qquad
\langle x\otimes x,y\otimes y\rangle=t^2,
$$

so cloning all unit vectors forces $t=t^2$ for every occurring $t$; taking $x,y$ with $\langle x,y\rangle=1/\sqrt2$ contradicts this.

*Proof.* An isometry preserves the inner product and $Vx=x\otimes x$, $Vy=y\otimes y$; the inner product of the tensor products is $t^2$. A value $t=1/\sqrt2$ is neither $0$ nor $1$. $\square$

The obstruction is the quadratic dependence of $\psi\otimes\psi$ on $\psi$: a linear map can clone a fixed orthonormal basis, for example $V_{\mathrm{basis}}e_i=e_i\otimes e_i$, but not its superpositions. For an orthonormal basis $\{e_i\}$ the map $V_{\mathrm{basis}}$ is an isometry; it fails the theorem on every nontrivial linear combination.

## No-Deleting

**Theorem (no deleting isometry).** There is no linear isometry $W:H\otimes H\to H$ such that $W(\psi\otimes\psi)=\psi$ for every unit vector $\psi\in H$.

*Proof.* Let $x,y$ be unit vectors with $\langle x,y\rangle=t=1/\sqrt2$. Since $W$ is an isometry,

$$
\langle W(x\otimes x),W(y\otimes y)\rangle=\langle x\otimes x,y\otimes y\rangle=t^2,
$$

while $W(x\otimes x)=x$ and $W(y\otimes y)=y$ give $\langle x,y\rangle=t$. Hence $t=t^2$, contradicting $t=1/\sqrt2$. $\square$

A superposition computation also rules out any linear map $W:H\otimes H\to H$ with $W(\psi\otimes\psi)=\psi$ for all unit $\psi$: applying the condition to $(x+y)/\sqrt2$ and to $(x-y)/\sqrt2$ for an orthogonal pair gives two different values for the same sum $W(x\otimes y)+W(y\otimes x)$. The two theorems are the two directions in which a linear operation fails to act independently on the two tensor factors: it cannot double an unknown vector by a linear rule, and it cannot delete one copy of an unknown vector by an isometric rule.

## The Weyl Basis and the Maximally Entangled Vector

Let $H$ have an orthonormal basis $e_0,\dots,e_{d-1}$ with indices in $\mathbb Z/d\mathbb Z$, and let $\omega=e^{2\pi i/d}$. Define the **shift** and **phase** operators on $H$ by

$$
X_a e_k=e_{k+a},
\qquad
Z_b e_k=\omega^{bk}e_k,
\qquad a,b\in\mathbb Z/d\mathbb Z,
$$

and set $T_{a,b}=X_aZ_b$. Each $T_{a,b}$ is unitary, $T_{a,b}^*=T_{a,b}^{-1}$.

**Proposition (orthogonality of the Weyl basis).** For all $a,b,a',b'$,

$$
\operatorname{tr}\bigl(T_{a,b}^*T_{a',b'}\bigr)=d\,\delta_{aa'}\delta_{bb'}.
$$

*Proof.* $T_{a,b}^*T_{a',b'}=Z_b^*X_a^*X_{a'}Z_{b'}=Z_b^*X_{a'-a}Z_{b'}$. If $a\ne a'$, this operator is a shift times a diagonal operator and has trace zero. If $a=a'$, it equals $Z_{b'-b}$, whose diagonal entries are $\omega^{(b'-b)k}$; the sum over $k$ is $d$ when $b=b'$ and $0$ otherwise. $\square$

Thus the $d^2$ operators $T_{a,b}$ form an orthogonal basis of $L(H)$ with respect to the trace inner product.

**Definition.** The **maximally entangled vector** of $H\otimes H$ adapted to the basis is

$$
\Phi=\frac1{\sqrt d}\sum_{k=0}^{d-1}e_k\otimes e_k .
$$

It has $\|\Phi\|=1$, and its reduced operator on either factor is $I_H/d$ by the Schmidt decomposition of *Bipartite Entanglement: Schmidt Decomposition, Reduced States and the Cut Bound*.

**Proposition (an orthonormal basis of maximally entangled vectors).** The $d^2$ vectors

$$
\Phi_{a,b}=(T_{a,b}\otimes I_H)\Phi
$$

form an orthonormal basis of $H\otimes H$.

*Proof.* Using $\langle (T\otimes I)\Phi,(S\otimes I)\Phi\rangle=\frac1d\sum_k\langle Te_k,Se_k\rangle=\frac1d\operatorname{tr}(T^*S)$ and the orthogonality proposition, the inner product is $\delta_{aa'}\delta_{bb'}$. There are $d^2$ vectors in a space of dimension $d^2$, so they are a basis. Each has reduced operator $T_{a,b}(I/d)T_{a,b}^*=I/d$, hence is maximally entangled. $\square$

## Teleportation as a Tensor Identity

**Theorem (the teleportation identity).** Let $H$ have dimension $d$ and let $\{\Phi_{a,b}\}$ be the basis above. In $H_A\otimes H_{A'}\otimes H_B$, for every unit vector $\psi\in H_A$,

$$
\psi\otimes\Phi=\frac1d\sum_{a,b\in\mathbb Z/d\mathbb Z}\Phi_{a,b}\otimes\bigl(T_{a,b}^{*}\psi\bigr),
$$

where $\Phi$ in the left side is the maximally entangled vector of $H_{A'}\otimes H_B$ and $\Phi_{a,b}$ on the right side lies in $H_A\otimes H_{A'}$.

*Proof.* Expand the left side in the orthonormal basis $\{\Phi_{a,b}\}$ of the first two factors. The coefficient in $H_B$ is

$$
\bigl(\langle\Phi_{a,b}|_{AA'}\otimes I_B\bigr)(\psi\otimes\Phi)
=\frac1d\,T_{a,b}^{*}\psi,
$$

because $\langle\Phi_{a,b}|=\langle\Phi|\bigl(T_{a,b}^{*}\otimes I\bigr)$ and

$$
\bigl(\langle\Phi|_{AA'}\otimes I_B\bigr)\bigl(\psi\otimes\Phi\bigr)
=\frac1d\sum_{j,k}\langle e_j,\psi\rangle\langle e_j,e_k\rangle\,e_k
=\frac1d\psi .
$$

Collecting the basis vectors gives the displayed expansion. $\square$

**Corollary (transport of a vector).** Expanding in the basis $\{\Phi_{a,b}\}$ is a linear decomposition; each term has coefficient vector $T_{a,b}^{*}\psi$ in the third factor and squared norm $\|T_{a,b}^{*}\psi\|^2/d^2=1/d^2$. The sum of the $d^2$ squared norms is one. Since $T_{a,b}$ is unitary, applying $T_{a,b}$ to the third factor of the term with label $(a,b)$ recovers $\psi$. Thus an orthonormal-basis expansion of $\psi\otimes\Phi$ has $d^2$ equally weighted terms, and each term carries a unitary image of $\psi$ in the third factor.

This is the complete linear-algebraic content of the protocol: the maximally entangled vector supplies an identification of $L(H)$ with $H\otimes H$ by $M\mapsto(M\otimes I)\Phi$, the Weyl basis is an orthonormal basis of that operator space, and the identity above is the change of basis on the first two factors. No choice of measurement, no probability rule and no dynamics beyond unitary operators occurs.

## Relation with the Other Articles

- The general bipartite background is *Bipartite Entanglement: Schmidt Decomposition, Reduced States and the Cut Bound* in this category.
- The Weyl operators and their commutation relations are the $d$-dimensional case of *Mutually Unbiased Bases and the Kochen–Specker Obstruction* in this category.
- The channel side of the same maps is *Completely Positive Maps of a Hermitian Algebra with Hermitian Adjoint*; the biquaternion protocols are *Biquaternion Information Protocols: No-Cloning, Teleportation and Error Correction* in Part VIII; the biquaternion measurement theory is *Biquaternion Measurements: POVMs, Effects and the Positive Cone*.

## Summary

- No linear map $H\to H\otimes H$ sends every unit vector $\psi$ to $\psi\otimes\psi$; in particular no isometry clones every unit vector, because an isometry forces $\langle x,y\rangle=\langle x,y\rangle^2$ for all unit $x,y$.
- No isometry $H\otimes H\to H$ sends $\psi\otimes\psi$ to $\psi$ for every unit $\psi$; the same inner-product argument applies.
- For the Weyl operators $T_{a,b}=X_aZ_b$ one has $\operatorname{tr}(T_{a,b}^*T_{a',b'})=d\,\delta_{aa'}\delta_{bb'}$; the vectors $\Phi_{a,b}=(T_{a,b}\otimes I)\Phi$ form an orthonormal basis of $H\otimes H$ consisting of maximally entangled vectors.
- For every unit $\psi$, $\psi\otimes\Phi=(1/d)\sum_{a,b}\Phi_{a,b}\otimes(T_{a,b}^*\psi)$; the expansion has $d^2$ equally weighted terms, each a unitary image of $\psi$ in the third factor.
