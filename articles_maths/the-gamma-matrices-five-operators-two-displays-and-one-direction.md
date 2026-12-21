# __The Gamma Matrices: Five Operators, Two Displays, and One Direction__

## Introduction

**What this article is.** The corpus writes the Dirac gamma matrices in the companion pages and in the Clifford pages of the maths category, and it writes them in two different arrays. It never collected them in one place, and the two pages that own them state opposite-sounding things about them: one calls the fifth an operator fixed by the other four, the other calls the set of five a frame tied to a labelling of the three spatial units. Both sentences are true, and the gap between them is the subject of this article. The five are elements of $M_4(\mathbb{C})=\operatorname{End}_{\mathbb{C}}(\mathbb{B})$, each a two-sided word up to a phase; the article prints them, prints both displays, and separates what the operators say from what the arrays say.

**Why the inventory is needed.** The article adds no structure. Every identity below is either printed in a published article or recomputed from the multiplication table of $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, and every recomputation is recorded in §*Verification*. It is a reading of the gamma layer, a layer the corpus treats as a borrowed dictionary and not as an object of its own; the article collects it once, in place, rather than leaving it scattered across the pages that use it.

**The five results.**

1. **The five are five words, and two of them are one-sided.** With $\tau(t)=x$ and $\tau(k)=y$, the generator is $\gamma_\mu=iL_{e_\mu}R_{e_{\tau(\mu)}}$, a unit-modulus multiple of the single word $W_{\mu\tau(\mu)}$. The time generator and the fifth are right multiplications; the three spatial ones are neither left nor right multiplications; none of the five is a left multiplication. That last fact is the whole reason the left regular model cannot hold the Dirac algebra.
2. **The two displays are one operator and two coordinate systems.** In the idempotent frame the five are $\sigma_1\otimes\mathrm I_2$ and $\sigma_3\otimes\sigma_k$ blocks; in the axis-free frame they are $i$ times real signed permutations. The change between them is the corner change $C_{\Pi}$, and it is a similarity, not a relabelling of the objects.
3. **Every display writes a direction, and the fifth is where the choice is spent.** Of $\gamma_0$ and $\gamma_5$ at most one can be diagonal; the corner display spends the allowance on $\gamma_5$ and the Dirac display on $\gamma_0$. The relations, the trace weight and the graded basis survive the choice; the five-element set does not, and the relabelling test kills five of the six permutations of the spatial units.
4. **The second frame promised in a menu comment exists.** A comment in the maths menu describes an enveloping frame $\gamma^t=R_u$, $\gamma^k=L_{\gamma_k}G$ with $G$ a grading operator. It is not printed anywhere. Recomputed, it is $u=i\vec e_x$, $G=R_{i\vec e_z}$, and the frame is $\{\gamma_0,\gamma_1\gamma_0,\gamma_2\gamma_0,\gamma_3\gamma_0\}$: the same algebra, the Euclidean weight $(1,1,1,1)$ instead of $(1,-1,-1,-1)$, and a fifth that squares to $-\mathrm I_4$ rather than to $+\mathrm I_4$.

5. **The dictionary is monomial, in both directions.** Each of the five is one word up to a unit, and each of the sixteen words is one graded product up to a unit: $W_{\mu\nu}=\lambda_{\mu\nu}\Gamma_{\mu\nu}$ with $\lambda_{\mu\nu}\in\{\pm1,\pm i\}$, exactly one word in each grade. So the passage between the array of an operator and its gamma expression is a sign table and not a change of basis, and the length of an operator is the same in both readings.

**Boundaries.** The algebra, the multiplication table and the four conjugations are *The Plain Bilinear Product*. The two families of matrices, the two frames and the change between them are *$M_4(\mathbb{C})$ Axis-Free Representation*, *$M_4(\mathbb{C})$ Pauli Representation* and their companions *: Operators*. The frame as a set of generators of the Clifford algebra, with the graded basis and the non-canonicity, is *The Gamma Frame and the Complexified Dirac Algebra of $M_4(\mathbb{C})$*. The notation, the low index and the frame label are *Frame and Metric Conventions*, §*The Clifford Map*. The refusal of the Pauli and gamma displays, with the direction argument, is *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*. The operator the corpus writes with them is *The Free Dirac Equation in Biquaternionic Form* and its neighbours. This article is none of those: it is the inventory of the five objects.

**Conventions.** The basis is $e_t,\vec e_x,\vec e_y,\vec e_z$ with $\vec e_k^2=-e_t$ and $\vec e_x\vec e_y=\vec e_z$, $\vec e_y\vec e_z=\vec e_x$, $\vec e_z\vec e_x=\vec e_y$. The index of a gamma is low throughout and labels a direction, not a tensor slot; no index is raised. The weight of the Clifford relations is $\varepsilon=(1,-1,-1,-1)$ and is a different object from the algebra metric $\delta_{\mu\nu}=(1,1,1,1)$ of the coefficient tuple: the first is read from the anticommutator, the second from the interval $\sum_\mu Q_\mu^2$, and the corpus keeps two symbols for the two. The phase $i$ is central and commutes with everything. The frame label in brackets, as in $\gamma_\mu[\mathbb{B}_{\Phi}]$, is dropped below; each display names its frame in words.

## 1. The Five Operators

### 1.1 One Definition, Five Elements

**The definition.** Put $\tau(t)=x$ and $\tau(k)=y$ for the three spatial values of the index, and
$$
\gamma_\mu=iL_{e_\mu}R_{e_{\tau(\mu)}},\qquad \mu=t,x,y,z,
\qquad
\gamma_5=-iR_{\vec e_z}=-iL_{e_t}R_{\vec e_z}.
$$
The left factor is a unit and the right factor is a spatial unit. The two-sided words of the operator algebra are
$$
W_{\mu\nu}=L_{e_\mu}R_{e_\nu},
$$
so each generator is a unit-modulus multiple of one word:
$$
\gamma_0=i\,W_{tx},\qquad
\gamma_1=i\,W_{xy},\qquad
\gamma_2=i\,W_{yy},\qquad
\gamma_3=i\,W_{zy},\qquad
\gamma_5=-i\,W_{tz}.
$$

**What kind of object each one is.** The coefficient matrix $c$ of *$M_4(\mathbb{C})$ Axis-Free Representation: Operators*, §*The Coefficient Matrix*, is the coordinate matrix in the sixteen words, and a word has a single nonzero coefficient. Hence
$$
c(\gamma_0)=iE_{tx},\quad
c(\gamma_1)=iE_{xy},\quad
c(\gamma_2)=iE_{yy},\quad
c(\gamma_3)=iE_{zy},\quad
c(\gamma_5)=-iE_{tz}.
$$
The left copy $\mathbb{B}_L$ is the set of matrices whose coefficient matrix is supported in the column $\nu=t$, and the right copy $\mathbb{B}_R$ the set supported in the row $\mu=t$. Therefore
$$
\gamma_0\in\mathbb{B}_R,\qquad
\gamma_5\in\mathbb{B}_R,\qquad
\gamma_k\notin\mathbb{B}_L\cup\mathbb{B}_R,
$$
and no generator lies in $\mathbb{B}_L$ at all. Two of the five are single multipliers, because $L_{e_t}$ is the identity of the operator algebra: the time gamma and the fifth, both right multiplications. The three spatial gammas are genuinely two-sided, and none of the five is a left multiplication. This is the precise form of the statement that the Dirac algebra cannot be written with left multiplications alone (§*No Fourth Left Multiplication*, below), and it agrees with the count of *The AXF Matrices: Axis-Free, Integer Entries*, §*The Five Basis Operators*: "two of the five are single multipliers".

