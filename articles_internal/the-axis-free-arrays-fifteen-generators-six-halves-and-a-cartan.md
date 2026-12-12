# __The Axis-Free Arrays: Fifteen Generators, Six Halves, and a Cartan That Cannot Be Integer-Orthonormal__

## Introduction

**This note prints the arrays.** The frame article lists fifteen generators of $\mathrm{SU}(4)$ and six halves of the two-sided action, and it says where each one sits. It does not print them. This note prints every one of them in the axis-free frame, and reads what the arrays settle.

**Four results, and the last is a refusal.**

1. **Six halves, fifteen directions.** All are anti-Hermitian and traceless, and the six add no direction: their span is the fifteen-dimensional $\mathfrak{su}(4)$. The array therefore holds no factor label: nothing in the array of $L_{\vec e_x}$ says it is a left half rather than a leptoquark direction.
2. **The arrays are integral and the word coordinates are not.** Every entry of every array is an integer or $i$ times an integer. Expanded in the sixteen words, the two-sided action has real coefficients $\pm1$ and the line has $+i$; the seven off-diagonal colour directions and the six leptoquarks have coefficients in $\{\pm\tfrac12,\pm\tfrac12 i\}$; the eighth colour direction is the exception, with two coefficients $-\tfrac i2$ and one $+i$. The integral array and the half-integral address are two different lists of numbers, and the note keeps them apart.
3. **The sixth block is not a seventh.** Each of the six generators of the two-sided action is one leptoquark direction plus or minus one colour direction, so the six relations cross the walls of the split and add no direction.
4. **One Cartan, three wishes, one refusal.** The three diagonal generators that the split names are mutually orthogonal with integer norms $(-2,-6,-12)$ and index $6$ in the traceless diagonal lattice; the two colour directions the frame names, taken with $iD$, are integer and adapted to the split, with index $3$ and not orthogonal. No integer basis is orthonormal, because every integer basis has Gram determinant $-4\digamma_{\mathrm{idx}}^{2}$.

**Boundaries.** This note gives arrays and their invariants. It gives no dynamics, no coupling, no Yukawa matrix and no choice of group. The operator is the object and the array is one display of it, as *Matrix Representations Conventions* requires.

## The Frame, the Ordering and the Array

**The carrier is the quartet, and the order is fixed.** The axis-free frame is the coefficient basis of $\mathbb B$, and the carrier is read in the order

$$
\bigl(e_t,\ \vec e_x,\ \vec e_y,\ \vec e_z\bigr),
$$

the lepton line first and the three colours after, which is the order of the frame article. The split of the carrier is $\mathbb C e_t\oplus B_V$, and the three slots $\vec e_x,\vec e_y,\vec e_z$ are the colour triple.

**The array of an endomorphism.** For an operator $T$ of the carrier, the array in this frame is

$$
\mathsf A(T)_{\imath\jmath}=\bigl[T\,e_{\jmath}\bigr]_{\imath},
$$

the $\jmath$-th column being the image of the $\jmath$-th unit. For an element the array is $L_{\mathrm{axf}}(\tilde Q)$, as in *The AXF Matrices*, and for right multiplication it is $R_{\mathrm{axf}}(\tilde Q)$. The array carries no tilde, and the reason is not decoration: the tilde marks an element of the algebra, an array is not an element, and a generator such as $iD$ has no element behind it to mark. The tilde sits on the argument, as in $L_{\mathrm{axf}}(\tilde Q)$, and on nothing else.

**What the entries are.** The sixteen words of $L_{\mathrm{axf}}$ and $R_{\mathrm{axf}}$ have entries in $\{0,+1,-1\}$, because the basis is multiplicative and each column of each array is a signed basis vector. The generators are not elements of $\mathbb B$, and their arrays carry imaginary integers in addition. Every entry of every array below is an integer or $i$ times an integer.

**The words, and the shorthand.** The sixteen words are $e_{\imath}[\,]e_{\jmath}$, that is left multiplication by $e_{\imath}$ followed by right multiplication by $e_{\jmath}$. Below they are written $x[\,]t$ for $\vec e_x[\,]e_t$, and the same for the other pairs. The sixteen are independent: the rank of the sixteen arrays is $16$.

## The Sixteen Words

**The sixteen are signed permutations, and their traces separate two families.** Every one is a signed permutation array, and $\operatorname{tr}\bigl(\mathsf w^{2}\bigr)$ takes two values. Every one also has determinant $+1$, and the reason is a parity count: the permutation part is a product of two transpositions, hence even, and the number of minus signs is $0$, $2$ or $4$, hence even, so $\det=\operatorname{sgn}(\pi)(-1)^{\text{minus}}=+1$.

| words | count | $\operatorname{tr}\mathsf w$ | $\operatorname{tr}\bigl(\mathsf w^{2}\bigr)$ | why |
|---|---|---|---|---|
| $t[\,]t$, and the nine $a[\,]b$ with $a,b$ both spatial | $10$ | $0$ | $+4$ | $\mathsf w^{2}=\mathrm I$, so the eigenvalues are $\pm1$ |
| the six $t[\,]a$ and $a[\,]t$ | $6$ | $0$ | $-4$ | $\mathsf w^{2}=-\mathrm I$, so the eigenvalues are $\pm i$ |

