# __Biquaternion Bit Accounting: Congruence, Dyadic Approximation and Bit Loss__

## Introduction

This article fixes an explicit coordinate lattice for the biquaternion algebra and counts bits. The algebra is represented as
$$
\mathbb B\cong\mathbb C^4\cong\mathbb R^8
$$
using the quaternion basis $\{e_t,\vec e_x,\vec e_y,\vec e_z\}$ with complex coefficients. An element is written
$$
\tilde Q=z_0e_t+z_1\vec e_x+z_2\vec e_y+z_3\vec e_z,
\qquad z_m=a_m+ib_m,\quad a_m,b_m\in\mathbb R.
$$
Thus $\tilde Q$ has four complex coordinates and eight real coordinates. No coordinate ambiguity is left unspecified.

This is a finite-precision bit-accounting article. The bits counted are bits of the coordinates of $\tilde Q$ in a dyadic lattice and in a congruence class modulo $2^q$. They are not a von Neumann entropy and not an entanglement measure; the relation to *Informational Theory on Biquaternions* and *Biquaternion Registers* is by analogy of bit budgets, not by identification of the two quantities. **Scope.** The lattice below is on the full eight-real-coordinate algebra $\mathbb B$. This is an encoding note, not a state-space article; the Hermitian slice $\mathbb B_\Psi$, which carries four real coordinates, has its own version of the count in §*The Hermitian Slice*.

The general finite-dimensional counterpart is [Bit Accounting on an Informational Sector: Congruence, Dyadic Approximation and Bit Loss](bit-accounting-on-an-informational-sector.html).

## The Lattice and Congruence

**Definition (dyadic lattice).** Put
$$
\Lambda_0=\mathbb Z[i]^4\subset\mathbb C^4
\cong\mathbb Z^8\subset\mathbb R^8,
$$
where $\mathbb Z[i]=\{m+in:m,n\in\mathbb Z\}$. For an integer $b\ge0$, define
$$
\Lambda_b=2^{-b}\Lambda_0.
$$
Thus a point of $\Lambda_b$ has each real coordinate of the form $k\,2^{-b}$ with $k\in\mathbb Z$, and each complex coordinate of the form $(k+i\ell)2^{-b}$.

**Definition (congruence modulo $2^q$).** For $\tilde Q,\tilde Q_1\in\Lambda_b$ and an integer $q\ge0$, write
$$
\tilde Q\equiv \tilde Q_1\pmod{2^q}
\quad\Longleftrightarrow\quad
\tilde Q-\tilde Q_1\in2^q\Lambda_0.
$$
Entrywise this means:
- in $\mathbb C^4$: each of the four complex coordinates differs by an element of $2^q\mathbb Z[i]$;
- in $\mathbb R^8$: each of the eight real coordinates differs by an integer multiple of $2^q$.

The congruence is in the quaternion coordinate basis. If a congruence is imposed entrywise in a matrix representation $M_2(\mathbb C)$, that must be stated separately, because a basis change does not preserve entrywise integrality in general.

**Bit count per coordinate in $\Lambda_0$.** An element of $\Lambda_0=\mathbb Z[i]^4$ modulo $2^q$ has:
- for each real coordinate: a residue class in $\mathbb Z/2^q\mathbb Z$, hence $q$ bits;
- for each complex coordinate (two real coordinates): a residue class in $(\mathbb Z/2^q\mathbb Z)^2$, hence $2q$ bits;
- for a full biquaternion element (four complex, eight real coordinates): $8q$ bits.

Equivalently, the number of residue classes in $\Lambda_0/2^q\Lambda_0$ is
$$
(2^{2q})^4=2^{8q}.
$$

## Packing and Rounding

**Proposition (rounding).** For every real vector $x\in\mathbb R^8$, there is a point $\tilde Q\in\Lambda_b$ such that in every real coordinate
$$
|x_j-\tilde Q_j|\le 2^{-b-1}.
$$
Consequently the Euclidean rounding error is at most
$$
\|x-\tilde Q\|_2\le\sqrt{8}\,2^{-b-1}=2^{1/2-b}.
$$

*Proof.* Each real coordinate is rounded to the nearest element of $2^{-b}\mathbb Z$; the spacing is $2^{-b}$, so the error is at most half the spacing. Summing the squares of eight coordinate errors gives the Euclidean bound.

