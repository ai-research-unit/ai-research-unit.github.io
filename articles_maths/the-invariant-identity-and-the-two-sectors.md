# __The Invariant Identity and the Two Sectors__

## Introduction

For $u$ in the unitary group $U_\sigma=\{u\in A^{\times}:u\sigma(u)=1\}$ the similarity $\mathrm{Ad}_u(x)=ux\sigma(u)$ is an algebra automorphism commuting with $\sigma$ that preserves every cyclic linear functional and the norm; the identity
$$
\tau\bigl(ux\sigma(u)\bigr)=\tau(x)
$$
is a one-line consequence of cyclicity and $u\sigma(u)=1$. When a cyclic trace exists and restricts to both sectors, the single identity yields two invariants on each sector, the trace and the norm, hence four sector functions preserved by the same action. This article states and proves the identity, records the preservation of $N$, $H$ and $P$, reads the four restrictions on the sectors, and interprets the biquaternion case. The general congruence and similarity groups are [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html); the biquaternion instance is [The Spectrum, the Symmetric Functions and the One Identity on the Two Sectors](synthesis-the-spectrum-and-symmetric-functions-of-the-two-sectors.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{\pm}$ are its sectors, $N$ is a non-degenerate quadratic form and $H$ is positive definite. The involution group is
$$
U_\sigma=\{u\in A^{\times}:u\sigma(u)=1\},
$$
and for $u\in U_\sigma$ the map is $\mathrm{Ad}_u(x)=ux\sigma(u)$. Under (trace) $\tau$ is a cyclic linear functional and $P(x,y)=\tau(xy)$; under (N-mult), $N(xy)=N(x)N(y)$ with $N(1)=1$.

## The Identity and its Proof

**Proposition (the cyclic identity).** Let $\tau$ be a cyclic linear functional and let $u\in A^{\times}$ with $u\sigma(u)=1$. Then $\sigma(u)u=1$ as well, $\mathrm{Ad}_u$ is an algebra automorphism commuting with $\sigma$ and preserving each sector, and
$$
\tau\bigl(ux\sigma(u)\bigr)=\tau(x),\qquad x\in A.
$$

*Proof.* Multiplying $u\sigma(u)=1$ on the left by $\sigma(u)$ gives $\sigma(u)u\sigma(u)=\sigma(u)$, and cancelling the right factor $\sigma(u)$ (an invertible element, since $u$ is invertible) gives $\sigma(u)u=1$. Next, for $x,y\in A$,
$$
\mathrm{Ad}_u(xy)=uxy\sigma(u)=(ux\sigma(u))(uy\sigma(u))=\mathrm{Ad}_u(x)\mathrm{Ad}_u(y),
$$
using $\sigma(u)u=1$ in the middle; $\mathrm{Ad}_u$ is an algebra automorphism with inverse $\mathrm{Ad}_{u^{-1}}$. Its commutation with $\sigma$ is
$$
\sigma(\mathrm{Ad}_u x)=\sigma(ux\sigma(u))=\sigma(\sigma(u))\sigma(x)\sigma(u)=u\sigma(x)\sigma(u)=\mathrm{Ad}_u(\sigma x),
$$
so $\mathrm{Ad}_u$ preserves $A^{+}$ and $A^{-}$. Finally, by cyclicity,
$$
\tau(ux\sigma(u))=\tau(x\sigma(u)u)=\tau(x). \qquad\square
$$

**Proposition (preservation of $N$, $H$ and $P$).** Let $u\in U_\sigma$.
- If (N-mult) holds and $N(1)=1$, then $N(\mathrm{Ad}_u x)=N(x)$ for all $x$.
- If (H-iso) and (H-compat) hold, then $H(\mathrm{Ad}_u x,\mathrm{Ad}_u y)=H(x,y)$ for all $x,y$.
- Under (trace), $P(\mathrm{Ad}_u x,\mathrm{Ad}_u y)=P(x,y)$ for all $x,y$.

*Proof.* For $N$:
$$
N(ux\sigma(u))=N(u)N(x)N(\sigma(u))=N(x)\,N(u\sigma(u))=N(x).
$$
For $H$: using (H-compat) and $\sigma(u)u=1$,
$$
H(ux\sigma(u),uy\sigma(u))=H(x\sigma(u),\sigma(u)uy\sigma(u))=H(x\sigma(u),y\sigma(u)).
$$
The right multiplication $R_b$ has adjoint $R_{\sigma(b)}$ under (H-iso) and (H-compat): $H(zb,w)=H(z,w\sigma(b))$. With $b=\sigma(u)$ and $w=y\sigma(u)$ this gives
$$
H(x\sigma(u),y\sigma(u))=H(x,y\sigma(u)u)=H(x,y).
$$
For $P$: since $\mathrm{Ad}_u$ is an algebra automorphism and fixes $\tau$,
$$
P(\mathrm{Ad}_u x,\mathrm{Ad}_u y)=\tau\bigl(\mathrm{Ad}_u(x)\mathrm{Ad}_u(y)\bigr)=\tau(\mathrm{Ad}_u(xy))=\tau(xy)=P(x,y). \qquad\square
$$
The companion $\mathrm{Kr}_{J_0}$ is preserved by $\mathrm{Ad}_u$ when $J_0$ commutes with $\mathrm{Ad}_u$ (then $\mathrm{Ad}_u$ carries $H(J_0\cdot,\cdot)$ to itself) or when $\mathrm{Kr}=\pm N$ on each sector and $N$ is preserved.

**Proposition (the reduced polynomial).** For $x\in A$ with reduced polynomial $p_x$ and $u\in U_\sigma$, the element $\mathrm{Ad}_u x$ has the same reduced polynomial: $\tau(\mathrm{Ad}_u x)=\tau(x)$, $\nu(\mathrm{Ad}_u x)=\nu(x)$ and $\Delta(\mathrm{Ad}_u x)=\Delta(x)$. In particular the spectrum is constant on every $\mathrm{Ad}_u$-orbit.

*Proof.* $\mathrm{Ad}_u$ is an algebra automorphism, so it carries the minimal polynomial relation of $x$ to that of $\mathrm{Ad}_u x$; the coefficients are fixed by the trace identity and by $N$ preservation when $\nu$ is the norm. $\square$

## The Four Sector Invariants

Suppose (trace) holds and the trace restricts to both sectors. The single identity $\tau(\mathrm{Ad}_u x)=\tau(x)$ and the single norm identity $N(\mathrm{Ad}_u x)=N(x)$ give four functions on the two sectors:
$$
\tau|_{A^{+}},\qquad \tau|_{A^{-}},\qquad N|_{A^{+}},\qquad N|_{A^{-}},
$$
all invariant under every $\mathrm{Ad}_u$ with $u\in U_\sigma$. The word *four* counts the two functions on the two sectors; it does not assert that the four values are independent. In the biquaternion instance $\tau=2\,\mathrm{Sc}$ restricts to the real scalar coordinate $2q_t$ on $\mathbb B_\Psi$ and to the imaginary scalar coordinate $2iq'_t$ on $\mathbb B_\Phi$, while $N$ restricts to $q_t^{2}-|\vec q'|^{2}$ on $\mathbb B_\Psi$ and to $-q'_t{}^{2}+|\vec q|^{2}$ on $\mathbb B_\Phi$; the four functions are the four coordinate invariants of the instance article. In the real standing setting, by [The Spectrum and the Symmetric Functions on the Two Sectors](the-spectrum-and-symmetric-functions-on-the-two-sectors.html), $\tau$ vanishes on $A^{-}$ when the reduced coefficients are real and fixed by $\sigma$, so the invariant $\tau|_{A^{-}}$ is the zero function there; the identity still holds and its vanishing is the content of the sector trace statement.

The group $U_\sigma$ also preserves the companion $P$ (under (trace)), the positive cone $C_+$ (by the congruence property of the cone), and the decomposition $A=A^{+}\oplus A^{-}$; the last two require no hypothesis beyond the involution.

## The Biquaternion Instance

For $A=\mathbb B$ with $\sigma={}^{*}$, the involution group is $U_\sigma=\{\tilde U:\tilde U\tilde U^{*}=e_t\}$, the group of unitary $2\times2$ complex matrices in the matrix image; the action is $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ with $\tilde Q^{*}=\tilde Q$ on $\mathbb B_\Psi$ and $\tilde Q^{*}=-\tilde Q$ on $\mathbb B_\Phi$. The identity reads
$$
2\,\mathrm{Sc}(\tilde U\tilde Q\tilde U^{*})=2\,\mathrm{Sc}(\tilde Q),\qquad N(\tilde U\tilde Q\tilde U^{*})=N(\tilde Q),
$$
and the four restrictions are the scalar part and the norm on each sector. The cone $C_+$ of $\mathbb B_\Psi$ is preserved by the action, as is the null cone of $N$ on each sector. The identity for the larger congruence group $G_N=\{\tilde Q\in\mathbb B:\tilde Q\text{ invertible},|N(\tilde Q)|=1\}$ is not available: its elements need not satisfy $\sigma(g)g=1$, and $C_g$ does not preserve the trace in general; the distinction is the subject of [Unitary Similarity and Congruence on the Two Sectors](unitary-similarity-and-congruence-on-the-two-sectors.html).

## Summary

For $u\in U_\sigma$ the similarity $\mathrm{Ad}_u(x)=ux\sigma(u)$ is a $\sigma$-commuting algebra automorphism preserving the sectors and every cyclic functional: $\tau(\mathrm{Ad}_u x)=\tau(x)$. It preserves $N$ when $N$ is multiplicative with $N(1)=1$, preserves a compatible $H$, preserves $P$ under (trace), preserves the reduced polynomial and the spectrum, and acts on the positive cone. When a trace restricts to both sectors, the single identity yields the four sector invariants $\tau|_{A^{\pm}}$ and $N|_{A^{\pm}}$. In the biquaternion instance these are the scalar coordinate and the norm on each of $\mathbb B_\Psi$ and $\mathbb B_\Phi$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $U_\sigma=\{u:u\sigma(u)=1\}$ | the unitary group of the involution |
| $\mathrm{Ad}_u(x)=ux\sigma(u)$ | unitary similarity |
| $\tau(ux\sigma(u))=\tau(x)$ | the invariant identity |
| $\tau|_{A^{\pm}},N|_{A^{\pm}}$ | the four sector invariants |

## Further Reading

- [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html). The congruence action and its relation with the unitary group.
- [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html). The two sectors and the product split.
- [The Spectrum, the Symmetric Functions and the One Identity on the Two Sectors](synthesis-the-spectrum-and-symmetric-functions-of-the-two-sectors.html). The biquaternion instance.
- [Unitary Similarity and Congruence on the Two Sectors](unitary-similarity-and-congruence-on-the-two-sectors.html). The two group actions compared.
- [The Spectrum and the Symmetric Functions on the Two Sectors](the-spectrum-and-symmetric-functions-on-the-two-sectors.html). The reduced polynomial and its invariance.
- [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html). The invariance of the cone.
