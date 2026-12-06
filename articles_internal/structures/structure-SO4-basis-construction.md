# __The Basis of $\mathfrak{so}(4)$ and the Basis of $\mathfrak{su}(4)$: One Six-Dimensional Space in Two Bases, and Where the Other Nine Sit__

## Introduction

**The question.** The standard basis of $\mathfrak{so}(4)$ is the six planes $A_{jk}=E_{jk}-E_{kj}$. The corpus prints six halves $T^{L}_{a}$, $T^{R}_{a}$ beside fifteen generators. **Which of our arrays are $\mathfrak{so}(4)$, and how does the standard basis relate to the one we print?**

**The answer in three lines.**

- Our six halves and the six planes are the **same six-dimensional space**, written in two bases. Nothing is added and nothing is missing.
- The change of basis is a three-block **Hadamard transform**: it pairs each lepton–colour plane with its Hodge dual colour–colour plane, and takes sum and difference. That is the **self-dual / anti-self-dual** split of $\mathfrak{so}(4)$.
- The other nine of the fifteen are **not** in $\mathfrak{so}(4)$. They form the complement $\mathfrak p$ in $\mathfrak{su}(4)=\mathfrak{so}(4)\oplus\mathfrak p$, and $\mathfrak p$ is **not** a subalgebra.

**What this note adds to the corpus.** *Construction of the AXF Matrices* proves each piece separately: that the left triple spans the self-dual three-space, that the right triple spans the anti-self-dual one, and that $\mathfrak{so}(4)=\mathfrak{su}(2)_{+}\oplus\mathfrak{su}(2)_{-}$. **This note puts the six in one place** and adds four things:

- the explicit change of basis, in both directions, with the signs;
- the $6\times6$ matrix, and why it is its own inverse;
- the placement of every printed array against the split $\mathfrak{so}(4)\oplus\mathfrak p$;
- the precise statement of what the inclusion $\mathfrak{so}(4)\subset\mathfrak{su}(4)$ licenses and what it forbids.

## The Two Algebras, and the Inclusion

**Both definitions, side by side.**
$$
\mathfrak{so}(4)=\{X\in M_4(\mathbb R):X^{\mathsf T}=-X\},\qquad
\mathfrak{su}(4)=\{X\in M_4(\mathbb C):X^{\dagger}=-X,\ \operatorname{tr}X=0\}.
$$
**The dimensions.** $\mathfrak{so}(4)$ has $\binom42=6$. The antisymmetry fixes the diagonal to zero and makes the six upper entries free. $\mathfrak{su}(4)$ has $4^{2}-1=15$.

**The inclusion is immediate.** A real antisymmetric matrix is anti-Hermitian, $X^{\dagger}=X^{\mathsf T}=-X$, and traceless because its diagonal vanishes. So
$$
\mathfrak{so}(4)\subset\mathfrak{su}(4)
$$
as a subalgebra, and the question is not whether it sits inside but **which of our arrays span it**.

**The six planes, in the corpus's order.** The quartet is ordered $(e_t,\vec e_x,\vec e_y,\vec e_z)$, and the six planes fall into two blocks of three:

| block | planes | what a rotation in the plane does |
| --- | --- | --- |
| lepton–colour | $A_{tx}$, $A_{ty}$, $A_{tz}$ | turns the lepton line into a colour line |
| colour–colour | $A_{xy}$, $A_{xz}$, $A_{yz}$ | turns one colour line into another |

**Each plane is two cells wide.** $A_{jk}$ carries $+1$ at $(j,k)$ and $-1$ at $(k,j)$, and zero in the other fourteen cells. **The six together are the whole of $\mathfrak{so}(4)$**, and the rank of the six is six.

## The Star, and the Two Halves

**The star.** Read an array as the two-form $\omega=\tfrac12\omega_{jk}\,dx^{j}\wedge dx^{k}$ with $\omega_{jk}=M_{jk}$, and fix the Euclidean star of $\mathbb R^4$ by
$$
\star(dt\wedge dx)=dy\wedge dz,\qquad \star(dt\wedge dy)=dz\wedge dx,\qquad \star(dt\wedge dz)=dx\wedge dy .
$$
**On two-forms $\star^{2}=+1$**, so its eigenvalues are $\pm1$ and the split below is a split into eigenspaces, not a complexification.