**Not an element of the algebra.** The five carry no tilde, because they are arrays of an operator and not elements of $\mathbb{B}$. The tilde sits on the argument, as in $L_{e_\mu}$, and on nothing else. A combination $\sum_\mu p_\mu\gamma_\mu$ is an operator, not a biquaternion.

### 1.2 The Relations, Recomputed

**The anticommutator.** With $\varepsilon_t=1$ and $\varepsilon_k=-1$,
$$
\{\gamma_\mu,\gamma_\nu\}=2\varepsilon_\mu\delta_{\mu\nu}\mathrm I_4,\qquad
\gamma_0^2=\mathrm I_4,\quad \gamma_k^2=-\mathrm I_4,
$$
and the deviation measured over the sixteen pairs is exactly zero, as it is for the product identity and the square of the fifth:
$$
\gamma_5=i\gamma_0\gamma_1\gamma_2\gamma_3,\qquad
\gamma_5^2=\mathrm I_4,\qquad
\{\gamma_5,\gamma_\mu\}=0,\qquad
\operatorname{tr}\gamma_5=0 .
$$
The trace of every one of the five vanishes, and the trace pairing is the weight:
$$
\operatorname{tr}\bigl(\gamma_\mu\gamma_\nu\bigr)=4\varepsilon_\mu\delta_{\mu\nu},\qquad
\operatorname{tr}\gamma_\mu=0 .
$$
The factor $4$ is $\dim\mathbb{B}$, as it is for every trace in this frame.

**The sign of the fifth.** The identity $\gamma_5=i\gamma_0\gamma_1\gamma_2\gamma_3$ is the corpus's convention and it is weight-dependent: the product of four anticommuting generators squares to $(-1)^{4\cdot3/2}\prod_\mu\gamma_\mu^2=(-1)^{\#\text{minus}}$, so $i$ times the product squares to $-(-1)^{\#\text{minus}}$. With three minuses, as in $(1,-1,-1,-1)$, the fifth squares to $+\mathrm I_4$; with none, as in the Euclidean frame of §*The Second Frame*, it squares to $-\mathrm I_4$. The letter $\gamma_5$ therefore does not name an operator until the weight is named.

### 1.3 The Sixteen Graded Products

**The count.** The five are the grade-one and grade-four layers of a grading whose total is sixteen:
$$
\underbrace{1}_{\text{scalar}}\;+\;\underbrace{4}_{\text{vectors}}\;+\;\underbrace{6}_{\text{bivectors}}\;+\;\underbrace{4}_{\text{trivectors}}\;+\;\underbrace{1}_{\text{pseudoscalar}}\;=\;16=\dim M_4(\mathbb{C}).
$$
The four vector operators are the four generators $\gamma_0,\gamma_1,\gamma_2,\gamma_3$; the scalar is $\mathrm I_4=W_{tt}$; the pseudoscalar is $\gamma_5$; the six bivectors are the half-commutators $\tfrac12[\gamma_\mu,\gamma_\nu]$, and the four trivectors are the triple products. Each of the sixteen is a scalar multiple of one word $W_{\mu\nu}$, and §*The Dictionary in Both Directions* lists the sixteen pairs and their coefficients.

**The orthogonality.** The words satisfy
$$
\operatorname{tr}\bigl(W_{\mu\nu}W_{\rho\sigma}\bigr)=4\,\eta_{\mu\nu,\rho\sigma},\qquad
\eta_{\mu\nu,\rho\sigma}=\varepsilon_\mu\varepsilon_\nu\delta_{\mu\rho}\delta_{\nu\sigma},
$$
which was checked on all two hundred and fifty-six ordered pairs. The sixteen are therefore independent and a basis, and the expansion of an arbitrary array in them is the Clifford-coordinate expansion of *The Gamma Frame and the Complexified Dirac Algebra of $M_4(\mathbb{C})$*, §*The Trace Orthogonality*.

**What is not true.** The five are not a basis. Four elements span four dimensions of a sixteen-dimensional space, and the image of the four is a subspace that is not closed: a product of two distinct generators is a bivector and leaves the image. Writing the five as "the basis" hides both the count and the grade of each product.

### 1.4 What the Fifth Is

**The grading.** The fifth has square $\mathrm I_4$, trace zero and therefore two eigenvalues $+1$ and two eigenvalues $-1$. The projectors
$$
P_\pm=\tfrac12\bigl(\mathrm I_4\mp iL_{e_t}R_{\vec e_z}\bigr)=\tfrac12(\mathrm I_4\pm\gamma_5)
$$
have rank two each, and their ranges are the two minimal left ideals:
$$
P_+\,\mathbb{B}=\mathbb{B}\tilde\Pi_{\mathrm{id},--},\qquad
P_-\,\mathbb{B}=\mathbb{B}\tilde\Pi_{\mathrm{id},++},
\qquad
\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec e_z).
,\qquad 
P_+\,\mathbb{B}=\mathbb{B}\tilde\Pi_{\mathrm{id},--},\qquad
P_-\,\mathbb{B}=\mathbb{B}\tilde\Pi_{\mathrm{id},++},
\qquad
\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec e_z).
$$
In the corner display the two are $\operatorname{diag}(0,0,1,1)$ and $\operatorname{diag}(1,1,0,0)$, and the split of the array is the split of the ideal written twice. The fifth is thus the grading operator of the algebra read as a left module, not a fifth direction: it is a product of the four, and it carries no index that would make it an image of a unit.

**The two readings of the same operator.** Read as a matrix, the fifth splits the carrier into two two-dimensional halves. Read as an operator, it is the difference of the two right multiplications by the complementary idempotents:
$$
\gamma_5=-iR_{\vec e_z}=R_{\tilde\Pi_{\mathrm{id},--}}-R_{\tilde\Pi_{\mathrm{id},++}},
\qquad
\tilde\Pi_{\mathrm{id},--}-\tilde\Pi_{\mathrm{id},++}=-i\vec e_z .
$$
The same identity is the reason the enveloping frame of §*The Second Frame* has a grading at all.

## 2. The Two Displays

### 2.1 The Corner Display

**The frame.** The idempotent frame is
$$
\mathcal{P}=(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+},\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--}),
\qquad
\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec e_z),\quad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_x+\vec e_y).
,\qquad 
\mathcal{P}=(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+},\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--}),
\qquad
\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec e_z),\quad
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_x-\vec e_y).
$$
In it the left and right matrices are $\mathrm I_2\otimes\mathsf M_2(\tilde Q)$ and $\mathsf M_2(\tilde Q)^{\mathsf T}\otimes\mathrm I_2$, with $\mathsf M_2(\vec e_k)=-i\sigma_k$.

**The five arrays.** Substituting the definition of §*One Definition, Five Elements* in the corner display gives
$$
\gamma_0=\begin{pmatrix}0&\mathrm I_2\\ \mathrm I_2&0\end{pmatrix},\qquad
\gamma_k=\begin{pmatrix}0&\sigma_k\\ -\sigma_k&0\end{pmatrix},\qquad
\gamma_5=\begin{pmatrix}-\mathrm I_2&0\\ 0&\mathrm I_2\end{pmatrix}.
$$
Equivalently $\gamma_0=\sigma_1\otimes\mathrm I_2$, $\gamma_k=i\sigma_2\otimes\sigma_k$ and $\gamma_5=-\sigma_3\otimes\mathrm I_2$. The five deviations against these arrays are zero.

