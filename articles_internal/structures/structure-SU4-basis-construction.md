# __Building the Two Bases of $\mathfrak{su}(4)$ from the Axis-Free Left and Right Matrices__

## Introduction

**The question.** The corpus prints two bases of $\mathfrak{su}(4)$: the **maths fifteen** of [The Anti-Hermitian Derivations of $M_4(\mathbb{C})$ as $\mathfrak{su}(4)$](../../articles_maths/the-anti-hermitian-derivations-of-m4c-as-su4.html), $\ell_a,r_a,iN_{jk}$, and the **physics fifteen** of [Construction of the AXF Matrices of the Fifteen Generators](../../articles_physics/construction-of-the-axf-matrices-of-the-fifteen-generators.html), $A_{jk},iS_{jk},iD,d_2,d_3$. Both are credited to the same source, the axis-free left and right matrices $L_{\mathrm{axf}}$ and $R_{\mathrm{axf}}$ of [Matrix Representations and Conventions](../../articles_maths/matrix-representations-conventions.html). **This note does the arithmetic of that credit**: it writes each base as an explicit expression in the eight axis-free arrays, and shows that the two expressions differ by exactly one step.

**The answer in one line.** Both bases are built from the same sixteen products $W_{\mu\nu}=L_{\mathrm{axf}}(e_\mu)R_{\mathrm{axf}}(e_\nu)$, $\mu,\nu\in\{t,x,y,z\}$, and both perform the same two steps on that list: the deletion of the one product that carries the trace, and the multiplication of the nine symmetric products by $i$. **The maths base then stops and takes the fifteen products as they are. The physics base goes one step further: for each of the six unordered index pairs it replaces the two products of the pair by their half-sum and half-difference.** That is the whole difference, and it is one line of algebra:
$$
\text{maths }=\bigl\{\,W_{\mu\nu}\,\bigr\}_{(\mu,\nu)\ne(t,t)},\qquad
\text{physics }=\Bigl\{\,\tfrac12\bigl(W_{\mu\nu}\pm W_{\nu\mu}\bigr)\,\Bigr\}_{\{\mu,\nu\}},\quad \{\mu,\nu\}\ \text{one of the six pairs}.
$$
**Nothing else is done in either construction.** No generator of either base is a product of three words, a commutator, or an exponential: every one of the thirty is a word or a half-sum of two words.

**What this note adds to the companion.** [Two Bases of $\mathfrak{su}(4)$](structure-SU4-basis-comparison.html) prints the thirty arrays and the change of basis in both directions. **This note prints the construction**: where each array comes from, which step of the construction introduces a factor $\tfrac12$, which step is forced, and why the same eight input arrays produce two bases with such different behaviour under reading. §*What Each Construction Spends* states the cost of each.

## The Raw Material: Eight Arrays, Two of Them the Identity

**The definitions, read by columns.** The axis-free left matrix of an element is read by acting on the four units and writing the answer as a column, and the right matrix the same with the factors exchanged:
$$
L_{\mathrm{axf}}(\tilde Q)_{\mu\nu}=\bigl[\tilde Qe_\nu\bigr]_{\mu},\qquad R_{\mathrm{axf}}(\tilde Q)_{\mu\nu}=\bigl[e_\nu\tilde Q\bigr]_{\mu},\qquad e_\mu\in\{e_t,\vec e_x,\vec e_y,\vec e_z\}.
$$
**Only the units matter here.** Both families are linear in $\tilde Q$, so a matrix of a general element is a combination of the four matrices of the units, and the eight arrays $L_{\mathrm{axf}}(e_\mu)$, $R_{\mathrm{axf}}(e_\mu)$ are the entire input to both constructions. **Six of the eight are distinct and two are the identity**, because the scalar unit acts the same on both sides:
$$
L_{\mathrm{axf}}(e_t)=R_{\mathrm{axf}}(e_t)=\mathrm I_4 .
$$
**The three left arrays, one to a display.**
$$
\ell_x:=L_{\mathrm{axf},\vec e_x}=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix}
$$
$$
\ell_y:=L_{\mathrm{axf},\vec e_y}=\begin{pmatrix}0&0&-1&0\\0&0&0&1\\1&0&0&0\\0&-1&0&0\end{pmatrix}
$$
$$
\ell_z:=L_{\mathrm{axf},\vec e_z}=\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&1&0&0\\1&0&0&0\end{pmatrix}
$$
**The three right arrays, the same way.**
$$
r_x:=R_{\mathrm{axf},\vec e_x}=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}
$$
$$
r_y:=R_{\mathrm{axf},\vec e_y}=\begin{pmatrix}0&0&-1&0\\0&0&0&-1\\1&0&0&0\\0&1&0&0\end{pmatrix}
$$
$$
r_z:=R_{\mathrm{axf},\vec e_z}=\begin{pmatrix}0&0&0&-1\\0&0&1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix}
$$
**The one structural fact on which everything below rests.** Compare $\ell_x$ with $r_x$: **they are the same signed permutation and they differ only in the signs of the second plane.**
$$
\ell_x=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix},\qquad
r_x=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}.
$$
Both send $e_t\mapsto\vec e_x$ and $\vec e_x\mapsto-e_t$, and both send $\{\vec e_y,\vec e_z\}$ to itself; **the first block is identical and the second block is opposite.** That is the left and right multiplication of the biquaternion units, and the same statement holds for $y$ and $z$ with the complement cycled. **This single fact is the reason the physics base can exist**: take the sum of the two arrays and the second plane cancels; take the difference and the first plane cancels.

**Two bookkeeping facts about the eight.** Each is a signed permutation matrix, orthogonal, of determinant $+1$ and trace $4\delta_{\mu t}$; the four of each family together with their negatives form a copy of the quaternion group $Q_8$ inside $O(4)$. **Neither fact is used in the constructions**, and they are stated so that the arrays are not mistaken for a frame chosen for the occasion: they are the multiplication table of the algebra, read twice.

## The Sixteen Words

**The definition.** A **word** is a product of one left array with one right array, the indices running over the four units:
$$
W_{\mu\nu}:=L_{\mathrm{axf}}(e_\mu)\,R_{\mathrm{axf}}(e_\nu),\qquad \mu,\nu\in\{t,x,y,z\}.
$$
**Proposition (the words are a basis of $M_4(\mathbb{R})$).** The sixteen $W_{\mu\nu}$ are linearly independent, and they are orthogonal in the trace form with one common norm,
$$
\operatorname{tr}\bigl(W_{\mu\nu}^{\mathsf T}W_{\mu'\nu'}\bigr)=4\,\delta_{\mu\mu'}\delta_{\nu\nu'} .
$$
**Proof.** Each array is a signed permutation matrix, so the product $W_{\mu\nu}^{\mathsf T}W_{\mu'\nu'}$ is a signed permutation matrix with trace $4$ if the two permutations agree and $0$ otherwise, and the permutations agree exactly when $(\mu,\nu)=(\mu',\nu')$. Sixteen arrays orthogonal in a sixteen-dimensional space are a basis.

