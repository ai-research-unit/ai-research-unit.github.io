# __Dual-Quaternion Automorphisms and Derivations__

## Introduction

The $\mathbb{R}$-algebra automorphisms of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ preserve the center and send $\varepsilon$ to a nonzero real multiple of itself; the derivations are the inner quaternion derivations together with the outer derivation $\varepsilon\partial_\varepsilon$. This article states both descriptions.

## Automorphisms

**Theorem.** Every $\mathbb{R}$-algebra automorphism $\phi$ of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ has the form
$$
\phi(q_0+\varepsilon q_1)=\alpha(q_0)+b\,\varepsilon\,\alpha(q_1),
\qquad \alpha\in\operatorname{Aut}_{\mathbb{R}}(\mathbb{H}),\ b\in\mathbb{R}^\times,
$$
and conversely every such map is an automorphism.

*Proof.* The center of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is $\mathbb{R}[\varepsilon]=\{a+b\varepsilon\}$; $\phi$ preserves it and fixes $\mathbb{R}$, so $\phi(\varepsilon)=b\varepsilon$ with $b\neq0$ because $\phi$ is invertible. On the quotient $\mathbb{C}_{\mathrm{dln}}\mathbb{H}/(\varepsilon)\cong\mathbb{H}$, $\phi$ induces $\alpha\in\operatorname{Aut}_{\mathbb{R}}(\mathbb{H})$. The displayed formula is multiplicative:
$(\alpha(q_0)+b\varepsilon\alpha(q_1))(\alpha(r_0)+b\varepsilon\alpha(r_1))=\alpha(q_0r_0)+b\varepsilon(\alpha(q_0r_1)+\alpha(q_1r_0))$.
Conversely such a map is a bijection with inverse given by $\alpha^{-1}$ and $b^{-1}$.

**Corollary.** $\operatorname{Aut}_{\mathbb{R}}(\mathbb{C}_{\mathrm{dln}}\mathbb{H})\cong\mathbb{R}^\times\times SO(3)$, and the automorphisms over the center $\mathbb{C}_{\mathrm{dln}}$ are
$$
\operatorname{Aut}_{\mathbb{C}_{\mathrm{dln}}}(\mathbb{C}_{\mathrm{dln}}\mathbb{H})\cong\operatorname{Aut}_{\mathbb{R}}(\mathbb{H})\cong SO(3).
$$

*Proof.* Every $\mathbb{R}$-algebra automorphism of $\mathbb{H}$ is inner, hence conjugation by a unit quaternion, giving $SO(3)$; the central automorphisms fix $\varepsilon$, so $b=1$.

## Derivations

**Definition.** A derivation of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ over $\mathbb{R}$ is an $\mathbb{R}$-linear map $D:\mathbb{C}_{\mathrm{dln}}\mathbb{H}\to \mathbb{C}_{\mathrm{dln}}\mathbb{H}$ satisfying $D(xy)=D(x)y+xD(y)$.

**Proposition.** The map
$$
\partial:\mathbb{C}_{\mathrm{dln}}\mathbb{H}\to \mathbb{C}_{\mathrm{dln}}\mathbb{H},\qquad \partial(q_0+\varepsilon q_1)=\varepsilon q_1,
$$
is a derivation; it is not inner.

*Proof.* For $x=x_0+\varepsilon x_1$, $y=y_0+\varepsilon y_1$,
$\partial(xy)=\varepsilon(x_0y_1+x_1y_0)=\partial(x)y+x\partial(y)$.
If $\partial=\operatorname{ad}_z$ for $z=z_0+\varepsilon z_1$, then $\partial(\varepsilon x_1)=\varepsilon x_1$ while $\operatorname{ad}_z(\varepsilon x_1)=\varepsilon[z_0,x_1]$, which cannot equal $\varepsilon x_1$ for all $x_1$: $[z_0,x_1]$ has zero scalar part while $x_1$ has a scalar part.

**Theorem.** Every derivation of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is uniquely of the form
$$
D=\operatorname{ad}_x+c\,\partial,\qquad x\in\mathbb{H},\ c\in\mathbb{R},
$$
where $x$ is taken modulo the center, giving
$$
\operatorname{Der}_{\mathbb{R}}(\mathbb{C}_{\mathrm{dln}}\mathbb{H})\cong\operatorname{Der}_{\mathbb{R}}(\mathbb{H})\oplus\mathbb{R}\cdot\partial,
\qquad \dim_{\mathbb{R}}\operatorname{Der}_{\mathbb{R}}(\mathbb{C}_{\mathrm{dln}}\mathbb{H})=4.
$$

*Proof.* Restrict $D$ to $\mathbb{H}\subset \mathbb{C}_{\mathrm{dln}}\mathbb{H}$; since $D$ fixes $\varepsilon$, the restriction is a derivation of $\mathbb{H}$, and every derivation of $\mathbb{H}$ is inner, $D|_{\mathbb{H}}=\operatorname{ad}_x$ for some $x\in\mathbb{H}$. The difference $D-\operatorname{ad}_x$ kills $\mathbb{H}$; on $\varepsilon q_1$ it is $\varepsilon D(q_1)=0$ by the Leibniz rule and the fact that it kills $\mathbb{H}$, so it is determined by its value on $\varepsilon$, which is $\varepsilon c$ for some $c\in\mathbb{R}$, hence $c\,\partial$. Uniqueness follows because $\partial$ does not vanish on $\varepsilon$ while $\operatorname{ad}_x$ kills the center.

## Summary

The $\mathbb{R}$-automorphisms are $\phi(q_0+\varepsilon q_1)=\alpha(q_0)+b\varepsilon\alpha(q_1)$ with $\alpha\in SO(3)$ and $b\in\mathbb{R}^\times$; over $\mathbb{C}_{\mathrm{dln}}$ they are $SO(3)$. The derivations are $\operatorname{ad}_x+c\,\varepsilon\partial_\varepsilon$ with $x\in\mathbb{H}$ modulo the center and $c\in\mathbb{R}$, giving a four-dimensional derivation algebra.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\phi(q_0+\varepsilon q_1)=\alpha(q_0)+b\varepsilon\alpha(q_1)$ | General automorphism |
| $\operatorname{Aut}_{\mathbb{R}}(\mathbb{C}_{\mathrm{dln}}\mathbb{H})\cong\mathbb{R}^\times\times SO(3)$ | Automorphism group |
| $\partial(q_0+\varepsilon q_1)=\varepsilon q_1$ | Outer derivation |
| $\operatorname{ad}_x$ | Inner derivation |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
- Richard S. Pierce, *Associative Algebras* (Springer, 1982).
