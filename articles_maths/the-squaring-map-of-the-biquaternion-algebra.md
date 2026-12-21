# __The Squaring Map of the Biquaternion Algebra__

## Introduction

The squaring map $S(\tilde Q)=\tilde Q^2$ is the first operation of the algebra that is not linear. The aim of this article is to obtain, as quickly and as invariantly as possible, the formula

$$
\tilde Q^2=\bigl(Q_t^2-B^2\bigr)e_t+2Q_t\vec Q,
$$

and then to read from it — and only from it — the image of the map, the conditions under which the square is central, vanishes or returns the element, and the geometry of the locus $B^2=0$. The map is the object whose fibres are classified in *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*; the two conditions $N=0$ and $B^2=0$ that cut out its four strata of fibres are the two invariants read through *The Characteristic Quadratic of the Biquaternion Algebra* and *The Root Quadratic of the Squaring Map of the Biquaternion Algebra*.

The article is form-free. It uses the product, the coefficients and the scalar–vector split of *The Complex Four-Dimensional Space*, and it pairs no two different elements. No norm and no form appears.

## The Squaring Map

**Definition.** The **squaring map** of the algebra is

$$
S:\mathbb{B}\longrightarrow\mathbb{B},\qquad S(\tilde Q)=\tilde Q^2,
$$

the square being taken in the plain bilinear product of the algebra.

**Elementary properties.** The map is even, $S(-\tilde Q)=S(\tilde Q)$, because $(-\tilde Q)^2=\tilde Q^2$; it is therefore not injective, since $\tilde Q$ and $-\tilde Q$ have the same square for every $\tilde Q\neq0$. It is not surjective either; the missing values are the non-zero nilpotents, by §*The Image of the Squaring Map* below.

## The Square Formula

**Setup.** Write the general element in the scalar–vector split,

$$
\tilde Q=Q_te_t+\vec Q,\qquad
\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z ,
$$

with $Q_t,Q_x,Q_y,Q_z\in\mathbb{C}$, and put

$$
B^2=(\vec Q,\vec Q)=Q_x^2+Q_y^2+Q_z^2 .
$$

The quantity $B^2$ is single-valued and involves no choice of square root; the complex length $B=\sqrt{Q_x^2+Q_y^2+Q_z^2}$ is defined only up to sign, and the article uses only $B^2$. Notice that $B^2$ is complex and can vanish for a non-zero vector part.

**The square.** Using the product table, $\vec e_x^2=\vec e_y^2=\vec e_z^2=-e_t$ and $\vec e_x\vec e_y=-\vec e_y\vec e_x=\vec e_z$ cyclically, so the cross terms cancel in $\vec Q^2$:

$$
\vec Q^2=-\bigl(Q_x^2+Q_y^2+Q_z^2\bigr)e_t=-B^2e_t .
$$

Expanding $\tilde Q^2=(Q_te_t+\vec Q)(Q_te_t+\vec Q)$ with $e_t$ central and idempotent gives

$$
\boxed{\;\tilde Q^2=\bigl(Q_t^2-B^2\bigr)e_t+2Q_t\vec Q\;}
$$

This is the formula the rest of the article reads. The square is completely determined by the pair

$$
\bigl(\underbrace{Q_t^2-B^2}_{\text{scalar}},\ \underbrace{2Q_t\vec Q}_{\text{vector}}\bigr),
$$

and every condition below is obtained by setting one or both entries of this pair to a prescribed value.

## The Image of the Squaring Map

**Theorem.** The image of $S$ is the whole algebra except the non-zero elements of $\Sigma_{00}$:

$$
S(\mathbb{B})=\mathbb{B}\setminus\bigl(\Sigma_{00}\setminus\{0\}\bigr)
          =\Sigma_{11}\sqcup\Sigma_{01}\sqcup\Sigma_{10}\sqcup\{0\},
$$

where $\Sigma_{ij}$ are the four strata of *Introduction to the Four Strata of Regularity and Radiality*. Equivalently:

- the fibre over $0$ is the square-zero cone, $S^{-1}(0)=\Sigma_{00}$;
- every element of $\Sigma_{11}$, $\Sigma_{01}$ and $\Sigma_{10}$ is a square;
- no non-zero element of $\Sigma_{00}$ is a square.

**Proof.** *1. The fibre over $0$.* From the formula, $S(\tilde Q)=0$ if and only if $Q_t\vec Q=0$ and $Q_t^2=B^2$. If $Q_t=0$, these reduce to $B^2=0$. If $Q_t\neq0$, then $\vec Q=0$, hence $B^2=0$ and $Q_t^2=0$, impossible. Thus $S(\tilde Q)=0\iff Q_t=0$ and $B^2=0\iff\tilde Q\in\Sigma_{00}$, so $S^{-1}(0)=\Sigma_{00}$.

