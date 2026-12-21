# __The Squaring Map and Its Fibres in the Biquaternion Algebra__

## Introduction

The squaring map $S(\tilde Q)=\tilde Q^2$ is the first non-linear operation of the biquaternion algebra. This article derives its coordinate formula, then reads from that formula the image of $S$, the three special square equations, the square-root equation, and the classification of the fibres of $S$ over the four strata of regularity and radiality.

For a non-scalar radicand $\tilde Q=Q_te_t+\vec Q$ the equation $\tilde{Ζ}^2=\tilde Q$ reduces to a single quadratic in the square of the scalar part of a root,

$$
r_{\tilde Q}(x)=4x^2-4Q_tx-B^2,
$$

with constant term $-B^2$ and discriminant $16N$. The characteristic quadratic

$$
p_{\tilde Q}(X)=X^2-2Q_tX+N
$$

has constant term $N$ and discriminant $-4B^2$. The two invariants $N$ and $B^2$ therefore exchange roles between the two polynomials, and this exchange is the reason the four potency classes and the four non-scalar fibre types match. The detailed non-scalar fibres are computed in §*The Four Non-Scalar Fibres*; the exceptional scalar line is treated in *The Square Roots of a Complex Scalar in the Biquaternion Algebra*.

## Conventions

Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ has basis $e_t,\vec e_x,\vec e_y,\vec e_z$, with $e_t$ central and idempotent, $\vec e_x^2=\vec e_y^2=\vec e_z^2=-e_t$, and $\vec e_x\vec e_y=\vec e_z$ cyclically. Write

$$
\tilde Q=Q_te_t+\vec Q,\qquad
\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,\qquad Q_\mu\in\mathbb{C}.
$$

Put

$$
B^2=(\vec Q,\vec Q)=Q_x^2+Q_y^2+Q_z^2,
\qquad
N=Q_t^2+B^2=\langle\tilde Q\rangle_{\natural}.
$$

The quaternionic conjugation is ${}^{\natural}$, so $\tilde Q^{\natural}=Q_te_t-\vec Q$ and $\tilde Q^{\natural}\tilde Q=Ne_t$. The four strata are

$$
\Sigma_{11}=\{N\neq0,\ B^2\neq0\},\quad
\Sigma_{10}=\{N\neq0,\ B^2=0\},\quad
\Sigma_{01}=\{N=0,\ B^2\neq0\},\quad
\Sigma_{00}=\{N=0,\ B^2=0\}.
$$

The scalar line is $\{Q_te_t:Q_t\neq0\}=\Sigma_{10}\cap\{\vec Q=0\}$; $\Sigma_{10}\cap\{\vec Q\neq0\}$ is its non-scalar part. A candidate root is written $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$, and $x=\mathsf Z_t^2$.

## The Squaring Map

**Definition.** The squaring map is

$$
S:\mathbb{B}\longrightarrow\mathbb{B},\qquad S(\tilde Q)=\tilde Q^2,
$$

the square being taken in the plain bilinear product of the algebra.

**Elementary properties.** The map is even, $S(-\tilde Q)=S(\tilde Q)$, so it is not injective. It is not surjective either: the image omits the non-zero nilpotents, by §*The Image of the Squaring Map* below.

## The Square Formula

**The pure square.** For $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$, the cross terms cancel in $\vec Q^2$ because $\vec e_x\vec e_y=-\vec e_y\vec e_x$ cyclically, and

$$
\vec Q^2=-(Q_x^2+Q_y^2+Q_z^2)e_t=-B^2e_t.
$$

The quantity $B^2$ is single-valued; the complex length $B=\sqrt{B^2}$ is defined only up to sign, and the article uses only $B^2$.

**The square of a general element.** Expanding $\tilde Q^2=(Q_te_t+\vec Q)^2$, with $e_t$ central and idempotent, gives

$$
\tilde Q^2=\bigl(Q_t^2-B^2\bigr)e_t+2Q_t\vec Q.
$$

The scalar part is $Q_t^2-B^2$ and the vector part is $2Q_t\vec Q$. Every condition below sets one or both of these coordinates to a prescribed value.

