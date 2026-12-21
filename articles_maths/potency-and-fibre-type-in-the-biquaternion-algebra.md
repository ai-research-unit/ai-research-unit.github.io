# __Potency and Fibre Type in the Biquaternion Algebra__

## Introduction

The biquaternion algebra carries two classifications that look independent at first sight. The first is the potency classification: every element is apotent, a scaled unipotent, a scaled idempotent, or nilpotent, and these four classes are the four strata of regularity and radiality. The second is the fibre classification of the squaring map: over a generic element there are four square roots, over some elements two, and over others none or positive-dimensional families.

This article compares the two classifications. The claim is that, away from the scalar line, they are two readings of one pair of invariants. The quaternionic norm and the square of the vector part are in dual positions in two quadratic equations attached to an element: the characteristic quadratic, whose roots are the eigenvalues, and the root quadratic, whose solutions are the squares of the scalar parts of the square roots. The first invariant is the constant term of one and the discriminant of the other; the second is the discriminant of one and the constant term of the other. The four vanishing patterns therefore match the four potency classes to the four finite or empty fibre types.

The scalar line is the single exception. There the root reduction divides by the vector part of the radicand and fails, the fibre becomes positive-dimensional, and an element can have roots outside its own stratum. The origin adds a second scalar phenomenon: its fibre is the whole nilpotent cone, while every other nilpotent has empty fibre despite sharing the same potency.

The article is a synthesis. The two invariants are defined in *Introduction to the Four Strata of Regularity and Radiality*; the potency shapes and their strata are developed in *The Potencies of the Four Strata* and the four stratum articles; the spectral quadratic is *The Characteristic Quadratic of the Biquaternion Algebra*, the root quadratic is *The Root Quadratic of the Squaring Map of the Biquaternion Algebra*, and the four non-scalar fibres are computed in their dedicated articles.

## The Two Invariants

Write a general element as

$$
\tilde Q=Q_te_t+\vec Q,\qquad
\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z.
$$

The first invariant is the quaternionic norm

$$
N=Q_t^2+B^2,
$$

the scalar coefficient of $\tilde Q\tilde Q^{\natural}$. It vanishes on the zero-divisor cone and is non-zero on the invertible elements. The second invariant is

$$
B^2=Q_x^2+Q_y^2+Q_z^2,
$$

the complex square of the vector part; it is the negative of the scalar part of the square of the pure element $\vec Q$. The pair $([N\neq0],[B^2\neq0])$ defines the four strata

- $\Sigma_{11}$: $N\neq0$ and $B^2\neq0$;
- $\Sigma_{10}$: $N\neq0$ and $B^2=0$;
- $\Sigma_{01}$: $N=0$ and $B^2\neq0$;
- $\Sigma_{00}$: $N=0$ and $B^2=0$.

The stratum $\Sigma_{10}$ contains the non-zero complex scalars, denoted $\Sigma_{10}\cap\{\vec Q=0\}$, and also the non-scalar non-scalar elements, denoted $\Sigma_{10}\cap\{\vec Q\neq0\}$. These two parts behave differently under squaring, so they are kept apart in what follows.

## The Potency Side

The potency of an element is defined by the shape of its square. An element is nilpotent when its square is zero. It is unipotent when it has the form $e_t+\text{(square-zero element)}$, and a scaled unipotent when a non-zero scalar multiple of it is unipotent. It is idempotent in the biquaternion sense when $\tilde Q^2=\tilde Q$ and $\tilde Q\notin\{0,e_t\}$, and a scaled idempotent when a non-zero multiple of it is of that form. Finally it is apotent when no non-zero multiple of it has any of those three shapes.

The terms *idempotent* and *unipotent* are used here in the biquaternion potency vocabulary, with the endpoints $0$ and $e_t$ excluded from the idempotent shape. In the ordinary ring vocabulary both $0$ and $e_t$ satisfy $p^2=p$; in the biquaternion vocabulary $0$ is nilpotent and $e_t$ is unipotent, and the word idempotent names the non-trivial solutions. This separation is part of the definitions in *The Potencies of the Four Strata*.