**The table of the sixteen.** The last column names each word by the object the corpus already has for it; $N_{jk}:=\ell_jr_k$.

| word | the unit indices | trace | symmetry | what it is |
| --- | --- | --- | --- | --- |
| $W_{tt}$ | scalar, scalar | $4$ | symmetric | $\mathrm I_4$, **the removed word** |
| $W_{tx}$ | scalar, vector | $0$ | antisymmetric | $r_x$ |
| $W_{ty}$ | scalar, vector | $0$ | antisymmetric | $r_y$ |
| $W_{tz}$ | scalar, vector | $0$ | antisymmetric | $r_z$ |
| $W_{xt}$ | vector, scalar | $0$ | antisymmetric | $\ell_x$ |
| $W_{yt}$ | vector, scalar | $0$ | antisymmetric | $\ell_y$ |
| $W_{zt}$ | vector, scalar | $0$ | antisymmetric | $\ell_z$ |
| $W_{xx}$ | vector, vector | $0$ | symmetric | $N_{xx}=\ell_xr_x$ |
| $W_{xy}$ | vector, vector | $0$ | symmetric | $N_{xy}=\ell_xr_y$ |
| $W_{xz}$ | vector, vector | $0$ | symmetric | $N_{xz}=\ell_xr_z$ |
| $W_{yx}$ | vector, vector | $0$ | symmetric | $N_{yx}=\ell_yr_x$ |
| $W_{yy}$ | vector, vector | $0$ | symmetric | $N_{yy}=\ell_yr_y$ |
| $W_{yz}$ | vector, vector | $0$ | symmetric | $N_{yz}=\ell_yr_z$ |
| $W_{zx}$ | vector, vector | $0$ | symmetric | $N_{zx}=\ell_zr_x$ |
| $W_{zy}$ | vector, vector | $0$ | symmetric | $N_{zy}=\ell_zr_y$ |
| $W_{zz}$ | vector, vector | $0$ | symmetric | $N_{zz}=\ell_zr_z$ |

**Two corollaries read off the table, and both bases use both.**

**1. The trace cell is one word.** Exactly one of the sixteen has a trace, namely $W_{tt}$, the product of the two scalar units. **So "remove the trace" is not an operation on a sum: it is the deletion of a single word**, and $16-1=15$ is achieved by deleting the pair $(t,t)$ from the index list. That is why the count $15$ is the same in both bases and is not a coincidence: it is the number of index pairs left after the scalar pair is dropped, and that is the same thing as the number of cells of the $4\times4$ grid after the corner is dropped.

**2. The $6+9$ split is the count of scalar indices.** The fifteen remaining words split by how many of their two indices are the scalar unit:

| scalar indices | count | words | symmetry | generator must be |
| --- | --- | --- | --- | --- |
| one | $6$ | $W_{ta}=r_a$, $W_{at}=\ell_a$ | real antisymmetric | anti-Hermitian already |
| none | $9$ | $W_{jk}=N_{jk}$ | real symmetric | multiply by $i$ |

**The factor $i$ is therefore forced and not chosen.** Every generator of $\mathfrak{su}(4)$ is anti-Hermitian. A real antisymmetric matrix is anti-Hermitian as it stands, and a real symmetric one is Hermitian, so it must be multiplied by $i$ to enter the algebra. **The $6+9$ split and the $i$ are shared by both bases**, and they are the only two steps that neither base is free to make differently. Everything that distinguishes the two bases happens inside the two summands.

## The Maths Base: The Fifteen Words Taken as They Are

**The construction, in two rules and no arithmetic.**

**Rule M1 (the six).** Take the six words with one scalar index, unchanged:
$$
\ell_a=W_{at},\qquad r_a=W_{ta},\qquad a=x,y,z .
$$
**Rule M2 (the nine).** Take the nine words with both indices vector, multiplied by $i$:
$$
iN_{jk}=i\,W_{jk}=i\,\ell_jr_k,\qquad j,k=x,y,z .
$$
**Nothing is added, subtracted, halved or rescaled.** The maths fifteen is the word list with one factor of $i$ on the second half, and that is the whole construction. **A reader who wants to know where $\ell_x$ comes from is answered by three words: left multiplication by $\vec e_x$, read in the axis-free frame.**

**The nine products, written out.** The six real ones are the arrays of §*The Raw Material*, since $W_{at}=\ell_a$ and $W_{ta}=r_a$; only the nine products are new.

$$
N_{xx}=\ell_xr_x=\begin{pmatrix}-1&0&0&0\\0&-1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix}
$$
$$
N_{xy}=\ell_xr_y=\begin{pmatrix}0&0&0&1\\0&0&-1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix}
$$
$$
N_{xz}=\ell_xr_z=\begin{pmatrix}0&0&-1&0\\0&0&0&-1\\-1&0&0&0\\0&-1&0&0\end{pmatrix}
$$
$$
N_{yx}=\ell_yr_x=\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&-1&0&0\\-1&0&0&0\end{pmatrix}
$$
$$
N_{yy}=\ell_yr_y=\begin{pmatrix}-1&0&0&0\\0&1&0&0\\0&0&-1&0\\0&0&0&1\end{pmatrix}
$$
$$
N_{yz}=\ell_yr_z=\begin{pmatrix}0&1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&-1&0\end{pmatrix}
$$
$$
N_{zx}=\ell_zr_x=\begin{pmatrix}0&0&1&0\\0&0&0&-1\\1&0&0&0\\0&-1&0&0\end{pmatrix}
$$
$$
N_{zy}=\ell_zr_y=\begin{pmatrix}0&-1&0&0\\-1&0&0&0\\0&0&0&-1\\0&0&-1&0\end{pmatrix}
$$
$$
N_{zz}=\ell_zr_z=\begin{pmatrix}-1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&-1\end{pmatrix}
$$
**Each of the nine is a signed permutation matrix** and each is symmetric, as the table of §*The Sixteen Words* said. **The nine are the products and nothing else**: $N_{xx}$ is left-by-$x$ followed by right-by-$x$, and a reader can recompute it from the two arrays of §*The Raw Material* in one line.

