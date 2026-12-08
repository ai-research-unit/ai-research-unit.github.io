# __Two Bases of $\mathfrak{su}(4)$: The Physics Fifteen and the Maths Fifteen, and the Change of Basis in Both Directions__

## Introduction

**The question this note answers.** [Construction of the AXF Matrices of the Fifteen Generators](../../articles_physics/construction-of-the-axf-matrices-of-the-fifteen-generators.html) prints fifteen four-row arrays for $\mathfrak{su}(4)$. [The Anti-Hermitian Derivations of $M_4(\mathbb{C})$ as $\mathfrak{su}(4)$](../../articles_maths/the-anti-hermitian-derivations-of-m4c-as-su4.html) prints fifteen four-row arrays for the same algebra. **They share no array.** This note prints both lists and gives, for each of the thirty, the explicit sum of the other list that produces it.

**The answer in one line.** The two lists are two bases of one fifteen-dimensional space, and no array of one appears in the other:
$$
\operatorname{span}_{\mathbb{R}}\{\text{physics fifteen}\}=\operatorname{span}_{\mathbb{R}}\{\text{maths fifteen}\}=\mathfrak{su}(4),\qquad 15+15-15=15 .
$$
The union of the two lists has rank fifteen, each list is independent, and **the number of arrays common to the two lists is zero**. A basis is a choice, and these are two different choices of it.

**Why the choices differ, in one paragraph.** Both lists split the same way, six real arrays and nine imaginary ones, and the two real sixes span the same six-dimensional space while the two imaginary nines span the same nine-dimensional space. **The difference is inside each summand.** The maths list takes the real six as $\ell_a,r_a$, left and right multiplication by the vector units, which is the $\mathfrak{so}(4)=\mathfrak{su}(2)\oplus\mathfrak{su}(2)$ basis of that space; the physics list takes the real six as the coordinate planes $A_{jk}$, which separates the three leptoquark planes from the three colour planes. The maths list takes the imaginary nine as $iN_{jk}$, the products in the operator frame; the physics list takes them as the six off-diagonal planes $iS_{jk}$ plus the three diagonals $iD,d_2,d_3$, which is the physics partition of the nine. §*Why the Two Bases Differ* gives the numbers.

**What is not claimed.** That one list is better than the other. The maths list is the algebra's own basis, the images of the sixteen words. The physics list is the sector basis, and its three families carry the names leptoquark, colour and $B-L$. **Each is the right basis for the article that uses it.**

**Where the two lists come from, word by word.** [Building the Two Bases from the Axis-Free Left and Right Matrices](structure-SU4-basis-construction.html) writes each of the thirty arrays as an explicit expression in the eight axis-free arrays $L_{\mathrm{axf}}(e_\mu),R_{\mathrm{axf}}(e_\mu)$ of *Matrix Representations and Conventions*. **The two constructions share two steps, the deletion of the word $W_{tt}$ that carries the trace and the factor $i$ on the nine symmetric words, and differ by one: the maths base keeps the remaining words whole and the physics base resolves each of the six unordered index pairs into its half-sum and half-difference.** This note starts where that one stops, and prints the arrays.

## The Two Lists, Named Once

**The physics fifteen.** With $A_{jk}=E_{jk}-E_{kj}$, $iS_{jk}=i(E_{jk}+E_{kj})$, $E_{jk}$ the matrix unit of $\mathbb{C}^{4}$ in the order $(t,x,y,z)$, and $\{a,b,c\}=\{x,y,z\}$ cyclic.

| group | arrays | what they are |
| --- | --- | --- |
| $1$ | $A_{tx},A_{ty},A_{tz}$ | the three real leptoquark planes |
| $2$ | $A_{xy},A_{yz},A_{zx}$ | the three real colour planes |
| $3$ | $iS_{xy},iS_{yz},iS_{zx}$ | the three imaginary colour planes |
| $4$ | $iS_{tx},iS_{ty},iS_{tz}$ | the three imaginary leptoquark planes |
| $5$ | $iD$ | the corner, $D=\operatorname{diag}(-3,1,1,1)$ |
| $6$ | $d_2,d_3$ | the two traceless colour diagonals |

**The maths fifteen.** Numbered $G_1$ to $G_{15}$ once, in the article that prints them.

| group | arrays | what they are |
| --- | --- | --- |
| $G_1,G_2,G_3$ | $\ell_x,\ell_y,\ell_z$ | left multiplication by the vector units |
| $G_4,G_5,G_6$ | $r_x,r_y,r_z$ | right multiplication by the vector units |
| $G_7$ to $G_{15}$ | $iN_{xx},iN_{xy},iN_{xz},iN_{yx},iN_{yy},iN_{yz},iN_{zx},iN_{zy},iN_{zz}$ | $i$ times the nine products |

**The two splits, in one table.**

| summand | dimension | physics basis | maths basis |
| --- | --- | --- | --- |
| real antisymmetric | $6$ | $A_{ta}$, $A_{bc}$ | $\ell_a$, $r_a$ |
| $i$ times real symmetric traceless | $9$ | $iS_{jk}$, $iD$, $d_2$, $d_3$ | $iN_{jk}$ |

**The spaces are the same and the bases are not.** The real antisymmetric matrices of order four are six-dimensional whichever six independent ones you pick, and the real symmetric traceless ones are nine-dimensional. **Every array in both lists lies in one of those two summands**, which is why the change of basis never mixes a real array with an imaginary one.

## The Change of Basis in General Form

**From the maths fifteen to the physics fifteen.** Six rules, one per family, with $\{a,b,c\}$ cyclic:
$$
\begin{aligned}
A_{ta}&=-\tfrac12\bigl(\ell_a+r_a\bigr), & A_{bc}&=-\tfrac12\bigl(\ell_a-r_a\bigr),\\
iS_{bc}&=-\tfrac12\bigl(iN_{bc}+iN_{cb}\bigr), & iS_{ta}&=+\tfrac12\bigl(iN_{bc}-iN_{cb}\bigr),\\
iD&=iN_{xx}+iN_{yy}+iN_{zz}, & d_2&=\tfrac12\bigl(iN_{yy}-iN_{xx}\bigr),\quad d_3=\tfrac12\bigl(iN_{zz}-iN_{yy}\bigr).
\end{aligned}
$$
Read the first line as the physics statement: **the leptoquark plane is the symmetric half of the weak pair and the colour plane is the antisymmetric half.** The second line is the same statement on the imaginary side, one plane pair at a time.

