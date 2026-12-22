# __Bit Accounting on an Informational Sector: Congruence, Dyadic Approximation and Bit Loss__

## Introduction

Let $A$ be a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra with canonical positive trace $\tau$. Fix a complex basis of $A$; the algebra is then identified with $\mathbb C^d$, where
$$
d=\dim_{\mathbb C}A=\sum_i n_i^2
\qquad\text{for }A\cong\bigoplus_iM_{n_i}(\mathbb C),
$$
and with $\mathbb R^{2d}$ as a real vector space. An element $a\in A$ has $d$ complex coordinates and $2d$ real coordinates. No coordinate ambiguity is left unspecified once the basis is chosen.

This is a finite-precision bit-accounting article. The bits counted are bits of the coordinates of $a$ in a dyadic lattice and in a congruence class modulo $2^q$. They are not a von Neumann entropy and not an entanglement measure; the relation to [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html) and [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html) is by analogy of bit budgets, not by identification of the two quantities. **Scope.** The lattice below is on the full $2d$-real-coordinate algebra $A$. This is an encoding note, not a state-space article; the Hermitian slice $A^+$, which carries $d$ real coordinates in a compatible real basis, has its own version of the count in the section *The Hermitian Slice*.

## The Lattice and Congruence

**Definition (dyadic lattice).** Put
$$
\Lambda_0=\mathbb Z[i]^d\subset\mathbb C^d
\cong\mathbb Z^{2d}\subset\mathbb R^{2d},
$$
where $\mathbb Z[i]=\{m+in:m,n\in\mathbb Z\}$. For an integer $b\ge0$, define
$$
\Lambda_b=2^{-b}\Lambda_0.
$$
Thus a point of $\Lambda_b$ has each real coordinate of the form $k\,2^{-b}$ with $k\in\mathbb Z$, and each complex coordinate of the form $(k+i\ell)2^{-b}$.

**Definition (congruence modulo $2^q$).** For $a,a_1\in\Lambda_b$ and an integer $q\ge0$, write
$$
a\equiv a_1\pmod{2^q}
\quad\Longleftrightarrow\quad
a-a_1\in2^q\Lambda_0.
$$
Entrywise this means:
- in $\mathbb C^d$: each of the $d$ complex coordinates differs by an element of $2^q\mathbb Z[i]$;
- in $\mathbb R^{2d}$: each of the $2d$ real coordinates differs by an integer multiple of $2^q$.

The congruence is in the chosen coordinate basis. If a congruence is imposed entrywise in a matrix representation $M_n(\mathbb C)$, that must be stated separately, because a basis change does not preserve entrywise integrality in general.

**Bit count per coordinate in $\Lambda_0$.** An element of $\Lambda_0=\mathbb Z[i]^d$ modulo $2^q$ has:
- for each real coordinate: a residue class in $\mathbb Z/2^q\mathbb Z$, hence $q$ bits;
- for each complex coordinate (two real coordinates): a residue class in $(\mathbb Z/2^q\mathbb Z)^2$, hence $2q$ bits;
- for a full element of $A$ ($d$ complex, $2d$ real coordinates): $2dq$ bits.

Equivalently, the number of residue classes in $\Lambda_0/2^q\Lambda_0$ is
$$
(2^{2q})^d=2^{2dq}.
$$

## Packing and Rounding

**Proposition (rounding).** For every real vector $x\in\mathbb R^{2d}$, there is a point $a\in\Lambda_b$ such that in every real coordinate
$$
|x_j-a_j|\le 2^{-b-1}.
$$
Consequently the Euclidean rounding error is at most
$$
\|x-a\|_2\le\sqrt{2d}\,2^{-b-1}=2^{(1/2)\log_2(2d)-b-1}.
$$

*Proof.* Each real coordinate is rounded to the nearest element of $2^{-b}\mathbb Z$; the spacing is $2^{-b}$, so the error is at most half the spacing. Summing the squares of $2d$ coordinate errors gives the Euclidean bound.

**Density reduction by congruence.** At dyadic resolution $b$, taking a congruence class modulo $2^q$ fixes $q$ bits per real coordinate out of the $b+q$ bits that specify a dyadic value together with its congruence class. Equivalently:
- per real coordinate, the admissible set is a fraction $2^{-q}$ of the unrestricted choices; the bit count retained is $b$, the bit loss in the congruence sector is $q$;
- per complex coordinate, the fraction is $2^{-2q}$ and the loss is $2q$ bits;
- per full element of $A$, the fraction is $2^{-2dq}$ and the loss is $2dq$ bits.

