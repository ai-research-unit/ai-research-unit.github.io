# __$\mathfrak{su}(4)$ as $\mathfrak{so}(4)$ and Nine More: One Involution Explains Why the Twelve Arrays Split From the Nine__

## Introduction

**The question.** [Construction of the AXF Matrices of the Rotors of the Fifteen Generators](../../articles_physics/construction-of-the-axf-matrices-of-the-rotors.html) presents the fifteen arrays in two blocks: the twelve with real entries, then the nine with purely imaginary entries. [Construction of the AXF Matrices of the Fifteen Generators](../../articles_physics/construction-of-the-axf-matrices-of-the-fifteen-generators.html) presents six of the same arrays as three pairs $\{A_{jk},iS_{jk}\}$. **The two orders are incompatible, and the choice between them is not a matter of taste.** This note says which one is forced, and by what.

**The answer in one line.** The twelve and the nine are the two eigenspaces of a single involution of $\mathfrak{su}(4)$, so the split is fixed by the real structure of the carrier before any author chooses anything; the pairing $\{A_{jk},iS_{jk}\}$ puts one leg in each eigenspace, so it is transversal to that structure and cannot carry a statement about the carrier.

**The decomposition, which is the whole content.**
$$
\mathfrak{su}(4)=\underbrace{\mathfrak{so}(4)}_{6}\ \oplus\ \underbrace{\mathfrak{p}}_{9},\qquad
\mathfrak{p}=i\,\mathrm{Sym}_{0}(4;\mathbb{R}),\qquad 6+9=15 .
$$
**The six is a Lie algebra and the nine is not.** The six is the algebra of the real orthogonal quartet; the nine is its complement, and the bracket of two nines lands back in the six.

**What this note adds to the two companions.** The rotors article uses the split and states its consequence, that a rotor of a real array preserves $\mathbb{R}^{4}$ and a rotor of a complex one does not. **This note proves the split, counts it, identifies the nine as a symmetric space and as a representation, and answers the objection that the pairing is more economical.**

## The One Involution

### Complex Conjugation Is Minus Transpose on $\mathfrak{su}(4)$

**Two involutions are available on $4\times4$ matrices, and on $\mathfrak{su}(4)$ they are the same one.**

$$
J(X)=\bar X,\qquad \sigma(X)=-X^{\mathsf T}.
$$
**Both preserve $\mathfrak{su}(4)$ and both square to the identity.** For $J$ this is immediate; for $\sigma$ it follows from $\sigma(X)^{\dagger}=-(X^{\dagger})^{\mathsf T}=-(-X)^{\mathsf T}=\sigma(X)^{\dagger}$ being anti-hermitian, which it is because $X^{\dagger}=-X$.

**They coincide, and the proof is one line.** Since $X^{\dagger}=-X$ reads $\bar X^{\mathsf T}=-X$, transposing gives
$$
\bar X=-X^{\mathsf T}=:\sigma(X)=J(X).
$$
**Verified on every printed array, entry by entry.** There is no second real structure hiding in the frame, and the words "real" and "minus transpose" mean the same thing here.

**The consequence is that the eigenspaces are unambiguous.** A matrix of $\mathfrak{su}(4)$ is real, or purely imaginary, with no third possibility and no dependence on convention.

### The Fixed Points Are the Real Antisymmetric Arrays, and They Are $\mathfrak{so}(4)$

**A fixed point of $J$ is real, and a real anti-hermitian matrix is real antisymmetric.** So
$$
\mathfrak{su}(4)^{J=+1}=\bigl\{X\in M_4(\mathbb{R})\ :\ X^{\mathsf T}=-X\bigr\}=\mathfrak{so}(4),
$$
**the Lie algebra of $\mathrm{SO}(4)$, of dimension six.** Twelve of the printed arrays lie here: the six real planes $A_{jk}$ and the six halves $T^{L}_{a},T^{R}_{a}$. **The count of twelve is a count of names; the dimension is six, and the next section is why.**

### The Other Eigenspace Is Nine Purely Imaginary Directions