**From the physics fifteen to the maths fifteen.** The inverse, in the same shape:
$$
\begin{aligned}
\ell_a&=-A_{ta}-A_{bc}, & r_a&=-A_{ta}+A_{bc},\\
iN_{bc}&=+iS_{ta}-iS_{bc}, & iN_{cb}&=-iS_{ta}-iS_{bc},\\
iN_{xx}&=\tfrac13 iD-\tfrac43 d_2-\tfrac23 d_3, & iN_{yy}&=\tfrac13 iD+\tfrac23 d_2-\tfrac23 d_3,\quad iN_{zz}=\tfrac13 iD+\tfrac23 d_2+\tfrac43 d_3 .
\end{aligned}
$$
**The two lines of the middle row are the two orderings of one pair**: for fixed $\{a,b,c\}$, the maths arrays $iN_{bc}$ and $iN_{cb}$ are built from the same two physics planes, the colour plane $iS_{bc}$ and the leptoquark plane $iS_{ta}$, and differ only in the sign of the second. **The thirds on the last row are not a slip**: $iN_{xx},iN_{yy},iN_{zz}$ are an integral basis of the diagonal space and $iD,d_2,d_3$ are not, and §*Why the Two Bases Differ* computes the resulting covolume ratio.

## Section A. The Physics Fifteen, Each with the Maths Sum That Produces It

**How to read the section.** Each array is printed, then the sum of maths arrays that equals it, given once with names and once in the $G$ numbering. **Every coefficient is $\pm\tfrac12$ except on the three diagonals**, where $iD$ is a plain sum and the two colour diagonals are half differences. All fifteen are verified to machine zero in §*The Change of Basis in Both Directions*.

### The Six Real Planes

**$A_{tx}$, the leptoquark plane.**

$$
A_{tx}=\begin{pmatrix}0&1&0&0\\-1&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix}
$$

**From the maths fifteen.** Minus the half sum of the pair that agrees on this block and cancels on the other:

$$
A_{tx}=-\tfrac12\bigl(\ell_x+r_x\bigr)=-\tfrac12\bigl(G_{1}+G_{4}\bigr).
$$

**$A_{ty}$, the leptoquark plane.**

$$
A_{ty}=\begin{pmatrix}0&0&1&0\\0&0&0&0\\-1&0&0&0\\0&0&0&0\end{pmatrix}
$$

**From the maths fifteen.** Minus the half sum of the pair that agrees on this block and cancels on the other:

$$
A_{ty}=-\tfrac12\bigl(\ell_y+r_y\bigr)=-\tfrac12\bigl(G_{2}+G_{5}\bigr).
$$

**$A_{tz}$, the leptoquark plane.**

$$
A_{tz}=\begin{pmatrix}0&0&0&1\\0&0&0&0\\0&0&0&0\\-1&0&0&0\end{pmatrix}
$$

**From the maths fifteen.** Minus the half sum of the pair that agrees on this block and cancels on the other:

$$
A_{tz}=-\tfrac12\bigl(\ell_z+r_z\bigr)=-\tfrac12\bigl(G_{3}+G_{6}\bigr).
$$

**$A_{yz}$, the colour plane.**

$$
A_{yz}=\begin{pmatrix}0&0&0&0\\0&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}
$$

**From the maths fifteen.** Minus the half difference of the same pair, which keeps the block the sum cancelled:

$$
A_{yz}=-\tfrac12\bigl(\ell_x-r_x\bigr)=-\tfrac12\bigl(G_{1}-G_{4}\bigr).
$$

**$A_{zx}$, the colour plane.**

$$
A_{zx}=\begin{pmatrix}0&0&0&0\\0&0&0&-1\\0&0&0&0\\0&1&0&0\end{pmatrix}
$$

**From the maths fifteen.** Minus the half difference of the same pair, which keeps the block the sum cancelled:

$$
A_{zx}=-\tfrac12\bigl(\ell_y-r_y\bigr)=-\tfrac12\bigl(G_{2}-G_{5}\bigr).
$$

**$A_{xy}$, the colour plane.**

$$
A_{xy}=\begin{pmatrix}0&0&0&0\\0&0&1&0\\0&-1&0&0\\0&0&0&0\end{pmatrix}
$$

**From the maths fifteen.** Minus the half difference of the same pair, which keeps the block the sum cancelled:

$$
A_{xy}=-\tfrac12\bigl(\ell_z-r_z\bigr)=-\tfrac12\bigl(G_{3}-G_{6}\bigr).
$$

**So the six real arrays are the six sums and differences of the three pairs $\ell_a\pm r_a$**, paired as the physics needs: the mixed plane from the sum, the colour plane from the difference.

### The Six Imaginary Planes

**$iS_{yz}$, the imaginary colour plane.**

$$
iS_{yz}=\begin{pmatrix}0&0&0&0\\0&0&0&0\\0&0&0&i\\0&0&i&0\end{pmatrix}
$$

**From the maths fifteen.** Minus the average of the two orderings of the pair:

$$
iS_{yz}=-\tfrac12\bigl(iN_{yz}+iN_{zy}\bigr)=-\tfrac12\bigl(G_{12}+G_{14}\bigr).
$$

**$iS_{zx}$, the imaginary colour plane.**

$$
iS_{zx}=\begin{pmatrix}0&0&0&0\\0&0&0&i\\0&0&0&0\\0&i&0&0\end{pmatrix}
$$

**From the maths fifteen.** Minus the average of the two orderings of the pair:

$$
iS_{zx}=-\tfrac12\bigl(iN_{zx}+iN_{xz}\bigr)=-\tfrac12\bigl(G_{13}+G_{9}\bigr).
$$

**$iS_{xy}$, the imaginary colour plane.**

$$
iS_{xy}=\begin{pmatrix}0&0&0&0\\0&0&i&0\\0&i&0&0\\0&0&0&0\end{pmatrix}
$$

**From the maths fifteen.** Minus the average of the two orderings of the pair:

$$
iS_{xy}=-\tfrac12\bigl(iN_{xy}+iN_{yx}\bigr)=-\tfrac12\bigl(G_{8}+G_{10}\bigr).
$$

**$iS_{tx}$, the imaginary leptoquark plane.**

$$
iS_{tx}=\begin{pmatrix}0&i&0&0\\i&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix}
$$

**From the maths fifteen.** The half difference of the pair that belongs to the other two colours:

$$
iS_{tx}=+\tfrac12\bigl(iN_{yz}-iN_{zy}\bigr)=\tfrac12\bigl(G_{12}-G_{14}\bigr).
$$

**$iS_{ty}$, the imaginary leptoquark plane.**

$$
iS_{ty}=\begin{pmatrix}0&0&i&0\\0&0&0&0\\i&0&0&0\\0&0&0&0\end{pmatrix}
$$

**From the maths fifteen.** The half difference of the pair that belongs to the other two colours:

$$
iS_{ty}=+\tfrac12\bigl(iN_{zx}-iN_{xz}\bigr)=\tfrac12\bigl(G_{13}-G_{9}\bigr).
$$

**$iS_{tz}$, the imaginary leptoquark plane.**

$$
iS_{tz}=\begin{pmatrix}0&0&0&i\\0&0&0&0\\0&0&0&0\\i&0&0&0\end{pmatrix}
$$

**From the maths fifteen.** The half difference of the pair that belongs to the other two colours:

$$
iS_{tz}=+\tfrac12\bigl(iN_{xy}-iN_{yx}\bigr)=\tfrac12\bigl(G_{8}-G_{10}\bigr).
$$

**So the six imaginary planes are the six sums and differences of the three pairs of orderings.** **The leptoquark plane is built from the pair labelled by the other two colours**, which is why its indices look mismatched: $iS_{tx}$ comes from $iN_{yz}$ and $iN_{zy}$.

### The Three Diagonals

**$iD$, the corner.**

$$
iD=\begin{pmatrix}-3i&0&0&0\\0&i&0&0\\0&0&i&0\\0&0&0&i\end{pmatrix}
$$

**From the maths fifteen.** The plain sum of the three diagonal products:

$$
iD=iN_{xx}+iN_{yy}+iN_{zz}=G_{7}+G_{11}+G_{15}.
$$

**This is the shortest line in the note**, and it is the identity the physics article states: the corner is the sum of the three diagonal products read in the operator frame.

**$d_2$, the first colour diagonal.**

$$
d_{2}=\begin{pmatrix}0&0&0&0\\0&i&0&0\\0&0&-i&0\\0&0&0&0\end{pmatrix}
$$

**From the maths fifteen.** Half the difference of the first two diagonal products:

$$
d_{2}=\tfrac12\bigl(iN_{yy}-iN_{xx}\bigr)=\tfrac12\bigl(G_{11}-G_{7}\bigr).
$$

**$d_3$, the second colour diagonal.**

$$
d_{3}=\begin{pmatrix}0&0&0&0\\0&0&0&0\\0&0&i&0\\0&0&0&-i\end{pmatrix}
$$

**From the maths fifteen.** Half the difference of the last two:

$$
d_{3}=\tfrac12\bigl(iN_{zz}-iN_{yy}\bigr)=\tfrac12\bigl(G_{15}-G_{11}\bigr).
$$

**So the three diagonals are the sum and the two successive differences of the three diagonal products.** The two triples span one space and not one lattice, which is the third sentence of §*Why the Two Bases Differ*.

## Section B. The Maths Fifteen, Each with the Physics Sum That Produces It

**How to read the section.** The mirror of Section A. Each maths array is printed, then the sum of physics arrays that equals it. **The coefficients are integers except on the three diagonals**, where the three $iN_{jj}$ need thirds. Throughout, $\{a,b,c\}=\{x,y,z\}$ cyclic.

### The Six Real Arrays

**$\ell_x=G_{1}$, left multiplication by $\vec e_x$.**

$$
\ell_x=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix}
$$

**From the physics fifteen.** Minus the sum of the leptoquark plane and the colour plane that share the label:

$$
\ell_x=-\bigl(A_{tx}+A_{yz}\bigr).
$$

**$\ell_y=G_{2}$, left multiplication by $\vec e_y$.**

$$
\ell_y=\begin{pmatrix}0&0&-1&0\\0&0&0&1\\1&0&0&0\\0&-1&0&0\end{pmatrix}
$$

**From the physics fifteen.** Minus the sum of the leptoquark plane and the colour plane that share the label:

$$
\ell_y=-\bigl(A_{ty}+A_{zx}\bigr).
$$

**$\ell_z=G_{3}$, left multiplication by $\vec e_z$.**

$$
\ell_z=\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&1&0&0\\1&0&0&0\end{pmatrix}
$$

**From the physics fifteen.** Minus the sum of the leptoquark plane and the colour plane that share the label:

$$
\ell_z=-\bigl(A_{tz}+A_{xy}\bigr).
$$

**$r_x=G_{4}$, right multiplication by $\vec e_x$.**

$$
r_x=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}
$$

**From the physics fifteen.** The same two planes, with the sign of the leptoquark one flipped:

$$
r_x=-A_{tx}+A_{yz}.
$$

**$r_y=G_{5}$, right multiplication by $\vec e_y$.**

$$
r_y=\begin{pmatrix}0&0&-1&0\\0&0&0&-1\\1&0&0&0\\0&1&0&0\end{pmatrix}
$$

**From the physics fifteen.** The same two planes, with the sign of the leptoquark one flipped:

$$
r_y=-A_{ty}+A_{zx}.
$$

**$r_z=G_{6}$, right multiplication by $\vec e_z$.**

$$
r_z=\begin{pmatrix}0&0&0&-1\\0&0&1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix}
$$

**From the physics fifteen.** The same two planes, with the sign of the leptoquark one flipped:

$$
r_z=-A_{tz}+A_{xy}.
$$

**So each pair $\ell_a,r_a$ is the sum and the difference of two physics planes**, the mixed one and the colour one of the same label. The physics basis names the two summands separately; the maths basis names only their two combinations.

### The Nine Imaginary Arrays

**$iN_{yz}=G_{12}$, $i$ times the product.**

$$
iN_{yz}=\begin{pmatrix}0&i&0&0\\i&0&0&0\\0&0&0&-i\\0&0&-i&0\end{pmatrix}
$$

**From the physics fifteen.** The leptoquark plane minus the colour plane of the same colour label:

$$
iN_{yz}=+iS_{tx}-iS_{yz}.
$$

**$iN_{zy}=G_{14}$, $i$ times the product.**

$$
iN_{zy}=\begin{pmatrix}0&-i&0&0\\-i&0&0&0\\0&0&0&-i\\0&0&-i&0\end{pmatrix}
$$

**From the physics fifteen.** Minus the sum of the same two planes:

$$
iN_{zy}=-iS_{tx}-iS_{zy}.
$$

**$iN_{zx}=G_{13}$, $i$ times the product.**

$$
iN_{zx}=\begin{pmatrix}0&0&i&0\\0&0&0&-i\\i&0&0&0\\0&-i&0&0\end{pmatrix}
$$

**From the physics fifteen.** The leptoquark plane minus the colour plane of the same colour label:

$$
iN_{zx}=+iS_{ty}-iS_{zx}.
$$

**$iN_{xz}=G_{9}$, $i$ times the product.**

$$
iN_{xz}=\begin{pmatrix}0&0&-i&0\\0&0&0&-i\\-i&0&0&0\\0&-i&0&0\end{pmatrix}
$$