This is the exact coordinatewise accounting; the logarithm base $2$ of the number of allowed lifts in the dyadic sector is $b$ per real coordinate, and the congruence restriction reduces the unrestricted count by the corresponding power of $2$. For a general dyadic resolution $b$, the quotient $\Lambda_b/2^q\Lambda_0$ has $2^{2d(b+q)}$ classes. The congruence-sector count $2^{2dq}$ listed in the tables counts the residue choices modulo $2^q$ alone.

## The Congruence Fraction

Let $b,q\ge0$ with $b+q>0$. In a real coordinate the dyadic precision contributes $b$ bits and the congruence class contributes $q$ bits. The **congruence fraction** is
$$
\beta=\frac{b}{b+q}.
$$
It is the fraction of the total per-coordinate bit budget that is carried by the dyadic precision; the remaining fraction
$$
1-\beta=\frac{q}{b+q}
$$
is carried by the congruence class.

**Limits.**
- $b=q$: $\beta=1/2$; the dyadic and congruence bits are equal.
- $b\gg q$: $\beta\to1$; dyadic precision dominates and the congruence accounts for a vanishing fraction.
- $b\ll q$: $\beta\to0$; the congruence class dominates.
- $q=0$: $\beta=1$; pure dyadic lattice $\Lambda_b$ with no congruence.
- $b=0$: $\beta=0$; pure congruence in $\Lambda_0=\mathbb Z[i]^d$.

## Worked Examples

### One Real Coordinate

Let $x\in\mathbb R$ and $a\in2^{-b}\mathbb Z$. Then:
- dyadic precision: $b$ bits; rounding error $\le2^{-b-1}$;
- congruence modulo $2^q$: $q$ bits, corresponding to one of $2^q$ residue classes;
- total: $b+q$ bits; congruence fraction $\beta=b/(b+q)$.

For $b=3$, $q=2$: total $5$ bits ($3$ dyadic $+2$ congruence), $\beta=3/5=0.6$, rounding error at most $2^{-4}=1/16$, and $2^2=4$ residue classes. For $b=2$, $q=1$: $3$ bits, $\beta=2/3$, error at most $1/8$, two residue classes.

### One Complex Coordinate

Let $z=x+iy\in\mathbb C$, with precision $b$. Then:
- dyadic precision: $2b$ bits (real and imaginary parts), coordinatewise error $\le2^{-b-1}$ in each part; Euclidean error $\le\sqrt2\,2^{-b-1}$;
- congruence modulo $2^q$: $2q$ bits, hence $2^{2q}$ congruence residue classes;
- total: $2(b+q)$ bits; congruence fraction $\beta=b/(b+q)$.

For $b=3$, $q=2$: $10$ bits total ($6$ dyadic $+4$ congruence), $\beta=0.6$, $16$ congruence residue classes, error at most $1/16$ per real part and at most $\sqrt2/16\approx0.0884$ in the complex plane.

### One Full Element of $A$

An element $a\in A$ has $d$ complex coordinates, hence $2d$ real coordinates. Then:
- dyadic precision: $2db$ bits, with each real coordinate error at most $2^{-b-1}$ and Euclidean error at most $\sqrt{2d}\,2^{-b-1}$;
- congruence modulo $2^q$: $2dq$ bits, hence $2^{2dq}$ residue classes;
- total: $2d(b+q)$ bits; congruence fraction $\beta=b/(b+q)$.

**Examples for matrix blocks.**

| algebra | $d=\dim_{\mathbb C}A$ | real coordinates | bits at precision $b$ | congruence bits at modulus $q$ |
| --- | ---: | ---: | ---: | ---: |
| $M_2(\mathbb C)$ | $4$ | $8$ | $8b$ | $8q$ |
| $M_n(\mathbb C)$ | $n^2$ | $2n^2$ | $2n^2b$ | $2n^2q$ |
| $\mathbb C$ | $1$ | $2$ | $2b$ | $2q$ |

For $A=M_n(\mathbb C)$ at $b=3$, $q=2$: dyadic $6n^2$ bits, congruence $4n^2$ bits, total $10n^2$ bits, $\beta=3/5$.

### The Hermitian Slice

