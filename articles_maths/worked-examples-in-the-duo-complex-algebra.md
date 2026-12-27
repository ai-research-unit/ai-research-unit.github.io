# __Worked Examples in the Duo-Complex Algebra__

## Introduction

This article collects computations in the duo-complex algebra $\mathcal{D}$ with generic element $Q=Q_+Q_{\mathrm{id}}+Q_-Q_{\mathrm{nil}}$ and product
$$
Q_1Q_2=Q_{1+}Q_{2+}\,Q_{\mathrm{id}}
+Q_{1-}Q_{2+}\,Q_{\mathrm{nil}}.
$$
Each example is a direct application of the formulas of the preceding articles.

## Products and Powers

**Example 1 (a product).** Let
$$
Q_1=Q_{\mathrm{id}}+2Q_{\mathrm{nil}},\qquad Q_2=3Q_{\mathrm{id}}-5Q_{\mathrm{nil}}.
$$
Then $Q_{1+}=1$, $Q_{1-}=2$, $Q_{2+}=3$, and
$$
Q_1Q_2=(1\cdot3)Q_{\mathrm{id}}+(2\cdot3)Q_{\mathrm{nil}}
=3Q_{\mathrm{id}}+6Q_{\mathrm{nil}}.
$$
The coefficient $-5$ of $Q_2$ does not enter. In the reverse order,
$$
Q_2Q_1=(3\cdot1)Q_{\mathrm{id}}+(-5\cdot1)Q_{\mathrm{nil}}
=3Q_{\mathrm{id}}-5Q_{\mathrm{nil}},
$$
so $Q_1Q_2-Q_2Q_1=11Q_{\mathrm{nil}}$.

**Example 2 (a power).** For $Q=2Q_{\mathrm{id}}+3Q_{\mathrm{nil}}$,
$$
Q^{2}=2Q=4Q_{\mathrm{id}}+6Q_{\mathrm{nil}},\qquad
Q^{3}=2^{2}Q=8Q_{\mathrm{id}}+12Q_{\mathrm{nil}},\qquad
Q^{n}=2^{n-1}Q.
$$

**Example 3 (a nilpotent).** For $Q=7Q_{\mathrm{nil}}$,
$$
Q^{2}=0,\qquad Q^{n}=0\quad(n\ge2).
$$
The element is nonzero and nilpotent.

## Equations of Elementary Type

**Example 4 (solving a linear equation).** Solve $XQ=R$ for $X$, with $Q=2Q_{\mathrm{id}}+3Q_{\mathrm{nil}}$ and $R=Q_{\mathrm{id}}-Q_{\mathrm{nil}}$. The equation $XQ=Q_+X$ gives
$$
2X=R,\qquad X=\tfrac12 R=\tfrac12Q_{\mathrm{id}}-\tfrac12Q_{\mathrm{nil}}.
$$
The equation $QX=R$ requires $Q_+=2\neq0$ and gives
$$
X=\frac{R}{Q_+}=\tfrac12 R,
$$
the same answer because here $Q_+=2$; in general $XQ$ and $QX$ differ by the coefficient used.

**Example 5 (a square root).** Find $X$ with $X^{2}=3Q_{\mathrm{id}}+4Q_{\mathrm{nil}}$. Since $R_+=3\neq0$, there are two solutions:
$$
X_+=\pm\sqrt3,\qquad
X_-=\frac{4}{X_+}=\pm\frac{4}{\sqrt3}.
$$
Thus $X=\sqrt3\,Q_{\mathrm{id}}+\frac{4}{\sqrt3}Q_{\mathrm{nil}}$ and its negative are the two roots.

**Example 6 (no square root).** The element $R=5Q_{\mathrm{nil}}$ has $R_+=0$ and $R_-=5\neq0$; by the square-root theorem it has no square root in $\mathcal{D}$.

