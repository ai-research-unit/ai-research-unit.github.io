# __The Two Halves and the Jordan Eigenspace Decomposition of the Four Products of the Reduced Biquaternion Algebra__

## Introduction

Each of the four general products of the reduced biquaternion algebra splits into a **symmetric** and an **antisymmetric** half,
$$
X\circ Y=\tfrac12\bigl(P(X,Y)+P(Y,X)\bigr),\qquad [X,Y]=\tfrac12\bigl(P(X,Y)-P(Y,X)\bigr),
$$
and each half is a product of its own: the symmetric half is the candidate for a Jordan algebra, the antisymmetric half the candidate for a Lie algebra. This article computes both halves of all four products — the plain bilinear $XY$, the tessarine bilinear $X_{\mathrm{ts}}Y$, the plain sesquilinear $XY^{*}$ and the tessarine sesquilinear $X_{\mathrm{ts}}Y^{*}$ — reads their images, kernels and the eigenspace decomposition of the associated multiplication operators, and checks the Jordan and Jacobi identities on each.

**The results.**
1. **Plain product.** $X\circ Y=XY$ and $[X,Y]=0$. The symmetric half is the multiplication of the algebra, commutative and associative; it satisfies the Jordan identity, so $(\mathbb{B}_{\mathrm{red}},\circ)$ is a Jordan algebra. The bracket is identically zero, so it is a Lie bracket too, the abelian one.
2. **Tessarine product.** $X\circ Y=\langle X,Y\rangle_{\mathrm{ts}}\cdot1$ with $\langle X,Y\rangle_{\mathrm{ts}}=X_tY_t+X_rY_r$: the symmetric half is a rank-one product whose image is the scalar line $\mathbb C\cdot1$. The operator $Y\mapsto X\circ Y$ has the matrix $\begin{pmatrix}X_t&X_r\\ 0&0\end{pmatrix}$ in the basis $1,\vec u_{\mathrm r}$, the eigenvalues $X_t$ and $0$, the eigenspace $\mathbb C\cdot1$ for $X_t$ ($X_r\neq0$) and the kernel $\mathbb C(-X_r+X_t\vec u_{\mathrm r})$. The Jordan identity fails. The bracket is $[X,Y]=(X_tY_r-X_rY_t)\vec u_{\mathrm r}$, a non-abelian Lie bracket of the complex $2$-space: $[1,\vec u_{\mathrm r}]=\vec u_{\mathrm r}$, the affine algebra, with abelian derived algebra $\mathbb C\vec u_{\mathrm r}$.
3. **Plain sesquilinear product.** $X\circ Y=\langle X,Y\rangle_*+\mathrm{Re}\bigl(X_t\bar Y_r+X_r\bar Y_t\bigr)\vec u_{\mathrm r}$, with real image $\mathbb R\cdot1\oplus\mathbb R\vec u_{\mathrm r}$ (real dimension $2$) and kernel a real $2$-plane for every $X\neq0$. The Jordan identity fails. The bracket $[X,Y]=\tfrac12(XY^{*}-YX^{*})$ is a real Lie bracket on the four-dimensional real space, values in $i\mathbb R\oplus i\mathbb R\vec u_{\mathrm r}$, a non-abelian two-step nilpotent real Lie algebra, its derived algebra the abelian plane $i\mathbb R\cdot1\oplus i\mathbb R\vec u_{\mathrm r}$.
4. **Tessarine sesquilinear product.** $X\circ Y=\langle X,Y\rangle_{\mathrm{ts}*}+i\,\mathrm{Im}\bigl(X_t\bar Y_r-X_r\bar Y_t\bigr)\vec u_{\mathrm r}$, image $\mathbb R\cdot1\oplus i\mathbb R\vec u_{\mathrm r}$ (real dimension $2$). The bracket is **not** a Lie bracket: the Jacobi sum of $1,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ is $-2i\cdot1$.
5. **The conclusion.** Among the four symmetric halves only the plain product is a Jordan algebra. Among the four brackets the plain one is abelian, the tessarine one is a non-abelian complex Lie algebra, the plain sesquilinear one is a non-abelian real Lie algebra, and the tessarine sesquilinear one is not a Lie bracket.