**From the physics fifteen.** Minus the sum of the same two planes:

$$
iN_{xz}=-iS_{ty}-iS_{xz}.
$$

**$iN_{xy}=G_{8}$, $i$ times the product.**

$$
iN_{xy}=\begin{pmatrix}0&0&0&i\\0&0&-i&0\\0&-i&0&0\\i&0&0&0\end{pmatrix}
$$

**From the physics fifteen.** The leptoquark plane minus the colour plane of the same colour label:

$$
iN_{xy}=+iS_{tz}-iS_{xy}.
$$

**$iN_{yx}=G_{10}$, $i$ times the product.**

$$
iN_{yx}=\begin{pmatrix}0&0&0&-i\\0&0&-i&0\\0&-i&0&0\\-i&0&0&0\end{pmatrix}
$$

**From the physics fifteen.** Minus the sum of the same two planes:

$$
iN_{yx}=-iS_{tz}-iS_{yx}.
$$

**The two orderings of one pair share the colour plane and differ in the sign of the leptoquark one.** So the six off-diagonal maths arrays are the twelve half-sums of the six imaginary planes, taken in the one pairing that uses each plane once per colour label:
$$
iN_{bc}=+iS_{ta}-iS_{bc},\qquad iN_{cb}=-iS_{ta}-iS_{bc},\qquad \{a,b,c\}=\{x,y,z\}\ \text{cyclic}.
$$

### The Three Diagonal Arrays

**$iN_{xx}=G_{7}$.**

$$
iN_{xx}=\begin{pmatrix}-i&0&0&0\\0&-i&0&0\\0&0&i&0\\0&0&0&i\end{pmatrix}
$$

**From the physics fifteen.** A third of the corner, less four thirds of $d_2$ and two thirds of $d_3$:

$$
iN_{xx}=\tfrac13 iD-\tfrac43 d_2-\tfrac23 d_3.
$$

**$iN_{yy}=G_{11}$.**

$$
iN_{yy}=\begin{pmatrix}-i&0&0&0\\0&i&0&0\\0&0&-i&0\\0&0&0&i\end{pmatrix}
$$

**From the physics fifteen.** A third of the corner, plus two thirds of $d_2$, less two thirds of $d_3$:

$$
iN_{yy}=\tfrac13 iD+\tfrac23 d_2-\tfrac23 d_3.
$$

**$iN_{zz}=G_{15}$.**

$$
iN_{zz}=\begin{pmatrix}-i&0&0&0\\0&i&0&0\\0&0&i&0\\0&0&0&-i\end{pmatrix}
$$

**From the physics fifteen.** A third of the corner, plus two thirds of $d_2$, plus four thirds of $d_3$:

$$
iN_{zz}=\tfrac13 iD+\tfrac23 d_2+\tfrac43 d_3.
$$

**Why the thirds, in one line.** $D=\operatorname{diag}(-3,1,1,1)$ while each $iN_{jj}$ is diagonal with entries $\pm i$, so the coefficient of $iD$ must be $\tfrac13$ to match the corner's $-3$ in the first place. **No integral combination of $iD,d_2,d_3$ reaches $iN_{xx}$.**

## The Change of Basis in Both Directions

**The composition is the identity.** Substituting the rules of Section A into those of Section B returns each array unchanged, and the same in the other order. The residuals are computed on the entries.

| composition | count | max residual |
| --- | --- | --- |
| physics $\to$ maths $\to$ physics, all fifteen | $15/15$ | $0$ |
| maths $\to$ physics $\to$ maths, all fifteen | $15/15$ | $0$ |
| the same on the six real arrays | $6/6$ | $0$ |
| the same on the nine imaginary arrays | $9/9$ | $0$ |

**The change of basis matrix.** With the physics fifteen as columns $P$ and the maths fifteen as columns $M$, both $30\times15$ in the real coordinates $(\operatorname{Re},\operatorname{Im})$ of the entries, there is a unique $15\times15$ real matrix $C$ with $P=MC$, and exactly
$$
|\det C|=\frac{3}{256} .
$$
**The determinant is not one, and that is the whole lattice story**: the map is invertible over $\mathbb{R}$ and not over $\mathbb{Z}$, and the two lattices have covolumes in the ratio $3:256$.

## Why the Two Bases Differ

**The same two summands, sixed and nined differently.** Both lists split as six real plus nine imaginary, the two sixes span one six-dimensional space, and the two nines span one nine-dimensional space. **The bases differ inside the summands, not between them**, which is why no real array of one list ever needs an imaginary array of the other.

**Inside the six.** The maths six are $\ell_a,r_a$, the images of the three vector units under left and right multiplication. They close, $[\ell_a,\ell_b]=2\epsilon_{abc}\ell_c$ and $[r_a,r_b]=-2\epsilon_{abc}r_c$ with $[\ell_a,r_b]=0$, so the six are $\mathfrak{so}(4)=\mathfrak{su}(2)\oplus\mathfrak{su}(2)$, the two factors being the left and the right action. The physics six are the coordinate planes $A_{jk}$, which close as well because they are the same six-dimensional space. **The difference is which triples are named**: the maths basis names the two $\mathfrak{su}(2)$ factors, the physics basis names the three leptoquark planes and the three colour planes.

**Inside the nine.** The maths nine are $iN_{jk}$, one per word product, and their diagonal three is the Cartan. The physics nine are the six off-diagonal planes $iS_{jk}$ plus the corner and the two colour diagonals. **The diagonal three is one three-dimensional space in both cases**, and the change there is $iD=iN_{xx}+iN_{yy}+iN_{zz}$, $d_2=\tfrac12(iN_{yy}-iN_{xx})$, $d_3=\tfrac12(iN_{zz}-iN_{yy})$: integral one way, thirds the other.

**Which arrays are integral over which.** Twelve of the maths fifteen are integral combinations of the physics fifteen, the six $\ell,r$ and the six off-diagonal $iN$; the three diagonal $iN$ are not. In the other direction only one physics array, $iD$, is an integral combination of the maths fifteen. **So the physics lattice is the finer one**, and $iD=G_7+G_{11}+G_{15}$ is its one integral vector sitting in the maths lattice.

**The physics reading of the difference.** The physics basis separates what the model needs to name: the three leptoquark planes are the vector bosons that would mediate proton decay, the eight arrays $A_{bc},iS_{bc},d_2,d_3$ are the gluons, and $iD$ carries $B-L$. **The maths basis separates what the algebra needs to name**: the two actions of the algebra on itself, and the nine products. Neither list can be read off the other without a computation, and this note is that computation.

## Section C. Which Basis Reads the Bosons: the Cell Test, the Mass Matrix, and the Corner