## The Image of the Squaring Map

**Theorem.** The image of $S$ is

$$
S(\mathbb{B})=\mathbb{B}\setminus\bigl(\Sigma_{00}\setminus\{0\}\bigr)
=\Sigma_{11}\sqcup\Sigma_{01}\sqcup\Sigma_{10}\sqcup\{0\}.
$$

*Proof.* 1. **The fibre over $0$.** By the square formula, $S(\tilde Q)=0$ if and only if $Q_t\vec Q=0$ and $Q_t^2=B^2$. If $Q_t=0$, these reduce to $B^2=0$. If $Q_t\neq0$, then $\vec Q=0$, hence $B^2=0$ and $Q_t^2=0$, impossible. Thus $S^{-1}(0)=\{Q_t=0,\ B^2=0\}=\Sigma_{00}$.

2. **No non-zero element of $\Sigma_{00}$ is a square.** Suppose $\tilde Q=\tilde{Ζ}^2$ and $\tilde Q^2=0$. Then $\tilde{Ζ}^4=0$. Under $\mathbb{B}\cong M_2(\mathbb{C})$, a $2\times2$ matrix with fourth power zero is nilpotent, and a nilpotent $2\times2$ matrix has square zero. Applied to $\mathsf M_2(\tilde{Ζ})$, this gives $\tilde{Ζ}^2=0$ and $\tilde Q=0$.

3. **Every remaining element is a square.** The origin has root $0$; a non-zero scalar $qe_t$ has root $\sqrt q\,e_t$; and every non-scalar element of $\Sigma_{11}$, $\Sigma_{01}$ and $\Sigma_{10}$ has a root by the fibre table of §*The Four Non-Scalar Fibres*. ∎

**Warning.** The map is not stratum-preserving in the direction element $\mapsto$ square. A pure radial element has $Q_t=0$ and $B^2\neq0$, hence $\tilde Q^2=-B^2e_t$ is a non-zero scalar in $\Sigma_{10}\cap\{\vec Q=0\}$. However, every non-scalar root of a non-scalar radicand lies in the stratum of its square, by the proposition of §*The Four Non-Scalar Fibres*.

## The Conditions Read from the Formula

### The central square

**Question.** For which elements $\tilde Q$ is $\tilde Q^2$ central, that is, an element of $\mathbb{C}e_t$?

The vector part $2Q_t\vec Q$ vanishes if and only if $Q_t=0$ or $\vec Q=0$. Hence

$$
\tilde Q^2\in\mathbb{C}e_t
\iff Q_t=0\ \text{or}\ \vec Q=0.
$$

If $Q_t=0$ (pure elements), $\tilde Q^2=-B^2e_t$; if $\vec Q=0$ (central elements), $\tilde Q^2=Q_t^2e_t$. The two families overlap at the origin.

The condition $B^2=0$ is weaker than $\vec Q=0$: for instance $\vec Q=\vec e_x+i\vec e_y$ has $B^2=0$ and $\vec Q\neq0$. If also $Q_t\neq0$, then $2Q_t\vec Q\neq0$ and the square is not central.

### The vanishing square

**Question.** For which elements $\tilde Q$ is $\tilde Q^2=0$?

The square vanishes if and only if $Q_t^2-B^2=0$ and $2Q_t\vec Q=0$. If $Q_t\neq0$, the second equation forces $\vec Q=0$, then $B^2=0$ and $Q_t^2=0$, impossible. Thus $Q_t=0$, and the first equation gives $B^2=0$. Conversely, $Q_t=0$ and $B^2=0$ give $\tilde Q^2=0$. Therefore

$$
\tilde Q^2=0
\iff Q_t=0\ \text{and}\ B^2=0,
$$

and the square-zero locus is exactly $\Sigma_{00}$.

### The square that equals the element

**Question.** For which elements $\tilde Q$ is $\tilde Q^2=\tilde Q$?

Equating scalar and vector coordinates gives

$$
2Q_t\vec Q=\vec Q,\qquad Q_t^2-B^2=Q_t.
$$