**A fixed point of $J=-1$ is purely imaginary, and $X^{\dagger}=-X$ then makes the real part symmetric.**
$$
\mathfrak{p}=\bigl\{X\in\mathfrak{su}(4)\ :\ \bar X=-X\bigr\}=\bigl\{\,iS\ :\ S\in M_4(\mathbb{R}),\ S^{\mathsf T}=S,\ \operatorname{tr}S=0\,\bigr\}.
$$
**The trace is set to zero because $\mathfrak{su}(4)$ is traceless and $iS$ inherits that.** The dimension is the number of independent entries of a symmetric $4\times4$ matrix, minus the trace:
$$
\dim\mathfrak{p}=10-1=9 .
$$
**Nine of the printed arrays lie here**: the six imaginary planes $iS_{jk}$, the corner $iD$, and the two colour diagonals $d_{2},d_{3}$. **Here the count of names and the count of dimensions agree, and that agreement is not shared by the other side.**

**The two eigenspaces are complementary, and the dimension count closes.**
$$
15=6+9 .
$$
**Nothing in this section used the corpus's particular fifteen.** The same decomposition holds for any basis of $\mathfrak{su}(4)$ adapted to the real structure; the corpus's basis happens to be adapted, because it was built from the axis-free left and right matrices of a real carrier.

## The Twelve Arrays Are Two Bases of One Six-Dimensional Algebra

**The six real planes span six dimensions, and the six halves span six dimensions, and together they still span six.**

$$
\operatorname{rank}\{A_{jk}\}=6,\qquad
\operatorname{rank}\{T^{L}_{a},T^{R}_{a}\}=6,\qquad
\operatorname{rank}\{A_{jk},T^{L}_{a},T^{R}_{a}\}=6 .
$$

**So the six real planes are a basis of $\mathfrak{so}(4)$ and the six halves are another basis of the same space.** They are not two contributions that add; they are two descriptions of one algebra, and the six relations between them are the change of basis:

| real plane | as a pair | coefficient of $T^{L}$ | coefficient of $T^{R}$ |
| --- | --- | --- | --- |
| $A_{tx}$ | $-(T^{L}_{x}+T^{R}_{x})$ | $-1$ | $-1$ |
| $A_{ty}$ | $-(T^{L}_{y}+T^{R}_{y})$ | $-1$ | $-1$ |
| $A_{tz}$ | $-(T^{L}_{z}+T^{R}_{z})$ | $-1$ | $-1$ |
| $A_{yz}$ | $-(T^{L}_{x}-T^{R}_{x})$ | $-1$ | $+1$ |
| $A_{xz}$ | $+\,(T^{L}_{y}-T^{R}_{y})$ | $+1$ | $-1$ |
| $A_{xy}$ | $-(T^{L}_{z}-T^{R}_{z})$ | $-1$ | $+1$ |

**All six were checked entry by entry.** The physics content of the table is the sentence the construction article builds the model on: **the sum keeps the plane on which left and right multiplication agree, which is the leptoquark plane, and the difference keeps the plane on which they disagree, which is the colour plane.**

**The two bases are the same shape, which is the reason the twelve can be printed side by side without a warning.** In the trace form $\langle X,Y\rangle=\operatorname{tr}(X^{\dagger}Y)$,
$$
\langle T_{a},T_{b}\rangle=\delta_{ab},\qquad
\langle A_{jk},A_{lm}\rangle=2\,\delta .
$$
**Both Gram matrices are scalar, so both bases are orthogonal, and the change of basis is a similarity.** Writing $C$ for the $6\times6$ matrix of the coefficients above,
$$
CC^{\mathsf T}=2\,\mathbb{1}_{6},\qquad \frac{C}{\sqrt2}\in \mathrm{O}(6).
$$
**So the six real planes are the six halves rotated by an orthogonal map and rescaled by $\sqrt2$.** Nothing is lost in passing from one description to the other, and that is why the twelve names cost no information.

**The objection this invites, and the answer.** Twelve names for six dimensions looks like redundancy. **It is redundancy, and it is deliberate**: the six planes say which pair of labels a generator turns, the six halves say which side of the algebra generated it, and the model needs both readings in different places. **What the count forbids is treating the twelve as twelve independent directions.**

## The Nine Arrays Are Nine Independent Directions

### The Two Summands Meet Only at Zero

**The nine adds nine new dimensions to the six, and no more.**
$$
\operatorname{rank}\{\mathfrak{so}(4)\cup\mathfrak{p}\}=15=6+9
\qquad\Longrightarrow\qquad
\mathfrak{so}(4)\cap\mathfrak{p}=\{0\}.
$$
**Equivalently: no nonzero combination of the three diagonals $iD,d_{2},d_{3}$ is real.** Every one of them is purely imaginary, so the intersection is empty at the level of a single array as well.

