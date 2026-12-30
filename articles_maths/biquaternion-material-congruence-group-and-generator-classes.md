# __Biquaternion Material: The Congruence Group and Generator Classes__

<!-- Material thermal structure: no state, no positive cone, no Gibbs state, no entropy. -->

## Introduction

In the biquaternion algebra $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ the congruence group is the algebraic Lorentz group: its effective part is $\mathrm{PSL}_2(\mathbb C)\cong\mathrm{SO}^{+}(1,3)$, acting on both sectors of $\mathbb B$. This article computes the group, its kernel, the induced action on the material slice and the four classes of traceless generators. No state, positive cone, Gibbs state or entropy is assumed.

**Conventions.** The basis is $e_t=1,e_x,e_y,e_z$, with $e_x^{2}=e_y^{2}=e_z^{2}=e_t$, $e_xe_y=e_z$ cyclic, and central $i$ with $i^{2}=-1$, $i^{*}=-i$. The involution is $(\lambda\otimes q)^{*}=\overline\lambda\otimes\bar q$. The sectors are
$$
\mathbb B_{\Psi}=\{q_t e_t+i\vec q\},\qquad
\mathbb B_{\Phi}=\{iq'_te_t+\vec q\},
$$
with $N(iq'_te_t+\vec q)=-q_t'^{2}+\lvert\vec q\rvert^{2}$ of signature $(3,1)$ and $\mathbb B_{\Phi}\cong\mathfrak u(2)$ as a real Lie algebra. The congruence is $C_g(x)=gx g^{*}$.

## The Congruence Group

**The norm.** On $\mathbb B$ the norm is multiplicative and $\sigma$-invariant:
$$
N(xy)=N(x)N(y),\qquad N(x^{*})=\overline{N(x)}.
$$
The congruence preserves both sectors and multiplies the norm by $\lvert N(g)\rvert^{2}$:
$$
N(C_g x)=\lvert N(g)\rvert^{2}N(x).
$$
The preserving subgroup is therefore
$$
G_N=\{g\in\mathbb B:\lvert N(g)\rvert=1\}.
$$

**The kernel.** Let $z=e^{i\theta}e_t$ be a central phase, $\theta\in\mathbb R$. Then $z^{*}=e^{-i\theta}e_t=z^{-1}$ and
$$
C_z(x)=zxz^{-1}=x.
$$
Hence the central phase circle
$$
K=\{e^{i\theta}e_t:\theta\in\mathbb R\}\cong U(1)
$$
lies in the kernel of the congruence. The effective group is
$$
G_N/K\cong\mathrm{PSL}_2(\mathbb C)\cong\mathrm{SO}^{+}(1,3),
$$
the identity component of the Lorentz congruence group.

**The action on the material slice.** Write $g=a e_t+i\vec b$ with $a\in\mathbb C$, $\vec b\in\mathbb C^{3}$, and a material element as $x=iq'_te_t+\vec q$ with $q'_t\in\mathbb R,\vec q\in\mathbb R^{3}$. The product $gxg^{*}$ is again of the form $iq'_t{}' e_t+\vec q'$ with real $q'_t{}'$ and $\vec q'$: the sector is preserved. On the coordinates the action is a Lorentz transformation (up to the central phase), and it leaves $N$ invariant when $g\in G_N$. The orbit structure is analysed in [Biquaternion Material: Hyperbolic Orbits and the Level Sets of $N$](biquaternion-material-hyperbolic-orbits-and-level-sets.html).

## The Congruence Lie Algebra

The derivative at the identity of $C_{e^{tX}}$ is
$$
D_X(x)=Xx+xX^{*}.
$$
The effective traceless algebra is $\mathfrak{sl}(2,\mathbb C)_{\mathbb R}$ of real dimension six. It splits into the material (anti-Hermitian) and informational (Hermitian traceless) parts:
$$
\mathfrak{sl}(2,\mathbb C)_{\mathbb R}
=\mathbb B_{\Phi,\mathrm{tr}}\oplus\mathbb B_{\Psi,\mathrm{tr}},
$$
where
$$
\mathbb B_{\Phi,\mathrm{tr}}=\{\vec q:\vec q\in\mathbb R^{3}\}\quad(\text{rotations}),
\qquad
\mathbb B_{\Psi,\mathrm{tr}}=\{i\vec q:\vec q\in\mathbb R^{3}\}\quad(\text{boosts}).
$$
The trace is the normalized trace $\tau$ with $\tau(e_t)=1$: $\tau(iq'_te_t)=iq'_t$ and $\tau(\vec q)=\tau(i\vec q)=0$, so the traceless condition removes the $e_t$ component. The material internal Lie algebra $\mathbb B_{\Phi}\cong\mathfrak u(2)$ is compact; the boost directions lie in $\mathbb B_{\Psi,\mathrm{tr}}$, not in $\mathbb B_{\Phi}$.

## The Four Classes of Generators

For a traceless element $X\in\mathfrak{sl}(2,\mathbb C)_{\mathbb R}$, put
$$
\Delta=-\det X=\frac12\operatorname{tr}(X^{2})=\mu^{2}\quad\text{if }X\text{ has eigenvalues }\pm\mu .
$$
The four classes are determined by $\Delta$:

| class | $\Delta$ | eigenvalues | representative | geometry |
|---|---|---|---|---|
| elliptic | $-\lambda^{2}<0$ | $\pm i\lambda$ | $X=\vec e_x$ | compact rotation |
| hyperbolic | $+\lambda^{2}>0$ | $\pm\lambda$ | $X=i\vec e_x$ | boost, non-compact hyperbola |
| parabolic | $0$ | $0,0$ (Jordan block) | $X=\vec e_x+i\vec e_y$ | null rotation |
| loxodromic | non-real | $\pm\mu$, $\mu^{2}=\Delta$ | $X=(1+i)\vec e_x$ | boost times rotation |

**Verification of the representatives.**

- Elliptic: $\vec e_x^{2}=-e_t$, so $\Delta=-1$ and the eigenvalues are $\pm i$; $\exp(t\vec e_x)=\cos t\,e_t+\sin t\,\vec e_x$ is periodic with period $2\pi$.
- Hyperbolic: $(i\vec e_x)^{2}=i^{2}\vec e_x^{2}=(-1)(-e_t)=+e_t$, so $\Delta=+1$ and the eigenvalues are $\pm1$; $\exp(\theta i\vec e_x)=\cosh\theta\,e_t+i\sinh\theta\,\vec e_x$ is the boost flow.
- Parabolic: $(\vec e_x+i\vec e_y)^{2}=\vec e_x^{2}+i(\vec e_x\vec e_y+\vec e_y\vec e_x)+i^{2}\vec e_y^{2}=-e_t+0+e_t=0$; the generator is nilpotent, $\Delta=0$.
- Loxodromic: $((1+i)\vec e_x)^{2}=(1+i)^{2}\vec e_x^{2}=2i(-e_t)=-2i e_t$, so $\Delta=-2i\notin\mathbb R$; the eigenvalues are $\pm\sqrt{-2i}=\pm(1-i)$, with both growth and rotation.

**Normalisation of the flow.** The congruence flow is generated by $g_\theta=\exp(\theta X/2)$ when $X$ is the Lie-algebra generator of the rotor; the factor $1/2$ is the spinor convention. Thus the boost rotor is
$$
g_\theta=\exp(\theta i\vec u/2)=\cosh(\theta/2)e_t+i\sinh(\theta/2)\vec u,
$$
and the rotation rotor is $R_t=\exp(t\vec u)=\cos t\,e_t+\sin t\,\vec u$.

## The Effective Algebra and the Internal Compact Part

The split $\mathfrak{sl}(2,\mathbb C)_{\mathbb R}=\mathbb B_{\Phi,\mathrm{tr}}\oplus\mathbb B_{\Psi,\mathrm{tr}}$ has three real dimensions on each side:

- $\mathbb B_{\Phi,\mathrm{tr}}=\mathbb R^{3}$ with the commutator bracket is $\mathfrak{su}(2)$ (equivalently the Lie algebra of rotations); its flow has compact closure and periodic orbits.
- $\mathbb B_{\Psi,\mathrm{tr}}=i\mathbb R^{3}$ is the boost subspace; its generators are Hermitian and produce hyperbolic one-parameter subgroups. It is not a Lie subalgebra: $[\mathbb B_{\Psi,\mathrm{tr}},\mathbb B_{\Psi,\mathrm{tr}}]\subseteq\mathbb B_{\Phi,\mathrm{tr}}$ (the commutator of two boosts is a rotation), while $[\mathbb B_{\Phi,\mathrm{tr}},\mathbb B_{\Psi,\mathrm{tr}}]\subseteq\mathbb B_{\Psi,\mathrm{tr}}$.

The material internal Lie algebra $\mathbb B_{\Phi}=\mathbb R i e_t\oplus\vec{\mathbb R}^{3}\cong\mathfrak u(2)=\mathfrak u(1)\oplus\mathfrak{su}(2)$ contains the compact centre $i\mathbb R e_t$ and the compact rotations. It contains no boost generator: every internal one-parameter subgroup is compact. The hyperbolic congruence is generated from $\mathbb B_{\Psi,\mathrm{tr}}$ and acts on $\mathbb B_{\Phi}$ from outside.

## Boundary

No state, positive cone, Gibbs state, entropy or KMS condition is defined here. The group $G_N$ and its generator classes are algebraic data; the material slice has no positive cone.

## Summary

In $\mathbb B$ the congruence group preserving $N$ is $G_N=\{g:\lvert N(g)\rvert=1\}$; the central phase circle $K=\{e^{i\theta}e_t\}$ acts trivially, and $G_N/K\cong\mathrm{PSL}_2(\mathbb C)\cong\mathrm{SO}^{+}(1,3)$. The congruence preserves both sectors and acts on $\mathbb B_{\Phi}$ by Lorentz transformations. The effective traceless Lie algebra splits as $\mathbb B_{\Phi,\mathrm{tr}}\oplus\mathbb B_{\Psi,\mathrm{tr}}$, rotations and boosts. Generators fall into four classes according to $\Delta=-\det X$: elliptic ($\Delta<0$), hyperbolic ($\Delta>0$), parabolic ($\Delta=0$) and loxodromic ($\Delta\notin\mathbb R$), with representatives $\vec e_x$, $i\vec e_x$, $\vec e_x+i\vec e_y$ and $(1+i)\vec e_x$. The internal Lie algebra $\mathbb B_{\Phi}\cong\mathfrak u(2)$ is compact and contains no hyperbolic flow.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ | biquaternion algebra |
| $C_g(x)=gxg^{*}$ | congruence |
| $G_N=\{g:\lvert N(g)\rvert=1\}$ | norm-preserving congruence group |
| $K=\{e^{i\theta}e_t\}$ | central phase kernel |
| $\mathfrak{sl}(2,\mathbb C)_{\mathbb R}=\mathbb B_{\Phi,\mathrm{tr}}\oplus\mathbb B_{\Psi,\mathrm{tr}}$ | rotation/boost split |
| $\Delta=-\det X$ | generator discriminant |
| $\vec e_x,i\vec e_x,\vec e_x+i\vec e_y,(1+i)\vec e_x$ | elliptic, hyperbolic, parabolic, loxodromic representatives |

## Further Reading

- [The Congruence Group and Its Four Classes of One-Parameter Subgroups](the-congruence-group-and-its-four-parameter-classes.html). The general version.
- [Biquaternion Material: Hyperbolic Orbits and the Level Sets of $N$](biquaternion-material-hyperbolic-orbits-and-level-sets.html). The hyperbolic class on $\mathbb B_{\Phi}$.
- [Biquaternion Material: Rapidity and the Thermal Parameter](biquaternion-material-rapidity-and-the-thermal-parameter.html). The boost parameter.
- [The Biquaternion Material Internal Lie Algebra $\mathfrak u(2)$ and Its Periodic Flows](biquaternion-material-internal-lie-algebra-u2-and-its-periodic-flows.html). The compact internal part.
- [Biquaternion Material: The Signature Obstruction to a Thermal Circle](biquaternion-material-signature-obstruction-to-a-thermal-circle.html). The signature $(3,1)$.