If $\vec Q=0$, the first equation is automatic and the second gives $Q_t(Q_t-1)=0$: $\tilde Q\in\{0,e_t\}$. If $\vec Q\neq0$, the first equation gives $2Q_t-1=0$, so $Q_t=\tfrac12$, and the second gives $B^2=-1/4$. Therefore

$$
\tilde Q^2=\tilde Q
\iff
\tilde Q\in\{0,e_t\}
\quad\text{or}\quad
\Bigl(Q_t=\tfrac12,\ B^2=-\tfrac14\Bigr).
$$

In the second family, writing $\vec Q=\tfrac12\vec u$ with $(\vec u,\vec u)=-1$ gives $\tilde Q=\tfrac12(e_t+\vec u)$. These are the non-trivial idempotents of *The Two Idempotents of a Root of One*, equivalently the halves $\tfrac12(e_t+\tilde{Ζ})$ of the non-trivial roots $\tilde{Ζ}^2=e_t$ of *The Square Roots of a Complex Scalar in the Biquaternion Algebra*, §*The Case $q=+1$: Roots of One*.

### The geometry of the locus $B^2=0$

Writing $\vec Q=\vec q+i\vec q'$ with $\vec q,\vec q'\in\mathbb{R}^3$ gives

$$
B^2=(\vec q,\vec q)-(\vec q',\vec q')+2i(\vec q,\vec q'),
$$

so $B^2=0$ is the pair of real equations

$$
(\vec q,\vec q)=(\vec q',\vec q'),\qquad (\vec q,\vec q')=0.
$$

The locus is a real four-dimensional cone, parametrised by $\vec Q=r(\vec u+i\vec v)$ with $r\ge0$ and $\vec u,\vec v$ orthonormal in $\mathbb{R}^3$. Intersecting it with $Q_t=0$ gives the pure square-zero elements of $\Sigma_{00}$.

## The Square-Root Equation and the Root Quadratic

Let $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$. The square formula applied to $\tilde{Ζ}$ and the identity $\tilde{Ζ}^2=\tilde Q$ give

$$
2\mathsf Z_t\vec{\mathsf Z}=\vec Q,
\qquad
\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z})=Q_t.
$$

**The non-scalar reduction.** Assume $\vec Q\neq0$. Then the vector equation forces $\mathsf Z_t\neq0$, and

$$
\vec{\mathsf Z}=\frac{\vec Q}{2\mathsf Z_t}.
$$

Substitution into the scalar equation gives $\mathsf Z_t^2-B^2/(4\mathsf Z_t^2)=Q_t$. With $x=\mathsf Z_t^2$, this is the root quadratic

$$
r_{\tilde Q}(x)=4x^2-4Q_tx-B^2=0.
$$

Its constant term is $-B^2$, its discriminant is $16N$, its two solutions have sum $Q_t$ and product $-B^2/4$, and for $N\neq0$ they are

$$
x_\pm=\frac{Q_t\pm\sqrt N}{2}.
$$

When $N=0$ the double solution is $x=Q_t/2$.

**Admissibility and roots (for $\vec Q\neq0$).** A solution $x$ contributes a root only when $x\neq0$. Each admissible $x$ has two square roots $\mathsf Z_t=\pm\sqrt x$, and each fixes $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$; the two choices give the opposite pair

$$
\pm\left(\sqrt x\,e_t+\frac{\vec Q}{2\sqrt x}\right).
$$

Thus the fibre of a non-scalar radicand is finite, and its cardinality is twice the number of distinct non-zero solutions of $r_{\tilde Q}$.

## The Four Non-Scalar Fibres

**Theorem (the fibre table).** Let $\tilde Q=Q_te_t+\vec Q$. When $\vec Q\neq0$, an admissible $x$ is a non-zero solution of $r_{\tilde Q}(x)=0$, with $x=\mathsf Z_t^2$; each admissible $x$ contributes the opposite pair $\pm\left(\sqrt x\,e_t+\frac{\vec Q}{2\sqrt x}\right)$. On the scalar line $\vec Q=0$, the solution $x=0$ is retained and is admissible in this wider sense: it contributes the pure family $B^2(\vec{\mathsf Z})=-Q_t$, or the cone $\Sigma_{00}$ at $\tilde Q=0$. The fibre $S^{-1}(\tilde Q)$ over the four strata is:

| Stratum | Admissible $x$ | Square roots $\tilde{Ζ}$ | Size | Potency |
|---|---|---|---|---|
| $\Sigma_{11}$ | $x_+$ and $x_-$, with $x_\pm=\tfrac12(Q_t\pm\sqrt N)$ | $\pm\left(\sqrt{x_+}\,e_t+\frac{\vec Q}{2\sqrt{x_+}}\right)$, $\pm\left(\sqrt{x_-}\,e_t+\frac{\vec Q}{2\sqrt{x_-}}\right)$ | $4$ | apotent |
| $\Sigma_{10}$ | $x=Q_t$ for $\vec Q\neq0$; $x=q$ (scalar pair) and $x=0$ (pure family) for $\tilde Q=qe_t$ ($q\neq0$) | $\pm\left(\sqrt{Q_t}\,e_t+\frac{\vec Q}{2\sqrt{Q_t}}\right)$ for $\vec Q\neq0$; $\pm\sqrt q\,e_t$ (from $x=q$, in $\Sigma_{10}$) and $\{\vec{\mathsf Z}:B^2(\vec{\mathsf Z})=-q\}$ (from $x=0$, in $\Sigma_{11}$) for $\tilde Q=qe_t$ | $2$ for $\vec Q\neq0$; infinite for $\tilde Q=qe_t$ | scaled unipotent |
| $\Sigma_{01}$ | $x=Q_t/2$ (double) | $\pm\left(\sqrt{\frac{Q_t}{2}}\,e_t+\frac{\vec Q}{2\sqrt{Q_t/2}}\right)$ | $2$ | scaled idempotent |
| $\Sigma_{00}$ | none for $\tilde Q\neq0$ ($x=0$ is inadmissible); the reduction does not apply at $\tilde Q=0$ | $\varnothing$ for $\tilde Q\neq0$; $\Sigma_{00}$ for $\tilde Q=0$ | $0$ for $\tilde Q\neq0$; infinite for $\tilde Q=0$ | nilpotent |

*Scope.* The division by $\mathsf Z_t$ used to pass from $B^2(\vec{\mathsf Z})=x-Q_t$ to the root quadratic requires $\vec Q\neq0$, which forces $\mathsf Z_t\neq0$; the exceptional scalar line $\vec Q=0$ and the zero nilpotent $\tilde Q=0$ are recorded in the fibre columns and proved in §*The Scalar Line* and in the proposition on the zero nilpotent below. The potency column is the four-sector correspondence of *The Potencies of the Four Strata*.

*Proof.* The discriminant $16N$ controls whether the two solutions coincide, and the constant term $-B^2$ controls whether $x=0$ is a solution. Since $\vec Q\neq0$ forces $\mathsf Z_t\neq0$, the solution $x=0$ never contributes a root.

- If $N\neq0$ and $B^2\neq0$, the two solutions are distinct, and their product $-B^2/4$ is non-zero, so both are admissible: four roots.
- If $N\neq0$ and $B^2=0$, the solutions are $x=0$ and $x=Q_t$; the first is excluded, and $Q_t^2=N\neq0$, so the second is admissible: two roots.
- If $N=0$ and $B^2\neq0$, the double solution is $x=Q_t/2$; from $Q_t^2=-B^2\neq0$ it is non-zero: two roots.
- If $N=0$ and $B^2=0$, then $Q_t^2=N-B^2=0$ and, since the theorem assumes $\vec Q\neq0$, the radicand $\tilde Q=\vec Q$ is a non-zero nilpotent; the quadratic is $4x^2=0$, whose only solution is $x=0$, and this is inadmissible because $\vec Q\neq0$ forces $\mathsf Z_t\neq0$. Hence there is no root. ∎