**What the star does to the six, one line each.**
$$
\star A_{tx}=A_{yz},\qquad \star A_{ty}=-A_{xz},\qquad \star A_{tz}=A_{xy},
$$
and the same three read backwards, since $\star^{2}=+1$. **The middle line carries a minus, and that minus is not a slip**: $\star(dt\wedge dy)=dz\wedge dx=-dx\wedge dz$. **So the star is not the cyclic map; it is the cyclic map with the middle sign flipped**,
$$
\star A_{ta}=\sigma_{a}A_{bc},\qquad \sigma_{x}=+1,\ \sigma_{y}=-1,\ \sigma_{z}=+1,
$$
with $(a,b,c)$ cyclic. **It pairs each lepton–colour plane with a colour–colour plane** and leaves no plane fixed.

**The two halves.** The $+1$ and $-1$ eigenspaces of $\star$ are three-dimensional each, and they are the two $\mathfrak{su}(2)$'s:
$$
\mathfrak{so}(4)=\Lambda^{2}_{+}\mathbb R^{4}\oplus\Lambda^{2}_{-}\mathbb R^{4}=\mathfrak{su}(2)_{+}\oplus\mathfrak{su}(2)_{-}.
$$
**Our names for them are $L$ and $R$.** That identification is the whole content of the next section.

## The Six, Constructed and Printed

**The construction is three lines, and every one of the six comes out of it.** The carrier has the ordered basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$, $e_t$ is the identity, and the three vector units multiply by
$$
\vec e_x\vec e_y=\vec e_z,\qquad \vec e_y\vec e_z=\vec e_x,\qquad \vec e_z\vec e_x=\vec e_y
$$
cyclically, with $\vec e_a^{2}=-e_t$ and $\vec e_b\vec e_a=-\vec e_a\vec e_b$ for $a\neq b$.

**Step 1: read the multiplication table by columns.** The axis-free left array of a unit is read by acting on the four units and writing each answer as a column,
$$
L_{\mathrm{axf}}(\tilde Q)_{\imath\jmath}=\bigl[\tilde Q\,e_{\jmath}\bigr]_{\imath},
$$
and the right array is the same with the factors exchanged, $R_{\mathrm{axf}}(\tilde Q)_{\imath\jmath}=\bigl[e_{\jmath}\tilde Q\bigr]_{\imath}$. **With $\tilde Q=e_t$ both give $\mathrm I_4$**; with $\tilde Q=\vec e_a$ they give the six arrays below. Nothing is chosen in this step.

**Worked on one direction, all four columns.** The whole of $\ell_x$ and $r_x$ is this table, read as columns:

| $j$ | $\vec e_x\vec e_j$ | column $j$ of $\ell_x$ | $\vec e_j\vec e_x$ | column $j$ of $r_x$ |
| --- | --- | --- | --- | --- |
| $t$ | $\vec e_x$ | $(0,1,0,0)$ | $\vec e_x$ | $(0,1,0,0)$ |
| $x$ | $-e_t$ | $(-1,0,0,0)$ | $-e_t$ | $(-1,0,0,0)$ |
| $y$ | $\vec e_z$ | $(0,0,0,1)$ | $-\vec e_z$ | $(0,0,0,-1)$ |
| $z$ | $-\vec e_y$ | $(0,0,-1,0)$ | $\vec e_y$ | $(0,0,1,0)$ |

**The first two columns agree and the last two differ by a sign on both entries.** That is the entire difference between the left and the right array of a direction: left multiplication is a homomorphism, right multiplication is an anti-homomorphism, and the disagreement sits in the plane $\{y,z\}$ and not in $\{t,x\}$.

**Step 2: halve.** The model's generators are
$$
T^{L}_{a}:=\tfrac12\,L_{\mathrm{axf}}(\vec e_a)=\tfrac12\,\ell_{a},\qquad
T^{R}_{a}:=\tfrac12\,R_{\mathrm{axf}}(\vec e_a)=\tfrac12\,r_{a}.
$$
**The half removes the $2$ from the structure constants**, which is the only reason it is there: the raw arrays close with $[\ell_a,\ell_b]=2\epsilon_{abc}\ell_c$, and after the halving the same bracket reads $[T^{L}_{a},T^{L}_{b}]=\epsilon_{abc}T^{L}_{c}$.