**The warning of this article.** The four products are read with their **slots**: the plain ones carry the identity in the first slot and the second, the tessarine ones the tessarine sign in the first slot, the sesquilinear ones the star in the second. A half is taken on the whole product, not on the product with one slot frozen; the brackets of the sesquilinear products are **not** $\mathbb C$-bilinear and are read as real brackets.

**The boundaries.** The four products with their tables and forms are *The Four Products, Their Forms and Their Algebraic Norms*; the involutions are *The Two Involutions and the Group of Involutions of the Reduced Biquaternions*; the multiplication operators and their spectra are *The Multiplication Operators of the Algebra of the Reduced Biquaternions*; the Jordan identity in general is *Introduction to the Algebra of the Reduced Biquaternions*.

**Notation.** $X=X_t+X_r\vec u_{\mathrm r}$, $Y=Y_t+Y_r\vec u_{\mathrm r}$ with $X_t,X_r,Y_t,Y_r\in\mathbb C$; $\vec u_{\mathrm r}^{2}=-1$, $i^{2}=-1$; $X_{\mathrm{ts}}=X_t-X_r\vec u_{\mathrm r}$; $X^{*}=\bar X_t+\bar X_r\vec u_{\mathrm r}$; $\langle\cdot,\cdot\rangle$, $\langle\cdot,\cdot\rangle_{\mathrm{ts}}$, $\langle\cdot,\cdot\rangle_{*}$, $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ are the four forms of the article on the products; $\mathbb C$-rank and real rank are written $\operatorname{rank}_{\mathbb C}$ and $\operatorname{rank}_{\mathbb R}$.

## The Two Halves of One Product

**Definition (the halves).** For a product $P:\mathbb{B}_{\mathrm{red}}\times\mathbb{B}_{\mathrm{red}}\to\mathbb{B}_{\mathrm{red}}$ (real bilinear in the plain and the tessarine products, sesquilinear in the other two, hence real bilinear in all four) the **symmetric half** and the **antisymmetric half** are
$$
X\circ Y=\tfrac12\bigl(P(X,Y)+P(Y,X)\bigr),\qquad [X,Y]=\tfrac12\bigl(P(X,Y)-P(Y,X)\bigr),
$$
so that $P(X,Y)=X\circ Y+[X,Y]$, $X\circ Y=Y\circ X$ and $[X,Y]=-[Y,X]$.

**Proposition (the splitting of each product).** For the four products:
$$
XY=\tfrac12(XY+YX)+\tfrac12(XY-YX),\quad X_{\mathrm{ts}}Y=\tfrac12(X_{\mathrm{ts}}Y+Y_{\mathrm{ts}}X)+\tfrac12(X_{\mathrm{ts}}Y-Y_{\mathrm{ts}}X),
$$
and the two displayed pairs for $XY^{*}$ and $X_{\mathrm{ts}}Y^{*}$. The splitting is a decomposition of the product as a real bilinear map, and it is the only one with a symmetric and an antisymmetric part.

*Proof.* Adding and subtracting the two equations of the definition gives $P(X,Y)=(X\circ Y)+[X,Y]$ and $P(Y,X)=(X\circ Y)-[X,Y]$; a real bilinear map is the sum of its symmetric and antisymmetric parts, and the parts are given by the formulas.

**Definition (the two algebras).** A **Jordan algebra** is a commutative real algebra in which
$$
(X^{2}\circ Y)\circ X=X^{2}\circ(Y\circ X),\qquad X^{2}=X\circ X .
$$
A **Lie algebra** is an antisymmetric real bilinear bracket satisfying the Jacobi identity
$$
[[X,Y],Z]+[[Y,Z],X]+[[Z,X],Y]=0 .
$$

**The method, the statement of it once.** Each of the four products is tabled coordinatewise in *The Four Products, Their Forms and Their Algebraic Norms*; the half is taken on the table, the two identities are checked on the general element (a polynomial in the eight real coordinates), and a single counterexample settles a failure. The counterexamples below are one-line evaluations in the basis $1,\vec u_{\mathrm r}$.

## The Plain Product

**Theorem (the symmetric half is the multiplication).** $X\circ Y=XY$ for all $X,Y$, and $(\mathbb{B}_{\mathrm{red}},\circ)$ is a commutative associative algebra with unit $1$: a Jordan algebra.