**Density reduction by congruence.** At dyadic resolution $b$, taking a congruence class modulo $2^q$ fixes $q$ bits per real coordinate out of the $b+q$ bits that specify a dyadic value together with its congruence class. Equivalently:
- per real coordinate, the admissible set is a fraction $2^{-q}$ of the unrestricted congruence choices; the bit count retained is $b$, the bit loss in the congruence sector is $q$;
- per complex coordinate, the fraction is $2^{-2q}$ and the loss is $2q$ bits;
- per full biquaternion element, the fraction is $2^{-8q}$ and the loss is $8q$ bits.

This is the exact coordinatewise accounting; the logarithm base $2$ of the number of allowed lifts in the dyadic sector is $b$ per real coordinate, and the congruence restriction reduces the unrestricted count by the corresponding power of $2$. For a general dyadic resolution $b$, the quotient $\Lambda_b/2^q\Lambda_0$ has $2^{8(b+q)}$ classes. The congruence-sector count $2^{8q}$ listed in the tables counts the residue choices modulo $2^q$ alone.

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
- $b=0$: $\beta=0$; pure congruence in $\Lambda_0=\mathbb Z[i]^4$, the case counted in the previous section.

## Worked Examples

### One Real Coordinate

Let $x\in\mathbb R$ and $\tilde Q\in2^{-b}\mathbb Z$. Then:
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

### One Full Biquaternion Element

An element $\tilde Q\in\mathbb B$ has four complex coordinates, hence eight real coordinates. Then:
- dyadic precision: $8b$ bits, with each real coordinate error at most $2^{-b-1}$ and Euclidean error at most $2^{1/2-b}$;
- congruence modulo $2^q$: $8q$ bits, hence $2^{8q}$ residue classes;
- total: $8(b+q)$ bits; congruence fraction $\beta=b/(b+q)$.

**Examples.**

| precision $b$ | modulus $q$ | dyadic bits | congruence bits | total bits | $\beta$ | congruence classes mod $2^q$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0$ | $2$ | $0$ | $16$ | $16$ | $0$ | $2^{16}=65536$ |
| $2$ | $0$ | $16$ | $0$ | $16$ | $1$ | $1$ |
| $1$ | $3$ | $8$ | $24$ | $32$ | $1/4$ | $2^{24}$ |
| $3$ | $1$ | $24$ | $8$ | $32$ | $3/4$ | $2^8=256$ |
| $2$ | $2$ | $16$ | $16$ | $32$ | $1/2$ | $2^{16}$ |
| $3$ | $2$ | $24$ | $16$ | $40$ | $3/5$ | $2^{16}$ |

The second row is pure dyadic precision; the first is pure congruence in $\mathbb Z[i]^4$.

### The Hermitian Slice