**Step 3: name the three planes.** Each array of the six is four cells wide, two planes at once. $T^{L}_{a}$ turns the plane $\{t,a\}$ **and** the plane $\{b,c\}$ by the same signed angle; $T^{R}_{a}$ turns the first of the two the same way and the second the other way. **That contrast between the two triples is the star, and it is computed in §*The Star, and the Two Halves*.**

**The three left arrays, from Step 1.**
$$
\ell_{x}=L_{\mathrm{axf}}(\vec e_x)=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix},\qquad
\ell_{y}=L_{\mathrm{axf}}(\vec e_y)=\begin{pmatrix}0&0&-1&0\\0&0&0&1\\1&0&0&0\\0&-1&0&0\end{pmatrix},
$$
$$
\ell_{z}=L_{\mathrm{axf}}(\vec e_z)=\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&1&0&0\\1&0&0&0\end{pmatrix}.
$$
**The three right arrays, the same reading with the factors exchanged.**
$$
r_{x}=R_{\mathrm{axf}}(\vec e_x)=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix},\qquad
r_{y}=R_{\mathrm{axf}}(\vec e_y)=\begin{pmatrix}0&0&-1&0\\0&0&0&-1\\1&0&0&0\\0&1&0&0\end{pmatrix},
$$
$$
r_{z}=R_{\mathrm{axf}}(\vec e_z)=\begin{pmatrix}0&0&0&-1\\0&0&1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix}.
$$
**The one structural fact, visible in the pair of a single direction.** $\ell_{x}$ and $r_{x}$ are the same signed permutation and differ **only in the signs of the second plane**: both send $e_t\mapsto\vec e_x$ and $\vec e_x\mapsto-e_t$, and on the second plane $\ell_x$ carries $-1$ at $(y,z)$ and $+1$ at $(z,y)$, while $r_x$ carries $+1$ at $(y,z)$ and $-1$ at $(z,y)$.

**The six model generators, at the halved normalisation.** Direction $x$, printed left beside right, so that the two signs of the second plane stand in one picture:
$$
T^{L}_{x}=\tfrac12\ell_{x}=\begin{pmatrix}0&-\tfrac12&0&0\\ \tfrac12&0&0&0\\ 0&0&0&-\tfrac12\\ 0&0&\tfrac12&0\end{pmatrix},\qquad
T^{R}_{x}=\tfrac12 r_{x}=\begin{pmatrix}0&-\tfrac12&0&0\\ \tfrac12&0&0&0\\ 0&0&0&\tfrac12\\ 0&0&-\tfrac12&0\end{pmatrix},
$$
$$
T^{L}_{y}=\tfrac12\ell_{y}=\begin{pmatrix}0&0&-\tfrac12&0\\ 0&0&0&\tfrac12\\ \tfrac12&0&0&0\\ 0&-\tfrac12&0&0\end{pmatrix},\qquad
T^{R}_{y}=\tfrac12 r_{y}=\begin{pmatrix}0&0&-\tfrac12&0\\ 0&0&0&-\tfrac12\\ \tfrac12&0&0&0\\ 0&\tfrac12&0&0\end{pmatrix},
$$
$$
T^{L}_{z}=\tfrac12\ell_{z}=\begin{pmatrix}0&0&0&-\tfrac12\\ 0&0&-\tfrac12&0\\ 0&\tfrac12&0&0\\ \tfrac12&0&0&0\end{pmatrix},\qquad
T^{R}_{z}=\tfrac12 r_{z}=\begin{pmatrix}0&0&0&-\tfrac12\\ 0&0&\tfrac12&0\\ 0&-\tfrac12&0&0\\ \tfrac12&0&0&0\end{pmatrix}.
$$