**Example 7 (idempotents).** The elements $E=0$, $E=Q_{\mathrm{id}}$, $E=Q_{\mathrm{id}}+Q_{\mathrm{nil}}$ and $E=Q_{\mathrm{id}}-2Q_{\mathrm{nil}}$ are idempotents. Indeed, for $E=Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}}$,
$$
E^{2}=Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}}=E.
$$
The products among nonzero idempotents are not zero:
$$
(Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}})(Q_{\mathrm{id}}+\mu Q_{\mathrm{nil}})
=Q_{\mathrm{id}}+\lambda Q_{\mathrm{nil}}.
$$

## Matrices and Operators

**Example 8 (the matrix model).** For $Q=2Q_{\mathrm{id}}+3Q_{\mathrm{nil}}$ the matrix model gives
$$
Q\longmapsto\begin{pmatrix}2&0\\3&0\end{pmatrix},
\qquad
L_Q=\begin{pmatrix}2&0\\3&0\end{pmatrix},
\qquad
R_Q=\begin{pmatrix}2&0\\0&2\end{pmatrix}.
$$
The product of $Q_1\mapsto\begin{pmatrix}1&0\\2&0\end{pmatrix}$ and $Q_2\mapsto\begin{pmatrix}3&0\\-5&0\end{pmatrix}$ is
$$
\begin{pmatrix}1&0\\2&0\end{pmatrix}\begin{pmatrix}3&0\\-5&0\end{pmatrix}
=\begin{pmatrix}3&0\\6&0\end{pmatrix},
$$
which is the matrix of $3Q_{\mathrm{id}}+6Q_{\mathrm{nil}}$ from Example 1.

**Example 9 (the kernel and the image).** For $Q=2Q_{\mathrm{id}}+3Q_{\mathrm{nil}}$, the left multiplication $L_Q$ has matrix $\begin{pmatrix}2&0\\3&0\end{pmatrix}$. Its kernel is $\mathbb{C}Q_{\mathrm{nil}}$ (second column zero) and its image is $\mathbb{C}Q=\operatorname{span}\{2Q_{\mathrm{id}}+3Q_{\mathrm{nil}}\}$. The right multiplication is $R_Q=2I_2$, with kernel $0$ and image $\mathcal{D}$.

## The Unitisation and the Exponential

**Example 10 (an exponential).** In $T_2(\mathbb{C})$ take
$$
X=\begin{pmatrix}1&0\\2&0\end{pmatrix}.
$$
Then
$$
\exp X=\begin{pmatrix}e&0\\ 2(e-1)&1\end{pmatrix},
\qquad
\digamma_{\mathrm{map}}(1,0)=\frac{e-1}{1}=e-1.
$$
In the algebra basis this is $(e-1)Q_{\mathrm{id}}+2(e-1)Q_{\mathrm{nil}}+1$.

**Example 11 (the exponential of a nilpotent).** For $Q=4Q_{\mathrm{nil}}$,
$$
\exp Q=1+Q=1+4Q_{\mathrm{nil}}
=\begin{pmatrix}1&0\\4&1\end{pmatrix}.
$$

**Example 12 (the inverse of a unit).** For $U=\begin{pmatrix}2&0\\3&5\end{pmatrix}$ in $T_2(\mathbb{C})$,
$$
U^{-1}=\begin{pmatrix}\tfrac12&0\\[4pt]-\tfrac{3}{2\cdot5}&\tfrac15\end{pmatrix}
=\begin{pmatrix}\tfrac12&0\\[4pt]-\tfrac{3}{10}&\tfrac15\end{pmatrix}.
$$

## Derivations and Automorphisms

**Example 13 (a derivation).** Let $\delta$ be the derivation with $\delta(Q_{\mathrm{id}})=2Q_{\mathrm{nil}}$ and $\delta(Q_{\mathrm{nil}})=-3Q_{\mathrm{nil}}$, namely $\delta=\operatorname{ad}_{R}$ with $R=3Q_{\mathrm{id}}+2Q_{\mathrm{nil}}$. For $Q=Q_+Q_{\mathrm{id}}+Q_-Q_{\mathrm{nil}}$,
$$
\delta(Q)=(2Q_+-3Q_-)Q_{\mathrm{nil}}.
$$

