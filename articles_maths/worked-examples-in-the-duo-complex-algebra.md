# __Worked Examples in the Duo-Complex Algebra__

## Introduction

This article collects computations in the duo-complex algebra $\mathcal{D}$ with generic element $Q=Q_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}$ and product
$$
Q_1Q_2=Q_{1\mathrm{id}}Q_{2\mathrm{id}}\,\Pi_{\mathrm{id}}
+Q_{1\mathrm{nil}}Q_{2\mathrm{id}}\,\Pi_{\mathrm{nil}}.
$$
Each example is a direct application of the formulas of the preceding articles.

## Products and Powers

**Example 1 (a product).** Let
$$
Q_1=\Pi_{\mathrm{id}}+2\Pi_{\mathrm{nil}},\qquad Q_2=3\Pi_{\mathrm{id}}-5\Pi_{\mathrm{nil}}.
$$
Then $Q_{1\mathrm{id}}=1$, $Q_{1\mathrm{nil}}=2$, $Q_{2\mathrm{id}}=3$, and
$$
Q_1Q_2=(1\cdot3)\Pi_{\mathrm{id}}+(2\cdot3)\Pi_{\mathrm{nil}}
=3\Pi_{\mathrm{id}}+6\Pi_{\mathrm{nil}}.
$$
The coefficient $-5$ of $Q_2$ does not enter. In the reverse order,
$$
Q_2Q_1=(3\cdot1)\Pi_{\mathrm{id}}+(-5\cdot1)\Pi_{\mathrm{nil}}
=3\Pi_{\mathrm{id}}-5\Pi_{\mathrm{nil}},
$$
so $Q_1Q_2-Q_2Q_1=11\Pi_{\mathrm{nil}}$.

**Example 2 (a power).** For $Q=2\Pi_{\mathrm{id}}+3\Pi_{\mathrm{nil}}$,
$$
Q^{2}=2Q=4\Pi_{\mathrm{id}}+6\Pi_{\mathrm{nil}},\qquad
Q^{3}=2^{2}Q=8\Pi_{\mathrm{id}}+12\Pi_{\mathrm{nil}},\qquad
Q^{n}=2^{n-1}Q.
$$

**Example 3 (a nilpotent).** For $Q=7\Pi_{\mathrm{nil}}$,
$$
Q^{2}=0,\qquad Q^{n}=0\quad(n\ge2).
$$
The element is nonzero and nilpotent.

## Equations of Elementary Type

**Example 4 (solving a linear equation).** Solve $XQ=R$ for $X$, with $Q=2\Pi_{\mathrm{id}}+3\Pi_{\mathrm{nil}}$ and $R=\Pi_{\mathrm{id}}-\Pi_{\mathrm{nil}}$. The equation $XQ=Q_{\mathrm{id}}X$ gives
$$
2X=R,\qquad X=\tfrac12 R=\tfrac12\Pi_{\mathrm{id}}-\tfrac12\Pi_{\mathrm{nil}}.
$$
The equation $QX=R$ requires $Q_{\mathrm{id}}=2\neq0$ and gives
$$
X=\frac{R}{Q_{\mathrm{id}}}=\tfrac12 R,
$$
the same answer because here $Q_{\mathrm{id}}=2$; in general $XQ$ and $QX$ differ by the coefficient used.

**Example 5 (a square root).** Find $X$ with $X^{2}=3\Pi_{\mathrm{id}}+4\Pi_{\mathrm{nil}}$. Since $R_{\mathrm{id}}=3\neq0$, there are two solutions:
$$
X_{\mathrm{id}}=\pm\sqrt3,\qquad
X_{\mathrm{nil}}=\frac{4}{X_{\mathrm{id}}}=\pm\frac{4}{\sqrt3}.
$$
Thus $X=\sqrt3\,\Pi_{\mathrm{id}}+\frac{4}{\sqrt3}\Pi_{\mathrm{nil}}$ and its negative are the two roots.

**Example 6 (no square root).** The element $R=5\Pi_{\mathrm{nil}}$ has $R_{\mathrm{id}}=0$ and $R_{\mathrm{nil}}=5\neq0$; by the square-root theorem it has no square root in $\mathcal{D}$.

**Example 7 (idempotents).** The elements $E=0$, $E=\Pi_{\mathrm{id}}$, $E=\Pi_{\mathrm{id}}+\Pi_{\mathrm{nil}}$ and $E=\Pi_{\mathrm{id}}-2\Pi_{\mathrm{nil}}$ are idempotents. Indeed, for $E=\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}}$,
$$
E^{2}=\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}}=E.
$$
The products among nonzero idempotents are not zero:
$$
(\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}})(\Pi_{\mathrm{id}}+\mu\Pi_{\mathrm{nil}})
=\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}}.
$$

## Matrices and Operators

**Example 8 (the matrix model).** For $Q=2\Pi_{\mathrm{id}}+3\Pi_{\mathrm{nil}}$ the matrix model gives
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
which is the matrix of $3\Pi_{\mathrm{id}}+6\Pi_{\mathrm{nil}}$ from Example 1.

**Example 9 (the kernel and the image).** For $Q=2\Pi_{\mathrm{id}}+3\Pi_{\mathrm{nil}}$, the left multiplication $L_Q$ has matrix $\begin{pmatrix}2&0\\3&0\end{pmatrix}$. Its kernel is $\mathbb{C}\Pi_{\mathrm{nil}}$ (second column zero) and its image is $\mathbb{C}Q=\operatorname{span}\{2\Pi_{\mathrm{id}}+3\Pi_{\mathrm{nil}}\}$. The right multiplication is $R_Q=2I_2$, with kernel $0$ and image $\mathcal{D}$.