**The two families are the two squares.** $L_{\vec e_a}^{2}=-\mathrm I$ and $R_{\vec e_a}^{2}=-\mathrm I$ for a spatial unit, so a word with exactly one spatial factor on one side squares to $-\mathrm I$; a word with a spatial factor on both sides, or with none, squares to $+\mathrm I$. The table is that identity and nothing else.

**One word is worth writing out, because the diagonal is built from three of them.**

$$
\mathsf A\bigl(x[\,]x\bigr)=\begin{pmatrix}-1&0&0&0\\0&-1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix},\qquad
\mathsf A\bigl(y[\,]y\bigr)=\begin{pmatrix}-1&0&0&0\\0&1&0&0\\0&0&-1&0\\0&0&0&1\end{pmatrix},\qquad
\mathsf A\bigl(z[\,]z\bigr)=\begin{pmatrix}-1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&-1\end{pmatrix}.
$$

**Their sum is the $B-L$ diagonal.**

$$
\mathsf A\bigl(x[\,]x\bigr)+\mathsf A\bigl(y[\,]y\bigr)+\mathsf A\bigl(z[\,]z\bigr)=\operatorname{diag}\bigl(-3,1,1,1\bigr)=D .
$$

So $iD=i\bigl(x[\,]x+y[\,]y+z[\,]z\bigr)$: the diagonal generator is a sum of three single words, and its address has length three. That is the entry of the frame article's length column, read here as an identity rather than as a count.

## The Fifteen of $\mathfrak{su}(4)$

**The generator of a diagonal is imaginary.** The array $D=\operatorname{diag}(-3,1,1,1)$ is real and Hermitian; its eigenvalues are the $B-L$ charges multiplied by three, and $\tfrac13D$ carries $(-1,\tfrac13,\tfrac13,\tfrac13)$. The anti-Hermitian generator of the same direction is $iD$, and the abelian direction is $\mathbb R\,iD$. The arrays below are the generators, so they carry the $i$.

**Three blocks.** The split of the carrier induces the split of the fifteen:

$$
15=\underbrace{8}_{\text{colour}}+\underbrace{1}_{\mathbb R\,iD}+\underbrace{6}_{\text{leptoquarks}} .
$$

The eight act on the colour triple alone, the one acts on the whole quartet with one value on the colour triple and another on the line, and the six mix the lepton slot with a colour slot. Each block is written once by rule and then printed.

### The Eight of Colour

**Six off-diagonal, two diagonal.** The block is $i\lambda_a$ placed in the colour slots, with the lepton slot zero. The off-diagonal pairs are written with their symmetric and antisymmetric combinations, one display per pair.

$$
i\bigl(E_{xy}+E_{yx}\bigr)=\begin{pmatrix}0&0&0&0\\0&0&i&0\\0&i&0&0\\0&0&0&0\end{pmatrix},\qquad
E_{xy}-E_{yx}=\begin{pmatrix}0&0&0&0\\0&0&1&0\\0&-1&0&0\\0&0&0&0\end{pmatrix},
$$

$$
i\bigl(E_{xz}+E_{zx}\bigr)=\begin{pmatrix}0&0&0&0\\0&0&0&i\\0&0&0&0\\0&i&0&0\end{pmatrix},\qquad
E_{xz}-E_{zx}=\begin{pmatrix}0&0&0&0\\0&0&0&1\\0&0&0&0\\0&-1&0&0\end{pmatrix},
$$

$$
i\bigl(E_{yz}+E_{zy}\bigr)=\begin{pmatrix}0&0&0&0\\0&0&0&0\\0&0&0&i\\0&0&i&0\end{pmatrix},\qquad
E_{yz}-E_{zy}=\begin{pmatrix}0&0&0&0\\0&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}.
$$

**The two diagonal directions of colour**, both vanishing on the lepton slot:

$$
i\operatorname{diag}\bigl(0,1,-1,0\bigr)=\begin{pmatrix}0&0&0&0\\0&i&0&0\\0&0&-i&0\\0&0&0&0\end{pmatrix},\qquad
i\operatorname{diag}\bigl(0,1,1,-2\bigr)=\begin{pmatrix}0&0&0&0\\0&i&0&0\\0&0&i&0\\0&0&0&-2i\end{pmatrix}.
$$

**The eight are the Gell-Mann arrays, with one factor of $\sqrt3$.** With $\lambda_a$ the Gell-Mann arrays on the colour triple and zero on the lepton line, the eight above are $i\lambda_1,\dots,i\lambda_7$ and $\sqrt3\,i\lambda_8$, because $i\operatorname{diag}(0,1,1,-2)$ is kept integral and $\lambda_8=\tfrac1{\sqrt3}\operatorname{diag}(1,1,-2)$ is not. That factor is the whole reason the eighth has $\operatorname{tr}\bigl(\mathsf T^{2}\bigr)=-6$ and the seven have $-2$: the trace of the square of $\sqrt3\,i\lambda_8$ is three times the trace of the square of $i\lambda_8$.