**Proposition (the zero nilpotent).** The element $0$ lies in $\Sigma_{00}$ and is a nilpotent; its fibre is the entire square-zero cone,
$$
S^{-1}(0)=\Sigma_{00}.
$$
*Proof.* Write $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$. The square formula gives
$$
\tilde{Ζ}^2=\bigl(\mathsf Z_t^2-B^2(\vec{\mathsf Z})\bigr)e_t+2\mathsf Z_t\vec{\mathsf Z}.
$$
Thus $\tilde{Ζ}^2=0$ if and only if $2\mathsf Z_t\vec{\mathsf Z}=0$ and $\mathsf Z_t^2=B^2(\vec{\mathsf Z})$. If $\mathsf Z_t\neq0$, the vector equation forces $\vec{\mathsf Z}=0$, hence $B^2(\vec{\mathsf Z})=0$ and $\mathsf Z_t^2=0$, a contradiction. Therefore $\mathsf Z_t=0$, and the scalar equation reduces to $B^2(\vec{\mathsf Z})=0$. Hence $\tilde{Ζ}=\vec{\mathsf Z}\in\Sigma_{00}$. Conversely, if $\tilde{Ζ}\in\Sigma_{00}$, then $N(\tilde{Ζ})=0$ and $B^2(\tilde{Ζ})=0$, so $\mathsf Z_t^2=N-B^2=0$ and the square formula gives $\tilde{Ζ}^2=0$. So the fibre is $\Sigma_{00}$, infinite: it contains the origin and every non-zero nilpotent. ∎

**Remark (two behaviours inside $\Sigma_{00}$).** The potency class is the same — nilpotent — but the fibre is not: the zero nilpotent has the infinite fibre $\Sigma_{00}$, whereas every non-zero nilpotent has the empty fibre (by the theorem above). The root-quadratic reduction is defined only for $\vec Q\neq0$, so its entry "none for $\tilde Q\neq0$ ($x=0$ is inadmissible)" applies to the non-zero nilpotents and not to $0$.

**Witnesses.** The four rows are realised by $e_t+\vec e_x\in\Sigma_{11}$, $e_t+\vec e_x+i\vec e_y\in\Sigma_{10}\cap\{\vec Q\neq0\}$, $e_t+i\vec e_x\in\Sigma_{01}$, and $\vec e_x+i\vec e_y\in\Sigma_{00}\setminus\{0\}$.

**Proposition (the root stays in the stratum).** For a non-scalar $\tilde Q$ and a root $\tilde{Ζ}$,

$$
N(\tilde{Ζ})^2=N(\tilde Q),\qquad B^2(\tilde Q)=4\mathsf Z_t^2\,B^2(\tilde{Ζ}).
$$

Since $\mathsf Z_t\neq0$, the predicates $N\neq0$ and $B^2\neq0$ agree for $\tilde Q$ and $\tilde{Ζ}$. Every non-scalar root lies in the same stratum as its square.

*Proof.* The quaternionic norm is multiplicative, so $N(\tilde Q)=N(\tilde{Ζ}^2)=N(\tilde{Ζ})^2$. The vector part of $\tilde Q$ is $2\mathsf Z_t\vec{\mathsf Z}$, and a scalar factor multiplies the vector square by its square, so $B^2(\tilde Q)=4\mathsf Z_t^2 B^2(\tilde{Ζ})$. ∎

**Corollary.** The map $S$ sends each of $\Sigma_{11}$, $\Sigma_{10}\cap\{\vec Q\neq0\}$ and $\Sigma_{01}$ into itself, and sends $\Sigma_{00}\setminus\{0\}$ to $\{0\}$.

The four strata are computed in turn; the table above is the summary.

### The Fibre over the Regular Radial Stratum: Four Roots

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

### The Fibre over the Regular Non-Radial Non-Scalar Stratum: Two Roots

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

### The Fibre over the Non-Regular Radial Stratum: Two Roots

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

### The Fibre over the Non-Regular Non-Radial Stratum: Empty Fibre

