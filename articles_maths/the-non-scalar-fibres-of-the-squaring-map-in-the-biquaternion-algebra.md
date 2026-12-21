# __The Non-Scalar Fibres of the Squaring Map in the Biquaternion Algebra__

## Introduction

This article computes the square roots of a non-scalar element of the biquaternion algebra. A radicand $\tilde Q=Q_te_t+\vec Q$ is non-scalar when $\vec Q\neq0$. It then lies in exactly one of the four loci

$$
\Sigma_{11},\qquad
\Sigma_{10}\cap\{\vec Q\neq0\},\qquad
\Sigma_{01},\qquad
\Sigma_{00}\setminus\{0\},
$$

where $N=Q_t^2+B^2$ and $B^2=(\vec Q,\vec Q)$ are the quaternionic norm and the vector square. The square-root equation reduces in every case to the same quadratic in the square of the scalar part of a root. The four fibre types are the four degeneration patterns of that quadratic.

The scalar line $\vec Q=0$ is exceptional: the reduction divides by $\vec Q$ and does not apply there. That locus is *The Square Roots of a Complex Scalar in the Biquaternion Algebra*. The master fibre table and the quadratic duality are stated in *The Squaring Map and Its Fibres in the Biquaternion Algebra*. The strata are those of *Introduction to the Four Strata of Regularity and Radiality*.

## The Non-Scalar Reduction

Write the radicand and a candidate root as

$$
\tilde Q=Q_te_t+\vec Q,
\qquad
\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z},
$$

with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ and $\vec{\mathsf Z}=\mathsf Z_x\vec e_x+\mathsf Z_y\vec e_y+\mathsf Z_z\vec e_z$. The square formula gives

$$
\tilde{Ζ}^2=\bigl(\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})\bigr)e_t+2\mathsf Z_t\vec{\mathsf Z}.
$$

Equating scalar and vector parts with $\tilde Q=Q_te_t+\vec Q$ gives

$$
2\mathsf Z_t\vec{\mathsf Z}=\vec Q,
\qquad
\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=Q_t.
$$

Since $\vec Q\neq0$, the vector equation forces $\mathsf Z_t\neq0$, and then

$$
\vec{\mathsf Z}=\frac{\vec Q}{2\mathsf Z_t}.
$$

Substituting into the scalar equation gives

$$
\mathsf Z_t^2-\frac{B^2}{4\mathsf Z_t^2}=Q_t,
$$

where $B^2=(\vec Q,\vec Q)$. With $x=\mathsf Z_t^2$, this is the root quadratic

$$
r_{\tilde Q}(x)=4x^2-4Q_tx-B^2=0.
$$

Its constant term is $-B^2$ and its discriminant is $16N$, with $N=Q_t^2+B^2$. Thus $x=0$ is a solution exactly when $B^2=0$, and the two solutions coincide exactly when $N=0$. When $N\neq0$ they are

$$
x_\pm=\frac{Q_t\pm\sqrt N}{2},
$$

and when $N=0$ the double solution is $x=Q_t/2$.

A solution $x$ contributes roots only when $x\neq0$. For each admissible $x$, the two choices $\mathsf Z_t=\pm\sqrt x$ fix opposite vector parts and give the pair

$$
\pm\left(\sqrt x\,e_t+\frac{\vec Q}{2\sqrt x}\right).
$$

Conversely every root arises from a non-zero solution of $r_{\tilde Q}$. Hence the fibre is finite, and its cardinality is twice the number of distinct admissible solutions.

## The Fibre over the Regular Radial Stratum: Four Roots

Let $\tilde Q\in\Sigma_{11}$, so $N\neq0$, $B^2\neq0$ and $\vec Q\neq0$. The discriminant $16N$ is non-zero, so the two solutions $x_\pm$ are distinct. Their product is $x_+x_-=-B^2/4$, which is non-zero, so neither solution is zero. Both are admissible.