**The eight are the colour algebra.** They close under the commutator, they annihilate $e_t$, and their common commutant in $\mathfrak{su}(4)$ is spanned by $iD$. The last statement is the reason the split forces the lepton direction, which the charge article proves and this note uses.

### The One of the Line

**The diagonal, printed once.**

$$
iD=\begin{pmatrix}-3i&0&0&0\\0&i&0&0\\0&0&i&0\\0&0&0&i\end{pmatrix},
\qquad
D=\begin{pmatrix}-3&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix}.
$$

The left array is the generator and is anti-Hermitian; the right is the charge and is Hermitian. The two differ by the central $i$, and the corpus writes the direction as $\mathbb R\,iD$ for that reason.

### The Six Leptoquarks

**One lepton slot and one colour slot.** The six are $i\bigl(E_{tj}+E_{jt}\bigr)$ and $E_{tj}-E_{jt}$ for $j=x,y,z$: three complex directions and three real ones, each with a single pair of nonzero entries.

$$
i\bigl(E_{tx}+E_{xt}\bigr)=\begin{pmatrix}0&i&0&0\\i&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix},\qquad
E_{tx}-E_{xt}=\begin{pmatrix}0&1&0&0\\-1&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix},
$$

$$
i\bigl(E_{ty}+E_{yt}\bigr)=\begin{pmatrix}0&0&i&0\\0&0&0&0\\i&0&0&0\\0&0&0&0\end{pmatrix},\qquad
E_{ty}-E_{yt}=\begin{pmatrix}0&0&1&0\\0&0&0&0\\-1&0&0&0\\0&0&0&0\end{pmatrix},
$$

$$
i\bigl(E_{tz}+E_{zt}\bigr)=\begin{pmatrix}0&0&0&i\\0&0&0&0\\0&0&0&0\\i&0&0&0\end{pmatrix},\qquad
E_{tz}-E_{zt}=\begin{pmatrix}0&0&0&1\\0&0&0&0\\0&0&0&0\\-1&0&0&0\end{pmatrix}.
$$

**The six are the off-diagonal block of the breaking.** They are the directions that carry a lepton into a colour and a colour into a lepton, and they are the entries of $\mathfrak m$ in $15=9+6$. A commutator of one of the six with a colour direction is a leptoquark direction again, so the six are a module; a commutator of two of them lands in colour and the line, so the six are not a subalgebra.

## The Six of the Two-Sided Action

**Three left and three right, and each is one word.** Left multiplication by a spatial unit is a single word, and so is right multiplication.

$$
\mathsf A\bigl(L_{\vec e_x}\bigr)=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix},\qquad
\mathsf A\bigl(R_{\vec e_x}\bigr)=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix},
$$

$$
\mathsf A\bigl(L_{\vec e_y}\bigr)=\begin{pmatrix}0&0&-1&0\\0&0&0&1\\1&0&0&0\\0&-1&0&0\end{pmatrix},\qquad
\mathsf A\bigl(R_{\vec e_y}\bigr)=\begin{pmatrix}0&0&-1&0\\0&0&0&-1\\1&0&0&0\\0&1&0&0\end{pmatrix},
$$

$$
\mathsf A\bigl(L_{\vec e_z}\bigr)=\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&1&0&0\\1&0&0&0\end{pmatrix},\qquad
\mathsf A\bigl(R_{\vec e_z}\bigr)=\begin{pmatrix}0&0&0&-1\\0&0&1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix}.
$$

**They are real, antisymmetric and traceless, hence anti-Hermitian, hence inside the fifteen.** The left three differ from the right three, and the difference is the point: the two-sided product gives two commuting triples inside one fifteen-dimensional algebra. Left and right multiplication by the same unit commute, which is what makes the two triples a six-dimensional subalgebra of $\mathfrak{su}(4)$ isomorphic to $\mathfrak{su}(2)\oplus\mathfrak{su}(2)$. **They are not the model's weak factors**, which arrive with the doublet index at the transition.

**Their arrays are not the colour arrays.** $L_{\vec e_x}$ and $i\bigl(E_{yz}+E_{zy}\bigr)$ are both anti-Hermitian and both traceless, and they are different directions of the same fifteen. Nothing in the array says which block a reader should file it under.

### The Six Are Not a Seventh Block

**Each one is a leptoquark plus or minus a colour.** Expanded in the split, the six of the two-sided action are exact integer combinations of two directions each:

$$
L_{\vec e_x}=-\bigl(E_{tx}-E_{xt}\bigr)-\bigl(E_{yz}-E_{zy}\bigr),\qquad
R_{\vec e_x}=-\bigl(E_{tx}-E_{xt}\bigr)+\bigl(E_{yz}-E_{zy}\bigr),
$$

$$
L_{\vec e_y}=-\bigl(E_{ty}-E_{yt}\bigr)+\bigl(E_{xz}-E_{zx}\bigr),\qquad
R_{\vec e_y}=-\bigl(E_{ty}-E_{yt}\bigr)-\bigl(E_{xz}-E_{zx}\bigr),
$$

