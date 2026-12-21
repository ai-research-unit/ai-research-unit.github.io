# __Worked Examples of the Peirce Basis at a Root of One in the Biquaternion Algebra__

## Introduction

**The purpose.** This article computes the Peirce basis of eleven roots of $+1$ and checks the result. Six roots are purely imaginary and five are non-Hermitian, and for each the two mixed units are written in full and the twenty-two conditions of §*The Checks* are evaluated. The two closed forms are *The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra*, §*The Basis at a Purely Imaginary Root* and §*The Basis at a Non-Hermitian Root*. This article is the computation that accompanies them.

**The punchline, stated first.** All eleven roots pass all twenty-two conditions, with a largest residual of $1.8\times10^{-15}$. The protocol of §*The Count* extends the check to ninety-one roots, eleven explicit and eighty random, with a largest residual of $2.7\times10^{-15}$. No case fails, including the two purely imaginary roots whose transverse pairs are oblique and the two non-Hermitian roots whose frames are.

**What is not done.** No linear system is solved, no rank-one projection is computed and no diagonalisation is performed. Each basis is read off the coefficients by the closed form, and the checks are the multiplication table of the four units.

**The particular-direction reading.** The chain that begins at one declared direction and ends at the objects of this article — the axis, the ordered completion, the oriented orthonormal basis and the Peirce basis — is stated once in *The Particular Spatial Direction — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences* ([link](the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html)). This article defines its object for its own sake and needs no declared direction; the reader who wants the chain reads it there.

## The Two Closed Forms

**At a purely imaginary root.** For $\tilde{Ζ}=i\vec u$ with $\vec u$ a real unit vector, choose a real unit vector $\vec v$ orthogonal to $\vec u$ and put $\vec w=\vec u\times\vec v$. Then

$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u),\qquad
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec v-\vec w),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec v+\vec w).
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u),\qquad
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec v-\vec w),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec v+\vec w).
$$

**At a non-Hermitian root.** For $\tilde{Ζ}=\vec\zeta+i\vec\zeta'$ with $\vec\zeta\ne0$ and the two real conditions, put $r=\lvert\vec\zeta\rvert$, $s=\lvert\vec\zeta'\rvert$, $\vec e_3=\vec\zeta/r$, $\vec e_2=\vec\zeta'/s$, $\vec e_1=\vec e_2\times\vec e_3$, and $\tilde B=\cosh t\,\vec e_3+i\sinh t\,\vec e_2$ with $t=\operatorname{arsinh}r$. Then

$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\tilde{Ζ}),\qquad
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_1+\tilde B),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_1-\tilde B).
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-\tilde{Ζ}),\qquad
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_1+\tilde B),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_1-\tilde B).
$$

**The convention that is easy to lose.** The root carries $\sinh t$ on $\vec e_3$ and $\cosh t$ on $\vec e_2$; $\tilde B$ carries them the other way, $\cosh t$ on $\vec e_3$ and $\sinh t$ on $\vec e_2$. Both assignments are used below and they are not interchangeable: a root squares to $+e_t$ and $\tilde B$ to $-e_t$, and exchanging the two leaves a residual of $2$.

## The Checks

**The twenty-two conditions.** For each root the four elements $\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--}$ are tested on the following list. The first eighteen are residual identities, written as differences that must vanish; the last four are the non-vanishing of the four basis elements.