**Example 14 (an automorphism).** The automorphism $\digamma_{\mathrm{map}}_{2,3}$ sends $Q_{\mathrm{id}}\mapsto Q_{\mathrm{id}}+2Q_{\mathrm{nil}}$ and $Q_{\mathrm{nil}}\mapsto3Q_{\mathrm{nil}}$. For $Q=Q_{\mathrm{id}}+5Q_{\mathrm{nil}}$,
$$
\digamma_{\mathrm{map}}_{2,3}(Q)=Q_{\mathrm{id}}+(2+15)Q_{\mathrm{nil}}=Q_{\mathrm{id}}+17Q_{\mathrm{nil}}.
$$
Its inverse is $\digamma_{\mathrm{map}}_{2,3}^{-1}=\digamma_{\mathrm{map}}_{-2/3,1/3}$, since
$$
\digamma_{\mathrm{map}}_{2,3}\circ\digamma_{\mathrm{map}}_{-2/3,1/3}
=\digamma_{\mathrm{map}}_{2+(-2/3)\cdot3,\ 3\cdot(1/3)}=\digamma_{\mathrm{map}}_{0,1}.
$$

## Quadratic Iterates

**Example 15 (two iterates).** Let $C=Q_{\mathrm{id}}+Q_{\mathrm{nil}}$ and $Q=2Q_{\mathrm{id}}+Q_{\mathrm{nil}}$. Then
$$
F_C(Q)=Q^{2}+C=(4Q_{\mathrm{id}}+2Q_{\mathrm{nil}})+(Q_{\mathrm{id}}+Q_{\mathrm{nil}})
=5Q_{\mathrm{id}}+3Q_{\mathrm{nil}}.
$$
Applying $F_C$ again gives
$$
F_C^{2}(Q)=F_C(5Q_{\mathrm{id}}+3Q_{\mathrm{nil}})
=(25Q_{\mathrm{id}}+15Q_{\mathrm{nil}})+(Q_{\mathrm{id}}+Q_{\mathrm{nil}})
=26Q_{\mathrm{id}}+16Q_{\mathrm{nil}}.
$$

## Summary

The worked examples exercise the product formula, the powers $Q^n=Q_+^{n-1}Q$, the nilpotents of square zero, the square-root criterion, the matrix model, the left and right multiplications, the exponential in the unitisation, the inner derivations, the automorphism group and the quadratic map. In each case the computation is a single application of the coordinate formulas
$$
Q_1Q_2=Q_{1+}Q_{2+}Q_{\mathrm{id}}+Q_{1-}Q_{2+}Q_{\mathrm{nil}},
\qquad
Q^{n}=Q_+^{\,n-1}Q.
$$

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Element and the Multiplication of the Duo-Complex Algebra](the-element-and-the-multiplication-of-the-duo-complex-algebra.html), for the product and the powers.
- [The Idempotents, the Nilpotents and the Zero Divisors of the Duo-Complex Algebra](the-idempotents-the-nilpotents-and-the-zero-divisors-of-the-duo-complex-algebra.html), for the square-root criterion.
- [The Unitisation and the Matrix Model of the Duo-Complex Algebra](the-unitisation-and-the-matrix-model-of-the-duo-complex-algebra.html), for the matrix computations.
- [The Exponential and Lie Group Structure of the Duo-Complex Algebra](duo-complex-exponential-and-lie-group-structure.html), for the exponential examples.
- [The Duo-Complex Quadratic Family and Its Filled Julia Sets](the-duo-complex-quadratic-family-and-its-filled-julia-sets.html), for the quadratic iterates.