The stratum $\Sigma_{00}$ contains the zero nilpotent $0$ and the non-zero nilpotents. The zero nilpotent is exceptional: its fibre is the whole cone $\Sigma_{00}$, by the proposition of §*The Four Non-Scalar Fibres*. Every non-zero nilpotent has empty fibre, as follows.

Let $\tilde Q\in\Sigma_{00}\setminus\{0\}$. Then $N=0$ and $B^2=0$, so $Q_t^2=N-B^2=0$ and hence $Q_t=0$; therefore $\tilde Q=\vec Q$ with $\vec Q\neq0$.

**Theorem (the non-zero nilpotents have no square root).** For every $\tilde Q\in\Sigma_{00}\setminus\{0\}$, the fibre $S^{-1}(\tilde Q)$ is empty.

*Proof.* Suppose $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ satisfies $\tilde{Ζ}^2=\tilde Q$. The square formula gives the scalar and vector equations
$$
2\mathsf Z_t\vec{\mathsf Z}=\vec Q,\qquad
\mathsf Z_t^2-B^2(\vec{\mathsf Z})=Q_t=0.
$$
Since $\vec Q\neq0$, the vector equation forces $\mathsf Z_t\neq0$. Applying $B^2$ to $\vec Q=2\mathsf Z_t\vec{\mathsf Z}$ gives
$$
B^2(\vec Q)=4\mathsf Z_t^2\,B^2(\vec{\mathsf Z}),
$$
because $B^2$ is a quadratic form. But $B^2(\vec Q)=0$ since $\tilde Q\in\Sigma_{00}$, and $\mathsf Z_t\neq0$, so $B^2(\vec{\mathsf Z})=0$. The scalar equation then reads $\mathsf Z_t^2=0$, hence $\mathsf Z_t=0$, a contradiction. Therefore no such $\tilde{Ζ}$ exists. ∎

**The root-quadratic reading.** For a non-scalar radicand the reduction gives $r_{\tilde Q}(x)=4x^2-4Q_tx-B^2=4x^2=0$ in $x=\mathsf Z_t^2$, with unique solution $x=0$. That solution is inadmissible: $x=0$ means $\mathsf Z_t=0$, while $2\mathsf Z_t\vec{\mathsf Z}=\vec Q\neq0$ requires $\mathsf Z_t\neq0$. This is the entry for $\Sigma_{00}$ in the table of §*The Four Non-Scalar Fibres*, and its size is $0$.

**Alternative obstruction.** Suppose $\tilde Q=\tilde{Ζ}^2$ with $\tilde Q^2=0$. Then $\tilde{Ζ}^4=0$. Under $\mathbb{B}\cong M_2(\mathbb{C})$, a $2\times2$ matrix with fourth power zero is nilpotent, and a nilpotent $2\times2$ matrix has square zero. Thus $\tilde{Ζ}^2=0$, so $\tilde Q=0$, a contradiction.

**Example.** Take $\tilde Q=\vec e_x+i\vec e_y$. Then $Q_t=0$, $B^2=1+i^2=0$, $N=0$ and $\tilde Q\neq0$. The element is a non-zero nilpotent and has no square root. The zero nilpotent is the exception: its fibre is the whole square-zero cone $\Sigma_{00}$, by the proposition above, as *The Square Roots of a Complex Scalar in the Biquaternion Algebra*, §*The Case $q=0$: Roots of Zero*, also proves.

## The Scalar Line

The reduction assumes $\vec Q\neq0$ (so that $\mathsf Z_t\neq0$) and fails at $\vec Q=0$. Let $\tilde Q=qe_t$.