*2. No non-zero element of $\Sigma_{00}$ is a square.* Suppose $\tilde Q\in\Sigma_{00}\setminus\{0\}$ and $\tilde Q=\tilde{Ζ}^2$. By step 1, $\tilde Q^2=0$, so $\tilde{Ζ}^4=0$. Under $\mathbb{B}\cong M_2(\mathbb{C})$, a $2\times2$ matrix with fourth power zero is nilpotent, hence has square zero; applied to $\mathsf M_2(\tilde{Ζ})$, this gives $\tilde{Ζ}^2=0$ and $\tilde Q=0$, a contradiction.

*3. Every remaining element is a square.* The element $0$ has root $0$; a non-zero scalar $qe_t$ has root $\sqrt q\,e_t$; and a non-scalar element of $\Sigma_{11}$, $\Sigma_{01}$ or $\Sigma_{10}$ has roots by *The Fibre Classification of the Squaring Map of the Biquaternion Algebra* and its companion fibre articles. ∎

## The Conditions Read from the Formula

From $\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q$, four conditions follow directly.

### The central square

**Question.** For which elements $\tilde Q$ is the square $\tilde Q^2$ central, that is, an element of the scalar line $\mathbb{C}e_t$?

**First reduction.** By the square formula, the two coordinates of $\tilde Q^2$ in the basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$ are

$$
\text{scalar part}=\bigl(Q_t^2-B^2\bigr)e_t,
\qquad
\text{vector part}=2Q_t\vec Q .
$$

An element belongs to $\mathbb{C}e_t$ exactly when its vector part is zero. Hence

$$
\tilde Q^2\in\mathbb{C}e_t
\iff 2Q_t\vec Q=0 .
$$

**Solving the vector equation.** The product $2Q_t\vec Q$ is formed in $\mathbb{C}^3$ with $\vec Q=(Q_x,Q_y,Q_z)$ and the scalar $2Q_t\in\mathbb{C}$. Its three coordinates are

$$
2Q_tQ_x,\qquad 2Q_tQ_y,\qquad 2Q_tQ_z .
$$

They all vanish if and only if either $2Q_t=0$, that is $Q_t=0$, or $Q_x=Q_y=Q_z=0$, that is $\vec Q=0$. This is the zero-product property in the field $\mathbb{C}$ applied coordinatewise. Therefore

$$
\tilde Q^2\in\mathbb{C}e_t
\iff Q_t=0\ \text{or}\ \vec Q=0 .
$$

**The two cases, with the square computed.** Each case gives a concrete family and a concrete square.

- **Case $Q_t=0$ (pure elements).** Then $\tilde Q=\vec Q$, and the vector coordinate $2Q_t\vec Q$ vanishes automatically. Substituting $Q_t=0$ into the formula leaves $\tilde Q^2=-B^2e_t$, which is central. The family is the pure subspace and its square is the scalar $-B^2e_t$.
- **Case $\vec Q=0$ (central elements).** Then $\tilde Q=Q_te_t$, and the vector coordinate $2Q_t\vec Q$ vanishes. The formula gives $\tilde Q^2=Q_t^2e_t$, which is central. The family is the scalar line and its square is the scalar $Q_t^2e_t$.

The two cases overlap at $\tilde Q=0$, and every central square arises from one of them.

**Why $\vec Q=0$ cannot be weakened to $B^2=0$.** The condition $B^2=(\vec Q,\vec Q)=0$ is weaker than $\vec Q=0$ because $B^2$ is a complex square, not a sum of squares of real numbers. For example, $\vec Q=\vec e_x+i\vec e_y$ has $\vec Q\neq0$ and $B^2=1+i^2=0$. If $Q_t\neq0$, then $2Q_t\vec Q\neq0$ because $2Q_t$ is a non-zero complex scalar and $\vec Q$ is a non-zero vector in $\mathbb{C}^3$; the vector coordinate of the square does not vanish and the square is not central. Hence $B^2=0$ alone does not imply $\tilde Q^2\in\mathbb{C}e_t$.

### The vanishing square

**Question.** For which elements $\tilde Q$ is $\tilde Q^2=0$?

**First reduction.** An element of $\mathbb{B}$ is zero exactly when both its scalar coordinate and its vector coordinate are zero. By the square formula, this gives the system

$$
Q_t^2-B^2=0,
\qquad
2Q_t\vec Q=0 .
$$

We solve it by separating the cases $Q_t=0$ and $Q_t\neq0$ in the vector equation.