The potency classes coincide with the four strata. The elements of $\Sigma_{11}$ are apotent. On $\Sigma_{10}$ the element is a scaled unipotent: its scalar part is non-zero, and division by that scalar brings it to a unipotent shape. On $\Sigma_{01}$ the element is a scaled idempotent; its scalar part is non-zero, and division by twice that scalar brings it to an idempotent with scalar part $\tfrac12$. On $\Sigma_{00}$ the element is nilpotent, because $N=0$ and $B^2=0$ force $\tilde Q^2=0$.

The basic calculations behind these statements are short. If $\tilde Q^2=0$, then comparing scalar parts of the square gives $Q_t^2=B^2$ and comparing vector parts gives $Q_t\vec Q=0$; if $Q_t\neq0$ this would force $\vec Q=0$ and then $Q_t=0$, so $Q_t=0$ and $B^2=0$. Thus $\Sigma_{00}$ is exactly the nilpotent cone. If instead $\tilde Q\in\Sigma_{00}$ is scaled by a non-zero scalar $\alpha$, both $N$ and $B^2$ are multiplied by $\alpha^2$; the two vanishing predicates are unchanged by scaling. The shapes on the three non-apotent strata are normalised by scalar division, and the details of the normalisations are in the potency articles.

## The Fibre Side

Let now $S(\tilde Q)=\tilde Q^2$ be the squaring map and let $\tilde Q$ be a non-scalar radicand. Writing a root as $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ gives the two equations

$$
2\mathsf Z_t\vec{\mathsf Z}=\vec Q,
\qquad
\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=Q_t.
$$

The vector equation forces $\mathsf Z_t\neq0$ and determines $\vec{\mathsf Z}$ in terms of $\mathsf Z_t$. Substituting into the scalar equation and putting $x=\mathsf Z_t^2$ produces the root quadratic

$$
4x^2-4Q_tx-B^2=0.
$$

Thus the fibre is controlled by the non-zero solutions of this quadratic, each solution giving the opposite pair $\pm(\sqrt x\,e_t+\vec Q/(2\sqrt x))$. The degree of the fibre is twice the number of admissible solutions.

The four non-scalar cases can now be read in order. When $N\neq0$ and $B^2\neq0$, the discriminant $16N$ is non-zero and the constant term $-B^2$ is non-zero, so there are two distinct non-zero solutions and hence four roots. When $N\neq0$ and $B^2=0$ with $\vec Q\neq0$, the solutions are $x=0$ and $x=Q_t$; the first is excluded by $\mathsf Z_t\neq0$, and the second is non-zero because $Q_t^2=N$, giving two roots. When $N=0$ and $B^2\neq0$, the discriminant vanishes and the double solution is $x=Q_t/2$, which is non-zero because $Q_t^2=-B^2$, giving two roots. When $N=0$ and $B^2=0$ with $\tilde Q\neq0$, the only solution is $x=0$, which is excluded, giving no roots.

These four statements are the content of the four fibre articles and of *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*. The resulting match is summarised below.

| Stratum | Potency | Root quadratic in $x=\mathsf Z_t^2$ | Fibre of $S$ |
|---|---|---|---|
| $\Sigma_{11}$ | apotent | two distinct non-zero solutions | four roots |
| $\Sigma_{10}\cap\{\vec Q\neq0\}$ | scaled unipotent | $x=0$ excluded, $x=Q_t\neq0$ remains | two roots |
| $\Sigma_{01}$ | scaled idempotent | double solution $x=Q_t/2\neq0$ | two roots |
| $\Sigma_{00}\setminus\{0\}$ | nilpotent | only $x=0$, excluded | empty |

The exclusion of $x=0$ in the second and fourth rows is forced by the non-scalar condition $\vec Q\neq0$: a root of a non-scalar element cannot have zero scalar part, because its vector equation would have zero left side.

## The Characteristic and Root Quadratics and the Duality

The match is not an accident of the coefficients: it is the constant–discriminant exchange between two quadratic polynomials attached to $\tilde Q$.

