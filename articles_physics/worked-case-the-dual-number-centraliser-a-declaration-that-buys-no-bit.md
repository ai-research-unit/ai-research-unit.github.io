# __Worked Case: The Dual-Number Centraliser — a Declaration That Buys No Bit__

## Introduction

**The question.** The declared context $\mathbb{A}_{\vec u}=\mathbb{C}e_t\oplus\mathbb{C}(i\vec u)$ is one commutative two-dimensional subalgebra among many. Which other two-dimensional commutative centralisers exist, and does any of them carry a bit?

**The answer.** Take a non-Hermitian element whose vector part is isotropic, $\vec N^{2}=0$. Its centraliser is the dual numbers $\mathbb{C}[\varepsilon]/(\varepsilon^{2})$, two-dimensional and commutative, with **no** non-trivial idempotent: only $0$ and $e_t$. No Hermitian element reaches this row. **A declaration of this kind names a plane in the algebra and buys no two-valued observable.**

**The numbers.** The isotropic vector and the element:

$$
\vec N=\vec e_x+i\vec e_y,\qquad \vec N^{2}=0,\qquad
\tilde Q=e_t+\vec N,\qquad
\tilde Q^{2}=e_t+2\vec N .
$$

**The conventions.** The algebra and the norm are those of *Algebra and Element Conventions*; the centraliser table is that of [The Centraliser in the Biquaternion Algebra](../articles_maths/the-centraliser-in-the-biquaternion-algebra.html) as read in [The Dual-Number Context: A Declaration That Carries No Bit](the-dual-number-context-a-declaration-that-carries-no-bit.html). The centraliser of $\tilde Q$ is $\{X\in\mathbb{B}:X\tilde Q=\tilde QX\}$.

## 1. An Isotropic Vector

A vector $\vec v=a\vec e_x+b\vec e_y+c\vec e_z$ of $\mathbb{B}$ satisfies

$$
\vec v^{2}=-(a^{2}+b^{2}+c^{2})e_t ,
$$

because the cross terms cancel ($\vec e_{\imath}\vec e_{\jmath}+\vec e_{\jmath}\vec e_{\imath}=0$ for $\imath\neq\jmath$). So $\vec v^{2}=0$ iff $a^{2}+b^{2}+c^{2}=0$ — possible only over $\mathbb{C}$, and then with a complex coefficient.

**The example.** $a=1$, $b=i$, $c=0$:

$$
\vec N^{2}=-(1+i^{2})e_t=0 .
$$

Explicitly, $\vec N^{2}=\vec e_x^{2}+i(\vec e_x\vec e_y+\vec e_y\vec e_x)+i^{2}\vec e_y^{2}=-e_t+0+e_t=0$. **In the $2\times2$ representation** $\vec N\mapsto-i\sigma_x+\sigma_y$, a rank-one nilpotent matrix.

**Is $\vec N$ radial?** No: radial means the vector part squares to a non-zero multiple of $e_t$. Here it squares to zero. This is the "non-radial" row of the centraliser table.

## 2. The Element and Its Minimal Polynomial

$$
\tilde Q=e_t+\vec N,\qquad \tilde Q-e_t=\vec N,\qquad
(\tilde Q-e_t)^{2}=\vec N^{2}=0 .
$$

So $\tilde Q^{2}=2\tilde Q-e_t$: the minimal polynomial is $(X-1)^{2}$, of degree two with a **repeated** root. Two consequences, and they are the whole case:

- The element is not semisimple: it has one eigenvalue, $1$, with a non-diagonal Jordan block of size two.
- The eigenvalue is real and the scalar part is $1$; but $\tilde Q$ is neither Hermitian nor anti-Hermitian: $\tilde Q^{*}=e_t-\vec e_x+i\vec e_y$, which is neither $\tilde Q$ nor $-\tilde Q$. **The row is reached only off the two real forms.**

## 3. The Centraliser

**It is two-dimensional.** $\tilde Q$ spans, with $e_t$, the algebra $\mathbb{C}[\tilde Q]=\{a\,e_t+b\vec N:a,b\in\mathbb{C}\}$; every element of it commutes with $\tilde Q$. The commutator map $X\mapsto[X,\tilde Q]$ has a kernel of complex dimension $2$ (checked: the matrix representation of $L_{\tilde Q}-R_{\tilde Q}$ has rank $2$ on a four-dimensional coefficient space), so the centraliser is exactly this two-dimensional space.

**It is the dual numbers.** Put $\varepsilon=\vec N$; then $\varepsilon^{2}=0$ and

$$
\mathbb{C}[\tilde Q]=\mathbb{C}e_t\oplus\mathbb{C}\varepsilon\cong\mathbb{C}[\varepsilon]/(\varepsilon^{2}).
$$

**It is not the declared context.** Both are two-dimensional commutative algebras, but $\mathbb{A}_{\vec u}=\mathbb{C}e_t\oplus\mathbb{C}(i\vec u)$ has $(i\vec u)^{2}=+e_t$, the minimal polynomial $X^{2}-1$ with two distinct roots, and is $\mathbb{C}\oplus\mathbb{C}$; here the minimal polynomial is $(X-1)^{2}$ and the algebra is not semisimple.

## 4. The Idempotents

Let $p=a\,e_t+b\varepsilon$. Then

$$
p^{2}=a^{2}e_t+2ab\,\varepsilon ,
$$

so $p^{2}=p$ iff

$$
a^{2}=a,\qquad 2ab=b .
$$

- $a=0$ gives $b=0$: $p=0$.
- $a=1$ gives $2b=b$, so $b=0$: $p=e_t$.