**The claim, stated before the evidence.** The two bases are bases of one fifteen, so no physical quantity depends on the choice. **What depends on the choice is what a reader can see without computing.** The physics basis is adapted to the particle content and to the breaking chain; the maths basis is adapted to the algebra's own origin, left and right multiplication. Three tests below separate the two, and each is computed rather than asserted: the **cell test**, which asks whether a generator occupies one place on the model's grid; the **mass test**, which asks whether the mass matrix is diagonal in the basis; and the **corner test**, which asks whether $B-L$ is one array or three.

**What this section does not claim.** It does not claim that the maths basis is wrong, or that a Lagrangian written in it is a different theory. On the one test where the maths basis wins outright, the kinetic term, the win is stated in §*Where the Maths Basis Wins, Stated Plainly*.

### The Grid the Model Draws, and What a Cell Is

**The boson content is a grid, not a list.** The model puts a name in every cell of a $4\times4$ grid whose rows and columns are the four indices $t,r,g,b$, removes the trace cell, and reads off $16-1=15$ generators. **The grid is the physics basis drawn as a picture**, and it is the reason this basis exists.

| | $t$ lepton | $r$ red | $g$ green | $b$ blue |
| --- | --- | --- | --- | --- |
| **$t$ lepton** | $B'$, the $B-L$ boson | $\bar X^{r}$ | $\bar X^{g}$ | $\bar X^{b}$ |
| **$r$ red** | $X^{r}$ | $T^{c}_{3}$ | $g_{1}$ | $g_{4}$ |
| **$g$ green** | $X^{g}$ | $g_{2}$ | $T^{c}_{8}$ | $g_{6}$ |
| **$b$ blue** | $X^{b}$ | $g_{5}$ | $g_{7}$ | trace, not a generator |

**A cell is a matrix unit, and a generator is a pair of opposite cells.** The plane $\{j,k\}$ holds two generators, the real one $A_{jk}$ and the imaginary one $iS_{jk}$, and between them they occupy the two cells $(j,k)$ and $(k,j)$ and nothing else. **So the physics basis is the only basis in which "which cell is this boson in" has an answer that is one generator wide**, and the answer is exactly what the grid prints: the six cells of the $t$ band are the leptoquarks, the nine cells of the colour block are the gluons, and the corner is $B-L$.

### The Cell Test: Two Non-Zero Entries Against Four

**The count of non-zero entries of each generator, in the two bases.**

| basis | arrays with $2$ entries | arrays with $4$ entries |
| --- | --- | --- |
| physics | $14$ of $15$, the twelve planes and $d_2,d_3$ | $1$ of $15$, the corner $iD$ |
| maths | $0$ of $15$ | $15$ of $15$ |

**Why the number matters.** A generator supported on two cells of one plane moves one particle. A generator supported on four cells of two planes moves two particles at once, and it therefore cannot be one particle. **The two bases are separated by exactly this. Look at the corner array of the six $—$**

$$
A_{tx}=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix},\qquad \ell_x=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix}.
$$

**Read the two arrays by their cells.** $A_{tx}$ has its two entries in the cells $(t,r)$ and $(r,t)$: it occupies the plane $\{t,r\}$, which is one leptoquark pair and nothing else. $\ell_x$ has its four entries in $(t,r),(r,t)$ and in $(g,b),(b,g)$: it occupies the leptoquark plane $\{t,r\}$ **and** the colour plane $\{g,b\}$ at once, with equal weight. **The first is a particle; the second is half a leptoquark and half a gluon**, and that is the cell test.

**The identity behind it, in one line.**
$$
\ell_x=-A_{tx}-A_{yz},\qquad r_x=-A_{tx}+A_{yz}.
$$
and the same with the labels cycled: $\ell_y=-A_{ty}+A_{xz}$, $\ell_z=-A_{tz}-A_{xy}$, and the three right arrays with the sign of the colour term reversed. **Every one of the six maths generators is a two-term sum of a leptoquark array and a gluon array with coefficients $\pm1$ and no constant term**, so the cell test fails for all six of them and for a reason that is visible on the page.

**The nine fail the same test for a different reason.**
$$
iN_{xx}=i\operatorname{diag}(-1,-1,1,1),\qquad iD=i\operatorname{diag}(-3,1,1,1).
$$
$iN_{xx}$ charges the lepton line and the red line alike, and the green and blue alike: $t:-1$, $r:-1$, $g:+1$, $b:+1$. **No particle of the model has that charge vector.** $iD$ charges the lepton line with $-3$ and the three colours with $+1$: that is $B-L$, and it is one of the model's own names. So among the nine maths arrays, none is a particle name, and the three diagonal ones are differences of particle names with halves turned into thirds.

### Every Boson, with Its Array

**The fifteen of $\mathfrak{su}(4)$, one row per particle.** The column *cell* is the pair of cells of the grid the array occupies; *moves the lepton line* is whether the array acts on $e_t$; *mass* is the entry of the mass matrix of §*The Mass Test*, in units of $\mu^{2}$.