$$
L_{\vec e_z}=-\bigl(E_{tz}-E_{zt}\bigr)-\bigl(E_{xy}-E_{yx}\bigr),\qquad
R_{\vec e_z}=-\bigl(E_{tz}-E_{zt}\bigr)+\bigl(E_{xy}-E_{yx}\bigr).
$$

**These six identities are the six relations.** Six halves, fifteen dimensions, so the six are six relations and no directions, and here they are, all of them, with integer coefficients $\pm1$ and no work left over. Each says that one name of the two-sided action is already a combination of one leptoquark direction and one colour direction.

**The relations cross the split, two blocks at a time, and never touch the line.** The leptoquark direction is always the antisymmetric one with slots $(t,a)$; the colour direction is always one of the three antisymmetric ones $E_{bc}-E_{cb}$ on the complementary pair. So the span of $\{L_{\vec e_a},R_{\vec e_a}\}$ is the plane spanned by that leptoquark and that colour direction. The wall between colour and the leptoquarks is crossed three times, once per spatial slot; the wall to the line is never crossed; and the symmetric leptoquarks, the colour diagonals and $iD$ do not appear at all.

**Left and right are one leptoquark with the colour term at the two signs.** The pair differs only in the sign of the colour term, so $L_{\vec e_a}+R_{\vec e_a}$ is twice the leptoquark direction and $L_{\vec e_a}-R_{\vec e_a}$ is twice the colour direction. The two-sided action does not add a block; it diagonalises a plane that the other two blocks already span, and the two diagonalisations are what the labels *left* and *right* name.

## The Addresses

**Every generator, its block, its words and its trace.** The column *words* is the **word support**: the set of words of the sixteen that carry a nonzero coefficient in the expansion. It is not the set of nonzero entries of the array. A single word already occupies four slots, so a generator whose support is one word has four nonzero entries. Two words give either two nonzero entries or eight, and never another count, because the supports of two words are either identical or disjoint, and none share exactly one slot. The named generators below are the two-entry case.

**A worked counterexample, because the two lists are easy to confuse.** The leptoquark $i\bigl(E_{tx}+E_{xt}\bigr)$ has nonzero entries in the slots $(t,x)$ and $(x,t)$ only, and yet its word support is $y[\,]z$ and $z[\,]y$. Each of those two words occupies the four slots $(t,x)$, $(x,t)$, $(y,z)$ and $(z,y)$, and the combination $\tfrac12 i\,y[\,]z-\tfrac12 i\,z[\,]y$ cancels the last two and doubles the first two. Reading the word list as a list of slots is therefore wrong, and the two lists agree only where the cancellation happens to be absent.

| generator | block | support | count | $\operatorname{tr}\bigl(\mathsf T^{2}\bigr)$ |
|---|---|---|---|---|
| $L_{\vec e_x}$, $L_{\vec e_y}$, $L_{\vec e_z}$ | the left triple of $\mathfrak{so}(4)$ | $x[\,]t$, $y[\,]t$, $z[\,]t$ | $1$ | $-4$ |
| $R_{\vec e_x}$, $R_{\vec e_y}$, $R_{\vec e_z}$ | the right triple of $\mathfrak{so}(4)$ | $t[\,]x$, $t[\,]y$, $t[\,]z$ | $1$ | $-4$ |
| $i\bigl(E_{xy}+E_{yx}\bigr)$ | colour | $x[\,]y$, $y[\,]x$ | $2$ | $-2$ |
| $E_{xy}-E_{yx}$ | colour | $t[\,]z$, $z[\,]t$ | $2$ | $-2$ |
| $i\bigl(E_{xz}+E_{zx}\bigr)$ | colour | $x[\,]z$, $z[\,]x$ | $2$ | $-2$ |
| $E_{xz}-E_{zx}$ | colour | $t[\,]y$, $y[\,]t$ | $2$ | $-2$ |
| $i\bigl(E_{yz}+E_{zy}\bigr)$ | colour | $y[\,]z$, $z[\,]y$ | $2$ | $-2$ |
| $E_{yz}-E_{zy}$ | colour | $t[\,]x$, $x[\,]t$ | $2$ | $-2$ |
| $i\operatorname{diag}(0,1,-1,0)$ | colour | $x[\,]x$, $y[\,]y$ | $2$ | $-2$ |
| $i\operatorname{diag}(0,1,1,-2)$ | colour | $x[\,]x$, $y[\,]y$, $z[\,]z$ | $3$ | $-6$ |
| $iD$ | line | $x[\,]x$, $y[\,]y$, $z[\,]z$ | $3$ | $-12$ |
| $i\bigl(E_{tx}+E_{xt}\bigr)$ | leptoquark | $y[\,]z$, $z[\,]y$ | $2$ | $-2$ |
| $E_{tx}-E_{xt}$ | leptoquark | $t[\,]x$, $x[\,]t$ | $2$ | $-2$ |
| $i\bigl(E_{ty}+E_{yt}\bigr)$ | leptoquark | $x[\,]z$, $z[\,]x$ | $2$ | $-2$ |
| $E_{ty}-E_{yt}$ | leptoquark | $t[\,]y$, $y[\,]t$ | $2$ | $-2$ |
| $i\bigl(E_{tz}+E_{zt}\bigr)$ | leptoquark | $x[\,]y$, $y[\,]x$ | $2$ | $-2$ |
| $E_{tz}-E_{zt}$ | leptoquark | $t[\,]z$, $z[\,]t$ | $2$ | $-2$ |