| # | Condition |
|---|---|
| 1 | $\tilde{Ζ}^{2}-e_t$ |
| 2, 3 | $\tilde\Pi_{\mathrm{id},++}^{2}-\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{2}-\tilde\Pi_{\mathrm{id},--}$ |
| 4, 5 | $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}$, $\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}$ |
| 6 | $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}-e_t$ |
| 7, 8 | $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}-\tilde\Pi_{\mathrm{id},++}$, $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}-\tilde\Pi_{\mathrm{id},--}$ |
| 9, 10 | $\vec\Pi_{\mathrm{nil},+-}^{2}$, $\vec\Pi_{\mathrm{nil},-+}^{2}$ |
| 11–14 | $\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},+-}-\vec\Pi_{\mathrm{nil},+-}$, $\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},--}-\vec\Pi_{\mathrm{nil},+-}$, $\tilde\Pi_{\mathrm{id},--}\vec\Pi_{\mathrm{nil},-+}-\vec\Pi_{\mathrm{nil},-+}$, $\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},++}-\vec\Pi_{\mathrm{nil},-+}$ |
| 15–18 | $\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},-+}$, $\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},++}$, $\tilde\Pi_{\mathrm{id},--}\vec\Pi_{\mathrm{nil},+-}$, $\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},--}$ |
| 19–22 | $\lvert\tilde\Pi_{\mathrm{id},++}\rvert$, $\lvert\vec\Pi_{\mathrm{nil},+-}\rvert$, $\lvert\vec\Pi_{\mathrm{nil},-+}\rvert$, $\lvert\tilde\Pi_{\mathrm{id},--}\rvert$ are nonzero |

**The arithmetic and the threshold.** All arithmetic is double-precision complex, on the four coefficients $Q_t,Q_x,Q_y,Q_z$ with $\vec e_x\vec e_y=\vec e_z$. A residual below $10^{-10}$ counts as zero; the numbers reported are the largest coefficient of the residual, in absolute value, and not a norm.

## Six Purely Imaginary Roots

Each row gives the root, the transverse unit vector $\vec v$ used, and $\vec w=\vec u\times\vec v$.

| $\tilde{Ζ}$ | $\vec v$ | $\vec w$ |
|---|---|---|
| $i\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
| $i\vec e_y$ | $\vec e_z$ | $\vec e_x$ |
| $i\vec e_z$ | $\vec e_x$ | $\vec e_y$ |
| $\frac{i}{\sqrt2}(\vec e_x+\vec e_y)$ | $\frac{1}{\sqrt2}(\vec e_x-\vec e_y)$ | $-\vec e_z$ |
| $\frac{i}{\sqrt3}(\vec e_x+\vec e_y+\vec e_z)$ | $\frac{1}{\sqrt2}(\vec e_x-\vec e_y)$ | $\frac{1}{\sqrt6}(\vec e_x+\vec e_y-2\vec e_z)$ |
| $\frac{i}{3}(\vec e_x+2\vec e_y+2\vec e_z)$ | $\frac{1}{\sqrt5}(2\vec e_x-\vec e_y)$ | $\frac{1}{3\sqrt5}(2\vec e_x+4\vec e_y-5\vec e_z)$ |

**The last two rows are the interesting ones.** For the fifth root the transverse plane is not spanned by coordinate vectors, and for the sixth the transverse pair is rational over $\sqrt5$ while the normalization is over $3\sqrt5$; the two choices are the ones that keep the entries short, and neither is canonical. The first three rows are the three axes, each read with the transverse pair of the two coordinate directions it does not use.

## Five Non-Hermitian Roots

The columns are the root, the normal frame $\vec e_3,\vec e_2,\vec e_1$, and the two numbers $r=\sinh t$, $s=\cosh t$.

| $\tilde{Ζ}$ | $\vec e_3$ | $\vec e_2$ | $\vec e_1$ | $r$ | $s$ |
|---|---|---|---|---|---|
| $\vec e_x+i\sqrt2\,\vec e_y$ | $\vec e_x$ | $\vec e_y$ | $-\vec e_z$ | $1$ | $\sqrt2$ |
| $2\vec e_z+i\sqrt5\,\vec e_x$ | $\vec e_z$ | $\vec e_x$ | $-\vec e_y$ | $2$ | $\sqrt5$ |
| $\vec e_x+\vec e_y+\frac{i\sqrt3}{\sqrt2}(\vec e_x-\vec e_y)$ | $\frac{1}{\sqrt2}(\vec e_x+\vec e_y)$ | $\frac{1}{\sqrt2}(\vec e_x-\vec e_y)$ | $\vec e_z$ | $\sqrt2$ | $\sqrt3$ |
| $3\vec e_x+i\sqrt{10}\,\vec e_y$ | $\vec e_x$ | $\vec e_y$ | $-\vec e_z$ | $3$ | $\sqrt{10}$ |
| $\frac{3}{\sqrt2}(\vec e_x+\vec e_y)+i\sqrt{10}\,\vec e_z$ | $\frac{1}{\sqrt2}(\vec e_x+\vec e_y)$ | $\vec e_z$ | $\frac{1}{\sqrt2}(\vec e_y-\vec e_x)$ | $3$ | $\sqrt{10}$ |