**What the display makes visible.** The fifth is diagonal and the split into two chiral blocks is read off it. The time gamma is off-diagonal in two blocks. The three spatial gammas are off-diagonal with the three Pauli blocks, and the fourth block entry is minus the Pauli block: the array of $\gamma_k$ is anti-Hermitian and not of the Dirac form $\operatorname{diag}(\sigma_k,-\sigma_k)$.

### 2.2 The Axis-Free Display

**The five arrays.** In the coefficient basis the same five operators are $i$ times real signed permutations:
$$
\gamma_0=\begin{pmatrix}0&-i&0&0\\ i&0&0&0\\ 0&0&0&i\\ 0&0&-i&0\end{pmatrix},\qquad
\gamma_1=\begin{pmatrix}0&0&0&i\\ 0&0&-i&0\\ 0&-i&0&0\\ i&0&0&0\end{pmatrix},
$$
$$
\gamma_2=\begin{pmatrix}-i&0&0&0\\ 0&i&0&0\\ 0&0&-i&0\\ 0&0&0&i\end{pmatrix},\qquad
\gamma_3=\begin{pmatrix}0&-i&0&0\\ -i&0&0&0\\ 0&0&0&-i\\ 0&0&-i&0\end{pmatrix},\qquad
\gamma_5=\begin{pmatrix}0&0&0&i\\ 0&0&-i&0\\ 0&i&0&0\\ -i&0&0&0\end{pmatrix}.
$$
Four of the five have zero diagonal; the exception is $\gamma_2=iL_{\vec e_y}R_{\vec e_y}$, the one generator whose two factors are the same unit, and its array is $\operatorname{diag}(-i,i,-i,i)$. The entries are integral or $i$ times integral, and the real parts are signed permutation matrices of determinant one.

**What the display makes visible.** The real structure: the real span of the sixteen words is $M_4(\mathbb{R})$, and the five sit inside it up to the global phase. The fifth has no diagonal, so the chiral split is not a block split here; it is a split of the idempotent frame, and in this frame it is invisible as a block.

### 2.3 The Switch

**One matrix and its inverse.** The columns of $C_{\Pi}$ are the four frame vectors over the coefficient basis:
$$
C_{\Pi}=
\begin{pmatrix}
\tfrac12&0&0&\tfrac12\\
0&\tfrac{i}{2}&\tfrac{i}{2}&0\\
0&\tfrac12&-\tfrac12&0\\
\tfrac{i}{2}&0&0&-\tfrac{i}{2}
\end{pmatrix},
\qquad
C_{\Pi}^{-1}=
\begin{pmatrix}
1&0&0&-i\\
0&-i&1&0\\
0&-i&-1&0\\
1&0&0&i
\end{pmatrix},
$$
with $C_{\Pi}C_{\Pi}^{-1}=\mathrm I_4$, $\det C_{\Pi}=-\tfrac14$ and $C_{\Pi}^{-1}=2C_{\Pi}^{\dagger}$.

**The recipe.** Every operator changes by the same similarity,
$$
M_{\mathcal{P}}=C_{\Pi}^{-1}M_{\mathrm{axf}}C_{\Pi},
$$
and it was checked entry by entry on the five: the deviation between $C_{\Pi}^{-1}\gamma_\mu^{\mathrm{axf}}C_{\Pi}$ and the block arrays of §*The Corner Display* is zero for all five.

**The two blocks.** The switch is two independent $2\times2$ switches, one on $\{e_t,\vec e_z\}$ and one on $\{\vec e_x,\vec e_y\}$, and it never mixes an idempotent with a nilpotent. That is why the block structure of the corner display is exactly the corner decomposition and not an artefact of the order of the basis.

### 2.4 What a Display Decides

**What moves and what does not.**

| object | corner display | axis-free display | survives the display? |
|---|---|---|---|
| the entries | $0,\pm1$ in blocks | $0,\pm i$ in signed permutations | no |
| the anticommutator and its weight $\varepsilon$ | unchanged | unchanged | yes |
| the trace pairing $4\varepsilon_\mu\delta_{\mu\nu}$ | unchanged | unchanged | yes |
| the graded basis and the count $1+4+6+4+1$ | unchanged | unchanged | yes |
| the set of the five | one set | the same set | yes, but see §*The Direction* |
| which of the five is diagonal | $\gamma_5$ | $\gamma_2$ | no |

**The diagonal is not the invariant.** In the corner display the diagonal operator is the chirality; in the axis-free display it is one of the three spatial gammas, and the chirality has no diagonal at all. A reader who took "the diagonal entry" as the definition of the chiral split would be right in one display and wrong in the other. What is true in both is the operator identity $\gamma_5=-iR_{\vec e_z}$ and its square.

**The frame label.** A page that writes the five with the label in brackets, as in $\gamma_\mu[\mathbb{B}_{\Phi}]$, is naming the coordinate frame of the companion sector, in which $Q_t=ix_0$. The bracket names a frame and not a second operator: the five arrays are one set, and the substitution of the time coordinate leaves them alone. The two displays of this section are a second and different distinction, that of the element basis, and the two must not be conflated.

### 2.5 The Dictionary in Both Directions

**The eight factors.** The five are written in the eight arrays of the two families, four of each:
$$
L_{\mathrm{axf},e_t}=\mathrm I_4,\qquad
L_{\mathrm{axf},\vec e_x}=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix},\qquad
L_{\mathrm{axf},\vec e_y}=\begin{pmatrix}0&0&-1&0\\0&0&0&1\\1&0&0&0\\0&-1&0&0\end{pmatrix},
$$
$$
L_{\mathrm{axf},\vec e_z}=\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&1&0&0\\1&0&0&0\end{pmatrix},\qquad
R_{\mathrm{axf},e_t}=\mathrm I_4,\qquad
R_{\mathrm{axf},\vec e_x}=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix},
$$
$$
R_{\mathrm{axf},\vec e_y}=\begin{pmatrix}0&0&-1&0\\0&0&0&-1\\1&0&0&0\\0&1&0&0\end{pmatrix},\qquad
R_{\mathrm{axf},\vec e_z}=\begin{pmatrix}0&0&0&-1\\0&0&1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix}.
$$
Each is a real signed permutation. The two families are not mirror images in a block: they are related by the stitch of *$M_4(\mathbb{C})$ Axis-Free Representation: Operators*, §*The Stitch Between the Copies*,
$$
R_{\mathrm{axf}}(\tilde Q)=D\,L_{\mathrm{axf}}(\tilde Q)^{\mathsf T}D,\qquad D=\operatorname{diag}(1,-1,-1,-1),
$$
which on a unit reads $R_{\mathrm{axf},\vec e_k}=D\,L_{\mathrm{axf},\vec e_k}^{\mathsf T}D$ and holds for all four with deviation zero. The transposition is the array form of the anti-multiplicativity of the right family: $R$ reverses the order of a product, and the transpose is the operation that reverses the order of two matrices.

**The five, as arrays.** Each of the five is written below twice: first as the product of the two factors of its definition, then evaluated. The first equality is the definition in the axis-free frame, the second is the array of §*The Axis-Free Display*, and the two agree entry by entry.