| cell | particle | array | moves $e_t$ | mass |
| --- | --- | --- | --- | --- |
| $(t,r)$ and $(r,t)$ | $X^{r}$ | $\begin{pmatrix}0&1&0&0\\-1&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix}$ | yes | $\mu^{2}$ |
| $(t,g)$ and $(g,t)$ | $X^{g}$ | $\begin{pmatrix}0&0&1&0\\0&0&0&0\\-1&0&0&0\\0&0&0&0\end{pmatrix}$ | yes | $\mu^{2}$ |
| $(t,b)$ and $(b,t)$ | $X^{b}$ | $\begin{pmatrix}0&0&0&1\\0&0&0&0\\0&0&0&0\\-1&0&0&0\end{pmatrix}$ | yes | $\mu^{2}$ |
| $(r,g)$ and $(g,r)$ | $g_{1}$ | $\begin{pmatrix}0&0&0&0\\0&0&1&0\\0&-1&0&0\\0&0&0&0\end{pmatrix}$ | no | $0$ |
| $(r,b)$ and $(b,r)$ | $g_{4}$ | $\begin{pmatrix}0&0&0&0\\0&0&0&1\\0&0&0&0\\0&-1&0&0\end{pmatrix}$ | no | $0$ |
| $(g,b)$ and $(b,g)$ | $g_{6}$ | $\begin{pmatrix}0&0&0&0\\0&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}$ | no | $0$ |
| $(t,r)$ and $(r,t)$ | $\bar X^{r}$ | $\begin{pmatrix}0&i&0&0\\i&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix}$ | yes | $\mu^{2}$ |
| $(t,g)$ and $(g,t)$ | $\bar X^{g}$ | $\begin{pmatrix}0&0&i&0\\0&0&0&0\\i&0&0&0\\0&0&0&0\end{pmatrix}$ | yes | $\mu^{2}$ |
| $(t,b)$ and $(b,t)$ | $\bar X^{b}$ | $\begin{pmatrix}0&0&0&i\\0&0&0&0\\0&0&0&0\\i&0&0&0\end{pmatrix}$ | yes | $\mu^{2}$ |
| $(r,g)$ and $(g,r)$ | $g_{2}$ | $\begin{pmatrix}0&0&0&0\\0&0&i&0\\0&i&0&0\\0&0&0&0\end{pmatrix}$ | no | $0$ |
| $(r,b)$ and $(b,r)$ | $g_{5}$ | $\begin{pmatrix}0&0&0&0\\0&0&0&i\\0&0&0&0\\0&i&0&0\end{pmatrix}$ | no | $0$ |
| $(g,b)$ and $(b,g)$ | $g_{7}$ | $\begin{pmatrix}0&0&0&0\\0&0&0&0\\0&0&0&i\\0&0&i&0\end{pmatrix}$ | no | $0$ |
| the four diagonal cells | $B'$ | $\begin{pmatrix}-3i&0&0&0\\0&i&0&0\\0&0&i&0\\0&0&0&i\end{pmatrix}$ | no | $0$ |
| $(r,r)$ and $(g,g)$ | $T^{c}_{3}$ | $\begin{pmatrix}0&0&0&0\\0&i&0&0\\0&0&-i&0\\0&0&0&0\end{pmatrix}$ | no | $0$ |
| $(g,g)$ and $(b,b)$ | $T^{c}_{8}$ | $\begin{pmatrix}0&0&0&0\\0&0&0&0\\0&0&i&0\\0&0&0&-i\end{pmatrix}$ | no | $0$ |

**Read the *moves the lepton line* column down the table.** Nine rows say no and six say yes, the nine are exactly the eight gluons and $B'$, and the six are exactly the leptoquark sextet. **The single property "does this array act on $e_t$" sorts the fifteen into the two groups the model needs, and it is read off the array itself**, because a generator moves $e_t$ if and only if it has a non-zero entry in the $t$ row or the $t$ column.

**The six halves, for completeness.** They are half the left and right multiplications, and their names on the model's two $2\times2$ grids are the $W$ and $W_R$ triples:

| generator | array | name in the model |
| --- | --- | --- |
| $T^{L}_{x}=\tfrac12\ell_x$ | $\begin{pmatrix}0&-\tfrac12&0&0\\\tfrac12&0&0&0\\0&0&0&-\tfrac12\\0&0&\tfrac12&0\end{pmatrix}$ | the $\mathrm{SU}(2)_L$ triple: $W^{\pm}$, $W^{3}_{L}$ |
| $T^{R}_{x}=\tfrac12 r_x$ | $\begin{pmatrix}0&-\tfrac12&0&0\\\tfrac12&0&0&0\\0&0&0&\tfrac12\\0&0&-\tfrac12&0\end{pmatrix}$ | the $\mathrm{SU}(2)_R$ triple: $W^{\pm}_{R}$, $W^{3}_{R}$ |

**These six are not in the fifteen.** They are inside its span, $T^{L}_{a}=-\tfrac12(A_{ta}+A_{bc})$ and $T^{R}_{a}=-\tfrac12(A_{ta}-A_{bc})$, with the labels cycled, so they are half-integer combinations of a leptoquark array and a gluon array. **Half-integer in the physics basis and half of one array in the maths basis**, which is the one place the maths basis is the more compact of the two; §*Where the Maths Basis Wins, Stated Plainly* says so.

### The Mass Test: the Mass Matrix in Both Bases

**The matrix.** The first step of the chain is the stabiliser of the corner: a scalar in the adjoint takes the vacuum $\Xi=v\,iD$, which commutes with the eight gluons, with $d_2,d_3$ and with itself, and with nothing else. The connection fields then get
$$
M^{2}_{ab}=\operatorname{Re}\operatorname{tr}\bigl([T_a,\Xi]^{\dagger}[T_b,\Xi]\bigr),
$$
with $T_a$ the fifteen. **The entry is zero unless both $T_a$ and $T_b$ fail to commute with the corner**, and a generator fails to commute with $iD$ exactly when it has a $t$ index, which is the same condition as §*The Cell Test*. **The one non-zero value is $\mu^{2}=32\,v^{2}$**, and only the pattern concerns this section.

**In the physics basis the matrix is diagonal, and one display says everything.** In the ordering $A_{tx},A_{ty},A_{tz},A_{xy},A_{xz},A_{yz},iS_{tx},iS_{ty},iS_{tz},iS_{xy},iS_{xz},iS_{yz},iD,d_2,d_3$, the mass matrix in units of $\mu^{2}$ is the diagonal array
$$
M^{2}_{\text{phys}}=\mu^{2}\,\operatorname{diag}(1,1,1,0,0,0,\;1,1,1,0,0,0,\;0,0,0).
$$
**Six non-zero entries, no off-diagonal entry at all**, and the reader can point at the six: the leptoquark sextet. The eight gluon arrays have mass zero and stay at zero, the two colour diagonals likewise, and **the corner $iD$ has mass zero because it is the vacuum itself**, which is the display's statement that $B-L$ survives the first step.

**In the maths basis the same matrix is neither diagonal nor sparse.** Its six-by-six corner, on $\ell_a,r_a$, is three copies of one block,
$$
M^{2}_{\text{maths}}\big|_{6\times6}=\mu^{2}\begin{pmatrix}1&1&0&0&0&0\\1&1&0&0&0&0\\0&0&1&1&0&0\\0&0&1&1&0&0\\0&0&0&0&1&1\\0&0&0&0&1&1\end{pmatrix},
$$
and the nine-by-nine corner on $iN_{jk}$ is three copies of $\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$, one for each mixed pair of products, with the three diagonal products $iN_{xx},iN_{yy},iN_{zz}$ carrying nothing at all. **Twenty-four non-zero entries against six**, and not one of them on the diagonal. **The block coefficient is $\mu^{2}$, the same as in the physics basis, and each block is a $2\times2$ of ones**, so the array eigenvalue is $2\mu^{2}$. **That factor two is the Gram and not a physical difference**: the maths arrays have $\operatorname{tr}(G^{2})=-4$ against $\operatorname{tr}(T^{2})=-2$, so one and the same mass reads twice as large in their units, and raising the index with the Gram matrix makes the two spectra equal.

**What the two matrices have in common.** The spectra are the same, as they must be:

| | non-zero entries | eigenvalues, in units of $\mu^{2}$ | basis arrays that are eigenvectors |
| --- | --- | --- | --- |
| physics | $6$ | $0$ nine times, $\mu^{2}$ six times | $15$ of $15$ |
| maths | $24$ | $0$ nine times, $2\mu^{2}$ six times | $3$ of $15$ |

**The nine zeros are the same nine directions in both bases**; only their names differ. **But in the physics basis each of the nine is one printed array**, and in the maths basis only three of the fifteen arrays are eigenvectors at all, the three $iN_{jj}$ of the Cartan; the other twelve eigenvectors are the sums and differences $\ell_a\pm r_a$ and $iN_{jk}\pm iN_{kj}$, each with equal weight. **A reader who wants the massless gluons must build six sums out of the maths table and read them off the physics table.**

**The nine zeros are the unbroken group, and they are the arithmetic of the chain itself.** Eight gluons, the corner and the two colour diagonals: nine arrays, nine zero entries, and the count is $9=\dim\mathfrak u(3)$ exactly. **The six $\mu^{2}$ are the leptoquark sextet**, the only coloured massive states in the theory. Nothing in the spectrum depends on the basis, and both matrices give the same nine and the same six.

### Kernel and Image, Not Rank

**A correction of language that matters for reading the table.** The massless directions are the **kernel** of $M^{2}$, of dimension nine, and the massive directions are its **image**, of dimension six. **The rank of the matrix is six, which is the dimension of the image and not a count of massless states**; the number of massless states is $15-6=9$, the nullity. **The matrix itself is the same in both bases**, so both have kernel nine and image six, and this is not a difference between them.

**The difference is whether the kernel and the image are spanned by basis vectors.** In the physics basis they are, and the statement is checkable by looking: nine rows of the table say *moves no*, six say *moves yes*. In the maths basis neither is, and the statement needs a sum: the kernel contains $\ell_a-r_a=-2A_{bc}$ and not $\ell_a$, and the image contains $\ell_a+r_a=-2A_{ta}$ and not $\ell_a$. **So the precise form of the complaint is: the mass matrix's kernel and image are not aligned with the maths basis, and they are aligned with the physics basis.** That is not a claim about rank.

### The Corner Test: $B-L$ Is One Array or Three

**The physics side, one display.**
$$
iD=\begin{pmatrix}-3i&0&0&0\\0&i&0&0\\0&0&i&0\\0&0&0&i\end{pmatrix}.
$$
**The maths side, the same array as a sum of three.**
$$
iD=iN_{xx}+iN_{yy}+iN_{zz},
$$
and the inverse, which is the direction a reader actually needs when asking *what is $iN_{xx}$ in the model's language*:
$$
iN_{xx}=\tfrac13\,iD-\tfrac43\,d_2-\tfrac23\,d_3,\qquad iN_{yy}=\tfrac13\,iD+\tfrac23\,d_2-\tfrac23\,d_3,\qquad iN_{zz}=\tfrac13\,iD+\tfrac23\,d_2+\tfrac43\,d_3.
$$
**Three coefficients, all with denominator three.** The corner is three arrays on the maths side, and each diagonal product is a combination of the corner and the two colour diagonals in thirds. **This is the lattice statement in the language of particles**: the physics basis contains $B-L$ as a single vector, and the maths basis contains it as a sum of all three of its diagonal vectors.

**What the thirds cost, stated without drama.** Nothing physical: the change of basis is invertible over $\mathbb{R}$ and either list is a basis. What they cost is that no reader can answer *where is $B-L$* on the maths side without adding three rows and checking that the coefficients are $1,1,1$ and not $1,1,-1$. **The physics side answers it with one row.**

### Where the Maths Basis Wins, Stated Plainly

**Two wins, and they are real.**

**1. The kinetic term is orthonormal in the maths basis, and only nearly so in the physics basis.** The maths fifteen satisfy
$$
\operatorname{tr}\bigl(G_aG_b\bigr)=-4\,\delta_{ab},\qquad a,b=1,\dots,15,
$$
so the connection kinetic term is $-\tfrac14\sum_a F^{a}_{\mu\nu}F^{a\mu\nu}$ with one coefficient and no cross term. **The physics fifteen satisfy no such thing**, and the failure is small but not zero: the diagonal of the Gram matrix is $-2$ twelve times, $-12$ on $iD$, and there is exactly one non-zero off-diagonal entry,
$$
\operatorname{tr}\bigl(d_2d_3\bigr)=+1 .
$$
**So the physics kinetic term carries one cross term and two unusual normalisations**, and a canonical Lagrangian in it reads $-\tfrac14\kappa_{ab}F^{a}F^{b}$ with $\kappa$ the Gram matrix rather than with $\delta_{ab}$. **The repair is local and labelled**: the three diagonals $(iD,d_2,d_3)$ have Gram block $\operatorname{diag}(-12,-2,-2)$ plus that one $+1$ between $d_2$ and $d_3$, replacing $d_2,d_3$ by $d_2+d_3$ and $d_2-d_3$ removes the cross term and leaves norms $-12,-2,-6$, and three rescalings then give one common norm. **Nothing else in the fifteen moves.** That is the honest size of the maths basis's advantage.

**2. The halves are one array each in the maths basis.** $T^{L}_{a}=\tfrac12\ell_a$ and $T^{R}_{a}=\tfrac12 r_a$: one array and one scalar per generator, which is as compact as a generator can be. **In the physics basis they are two-term sums with halves**, so the maths basis wins that comparison outright. **It wins it because the weak generators are left and right multiplications**, which is exactly the structure the maths basis was built from, and that is worth saying: the maths basis is the right basis for the weak triples and the wrong basis for the particles.

### The Balance Sheet

| question | physics basis | maths basis |
| --- | --- | --- |
| which cell is this boson in | one array per cell pair | no answer, four cells per array |
| non-zero entries per generator | $2$ (fourteen of fifteen) | $4$ (all fifteen) |
| does this array move the lepton line | read off the array | must be computed |
| mass matrix of the first step | diagonal, six entries | dense, twenty-four entries |
| basis arrays that are mass eigenvectors | $15$ of $15$ | $3$ of $15$ |
| kernel and image spanned by basis vectors | yes | no |
| $B-L$ as one array | yes, $iD$ | no, sum of three, thirds in the inverse |
| gluons as eight arrays | yes | no, all eight are sums of two |
| kinetic term orthonormal | no, one cross term and two odd norms | yes, $-4\delta_{ab}$ |
| the halves as single arrays | no, two-term sums with halves | yes, $\tfrac12\ell_a$ and $\tfrac12 r_a$ |

**Read the table by rows, not by columns.** The physics basis wins every row that concerns *what a particle is* and loses both rows that concern *how the algebra multiplies*. **Those are different questions**, and the model needs both answered, which is why the corpus keeps both bases and prints the change of basis rather than choosing.