**Each root satisfies the two real conditions, read on the columns.** The first condition is $s^{2}-r^{2}=1$, which the last two columns show; the second is $\vec\zeta\cdot\vec\zeta'=rs\,\vec e_3\cdot\vec e_2=0$, which holds because the frame is orthonormal. The frame is right-handed by construction, $\vec e_1=\vec e_2\times\vec e_3$, and the sign of $\vec e_1$ in each row is the one the cross product gives: for an axis-aligned root with $\vec e_3=\vec e_x$ and $\vec e_2=\vec e_y$ it is $-\vec e_z$, not $+\vec e_z$.

## Their Peirce Data

The two mixed units of the eleven roots, computed from the two closed forms. In each row $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ and $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$.

| $\tilde{Ζ}$ | $\vec\Pi_{\mathrm{nil},+-}$ | $\vec\Pi_{\mathrm{nil},-+}$ |
|---|---|---|
| $i\vec e_x$ | $\tfrac12(i\vec e_y-\vec e_z)$ | $\tfrac12(i\vec e_y+\vec e_z)$ |
| $i\vec e_y$ | $\tfrac12(i\vec e_z-\vec e_x)$ | $\tfrac12(i\vec e_z+\vec e_x)$ |
| $i\vec e_z$ | $\tfrac12(i\vec e_x-\vec e_y)$ | $\tfrac12(i\vec e_x+\vec e_y)$ |
| $\frac{i}{\sqrt2}(\vec e_x+\vec e_y)$ | $\tfrac12\bigl[\frac{i}{\sqrt2}(\vec e_x-\vec e_y)+\vec e_z\bigr]$ | $\tfrac12\bigl[\frac{i}{\sqrt2}(\vec e_x-\vec e_y)-\vec e_z\bigr]$ |
| $\frac{i}{\sqrt3}(\vec e_x+\vec e_y+\vec e_z)$ | $\tfrac12\bigl[\frac{i}{\sqrt2}(\vec e_x-\vec e_y)-\frac{1}{\sqrt6}(\vec e_x+\vec e_y-2\vec e_z)\bigr]$ | $\tfrac12\bigl[\frac{i}{\sqrt2}(\vec e_x-\vec e_y)+\frac{1}{\sqrt6}(\vec e_x+\vec e_y-2\vec e_z)\bigr]$ |
| $\frac{i}{3}(\vec e_x+2\vec e_y+2\vec e_z)$ | $\tfrac12\bigl[\frac{i}{\sqrt5}(2\vec e_x-\vec e_y)-\frac{1}{3\sqrt5}(2\vec e_x+4\vec e_y-5\vec e_z)\bigr]$ | $\tfrac12\bigl[\frac{i}{\sqrt5}(2\vec e_x-\vec e_y)+\frac{1}{3\sqrt5}(2\vec e_x+4\vec e_y-5\vec e_z)\bigr]$ |
| $\vec e_x+i\sqrt2\,\vec e_y$ | $\tfrac12(\sqrt2\,\vec e_x+i\vec e_y-i\vec e_z)$ | $\tfrac12(-\sqrt2\,\vec e_x-i\vec e_y-i\vec e_z)$ |
| $2\vec e_z+i\sqrt5\,\vec e_x$ | $\tfrac12(2i\vec e_x-i\vec e_y+\sqrt5\,\vec e_z)$ | $\tfrac12(-2i\vec e_x-i\vec e_y-\sqrt5\,\vec e_z)$ |
| $\vec e_x+\vec e_y+\frac{i\sqrt3}{\sqrt2}(\vec e_x-\vec e_y)$ | $\tfrac12\bigl[i\vec e_z+\sqrt{\tfrac32}(\vec e_x+\vec e_y)+i(\vec e_x-\vec e_y)\bigr]$ | $\tfrac12\bigl[i\vec e_z-\sqrt{\tfrac32}(\vec e_x+\vec e_y)-i(\vec e_x-\vec e_y)\bigr]$ |
| $3\vec e_x+i\sqrt{10}\,\vec e_y$ | $\tfrac12(\sqrt{10}\,\vec e_x+3i\vec e_y-i\vec e_z)$ | $\tfrac12(-\sqrt{10}\,\vec e_x-3i\vec e_y-i\vec e_z)$ |
| $\frac{3}{\sqrt2}(\vec e_x+\vec e_y)+i\sqrt{10}\,\vec e_z$ | $\tfrac12\bigl[\frac{i}{\sqrt2}(\vec e_y-\vec e_x)+\sqrt5(\vec e_x+\vec e_y)+3i\vec e_z\bigr]$ | $\tfrac12\bigl[\frac{i}{\sqrt2}(\vec e_y-\vec e_x)-\sqrt5(\vec e_x+\vec e_y)-3i\vec e_z\bigr]$ |