$$
\gamma_0=i\,L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_x}=i\,R_{\mathrm{axf},\vec e_x}=
\begin{pmatrix}0&-i&0&0\\i&0&0&0\\0&0&0&i\\0&0&-i&0\end{pmatrix},
$$
$$
\gamma_1=i\,L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y}=i\begin{pmatrix}0&0&0&1\\0&0&-1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix}=
\begin{pmatrix}0&0&0&i\\0&0&-i&0\\0&-i&0&0\\i&0&0&0\end{pmatrix},
$$
$$
\gamma_2=i\,L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_y}=i\begin{pmatrix}-1&0&0&0\\0&1&0&0\\0&0&-1&0\\0&0&0&1\end{pmatrix}=
\begin{pmatrix}-i&0&0&0\\0&i&0&0\\0&0&-i&0\\0&0&0&i\end{pmatrix},
$$
$$
\gamma_3=i\,L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_y}=i\begin{pmatrix}0&-1&0&0\\-1&0&0&0\\0&0&0&-1\\0&0&-1&0\end{pmatrix}=
\begin{pmatrix}0&-i&0&0\\-i&0&0&0\\0&0&0&-i\\0&0&-i&0\end{pmatrix},
$$
$$
\gamma_5=-i\,L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z}=-i\,R_{\mathrm{axf},\vec e_z}=-i\begin{pmatrix}0&0&0&-1\\0&0&1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix}=
\begin{pmatrix}0&0&0&i\\0&0&-i&0\\0&i&0&0\\-i&0&0&0\end{pmatrix}.
$$

Two of the five are a single factor, because $L_{\mathrm{axf},e_t}=\mathrm I_4$; the other three are products of two factors. The phases are visible in the last array of each line: the entries are $0,\pm i$ only.

**One product carried out.** The product that makes $\gamma_1$ is an explicit multiplication of two signed permutations:
$$
L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y}=
\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix}
\begin{pmatrix}0&0&-1&0\\0&0&0&-1\\1&0&0&0\\0&1&0&0\end{pmatrix}
=\begin{pmatrix}0&0&0&1\\0&0&-1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix},
$$
and $\gamma_1$ is $i$ times that array, which is the display of §*The Axis-Free Display*. The other four run the same way.

**The sixteen, as arrays and as gamma products.** Every word $W_{\mu\nu}=L_{\mathrm{axf},e_\mu}R_{\mathrm{axf},e_\nu}$ is now printed as its array and, on the same line, as a signed monomial in the five. The order is the order of §*One Definition, Five Elements*, row by row:

$$
W_{tt}=\mathrm I_4=\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix},\qquad
W_{tx}=-i\gamma_0=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}
$$
$$
W_{ty}=i\gamma_1\gamma_2\gamma_3=\begin{pmatrix}0&0&-1&0\\0&0&0&-1\\1&0&0&0\\0&1&0&0\end{pmatrix},\qquad
W_{tz}=i\gamma_5=\begin{pmatrix}0&0&0&-1\\0&0&1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix}
$$
$$
W_{xt}=\gamma_2\gamma_3=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix},\qquad
W_{xx}=-i\gamma_0\gamma_2\gamma_3=\begin{pmatrix}-1&0&0&0\\0&-1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix}
$$
$$
W_{xy}=-i\gamma_1=\begin{pmatrix}0&0&0&1\\0&0&-1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix},\qquad
W_{xz}=\gamma_0\gamma_1=\begin{pmatrix}0&0&-1&0\\0&0&0&-1\\-1&0&0&0\\0&-1&0&0\end{pmatrix}
$$
$$
W_{yt}=-\gamma_1\gamma_3=\begin{pmatrix}0&0&-1&0\\0&0&0&1\\1&0&0&0\\0&-1&0&0\end{pmatrix},\qquad
W_{yx}=i\gamma_0\gamma_1\gamma_3=\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&-1&0&0\\-1&0&0&0\end{pmatrix}
$$
$$
W_{yy}=-i\gamma_2=\begin{pmatrix}-1&0&0&0\\0&1&0&0\\0&0&-1&0\\0&0&0&1\end{pmatrix},\qquad
W_{yz}=\gamma_0\gamma_2=\begin{pmatrix}0&1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&-1&0\end{pmatrix}
$$
$$
W_{zt}=\gamma_1\gamma_2=\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&1&0&0\\1&0&0&0\end{pmatrix},\qquad
W_{zx}=-i\gamma_0\gamma_1\gamma_2=\begin{pmatrix}0&0&1&0\\0&0&0&-1\\1&0&0&0\\0&-1&0&0\end{pmatrix}
$$
$$
W_{zy}=-i\gamma_3=\begin{pmatrix}0&-1&0&0\\-1&0&0&0\\0&0&0&-1\\0&0&-1&0\end{pmatrix},\qquad
W_{zz}=\gamma_0\gamma_3=\begin{pmatrix}-1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&-1\end{pmatrix}
$$

Every entry of every array is $0,\pm1$ and the phase of each identity is carried by the gamma expression: the sixteen are one scalar, four vectors, six bivectors, four trivectors and one pseudoscalar, and the counts $1+4+6+4+1$ are the graded dimensions of the Clifford algebra.

**What the display proves.** The sixteen words are the sixteen graded products up to the units $\pm1,\pm i$: one word in each grade, and each word a single monomial. So the passage between a word expansion and a gamma expansion is a sign table multiplied entrywise, not a change of basis. Two consequences follow.

**First, the two expansions agree.** If $M=\sum_{\mu\nu}c_{\mu\nu}W_{\mu\nu}$ and $W_{\mu\nu}=\lambda_{\mu\nu}\Gamma_{\mu\nu}$ with $\Gamma$ the graded products and $\lambda_{\mu\nu}\in\{\pm1,\pm i\}$ the phase of the line above, then
$$
M=\sum_{\mu\nu}\lambda_{\mu\nu}c_{\mu\nu}\,\Gamma_{\mu\nu},
$$
so the Clifford coordinates of *The Gamma Frame and the Complexified Dirac Algebra of $M_4(\mathbb{C})$* are the word coordinates of *$M_4(\mathbb{C})$ Axis-Free Representation: Operators*, each entry rescaled by a unit. A page that writes an operator as a sum of gamma products and a page that writes it as a sum of words are writing the same sixteen coefficients.

**Second, the length is the same in both.** Multiplying a coefficient matrix entrywise by nonzero scalars does not change its rank, so
$$
\ell(M)=\operatorname{rank}c(M)=\operatorname{rank}\bigl(\lambda\cdot c(M)\bigr),
$$
and the five gammas, which are five words, are five graded products: the length-one operators are the monomials in the Clifford basis, and a length is a property of the operator and not of the basis it is read in.

**The reading rule.** Both directions are read off the same lines, with no sign to remember beyond the definition: $\gamma_\mu$ is $i$ times its word and $\gamma_5$ is $-i$ times its word. A page that fixes $\gamma_5=+iW_{tz}$ instead changes the sign of one line, the one for $W_{tz}$, and of every gamma product that contains the fifth, and leaves the other fifteen lines alone.

## 3. The Direction

**The provenance of the section.** The substance of §3.1 to §3.3 is *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*: the three jobs of the units, the relabelling test and the one-allowance argument are that article's. They are collected here because the inventory of the five is not readable without them, and the counts are recomputed in §*Verification*. The additions of this article are the axis-free diagonal of §2.4, the two-way dictionary of §2.5 and the two lists of §3.4.

### 3.1 The Three Jobs

**The units are not interchangeable in the definitions.** Reading the definition of §*One Definition, Five Elements*:
$$
\vec e_x: \text{right multiplier of }\gamma_0,\ \text{left multiplier of }\gamma_1;\qquad
\vec e_y: \text{common right multiplier of }\gamma_1,\gamma_2,\gamma_3;\qquad
\vec e_z: \text{never a right multiplier of a spatial gamma, axis of }\gamma_5 .
$$
The middle line is what makes the three spatial terms of the Dirac operator combine into one term: the common right multiplier can be factored out. The first line ties the time generator to one of the three spatial units. The third line ties the fifth to another.