If $q\neq0$, then $Q_t=q$, $\vec Q=0$, $B^2(qe_t)=0$ and $N(qe_t)=q^2\neq0$, so $qe_t\in\Sigma_{10}$. The vector equation $2\mathsf Z_t\vec{\mathsf Z}=0$ gives $\vec{\mathsf Z}=0$ or $\mathsf Z_t=0$. The scalar case gives $\mathsf Z_t^2=q$, hence the two scalar roots $\pm\sqrt q\,e_t$, lying in $\Sigma_{10}\cap\{\vec Q=0\}$. For a scalar root $\pm\sqrt q\,e_t$, $Q_t=\pm\sqrt q\neq0$, $B^2=0$ and $N=q\neq0$, so it lies in $\Sigma_{10}$. The pure case gives $\tilde{Ζ}=\vec{\mathsf Z}$ with $B^2(\vec{\mathsf Z})=(\vec{\mathsf Z},\vec{\mathsf Z})=-q$; here $Q_t=0$, $B^2(\tilde{Ζ})=-q\neq0$ and $N(\tilde{Ζ})=Q_t^2+B^2=-q\neq0$, so $\tilde{Ζ}\in\Sigma_{11}$. It is a four-real-parameter family; the proposition below proves it is infinite. So the fibre is positive-dimensional and mixes the strata. The root quadratic $r_{\tilde Q}(x)=4x(x-q)$ has the two solutions $x=q$ and $x=0$: the value $x=q$ gives the scalar pair, while $x=0$ corresponds to $\mathsf Z_t=0$ and the scalar equation $B^2(\vec{\mathsf Z})=-q$, namely the pure family. The division $\vec{\mathsf Z}=\vec Q/(2\mathsf Z_t)$ fails at $x=0$, which is why the pure family is not obtained from the pair formula.

**Proposition (the pure family over $qe_t$ is infinite).** Let $q\neq0$ and let
$$
P_q=\{\vec{\mathsf Z}\in\mathbb{C}^3:\ B^2(\vec{\mathsf Z})=-q\}.
$$
Then $P_q$ is a non-empty complex surface of complex dimension $2$, real dimension $4$, and is infinite.

*Proof.* Choose $c\in\mathbb{C}$ with $c^2=-q$; then $c\neq0$ because $q\neq0$, and $\vec{\mathsf Z}=c\,\vec e_x$ satisfies
$$
B^2(c\vec e_x)=c^2=-q,
$$
so $P_q\neq\varnothing$. The defining equation $B^2(\vec{\mathsf Z})=z_x^2+z_y^2+z_z^2=-q$ is one polynomial equation in three complex variables, and its gradient $2(z_x,z_y,z_z)$ vanishes only at $0$, which is not in $P_q$ since $q\neq0$. Hence $P_q$ is a smooth complex hypersurface, of complex dimension $2$ and real dimension $4$; in particular it is infinite. Explicitly, for every $s\in(0,1)$,
$$
\vec{\mathsf Z}(s)=c\left(\frac{1-s^2}{1+s^2}\,\vec e_x+\frac{2s}{1+s^2}\,\vec e_y\right)
$$
lies in $P_q$, because
$$
\frac{(1-s^2)^2+4s^2}{(1+s^2)^2}=1.
$$
The second coordinate is $c\,\frac{2s}{1+s^2}$, which is injective on $s\in(0,1)$ since $\frac{d}{ds}\frac{2s}{1+s^2}=\frac{2(1-s^2)}{(1+s^2)^2}>0$ there; hence this already produces infinitely many distinct pure roots. ∎

If $q=0$, the equation is $\tilde{Ζ}^2=0$ and the fibre is the whole square-zero cone $\Sigma_{00}$, the origin together with the non-zero nilpotents. The scalar line is not a fifth stratum: its non-zero part is $\Sigma_{10}\cap\{\vec Q=0\}$, and $0$ is a point of $\Sigma_{00}$.

## Potency and the Two Quadratics

For the same radicand $\tilde Q$ the characteristic quadratic and the root quadratic are

$$
p_{\tilde Q}(X)=X^2-2Q_tX+N,\qquad
r_{\tilde Q}(x)=4x^2-4Q_tx-B^2.
$$

The characteristic quadratic has constant term $N$ and discriminant $-4B^2$: its constant term tests regularity, its discriminant tests radiality. The root quadratic has constant term $-B^2$ and discriminant $16N$: its constant term tests radiality, its discriminant tests regularity. The invariants $N$ and $B^2$ have exchanged positions, and the four sign patterns give both the four potency classes and the four non-scalar fibre types. The fibre sizes and the admissible values of $x$ are the table of §*The Four Non-Scalar Fibres*.