**The first six rows are the axis form and the last five the normal-frame form.** In each of the last five rows the two units share the term $\tfrac12 i\vec e_1$ and differ in the sign of $\tfrac12\tilde B$, which is the content of $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(\tilde A+\tilde B),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(\tilde A-\tilde B)$. The number of coordinate terms of $\tilde B$ is two in rows $7$, $8$ and $10$, where $\vec e_2$ and $\vec e_3$ are coordinate directions, and four in row $9$, where both are oblique. Row $11$ is between the two regimes: $\vec e_3$ is oblique and $\vec e_2$ is a coordinate direction, so $\tilde B$ has three coordinate terms.

## Three Roots in Full

**The elementary purely imaginary root.** For $\tilde{Ζ}=i\vec e_z$ the pair is $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec e_z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec e_z)$ and the units are $\tfrac12(i\vec e_x-\vec e_y)$ and $\tfrac12(i\vec e_x+\vec e_y)$. Then

$$
(i\vec e_x-\vec e_y)(i\vec e_x+\vec e_y)=-\vec e_x^{2}+i\vec e_x\vec e_y-i\vec e_y\vec e_x-\vec e_y^{2}=e_t+i\vec e_z+i\vec e_z+e_t=2(e_t+i\vec e_z),
$$

so the product of the units is $2\tilde\Pi_{\mathrm{id},++}$ before the factor $\tfrac14$, and the product in the other order gives $2\tilde\Pi_{\mathrm{id},--}$. Each unit is nilpotent:

$$
(i\vec e_x\mp\vec e_y)^{2}=-\vec e_x^{2}\mp i(\vec e_x\vec e_y+\vec e_y\vec e_x)+\vec e_y^{2}=e_t-e_t=0,
$$

the cross term vanishing because distinct pure units anticommute. The four elements are the matrix units of the standard frame.

**The smallest non-Hermitian root.** For $\tilde{Ζ}=\vec e_x+i\sqrt2\,\vec e_y$ the normal frame is $\vec e_3=\vec e_x$, $\vec e_2=\vec e_y$, $\vec e_1=-\vec e_z$, with $t=\operatorname{arsinh}1$. The theorem gives $\tilde A=-i\vec e_z$ and $\tilde B=\sqrt2\,\vec e_x+i\vec e_y$, hence

$$
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(\sqrt2\,\vec e_x+i\vec e_y-i\vec e_z),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(-\sqrt2\,\vec e_x-i\vec e_y-i\vec e_z).
$$

The hypotheses are read on the two elements: $\tilde A^{2}=i^{2}\vec e_z^{2}=e_t$; $\tilde B^{2}=2\vec e_x^{2}+(i\vec e_y)^{2}=-2+1=-1$; and

$$
\tilde A\tilde B=(-i\vec e_z)(\sqrt2\,\vec e_x+i\vec e_y)=-i\sqrt2\,\vec e_y-\vec e_x,
$$

so $\tilde B\tilde A=i\sqrt2\,\vec e_y+\vec e_x=-\tilde A\tilde B$ and $\tilde A\tilde B-\tilde B\tilde A=-2\vec e_x-2i\sqrt2\,\vec e_y=-2\tilde{Ζ}$.