**The six planes of the standard basis, printed the same way.** Each is two cells wide, $A_{jk}=E_{jk}-E_{kj}$, with $+1$ at $(j,k)$ and $-1$ at $(k,j)$:
$$
A_{tx}=\begin{pmatrix}0&1&0&0\\-1&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix},\qquad
A_{yz}=\begin{pmatrix}0&0&0&0\\0&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix},
$$
$$
A_{ty}=\begin{pmatrix}0&0&1&0\\0&0&0&0\\-1&0&0&0\\0&0&0&0\end{pmatrix},\qquad
A_{xz}=\begin{pmatrix}0&0&0&0\\0&0&0&1\\0&0&0&0\\0&-1&0&0\end{pmatrix},
$$
$$
A_{tz}=\begin{pmatrix}0&0&0&1\\0&0&0&0\\0&0&0&0\\-1&0&0&0\end{pmatrix},\qquad
A_{xy}=\begin{pmatrix}0&0&0&0\\0&0&1&0\\0&-1&0&0\\0&0&0&0\end{pmatrix}.
$$
**The pairing in the displays is the star's pairing**, so the two arrays on one line are the two halves that $T^{L}_{a}$ and $T^{R}_{a}$ sum and subtract: $2T^{L}_{x}=-A_{tx}-A_{yz}$ reads off the first line entry by entry.

**Read the two families against each other, once.** The six raw arrays and the six planes are **the same six-dimensional space** — verified: the rank of the twelve arrays together is six, not twelve. What differs is the basis, and the entries:

| family | arrays | entries | cells | planes turned | $\operatorname{tr}(X^{\mathsf T}X)$ |
| --- | --- | --- | --- | --- | --- |
| raw | $\ell_a$ | $0,\pm1$ | four | $\{t,a\}$ and $\{b,c\}$ | $4$ |
| model | $T^{L}_{a}$, $T^{R}_{a}$ | $0,\pm\tfrac12$ | four | the same two, with a relative sign | $1$ |
| standard | $A_{ta}$, $A_{bc}$ | $0,\pm1$ | two | one plane each | $2$ |

**So the standard basis is the one-plane basis and the corpus's is the two-plane basis**, related by the Hadamard transform of the next section. A rotation of a single plane is one $A_{jk}$; a rotation of the carrier's two-space structure is one $T^{L}_{a}$.

## The Change of Basis

**The master identity.** For any $a$,
$$
T^{L}_{a}=-\tfrac12\bigl(A_{ta}+\star A_{ta}\bigr),\qquad
T^{R}_{a}=-\tfrac12\bigl(A_{ta}-\star A_{ta}\bigr),
$$
**with no sign case**: the star carries the signs, and the identity is uniform in $a$. **Inverted, and this is the form the corpus uses when it calls the six "recombinations",**
$$
A_{ta}=-\bigl(T^{L}_{a}+T^{R}_{a}\bigr),\qquad
\star A_{ta}=-\bigl(T^{L}_{a}-T^{R}_{a}\bigr).
$$
**Read on the plane pairs rather than on the star, the second line carries $\sigma_{a}$**: $A_{yz}=-(T^{L}_{x}-T^{R}_{x})$, $A_{xz}=+\bigl(T^{L}_{y}-T^{R}_{y}\bigr)$, $A_{xy}=-(T^{L}_{z}-T^{R}_{z})$, which is the corpus's "$(a,b,c)$ cyclic" statement with the middle sign absorbed.

**Worked once, on the printed entries.** Take $a=x$, so $(a,b,c)=(x,y,z)$ and $\star A_{tx}=A_{yz}$. Then
$$
2T^{L}_{x}=-A_{tx}-A_{yz},\qquad 2T^{R}_{x}=-A_{tx}+A_{yz},
$$
and the first reads, entry by entry,
$$
2T^{L}_{x}=\begin{pmatrix}0&-\tfrac12&0&0\\ \tfrac12&0&0&0\\ 0&0&0&-\tfrac12\\ 0&0&\tfrac12&0\end{pmatrix}\times 2=\begin{pmatrix}0&-1&0&0\\ 1&0&0&0\\ 0&0&0&-1\\ 0&0&1&0\end{pmatrix}=\ell_{x},
$$
which is the raw array of *Construction*, as it must be. **The minus signs in the identity absorb the signs of the printed $r_a$**, whose second plane runs the other way.

**The same statement in one table, for all three directions**, with the star's values read off §*The Star, and the Two Halves*.

| $a$ | $\star A_{ta}$ | $T^{L}_{a}$ | $T^{R}_{a}$ |
| --- | --- | --- | --- |
| $x$ | $+A_{yz}$ | $-\tfrac12(A_{tx}+A_{yz})$ | $-\tfrac12(A_{tx}-A_{yz})$ |
| $y$ | $-A_{xz}$ | $-\tfrac12(A_{ty}-A_{xz})$ | $-\tfrac12(A_{ty}+A_{xz})$ |
| $z$ | $+A_{xy}$ | $-\tfrac12(A_{tz}+A_{xy})$ | $-\tfrac12(A_{tz}-A_{xy})$ |