**The counts reproduce the published lengths.** The frame article puts the two-sided action at length $1$ and colour at $2$ on seven with $3$ on the Cartan direction $\operatorname{diag}(0,1,1,-2)$; the table gives that. The line comes out at $3$, which is the three the diagonal phases are given in *Expressing Lie Algebras via Biquaternions*. The computation is therefore a check on the published column and not a new claim about it.

**The word support does not separate colour from leptoquarks, and this is the finding to keep.** The antisymmetric colour direction $E_{xy}-E_{yx}$ and the antisymmetric leptoquark direction $E_{tz}-E_{zt}$ have the same word support, $t[\,]z$ and $z[\,]t$. What differs is the signs:

$$
E_{xy}-E_{yx}=\tfrac12\,t[\,]z-\tfrac12\,z[\,]t,\qquad
E_{tz}-E_{zt}=-\tfrac12\,t[\,]z-\tfrac12\,z[\,]t .
$$

So a reader who reads only the address has not located the generator. The address counts the words; the coefficients, and only they, place the generator in the split. The pair above is the sharpest case: same two words, same count, and opposite relative sign.

**The coefficients are halves for the split blocks, with one exception.** The two-sided action has real coefficients $\pm1$ and the line has $+i$; the seven off-diagonal colour directions and the six leptoquarks have $\pm\tfrac12$ and $\pm\tfrac12 i$; the eighth colour direction has $-\tfrac i2$ twice and $+i$ once, because it is kept integral rather than $\sqrt3$-scaled. The reason is not mysterious: the words are traceless reflections, so a generator with a single pair of nonzero entries needs the halves to avoid a diagonal part. It is a defect to be stated, not a difficulty to be hidden, because it means that the integer frame of the sixteen words is not the frame in which every generator has integer coefficients: the arrays are integral, and the coordinates in the words are not.

## The Count: Six Halves, Fifteen Directions

**All of them are anti-Hermitian and traceless.** Computed on the whole list, $\mathsf T+\mathsf T^{\dagger}=0$ and $\operatorname{tr}\mathsf T=0$ for every one. So every array lies in the real fifteen-dimensional space $\mathfrak{su}(4)$.

**And the six add nothing.** The complex rank of the fifteen is $15$, and the rank with the six halves is also $15$. Two consequences follow.

1. **No array carries its factor.** The label *left triple* is not a property of the array of $L_{\vec e_x}$; it is extra data attached to the name. This is the array-level content of the assertion that the two triples are a subalgebra of $\mathfrak{su}(4)$: the six halves point into the same fifteen-dimensional space as the generators.
2. **The six are not a basis of anything larger.** Six vectors in a fifteen-dimensional space are six relations, and they are printed above: each name of the two-sided action is one leptoquark direction plus or minus one colour direction. The word decomposition of the line, $iD=i\bigl(x[\,]x+y[\,]y+z[\,]z\bigr)$, is a different statement and must not be counted twice: it is a relation among the sixteen words, not among the printed arrays.

**What the arrays therefore cannot do.** They cannot tell a reader which group a generator belongs to, and they cannot separate the factors. Whoever wants the factor decomposition keeps the names. The array is the display of the operator; the factor is the physics.

## The Normalisation

**The trace of the square takes four values, and one of them normalises rationally.**

| block | generator | $\operatorname{tr}\bigl(\mathsf T^{2}\bigr)$ | factor $1/\sqrt{\lvert\operatorname{tr}\mathsf T^{2}\rvert}$ |
|---|---|---|---|
| colour, seven off-diagonal | $i\bigl(E_{ab}+E_{ba}\bigr)$, $E_{ab}-E_{ba}$ | $-2$ | $1/\sqrt2$, irrational |
| colour, first diagonal | $i\operatorname{diag}(0,1,-1,0)$ | $-2$ | $1/\sqrt2$, irrational |
| colour, second diagonal | $i\operatorname{diag}(0,1,1,-2)$ | $-6$ | $1/\sqrt6$, irrational |
| line | $iD$ | $-12$ | $1/\sqrt{12}$, irrational |
| two-sided action | $L_{\vec e_a}$, $R_{\vec e_a}$ | $-4$ | $1/2$, rational |

**Only the two-sided action normalises rationally.** The trace-normalised array is $\mathsf T/\sqrt{\lvert\operatorname{tr}\mathsf T^{2}\rvert}$, and that factor is $1/2$ for the six of the left and right multiplications, $1/\sqrt2$ for the seven colour directions, $1/\sqrt6$ for the eighth and $1/\sqrt{12}$ for the line. The word *only* concerns rationality and not existence: every trace of a square above is negative, so every direction has a trace-normalised form; what the integral frame cannot supply is that form written in integers. No relabelling of the basis repairs it, because $\operatorname{tr}\bigl(\mathsf T^{2}\bigr)$ is an invariant of a direction, and the three diagonals carry $2$, $6$ and $12$.

