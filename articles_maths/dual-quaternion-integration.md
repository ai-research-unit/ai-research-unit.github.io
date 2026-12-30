# __Dual-Quaternion Integration__

## Introduction

Integration of dual-quaternion-valued functions is integration of eight real component functions. This article records line and surface integrals, the fundamental theorem for exact forms, the splitting into primary and dual parts and the residue convention at the radical.

## Componentwise Integration

**Definition.** For a function $f:\Omega\subset \mathbb{C}_{\mathrm{dln}}\mathbb{H}\to \mathbb{C}_{\mathrm{dln}}\mathbb{H}$ and a measurable set or a parametrised curve, the integral is defined componentwise in the eight real coordinates.

**Proposition.** If $f=f_0+\varepsilon f_1$, then
$$
\int_\gamma f=\int_\gamma f_0+\varepsilon\int_\gamma f_1,
$$
and the integral is linear and satisfies the usual estimate $\|\int_\gamma f\|\le\int_\gamma\|f\|$.

*Proof.* The coordinates of $f$ are the coordinates of $f_0$ and $f_1$; linearity and the estimate are the real integral properties componentwise.

## Line and Surface Integrals

**Definition.** Along a piecewise smooth curve $\gamma(t)$, $t\in[a,b]$, the line integral of a function times the path element is ordered:
$$
\int_\gamma f\,dq=\int_a^b f(q(t))\,q'(t)\,dt.
$$

**Proposition.** The line integral splits into the primary and dual integrals; the order $f\,dq$ is essential because $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is non-commutative.

*Proof.* Substitute $q(t)=q_0(t)+\varepsilon q_1(t)$ and $q'(t)=q_0'(t)+\varepsilon q_1'(t)$; multiply and collect the primary and dual parts. The multiplication is non-commutative, so $f\,dq$ differs from $dq\,f$.

**Theorem (fundamental theorem for exact forms).** If $F$ is $C^1$ on a domain of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ and $dF$ denotes its Frechet derivative, then
$$
\int_\gamma dF=\int_a^b\frac{d}{dt}F(q(t))\,dt=F(q(b))-F(q(a)).
$$
For a closed curve the integral vanishes.

*Proof.* The chain rule gives $dF(q(t))q'(t)=\frac{d}{dt}F(q(t))$; integrate in $t$.

**Proposition (Stokes).** For a $C^1$ $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$-valued $k$-form on a domain, the Stokes theorem holds componentwise, with the wedge product taken in the coefficient algebra:
$$
\int_{\partial M}\omega=\int_M d\omega.
$$

*Proof.* Each real coordinate of $\omega$ is an ordinary real-valued form and satisfies Stokes; assemble the components with the algebra coefficients.

## Residues at the Radical

**Definition.** On the commutative dual-number line $\{a+\varepsilon b:a,b\in\mathbb{R}\}$ a function has a Laurent expansion in a dual parameter; its **residue** at a pole $a$ is the coefficient of $(q-a)^{-1}$.

**Proposition.** In the full dual quaternion algebra, the residue theorem does not hold in the naive form: the non-commutative Cauchy problem and the zero divisors obstruct contour deformation. The residue at the radical $\varepsilon\mathbb{H}$ is the coefficient of $\varepsilon$ in a normal form, and integrals of functions with values in the radical reduce to real-valued integrals of the dual component.

*Proof.* The obstruction to the Cauchy theorem is the absence of a contour-independent primitive when the path surrounds zero divisors; on the commutative subalgebra $\mathbb{R}[\varepsilon]$ the ordinary dual-number calculus applies and the residue is the coefficient of $\varepsilon$.

## Summary

Integration is componentwise: $\int f=\int f_0+\varepsilon\int f_1$; line integrals are ordered and the fundamental theorem gives $\int_\gamma dF=F(b)-F(a)$. Stokes holds componentwise, while the residue at the radical is understood in the commutative dual-number subalgebra as the coefficient of $(q-a)^{-1}$; non-commutativity and zero divisors preclude a full quaternion residue theorem.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\int_\gamma f\,dq$ | Ordered line integral |
| $dF$ | Frechet derivative |
| $\operatorname{Res}_a$ | Residue in the commutative dual-number subalgebra |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