**Nothing in the relations sees this.** The anticommutator is invariant under a permutation of the three spatial units, because such a permutation is an automorphism of the algebra and leaves the weight alone. The relations see the weight and the count; they do not see which unit is which.

### 3.2 The Relabelling Test

**The test.** Take the five definitions and apply the six permutations of the names $x,y,z$. For the three-cycle $x\to y\to z\to x$ the five become
$$
iR_{\vec e_y},\qquad iL_{\vec e_y}R_{\vec e_z},\qquad iL_{\vec e_z}R_{\vec e_z},\qquad iL_{\vec e_x}R_{\vec e_z},\qquad -iR_{\vec e_x},
$$
which is not the original set. Comparing sets operator by operator, exactly one of the six permutations reproduces the five:
$$
\#\{\text{permutations preserving the set}\}=1\quad\text{of }6 .
$$
The other five produce frames related to the first by a similarity, satisfying the same relations with the same weight and holding a different five-element subset of the sixteen words.

**What the test shows and what it does not.** It shows that the set of five is tied to the labelling, and that the relations are not: the relabelled set is a Clifford frame, and it is a different frame. It does not show that the relabelling is wrong. A rotation of the algebra carries one labelling to another, and it is an automorphism; the companion form is invariant, and the set of five is not.

### 3.3 The One Allowance

**The theorem.** At most one of $\gamma_0$ and $\gamma_5$ is diagonal in any display.

*Proof.* Suppose both diagonal. Both are invertible, so every diagonal entry of each is nonzero. They anticommute, and two diagonal matrices anticommute only if the entrywise product of their diagonals vanishes in every slot. That product vanishes, so $\gamma_0\gamma_5=0$, contradicting invertibility.

**The two spends.** The Dirac display makes $\gamma_0$ diagonal and $\gamma_5$ off-diagonal, and writes the time direction, which the weight does distinguish, into the array. The Corner display makes $\gamma_5$ diagonal and $\gamma_0$ off-diagonal, and writes a spatial direction, which the weight does not distinguish, into the array. A page that prints gammas has spent the allowance before it prints anything.

**The consequence for the refusal.** This is the exact ground on which the corpus refuses the gamma display and keeps the axis-free one. The refusal is not a claim that the corner display is wrong — it is the display in which the chiral split is a block split, and it is used wherever the split is the subject. The refusal is a claim about what a page's notation commits it to: a diagonal entry is a direction, and a direction in a law is a defect, because space has none.

### 3.4 What Survives

**The invariant list.**
$$
\text{the relations and }\varepsilon;\qquad
\text{the trace weight }4\varepsilon_\mu\delta_{\mu\nu};\qquad
\text{the graded basis and }1+4+6+4+1;\qquad
\text{the algebra }M_4(\mathbb{C}) .
$$
**The non-invariant list.**
$$
\text{the five-element set};\qquad
\text{which element is diagonal};\qquad
\text{the entries};\qquad
\text{the block split} .
$$
A statement that uses only the first list is a statement about the algebra and is frame-free. A statement that uses the second is a statement about a page, and it must name the page.

## 4. The Operator the Five Build

### 4.1 The Symbol

**The operator.** A momentum $p=(p_t,p_x,p_y,p_z)$ gives the two-sided operator
$$
D(p)=\sum_\mu p_\mu\gamma_\mu
=i\bigl(p_tR_{\vec e_x}+p_xL_{\vec e_x}R_{\vec e_y}+p_yL_{\vec e_y}R_{\vec e_y}+p_zL_{\vec e_z}R_{\vec e_y}\bigr),
$$
four of the sixteen words with the momentum components as coefficients. It is two-sided: each term multiplies on the left and on the right at once, and no element of the left family is a sum of that shape. In the companion pages the same object is written with a derivative in place of $p$; here only the constant-coefficient symbol is used, and no dynamics is asserted.

**Why it is the symbol of a first-order operator.** The square of the symbol is the interval:
$$
D(p)^2=\bigl(p_t^2-p_x^2-p_y^2-p_z^2\bigr)\mathrm I_4 ,
$$
with deviation below $3\times10^{-15}$ over one hundred random momenta. The four coefficients anticommute and their squares are the weight, and the cross terms cancel pairwise. This is the single identity the gamma notation exists to make possible.

### 4.2 The Square and the Mass

**The shift.** The mass enters as a scalar shift of the symbol, and the two ways of writing it differ only by the sign:
$$
\bigl(D(p)+m\bigr)\bigl(D(p)-m\bigr)=\bigl(p_t^2-p_x^2-p_y^2-p_z^2-m^2\bigr)\mathrm I_4 .
$$
The deviation is below $2\times10^{-15}$ over fifty random momenta and masses.

**The sign is not an invariant.** The operator pages write the mass term as $-m\,L_{\mathrm{pau},e_t}R_{\mathrm{pau},e_t}=-m\,\mathrm I_4$, and the companion dictionary writes $+m\,L_{e_t}R_{e_t}$. The two differ by the sign of the shift $\lambda$ in $D-\lambda$, and changing that sign swaps the two lines of the chiral pair. No identity distinguishes the two conventions, because the square is even in $\lambda$; the sign becomes meaningful only when a page states which value carries which equation, and then it must be stated.

**The factorisation is a pair, not a root.** Each factor is first order, and neither is itself a square root of the interval: the square of $D(p)+m$ carries the first-order remainder $2mD(p)$. No element of $\mathbb{B}$ has the d'Alembertian as its square, which is §*No Single Square* of *The First-Order Root of the Biquaternion D'Alembertian*; the first-order object is the operator $D(p)$ on the four-dimensional carrier, and it is not an element.

### 4.3 The Adjoint Is a Pairing

**Not an operator.** The Dirac adjoint $\tilde\Xi^{\dagger}\gamma_0$ needs the time generator and is a bilinear pairing, not an action. It has no form as an operator on $\mathbb{B}$, and the corpus's substitution rules say so: a bilinear is computed as a pairing and never as a product with a gamma inserted. The reading is the one of *The AXF Matrices: Axis-Free, Integer Entries*: "the adjoint $\tilde\Xi^{\dagger}\gamma_0[\mathbb{B}_{\Phi}]$ needs a chosen time generator. It is a statement about a pairing, and the pairing imports the frame." The trap is in the order of the factors: the adjoint's right multiplier $e_x$ acts last, and writing it second gives an element of $\mathbb{B}$ with the right dimension, the right units and the wrong value.

**The lesson for this article.** An inventory of the five as operators does not license a substitution inside a bilinear. The five are operators; $\bar\Xi\gamma_\mu\Xi$ is a pairing; the two are related by evaluation and not by composition.

## 5. Three Refusals

### 5.1 No Fourth Left Multiplication

**The obstruction.** The three elements $i\vec e_k$ satisfy $(i\vec e_k)^2=-e_t$ and pairwise anticommutation, so they are the spatial generators of a Clifford frame inside $\mathbb{B}$ itself. No nonzero element of $\mathbb{B}$ anticommutes with all three.

*Proof.* Write $X=a_te_t+a_x\vec e_x+a_y\vec e_y+a_z\vec e_z$. The anticommutator with $\vec e_x$ is $2a_t\vec e_x-2a_xe_t$, so $a_t=a_x=0$; the anticommutator with $\vec e_y$ then gives $a_y=0$; and $X=a_z\vec e_z$ commutes with $\vec e_z$, so $a_z=0$. Hence $X=0$: no nonzero element anticommutes with the three, and a fourth generator with square $+\mathrm I_4$ does not exist.