**Why this base is orthonormal.** The words are orthogonal with norm $4$, and the only change made is the factor $i$ on nine of them, of modulus one. So
$$
\operatorname{tr}\bigl(G_aG_b\bigr)=-4\,\delta_{ab},\qquad a,b=1,\dots,15,
$$
with the minus from $i^2$. **That is a property inherited from the words and not a design of the maths base**: any basis obtained from an orthogonal list by multiplying entries by phases is orthogonal, and this one happens to be the one that keeps every word whole.

**The cost, stated here and counted in §*What Each Construction Spends*.** A word moves four cells: $\ell_x$ moves the pairs $(t,x)$ and $(y,z)$. **Taking the words whole therefore means that no generator of the maths base is one cell wide**, and a reader looking for a single particle finds two planes in one array.

## The Physics Base: The Six Pairs, Sum and Difference

**The one step.** The physics base applies one operation to the word list, and it is applied to **pairs** of words rather than to single ones. For each of the six unordered index pairs $\{\mu,\nu\}$ take the two words of the pair and replace them by their half-sum and half-difference:
$$
P^{+}_{\mu\nu}:=\tfrac12\bigl(W_{\mu\nu}+W_{\nu\mu}\bigr),\qquad P^{-}_{\mu\nu}:=\tfrac12\bigl(W_{\mu\nu}-W_{\nu\mu}\bigr).
$$
**Why the operation works, in one paragraph.** By the structural fact of §*The Raw Material*, the two words of a pair are the same signed permutation and differ only in the signs of one of the two planes they move. **So the sum keeps the plane on which the two words agree and the difference keeps the plane on which they disagree, and both results are supported on that single plane.** That is the entire mechanism: a pair of four-cell words produces two two-cell arrays.

**The six pairs and their twelve outputs.** Each row is computed from the two words named in it. The sign of the difference is the orientation sign of the four indices $(\mu,\nu,\mu',\nu')$ against $(t,x,y,z)$, with $\{\mu',\nu'\}$ the complementary pair.

| pair | the two words | half-sum | half-difference |
| --- | --- | --- | --- |
| $\{t,x\}$ | $W_{tx}=r_x$, $W_{xt}=\ell_x$ | $-A_{tx}$ | $+A_{yz}$ |
| $\{t,y\}$ | $W_{ty}=r_y$, $W_{yt}=\ell_y$ | $-A_{ty}$ | $-A_{xz}$ |
| $\{t,z\}$ | $W_{tz}=r_z$, $W_{zt}=\ell_z$ | $-A_{tz}$ | $+A_{xy}$ |
| $\{x,y\}$ | $W_{xy}=N_{xy}$, $W_{yx}=N_{yx}$ | $-S_{xy}$ | $+S_{tz}$ |
| $\{x,z\}$ | $W_{xz}=N_{xz}$, $W_{zx}=N_{zx}$ | $-S_{xz}$ | $-S_{ty}$ |
| $\{y,z\}$ | $W_{yz}=N_{yz}$, $W_{zy}=N_{zy}$ | $-S_{yz}$ | $+S_{tx}$ |

**Read the third column as one sentence.** The half-sum is always **minus** the array on the pair's own two indices: the agreement of left and right multiplication on a pair of colours is the array on that pair. **Take the pair $\{t,a\}$: the agreement is the plane $\{t,a\}$, which is a leptoquark plane; the disagreement is the plane $\{b,c\}$, which is a colour plane.** Take the pair $\{b,c\}$: the agreement is the imaginary colour plane $iS_{bc}$ and the disagreement is the imaginary leptoquark plane $iS_{ta}$.

**The identity behind the six rows, in one display.**
$$
A_{ta}=-\tfrac12\bigl(W_{ta}+W_{at}\bigr),\qquad A_{bc}=+\tfrac12\bigl(W_{ta}-W_{at}\bigr),
$$
for $\{a,b,c\}=\{x,y,z\}$ cyclic, with the sign of the second as tabulated. **This is the sentence the model is built on**: the leptoquark plane is where left and right multiplication agree, and the colour plane is where they disagree.

**The three diagonals.** The diagonal words are single-index-pair objects $W_{jj}$, so they are not paired by the rule above; they are taken whole, in the sum and the two successive differences:
$$
iD=i\bigl(W_{xx}+W_{yy}+W_{zz}\bigr),\qquad d_2=\tfrac i2\bigl(W_{yy}-W_{xx}\bigr),\qquad d_3=\tfrac i2\bigl(W_{zz}-W_{yy}\bigr),
$$
with $D=\operatorname{diag}(-3,1,1,1)$ the real diagonal under $iD$. **The three carry the factor $i$ of the nine, for the reason the nine do**: $W_{jj}$ is real symmetric, so $iW_{jj}$ is anti-Hermitian and $W_{jj}$ is not. **The corner is the one array of the physics fifteen whose coefficients carry no half**, and that is visible in this display: no $\tfrac12$ appears in the sum that makes $iD$. Every other physics array, the twelve planes and the two colour diagonals, carries a half.

**Two worked arrays, from the words to the cell.**
$$
A_{tx}=-\tfrac12\bigl(W_{tx}+W_{xt}\bigr)=-\tfrac12\left[
\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}+\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix}
\right]=\begin{pmatrix}0&1&0&0\\-1&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix}
$$
$$
iS_{tz}=i\,\tfrac12\bigl(W_{xy}-W_{yx}\bigr)=i\,\tfrac12\left[
\begin{pmatrix}0&0&0&1\\0&0&-1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix}-\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&-1&0&0\\-1&0&0&0\end{pmatrix}
\right]=i\begin{pmatrix}0&0&0&1\\0&0&0&0\\0&0&0&0\\1&0&0&0\end{pmatrix}
$$
**The first display is the whole of the physics base in one example**: the two words of the pair $\{t,x\}$ agree on the plane $\{t,x\}$ and disagree on $\{y,z\}$, the sum kills the disagreement, and the survivor is one leptoquark plane. The second does the same on the imaginary side with the colours $\{x,y\}$.

**The count.** Six pairs give twelve arrays, the three diagonal words give three, and $12+3=15$. **The arithmetic of the construction is the arithmetic of the grid**: twelve off-diagonal planes and three diagonal arrays, which is the $15=6+6+3$ of the physics family list.

## What Each Construction Spends

**Both constructions are exact and both are reversible.** The change of basis between them, in both directions, is printed in [Two Bases of $\mathfrak{su}(4)$](structure-SU4-basis-comparison.html), and the composition is the identity on both sides. **What differs is what each spent to get there**, and the spending is visible in the coefficients.