**The three rows are one formula with a sign inside it**, and the sign of the middle row is the one that reads as a minus in every printed table of the corpus.

**The $6\times6$ matrix.** Order the six coordinates as
$$
\bigl(A_{tx},\ \star A_{tx},\ A_{ty},\ \star A_{ty},\ A_{tz},\ \star A_{tz}\bigr)
=\bigl(A_{tx},\ A_{yz},\ A_{ty},\ -A_{xz},\ A_{tz},\ A_{xy}\bigr),
$$
**each lepton–colour plane followed by its star**. Then the change of basis is block diagonal with **three copies of one block**:
$$
\begin{pmatrix}A_{ta}\\ \star A_{ta}\end{pmatrix}
=\begin{pmatrix}-1&-1\\ -1&+1\end{pmatrix}\begin{pmatrix}T^{L}_{a}\\ T^{R}_{a}\end{pmatrix},
\qquad
\begin{pmatrix}T^{L}_{a}\\ T^{R}_{a}\end{pmatrix}
=-\tfrac12\begin{pmatrix}1&1\\ 1&-1\end{pmatrix}\begin{pmatrix}A_{ta}\\ \star A_{ta}\end{pmatrix}.
$$
**Written that way the block is uniform**, and the only trace of the middle sign is the $-A_{xz}$ in the ordering. **The block is a Hadamard matrix**, $H=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ with $H^{2}=2\,\mathrm I$. **That square is why the transform is its own inverse up to the factor $2$**, and why the two bases cannot be told apart by dimension, by rank or by the number of planes: only by how many cells each array occupies.

**Normalised, the block is orthogonal.** The two bases carry different norms,
$$
\operatorname{tr}\bigl(A_{jk}^{\mathsf T}A_{jk}\bigr)=2,\qquad \operatorname{tr}\bigl((T^{L}_{a})^{\mathsf T}T^{L}_{a}\bigr)=1,
$$
so on the arrays $\bar A_{jk}=A_{jk}/\sqrt2$ and $T^{L}_{a}$, $T^{R}_{a}$ the block is $-H/\sqrt2$, which is orthogonal and of determinant $-1$. **The factor $\sqrt2$ between $\lvert A_{jk}\rvert$ and $\lvert T^{L}_{a}\rvert$ is exactly the factor between their norms**, and it is the trace-form statement of the same $\tfrac12$ that the generators carry.

**What the transform does, in words.** $H$ takes a pair of planes and returns their sum and their difference. The sum of a plane and its star is self-dual; the difference is anti-self-dual. **So the change of basis between the standard basis of $\mathfrak{so}(4)$ and ours is the projection onto the two chiral halves, written as a matrix.** It is the two-point Fourier transform on the pair, and that is all it is.

## The Two Triples, and the Sign That Distinguishes Them

**The brackets, with the printed entries.**
$$
[T^{L}_{a},T^{L}_{b}]=\epsilon_{abc}T^{L}_{c},\qquad
[T^{R}_{a},T^{R}_{b}]=-\epsilon_{abc}T^{R}_{c},\qquad
[T^{L}_{a},T^{R}_{b}]=0 .
$$
**The minus in the second line is not a different algebra.** It is the anti-homomorphism $R_AR_B=R_{BA}$ read after the halving: the set $\{-T^{R}_{a}\}$ closes with $+\epsilon_{abc}$. **The third line is what makes the pair a pair**: two commuting triples span $\mathfrak{su}(2)\oplus\mathfrak{su}(2)$, and that direct sum is $\mathfrak{so}(4)$.

**Which half a triple spans is the star's decision**, and the star has eigenvalues $\pm1$ only because the metric of the carrier is Euclidean. **With the Minkowski star the same computation gives $\star^{2}=-1$ and eigenvalues $\pm i$**, and then there is no real three-space of self-dual two-forms to be one of the two triples. That is why the frame's star, four signs plus, is the one the model uses.

## Where the Other Nine Sit