Each admissible solution gives an opposite pair, and distinct values of $x$ give distinct roots because $x=\mathsf Z_t^2$ is recovered from any root. Thus the fibre has four elements,

$$
\tilde{Ζ}=\pm\left(\sqrt{x_+}\,e_t+\frac{\vec Q}{2\sqrt{x_+}}\right),
\qquad
\tilde{Ζ}=\pm\left(\sqrt{x_-}\,e_t+\frac{\vec Q}{2\sqrt{x_-}}\right),
\qquad
x_\pm=\frac{Q_t\pm\sqrt N}{2}.
$$

For either sign and either solution, the scalar part of the square is $x_\pm-B^2/(4x_\pm)=Q_t$ by the quadratic, and the vector part is $\vec Q$ by construction. Hence these four elements are roots, and the reduction shows that there are no others.

**Example.** Take $\tilde Q=e_t+\vec e_x$. Then $Q_t=1$, $B^2=1$ and $N=2$, so $\tilde Q\in\Sigma_{11}$. The solutions are

$$
x_\pm=\frac{1\pm\sqrt2}{2},
$$

both non-zero and distinct, and the four roots are

$$
\tilde{Ζ}=\pm\left(\sqrt{\frac{1+\sqrt2}{2}}\,e_t
+\frac{\vec e_x}{2\sqrt{(1+\sqrt2)/2}}\right),
$$

$$
\tilde{Ζ}=\pm\left(\sqrt{\frac{1-\sqrt2}{2}}\,e_t
+\frac{\vec e_x}{2\sqrt{(1-\sqrt2)/2}}\right).
$$

## The Fibre over the Regular Non-Radial Non-Scalar Stratum: Two Roots

Let $\tilde Q\in\Sigma_{10}\cap\{\vec Q\neq0\}$, so $N\neq0$, $B^2=0$ and $\vec Q\neq0$. The quadratic factors as

$$
4x(x-Q_t)=0,
$$

with solutions $x=0$ and $x=Q_t$.

The solution $x=0$ is excluded: it would give $\mathsf Z_t=0$, whereas the vector equation with $\vec Q\neq0$ requires $\mathsf Z_t\neq0$. The other solution is admissible because $N=Q_t^2+B^2=Q_t^2$ and $N\neq0$ imply $Q_t\neq0$. It gives the opposite pair

$$
\tilde{Ζ}=\pm\left(\sqrt{Q_t}\,e_t+\frac{\vec Q}{2\sqrt{Q_t}}\right).
$$

The discriminant $16N$ is non-zero, so the two solutions are distinct; the fibre has two roots rather than four because the solution $x=0$ is lost. In terms of the characteristic quadratic, the coincidence of the eigenvalues is the vanishing of its discriminant, which is $-4B^2$; in the root quadratic the same condition is the vanishing of the constant term. This is the constant–discriminant exchange of *The Squaring Map and Its Fibres in the Biquaternion Algebra*.

**Example.** Take $\tilde Q=e_t+\vec e_x+i\vec e_y$. Then $Q_t=1$, $B^2=1+i^2=0$, $N=1$ and $\vec Q\neq0$, so $\tilde Q\in\Sigma_{10}\cap\{\vec Q\neq0\}$. The quadratic is $4x(x-1)=0$, with admissible solution $x=1$ and excluded solution $x=0$. The roots are

$$
\tilde{Ζ}=\pm\left(e_t+\frac{\vec e_x+i\vec e_y}{2}\right).
$$

Indeed, $\vec v=(\vec e_x+i\vec e_y)/2$ satisfies $\vec v^2=0$, and $(e_t+\vec v)^2=e_t+2\vec v=\tilde Q$.

## The Fibre over the Non-Regular Radial Stratum: Two Roots

Let $\tilde Q\in\Sigma_{01}$, so $N=0$, $B^2\neq0$ and $\vec Q\neq0$. The discriminant $16N$ vanishes, so the quadratic has the double solution