| what the construction does | maths base | physics base |
| --- | --- | --- |
| words used per generator | one | one, or two |
| operations on the words | multiply nine of them by $i$ | pair them, then $\tfrac12$(sum), $\tfrac12$(difference) |
| coefficients over the words | $0,\pm1,\pm i$ | $0,\pm\tfrac12,\pm1,\pm i$ |
| arrays carrying a $\tfrac12$ | none | fourteen of fifteen |
| cells moved per generator | four | two |
| integral over the words | yes | one array only, $iD$ |
| orthonormal in the trace | yes, $-4\delta_{ab}$ | no, $-12$ on $iD$ and one cross term |

**The two lines that matter are the third and the fifth.** Because the maths base takes the words whole, its coefficient matrix over the words is a permutation matrix times phases, of determinant a unit, and the array lattice it generates is the word lattice itself. **Because the physics base halves, its coefficient matrix over the words has determinant**
$$
\bigl|\det C_{\text{words}\to\text{physics}}\bigr|=\frac{3}{256},
$$
which is the number met in the comparison article from the other side. **So the physics lattice is the finer of the two and the maths lattice the coarser**, and the ratio is the price of the halves.

**The price buys exactly one thing, and it is the thing the model needs.** Halving a sum of two four-cell words produces a two-cell array, and a two-cell array is one particle. **Fourteen halves buy fourteen particles and one corner**, and §*Which Construction Answers Which Question* states what that is worth.

## The Unique Property of the Physics Base

**The claim, with the hypothesis first.** Every step of both constructions is a choice, and the previous section priced each one. **One of them is not a matter of taste, and this section isolates it.** Fix the sixteen words. In each of the six pairs $\{\mu,\nu\}$ replace the two words by an invertible real combination of the two, and keep the three diagonal words as they are. **That is a four-parameter family of resolutions per pair, and the theorem is about all of them at once.**

**Theorem.** *The physics base is the unique member of that family in which every one of the twelve off-diagonal generators is supported on a single plane. It is equivalently the unique member in which the adjoint mass matrix is diagonal, and the two conditions are one condition.*

**The hypothesis is two hypotheses, and the theorem is empty without them.** The first is the sixteen words: the property is a statement about the grid $(t,x,y,z)$, and a rotation moves every plane off the grid, which §*What the Theorem Does Not Say* exhibits with an array. The second is the within-pair resolution: **taking the basis to be a resolution of pairs, rather than some other combination of the words, is a hypothesis and not a consequence.** The one-plane demand alone does not single out the physics base, and §*What the Theorem Does Not Say* gives four words, drawn from two pairs, whose combination is one-plane and is in neither base. **Inside those two, the four-parameter family in each pair collapses to one point, and this section computes why.**

### The Pair Lemma: Why the Halves Are Forced

**The two words of a pair are the sum and the difference of two plane parts.** By §*The Raw Material* the two words of a pair are one signed permutation, so each is supported on the same two planes; call their plane parts $X$ and $Y$. The two words differ in the signs of exactly one of the two planes, so
$$
W_{\mu\nu}=X+Y,\qquad W_{\nu\mu}=X-Y .
$$
**The pair $\{t,x\}$, in full, because the indices are what a reader trips on.**
$$
W_{tx}=r_x=-A_{tx}+A_{yz},\qquad W_{xt}=\ell_x=-A_{tx}-A_{yz},
$$
that is, with $X=-A_{tx}$ and $Y=+A_{yz}$,
$$
W_{tx}=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix},\qquad W_{xt}=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix}.
$$
**The second pair, where the two words differ on the other side.** With $N_{xy}=\ell_xr_y$,
$$
W_{xy}=N_{xy}=+S_{tz}-S_{xy},\qquad W_{yx}=N_{yx}=-S_{tz}-S_{xy},
$$
so here $X=-S_{xy}$ and $Y=+S_{tz}$: **the agreement of the two words is the colour plane and the disagreement is the leptoquark plane**, the opposite assignment to the pair $\{t,x\}$, and that reversal is the whole of the difference between the two block shapes below.

**The inverse of the sum and difference is the Hadamard matrix.** Solving the two equations,
$$
X=\tfrac12\bigl(W_{\mu\nu}+W_{\nu\mu}\bigr),\qquad Y=\tfrac12\bigl(W_{\mu\nu}-W_{\nu\mu}\bigr),\qquad
a\,W_{\mu\nu}+b\,W_{\nu\mu}=(a+b)\,X+(a-b)\,Y .
$$
**So a combination of a pair is supported on one plane exactly when $a=\pm b$**, on $X$ when $a=b$ and on $Y$ when $a=-b$, and there is no third case: the demand is one of the two linear equations $a-b=0$, $a+b=0$, and their solutions are the two eigenlines of the $2\times2$ Hadamard. **The halves are not a convention here; they are the inverse of $\begin{pmatrix}1&1\\1&-1\end{pmatrix}$, and any other coefficient leaves both planes alive.**

**Worked, with a wrong coefficient.**
$$
\tfrac12\bigl(W_{tx}+W_{xt}\bigr)=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix}=-A_{tx},\qquad
\tfrac12\bigl(W_{tx}-W_{xt}\bigr)=\begin{pmatrix}0&0&0&0\\0&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}=A_{yz},
$$
$$
2\,W_{tx}+W_{xt}=-3A_{tx}+A_{yz}=\begin{pmatrix}0&-3&0&0\\3&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}.
$$
**Two cells, two cells, four cells.** The third array moves the leptoquark plane with weight three and the colour plane with weight one, so it is in both planes at once and a reader cannot say which cell it belongs to. **That is the failure the physics base is built to avoid: a generator that is in two planes at once.**

**Checked exhaustively.** On coefficients in $\{-4,\dots,4\}$ for all six pairs, the number of non-zero entries of $aW_{\mu\nu}+bW_{\nu\mu}$ is two exactly when $|a|=|b|$ and four otherwise: **$480$ combinations, no exception**, and the same statement holds with the two words of a pair exchanged.

### The Pair Block of the Mass Matrix Is Rank One

**Setup.** The adjoint mass matrix of §*The Mass Test* of the companion article is
$$
M^{2}_{ab}=\operatorname{Re}\operatorname{tr}\bigl([T_a,\Xi]^{\dagger}[T_b,\Xi]\bigr),\qquad \Xi=v\,iD,\qquad \mu^{2}:=32\,v^{2},
$$
and its entries are the traces of products of commutators with the corner. **The first computation to do is the commutator of one word with $iD$, because everything follows from it.**