An element of the Hermitian slice $A^+$ has $d$ real coordinates in a compatible real basis (for a single matrix block $M_n(\mathbb C)$, the $n^2$ real coordinates of an $n\times n$ Hermitian matrix: $n$ real diagonal entries and $n(n-1)/2$ complex off-diagonal entries, hence $n+2\cdot n(n-1)/2=n^2$ real coordinates). With the lattice $\Lambda_0^+=\mathbb Z^d$ in these coordinates and $\Lambda_b^+=2^{-b}\Lambda_0^+$:
- dyadic precision: $db$ bits, each real coordinate error at most $2^{-b-1}$, Euclidean error at most $\sqrt d\,2^{-b-1}$;
- congruence modulo $2^q$: $dq$ bits, hence $2^{dq}$ residue classes;
- total: $d(b+q)$ bits; congruence fraction $\beta=b/(b+q)$.

For $A=M_2(\mathbb C)$, $d=4$: the Hermitian slice has $4$ real coordinates, dyadic $4b$ bits and congruence $4q$ bits, half the coordinate count of the full algebra. For $A=M_n(\mathbb C)$, $d=n^2$, the Hermitian slice has $n^2$ real coordinates against $2n^2$ real coordinates for the full algebra.

## Residue Class Checks

1. **Full algebra modulo $2^q$.** The quotient $\Lambda_0/2^q\Lambda_0$ has $2^{2dq}$ elements. For $A=M_2(\mathbb C)$ and $q=2$, this is $2^{16}=65536$; the Hermitian slice has $2^{4\cdot2}=2^8=256$ classes.
2. **One complex coordinate modulo $2^q$.** The quotient is $(\mathbb Z/2^q\mathbb Z)^2$ of size $2^{2q}$; for $q=3$, $64$ classes.
3. **Packing consistency.** The number of dyadic points in a fundamental cube of side $1$ at resolution $b$ is $2^{2db}$; the congruence class fixes $2dq$ binary choices, and the total number of labelled classes at resolution $b$ is $2^{2d(b+q)}$.
4. **Hermitian slice.** The real dimension of $A^+$ equals the complex dimension of $A$ when $A$ is a full matrix algebra; for a general finite-dimensional complex $\mathrm{C}^{*}$-algebra it equals $\dim_{\mathbb C}A=\sum_i n_i^2$. This is the dimension identity $\dim_{\mathbb R}A^+=\dim_{\mathbb C}A$ proved in [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html).

## Scope and Distinctions

1. **Coordinate bits are not entropy.** The count $2d(b+q)$ is a raw coordinate budget; the von Neumann entropy of a state is a different quantity computed from the eigenvalues and the trace.
2. **Basis dependence.** The lattice $\Lambda_0$ depends on the chosen complex basis of $A$. A change of basis by a matrix with non-integral entries does not preserve the lattice or the entrywise congruence; claims about bit loss must specify the basis.
3. **Congruence versus precision.** The dyadic precision $b$ is the number of fractional binary digits retained; the modulus $q$ is the number of binary digits discarded in each coordinate by the congruence. The fraction $\beta=b/(b+q)$ is their ratio per coordinate, not a state-dependent information quantity.
4. **No physical dimension.** The count is an algebraic encoding count; no spacetime, dynamics or physical bit is introduced.

## Summary

| object | general formula | $A=M_n(\mathbb C)$ |
|---|---|---|
| complex dimension $d$ | $\sum_i n_i^2$ | $n^2$ |
| real dimension | $2d$ | $2n^2$ |
| Hermitian dimension | $d$ | $n^2$ |
| dyadic bits at precision $b$ | $2db$ | $2n^2b$ |
| congruence bits at modulus $q$ | $2dq$ | $2n^2q$ |
| total bits | $2d(b+q)$ | $2n^2(b+q)$ |
| congruence classes mod $2^q$ | $2^{2dq}$ | $2^{2n^2q}$ |
| congruence fraction | $\beta=b/(b+q)$ | $b/(b+q)$ |
| rounding error | $\le\sqrt{2d}\,2^{-b-1}$ | $\le\sqrt{2}\,n\,2^{-b-1}$ |

## Further Reading

- [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html). The Hermitian slice and the dimension identity $\dim_{\mathbb R}A^+=\dim_{\mathbb C}A$.
- [The Informational Sector of the Matrix Algebras](the-informational-sector-of-the-matrix-algebras.html). The dimension count for $M_n(\mathbb C)$, $M_n(\mathbb R)$ and $M_n(\mathbb H)$.
- [Congruence, Dyadic Approximation and Bit Loss](congruence-dyadic-approximation-and-bit-loss.html). The classical Part III treatment of congruence and dyadic approximation.
- [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html). The entropy, distinguished from coordinate bit counts.
- [The Finite-Dimensional Lifts of the Classical Asymptotic Theorems](finite-dimensional-lifts-of-the-classical-asymptotic-theorems.html). The overview of the lifts.