The first is the characteristic quadratic of $\tilde Q$. In the matrix model it is the characteristic polynomial of the matrix representing $\tilde Q$, and directly from the scalar–vector form it is

$$
p_{\tilde Q}(X)=X^2-2Q_tX+N.
$$

Its roots are the two eigenvalues of $\tilde Q$. Its constant term is $N$ and its discriminant is

$$
(-2Q_t)^2-4N=4(Q_t^2-N)=-4B^2.
$$

Thus the vanishing of the norm is the vanishing of the constant term of the characteristic quadratic, and the vanishing of the vector square is the vanishing of its discriminant. The former says that one eigenvalue is zero; the latter says that the two eigenvalues coincide.

The second is the root quadratic

$$
r_{\tilde Q}(x)=4x^2-4Q_tx-B^2,
$$

which arose from the square-root equation. Its constant term is $-B^2$ and its discriminant is

$$
(-4Q_t)^2-4\cdot4\cdot(-B^2)=16(Q_t^2+B^2)=16N.
$$

The two invariants have therefore exchanged roles. In $p_{\tilde Q}$, $N$ is the constant term and $B^2$ is (up to a non-zero factor) the discriminant. In $r_{\tilde Q}$, $B^2$ is the constant term and $N$ is the discriminant. The definitions and proofs of the two polynomials are given in *The Characteristic Quadratic of the Biquaternion Algebra* and *The Root Quadratic of the Squaring Map of the Biquaternion Algebra*.

The fibre type is read from $r_{\tilde Q}$ as follows: the discriminant controls whether the two solutions in $x$ coincide, and the constant term controls whether one of them is the excluded value $x=0$. The potency is read from $p_{\tilde Q}$ as follows: the constant term controls whether an eigenvalue is zero, and the discriminant controls whether the eigenvalues coincide. Because the roles of $N$ and $B^2$ are exchanged, the four strata of one classification are matched to the four fibre types of the other.

## The Scalar Line as the Exception

The match described so far requires the radicand to be non-scalar. On the scalar line $\vec Q=0$ the reduction fails, because the vector equation $2\mathsf Z_t\vec{\mathsf Z}=0$ factorises instead of determining $\vec{\mathsf Z}$.

Over a non-zero scalar $qe_t$, the fibre is the two scalar roots $\pm\sqrt q\,e_t$ together with the pure solutions of $(\vec{\mathsf Z},\vec{\mathsf Z})=-q$, a four-real-parameter family. The radicand lies in $\Sigma_{10}\cap\{\vec Q=0\}$ and is scaled unipotent, but its fibre is infinite and contains roots in $\Sigma_{11}$ as well as roots in $\Sigma_{10}\cap\{\vec Q=0\}$. Thus the pair $(N\neq0,B^2=0)$ no longer determines the fibre type: a non-scalar element with the same pair has only two roots, both in $\Sigma_{10}\cap\{\vec Q\neq0\}$, whereas the scalar has an infinite fibre mixing strata.

At the origin the second scalar phenomenon occurs. The origin lies in $\Sigma_{00}$ and is nilpotent, but its fibre is the whole square-zero cone $\Sigma_{00}$. Every non-zero nilpotent lies in the same stratum and has the same potency, yet its fibre is empty. Thus potency does not determine the fibre on $\Sigma_{00}$ either: it must be supplemented by the distinction between the origin and the other nilpotents.

These two cases are the exact failures of the correspondence. The scalar line and the origin are collected in the following table.

| Locus | Potency | Fibre of $S$ |
|---|---|---|
| $\Sigma_{10}\cap\{\vec Q=0\}=\{qe_t:q\neq0\}$ | scaled unipotent, scalar | two scalar roots plus a four-parameter pure family |
| $q=0$, the origin | nilpotent | the whole cone $\Sigma_{00}$ |
| $\Sigma_{00}\setminus\{0\}$ | nilpotent | empty |

## What the Correspondence Is and Is Not

The correspondence is an equivalence of classification data for non-scalar elements: both the potency stratum and the fibre type are functions of the pair $([N\neq0],[B^2\neq0])$, read through the two quadratics with the invariants in exchanged roles.