**The commutator of a word is supported on its $t$-plane.** $iD$ is $-3i$ on the lepton line and $i$ on each colour, so $[\cdot,iD]$ sees only the cells that join the lepton line to a colour. For the pair $\{t,x\}$,
$$
[A_{tx},iD]=4i\,S_{tx},\qquad [A_{yz},iD]=0,\qquad\Longrightarrow\qquad
[r_x,iD]=[\ell_x,iD]=-4i\,S_{tx},
$$
and the two words of the pair have **the same** commutator, because they differ only in the colour plane, which $iD$ does not see. **A pair whose words have equal commutators therefore has a block of ones:**
$$
M^{2}\big|_{\{t,x\}}=\mu^{2}\begin{pmatrix}1&1\\1&1\end{pmatrix},
$$
the entry computed as $\operatorname{Re}\operatorname{tr}((-4iS_{tx})^{\dagger}(-4iS_{tx}))=16\operatorname{tr}(S_{tx}^{2})=32$.

**The colour pairs are the other case, and the sign is the sign of the disagreement.** For the pair $\{x,y\}$,
$$
[S_{xy},iD]=0,\qquad [N_{xy},iD]=+4i\,A_{tz},\qquad [N_{yx},iD]=-4i\,A_{tz},
$$
because here it is the leptoquark plane that carries the opposite sign in the two words. **So the two words have opposite commutators and the block has the sign off the diagonal:**
$$
M^{2}\big|_{\{x,y\}}=\mu^{2}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
$$
**All six blocks, in one display.** With $s$ the sign with which the two words of the pair agree on their commutator,
$$
M^{2}\big|_{\{\mu,\nu\}}=\mu^{2}\begin{pmatrix}1&s\\ s&1\end{pmatrix},\qquad
s=+1\ \text{ for }\ \{\mu,\nu\}=\{t,a\},\qquad s=-1\ \text{ for }\ \{\mu,\nu\}=\{b,c\}.
$$
**Every one of the six blocks is rank one.** It has determinant zero and trace $2\mu^{2}$, so it has a kernel line and one non-zero eigenline, and both are named by the same two vectors in every pair:
$$
\begin{pmatrix}1&s\\ s&1\end{pmatrix}\begin{pmatrix}1\\ s\end{pmatrix}=2\begin{pmatrix}1\\ s\end{pmatrix},\qquad
\begin{pmatrix}1&s\\ s&1\end{pmatrix}\begin{pmatrix}1\\ -s\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}.
$$
**The eigenline $(1,s)$ is the half-sum and the kernel line $(1,-s)$ is the half-difference**, which are the two one-plane arrays of the pair lemma. **The mass matrix therefore has exactly the same preferred directions as the one-plane condition, and that is the theorem.**

**The six pairs, the sign, and which of the two is heavy.**

| pair | $s$ | the eigenline $(1,s)$ | mass | the kernel line $(1,-s)$ | mass |
| --- | --- | --- | --- | --- | --- |
| $\{t,x\}$ | $+1$ | $-A_{tx}$ | $\mu^2$ | $A_{yz}$ | $0$ |
| $\{t,y\}$ | $+1$ | $-A_{ty}$ | $\mu^2$ | $-A_{xz}$ | $0$ |
| $\{t,z\}$ | $+1$ | $-A_{tz}$ | $\mu^2$ | $A_{xy}$ | $0$ |
| $\{x,y\}$ | $-1$ | $+S_{tz}$ | $\mu^2$ | $-S_{xy}$ | $0$ |
| $\{x,z\}$ | $-1$ | $-S_{ty}$ | $\mu^2$ | $-S_{xz}$ | $0$ |
| $\{y,z\}$ | $-1$ | $+S_{tx}$ | $\mu^2$ | $-S_{yz}$ | $0$ |

**Read the mass columns.** For the three pairs through $t$ the heavy member is the half-sum and for the three colour pairs it is the half-difference; **in both cases the heavy member is the one supported on the leptoquark plane, and the massless member is the one supported on the colour plane.** No pair is mixed, in either case.

### The Adjoint Mass Matrix in the Physics Base

**In the ordering $A_{tx},A_{ty},A_{tz},A_{xy},A_{xz},A_{yz},iS_{tx},iS_{ty},iS_{tz},iS_{xy},iS_{xz},iS_{yz},iD,d_2,d_3$, the fifteen-by-fifteen array is**
$$
M^{2}_{\text{phys}}=\begin{pmatrix}\mu^{2}&0&0&0&0&0&0&0&0&0&0&0&0&0&0\\0&\mu^{2}&0&0&0&0&0&0&0&0&0&0&0&0&0\\0&0&\mu^{2}&0&0&0&0&0&0&0&0&0&0&0&0\\0&0&0&0&0&0&0&0&0&0&0&0&0&0&0\\0&0&0&0&0&0&0&0&0&0&0&0&0&0&0\\0&0&0&0&0&0&0&0&0&0&0&0&0&0&0\\0&0&0&0&0&0&\mu^{2}&0&0&0&0&0&0&0&0\\0&0&0&0&0&0&0&\mu^{2}&0&0&0&0&0&0&0\\0&0&0&0&0&0&0&0&\mu^{2}&0&0&0&0&0&0\\0&0&0&0&0&0&0&0&0&0&0&0&0&0&0\\0&0&0&0&0&0&0&0&0&0&0&0&0&0&0\\0&0&0&0&0&0&0&0&0&0&0&0&0&0&0\\0&0&0&0&0&0&0&0&0&0&0&0&0&0&0\\0&0&0&0&0&0&0&0&0&0&0&0&0&0&0\\0&0&0&0&0&0&0&0&0&0&0&0&0&0&0\end{pmatrix}.
$$
**Six entries, on the diagonal, and nothing else.** The six are the leptoquark sextet: the three real planes $A_{ta}$ and the three imaginary planes $iS_{ta}$, each with mass $\mu^{2}$. **The nine zeros are the massless nine**: the six colour planes, the two colour diagonals and the corner. **The corner is zero because it is the vacuum itself**, $[iD,iD]=0$, which is the array statement that $B-L$ is unbroken at this step. **And there is no off-diagonal entry anywhere**, which is the sentence the previous four displays were for: *no pair mixes, so no array is half of one particle and half of another.*

### The Adjoint Mass Matrix in the Maths Base