$$
x=-\frac{-4Q_t}{2\cdot4}=\frac{Q_t}{2}.
$$

This solution is non-zero: from $N=Q_t^2+B^2=0$ we get $Q_t^2=-B^2$, and $B^2\neq0$ gives $Q_t\neq0$. Hence $x=Q_t/2$ is the one admissible solution, and it gives the opposite pair

$$
\tilde{Ζ}=\pm\left(\sqrt{\frac{Q_t}{2}}\,e_t
+\frac{\vec Q}{2\sqrt{Q_t/2}}\right).
$$

The double solution gives one pair, not two: a repeated value of $x$ is one admissible value. The square of each displayed element has scalar part $Q_t/2-B^2/(4(Q_t/2))=Q_t$ by the quadratic, and vector part $\vec Q$.

**Example.** Take $\tilde Q=e_t+i\vec e_x$. Then $Q_t=1$, $B^2=-1$, $N=0$, so $\tilde Q\in\Sigma_{01}$. The quadratic is

$$
4x^2-4x+1=(2x-1)^2,
$$

with double solution $x=1/2$, and the roots are

$$
\tilde{Ζ}=\pm\frac{1}{\sqrt2}\bigl(e_t+i\vec e_x\bigr).
$$

## The Fibre over the Non-Regular Non-Radial Stratum: Empty Fibre

Let $\tilde Q\in\Sigma_{00}\setminus\{0\}$, so $N=0$, $B^2=0$ and $\vec Q\neq0$. Then $Q_t^2=N-B^2=0$, so $Q_t=0$ and $\tilde Q=\vec Q$ is a non-zero nilpotent. The quadratic is

$$
r_{\tilde Q}(x)=4x^2,
$$

whose only solution is $x=0$. That solution is inadmissible because $\vec Q\neq0$ forces $\mathsf Z_t\neq0$. Hence the fibre is empty.

**Alternative obstruction.** Suppose $\tilde Q=\tilde{Ζ}^2$ with $\tilde Q^2=0$. Then $\tilde{Ζ}^4=0$. Under $\mathbb{B}\cong M_2(\mathbb{C})$, a $2\times2$ matrix with fourth power zero is nilpotent, and a nilpotent $2\times2$ matrix has square zero. Thus $\tilde{Ζ}^2=0$, so $\tilde Q=0$, a contradiction.

**Example.** Take $\tilde Q=\vec e_x+i\vec e_y$. Then $Q_t=0$, $B^2=1+i^2=0$, $N=0$ and $\tilde Q\neq0$. The element is a non-zero nilpotent and has no square root. The origin is exceptional: its fibre is the whole square-zero cone $\Sigma_{00}$, as *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra* proves.

## The Roots Stay in the Stratum

**Proposition.** For a non-scalar $\tilde Q$ and any root $\tilde{Ζ}$ of $\tilde Q$,

$$
N(\tilde{Ζ})^2=N(\tilde Q),\qquad
B^2(\tilde Q)=4\mathsf Z_t^2\,B^2(\tilde{Ζ}).
$$

Since $\mathsf Z_t\neq0$, the predicates $N\neq0$ and $B^2\neq0$ agree for $\tilde Q$ and $\tilde{Ζ}$. Every non-scalar root lies in the same stratum as its square.

*Proof.* The quaternionic norm is multiplicative, so $N(\tilde Q)=N(\tilde{Ζ}^2)=N(\tilde{Ζ})^2$. The vector part of $\tilde Q=\tilde{Ζ}^2$ is $2\mathsf Z_t\vec{\mathsf Z}$; a scalar factor multiplies the vector square by the square of that scalar, so

$$
B^2(\tilde Q)=B^2(2\mathsf Z_t\vec{\mathsf Z})=4\mathsf Z_t^2B^2(\tilde{Ζ}).
$$