**Case $Q_t\neq0$.** Since $2Q_t$ is a non-zero complex number, the vector equation $2Q_t\vec Q=0$ forces $\vec Q=0$. Then $B^2=(\vec Q,\vec Q)=0$, and the scalar equation becomes $Q_t^2=0$. This contradicts $Q_t\neq0$, because $\mathbb{C}$ is a field and has no non-zero element with zero square. Hence there are no solutions with $Q_t\neq0$.

**Case $Q_t=0$.** The vector equation becomes $0\cdot\vec Q=0$, which holds for every $\vec Q$. The scalar equation becomes $-B^2=0$, that is $B^2=0$. Thus the solutions are exactly the pure elements $\tilde Q=\vec Q$ whose complex length squared vanishes.

**Conclusion.** Combining the two cases,

$$
\tilde Q^2=0
\iff
Q_t=0\ \text{and}\ B^2=0 .
$$

**Check of the converse.** If $Q_t=0$ and $B^2=0$, then the square formula gives $\tilde Q^2=(0-0)e_t+0=0$ directly.

**Interpretation.** These are exactly the elements $\tilde Q=\vec Q$ of the pure subspace lying on the locus $B^2=0$; this locus is described in §*The geometry of the locus $B^2=0$*. The non-zero elements among them are the nilpotents, classified in *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*.

### The square that equals the element

**Question.** For which elements $\tilde Q$ is $\tilde Q^2=\tilde Q$?

**Comparison of coordinates.** Since $(e_t,\vec e_x,\vec e_y,\vec e_z)$ is a basis, two elements of $\mathbb{B}$ are equal exactly when their scalar coordinates and vector coordinates agree. By the square formula and the expression $\tilde Q=Q_te_t+\vec Q$, the equation $\tilde Q^2=\tilde Q$ is therefore equivalent to the system

$$
2Q_t\vec Q=\vec Q,
\qquad
Q_t^2-B^2=Q_t .
$$

The first equation is an equation in $\mathbb{C}^3$ and the second is an equation in $\mathbb{C}$. We split according to whether $\vec Q$ is zero.

**Case $\vec Q=0$.** The vector equation reads $0=0$ and holds. The scalar equation reads $Q_t^2=Q_t$, that is $Q_t(Q_t-1)=0$. Since $\mathbb{C}$ is a field, $Q_t=0$ or $Q_t=1$. This gives the two elements

$$
\tilde Q=0\cdot e_t=0,
\qquad
\tilde Q=1\cdot e_t=e_t .
$$

Both satisfy the original equation: $0^2=0$ and $e_t^2=e_t$.

**Case $\vec Q\neq0$.** Rewrite the vector equation as

$$
2Q_t\vec Q-\vec Q=(2Q_t-1)\vec Q=0 .
$$

Since $\vec Q\neq0$ in $\mathbb{C}^3$ and $2Q_t-1\in\mathbb{C}$, the scalar $2Q_t-1$ must be zero. Hence $Q_t=\tfrac12$. Substituting into the scalar equation gives

$$
B^2=Q_t^2-Q_t=\frac14-\frac12=-\frac14 .
$$

**Converse for the second case.** Suppose $Q_t=\tfrac12$ and $B^2=-\tfrac14$. Then the scalar coordinate of $\tilde Q^2$ is

$$
Q_t^2-B^2=\frac14+\frac14=\frac12=Q_t,
$$

and the vector coordinate is

$$
2Q_t\vec Q=1\cdot\vec Q=\vec Q .
$$

Both coordinates agree with those of $\tilde Q$, so $\tilde Q^2=\tilde Q$. Note that $B^2=-\tfrac14\neq0$ forces $\vec Q\neq0$ automatically, so there is no overlap with the first case.

**Conclusion.** Therefore

$$
\tilde Q^2=\tilde Q
\iff
\tilde Q\in\{0,e_t\}
\quad\text{or}\quad
\Bigl(Q_t=\tfrac12,\ B^2=-\tfrac14\Bigr).
$$

**The second family.** Writing $Q_t=\tfrac12$ and $B^2=-\tfrac14$ as $\tilde Q=\tfrac12 e_t+\vec v$, the condition reads

$$
(\vec v,\vec v)=B^2=-\frac14 .
$$

Putting $\vec v=\tfrac12\vec u$ gives $(\vec u,\vec u)=4(\vec v,\vec v)=-1$, and then $\tilde Q=\tfrac12(e_t+\vec u)$ with $(\vec u,\vec u)=-1$. These are the potency idempotents of *The Idempotents of the Biquaternion Algebra*, read as roots of $+1$ in *The Square Roots of One in the Biquaternion Algebra*.