### The Nine Is Not a Subalgebra

**The bracket of two odd elements is even, and the bracket of an even and an odd element is odd.** Both were checked on the corpus's arrays: all $441$ ordered pairs, no exception.

$$
[\mathfrak{p},\mathfrak{p}]\subseteq\mathfrak{so}(4),\qquad
[\mathfrak{so}(4),\mathfrak{p}]\subseteq\mathfrak{p}.
$$

**The first line is the one that matters for the name.** A subspace closed under no bracket is not an algebra, and $\mathfrak{p}$ is not one: **it is the complement of a subalgebra, not a subalgebra.**

**The bracket is not merely contained, it is surjective onto the six.**
$$
\operatorname{rank}\bigl\{[X,Y]\ :\ X,Y\in\mathfrak{p}\bigr\}=6,\qquad
\operatorname{rank}\bigl\{[X,Y]\ :\ X\in\mathfrak{so}(4),\ Y\in\mathfrak{p}\bigr\}=9 .
$$
**So two odd generators always generate an even one**, which is why a commutator of two leptoquark planes can produce a colour rotation. **A reader who expects the nine to close will look for a ninth-dimensional algebra and will not find one.**

### The Nine Is the Tangent Space of $\mathrm{SU}(4)/\mathrm{SO}(4)$

**The two lines above are the two defining properties of a symmetric pair, so the pair $(\mathfrak{su}(4),\mathfrak{so}(4))$ is one.** The associated compact symmetric space is the quotient, and its dimension is the dimension of the complement:
$$
\dim\frac{\mathrm{SU}(4)}{\mathrm{SO}(4)}=15-6=9=\dim\mathfrak{p}.
$$
**So the nine is not a space of generators in the same sense as the six: it is the tangent space of the directions in which a group element leaves $\mathrm{SO}(4)$.** That is the structural reason the rotors article can say, in one sentence, that the twelve preserve $\mathbb{R}^{4}$ and the nine do not — the nine is by construction the normal direction to $\mathrm{SO}(4)$.

**The exponentiated version of the same statement.** An odd rotor returns a real matrix only at isolated values of its parameter, and the values are the same for every odd array:
$$
\exp(\theta G)\in\mathrm{SO}(4)\ \text{for an odd }G
\quad\Longleftrightarrow\quad
\theta\in\pi\mathbb{Z},
$$
**checked on the six imaginary planes and the three diagonals over a full period**, and at those points the rotor coincides with an even one: $\exp(\pi iS_{tx})=\exp(\pi A_{tx})$ and $\exp(\pi iD)=-\mathbb{1}$. **Two meetings per period, at the antipodes, is what a symmetric space's geodesics do.**

### The Nine Is a $(3,3)$ of $\mathfrak{su}(2)_L\oplus\mathfrak{su}(2)_R$

**The nine is not an unstructured complement: it is an irreducible module, and its shape is worth naming.** Write $\mathfrak{so}(4)=\mathfrak{su}(2)_L\oplus\mathfrak{su}(2)_R$, the split the six halves supply. The dimensions of the commutants of the action on $\mathfrak{p}$ are
$$
\dim\operatorname{Comm}\bigl(\mathfrak{su}(2)_L\bigr)=9,\qquad
\dim\operatorname{Comm}\bigl(\mathfrak{su}(2)_R\bigr)=9,\qquad
\dim\operatorname{Comm}\bigl(\mathfrak{so}(4)\bigr)=1 .
$$
**The last number says irreducible; the first two say the module is a tensor product of two three-dimensional pieces**, because the commutant of one factor acting on a tensor product is the full matrix algebra of the other factor, of dimension $3\times3=9$.

**The weights confirm it.** The adjoint action of $T^{L}_{z}$ on $\mathfrak{p}$ has eigenvalues $+i$, $0$, $-i$, each with multiplicity three:
$$
\operatorname{ad}\bigl(T^{L}_{z}\bigr)\big|_{\mathfrak{p}}:\quad
\{+i,+i,+i,\ 0,0,0,\ -i,-i,-i\},
$$
**which is three copies of the adjoint of $\mathfrak{su}(2)$**, and the same for $T^{R}_{z}$. So
$$
\mathfrak{p}\cong(\mathbf{3},\mathbf{3}),\qquad \dim=3\times3=9 .
$$
**This is the compact statement of what the nine is**: the leptoquark planes, the corner and the two colour diagonals together form one irreducible object of $\mathfrak{so}(4)$, not nine unrelated directions.