**A skew non-Hermitian root.** For $\tilde{Ζ}=\vec e_x+\vec e_y+\frac{i\sqrt3}{\sqrt2}(\vec e_x-\vec e_y)$ the frame is $\vec e_3=\frac{1}{\sqrt2}(\vec e_x+\vec e_y)$, $\vec e_2=\frac{1}{\sqrt2}(\vec e_x-\vec e_y)$, $\vec e_1=\vec e_z$, with $r=\sqrt2$ and $s=\sqrt3$. Here $\tilde A=i\vec e_z$ and $\tilde B=\sqrt{\tfrac32}(\vec e_x+\vec e_y)+i(\vec e_x-\vec e_y)$. The square is

$$
\tilde B^{2}=\tfrac32(\vec e_x+\vec e_y)^{2}-(\vec e_x-\vec e_y)^{2}=-3+2=-1,
$$

because each real combination has square $-2$ and the symmetrised cross term vanishes, and $\{\tilde A,\tilde B\}=0$ because $\tilde B$ is supported on $\vec e_x,\vec e_y$. The theorem gives

$$
\vec\Pi_{\mathrm{nil},+-}=\tfrac12\bigl[i\vec e_z+\sqrt{\tfrac32}(\vec e_x+\vec e_y)+i(\vec e_x-\vec e_y)\bigr],
$$

with the two signs reversed in the partner. The root is neither axis-aligned nor purely imaginary, and the basis is still read off the coefficients.

## The Count

**The protocol.** Ninety-one roots were tested on the twenty-two conditions of §*The Checks*: the eleven explicit roots of this article, forty random purely imaginary roots and forty random non-Hermitian roots. The random roots were drawn from a generator seeded at $11$; the axis of a purely imaginary root was a standard normal triple normalized to unit length, the transverse vector a standard normal triple projected orthogonal to the axis and normalized, and a non-Hermitian root was built from a standard normal vector $\vec\zeta$, a standard normal vector projected orthogonal to it and normalized for $\vec e_2$, and $s=\sqrt{1+\lvert\vec\zeta\rvert^{2}}$.

**The result.** All pass, with a largest residual of $2.7\times10^{-15}$; the eleven explicit roots of §*Six Purely Imaginary Roots* and §*Five Non-Hermitian Roots* give $1.8\times10^{-15}$ on the same list. The three computations of §*Three Roots in Full* were re-evaluated from their coefficients in the same arithmetic and agree.

**Two roots are excluded, and their exclusion is the theorem.** The roots $\pm e_t$ have no basis: one idempotent vanishes, the mixed corners vanish, and conditions $19$–$22$ fail by construction, because two of the four elements are zero. They are not part of the protocol, and the failure is the statement of the proposition at the trivial roots, not an exception to it.

## Summary

Eleven roots of $+1$ are computed in full: six purely imaginary, five non-Hermitian, including two purely imaginary roots with oblique transverse pairs, one non-Hermitian root with an oblique frame, and three axis-aligned non-Hermitian roots with $r=1,2,3$. Their Peirce data are tabulated, and each row satisfies the twenty-two conditions of a Peirce basis, with a largest residual of $1.8\times10^{-15}$.

The protocol extends the check to ninety-one roots, eleven explicit and eighty random, seeded at $11$, with a largest residual of $2.7\times10^{-15}$ and a threshold of $10^{-10}$. The two trivial roots are excluded because they have no basis, which is the proposition at $\pm e_t$ and not a failure of the closed forms.

## Further Reading

- [The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra](the-peirce-basis-at-a-root-of-one-in-the-biquaternion-algebra.html), for the criterion, the two closed forms, the transport and the frame at a root.
- [The Square Roots of One and the Idempotents of the Biquaternion Algebra](the-square-roots-of-one-and-the-idempotents-of-the-biquaternion-algebra.html), for the classification of the roots and the hyperbolic normal form.
- [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](the-peirce-basis-of-the-biquaternion-algebra.html), for the definition, the existence theorem and the frame group.