*Proof.* The multiplication of the algebra is commutative (the algebra is commutative), so $XY=YX$ and $X\circ Y=XY$. A commutative associative algebra satisfies the Jordan identity: $(X^{2}Y)X=X^{3}Y=X^{2}(YX)$, by associativity.

**Proposition (the bracket is zero).** $[X,Y]=0$ for all $X,Y$; the antisymmetric half is the abelian bracket, and it is a Lie bracket.

*Proof.* $XY-YX=0$ by commutativity; a zero bracket is antisymmetric and satisfies the Jacobi identity.

**Proposition (the multiplication operator of the symmetric half).** The operator $Y\mapsto X\circ Y$ is $L_X$; its matrix in the basis $1,\vec u_{\mathrm r}$ is $\begin{pmatrix}X_t&-X_r\\ X_r&X_t\end{pmatrix}$, its eigenvalues are $X_+$ and $X_-$, and its kernel is the annihilator of $X$: $\{0\}$ for $X_+X_-\neq0$, the other idempotent line for a zero divisor, the whole algebra at $0$.

*Proof.* $X(Y_t+Y_r\vec u_{\mathrm r})=(X_tY_t-X_rY_r)+(X_tY_r+X_rY_t)\vec u_{\mathrm r}$; the columns of the matrix are the images of $1$ and $\vec u_{\mathrm r}$. The eigenvalues are read in the idempotent frame $X\Pi_{\mathrm{id},\pm}=X_\pm\Pi_{\mathrm{id},\pm}$, and the kernel is computed there: $X_\pm Y_\pm=0$.

**Corollary (the eigenspace decomposition).** The idempotent frame $\Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}$ diagonalises every $L_X$ at once, with the eigenvalues $X_+$ and $X_-$; the common eigenbasis of all the symmetric halves of the plain product is the idempotent frame, and it is the only common eigenbasis up to scale.

*Proof.* The two idempotent lines are the two eigenspaces, and the frame is a basis; the eigenvalues are read there. A common eigenbasis must consist of two eigenvectors of $L_{X}$ for every $X$, in particular for $X=\Pi_{\mathrm{id},++}$, whose eigenspaces are its own line and the line $\Pi_{\mathrm{id},--}$; so the common eigenbasis is the idempotent frame.

## The Tessarine Product

**Theorem (the symmetric half is rank one).** For all $X,Y$,
$$
X\circ Y=\langle X,Y\rangle_{\mathrm{ts}}\cdot1=\bigl(X_tY_t+X_rY_r\bigr)\cdot1 .
$$
The image of the symmetric half is the scalar line $\mathbb C\cdot1$ and its kernel is the set of pairs $X,Y$ with $\langle X,Y\rangle_{\mathrm{ts}}=0$.

*Proof.* $X_{\mathrm{ts}}Y=(X_t-X_r\vec u_{\mathrm r})(Y_t+Y_r\vec u_{\mathrm r})=(X_tY_t+X_rY_r)+(X_tY_r-X_rY_t)\vec u_{\mathrm r}$; swapping $X$ and $Y$ and adding gives the scalar part twice and cancels the axis part: $X_{\mathrm{ts}}Y+Y_{\mathrm{ts}}X=2(X_tY_t+X_rY_r)$. Half of that is the display.

**Proposition (the operator and its eigenspaces).** The operator $T_X:Y\mapsto X\circ Y$ has the matrix $\begin{pmatrix}X_t&X_r\\ 0&0\end{pmatrix}$ in the basis $1,\vec u_{\mathrm r}$. Its rank is $1$ for $X\neq0$, its spectrum is $\{X_t,0\}$, and:
$$
X_r\neq0:\ \text{eigenvector }1\ (X_t),\ \ker T_X=\mathbb C\bigl(-X_r+X_t\vec u_{\mathrm r}\bigr);\qquad
X_r=0:\ \text{diagonal } \operatorname{diag}(X_t,0).
$$

*Proof.* $T_X(Y_t+Y_r\vec u_{\mathrm r})=(X_tY_t+X_rY_r)\cdot1$: the matrix has the first row $(X_t,X_r)$ and the second row zero. The image is $\mathbb C\cdot1$ (rank $1$ if $X\neq0$), the eigenvalues of a triangular matrix are its diagonal entries $X_t$ and $0$, and the kernel is the line $X_tY_t+X_rY_r=0$.