**The trace here is the trace of a matrix.** The element-level reading is $\operatorname{Sc}$, and $\operatorname{tr}\mathsf M_2(\tilde Q)=2\operatorname{Sc}\tilde Q$. The generators are not elements of the algebra, so no element-level reading applies to them; the trace is theirs because the array is theirs.

## The Cartan That Cannot Be Integer-Orthonormal

**Three diagonal generators, and the split names them.** The diagonal directions of $\mathfrak{su}(4)$ that the frame uses are the two Cartan directions of colour and the line:

$$
H_1=i\operatorname{diag}\bigl(0,1,-1,0\bigr),\qquad
H_2=i\operatorname{diag}\bigl(0,1,1,-2\bigr),\qquad
iD=i\operatorname{diag}\bigl(-3,1,1,1\bigr).
$$

**They are mutually orthogonal, and their norms are integer.** The Gram array of the trace form is

$$
\begin{pmatrix}-2&0&0\\0&-6&0\\0&0&-12\end{pmatrix},
$$

with determinant $-144$.

**The unimodular triple is not the frame's, and it is not orthogonal.** The unimodular triple of traceless diagonals is

$$
i\operatorname{diag}\bigl(1,-1,0,0\bigr),\qquad
i\operatorname{diag}\bigl(0,1,-1,0\bigr),\qquad
iD,
$$

and its Gram array is

$$
\begin{pmatrix}-2&1&4\\1&-2&0\\4&0&-12\end{pmatrix},
$$

with determinant $-4$ and two nonzero off-diagonal entries, $+1$ and $+4$.

**The two colour directions the frame does print are adapted, integer, and of index three.** The four-colour article names $i\operatorname{diag}(0,1,-1,0)$, and it names $i\operatorname{diag}(0,1,0,-1)$ inside the identity for the eighth. With $iD$ they give

$$
i\operatorname{diag}\bigl(0,1,-1,0\bigr),\qquad
i\operatorname{diag}\bigl(0,1,0,-1\bigr),\qquad
iD,
$$

with Gram array

$$
\begin{pmatrix}-2&-1&0\\-1&-2&0\\0&0&-12\end{pmatrix},
$$

determinant $-36$, hence index $3$. There are therefore three integer triples and not two: index $1$ and not adapted, index $3$ and adapted but not orthogonal, index $6$ and adapted and orthogonal.

**The trade-off is index against orthogonality, and it is exact.** The integer traceless diagonal arrays form a lattice, and the trace form on it has determinant $-4$, so the lattice is not unimodular. Any integer basis of a sublattice of index $\digamma_{\mathrm{idx}}$ has Gram determinant $-4\digamma_{\mathrm{idx}}^{2}$. The split's triple has $\digamma_{\mathrm{idx}}=6$, because $144=4\cdot6^{2}$; the frame's adapted triple has $\digamma_{\mathrm{idx}}=3$, because $36=4\cdot3^{2}$; the unimodular triple has $\digamma_{\mathrm{idx}}=1$, because $4=4\cdot1^{2}$. The index $6$ is $3\times2$: adapting to the split costs $3$, and orthogonality costs another $2$.

**Why the split prefers the orthogonal one, and what adapted means.** The unimodular triple contains $i\operatorname{diag}(1,-1,0,0)$, whose values in the order $(e_t,\vec e_x,\vec e_y,\vec e_z)$ are $1,-1,0,0$: its value on the lepton line is $1$, and its colour part sums to $-1$, so it is neither a colour scalar nor a lepton direction. The test is the trace of the colour part, not the vanishing of the line value, because $H_1$ and $H_2$ vanish on the line and are still adapted: their colour parts $1,-1,0$ and $1,1,-2$ are traceless. The unimodular direction fails that test, and $\operatorname{diag}(1,-1,0,0)=-\tfrac13D+\tfrac13\operatorname{diag}(0,-2,1,1)$ shows its price, which is thirds. The split is declared, so its price is the index $6$, paid in two steps: $3$ for the adaptation and $2$ for the orthogonality.

**The obstruction is integer plus orthonormal, and the word order matters.** Two wishes at a time are always granted, and never three. Integer with edge lattice, index $1$, is the unimodular triple, and it costs the off-diagonal entries $+1$ and $+4$. Integer and adapted is the frame's own triple; it costs orthogonality, and its index is $3$. Integer with orthogonality is the split's triple, and it costs the index $6$. Orthonormal is the standard Cartan, and it costs integrality: its entries are $1/\sqrt2$, $1/\sqrt6$ and $1/\sqrt{12}$. The proof that the three cannot meet is one line: an orthonormal basis would need Gram determinant $-1$. Every integer basis has Gram determinant $-4\digamma_{\mathrm{idx}}^{2}$ for a positive integer $\digamma_{\mathrm{idx}}$. So $-4\digamma_{\mathrm{idx}}^{2}=-1$ is required, and it has no integer solution.