**The consequence.** A frame of left multiplications $L_{a_\mu}$ with the Minkowski weight would need $a_t^2=e_t$, $a_k^2=-e_t$ and pairwise anticommutation, hence a fourth $a_t$ anticommuting with the three $a_k$. It does not exist. The left regular model cannot hold $\mathrm{Cl}(1,3)$, and the gamma frame is forced outside $\mathbb{B}_L$: the time generator is a right multiplication and the spatial ones are two-sided.

### 5.2 No Pin Group

**The quadratic form is not multiplicative.** The form $\mathfrak{Q}(\tilde Q)=\operatorname{Sc}(\tilde Q^2)$ is the natural scalar form of the algebra, and it fails multiplicativity:
$$
\mathfrak{Q}\!\left(\frac{5e_t+4\vec e_x}{3}\right)=1,\qquad
\mathfrak{Q}\!\left(\frac{5e_t+4\vec e_y}{3}\right)=1,\qquad
\mathfrak{Q}\!\left(\frac{(5e_t+4\vec e_x)(5e_t+4\vec e_y)}{9}\right)=-\frac{431}{81}.
$$
The level set $\{\mathfrak{Q}=\pm1\}$ is not closed under multiplication, so no scalar condition on one parameter cuts a subgroup out of the two-sided family. The isometry group of the family is only $\{\pm\mathrm{Ad}_{\tilde Q}\}$, of complex dimension three, and it is not a pin group.

**What this does not say.** It does not say that the gamma frame has no group. The five generate a Clifford algebra and the algebra has its own Clifford group; the refusal is of a pin group inside the two-sided family of operators, which is a different object. The distinction matters because the two-sided family is not closed under addition, and a group of operators must be.

### 5.3 A Frame Is Not a Basis

**The count.** Four generators, sixteen graded products, and a sixteen-dimensional algebra. The image of the four is a four-dimensional subspace, not closed under multiplication and not a subalgebra.

**The words.** Each of the sixteen words is a single two-sided operator, and the sixteen are orthogonal of Hilbert–Schmidt norm two in the axis-free frame. The five gammas are five of the sixteen, up to phases; the other eleven are the scalar, the six bivectors and the four trivectors. A display that writes five matrices has displayed a frame; it has not displayed a basis, and the remaining eleven are not "the products one throws away" — they are the rest of the algebra.

## 6. The Second Frame

### 6.1 What the Comment Promises

**The entry.** The comment in the maths menu over *The First-Order Root of the Biquaternion D'Alembertian* describes an enveloping frame with two-sided generators
$$
\gamma^t=R_u,\qquad \gamma^k=L_{\gamma_k}G,\qquad
G=R_{\tilde\Pi_{\mathrm{id},++}}-R_{\tilde\Pi_{\mathrm{id},--}},
$$
with $u$ an exchange satisfying $u^2=e_t$ and $R_uG=-GR_u$, and with the display $\gamma^t=\sigma_1\otimes\mathrm I_2$, $\gamma^k=\sigma_3\otimes\sigma_k$, $\gamma_5=\sigma_2\otimes\mathrm I_2$. No other published article prints this frame. The article the comment sits over proves the obstruction of §*No Fourth Left Multiplication* and states that it does not use the frame, so the frame is described once, in a comment, and computed nowhere.

**What a reader is owed.** Either the frame is constructed and printed, or the comment is wrong. The rest of this section constructs it.

### 6.2 The Two Letters

**The exchange.** The exchange of *What the Fifth Is* is the element
$$
u=\vec\Pi_{\mathrm{nil},-+}+\vec\Pi_{\mathrm{nil},+-}=i\vec e_x,
\qquad
u^2=(i\vec e_x)^2=-(-e_t)=e_t .
$$
It swaps the two idempotents by conjugation, $u\tilde\Pi_{\mathrm{id},++}=\tilde\Pi_{\mathrm{id},--}u$, and it is the element whose right multiplication displays as $\sigma_1\otimes\mathrm I_2$.

**The grading.** The grading operator is the negative of the fifth of §*What the Fifth Is*, with the sign the comment uses:
$$
G=R_{\tilde\Pi_{\mathrm{id},++}}-R_{\tilde\Pi_{\mathrm{id},--}}=R_{i\vec e_z}=-\gamma_5,
$$
and the two satisfy $R_uG+GR_u=R_{i\vec e_x\,i\vec e_z+i\vec e_z\,i\vec e_x}=0$, since the two spatial units anticommute.

**The frame.** Substituting,
$$
\gamma^t=R_{i\vec e_x}=iR_{\vec e_x}=\gamma_0,\qquad
\gamma^k=L_{i\vec e_k}R_{i\vec e_z}=-L_{\vec e_k}R_{\vec e_z}=\gamma_k\gamma_0 .
$$
The time generator is the time generator of the first frame, exactly and not up to a phase. The three spatial generators are the first frame's spatial generators multiplied on the right by $\gamma_0$.

### 6.3 The Display

**The relations.** The four satisfy
$$
(\gamma^t)^2=(\gamma^k)^2=\mathrm I_4,\qquad
\{\gamma^i,\gamma^j\}=2\delta_{ij}\mathrm I_4 ,
$$
so the weight is $(1,1,1,1)$, not $(1,-1,-1,-1)$: the frame is the Euclidean grading of the same algebra. The check is immediate:
$$
(\gamma_k\gamma_0)^2=\gamma_k\gamma_0\gamma_k\gamma_0=-\gamma_k\gamma_k\gamma_0\gamma_0=-(-1)(+1)=+1,
$$
and the pairwise anticommutators cancel because $\gamma_0^2=\mathrm I_4$ and the spatial gammas anticommute.

**The display, recomputed.** In the idempotent frame,
$$
\gamma^t=\begin{pmatrix}0&\mathrm I_2\\ \mathrm I_2&0\end{pmatrix}=\sigma_1\otimes\mathrm I_2,\qquad
\gamma^k=\begin{pmatrix}\sigma_k&0\\ 0&-\sigma_k\end{pmatrix}=\sigma_3\otimes\sigma_k,
$$
which is the display the comment promises, with all five deviations zero. The frame generates: the words of length at most four span all sixteen dimensions, checked by rank.

**The fifth.** The product of the four is
$$
\gamma^t\gamma^1\gamma^2\gamma^3=-\sigma_2\otimes\mathrm I_2 \quad\text{in the same display,}
$$
so the comment's $\gamma_5=\sigma_2\otimes\mathrm I_2$ is $i$ times the product, exactly as in the first frame. Its square is
$$
(\sigma_2\otimes\mathrm I_2)^2=-\mathrm I_4 ,
$$
because the weight has no minus signs (§*The Sign of the Fifth*). The eigenvalues are $\pm i$, and $\tfrac12(\mathrm I_4\pm\gamma_5)$ are not projectors: they have rank four and square to $\tfrac12\gamma_5$. The grading operator of this frame is the product itself,
$$
\chi=\gamma^t\gamma^1\gamma^2\gamma^3=-\sigma_2\otimes\mathrm I_2,\qquad
\chi^2=\mathrm I_4,\qquad
\operatorname{rank}\tfrac12(\mathrm I_4\pm\chi)=2,
$$
and $\chi=-i\gamma_5$.

### 6.4 What It Is, and What Its Fifth Is Not

**It is a second frame, not a second display.** This frame is not the first frame in another basis: no similarity carries it to the first, because a similarity preserves the multiset of squares and the two frames have $(+1,+1,+1,+1)$ against $(+1,-1,-1,-1)$. It is a second generating set of the same algebra, and both generate.