**The fifteen split by array type, and the split is a Cartan decomposition.** Write
$$
\mathfrak p=\bigl\{iS:iS\in\mathfrak{su}(4),\ S\ \text{real symmetric}\bigr\},
$$
that is, the imaginary symmetric arrays together with the imaginary diagonal ones. Then
$$
\mathfrak{su}(4)=\mathfrak{so}(4)\oplus\mathfrak p,\qquad 15=6+9,\qquad \mathfrak{so}(4)\cap\mathfrak p=\{0\}.
$$

**The nine, counted by type.**

| array type | arrays | count | in $\mathfrak{so}(4)$ or in $\mathfrak p$ |
| --- | --- | --- | --- |
| real antisymmetric | $A_{ta}$, $A_{bc}$ | $6$ | $\mathfrak{so}(4)$ |
| imaginary symmetric | $iS_{ta}$, $iS_{bc}$ | $6$ | $\mathfrak p$ |
| imaginary diagonal | $d_{2}$, $d_{3}$, $iD$ | $3$ | $\mathfrak p$ |

**The three bracket relations that make this a Cartan decomposition.**
$$
[\mathfrak{so}(4),\mathfrak{so}(4)]\subset\mathfrak{so}(4),\qquad
[\mathfrak{so}(4),\mathfrak p]\subset\mathfrak p,\qquad
[\mathfrak p,\mathfrak p]\subset\mathfrak{so}(4).
$$
**The first says the six are a subalgebra.** The second says the nine are a module over it. **The third says the nine are not a subalgebra**, and that is the sentence a reader needs before proposing to representative them.

**Where our printed arrays sit.** The six halves add no direction: the printed arrays span fifteen dimensions, and the fifteen are the table above. Read as arrays of the quartet, the six halves are the first row:

| family | arrays | count | where |
| --- | --- | --- | --- |
| left half | $T^{L}_{a}$ | $3$ | the self-dual half of $\mathfrak{so}(4)$ |
| right half | $T^{R}_{a}$ | $3$ | the anti-self-dual half |
| gluon, antisymmetric | $A_{bc}$ | $3$ | $\mathfrak{so}(4)$, the colour half of the six planes |
| leptoquark, antisymmetric | $A_{ta}$ | $3$ | $\mathfrak{so}(4)$, the lepton–colour half |
| gluon, symmetric | $iS_{bc}$ | $3$ | $\mathfrak p$ |
| leptoquark, symmetric | $iS_{ta}$ | $3$ | $\mathfrak p$ |
| colour diagonals | $d_{2}$, $d_{3}$ | $2$ | $\mathfrak p$ |
| corner | $iD$ | $1$ | $\mathfrak p$ |

**Read the third and fourth rows against the first two.** The six halves **are** the six planes, renamed by the Hadamard transform; the colour octet borrows three of them and the leptoquark sextet borrows the other three. **So the six "missing leptoquarks" are not missing and not a separate sextet**: three of the six antisymmetric arrays that the leptoquark sector uses are directions of $\mathfrak{so}(4)$, and only their symmetric partners $iS_{ta}$ lie in $\mathfrak p$.

**The counts that follow.**
$$
\dim\bigl(\text{six halves}\cap\text{octet}\bigr)=3,\qquad
\dim\bigl(\text{six halves}\cap\text{leptoquarks}\bigr)=3,\qquad
\dim\bigl(\text{six halves}\cap\{iD\}\bigr)=0 .
$$
The first intersection is spanned by $A_{xy},A_{xz},A_{yz}$; the second by $A_{tx},A_{ty},A_{tz}$.

## What the Inclusion Does Not Give

**The true statement.** $\mathfrak{so}(4)\subset\mathfrak{su}(4)$ is a subalgebra, and on the group side $\mathrm{SU}(2)\times\mathrm{SU}(2)\subset\mathrm{SU}(4)$ is a genuine subgroup. **That much of the standard summary is correct**, and the dimensions $6$ and $15$ are correct.

**What the summary misses.** The colour directions do not commute with the six:
$$
[\text{octet},\text{six halves}]\ne0\quad\text{in }42\text{ of }48\text{ brackets},
$$
and the span of the octet and the six is **eleven** dimensions, not fourteen. **The Lie closure of the two together is all fifteen**, that is, the whole of $\mathfrak{su}(4)$.

**So three statements must be kept apart.**