## Where Each Physics Family Sits

**The grading cuts across the physics grouping, and the table is the honest statement of that.**

| family | arrays in $\mathfrak{so}(4)$ | arrays in $\mathfrak{p}$ | total |
| --- | --- | --- | --- |
| the halves | $6$ | $0$ | $6$ |
| leptoquark | $3$ | $3$ | $6$ |
| colour | $3$ | $5$ | $8$ |
| $B-L$ | $0$ | $1$ | $1$ |
| total | $12$ | $9$ | $21$ names, $15$ directions |

**The leptoquark sector splits three and three, and no other sector does.** The three real leptoquark planes $A_{ta}$ rotate the quartet; the three imaginary ones $iS_{ta}$ do not. **The halves are entirely in the six**, which is the statement that these six rotations are rotations of the quartet — the physical interpretation the rotors article gives to the $12+9$ split.

**The colour sector is the surprise, and it is worth stating plainly.** Three colour arrays are real rotations and five are not, so the colour sector straddles the grading more than any other. **A reader who expects "real arrays are the halves" will be wrong**: the six real planes are leptoquark and colour, and the weak arrays are real for a different reason.

## Why the Pairing Is Transversal

**The pairing $\{A_{jk},iS_{jk}\}$ is a partition of the same printed arrays into six pairs and three singletons, and it is orthogonal to the one above.**

| pair | first leg | second leg |
| --- | --- | --- |
| $\{A_{jk},iS_{jk}\}$ | real, so in $\mathfrak{so}(4)$ | purely imaginary, so in $\mathfrak{p}$ |

**Every pair has one leg in each summand, and no pair lies inside a summand.** That is what "transversal" means here, and it is the whole of the argument.

**Why transversality disqualifies the pairing as a spine.** A spine answers one question in one sentence per block. The question the rotors article asks is whether $\exp(\theta G)$ preserves $\mathbb{R}^{4}$. **Answered on the grading, it takes one sentence for twelve arrays and one for nine.** Answered on the pairing, the same sentence has to be said six times, once per pair, because each pair contains one array of each kind. **The pairing is finer in one sense and useless in the other: it splits where the answer does not split.**

### The Strongest Objection, and the Answer

**The objection is real and it should be stated in its strongest form.** The two members of a pair share their square:
$$
A_{jk}^{2}=iS_{jk}^{2}=-\bigl(E_{jj}+E_{kk}\bigr),
$$
**so they share the closed form of their rotors, and one formula covers both.** A pairing that halves the number of closed forms is worth something, and the rotors article's own display does in fact put them side by side for exactly this reason.

**The answer is that the economy is one sentence and the split is an argument.** The shared square buys the observation that $\exp(\theta iS_{jk})$ is $\exp(\theta A_{jk})$ with $i\sin\theta$ where $\sin\theta$ was. **It buys nothing about the carrier**, because the two rotors differ precisely in what the shared square does not see. **Two matrices can share a square and act on opposite sides of a real structure; that is exactly what happens here.**

**The concession, stated so that it is not hidden.** The pairing is the right spine for a different article. In the construction article and in [the commutation table](../../articles_physics/the-commutation-table-of-the-fifteen-generators-225-entries-105-independent-80-nonzero-and-five-rules.html) the operative structure is which cells of the grid are occupied, and a pair occupies one cell-pair, so pairing is correct there. **The error would be to carry the construction article's spine into a discussion of rotors, and the error in the other direction would be to carry this spine into the construction.**

## What the Split Decides

### Which Rotors Preserve the Real Quartet

**The question the rotors article answers is decided entirely by the grading, and this is the section that makes the claim exact.**

$$
G\in\mathfrak{so}(4)\ \Longrightarrow\ \exp(\theta G)\in\mathrm{SO}(4)\ \text{for every }\theta,
\qquad
G\in\mathfrak{p}\ \Longrightarrow\ \exp(\theta G)\in\mathrm{SO}(4)\ \text{only at }\theta\in\pi\mathbb{Z}.
$$

**The first line needs no computation beyond reality and orthogonality of the exponential of an antisymmetric matrix.** The second needs the imaginary part to vanish, and it does so only at the endpoints of each half-turn.

### The Cartan Lies Entirely in the Nine