**Theorem (the Jordan identity fails).** For the symmetric half of the tessarine product,
$$
(X^{2}\circ Y)\circ X=\langle X,X\rangle_{\mathrm{ts}}Y_tX_t\cdot1,\qquad X^{2}\circ(Y\circ X)=\langle X,X\rangle_{\mathrm{ts}}\langle Y,X\rangle_{\mathrm{ts}}\cdot1,
$$
so the difference of the two sides is $-\langle X,X\rangle_{\mathrm{ts}}Y_rX_r\cdot1$. It does not vanish in general: for $X=1+i\vec u_{\mathrm r}$ and $Y=\vec u_{\mathrm r}$ the difference is $-2i\cdot1$.

*Proof.* $(X\circ Y)\circ Z=\langle\langle X,Y\rangle_{\mathrm{ts}}1,Z\rangle_{\mathrm{ts}}\cdot1=\langle X,Y\rangle_{\mathrm{ts}}Z_t\cdot1$. With $X^{2}=X\circ X=\langle X,X\rangle_{\mathrm{ts}}\cdot1$ applied at $Z=Y$, the left side is $\langle X,X\rangle_{\mathrm{ts}}Y_t\cdot1\circ X=\langle X,X\rangle_{\mathrm{ts}}Y_tX_t\cdot1$; applied at $Z=Y\circ X=\langle Y,X\rangle_{\mathrm{ts}}\cdot1$, the right side is $\langle X,X\rangle_{\mathrm{ts}}\langle Y,X\rangle_{\mathrm{ts}}\cdot1$. Subtracting and using $\langle Y,X\rangle_{\mathrm{ts}}=X_tY_t+X_rY_r$ gives $-\langle X,X\rangle_{\mathrm{ts}}X_rY_r\cdot1$, and the evaluation is $X=1+i\vec u_{\mathrm r}$, $Y=\vec u_{\mathrm r}$: $\langle X,X\rangle_{\mathrm{ts}}=2$, $X_r=i$, $Y_r=1$.

**Theorem (the bracket is the affine Lie bracket).** $[X,Y]=(X_tY_r-X_rY_t)\vec u_{\mathrm r}$; it is a $\mathbb C$-bilinear antisymmetric bracket with $[1,\vec u_{\mathrm r}]=\vec u_{\mathrm r}$, it satisfies the Jacobi identity, and its derived algebra is the line $\mathbb C\vec u_{\mathrm r}$, abelian.

*Proof.* $X_{\mathrm{ts}}Y-Y_{\mathrm{ts}}X$ has zero scalar part and axis part $2(X_tY_r-X_rY_t)$; half of that is the display. Antisymmetry is the antisymmetry of the determinant $X_tY_r-X_rY_t$. For the Jacobi identity, $[X,Y]=c(X,Y)\vec u_{\mathrm r}$ with $c$ the determinant, so $[[X,Y],Z]=c(X,Y)[\vec u_{\mathrm r},Z]=c(X,Y)(0\cdot Z_r-1\cdot Z_t)\vec u_{\mathrm r}=-c(X,Y)Z_t\vec u_{\mathrm r}$; the cyclic sum is $-u\bigl(c(X,Y)Z_t+c(Y,Z)X_t+c(Z,X)Y_t\bigr)$, and the bracket of the three determinants is
$$
X_tY_rZ_t-X_rY_tZ_t+X_tY_tZ_r-X_tY_rZ_t+Z_tX_rY_t-X_tY_tZ_r=0 .
$$
The derived algebra is spanned by the values, which are multiples of $\vec u_{\mathrm r}$, and $[\vec u_{\mathrm r},\vec u_{\mathrm r}]=0$; in the basis $1,\vec u_{\mathrm r}$ the bracket is $[1,\vec u_{\mathrm r}]=\vec u_{\mathrm r}$, the affine algebra of the line.

## The Plain Sesquilinear Product