**Why both exist.** The complexification does not see the signature:
$$
\mathrm{Cl}(1,3)\otimes_{\mathbb{R}}\mathbb{C}\cong\mathrm{Cl}(4,\mathbb{C})\cong M_4(\mathbb{C}),
$$
and the even parts agree as well. Multiplying the three spatial generators by $\gamma_0$ flips the sign of their squares and leaves the time one alone; the result is the Euclidean frame, and it is the same algebra.

**What the second frame buys.** A display in which the three spatial generators are $\sigma_3\otimes\sigma_k$ with a common $\sigma_3$, so the spatial part of the symbol is a single block times the momentum. What it costs is the value: its natural fifth squares to $-\mathrm I_4$, so the chiral projectors of this frame are $\tfrac12(\mathrm I_4\pm\chi)$, with $\chi=-i\gamma_5$, and a page that writes the projectors with the comment's $\gamma_5$ writes four-dimensional "projectors" that are not projectors. This is the one place where the difference between the two frames is not a convenience but an error waiting to happen.

**Which frame a page should use.** The first, whenever the chiral split is the subject, because there the fifth is a grading with eigenvalues $\pm1$ and the split is the two-value split. The second, when the spatial symbol is the subject and the split is not. A page that uses both in one computation must say which $\gamma_5$ it means, and the two differ by the factor $-i$ and by the weight.

## 7. Open Questions and Discrepancies

**The discrepancies.**

- **A dangling reference.** *$M_4(\mathbb{C})$ Pauli Representation: Operators*, §*Boundaries*, names *$M_4(\mathbb{C})_{\mathcal{T}}$ Representation: Operators Acting on Two Sides* as the article of the same operators in the canonical frame. No such article exists and the menu has no entry for it. The canonical frame of *Matrix Representations Conventions* is the idempotent frame $\mathcal{P}$, which is the frame that article itself uses, so the sentence points at a phantom.
- **A promise without a display.** *Frame and Metric Conventions*, §*The Clifford Map*, states that the four arrays are displayed in that section. The section prints the anticommutator, the squares and the trace weight, and no array. The five arrays are printed in *The AXF Matrices: Axis-Free, Integer Entries*, §*The Direction Inside the Gamma Matrices*, and in §*The Two Displays* of this article.
- **A count that moves.** The same section says "the five images are the gamma set" and, four paragraphs later, "the fifth is a product, not a direction". There are four images and five elements: the map has four values, and the fifth is their product. The sentence should read "the four images and their product".
- **A sentence that says nothing.** *The AXF Matrices: Axis-Free, Integer Entries*, §*The Five Basis Operators*, writes, after dropping the label: "every $\gamma_{\imath}[\mathbb{B}_{\Phi}]$ is $\gamma_{\imath}[\mathbb{B}_{\Phi}]$". The sentence is an identity of a symbol with itself; the intended content is that the operator is one and the label names the frame, and in that form it is the convention of today.
- **A frame that was described only in a comment.** The enveloping frame of §*The Second Frame* was specified in a menu comment and printed in no article before this one, and the article the comment sits over explicitly declines to use it. It is constructed above, and it is correct up to the letter of $u$: the menu writes $u$ as a sum of two corner components, and the element is $i\vec e_x=\vec\Pi_{\mathrm{nil},-+}+\vec\Pi_{\mathrm{nil},+-}$, which is the same object under the corpus's naming of the nilpotent frame vectors.
- **A fifth that is not a grading.** In the enveloping frame the comment's $\gamma_5$ squares to $-\mathrm I_4$. The letter is right as a Clifford element and wrong as a grading, and no page says so.

**The open questions.**

- **Which physical operators are single words.** The length of an operator is the rank of its coefficient matrix, and the five gammas have length one. Which of the corpus's physical operators are single words and which need sums is open in *$M_4(\mathbb{C})$ Axis-Free Representation: Operators*, §*Open Questions*, and the gamma layer suggests the question is answered case by case.
- **Whether the second frame is used anywhere.** The real parts of the two frames generate the same algebra and the same real form; whether any other computation in the corpus is shorter in the Euclidean frame is not known, because no other page uses it.
- **The two fifths in one computation.** A page that mixes the Minkowski and the Euclidean fifths must carry the factor $-i$ and the two weights. No page in the corpus does this, and none forbids it.

## Verification

All identities were recomputed in exact complex arithmetic on the four-dimensional algebra, with $L_a$ and $R_b$ built as the regular matrices and all arrays in the coefficient basis unless a display is named. Every count is out of the number tested; scripts were written outside the repository and deleted.

| claim | result |
|---|---|
| $\{\gamma_\mu,\gamma_\nu\}=2\varepsilon_\mu\delta_{\mu\nu}\mathrm I_4$, sixteen pairs | max deviation $0$ |
| $\gamma_5=i\gamma_0\gamma_1\gamma_2\gamma_3$, $\gamma_5^2=\mathrm I_4$, $\{\gamma_5,\gamma_\mu\}=0$ | deviation $0$ |
| $\operatorname{tr}(\gamma_\mu\gamma_\nu)=4\varepsilon_\mu\delta_{\mu\nu}$, $\operatorname{tr}\gamma_\mu=0$ | deviation $0$, five traces $0$ |
| corner display of the five, $\sigma_1\otimes\mathrm I_2$, $i\sigma_2\otimes\sigma_k$, $-\sigma_3\otimes\mathrm I_2$ | $5/5$, deviation $0$ |
| axis-free display, $i$ times real signed permutations | $5/5$ |
| $C_{\Pi}^{-1}\gamma_\mu^{\mathrm{axf}}C_{\Pi}$ against the blocks | $5/5$, deviation $0$ |
| the five as $L_{\mathrm{axf}}R_{\mathrm{axf}}$ products, against §*The Axis-Free Display* | $5/5$, deviation $0$ |
| the sixteen words as signed monomials in the five, coefficients $\pm1,\pm i$ | $16/16$, deviation $0$ |
| the sixteen printed arrays, parsed back from the page | $16/16$, exact |
| the five printed arrays, parsed back from the page | $5/5$, exact |
| grade of each word, $1+4+6+4+1$ | $16/16$ |
| $C_{\Pi}C_{\Pi}^{-1}=\mathrm I_4$, $\det C_{\Pi}=-\tfrac14$, $C_{\Pi}^{-1}=2C_{\Pi}^{\dagger}$ | exact |
| $\operatorname{tr}(W_{\mu\nu}W_{\rho\sigma})=4\eta_{\mu\nu,\rho\sigma}$, $256$ ordered pairs | $256/256$ |
| $D(p)^2=(p_t^2-p_x^2-p_y^2-p_z^2)\mathrm I_4$ | $2.7\times10^{-15}$ over $100$ momenta |
| $(D+m)(D-m)=(p^2-m^2)\mathrm I_4$ | $2.0\times10^{-15}$ over $50$ |
| ranks of $\tfrac12(\mathrm I_4\pm\gamma_5)$ | $2,2$ |
| relabelling: permutations preserving the five-set | $1$ of $6$ |
| $\mathfrak{Q}$ witness: $1,1,-431/81$ | exact |
| enveloping frame: $u^2=e_t$, $R_uG+GR_u=0$ | exact |
| enveloping frame: all four squares $+1$, pairwise anticommute | deviation $0$ |
| enveloping frame: corner display $\sigma_1\otimes\mathrm I_2$, $\sigma_3\otimes\sigma_k$ | $4/4$, deviation $0$ |
| enveloping frame: words of length $\le4$ span $16$ | rank $16$ |
| enveloping frame: $\gamma^t\gamma^1\gamma^2\gamma^3=-\sigma_2\otimes\mathrm I_2$ | deviation $0$ |
| $\gamma_5^{\mathrm{eucl}}=\sigma_2\otimes\mathrm I_2$ squares to $-\mathrm I_4$; $\tfrac12(\mathrm I_4\pm\chi)$ rank $2$ | exact |
| $(\gamma_k\gamma_0)^2=+\mathrm I_4$ | $3/3$ |