**The same operator, in the ordering $\ell_x,\ell_y,\ell_z,r_x,r_y,r_z,iN_{xx},iN_{xy},iN_{xz},iN_{yx},iN_{yy},iN_{yz},iN_{zx},iN_{zy},iN_{zz}$, is**
$$
M^{2}_{\text{maths}}=\begin{pmatrix}\mu^{2}&0&0&\mu^{2}&0&0&0&0&0&0&0&0&0&0&0\\0&\mu^{2}&0&0&\mu^{2}&0&0&0&0&0&0&0&0&0&0\\0&0&\mu^{2}&0&0&\mu^{2}&0&0&0&0&0&0&0&0&0\\\mu^{2}&0&0&\mu^{2}&0&0&0&0&0&0&0&0&0&0&0\\0&\mu^{2}&0&0&\mu^{2}&0&0&0&0&0&0&0&0&0&0\\0&0&\mu^{2}&0&0&\mu^{2}&0&0&0&0&0&0&0&0&0\\0&0&0&0&0&0&0&0&0&0&0&0&0&0&0\\0&0&0&0&0&0&0&\mu^{2}&0&-\mu^{2}&0&0&0&0&0\\0&0&0&0&0&0&0&0&\mu^{2}&0&0&0&-\mu^{2}&0&0\\0&0&0&0&0&0&0&-\mu^{2}&0&\mu^{2}&0&0&0&0&0\\0&0&0&0&0&0&0&0&0&0&0&0&0&0&0\\0&0&0&0&0&0&0&0&0&0&0&\mu^{2}&0&-\mu^{2}&0\\0&0&0&0&0&0&0&0&-\mu^{2}&0&0&0&\mu^{2}&0&0\\0&0&0&0&0&0&0&0&0&0&0&-\mu^{2}&0&\mu^{2}&0\\0&0&0&0&0&0&0&0&0&0&0&0&0&0&0\end{pmatrix}.
$$
**Twenty-four entries, six rank-one blocks, and twelve of them on the diagonal — two in each block, which is what makes the block rank one rather than diagonal.** The three blocks on $(\ell_a,r_a)$ are copies of $\begin{pmatrix}1&1\\1&1\end{pmatrix}$; the three on $(iN_{bc},iN_{cb})$ are copies of $\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$; and the three diagonal products $iN_{xx},iN_{yy},iN_{zz}$ carry nothing, because a diagonal array commutes with the corner. **Only those three of the fifteen are eigenvectors of the array**, as §*The Mass Test* of the companion states and this display shows: the block coefficient is $\mu^{2}$, so no off-diagonal word of the maths base is an eigenvector; **the eigenvectors are $\ell_a\pm r_a$ and $iN_{bc}\pm iN_{cb}$**, twelve of them, plus the three diagonal words.

**The one number that differs between the two displays is the Gram factor and nothing else.** The array eigenvalues are $\mu^{2}$ six times in the physics base and $2\mu^{2}$ six times in the maths base, because the two arrays have different normalisations, $\operatorname{tr}(T^{2})=-2$ against $\operatorname{tr}(G^{2})=-4$. **Raise the index with the Gram matrix and the two spectra agree exactly**, which is why the physical masses do not depend on the choice and only the reading does.

### The Two-by-Two Case, Done by Hand

**One pair, the whole theorem, no indices left implicit.** For $\{\mu,\nu\}$ the block in the word basis is $\mu^{2}\begin{pmatrix}1&s\\ s&1\end{pmatrix}$, and the resolution is the congruence by
$$
H=\frac12\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad H^{\mathsf T}H=\frac12\mathrm I_2,\qquad
H^{\mathsf T}\begin{pmatrix}1&s\\ s&1\end{pmatrix}H=\begin{cases}\begin{pmatrix}1&0\\0&0\end{pmatrix},&s=+1,\\[2pt]\begin{pmatrix}0&0\\0&1\end{pmatrix},&s=-1.\end{cases}
$$
**Two things to notice.** The transformation is its own inverse up to the factor $\tfrac12$, which is the Hadamard matrix being symmetric and orthogonal: **that is why the physics arrays are the averages and not twice the averages.** And the diagonalised block has one entry equal to $\mu^{2}$ and one equal to zero, **so the pair contributes exactly one massive direction and exactly one massless direction, whichever pair it is.** Six pairs, six massive directions, six massless ones, and the fifteen split as $6+9$ with the three diagonals adding to the massless nine.

**The mixed array, in this language.** The array at the half-way point of the pair, $\tfrac12\bigl(W_{\mu\nu}+W_{\nu\mu}\bigr)$, has mass $\mu^{2}$; the array at the orthogonal direction has mass $0$. **Any other combination, for instance $W_{\mu\nu}$ itself, is the sum of a massive and a massless array in equal parts** — and that is not a statement about a particle, it is a statement about a bookkeeping choice, which is why the maths base is the wrong book for the spectrum.

### Why One Plane Implies a Diagonal Mass Matrix

**The implication is a chain of four identities, and it runs in both directions.**