**Theorem (the two halves).** For $X,Y$ in the reduced algebra,
$$
X\circ Y=\mathrm{Re}\bigl(X_t\bar Y_t-X_r\bar Y_r\bigr)\cdot1+\mathrm{Re}\bigl(X_t\bar Y_r+X_r\bar Y_t\bigr)\vec u_{\mathrm r},\qquad
[X,Y]=i\,\mathrm{Im}\bigl(X_t\bar Y_t-X_r\bar Y_r\bigr)\cdot1+i\,\mathrm{Im}\bigl(X_t\bar Y_r+X_r\bar Y_t\bigr)\vec u_{\mathrm r}.
$$
The image of the symmetric half is the real plane $\mathbb R\cdot1\oplus\mathbb R\vec u_{\mathrm r}$, and the image of the bracket is the real plane $i\mathbb R\cdot1\oplus i\mathbb R\vec u_{\mathrm r}$.

*Proof.* $XY^{*}=(X_t+X_r\vec u_{\mathrm r})(\bar Y_t+\bar Y_r\vec u_{\mathrm r})=(X_t\bar Y_t-X_r\bar Y_r)+(X_t\bar Y_r+X_r\bar Y_t)\vec u_{\mathrm r}$. Swapping $X$ and $Y$ conjugates the two coefficients: $YX^{*}=\overline{X_t\bar Y_t-X_r\bar Y_r}\cdot$ with the two coefficients conjugate, since $Y_t\bar X_t=\overline{X_t\bar Y_t}$ and $Y_r\bar X_r=\overline{X_r\bar Y_r}$ and $Y_t\bar X_r+Y_r\bar X_t=\overline{X_t\bar Y_r+X_r\bar Y_t}$. Adding and halving leaves the real parts, subtracting and halving leaves $i$ times the imaginary parts.

**Proposition (rank and kernel).** For $X\neq0$ the operator $Y\mapsto X\circ Y$ is real linear of real rank $2$ with image $\mathbb R\cdot1\oplus\mathbb R\vec u_{\mathrm r}$ and a kernel of real dimension $2$; the bracket $Y\mapsto[X,Y]$ has the same rank and kernel.

*Proof.* The image is contained in the displayed real plane, and it is all of it: taking $Y=1$ and $Y=i$ gives $\mathrm{Re}X_t\cdot1+\mathrm{Re}X_r\vec u_{\mathrm r}$ and $\mathrm{Im}X_t\cdot1+\mathrm{Im}X_r\vec u_{\mathrm r}$, which are independent when $X\neq0$. The kernel is the intersection of the kernels of the two real linear forms $Y\mapsto\mathrm{Re}\langle X,Y\rangle_*$ and $Y\mapsto\mathrm{Re}(X_t\bar Y_r+X_r\bar Y_t)$, which are independent forms on the real four-space; so $\dim_{\mathbb R}\ker=2$. The bracket is the same computation with the two forms $\mathrm{Im}$ in place of $\mathrm{Re}$.

**Theorem (the Jordan identity fails).** With $X=1+i\vec u_{\mathrm r}$ and $Y=\vec u_{\mathrm r}$ the two sides of the Jordan identity differ; equivalently, the symmetric half is not a Jordan product.

*Proof.* $X\circ X=\mathrm{Re}(1+1)\cdot1+\mathrm{Re}(0)\vec u_{\mathrm r}=2\cdot1$; $X\circ Y=\mathrm{Re}(0)\cdot1+\mathrm{Re}(1\cdot1+i\cdot0)\vec u_{\mathrm r}=\vec u_{\mathrm r}$; then $(X\circ X)\circ Y=2\cdot1\circ\vec u_{\mathrm r}=2\mathrm{Re}(0)\cdot1+2\mathrm{Re}(1)\vec u_{\mathrm r}=2\vec u_{\mathrm r}$, while $X\circ(Y\circ X)=X\circ\vec u_{\mathrm r}=\vec u_{\mathrm r}$. The two differ.

**Theorem (the bracket is a real Lie bracket).** The bracket $[X,Y]=\tfrac12(XY^{*}-YX^{*})$ is a real-bilinear antisymmetric bracket on the real four-space $\mathbb{B}_{\mathrm{red}}$ and it satisfies the Jacobi identity. It is not $\mathbb C$-bilinear: $[\lambda X,Y]=\bar\lambda[X,Y]$ for $\lambda\in\mathbb C$.