The correspondence fails only on the scalar line: over $qe_t$ with $q\neq0$ the fibre is infinite and crosses strata, and over $0$ the fibre is the entire cone $\Sigma_{00}$ while every other nilpotent has empty fibre. The potency names are those of *The Potencies of the Four Strata*. The equality of the two classifications off the scalar line is the statement of the constant–discriminant exchange above.

## Summary

- $\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q$, with $B^2=(\vec Q,\vec Q)$ and $\vec Q^2=-B^2e_t$.
- The image of $S$ is $\mathbb{B}\setminus(\Sigma_{00}\setminus\{0\})$; the fibre over $0$ is $\Sigma_{00}$.
- $\tilde Q^2$ is central if and only if $Q_t=0$ or $\vec Q=0$; $\tilde Q^2=0$ if and only if $Q_t=0$ and $B^2=0$; $\tilde Q^2=\tilde Q$ if and only if $\tilde Q\in\{0,e_t\}$ or $\tilde Q=\tfrac12(e_t+\vec u)$ with $(\vec u,\vec u)=-1$.
- For $\vec Q\neq0$, the root equation reduces to $r_{\tilde Q}(x)=4x^2-4Q_tx-B^2=0$ in $x=\mathsf Z_t^2$, with constant term $-B^2$ and discriminant $16N$; each non-zero solution gives an opposite pair of roots.
- The non-scalar fibres have $4$, $2$, $2$, $0$ roots on $\Sigma_{11}$, $\Sigma_{10}\cap\{\vec Q\neq0\}$, $\Sigma_{01}$, $\Sigma_{00}\setminus\{0\}$; every non-scalar root stays in the stratum of its square.
- On the scalar line, $qe_t$ with $q\neq0$ has two scalar roots and a four-real-parameter pure family in $\Sigma_{11}$; the origin has the whole cone $\Sigma_{00}$.
- The characteristic quadratic $p_{\tilde Q}$ and the root quadratic $r_{\tilde Q}$ exchange the constant term and discriminant, so potency and non-scalar fibre type are two readings of the same pair $(N,B^2)$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra |
| $\tilde Q=Q_te_t+\vec Q$ | Element; radicand of the square-root equation |
| $B^2=Q_x^2+Q_y^2+Q_z^2=(\vec Q,\vec Q)$ | Square of the vector part; constant term of $r_{\tilde Q}$ is $-B^2$ |
| $N=Q_t^2+B^2=\langle\tilde Q\rangle_{\natural}$ | Quaternionic norm; discriminant of $r_{\tilde Q}$ is $16N$ |
| $S(\tilde Q)=\tilde Q^2$ | Squaring map |
| $\Sigma_{11},\Sigma_{10},\Sigma_{01},\Sigma_{00}$ | The four strata |
| $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ | A square root of $\tilde Q$ |
| $x=\mathsf Z_t^2$ | Root-quadratic variable |
| $r_{\tilde Q}(x)=4x^2-4Q_tx-B^2$ | Root quadratic |
| $p_{\tilde Q}(X)=X^2-2Q_tX+N$ | Characteristic quadratic |

## Further Reading

- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the eigenvalues, the constant term and the discriminant of $p_{\tilde Q}$.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the two cones and the four strata.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html), for the potency vocabulary and the classification of the four strata.
- [The Square Roots of a Complex Scalar in the Biquaternion Algebra](the-square-roots-of-a-complex-scalar-in-the-biquaternion-algebra.html), for the scalar-line fibre, including $q=-1$.
- [The Square Roots of a Complex Scalar in the Biquaternion Algebra](the-square-roots-of-a-complex-scalar-in-the-biquaternion-algebra.html), for the scalar-line fibre, including the cases $q=+1$ and $q=0$.
- [The Two Idempotents of a Root of One](the-two-idempotents-of-a-root-of-one.html), for the non-trivial solutions of $\tilde Q^2=\tilde Q$.
- [The Plain Bilinear Product](the-plain-bilinear-product.html), for the product and the basis.
- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the coordinate split.