**The same obstruction appears in the trace column, and both are parity.** The norms $2$, $6$ and $12$ are in the ratio $1:3:6$, and no integer rescaling turns three numbers in that ratio into three equal ones. The Cartan obstruction is one line: with $X=i\operatorname{diag}(a)$ integer and traceless, $\operatorname{tr}(X^{2})=-\sum a_{\imath}^{2}$, and $\sum a_{\imath}=0$ forces $\sum a_{\imath}^{2}$ even. So every integer direction has even norm, and no unit vector exists.

## What the Arrays Do Not Give

**No chirality.** Every array above is a matrix, and a matrix acts alike on the two chiral components of a Dirac module. The frame article states it and the arrays confirm it: not one of the printed arrays is a projector, since every one is anti-Hermitian with a negative semidefinite square, and none acts on one value alone.

**No factor label.** Stated above and repeated because it is the trap: an array is a direction of a fifteen-dimensional space, and the factor is a name. The six relations make the trap sharper than the rank count alone: $L_{\vec e_x}$ is a sum of one leptoquark direction and one colour direction, so it belongs to two blocks at once and to neither alone.

**No frame-independence of the display.** The axis-free frame is chosen. *The AXF Matrices* shows it is the only frame, up to a relabelling of the three spatial units and a sign on each, in which the sixteen words are signed permutations. That is a uniqueness among sparse frames and not a uniqueness of the display: the operator is frame-free and the array is one representative.

**No grade of a group.** The length counts the words of one generator. It does not grade a subspace, and no length makes the theory chiral.

## Checks Made inside This Note

| claim | check | result |
|---|---|---|
| the sixteen words are independent | rank of the sixteen flattened arrays | $16$ |
| every word is a signed permutation of determinant $+1$ | row and column sums of absolute values, then the determinant | holds on all sixteen |
| the two values of $\operatorname{tr}\bigl(\mathsf w^{2}\bigr)$ | $\mathsf w^{2}=\pm\mathrm I$ according to the number of spatial factors | $+4$ ten times, $-4$ six times |
| the diagonal from three words | $x[\,]x+y[\,]y+z[\,]z$ | $\operatorname{diag}(-3,1,1,1)$ |
| every printed array is anti-Hermitian and traceless | $\mathsf T+\mathsf T^{\dagger}$, $\operatorname{tr}\mathsf T$ | $0$ on all |
| the span | complex rank, real rank | $15$ and $15$ |
| the arrays of the split blocks | coefficients in the sixteen words | $\pm\tfrac12$ on seven colour directions and six leptoquarks; $-\tfrac i2$ twice and $+i$ once on the eighth |
| the arrays of the two-sided action and the line | coefficients | $\pm1$ on the six sides, $+i$ three times on the line |
| the support of a colour and a leptoquark direction | $E_{xy}-E_{yx}$ and $E_{tz}-E_{zt}$ | the same pair, $t[\,]z$ and $z[\,]t$ |
| the eight of colour close | commutator of every pair, expanded in the eight | residual $4\times10^{-16}$ |
| the six leptoquarks are a module over colour | commutator with each colour direction, expanded in the six | residual $5\times10^{-16}$ |
| the six are not a subalgebra | commutator of every pair, expanded in the eight and the line | residual $4\times10^{-16}$ |
| colour annihilates the lepton line | $\mathsf A\,e_t$ for each of the eight | $0$ |
| the commutant of colour in $\mathfrak{su}(4)$ is the line | rank of the commutator map on a basis of the fifteen | null space of dimension $1$ |
| the length column of the frame article | counts in the address table | $1$, $2$, $3$, $3$ as printed there |
| the invariants $\operatorname{tr}\bigl(\mathsf T^{2}\bigr)$ | four blocks | $-2$, $-6$, $-12$, $-4$ |
| the split's Cartan is orthogonal | Gram array | $\operatorname{diag}(-2,-6,-12)$, determinant $-144$ |
| the unimodular triple is not orthogonal | Gram array | determinant $-4$, off-diagonals $+1$ and $+4$ |
| the frame's adapted triple | Gram array of $i\operatorname{diag}(0,1,-1,0)$, $i\operatorname{diag}(0,1,0,-1)$, $iD$ | determinant $-36$, index $3$ |
| the index of the split's triple | $\lvert\det\text{Gram}\rvert=4\digamma_{\mathrm{idx}}^{2}$ | $\digamma_{\mathrm{idx}}=6$ |
| no integer orthonormal basis | $4\digamma_{\mathrm{idx}}^{2}=-1$ | no integer solution |
| the six relations | each of $L_{\vec e_a}$, $R_{\vec e_a}$ against one leptoquark and one colour direction | residual $0$ exactly |
| the parity behind $\det=+1$ | permutation part and number of minus signs of each word | even and even, on all sixteen |
| reconstruction of every array from the words | largest entry of the residual | $7\times10^{-16}$ |