**All three diagonal arrays are odd, so the Cartan subalgebra of $\mathfrak{su}(4)$ meets $\mathfrak{so}(4)$ only at zero.**
$$
iD,\ d_{2},\ d_{3}\in\mathfrak{p}
\qquad\Longrightarrow\qquad
\mathfrak{t}\cap\mathfrak{so}(4)=\{0\},\qquad
\operatorname{rank}\mathfrak{su}(4)=3>\operatorname{rank}\mathfrak{so}(4)=2 .
$$
**The maximal torus of $\mathrm{SU}(4)$ consists of diagonal phases, and a real diagonal matrix is the identity times a real number**, so no one-parameter subgroup of the torus except the identity lies in $\mathrm{SO}(4)$.

**The two-dimensional torus that $\mathrm{SO}(4)$ does have is inside the six.** $A_{xy}$ and $A_{tz}$ commute and span an abelian subalgebra of dimension two:
$$
[A_{xy},A_{tz}]=0,\qquad \operatorname{rank}\{A_{xy},A_{tz}\}=2 .
$$
**So the maximal torus of $\mathrm{SO}(4)$ is spanned by a colour rotation and a leptoquark rotation**, which is the compact form of the statement that $\mathrm{SO}(4)$ mixes the two sectors freely.

## What This Does Not Say

**It does not say the nine is an algebra.** It is not; the bracket of two of its elements is in the six. **A reader who takes "nine generators" to mean "a ninth-dimensional Lie algebra" has taken the wrong reading, and the rank of $[\mathfrak{p},\mathfrak{p}]$ being six is the correction.**

**It does not say the physics grouping is wrong.** The grouping by boson family is correct for the classification and for the mass matrix, and the table above shows where it sits. **Two partitions of one set can both be correct and answer different questions.**

**It does not say the split is a convention of this note.** The split is the eigenspace decomposition of the involution $J$, and $J$ is fixed by the carrier. **What is a convention is the choice of the carrier; given the biquaternion quartet, nothing here is free.**

**It does not say the twelve are independent.** It says the opposite: twelve names, six dimensions, six relations. **The count of independent directions in the whole set is fifteen**, which is the count [the five counts](../../articles_physics/the-counts-of-the-fifteen-sixteen-cells-six-pairs-twelve-arrays-fifteen-generators.html) makes from the other direction.

## The Checks

| check | computation | result |
| --- | --- | --- |
| conjugation against minus transpose | $J(X)$ against $-X^{\mathsf T}$, every printed array | identical |
| the fixed points | $X$ real and anti-hermitian | real antisymmetric, $6$ |
| the other eigenspace | $\bar X=-X$ and $X^{\dagger}=-X$ | $i\,\mathrm{Sym}_{0}$, $9$ |
| the dimension count | $6+9$ | $15$ |
| the six real planes | rank as $4\times4$ arrays | $6$ |
| the six halves | rank | $6$ |
| the twelve together | rank | $6$, so two bases of one space |
| the nine | rank | $9$ |
| the summands | rank of $\mathfrak{so}(4)\cup\mathfrak{p}$ | $15$, so the intersection is $0$ |
| the grading | all $441$ brackets | $0$ violations |
| $[\mathfrak{p},\mathfrak{p}]$ | rank of the brackets | $6$ |
| $[\mathfrak{so}(4),\mathfrak{p}]$ | rank of the brackets | $9$ |
| the quotient | $15-6$ | $9$ |
| the Gram of the six halves | $\operatorname{tr}(X^{\dagger}Y)$ | $\mathbb{1}_{6}$ |
| the Gram of the six planes | $\operatorname{tr}(X^{\dagger}Y)$ | $2\,\mathbb{1}_{6}$ |
| the change of basis | $CC^{\mathsf T}$ | $2\,\mathbb{1}_{6}$ |
| the commutant of $\mathfrak{so}(4)$ on $\mathfrak{p}$ | dimension | $1$, so irreducible |
| the commutant of $\mathfrak{su}(2)_L$ on $\mathfrak{p}$ | dimension | $9$ |
| the weights of $T^{L}_{z}$ on $\mathfrak{p}$ | eigenvalues | $+i,0,-i$, each three times |
| the odd rotors in $\mathrm{SO}(4)$ | $\theta$ over one period | $\theta\in\pi\mathbb{Z}$ only |
| the Cartan | $\mathfrak{t}$ against $\mathfrak{so}(4)$ | intersection $\{0\}$ |