It is not a bijection between individual roots and individual elements. The potency is a single class attached to an element, whereas a fibre is a set of four, two or zero elements. What matches is the type of the stratum with the type of the fibre, not a pairing of elements.

It is also not a fibration statement. The cardinality and the dimension of the fibre jump as the radicand crosses the two cones, and the scalar line has positive-dimensional fibres. The classification is stratified, and the four non-scalar rows plus the scalar exceptions are the strata.

Finally, both bits of the pair $(N,B^2)$ are needed. All four vanishing patterns occur, and neither invariance alone separates the four rows. The two differentials $dN=2(Q_t,\vec Q)$ and $dB^2=2(0,\vec Q)$ are independent away from $Q_t=0$ and $\vec Q=0$, so the two invariants are locally independent on the non-scalar locus.

## Summary

For a non-scalar biquaternion element, the potency stratum and the fibre type of the squaring map are two readings of the same pair of invariants $N=Q_t^2+B^2$ and $B^2=(\vec Q,\vec Q)$:

| Stratum | Potency | Fibre of $S$ |
|---|---|---|
| $\Sigma_{11}$ | apotent | four roots |
| $\Sigma_{10}\cap\{\vec Q\neq0\}$ | scaled unipotent | two roots |
| $\Sigma_{01}$ | scaled idempotent | two roots |
| $\Sigma_{00}\setminus\{0\}$ | nilpotent | empty |

The mechanism is the constant–discriminant exchange: the characteristic quadratic $p_{\tilde Q}(X)=X^2-2Q_tX+N$ has constant term $N$ and discriminant $-4B^2$, while the root quadratic $r_{\tilde Q}(x)=4x^2-4Q_tx-B^2$ has constant term $-B^2$ and discriminant $16N$. The scalar line $\Sigma_{10}\cap\{\vec Q=0\}$ and the origin are the exact exceptions: on the non-zero scalar line the fibre is infinite and crosses strata, and over the origin the fibre is the whole cone while every other nilpotent has empty fibre.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Sigma_{ij}$ | The four strata of regularity and radiality |
| $\Sigma_{10}\cap\{\vec Q=0\},\Sigma_{10}\cap\{\vec Q\neq0\}$ | Scalar and non-scalar parts of $\Sigma_{10}$ |
| $N=Q_t^2+B^2$ | Quaternionic norm |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | Vector square |
| $p_{\tilde Q}(X)=X^2-2Q_tX+N$ | Characteristic quadratic |
| $r_{\tilde Q}(x)=4x^2-4Q_tx-B^2$ | Root quadratic, with $x=\mathsf Z_t^2$ |
| $S(\tilde Q)=\tilde Q^2$ | The squaring map |

## Further Reading

- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html), for the potency classification.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the strata and the two invariants.
- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the four-row fibre table.
- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the spectral quadratic.
- [The Root Quadratic of the Squaring Map of the Biquaternion Algebra](the-root-quadratic-of-the-squaring-map-of-the-biquaternion-algebra.html), for the root quadratic and its comparison with the characteristic quadratic.
- [The Square Roots of a Non-Scalar Regular Radial Element: Four Square Roots](the-square-roots-of-a-non-scalar-regular-radial-element-four-square-roots.html), for the $\Sigma_{11}$ fibre.
- [The Square Roots of a Scaled Unipotent Non-Radial Element: Two Square Roots](the-square-roots-of-a-jordan-regular-non-radial-element-two-square-roots.html), for the $\Sigma_{10}\cap\{\vec Q\neq0\}$ fibre.
- [The Square Roots of a Non-Regular Radial Element: Two Square Roots](the-square-roots-of-a-non-regular-radial-element-two-square-roots.html), for the $\Sigma_{01}$ fibre.
- [The Square Roots of a Nonzero Nilpotent: The Empty Fibre](the-square-roots-of-a-nonzero-nilpotent-the-empty-fibre.html), for the $\Sigma_{00}\setminus\{0\}$ fibre.
- [The Square Roots of a Nonzero Complex Scalar](the-square-roots-of-a-nonzero-complex-scalar.html), for the exceptional scalar line.