*Proof.* Antisymmetry is the definition, and real bilinearity is the real bilinearity of the sesquilinear product read over $\mathbb R$. Write $\alpha(X,Y)=\mathrm{Im}(X_t\bar Y_t-X_r\bar Y_r)$ and $\beta(X,Y)=\mathrm{Im}(X_t\bar Y_r+X_r\bar Y_t)$, both real; the theorem above gives $[X,Y]=i\alpha\cdot1+i\beta\vec u_{\mathrm r}$. For such an element $A=i\alpha+i\beta\vec u_{\mathrm r}$ and for $Z=z_1+iz_2+z_3\vec u_{\mathrm r}+iz_4\vec u_{\mathrm r}$ one computes
$$
[A,Z]=i(\alpha z_1-\beta z_3)\cdot1+i(\alpha z_3+\beta z_1)\vec u_{\mathrm r},
$$
because $A_t\bar Z_t-A_r\bar Z_r=i\alpha\bar Z_t-i\beta\bar Z_r$ has imaginary part $\alpha z_1-\beta z_3$, and $A_t\bar Z_r+A_r\bar Z_t=i\alpha\bar Z_r+i\beta\bar Z_t$ has imaginary part $\alpha z_3+\beta z_1$. Hence the Jacobi sum of $X,Y,Z$ equals
$$
i\bigl(\alpha(X,Y)z_1-\beta(X,Y)z_3+\alpha(Y,Z)x_1-\beta(Y,Z)x_3+\alpha(Z,X)y_1-\beta(Z,X)y_3\bigr)\cdot1+i\bigl(\alpha(X,Y)z_3+\beta(X,Y)z_1+\cdots\bigr)\vec u_{\mathrm r},
$$
whose two coefficients are real trilinear forms of $X,Y,Z$. By trilinearity it is enough to check them on the four basis vectors $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$: the bracket table there is $[1,i]=-i\cdot1$, $[1,i\vec u_{\mathrm r}]=-i\vec u_{\mathrm r}$, $[i,\vec u_{\mathrm r}]=i\vec u_{\mathrm r}$, $[\vec u_{\mathrm r},i\vec u_{\mathrm r}]=i\cdot1$ and $[1,\vec u_{\mathrm r}]=[i,i\vec u_{\mathrm r}]=0$, and both coefficients vanish on all triples. A trilinear form vanishing on all basis triples is zero.

**Proposition (the derived algebra).** The image of the bracket is the plane $\mathfrak g'=i\mathbb R\cdot1\oplus i\mathbb R\vec u_{\mathrm r}$, of real dimension $2$, and the bracket vanishes on it: $\mathfrak g''=[\mathfrak g',\mathfrak g']=0$. The bracket is therefore two-step nilpotent, and solvable.

*Proof.* The image is the span of the values $i\alpha\cdot1+i\beta\vec u_{\mathrm r}$ with $\alpha,\beta$ real; both signs occur in both coefficients, since $\alpha(1,i)=-1$ and $\alpha(\vec u_{\mathrm r},i\vec u_{\mathrm r})=1$, while $\beta(1,i\vec u_{\mathrm r})=-1$ and $\beta(i,\vec u_{\mathrm r})=1$. For two elements $A=i\alpha+i\beta\vec u_{\mathrm r}$, $Z=i\gamma+i\delta\vec u_{\mathrm r}$ of the plane, $A_t=i\alpha$, $A_r=i\beta$, $Z_t=i\gamma$, $Z_r=i\delta$, and the two imaginary parts are $\mathrm{Im}(\alpha\gamma-\beta\delta)=0$ and $\mathrm{Im}(\alpha\delta+\beta\gamma)=0$; so $[A,Z]=0$.

## The Tessarine Sesquilinear Product
## The Tessarine Sesquilinear Product

**Theorem (the two halves).** For $X,Y$ in the reduced algebra,
$$
X\circ Y=\mathrm{Re}\bigl(X_t\bar Y_t+X_r\bar Y_r\bigr)\cdot1+i\,\mathrm{Im}\bigl(X_t\bar Y_r-X_r\bar Y_t\bigr)\vec u_{\mathrm r},\qquad
[X,Y]=i\,\mathrm{Im}\bigl(X_t\bar Y_t+X_r\bar Y_r\bigr)\cdot1+\mathrm{Re}\bigl(X_t\bar Y_r-X_r\bar Y_t\bigr)\vec u_{\mathrm r}.
$$
The image of the symmetric half is the real plane $\mathbb R\cdot1\oplus i\mathbb R\vec u_{\mathrm r}$; the image of the bracket is the real plane $i\mathbb R\cdot1\oplus\mathbb R\vec u_{\mathrm r}$.