## Summary

**The printed arrays split twelve and nine because $\mathfrak{su}(4)$ splits that way under one involution, and the involution is complex conjugation, which on $\mathfrak{su}(4)$ is the same map as minus transpose.** The split is the eigenspace decomposition, so it is fixed by the carrier and not by the author.

**The twelve are twelve names for six dimensions.** The six real planes and the six halves are two orthogonal bases of $\mathfrak{so}(4)$, related by a change of basis that is $\sqrt2$ times an orthogonal matrix. Twelve names, six relations, six dimensions.

**The nine are nine names for nine dimensions, and they form the complement.** The nine is not a subalgebra: its self-bracket fills the six. That pair of facts makes $(\mathfrak{su}(4),\mathfrak{so}(4))$ a symmetric pair, and the nine is the tangent space of $\mathrm{SU}(4)/\mathrm{SO}(4)$. As a module of the weak pair it is a single $(\mathbf{3},\mathbf{3})$.

**The pairing $\{A_{jk},iS_{jk}\}$ is transversal to this structure, one leg in each summand.** Its one genuine economy, that the two members share a square and so share a closed form, is a fact about two matrices and not about the carrier, so it cannot serve as the spine of an argument about which rotors preserve $\mathbb{R}^{4}$.

**The split decides two things in one sentence each.** Which rotors preserve the real quartet: the even ones always, the odd ones only at $\theta\in\pi\mathbb{Z}$. And where the Cartan sits: entirely in the nine, which is why the rank of $\mathrm{SU}(4)$ exceeds the rank of $\mathrm{SO}(4)$ by one.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $J$ | Complex conjugation, $\bar X$; on $\mathfrak{su}(4)$ equal to $-X^{\mathsf T}$ |
| $\sigma$ | Minus transpose, $-X^{\mathsf T}$; the same involution as $J$ |
| $\mathfrak{so}(4)$ | The $+1$ eigenspace: real antisymmetric arrays, dimension $6$ |
| $\mathfrak{p}$ | The $-1$ eigenspace: $i\,\mathrm{Sym}_{0}(4;\mathbb{R})$, dimension $9$ |
| $\mathrm{Sym}_{0}$ | Real symmetric traceless $4\times4$ matrices |
| $\mathfrak{t}$ | The Cartan of $\mathfrak{su}(4)$, spanned by $iD,d_{2},d_{3}$ |
| $A_{jk}$ | The real plane, in $\mathfrak{so}(4)$ |
| $iS_{jk}$ | The imaginary plane, in $\mathfrak{p}$ |
| $T^{L}_{a},T^{R}_{a}$ | The halves, in $\mathfrak{so}(4)$ |
| $C$ | The $6\times6$ change of basis between the planes and the halves |
| $(\mathbf{3},\mathbf{3})$ | The irreducible $9$-dimensional module of $\mathfrak{su}(2)_L\oplus\mathfrak{su}(2)_R$ that $\mathfrak{p}$ is |

## Further Reading

- [Construction of the AXF Matrices of the Rotors of the Fifteen Generators](../../articles_physics/construction-of-the-axf-matrices-of-the-rotors.html). The article this note defends: the fifteen closed forms, and the $12+9$ split used as its spine.
- [The Fifteen AXF Matrices of the Boson Rotors in Detail](../../articles_physics/the-15-axf-matrices-of-the-boson-rotors-in-detail-every-matrix-every-boson-its-entries-its-role.html). The same $12+9$ split read one boson at a time: which rotors are real for every parameter, and which are real only at the half-turns.
- [Construction of the AXF Matrices of the Fifteen Generators](../../articles_physics/construction-of-the-axf-matrices-of-the-fifteen-generators.html). The arrays, and the pairing $\{A_{jk},iS_{jk}\}$ that this note argues is transversal.
- [The Rotors of the Fifteen Generators](../../articles_physics/the-rotors-of-the-fifteen-generators.html). Which space each rotor turns, and the three proofs that none is a boost.
- [Building the Two Bases of $\mathfrak{su}(4)$ from the Axis-Free Left and Right Matrices](structure-SU4-basis-construction.html). The two bases of the fifteen, and the step that separates them.
- [The Counts of the Fifteen](../../articles_physics/the-counts-of-the-fifteen-sixteen-cells-six-pairs-twelve-arrays-fifteen-generators.html). Names against directions, which is the count this note's rank computation reproduces.