**1.** A word is the sum of its two plane parts, and its commutator with $iD$ keeps only the part that touches the lepton line.
**2.** So for a combination $v=(a,b)$ of a pair, $[\cdot,iD]=(a+b)\,[X,iD]$, and the block entry between two combinations $v,v'$ is
$$
M^{2}(v,v')=\mu^{2}\,(a+b)(a'+b').
$$
**3.** Diagonal in a basis $\{v,v'\}$ therefore means $(a+b)(a'+b')=0$, which for a basis — both vectors non-zero — means that each of the two satisfies $a+b=0$ or $a-b=0$.
**4.** Those two equations are $|a|=|b|$, which by the pair lemma is the one-plane condition.
**So one plane, eigenline and diagonal are three names for one condition, and the theorem's two forms are one form.** The direction of causation matters and the corpus states it in this order: **the one-plane condition is the cause and the diagonal matrix is the effect.** The factor $\tfrac12$ was not chosen to diagonalise $M^{2}$; it was chosen to resolve the pair, and the diagonalisation follows from it.

### The Two Bases Are Each the Unique Solution of One Demand

**The maths base has its own uniqueness, and it is the mirror image of this one.** Among the same resolutions, it is the unique one in which every array is a single word. **From that one demand follow its three virtues**: integral entries, because a word is a signed permutation; the orthonormal Gram $-4\delta_{ab}$, because the words are orthogonal; and the compact weak triples, because $\ell_a$ and $r_a$ are words. **The physics base buys none of those and buys the planes.**

**The kinetic term cannot break the tie, and this is worth saying precisely.** The connection kinetic term is the trace form, and in the maths base it reads $-\tfrac14\sum_a F^{a}F^{a}$ with no cross term because $\operatorname{tr}(G_aG_b)=-4\delta_{ab}$. **But $-4\delta_{ab}$ holds in every orthonormal basis of the fifteen, and there are as many of those as there are orthogonal matrices of order fifteen.** The kinetic form is a multiple of the identity on $\mathfrak{su}(4)$, so it has no preferred basis and cannot have one: **an operator that is a multiple of the identity names no direction, and a basis chosen to diagonalise it is chosen for no reason at all.**

**The mass form is the one that names directions.** It has two eigenvalues and is not a multiple of the identity, so it distinguishes; but it is degenerate, $\mu^{2}$ six times and $0$ nine times, so on its own it still does not name a basis. **What names the physics base is the conjunction**: the pair structure of the words, which fixes the six two-dimensional blocks, and the mass form, which fixes one direction inside each block. **The intersection of the two demands is a single point, and that point is the basis this note has been building.**

### What the Theorem Does Not Say

**1. It does not say the physics base is the only one-plane basis of $\mathfrak{su}(4)$.** Conjugation moves the grid. Rotate the colours $x,y$ by $\theta$ and conjugate $A_{tx}$:
$$
R(\theta)\,A_{tx}\,R(\theta)^{\mathsf T}=\begin{pmatrix}0&0.955&0.296&0\\-0.955&0&0&0\\-0.296&0&0&0\\0&0&0&0\end{pmatrix},\qquad \theta=0.3,
$$
which has four cells on the two coordinate planes $\{t,x\}$ and $\{t,y\}$, and is **one** plane in the rotated frame: it is $A_{t,x'}$ with $x'=\cos\theta\,x+\sin\theta\,y$. **The array is a single plane generator all the same, and it is not a coordinate plane**, which is why the word 'unique' needs the grid. The physics base is not unique among bases of the algebra; **it is unique among bases of the algebra that are built from the sixteen words without leaving the grid**, and that is the only sense in which the corpus needs the word.


**2. It does not say that the one-plane demand alone picks the physics base.** A single cell is supported on one plane, so the demand is satisfied by the matrix units, and **four words from two complementary pairs reach one**:
$$
2E_{xt}=\tfrac12\bigl(W_{tx}+W_{xt}\bigr)+\tfrac12\bigl(W_{yz}-W_{zy}\bigr).
$$
**Multiply by $i$ and the array is traceless, anti-Hermitian and one-plane, and it is in neither base.** So the one-plane demand is necessary and not sufficient. **What is true, and checked, is that no combination of two or three words drawn from different pairs is one-plane at all**: the pair is the smallest group of words that resolves, because the two words of a pair are the only two words that share a support and differ in exactly one of the two planes. **The sufficient statement is the one-plane demand applied inside each pair, one pair at a time, which is the theorem's hypothesis**; without that restriction the solution set is much larger, and its extreme member is the basis of the twelve matrix units $iE_{jk}$, each of which is one cell and therefore one plane.


**3. It says nothing about the three diagonals.** $iD,d_2,d_3$ are single-cell diagonal arrays in the word list already, so the one-plane condition is satisfied by them automatically and by every resolution of them. Both bases put all three at mass zero, and both bases print them; **the uniqueness statement is about the twelve off-diagonal generators, and the three diagonals are inherited rather than chosen.**


**4. It is a statement about directions, not about normalisation.** $2A_{tx}$ and $-7A_{yz}$ are one-plane arrays too, so the resolution is unique only up to a scale in each pair. **The scale $\tfrac12$ is fixed by a further demand**: that the arrays be the matrices $A_{jk}$ and $iS_{jk}$ with entries $\pm1$ and $\pm i$, which is the Hadamard inverse of the pair and the reason the physics Gram is $-2$ and not $-8$. **A reader who wants the arrays to be the matrix units gets $\tfrac12$ from that, and does not get it from the mass matrix.**

**5. It is a statement about the printed array, and the operator statement is slightly weaker.** "$M^{2}$ is diagonal" is a statement about the fifteen-by-fifteen array of entries $M^{2}_{ab}$. To read it as an operator one raises an index with the Gram matrix, and in the physics base the Gram is $-2$ twelve times, $-12$ on $iD$, with the one off-diagonal entry $\operatorname{tr}(d_2d_3)=+1$. **That entry mixes $d_2$ with $d_3$ and nothing else, and it sits inside the zero block**, so the operator's eigenvectors are $d_2\pm d_3$ rather than $d_2$ and $d_3$ — and every direction in that block has mass zero either way. **No generator changes side, and the six massive arrays of the physics base are eigenvectors of the operator as well as of the array.**

### The Unique Property: Hypothesis and Consequence

**The sentence, in the form the corpus can defend.**

> **The physics base is the unique basis of $\mathfrak{su}(4)$ obtainable from the sixteen axis-free words by resolving each of the six pairs, in which every off-diagonal generator is supported on a single plane; and it is the same basis, by the same uniqueness, in which the adjoint mass matrix with vacuum $\Xi=v\,iD$ is diagonal.**

**The mechanism, in one sentence.** The two words of a pair have commutators with $iD$ that are equal or opposite, so the pair's mass block is $\mu^{2}\begin{pmatrix}1&s\\ s&1\end{pmatrix}$, whose eigenlines are the half-sum and the half-difference — **which are exactly the two arrays of the pair that live on one plane; so separating the planes and diagonalising the mass are one act.**

**And the contrast, in one sentence.** The maths base is the eigenbasis of the kinetic term, which is a multiple of the identity and therefore prefers nothing; the physics base is the eigenbasis of the mass term, **which prefers the leptoquark planes over the colour planes, and the leptoquark planes are the particles.**

### The Checks for This Section

| check | result |
| --- | --- |
| $\mu^{2}=32\,v^{2}$ is the one non-zero entry | exact |
| the physics mass matrix is diagonal | yes, six entries, no off-diagonal |
| its diagonal is $\mu^{2}$ six times and $0$ nine times | exact |
| the maths mass matrix has twenty-four non-zero entries | yes, six rank-one blocks |
| array eigenvalues: physics / maths | $\mu^{2}$ six / $2\mu^{2}$ six |
| operator spectra after raising the index with the Gram | equal in both bases |
| each pair block is rank one | $6/6$ |
| the block is $\mu^{2}\begin{pmatrix}1&s\\ s&1\end{pmatrix}$, $s=+1$ on the $t$-pairs | $3/3$ |
| and $s=-1$ on the three colour pairs | $3/3$ |
| $aW+bW'$ is one-plane exactly when $|a|=|b|$ | $480/480$ |
| $\tfrac12(W+W')$ and $\tfrac12(W-W')$ are both one-plane | $6/6$ |
| $[r_x,iD]=[\ell_x,iD]=-4iS_{tx}$ | exact |
| $[N_{xy},iD]=-[N_{yx},iD]=+4iA_{tz}$ | exact |
| $H^{\mathsf T}M^{2}H$ is diagonal in each pair | $6/6$ |
| $2E_{xt}=\tfrac12(W_{tx}+W_{xt})+\tfrac12(W_{yz}-W_{zy})$, one-plane and in neither base | exact |
| no two- or three-word cross-pair combination is one-plane | $0$ found |
| a rotation of $A_{tx}$ gives a four-cell array on non-coordinate planes | exact |


## Which Construction Answers Which Question

**The maths construction answers "which word is this?"** A generator of the maths base is a single word of the frame, so it names an operation: left multiplication, right multiplication, or one product of the two. **That is the natural question for the algebra**, and it is why the six weak generators, which *are* one-sided multiplications, sit in this base as single arrays: $T^{L}_{a}=\tfrac12\ell_a=\tfrac12 W_{at}$ and $T^{R}_{a}=\tfrac12 r_a=\tfrac12 W_{ta}$, one word each.

**The physics construction answers "which cell is this?"** A generator of the physics base is a half-sum of the two words of one pair, and the half-sum is supported on one plane. **That is the natural question for the model**, whose content is a $4\times4$ grid with a name in every cell, and it is why the physics base is the one in which the mass matrix, the $B-L$ corner and the leptoquark/colour split are read off the arrays rather than computed from them.

**Neither construction is the correct one.** The words are the algebra's own objects and the planes are the model's own objects, and both sets are obtained from the same eight arrays by steps that no one is free to skip: **the deletion of $W_{tt}$ and the factor $i$ are forced, and only the pairing of the six pairs is a choice.** That choice is the whole of the difference between the two bases, **and the previous section shows that it is not a free one either: inside a pair the resolution is forced, by the one-plane condition and by the mass matrix, which are one condition.**

**One sentence to carry away.** The maths base is the word list, and the physics base is the word list with every pair of words resolved into its agreement and its disagreement; the agreement of a pair is a plane of the model and the disagreement is the complementary plane, which is why the same sixteen products produce one base of factors and one base of particles.

## The Checks

Each line is recomputed on the printed entries, with the quartet ordered $(t,x,y,z)$.

| check | result |
| --- | --- |
| $L_{\mathrm{axf},e_t}=R_{\mathrm{axf},e_t}=\mathrm I_4$ | exact |
| all eight axis-free arrays are signed permutations of determinant $+1$ | $8/8$ |
| the sixteen words are independent, rank $16$ | $16$ |
| $\operatorname{tr}(W^{\mathsf T}W')=4\delta$ on all $256$ pairs | exact |
| words with a non-zero trace | $1$ of $16$, namely $W_{tt}$ |
| the six words with one scalar index are antisymmetric | $6/6$ |
| the nine words with no scalar index are symmetric | $9/9$ |
| $W_{at}=\ell_a$, $W_{ta}=r_a$ | $6/6$ |
| the two words of a pair share one signed permutation | $6/6$ |
| $\tfrac12(W_{\mu\nu}+W_{\nu\mu})=-$ the array on $\{\mu,\nu\}$ | $6/6$ |
| $\tfrac12(W_{\mu\nu}-W_{\nu\mu})=\pm$ the array on the complement | $6/6$ |
| $i(W_{xx}+W_{yy}+W_{zz})=iD$ | exact |
| $\tfrac i2(W_{yy}-W_{xx})=d_2$, $\tfrac i2(W_{zz}-W_{yy})=d_3$ | exact |
| the physics fifteen over the words has coefficients in $\{0,\pm\tfrac12,1\}$ | exact |
| physics arrays carrying a $\tfrac12$ | $14$ of $15$ |
| $\lvert\det C_{\text{words}\to\text{physics}}\rvert$ | $3/256$ |
| the twelve planes are supported on two entries each | $12/12$ |
| every word is supported on four entries | $16/16$ |
| the six pairs realise three signed permutations, each shared with its complement | $3$, $2$ each |
| the maths fifteen and the $i$ times the nine are anti-Hermitian | $15/15$ |

## Summary of Notation

| symbol | what it is |
| --- | --- |
| $L_{\mathrm{axf}}(\tilde Q)$, $R_{\mathrm{axf}}(\tilde Q)$ | the axis-free left and right matrices, columns read off multiplication by the four units |
| $\ell_a=L_{\mathrm{axf},\vec e_a}$, $r_a=R_{\mathrm{axf},\vec e_a}$ | the six arrays of the three vector units |
| $W_{\mu\nu}=L_{\mathrm{axf},e_\mu}R_{\mathrm{axf},e_\nu}$ | a word: one left array times one right array |
| $N_{jk}=\ell_jr_k=W_{jk}$ | the nine words with both indices vector |
| $P^{\pm}_{\mu\nu}=\tfrac12(W_{\mu\nu}\pm W_{\nu\mu})$ | the half-sum and half-difference of a pair of words |
| $E_{jk}$ | the matrix unit of $\mathbb{C}^4$ in the order $(t,x,y,z)$ |
| $A_{jk}=E_{jk}-E_{kj}$ | a real plane |
| $iS_{jk}=i(E_{jk}+E_{kj})$ | an imaginary plane |
| $iD$, $d_2$, $d_3$ | the corner and the two colour diagonals |
| $\{\mu',\nu'\}$ | the pair complementary to $\{\mu,\nu\}$ in $\{t,x,y,z\}$ |

## Further Reading

- [Two Bases of $\mathfrak{su}(4)$](structure-SU4-basis-comparison.html). The thirty arrays, and the change of basis in both directions.
- [The Anti-Hermitian Derivations of $M_4(\mathbb{C})$ as $\mathfrak{su}(4)$](../../articles_maths/the-anti-hermitian-derivations-of-m4c-as-su4.html). The maths fifteen, its brackets and its rotors.
- [Construction of the AXF Matrices of the Fifteen Generators](../../articles_physics/construction-of-the-axf-matrices-of-the-fifteen-generators.html). The physics fifteen and the six halves.
- [Matrix Representations and Conventions](../../articles_maths/matrix-representations-conventions.html). The definitions of $L_{\mathrm{axf}}$ and $R_{\mathrm{axf}}$.
- [$M_4(\mathbb{C})$ Axis-Free Representation](../../articles_maths/m4c-axis-free-representation.html). The same arrays, printed with the rest of the axis-free family.