*Proof.* $X_{\mathrm{ts}}Y^{*}=(X_t-X_r\vec u_{\mathrm r})(\bar Y_t+\bar Y_r\vec u_{\mathrm r})=(X_t\bar Y_t+X_r\bar Y_r)+(X_t\bar Y_r-X_r\bar Y_t)\vec u_{\mathrm r}$. Swapping the two slots, $Y_{\mathrm{ts}}X^{*}=(Y_t\bar X_t+Y_r\bar X_r)+(Y_t\bar X_r-Y_r\bar X_t)\vec u_{\mathrm r}$; the scalar part is the conjugate of $X_t\bar Y_t+X_r\bar Y_r$, and the axis part is the negative conjugate of $X_t\bar Y_r-X_r\bar Y_t$: indeed $\overline{T}= \bar X_tY_r-\bar X_rY_t=-(Y_t\bar X_r-Y_r\bar X_t)=-T'$. Adding and halving gives the real part in the scalar slot and $i$ times the imaginary part in the axis slot; subtracting and halving gives the other pair.

**Proposition (rank and kernel of the symmetric half).** For $X\neq0$ the operator $Y\mapsto X\circ Y$ is real linear of real rank $2$, image $\mathbb R\cdot1\oplus i\mathbb R\vec u_{\mathrm r}$, kernel of real dimension $2$.

*Proof.* Same computation as in the plain case, with the two real forms $\mathrm{Re}\langle X,Y\rangle_{\mathrm{ts}*}$ and $\mathrm{Im}(X_t\bar Y_r-X_r\bar Y_t)$ in place of the two forms of the plain case; $Y=1$ and $Y=i$ evaluate to $\mathrm{Re}X_t\cdot1-i\mathrm{Im}X_r\vec u_{\mathrm r}$ and $-\mathrm{Im}X_t\cdot1-i\mathrm{Re}X_r\vec u_{\mathrm r}$, independent when $X\neq0$.

**Theorem (the bracket is not a Lie bracket).** With $X=1$, $Y=\vec u_{\mathrm r}$ and $Z=i\vec u_{\mathrm r}$ the Jacobi sum is
$$
[[X,Y],Z]+[[Y,Z],X]+[[Z,X],Y]=2i\cdot1\neq0 .
$$

*Proof.* Direct evaluation from the formula of the theorem. $[1,\vec u_{\mathrm r}]$: $\langle1,\vec u_{\mathrm r}\rangle_{\mathrm{ts}*}=0$ and $\mathrm{Re}(1\cdot1-0)=1$, so $[1,\vec u_{\mathrm r}]=\vec u_{\mathrm r}$. $[\vec u_{\mathrm r},i\vec u_{\mathrm r}]$: $\langle\vec u_{\mathrm r},i\vec u_{\mathrm r}\rangle_{\mathrm{ts}*}=\overline{i}=-i$ has imaginary part $-1$, and $\mathrm{Re}(0-1\cdot0)=0$, so $[\vec u_{\mathrm r},i\vec u_{\mathrm r}]=-i\cdot1$. $[i\vec u_{\mathrm r},1]$: $\langle i\vec u_{\mathrm r},1\rangle_{\mathrm{ts}*}=0$ and $\mathrm{Re}(0\cdot0-i\cdot1)=\mathrm{Re}(-i)=0$, so $[i\vec u_{\mathrm r},1]=0$. Then $[[X,Y],Z]=[\vec u_{\mathrm r},i\vec u_{\mathrm r}]=-i\cdot1$, $[[Y,Z],X]=[-i\cdot1,1]$ with scalar slot $i\,\mathrm{Im}(-i)=-i$ and axis slot $\mathrm{Re}(0-0)=0$, so $[[Y,Z],X]=-i\cdot1$, and $[[Z,X],Y]=[0,Y]=0$. The sum is $-2i\cdot1\neq0$.

## Summary