**The arithmetic is exact, and the residuals are float noise.** Every array above is an integer array or $i$ times one, every word coefficient lies in $\{0,\pm1,\pm\tfrac12,\pm\tfrac i2,\pm i\}$, and every identity printed is an identity of integer, half-integer or Gaussian-integer arrays. The residuals are quoted because they were computed by least squares in floating point, and they measure the solver and not the algebra.

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## Summary

**The display.** Every one of the fifteen generators has an array in the axis-free frame, and each of the six halves too, every entry an integer or $i$ times an integer: three blocks for $\mathfrak{su}(4)$, of sizes $8$, $1$ and $6$, and six single words for the two-sided action.

**The addresses.** The two-sided action is one word each, colour is two words on seven and three on $\operatorname{diag}(0,1,1,-2)$, and the line is three, $iD=i\bigl(x[\,]x+y[\,]y+z[\,]z\bigr)$. The counts reproduce the published lengths. The word support is a list of words and not a list of slots.

**The count.** The six halves add no direction: fifteen arrays, rank fifteen with them and without them. The array holds no factor label, and the six relations are printed: each name of the two-sided action is one leptoquark direction plus or minus one colour direction, so the sixth block is a recombination and not a seventh.

**The coefficients.** The arrays are integral, each entry an integer or $i$ times an integer. In the sixteen words the two-sided action has coefficients $\pm1$ and the line has $+i$; seven colour directions and the leptoquarks are half-integral; the eighth colour direction is the exception, $-\tfrac i2$, $-\tfrac i2$, $+i$. The word support does not separate colour from leptoquarks; the signs do.

**The normalisation.** $\operatorname{tr}\bigl(\mathsf T^{2}\bigr)$ is $-2$ for the seven colour directions, $-6$ for $i\operatorname{diag}(0,1,1,-2)$ because that array is $\sqrt3\,i\lambda_8$, $-12$ for $iD$, and $-4$ for the two-sided action. Only the two-sided action normalises rationally.

**The refusal.** The split's Cartan is adapted and orthogonal with index $6$; the frame's own directions are adapted and not orthogonal with index $3$; the unimodular triple is not adapted; and no integer basis is orthonormal, because $4\digamma_{\mathrm{idx}}^{2}=-1$ has no integer solution. The obstruction is integer plus orthonormal, not normalisation as such: every direction has a trace-normalised form, and the integral frame cannot write it.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathsf A(T)$ | the array of the operator $T$ in the axis-free frame, $\mathsf A(T)_{\imath\jmath}=[Te_{\jmath}]_{\imath}$ |
| $\mathsf T$ | the array of a generator, an anti-Hermitian traceless array |
| $\mathsf w$ | the array of one of the sixteen words |
| $L_{\mathrm{axf}}(\tilde Q)$, $R_{\mathrm{axf}}(\tilde Q)$ | the arrays of left and right multiplication by the element $\tilde Q$ |
| $e_{\imath}[\,]e_{\jmath}$, $x[\,]t$ | the sixteen words, and the shorthand for them |
| word support | the set of words carrying a nonzero coefficient; not the set of nonzero slots of the array |
| $\lambda_a$ | the Gell-Mann arrays on the colour triple, zero on the line; the eight above are $i\lambda_1,\dots,i\lambda_7$ and $\sqrt3\,i\lambda_8$ |
| $E_{\imath\jmath}$ | the elementary array with $1$ in the slot $(\imath,\jmath)$ and $0$ elsewhere |
| $D$ | $\operatorname{diag}(-3,1,1,1)$, the Hermitian $B-L$ charge; the generator is $iD$; not the covariant derivative of the connection articles |
| $H_1$, $H_2$ | $i\operatorname{diag}(0,1,-1,0)$ and $i\operatorname{diag}(0,1,1,-2)$, the colour Cartan |
| $\mathfrak m$ | the six leptoquark directions, $i\bigl(E_{tj}+E_{jt}\bigr)$ and $E_{tj}-E_{jt}$ |
| $\digamma_{\mathrm{idx}}$ | the index of an integer sublattice of the traceless diagonal lattice |

## Further Reading

- [The Primordial Model: Four Lines, Fifteen Generators, Rank Three](../articles_physics/the-primordial-model-four-lines-fifteen-generators-one-declaration.html). The frame, the declaration (A), and the length column this note recomputes.
- [Charge Quantisation from the Fourth Colour: One Trace, One Third](../articles_physics/charge-quantisation-from-the-fourth-line-one-trace-one-third.html). Why the centraliser of colour forces $D$, which this note takes as given.
- [The AXF Matrices: Axis-Free, Integer Entries](../articles_physics/the-axf-matrices-axis-free-integer-entries.html). The frame, the sixteen words and the ten properties.
- [Expressing Lie Algebras via Biquaternions](../articles_internal/expressing-lie-algebras-via-biquaternions.html). The algebra as endomorphisms, the Conway words and the length.
- [Matrix Representations Conventions](../articles_maths/matrix-representations-conventions.html). The rules the displays obey: an array carries no tilde, and the operator is the object.
- [Flavour Research: The Ladder Arithmetic](Flavours/flavour-research.html). Where $D$ enters the flavour arithmetic, and what it does not give there.