| statement | verdict |
| --- | --- |
| $\mathfrak{so}(4)\subset\mathfrak{su}(4)$ | true |
| the two triples generate a subgroup of $\mathrm{SU}(4)$ | true |
| $\mathrm{SU}(3)\times\mathrm{SU}(2)_{L}\times\mathrm{SU}(2)_{R}\subset\mathrm{SU}(4)$ | **false** |

**The reason for the third line.** Two factors of a symmetry group must commute. Colour and weak do not. **A product of groups whose algebras do not commute is not a subgroup of the simple group that contains both**; it is a subgroup of a larger group only after the closure is taken, and the closure is $\mathfrak{su}(4)$ itself, without a weak factor left over.

**Two further corrections to the usual reading.**

- The four-space here is the **carrier**, an internal space, not spacetime. The rotations of $\mathfrak{so}(4)$ mix the four lines $e_t,\vec e_x,\vec e_y,\vec e_z$ among themselves with real coefficients; they are not Lorentz transformations, and *The Rotors of the Fifteen Generators* proves that no boost lies in the group.
- The chirality of the labels $L$ and $R$ is the **side of the multiplication in the algebra**, not a fermion chirality. The assignment of a chirality to a side is a separate declaration of the model.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Why the copy exists.** Since the product does not sit inside $\mathfrak{su}(4)$, the model declares it on a formal copy of the carrier. On the copy the weak factor acts on $\mathbb C^{2}_{L}$, which has no colour rows, and the non-commutation costs nothing. **On the quartet the cost is a leptoquark**: a generator that couples the lepton line to a colour line converts a lepton into a quark, so the six border directions must acquire the colour-breaking mass. The bound is $M_X\gtrsim8.16\times10^{-15}$ from $K_L\to\mu e$, and proton decay does not bite, because the leading operator is dimension nine.

## The Checks

Each line is recomputed on the printed entries of *Construction* and *The 21 AXF Matrices*, quartet ordered $(t,x,y,z)$.

| check | result |
| --- | --- |
| $\dim\mathfrak{so}(4)$, rank of the six $A_{jk}$ | $6$ |
| the six $A_{jk}$ are anti-Hermitian and traceless | $6/6$ |
| $\star^{2}=+1$ on the six | exact |
| $\star A_{ta}=\sigma_{a}A_{bc}$, $\sigma_{x}=+1$, $\sigma_{y}=-1$, $\sigma_{z}=+1$ | $3/3$ |
| $2T^{L}_{a}=-A_{ta}-\star A_{ta}$ | $3/3$ |
| $2T^{R}_{a}=-A_{ta}+\star A_{ta}$ | $3/3$ |
| $A_{ta}=-(T^{L}_{a}+T^{R}_{a})$ | $3/3$ |
| $\star A_{ta}=-(T^{L}_{a}-T^{R}_{a})$ | $3/3$ |
| $T^{L}_{a}$ self-dual, $T^{R}_{a}$ anti-self-dual | $3/3$, $3/3$ |
| rank of the six $A$ together with the six $T$ | $6$, so one space |
| $[T^{L},T^{L}]-\epsilon T^{L}$, $[T^{R},T^{R}]+\epsilon T^{R}$ | $3/3$, $3/3$ exact |
| $[T^{L},T^{R}]=0$ | $9/9$ |
| $\operatorname{tr}(A^{\mathsf T}A)$, $\operatorname{tr}((T^{L})^{\mathsf T}T^{L})$ | $2$, $1$ |
| $\mathfrak{su}(4)=\mathfrak{so}(4)+\mathfrak p$, intersection | $15$, $0$ |
| $[\mathfrak{so}(4),\mathfrak p]\subset\mathfrak p$ | $54/54$ |
| $[\mathfrak p,\mathfrak p]\subset\mathfrak{so}(4)$ | $36/36$ |
| the octet is a subalgebra, dimension | yes, $8$ |
| $[\text{octet},\text{six halves}]$ non-zero | $42$ of $48$ |
| span of octet and six halves, with the corner | $11$, $12$ |
| span of the fifteen with the six halves | $15$ |

## Summary

**The six halves and the six planes $A_{jk}$ are one six-dimensional space.** The basis that prints $T^{L}_{a},T^{R}_{a}$ and the basis that prints $A_{ta},A_{bc}$ differ by a three-block Hadamard transform, and that transform is the self-dual–anti-self-dual split written as a matrix. **Its inverse is itself up to the factor $2$**, so the two bases agree in dimension, rank and cell count only when the norms are normalised.