An element of the Hermitian slice has four real coordinates,
$$
\tilde Q=q_t e_t+i\bigl(q'_x\vec e_x+q'_y\vec e_y+q'_z\vec e_z\bigr),
\qquad q_t,q'_x,q'_y,q'_z\in\mathbb R,
$$
in the real basis $\{e_t,i\vec e_x,i\vec e_y,i\vec e_z\}$. With the lattice $\Lambda_0^\Psi=\mathbb Z^4$ in these coordinates and $\Lambda_b^\Psi=2^{-b}\Lambda_0^\Psi$:
- dyadic precision: $4b$ bits, each real coordinate error at most $2^{-b-1}$, Euclidean error at most $\sqrt4\,2^{-b-1}=2^{-b}$;
- congruence modulo $2^q$: $4q$ bits, hence $2^{4q}$ residue classes;
- total: $4(b+q)$ bits; congruence fraction $\beta=b/(b+q)$.

For $b=3$, $q=2$: $20$ bits total ($12$ dyadic $+8$ congruence), $\beta=0.6$, $2^8=256$ congruence residue classes, Euclidean error at most $2^{-3}=1/8$.

| precision $b$ | modulus $q$ | dyadic bits | congruence bits | total bits | $\beta$ | congruence classes mod $2^q$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $0$ | $2$ | $0$ | $8$ | $8$ | $0$ | $2^{8}=256$ |
| $2$ | $0$ | $8$ | $0$ | $8$ | $1$ | $1$ |
| $1$ | $3$ | $4$ | $12$ | $16$ | $1/4$ | $2^{12}=4096$ |
| $3$ | $1$ | $12$ | $4$ | $16$ | $3/4$ | $2^{4}=16$ |
| $2$ | $2$ | $8$ | $8$ | $16$ | $1/2$ | $2^{8}=256$ |
| $3$ | $2$ | $12$ | $8$ | $20$ | $3/5$ | $2^{8}=256$ |

The second row is pure dyadic precision; the first is pure congruence in $\mathbb Z^4$.

## Residue Class Checks

1. **Modulo $2$ in one real coordinate.** $\mathbb Z/2\mathbb Z=\{0,1\}$ has $2^1=2$ classes, $1$ bit.
2. **Modulo $2$ in one complex coordinate.** $\mathbb Z[i]/2\mathbb Z[i]$ has representatives $\{0,1,i,1+i\}$: $2^2=4$ classes, $2$ bits.
3. **Modulo $2$ in $\mathbb Z[i]^4$.** There are $2^{8}=256$ classes, $8$ bits.
4. **Modulo $2^q$ in one real coordinate.** There are $2^q$ classes and $q$ bits. For $q=3$, $8$ classes.
5. **Modulo $2^2=4$ in one complex coordinate.** There are $2^{4}=16$ classes, $4$ bits; representatives $a+ib$ with $a,b\in\{0,1,2,3\}$.

## Scope and Distinctions

1. **Not an entanglement entropy.** The bits counted here are coordinate description bits of a biquaternion element or residue class. They do not measure correlations between tensor factors. In particular, the dyadic precision $b$ is not the Schmidt rank or the entropy of a reduced state; see *Informational Theory on Biquaternions* and *Biquaternion Registers*.
2. **Not a fixed invariant of the representation without specifying the basis.** The lattice $\Lambda_0=\mathbb Z[i]^4$ is tied to the quaternion basis $\{e_t,\vec e_x,\vec e_y,\vec e_z\}$ and the real/imaginary decomposition of the four complex coefficients. A different basis or a matrix representation has its own congruence definition and its own bit count; the counts are not automatically preserved.
3. **Coordinatewise versus global error.** The bound $2^{-b-1}$ is per real coordinate. The Euclidean bound follows by summing eight squares, not by claiming a sup norm of $2^{-b-1}$. The complex-coordinate bound is $\sqrt2\,2^{-b-1}$.
4. **No claim about arithmetic precision of multiplication.** The rounding error of a product can grow with the number of operations; the single-element rounding bound stated here is not an accumulated error bound for a computation.
5. **Ambient algebra versus Hermitian slice.** The eight-coordinate count is for a general $\tilde Q\in\mathbb B$; the state space of *Informational Theory on Biquaternions* is the four-coordinate Hermitian slice $\mathbb B_\Psi$, counted in §*The Hermitian Slice*.

## Summary

| object | bits | formula / value |
| --- | --- | --- |
| one real coordinate, pure congruence | $q$ | $2^q$ classes |
| one complex coordinate, pure congruence | $2q$ | $2^{2q}$ classes |
| full biquaternion, pure congruence | $8q$ | $2^{8q}$ classes |
| one real coordinate, dyadic + congruence | $b+q$ | rounding $2^{-b-1}$ |
| one complex coordinate, dyadic + congruence | $2(b+q)$ | Euclidean rounding $\sqrt2\,2^{-b-1}$ |
| full biquaternion, dyadic + congruence | $8(b+q)$ | Euclidean rounding $2^{1/2-b}$ |
| Hermitian slice, pure congruence | $4q$ | $2^{4q}$ classes |
| Hermitian slice, dyadic + congruence | $4(b+q)$ | Euclidean rounding $2^{-b}$ |
| congruence fraction | $\beta=b/(b+q)$ | limits $0,1$ at $b=0$, $q=0$ |

## Further Reading

- [Congruence, Dyadic Approximation and Bit Loss](congruence-dyadic-approximation-and-bit-loss.html). The general Part III treatment.
- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). Entropy of states, distinct from coordinate bits.
- [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html). Entanglement, distinct from lattice bit counts.
- [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html). The coordinate basis and norm conventions used here.
- [The Finite-Dimensional Lifts of the Classical Asymptotic Theorems](finite-dimensional-lifts-of-the-classical-asymptotic-theorems.html). The general finite-dimensional upstream.