Both factors $4\mathsf Z_t^2$ of the second identity and the non-vanishing of $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$ are non-zero, so the vector part and the vector square of a root vanish exactly when those of its square vanish. ∎

**Corollary.** The roots of $\Sigma_{11}$ lie in $\Sigma_{11}$; the roots of $\Sigma_{10}\cap\{\vec Q\neq0\}$ lie in $\Sigma_{10}\cap\{\vec Q\neq0\}$; the roots of $\Sigma_{01}$ lie in $\Sigma_{01}$; and $\Sigma_{00}\setminus\{0\}$ has no roots.

## Summary

For a non-scalar radicand $\tilde Q=Q_te_t+\vec Q$ with $\vec Q\neq0$:

- the square-root equation reduces to $r_{\tilde Q}(x)=4x^2-4Q_tx-B^2=0$ in $x=\mathsf Z_t^2$, with constant term $-B^2$ and discriminant $16N$;
- each non-zero solution $x$ gives the opposite pair $\pm\bigl(\sqrt x\,e_t+\vec Q/(2\sqrt x)\bigr)$, and the fibre size is twice the number of distinct non-zero solutions;
- on $\Sigma_{11}$ the two solutions $x_\pm=(Q_t\pm\sqrt N)/2$ are distinct and non-zero, giving four roots;
- on $\Sigma_{10}\cap\{\vec Q\neq0\}$ the solutions are $x=0$, excluded, and $x=Q_t\neq0$, giving two roots;
- on $\Sigma_{01}$ the double solution $x=Q_t/2\neq0$ gives two roots;
- on $\Sigma_{00}\setminus\{0\}$ the only solution is $x=0$, excluded, so the fibre is empty;
- every non-scalar root lies in the same stratum as its square, by $N(\tilde{Ζ})^2=N(\tilde Q)$ and $B^2(\tilde Q)=4\mathsf Z_t^2B^2(\tilde{Ζ})$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | Non-scalar radicand, $\vec Q\neq0$ |
| $N=Q_t^2+B^2$ | Quaternionic norm; discriminant of $r_{\tilde Q}$ is $16N$ |
| $B^2=Q_x^2+Q_y^2+Q_z^2=(\vec Q,\vec Q)$ | Vector square; constant term of $r_{\tilde Q}$ is $-B^2$ |
| $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ | A square root of $\tilde Q$ |
| $x=\mathsf Z_t^2$ | Square of the scalar part of a root |
| $x_\pm=\tfrac12(Q_t\pm\sqrt N)$ | The two solutions of $r_{\tilde Q}$ when $N\neq0$ |
| $\Sigma_{11},\Sigma_{10},\Sigma_{01},\Sigma_{00}$ | The four strata |
| $\Sigma_{10}\cap\{\vec Q\neq0\}$ | The non-scalar part of the regular non-radial stratum |

## Further Reading

- [The Squaring Map and Its Fibres in the Biquaternion Algebra](the-squaring-map-and-its-fibres-in-the-biquaternion-algebra.html), for the square formula, the master fibre table and the constant–discriminant exchange.
- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the spectral quadratic and its discriminant.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the four strata and the two invariants.
- [The Regular Radial Stratum: Apotent Elements](the-regular-radial-stratum-apotent-elements.html), for the stratum $\Sigma_{11}$.
- [The Regular Non-Radial Stratum: Scaled Unipotent Elements](the-regular-non-radial-stratum-scaled-unipotent-elements.html), for the stratum $\Sigma_{10}$ and its scalar and non-scalar parts.
- [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html), for the stratum $\Sigma_{01}$.
- [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html), for the stratum $\Sigma_{00}$.
- [The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for the origin and the whole square-zero cone.
- [The Square Roots of a Complex Scalar in the Biquaternion Algebra](the-square-roots-of-a-complex-scalar-in-the-biquaternion-algebra.html), for the scalar line $\vec Q=0$.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html), for the potency classification.