**The star decides which triple is which.** $T^{L}_{a}$ is self-dual and $T^{R}_{a}$ anti-self-dual, and the minus in $[T^{R}_{a},T^{R}_{b}]=-\epsilon_{abc}T^{R}_{c}$ is the same fact read as structure constants.

**The other nine of the fifteen are not in $\mathfrak{so}(4)$.** They form $\mathfrak p$, they are a module and not a subalgebra, and their brackets with each other return to the six. **The colour octet and the leptoquark sextet both straddle the split**: three directions of each lie in $\mathfrak{so}(4)$ and the rest in $\mathfrak p$.

**The inclusion is a subalgebra statement and not a connection statement.** $\mathfrak{so}(4)\subset\mathfrak{su}(4)$ is true, and the two triples generate a subgroup of $\mathrm{SU}(4)$. **That is a fact about the algebra and not about the model's weak force**, which arrives with the doublet index at $M_{\mathrm{VR}}$. **The product with colour is not**, because colour and weak do not commute, and their closure is all fifteen generators.

## Summary of Notation

| symbol | what it is |
| --- | --- |
| $A_{jk}=E_{jk}-E_{kj}$ | the real plane of the pair $\{j,k\}$, two cells wide |
| $iS_{jk}=i(E_{jk}+E_{kj})$ | the imaginary symmetric array of the pair |
| $iD$, $d_{2}$, $d_{3}$ | the corner and the two colour diagonals |
| $\star$ | the Euclidean star of $\mathbb R^4$, $\star^{2}=+1$ on two-forms |
| $(a,b,c)$ cyclic | the triple $(x,y,z)$ read cyclically, so that $\star A_{tx}=A_{yz}$, $\star A_{ty}=-A_{xz}$, $\star A_{tz}=A_{xy}$ |
| $T^{L}_{a}$, $T^{R}_{a}$ | the left and right halves, $\tfrac12\ell_{a}$ and $\tfrac12 r_{a}$ |
| $\Lambda^{2}_{\pm}\mathbb R^{4}$ | the $\pm1$ eigenspaces of $\star$ on two-forms, three-dimensional each |
| $\mathfrak p$ | the complement of $\mathfrak{so}(4)$ in $\mathfrak{su}(4)$: $i$ times the real symmetric traceless arrays |
| $H$ | the $2\times2$ Hadamard matrix of $+1$ and $-1$, with $H^{2}=2\,\mathrm I$ |

## Further Reading

- [Construction of the AXF Matrices of the Fifteen Generators](../../articles_physics/construction-of-the-axf-matrices-of-the-fifteen-generators.html). The printed six, the half, and the star computation that gives the two halves.
- [The Fifteen AXF Matrices of the Bosons in Detail](../../articles_physics/the-15-axf-matrices-of-the-bosons-in-detail.html). The arrays one by one, with entries, spectra and exponentials.
- [The Rotors of the Fifteen Generators](../../articles_physics/the-rotors-of-the-fifteen-generators.html). Why the six turn a four-space and no boost is in the group.
- [The Counts of the Fifteen](../../articles_physics/the-counts-of-the-fifteen-sixteen-cells-six-pairs-twelve-arrays-fifteen-generators.html). The five counts, and the recombination identities as arrays.
- [$\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$: Two Sides, Six Generators, One Group](../../articles_physics/su2l-times-su2r-two-sides-six-generators-one-group.html). The pair on the group side.
- [The Algebras of the Two Sectors](../../articles_physics/the-algebras-of-the-two-sectors-the-strong-group-on-three-dimensions-weak-isospin-on-two-the-photon-on-one.html). The cut $9+3+3$ and the breaking chain.
- [Building the Two Bases of $\mathfrak{su}(4)$](structure-SU4-basis-construction.html). The companion: the fifteen from the sixteen words, in both bases.
- [The Self-Dual and Anti-Self-Dual Split](../../articles_physics/the-self-dual-and-anti-self-dual-split-spin-1-from-the-bivector-plane.html). The star on the bivector plane, and the $\pm1$ eigenvalues.
- [The Lie Correspondence for the Rotations](structure-lie-correspondence-so-n.html). The algebra $\mathfrak{so}(n)$, the group, and the exponential map between them.