**The only idempotents are $0$ and the unit.** No minimal projection, no orthogonal pair, no atom, no bit.

**The contrast in one line.** In $\mathbb{A}_{\vec u}$ the idempotents are $0$, $e_t$, $\tilde\Pi_+$, $\tilde\Pi_-$: four, and the two non-trivial ones sum to the unit and multiply to zero. In the dual numbers there are two, and they are the two trivial ones.

## 5. Why No Hermitian Element Reaches This Row

Let $\tilde H=h_te_t+i\vec h$ with $h_t\in\mathbb{R}$, $\vec h\in\mathbb{R}^{3}$. Its vector part is $i\vec h$, and

$$
(i\vec h)^{2}=i^{2}\vec h^{2}=-\vec h^{2}=+\lvert\vec h\rvert^{2}e_t ,
$$

non-zero unless $\vec h=0$. **Every non-scalar Hermitian element is radial**: its vector part squares to a positive multiple of $e_t$, its minimal polynomial is $X^{2}-\lvert\vec h\rvert^{2}$ with two distinct roots, and its centraliser is $\mathbb{C}\oplus\mathbb{C}$, with the bit. The dual-number row is reached by a non-Hermitian element and by nothing else.

**The scalar row, for completeness.** If $\vec h=0$ the element is $h_te_t$; its centraliser is the whole algebra $\mathbb{B}$, and the element declares no axis: there is no pair of projectors singled out, no split and no bit.

## 6. What a Declaration Without a Question Means

An element $\tilde Q=Q_te_t+\vec N$ with $\vec N^{2}=0$ defines a two-dimensional commutative centraliser. Declaring it singles out a plane of the algebra — a pair of directions in the complexified geometry — and the plane has **no atoms**: no two-valued observable, no record, no probability pair. The corpus's declared context is the centraliser of the **Hermitian** root $i\vec u$, and the Hermitian condition is exactly what makes the centraliser two-point. **The bit is bought by the reality condition, not by the size of the algebra.**

## Checks

| check | expression | value |
| --- | --- | --- |
| $\vec N$ isotropic | $\vec N^{2}$ | $0$ |
| $\vec N$ non-radial | $\vec N^{2}$ against $-\lvert\cdot\rvert^{2}e_t$ | not proportional to $e_t$ |
| $\tilde Q$ minimal polynomial | $(\tilde Q-e_t)^{2}$ | $0$ |
| $\tilde Q$ not Hermitian, not anti-Hermitian | $\tilde Q^{*}-\tilde Q$, $\tilde Q^{*}+\tilde Q$ | both non-zero |
| centraliser dimension | $\dim\ker(L_{\tilde Q}-R_{\tilde Q})$ | $2$ |
| idempotents | solutions of $a^{2}=a$, $2ab=b$ | $(a,b)=(0,0),(1,0)$ |
| Hermitian element radial | $(i\vec h)^{2}-\lvert\vec h\rvert^{2}e_t$ | $0$ |
| declared context semisimple | $(i\vec u)^{2}-e_t$ | $0$, roots $\pm1$ |

The residuals are exact; the arithmetic was checked in the $2\times2$ representation $\vec e_{\imath}\mapsto-i\sigma_{\imath}$, where $\tilde Q\mapsto I-i\sigma_x+\sigma_y$ and the centraliser is $\{aI+b(-i\sigma_x+\sigma_y)\}$.

## Summary

- The isotropic vector $\vec N=\vec e_x+i\vec e_y$ has $\vec N^{2}=0$; $\tilde Q=e_t+\vec N$ has minimal polynomial $(X-1)^{2}$ and is neither Hermitian nor anti-Hermitian.
- Its centraliser is $\mathbb{C}e_t\oplus\mathbb{C}\vec N\cong\mathbb{C}[\varepsilon]/(\varepsilon^{2})$, the dual numbers: commutative, two-dimensional, not semisimple.
- The only idempotents are $0$ and $e_t$: no atoms, no bit.
- Every non-scalar Hermitian element is radial, $(i\vec h)^{2}=\lvert\vec h\rvert^{2}e_t$, and its centraliser is $\mathbb{C}\oplus\mathbb{C}$ with its two projectors; the dual-number row is reached only off the real forms.
- The declared context is the centraliser of the Hermitian root; the reality condition, not the dimension, is what supplies the bit.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\vec N$ | $\vec e_x+i\vec e_y$, isotropic, $\vec N^{2}=0$ |
| $\tilde Q$ | $e_t+\vec N$, the non-Hermitian element |
| $\varepsilon$ | $\vec N$, the dual unit, $\varepsilon^{2}=0$ |
| $\mathbb{C}[\varepsilon]/(\varepsilon^{2})$ | the dual numbers, the centraliser of $\tilde Q$ |
| $\mathbb{A}_{\vec u}$ | $\mathbb{C}e_t\oplus\mathbb{C}(i\vec u)$, the declared context, for contrast |

## Further Reading

- [The Dual-Number Context: A Declaration That Carries No Bit](the-dual-number-context-a-declaration-that-carries-no-bit.html)
- [The Centraliser in the Biquaternion Algebra](../articles_maths/the-centraliser-in-the-biquaternion-algebra.html)
- [The Declared Context Is the Reduced Biquaternion Algebra](the-declared-context-is-the-reduced-biquaternion-algebra.html)
- [Worked Case: One Qubit, One Chosen Axis](worked-case-one-qubit-one-chosen-axis-the-bit-the-dephasing-and-the-transverse-part.html), for the Hermitian axis and its two projectors.