### The geometry of the locus $B^2=0$

Write $\vec Q=\vec q+i\vec q'$ with $\vec q,\vec q'\in\mathbb{R}^3$. Then

$$
B^2=(\vec q,\vec q)-(\vec q',\vec q')+2i(\vec q,\vec q'),
$$

so $B^2=0$ is the pair of real equations

$$
(\vec q,\vec q)=(\vec q',\vec q'),\qquad (\vec q,\vec q')=0 .
$$

This says that the two real vectors have equal length and are orthogonal. Two real equations in the six real coordinates cut out a real four-dimensional locus, parametrised by

$$
\vec Q=r(\vec u+i\vec v),\qquad r\ge0,
$$

with $\vec u,\vec v$ orthonormal in $\mathbb{R}^3$. On this locus $B=0$ and the sign ambiguity of the complex length disappears. Imposing $Q_t=0$ selects the pure points, which are the square-zero elements above.

### Intrinsic nature

The scalar coefficient $Q_t$ is the scalar part of the element. The quantity $B^2$ is read from the pure part alone, $\vec Q^2=-B^2e_t$, hence from the element and the product with no coordinate choice. All the conditions above — central square, vanishing square, fixed point, locus $B^2=0$ — are therefore intrinsic to the algebra; the sign ambiguity of $B$ does not affect any of them.

## The Characteristic Quadratic of the Square

The invariants of the square follow from the square formula $\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q$ of §*The Square Formula*: the scalar part of $\tilde Q^2$ is $Q_t^2-B^2$, and its vector part is $2Q_t\vec Q$, whose vector square is $4Q_t^2B^2$. Therefore

$$
N(\tilde Q^2)=N^2,\qquad B^2(\tilde Q^2)=4Q_t^2B^2,
$$

and the characteristic quadratic of the square is

$$
p_{\tilde Q^2}(Y)
=Y^2-2(Q_t^2-B^2)Y+N^2
=(Y-\lambda_+^2)(Y-\lambda_-^2),
$$

with discriminant $-16Q_t^2B^2$. Squaring preserves the vanishing of the constant term, since $N^2=0$ exactly when $N=0$, but not the vanishing of the discriminant: the discriminant of the square acquires the factor $4Q_t^2$. A pure radial element has $Q_t=0$ and $B^2\neq0$, hence $\lambda_\pm=\pm iB$ and $\lambda_+^2=\lambda_-^2=-B^2$; its square is the non-zero scalar $-B^2e_t$, which lies on the scalar line of $\Sigma_{10}$. So the squaring map is not stratum-preserving on the whole algebra, even though every non-scalar root of a non-scalar radicand lies in the stratum of its square, which is the stratum-preservation theorem of *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*.

## Summary

- $\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q$, with $B^2=Q_x^2+Q_y^2+Q_z^2=(\vec Q,\vec Q)$ and $\vec Q^2=-B^2e_t$.
- The vector part of the square is $2Q_t\vec Q$, the vector part of the element scaled by $2Q_t$.
- The square is central exactly when $Q_t=0$ or $\vec Q=0$; $B=0$ alone is not enough.
- $\tilde Q^2=0$ iff $Q_t=0$ and $B^2=0$.
- $\tilde Q^2=\tilde Q$ iff $\tilde Q\in\{0,e_t\}$ or $Q_t=\tfrac12$ and $B^2=-\tfrac14$.
- $B^2=0$ is the isotropic cone, of real dimension four.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | the element, with $Q_\mu=q_\mu+iq'_\mu$ |
| $B=\sqrt{Q_x^2+Q_y^2+Q_z^2}$ | the complex length of the vector part, up to sign |
| $B^2=(\vec Q,\vec Q)$ | its square, branch-free |
| $\vec Q^2=-B^2e_t$ | the square of the pure element |
| $\vec q,\ \vec q'$ | the real and the imaginary vector parts of $\vec Q=\vec q+i\vec q'$ |

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the split and the coefficients.
- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the spectral quadratic, its eigenvalues and its discriminant.
- [The Root Quadratic of the Squaring Map of the Biquaternion Algebra](the-root-quadratic-of-the-squaring-map-of-the-biquaternion-algebra.html), for the quadratic of the square-root equation and its degenerations.
- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the fibres of the map over the four strata.
- [Nilpotents](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for the elements whose square vanishes.
- [Idempotents](the-idempotents-of-the-biquaternion-algebra.html), for the elements fixed by their square.
- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the degenerate cone.
- [The Biquaternion Algebra](the-plain-bilinear-product.html), for the product and the basis.