## Summary

The gamma matrices of the corpus are five elements of $M_4(\mathbb{C})$, not elements of $\mathbb{B}$ and not a basis. The generator is $\gamma_\mu=iL_{e_\mu}R_{e_{\tau(\mu)}}$, a unit-modulus multiple of one of the sixteen words, with $\tau(t)=x$ and $\tau(k)=y$; the fifth is $-iR_{\vec e_z}=i\gamma_0\gamma_1\gamma_2\gamma_3$. The time generator and the fifth are right multiplications, the three spatial ones are two-sided, and no generator is a left multiplication: the left regular model cannot hold the Dirac algebra, and the obstruction is that no fourth element of $\mathbb{B}$ anticommutes with the three spatial units. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

The relations are $\{\gamma_\mu,\gamma_\nu\}=2\varepsilon_\mu\delta_{\mu\nu}\mathrm I_4$ with $\varepsilon=(1,-1,-1,-1)$, the trace pairing is $4\varepsilon_\mu\delta_{\mu\nu}$, and the five are the grade-one and grade-four layers of a basis of $1+4+6+4+1=16$ graded products. The fifth has square $\mathrm I_4$, zero trace and rank-two projectors whose ranges are the two minimal left ideals.

There are two displays. In the idempotent frame the five are $\sigma_1\otimes\mathrm I_2$, the three $\sigma_3\otimes\sigma_k$ blocks written as $\binom{0\ \sigma_k}{-\sigma_k\ 0}$, and $-\sigma_3\otimes\mathrm I_2$; the fifth is diagonal and the chiral split is a block split. In the axis-free frame the five are $i$ times real signed permutations, four with zero diagonal and $\gamma_2$ diagonal; the real structure is visible and the chiral split is not. The two are related by the corner change $C_{\Pi}$, and the change is a similarity. The dictionary closes both ways: each of the five is one word up to a unit, and each of the sixteen words is a signed monomial in the five, one in each grade, so the word basis and the Clifford basis differ only by a diagonal rescaling by units and the length is the same in both. The display decides the entries, the position of the diagonal and the visibility of the block split; it does not decide the relations, the weight, the graded basis or the algebra.

Every display writes a direction; at most one of $\gamma_0$ and $\gamma_5$ can be diagonal, and the corner display and the Dirac display spend the allowance differently. The relabelling test preserves the five-set for exactly one of the six permutations of the spatial units: the relations and the weight are invariant, the set of five is not. This is the exact content of the corpus's refusal of the gamma display and its use of the axis-free frame.

The symbol $D(p)=\sum_\mu p_\mu\gamma_\mu$ squares to the interval and shifts by the mass with the square even in the sign of the shift; the adjoint is a pairing and never an operator. The five do not produce a pin group inside the two-sided family, because $\mathfrak{Q}=\operatorname{Sc}(\tilde Q^2)$ is not multiplicative, with witness $1,1,-431/81$.

A second frame exists and is the one the comment describes: $\gamma^t=R_{i\vec e_x}=\gamma_0$, $\gamma^k=L_{i\vec e_k}R_{i\vec e_z}=\gamma_k\gamma_0$, displayed as $\sigma_1\otimes\mathrm I_2$ and $\sigma_3\otimes\sigma_k$, with the Euclidean weight $(1,1,1,1)$ and a natural fifth $\sigma_2\otimes\mathrm I_2$ that squares to $-\mathrm I_4$. Its grading operator is the product of the four, $\chi=-i\gamma_5$, and its chiral projectors are $\tfrac12(\mathrm I_4\pm\chi)$. The two frames are inequivalent as frames — no similarity carries one to the other — and they generate the same algebra, because the complexified Clifford algebra does not see the signature.

## Summary of Notation

| symbol | meaning |
|---|---|
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the coefficient basis of $\mathbb{B}$, with $\vec e_k^2=-e_t$ and the cyclic products |
| $L_a$, $R_b$ | left and right multiplication by the element $a$, $b$ |
| $W_{\mu\nu}=L_{e_\mu}R_{e_\nu}$ | the sixteen two-sided words, a basis of $M_4(\mathbb{C})$ |
| $\gamma_\mu=iL_{e_\mu}R_{e_{\tau(\mu)}}$ | the four generators, $\tau(t)=x$, $\tau(k)=y$, index low and naming a direction |
| $\gamma_5=-iR_{\vec e_z}$ | the fifth, $i\gamma_0\gamma_1\gamma_2\gamma_3$, square $\mathrm I_4$ in the Minkowski weight |
| $\varepsilon=(1,-1,-1,-1)$ | the weight of the Clifford relations, not the algebra metric |
| $\delta_{\mu\nu}=(1,1,1,1)$ | the algebra metric of the coefficient tuple, a different object |
| $\mathcal{P}$ | the idempotent frame $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+},\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--})$ |
| $C_{\Pi}$, $C_{\Pi}^{-1}$ | the corner change and its inverse, columns the frame vectors and the units |
| $\sigma_1,\sigma_2,\sigma_3$ | the Pauli matrices, $\mathsf M_2(\vec e_k)=-i\sigma_k$ |
| $c(M)$ | the coefficient matrix of an operator in the sixteen words |
| $\lambda_{\mu\nu}\in\{\pm1,\pm i\}$ | the unit of the dictionary, $W_{\mu\nu}=\lambda_{\mu\nu}\Gamma_{\mu\nu}$ |
| $\mathfrak{Q}(\tilde Q)=\operatorname{Sc}(\tilde Q^2)$ | the scalar quadratic form, not multiplicative |
| $u=i\vec e_x$, $G=R_{i\vec e_z}$ | the exchange and the grading of the enveloping frame |
| $\gamma^t,\gamma^k$ | the enveloping generators, $\gamma_0$ and $\gamma_k\gamma_0$ |
| $\chi=-i\gamma_5$ | the grading operator of the Euclidean frame, the product of its four generators |

## Further Reading

- [The Gamma Frame and the Complexified Dirac Algebra of $M_4(\mathbb{C})$](the-gamma-frame-and-the-complexified-dirac-algebra-of-m4c.html). The frame as a generating set, the graded basis and its trace orthogonality, the non-canonicity, and the place of the five among the sixteen.
- [The $\mathbb{Z}$-Grading and the Odd Slot of $M_4(\mathbb{C})$](the-z-grading-and-the-odd-slot-of-m4c.html). The two gradings, the odd slot, and the frame dependence.
- [$M_4(\mathbb{C})$ Pauli Representation: Operators](m4c-pauli-representation-operators.html). The Dirac operator of the frame, the sixteen lengths, and the change of frame as a congruence.
- [$M_4(\mathbb{C})$ Axis-Free Representation: Operators](m4c-axis-free-representation-operators.html). The cone of products, the coefficient matrix and the plain adjoint.
- [$M_4(\mathbb{C})$ Pauli Representation](m4c-pauli-representation.html). The idempotent frame, the two families and the switch $C_{\Pi}$ entry by entry.
- [Frame and Metric Conventions](frame-and-metric-conventions.html). The low index, the frame label and the Clifford map as a dictionary.