| product | symmetric half | image | Jordan | bracket | Lie |
|---|---|---|---|---|---|
| $XY$ | $XY$ | the algebra | yes (associative) | $0$ | abelian yes |
| $X_{\mathrm{ts}}Y$ | $\langle X,Y\rangle_{\mathrm{ts}}\cdot1$ | $\mathbb C\cdot1$ | no | $(X_tY_r-X_rY_t)\vec u_{\mathrm r}$ | yes, affine $\mathbb C$-Lie |
| $XY^{*}$ | $\mathrm{Re}\langle X,Y\rangle_*\cdot1+\mathrm{Re}(X_t\bar Y_r+X_r\bar Y_t)\vec u_{\mathrm r}$ | $\mathbb R\oplus\mathbb R\vec u_{\mathrm r}$ | no | $i\mathrm{Im}\langle X,Y\rangle_*\cdot1+i\mathrm{Im}(X_t\bar Y_r+X_r\bar Y_t)\vec u_{\mathrm r}$ | yes, real, derived $\mathbb R(i\vec u_{\mathrm r})$ |
| $X_{\mathrm{ts}}Y^{*}$ | $\mathrm{Re}\langle X,Y\rangle_{\mathrm{ts}*}\cdot1+i\mathrm{Im}(X_t\bar Y_r-X_r\bar Y_t)\vec u_{\mathrm r}$ | $\mathbb R\oplus i\mathbb R\vec u_{\mathrm r}$ | no | $i\mathrm{Im}\langle X,Y\rangle_{\mathrm{ts}*}\cdot1+\mathrm{Re}(X_t\bar Y_r-X_r\bar Y_t)\vec u_{\mathrm r}$ | no (Jacobi sum $2i\cdot1$) |

| operator | rank | spectrum | kernel |
|---|---|---|---|
| $Y\mapsto XY$ | $2$ | $X_+$, $X_-$ | $\{0\}$ or an idempotent line or all |
| $Y\mapsto\langle X,Y\rangle_{\mathrm{ts}}1$ | $1$ | $X_t,0$ | $\mathbb C(-X_r+X_t\vec u_{\mathrm r})$, $\mathbb C\vec u_{\mathrm r}$, all |
| $Y\mapsto X\circ_{\text{sesq}}Y$ | $2$ real | real $2$-plane | real $2$-plane |
| $Y\mapsto[X,Y]_{\text{sesq}}$ | $2$ real | real $2$-plane | real $2$-plane |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $X\circ Y$, $[X,Y]$ | the symmetric and the antisymmetric halves | this article |
| $X_{\mathrm{ts}}$, $X^{*}$ | the tessarine sign and the star | *The Two Involutions and the Group of Involutions of the Reduced Biquaternions* |
| $\langle X,Y\rangle$, $\langle X,Y\rangle_{\mathrm{ts}}$, $\langle X,Y\rangle_*$, $\langle X,Y\rangle_{\mathrm{ts}*}$ | the four forms | *The Four Products, Their Forms and Their Algebraic Norms* |
| $X_\pm$ | the idempotent coordinates of $X$ | *Reduced Biquaternion Space* |
| $\mathbb B_{\mathrm{red}}$ | the reduced biquaternion algebra | *Reduced Biquaternion Space* |

## Further Reading

- Richard D. Schafer, *An Introduction to Nonassociative Algebras* (Dover, 1994), for the Jordan identity and the Jordan algebras of a commutative algebra.
- Nathan Jacobson, *Lie Algebras* (Dover, 1979), for the Jacobi identity, the derived series and the affine algebra of the line.
- [The Four Products, Their Forms and Their Algebraic Norms](the-four-products-their-forms-and-their-algebraic-norms.html), for the four tables and the four forms used here.
- [The Two Involutions and the Group of Involutions of the Reduced Biquaternions](the-two-involutions-and-the-group-of-involutions.html), for the tessarine sign and the star.
- [The Multiplication Operators of the Algebra of the Reduced Biquaternions](the-multiplication-operators-of-the-algebra-of-the-reduced-biquaternions.html), for $L_X$, its spectrum and its kernel.
- [The Peirce Decomposition of the Reduced Biquaternion Algebra](the-peirce-decomposition-of-the-reduced-biquaternion-algebra.html), for the eigenspace decomposition in the idempotent frame.