## The Unitisation and the Exponential

**Example 10 (an exponential).** In $T_2(\mathbb{C})$ take
$$
X=\begin{pmatrix}1&0\\2&0\end{pmatrix}.
$$
Then
$$
\exp X=\begin{pmatrix}e&0\\ 2(e-1)&1\end{pmatrix},
\qquad
\varphi(1,0)=\frac{e-1}{1}=e-1.
$$
In the algebra basis this is $(e-1)\Pi_{\mathrm{id}}+2(e-1)\Pi_{\mathrm{nil}}+1$.

**Example 11 (the exponential of a nilpotent).** For $Q=4\Pi_{\mathrm{nil}}$,
$$
\exp Q=1+Q=1+4\Pi_{\mathrm{nil}}
=\begin{pmatrix}1&0\\4&1\end{pmatrix}.
$$

**Example 12 (the inverse of a unit).** For $U=\begin{pmatrix}2&0\\3&5\end{pmatrix}$ in $T_2(\mathbb{C})$,
$$
U^{-1}=\begin{pmatrix}\tfrac12&0\\[4pt]-\tfrac{3}{2\cdot5}&\tfrac15\end{pmatrix}
=\begin{pmatrix}\tfrac12&0\\[4pt]-\tfrac{3}{10}&\tfrac15\end{pmatrix}.
$$

## Derivations and Automorphisms

**Example 13 (a derivation).** Let $\delta$ be the derivation with $\delta(\Pi_{\mathrm{id}})=2\Pi_{\mathrm{nil}}$ and $\delta(\Pi_{\mathrm{nil}})=-3\Pi_{\mathrm{nil}}$, namely $\delta=\operatorname{ad}_{R}$ with $R=3\Pi_{\mathrm{id}}+2\Pi_{\mathrm{nil}}$. For $Q=Q_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}$,
$$
\delta(Q)=(2Q_{\mathrm{id}}-3Q_{\mathrm{nil}})\Pi_{\mathrm{nil}}.
$$

**Example 14 (an automorphism).** The automorphism $\phi_{2,3}$ sends $\Pi_{\mathrm{id}}\mapsto\Pi_{\mathrm{id}}+2\Pi_{\mathrm{nil}}$ and $\Pi_{\mathrm{nil}}\mapsto3\Pi_{\mathrm{nil}}$. For $Q=\Pi_{\mathrm{id}}+5\Pi_{\mathrm{nil}}$,
$$
\phi_{2,3}(Q)=\Pi_{\mathrm{id}}+(2+15)\Pi_{\mathrm{nil}}=\Pi_{\mathrm{id}}+17\Pi_{\mathrm{nil}}.
$$
Its inverse is $\phi_{2,3}^{-1}=\phi_{-2/3,1/3}$, since
$$
\phi_{2,3}\circ\phi_{-2/3,1/3}
=\phi_{2+(-2/3)\cdot3,\ 3\cdot(1/3)}=\phi_{0,1}.
$$

## Quadratic Iterates

**Example 15 (two iterates).** Let $C=\Pi_{\mathrm{id}}+\Pi_{\mathrm{nil}}$ and $Q=2\Pi_{\mathrm{id}}+\Pi_{\mathrm{nil}}$. Then
$$
F_C(Q)=Q^{2}+C=(4\Pi_{\mathrm{id}}+2\Pi_{\mathrm{nil}})+(\Pi_{\mathrm{id}}+\Pi_{\mathrm{nil}})
=5\Pi_{\mathrm{id}}+3\Pi_{\mathrm{nil}}.
$$
Applying $F_C$ again gives
$$
F_C^{2}(Q)=F_C(5\Pi_{\mathrm{id}}+3\Pi_{\mathrm{nil}})
=(25\Pi_{\mathrm{id}}+15\Pi_{\mathrm{nil}})+(\Pi_{\mathrm{id}}+\Pi_{\mathrm{nil}})
=26\Pi_{\mathrm{id}}+16\Pi_{\mathrm{nil}}.
$$

## Summary

The worked examples exercise the product formula, the powers $Q^n=Q_{\mathrm{id}}^{n-1}Q$, the nilpotents of square zero, the square-root criterion, the matrix model, the left and right multiplications, the exponential in the unitisation, the inner derivations, the automorphism group and the quadratic map. In each case the computation is a single application of the coordinate formulas
$$
Q_1Q_2=Q_{1\mathrm{id}}Q_{2\mathrm{id}}\Pi_{\mathrm{id}}+Q_{1\mathrm{nil}}Q_{2\mathrm{id}}\Pi_{\mathrm{nil}},
\qquad
Q^{n}=Q_{\mathrm{id}}^{\,n-1}Q.
$$

## Further Reading

- [Duo-Complex Numbers](duo-complex-numbers.html), the entry article.
- [The Element and the Multiplication of the Duo-Complex Algebra](the-element-and-the-multiplication-of-the-duo-complex-algebra.html), for the product and the powers.
- [The Idempotents, the Nilpotents and the Zero Divisors of the Duo-Complex Algebra](the-idempotents-the-nilpotents-and-the-zero-divisors-of-the-duo-complex-algebra.html), for the square-root criterion.
- [The Unitisation and the Matrix Model of the Duo-Complex Algebra](the-unitisation-and-the-matrix-model-of-the-duo-complex-algebra.html), for the matrix computations.
- [The Exponential and Lie Group Structure of the Duo-Complex Algebra](duo-complex-exponential-and-lie-group-structure.html), for the exponential examples.
- [The Duo-Complex Quadratic Family and Its Filled Julia Sets](the-duo-complex-quadratic-family-and-its-filled-julia-sets.html), for the quadratic iterates.