### The One-Sentence Statement, and What It Is Worth

**The sentence.** The maths basis is adapted to the kinetic term and to the algebra's multiplicative origin; the physics basis is adapted to the particle content, to the subgroup decomposition and to the kernel of the mass matrix. **A reader who wants to know which boson is which reads the physics basis; a reader who wants to write the Yang-Mills term reads the maths basis; neither reading is a physical statement, and the change of basis converts one into the other at the cost of an invertible $15\times15$ matrix with determinant $3/256$ in one direction and $256/3$ in the other.**

**What the sentence is worth.** It is worth a presentation argument and not a physics argument, and the corpus says so: the model localises $\mathfrak{su}(4)$, there are fifteen vector bosons, and no array of any basis is observable. **But presentation is not nothing**: a spectrum that cannot be read off the page is a spectrum a reader has to recompute, and the whole of §*The Mass Test* is the demonstration that in one basis it is read off and in the other it is not.

### The Checks for This Section

| check | result |
| --- | --- |
| the physics mass matrix is diagonal | yes |
| its diagonal is $\mu^{2}$ six times and $0$ the other nine times | exact |
| the maths mass matrix is not diagonal | yes, $24$ entries |
| non-zero entries: physics / maths | $6$ / $24$ |
| eigenvalues: physics / maths | $0$ nine times, $\mu^{2}$ six / $0$ nine times, $2\mu^{2}$ six |
| basis arrays that are mass eigenvectors: physics / maths | $15/15$ / $3/15$ |
| kernel and image dimensions, both bases | $9$ and $6$ |
| non-zero entries per generator: physics / maths | $2$ (and $4$ for $iD$) / $4$ |
| physics Gram: $-2$ twelve times, $-12$ on $iD$, one $+1$ off the diagonal | exact |
| maths Gram is $-4$ times the identity | exact |
| $iD=iN_{xx}+iN_{yy}+iN_{zz}$ | exact |
| $iN_{xx}=\tfrac13 iD-\tfrac43 d_2-\tfrac23 d_3$ | exact |
| $A_{ta}=-(T^{L}_{a}+T^{R}_{a})$ | $3/3$ exact |
| the six mixed planes are exactly the six that move $e_t$ | $6/6$ |


## The Checks

Fifteen recomputations, on the printed entries, with the quartet ordered $(t,x,y,z)$.

| check | result |
| --- | --- |
| arrays displayed in Section A / in Section B | $15$ / $15$ |
| Section A rebuilt from the maths fifteen | $15/15$, residual $0$ |
| Section B rebuilt from the physics fifteen | $15/15$, residual $0$ |
| rank of each fifteen | $15$, $15$ |
| rank of the union | $15$ |
| arrays common to the two lists | $0$ |
| distinct arrays within each list | $15$, $15$ |
| split $6+9$ in each list | $6+9$, $6+9$ |
| the two real sixes span one space / the two nines one space | $6$ / $9$ |
| $\det$ of the change of basis | $3/256$ |
| maths arrays integral over physics / physics over maths | $12/15$ / $1/15$ |

## Summary

The two fifteens are two bases of one algebra and share no array. **Section A prints the physics fifteen and writes each as a sum of maths arrays**: $A_{ta}=-\tfrac12(\ell_a+r_a)$, $A_{bc}=-\tfrac12(\ell_a-r_a)$, $iS_{bc}=-\tfrac12(iN_{bc}+iN_{cb})$, $iS_{ta}=\tfrac12(iN_{bc}-iN_{cb})$, $iD=iN_{xx}+iN_{yy}+iN_{zz}$, and the two colour diagonals as half differences. **Section B prints the maths fifteen and writes each as a sum of physics arrays**: $\ell_a=-A_{ta}-A_{bc}$, $r_a=-A_{ta}+A_{bc}$, $iN_{bc}=iS_{ta}-iS_{bc}$, $iN_{cb}=-iS_{ta}-iS_{bc}$, and the three $iN_{jj}$ with thirds of $iD,d_2,d_3$.

Both lists split as six real plus nine imaginary, and the two sixes and the two nines span the same spaces. **The difference is the naming inside each summand**: the maths basis names the two multiplication actions and the nine word products, the physics basis names the leptoquark planes, the colour planes, the corner and the two colour diagonals.

The change of basis has determinant $3/256$: invertible over $\mathbb{R}$ and not over $\mathbb{Z}$. Twelve maths arrays are integral over the physics fifteen and only one physics array is integral over the maths fifteen, so **the physics lattice is the finer one**. That is the exact sense in which the two articles print one algebra in two integer frames.

## Summary of Notation

| symbol | what it is |
| --- | --- |
| $E_{jk}$ | the matrix unit of $\mathbb{C}^{4}$ in the order $(t,x,y,z)$ |
| $A_{jk}=E_{jk}-E_{kj}$ | the real generator of the plane $\{j,k\}$, physics basis |
| $iS_{jk}=i(E_{jk}+E_{kj})$ | the imaginary generator of the same plane, physics basis |
| $D=\operatorname{diag}(-3,1,1,1)$ | the corner, and $iD$ its generator |
| $d_2,d_3$ | $i\operatorname{diag}(0,1,-1,0)$ and $i\operatorname{diag}(0,0,1,-1)$ |
| $\ell_a=G_{a}$, $r_a=G_{a+3}$ | left and right multiplication by $\vec e_a$, maths basis |
| $iN_{jk}=G_{7..15}$ | $i$ times the nine products, maths basis |
| $C$ | the change of basis, $P=MC$, with $|\det C|=3/256$ |

## Related

- [Construction of the AXF Matrices of the Fifteen Generators](../../articles_physics/construction-of-the-axf-matrices-of-the-fifteen-generators.html). The physics fifteen printed one to a display, with the six halves separated.
- [The Anti-Hermitian Derivations of $M_4(\mathbb{C})$ as $\mathfrak{su}(4)$](../../articles_maths/the-anti-hermitian-derivations-of-m4c-as-su4.html). The maths fifteen, numbered $G_1$ to $G_{15}$.
- [The Meaning of $\mathrm{SU}(4)$ in the Endomorphisms of the Biquaternion Algebra](structure-SU4-meaning.html). Why the fifteen is the whole group of the carrier.
- [The Structures of $M_4(\mathbb{C})$](structure-m4c.html). The order-four inventory, with $\mathfrak{sl}_4$ of dimension fifteen.
- [The Axis-Free Arrays of the Fifteen and the Six Halves](../the-axis-free-arrays-fifteen-generators-six-halves-and-a-cartan.html). The operator basis and the cell count.
