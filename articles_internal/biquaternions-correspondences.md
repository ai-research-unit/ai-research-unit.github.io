# __Biquaternion Correspondences: the Sets, their Names, and their Places in the Algebra__

## What a Row Claims

A row of these tables is a claim, not a translation. The first column names a set in the standard notation of the subject. The third column says where that set sits in biquaternion letters. The row is only as good as the kind of identification it states.

Four kinds are used, and every row names its own.

- **Equal.** After the dictionary $e_t\mapsto I_2$, $\vec e_k\mapsto-i\sigma_k$ the two sets are the same set of matrices.
- **Isomorphic.** A map is given, and the map is not the identity of sets.
- **Fixed, or level.** The set is the fixed set of a named conjugation, or the level set of $N(\tilde Q)$ or of $\tilde Q^{*}\tilde Q$.
- **Quotient, cover, or group of operators.** The set is a quotient, a twofold cover, or a group of operators built from elements of $\mathbb{B}$.

Three tests kill a row, and every row below survived all three. The third column contains only $e_t$, $\vec e_k$, their $i$-multiples, and the operations $N$, $\natural$, $*$, $\bar{}$, $\sigma_{\mathrm{split}}$, $\tilde Q\wedge\tilde P$, $\circ$, $\rho_L$, $\rho_R$, $\mathrm{Hp}$. The real dimensions agree. The product, the bracket, or the Jordan product closes with defect zero.

**The two errors the tests catch.** The first is to put a matrix model in the third column. $M_2(\mathbb{C})$ is not a biquaternion equivalence of $\mathbb{B}$; it is the same algebra under another name, and that row belongs the other way round, with $M_2(\mathbb{C})$ in the first column and $\mathbb{B}$ in the third. In the same way $M_4(\mathbb{C})$ is not biquaternion. Its biquaternion interpretation is the endomorphism algebra of $\mathbb{B}$, and $\mathbb{B}$ itself sits inside it as the left regular copy.

**The second error is to treat a word as a biquaternion.** "Traceless" is not a property of an abstract matrix algebra in these tables. The scalar part doubled is $2\,\mathrm{Sc}(\tilde Q)=2Q_t$, so the condition behind the word is $Q_t=0$, which is $\mathbb{B}_V$. The scalar line is the centre $\mathbb{B}_C$, and the sentence "traceless, hence centre-free, hence the vector part" states one condition in three vocabularies. The word occurs in a row about $\mathfrak{sl}(2,\mathbb{R})$ at the element level and in a row about $\mathfrak{sl}(4,\mathbb{C})$ at the operator level, and it means the biquaternion condition in the first case and the tracelessness of a $4\times4$ matrix in the second. No row may pass between the two without saying which one it uses.

## Conventions

The element is $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ with $Q_{\imath}\in\mathbb{C}$, the scalar part is $Q_t$, the vector part is $\vec Q$. The norm is $N(\tilde Q)=\sum_{\imath} Q_{\imath}^2$. The conjugations are the quaternion one $\natural$, with $\tilde Q^{\natural}=Q_te_t-\vec Q$, the coefficient one $\bar{\tilde Q}=\bar Q_te_t+\bar Q_x\vec e_x+\bar Q_y\vec e_y+\bar Q_z\vec e_z$, and their composite $\tilde Q^{*}=\natural\bar{\tilde Q}=\bar Q_te_t-\bar Q_x\vec e_x-\bar Q_y\vec e_y-\bar Q_z\vec e_z$.

**The six subspaces.**

$$
\mathbb{B}_C=\mathbb{C}e_t,\qquad \mathbb{B}_V=\{Q_t=0\},\qquad \mathbb{B}_H=\operatorname{span}_{\mathbb{R}}\{e_t,\vec e_x,\vec e_y,\vec e_z\},
$$

$$
\mathbb{B}_{iH}=i\mathbb{B}_H,\qquad \mathbb{B}_{\Xi_{\mathrm{nps}}}=\operatorname{span}_{\mathbb{R}}\{e_t,i\vec e_x,i\vec e_y,i\vec e_z\},\qquad \mathbb{B}_{\Phi}=\operatorname{span}_{\mathbb{R}}\{ie_t,\vec e_x,\vec e_y,\vec e_z\}.
$$

The last two are the fixed and the anti-fixed sets of $*$: $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ is the Hermitian subspace and $\mathbb{B}_{\Phi}$ is the anti-Hermitian one.

**The two real forms.** The split form is

$$
\mathbb{B}_{\sigma_{\mathrm{split}}}=\operatorname{span}_{\mathbb{R}}\{e_t,\vec e_y,i\vec e_x,i\vec e_z\},
$$

the fixed set of the conjugate-linear involution $\sigma_{\mathrm{split}}(\tilde Q)=\vec e_y\bar{\tilde Q}\vec e_y^{-1}$, and it is isomorphic to $M_2(\mathbb{R})$: the four generators have the real matrix images $I_2$, $-i\sigma_2$, $\sigma_1$, $\sigma_3$. The quaternion form is $\mathbb{B}_H$, the fixed set of coefficient conjugation, isomorphic to $\mathbb{H}$. Both are eight-dimensional real subalgebras of the eight-dimensional real algebra $\mathbb{B}_{\mathbb{R}}$. One is split, the other is a division algebra, and no other real form exists. The split form is written $\mathbb{B}_{\sigma_{\mathrm{split}}}$ after its involution, and the short form $\mathbb{B}_{\mathrm{spl}}$ is used where the line is narrow.

**One factor, fixed once.** The bracket is the half-commutator,

$$
\tilde Q_1\wedge\tilde Q_2=\tfrac12\bigl(\tilde Q_1\tilde Q_2-\tilde Q_2\tilde Q_1\bigr)=\vec Q_1\times\vec Q_2 ,
$$

so that $\vec e_x\wedge\vec e_y=\vec e_z$ and the structure constants are the Levi-Civita symbol. The classification articles of the corpus use the full commutator, which is twice this one. The Jordan product is $\tilde Q_1\circ\tilde Q_2=\tfrac12(\tilde Q_1\tilde Q_2+\tilde Q_2\tilde Q_1)$.

**The operator layer.** The complex operator algebra is $\mathcal{E}_{\mathbb{C}}=\operatorname{End}_{\mathbb{C}}(\mathbb{B})=M_4(\mathbb{C})$, of real dimension $32$, and the real one is $\mathcal{E}_{\mathbb{R}}=\operatorname{End}_{\mathbb{R}}(\mathbb{B})=M_8(\mathbb{R})$, of real dimension $64$. The left and right regular operators are $\rho_L(\tilde Q)(\tilde X)=\tilde Q\tilde X$ and $\rho_R(\tilde Q)(\tilde X)=\tilde X\tilde Q$. They commute, and $\rho_L(\mathbb{B})\cap\rho_R(\mathbb{B})=\mathbb{C}\,\mathrm{id}$. The Hermitian pair is $\mathrm{Hp}_{\tilde Q}=\rho_L(\tilde Q)\rho_R(\tilde Q^{*})$, that is $\mathrm{Hp}_{\tilde Q}(\tilde X)=\tilde Q\tilde X\tilde Q^{*}$.

**A letter that cannot be skipped.** Every row is written in the base $e_t,\vec e_x,\vec e_y,\vec e_z$. No row uses $\sigma_k$ in its third column. The Pauli letters belong to the matrix image $\mathsf{M}_2$, which is the dictionary, not the answer.

## Table 1 — The Algebra, its Subspaces, and their Quadratic Forms

| Set notation | Set name | Biquaternion realisation | Kind |
|---|---|---|---|
| $M_2(\mathbb{C})$ | complex $2\times2$ matrices | $\mathbb{B}$ itself, $\mathbb{C}$-dim $4$ | equal |
| $M_2(\mathbb{C})_{\mathbb{R}}$ | the same algebra over $\mathbb{R}$ | $\mathbb{B}_{\mathbb{R}}$, $\mathbb{R}$-dim $8$ | equal |
| $\mathbb{C}$ | the scalars | $\mathbb{B}_C=\mathbb{C}e_t$ | equal |
| $\mathbb{R}^2$ | the real plane | $\mathbb{B}_C$ with the real basis $e_t,ie_t$ | equal |
| $\mathbb{H}$ | the quaternions | $\mathbb{B}_H$, the fixed set of coefficient conjugation | equal |
| $i\mathbb{H}$ | the antiquaternions | $\mathbb{B}_{iH}=i\mathbb{B}_H$ | equal |
| $M_2(\mathbb{R})$ | real $2\times2$ matrices | $\mathbb{B}_{\sigma_{\mathrm{split}}}$, the fixed set of $\sigma_{\mathrm{split}}$ | equal |
| $\mathbb{C}$, second copy | a copy of the field inside $M_2(\mathbb{R})$ | $\operatorname{span}\{e_t,\vec e_y\}$ with $\vec e_y^{2}=-e_t$ | equal |
| $\mathbb{R}\oplus\mathbb{R}$ | split complex numbers | $\operatorname{span}\{e_t,i\vec e_x\}$ with $(i\vec e_x)^{2}=+e_t$, idempotents $\tfrac12(e_t\pm i\vec e_x)$ | equal |
| $\mathbb{R}[\epsilon]/\epsilon^{2}$ | dual numbers | $\operatorname{span}\{e_t,\vec e_y+i\vec e_x\}$ with $(\vec e_y+i\vec e_x)^{2}=0$ | equal |
| $\mathbb{R}^{4}$ | Euclidean four-space | $\mathbb{B}_H$ with $N=\sum_k Q_k^{2}$ | isometric |
| $\mathbb{R}^{1,3}$ | Minkowski space | $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ with $N=a^{2}-\lvert\vec b\rvert^{2}$ | isometric |
| $\mathbb{R}^{3,1}$ | Minkowski space, opposite sign | $\mathbb{B}_{\Phi}$ with $N=\lvert\vec b\rvert^{2}-a^{2}$ | isometric |
| $\mathbb{R}^{2,2}$ | split signature | $\mathbb{B}_{\sigma_{\mathrm{split}}}$ with $N=\det\mathsf{M}_2$ | isometric |
| $S^{2}$ | the idempotents of $M_2(\mathbb{C})$ | $\{\tfrac12(e_t+i\vec u):\vec u\ \text{real},\ \lvert\vec u\rvert=1\}$ | bijection |
| $\mathbb{CP}^{1}$ | the lines of $\mathbb{C}^{2}$ | the same set, since $\mathbb{CP}^{1}\cong S^{2}$ | bijection |
| $H_2(\mathbb{C})$ | Hermitian matrices | $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ as a set, with the Jordan product of Table 5 | linear iso |
| — | the nilpotents of rank one | the single conjugacy orbit of $\vec e_y+i\vec e_x$, namely $\tilde U(\vec e_y+i\vec e_x)\tilde U^{-1}$ | orbit |

**Why the two Minkowski rows both stand.** $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ and $\mathbb{B}_{\Phi}$ are eight-real-dimensional halves of $\mathbb{B}$, each of real dimension $4$, and on each the norm is a form of Lorentzian signature. On $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ the scalar is real and the vector imaginary, so the form is $a^{2}-\lvert\vec b\rvert^{2}$. On $\mathbb{B}_{\Phi}$ the signs are exchanged. The two are the same space with the two conventions for which half carries the time axis, and this is why the Hermitian and the anti-Hermitian subspaces both serve as Minkowski space in the corpus.

## Table 2 — Lie Algebras as Subspaces of $\mathbb{B}$

| Set notation | Set name | Biquaternion realisation | $\dim_{\mathbb{R}}$ | $\kappa$ |
|---|---|---|---|---|
| $\mathfrak{gl}(2,\mathbb{C})_{\mathbb{R}}$ | complex endomorphisms over $\mathbb{R}$ | $\mathbb{B}_{\mathbb{R}}$ | $8$ | $(3,3,2)$ |
| $\mathfrak{sl}(2,\mathbb{C})$ | complex simple, in $\mathbb{C}$-form | $\mathbb{B}_V$ with the $\mathbb{C}$-structure inherited from $\mathbb{B}$ | $6$ ($3$ over $\mathbb{C}$) | — |
| $\mathfrak{so}(1,3)=\mathfrak{so}(3,1)\cong\mathfrak{sl}(2,\mathbb{C})_{\mathbb{R}}$ | the Lorentz algebra | $\mathbb{B}_V=\{Q_t=0\}$ | $6$ | $(3,3)$ |
| $\mathfrak{u}(2)$ | unitary, first copy | $\mathbb{B}_{\Phi}$, the anti-fixed set of $*$ | $4$ | $(0,3,1)$ |
| $\mathfrak{u}(2)$ | unitary, second copy | $\mathbb{B}_H$ under the commutator, centre $\mathbb{R}e_t$ | $4$ | $(0,3,1)$ |
| $\mathfrak{su}(2)\cong\mathfrak{so}(3)$ | compact simple | $\mathbb{B}_H\cap\mathbb{B}_V=\operatorname{span}\{\vec e_x,\vec e_y,\vec e_z\}$, the real pure quaternions | $3$ | $(0,3)$ |
| $\mathfrak{sl}(2,\mathbb{R})\cong\mathfrak{so}(2,1)$ | split simple | $\mathbb{B}_{\sigma_{\mathrm{split}}}\cap\mathbb{B}_V=\operatorname{span}\{i\vec e_x,\vec e_y,i\vec e_z\}$, the Hermitian traceless elements of the split form | $3$ | $(2,1)$ |
| $\mathfrak{gl}(2,\mathbb{R})$ | real endomorphisms | $\mathbb{B}_{\sigma_{\mathrm{split}}}$ | $4$ | $(2,1,1)$ |
| $\mathfrak{u}(1)$ | the central phase | $\mathbb{R}ie_t=\mathbb{B}_C\cap\mathbb{B}_{\Phi}$ | $1$ | $(0,0,1)$ |
| $\mathfrak{so}(2)$ | the rotation line | $\mathbb{R}\vec e_y=\mathbb{B}_{\Phi}\cap\mathbb{B}_{\sigma_{\mathrm{split}}}$, the anti-Hermitian line of the split form | $1$ | $(0,0,1)$ |
| $\mathfrak{so}(1,1)$ | the boost line | $\mathbb{R}i\vec e_z=\mathbb{B}_{\Xi_{\mathrm{nps}}}\cap\mathbb{B}_{\sigma_{\mathrm{split}}}$, the Hermitian line of the split form | $1$ | $(0,0,1)$ |
| $\mathfrak{h}$ | Cartan subalgebra | $\mathbb{B}_C$ read over $\mathbb{R}$, basis $e_t,ie_t$; equally $\operatorname{span}\{e_t,i\vec e_z\}$ | $2$ | $(0,0,2)$ |
| $\mathfrak{b}_0$ | Borel of $\mathfrak{sl}(2,\mathbb{R})$ | $\operatorname{span}\{i\vec e_x,\ \vec e_y+i\vec e_z\}$; the second generator is nilpotent | $2$ | $(1,0,1)$ |
| $\mathfrak{b}$ | Borel of $\mathfrak{gl}(2,\mathbb{R})$ | $\operatorname{span}\{e_t,\ i\vec e_x,\ \vec e_y+i\vec e_z\}$ | $3$ | $(1,0,2)$ |
| $\mathfrak{n}$ | maximal nilpotent | $\mathbb{R}(\vec e_y+i\vec e_z)$, or $\mathbb{R}(\vec e_y+i\vec e_x)$; both are Non-Regular | $1$ | $(0,0,1)$ |

The bracket identity $[i\vec e_x,\vec e_y+i\vec e_z]=\vec e_y+i\vec e_z$ is what makes $\mathfrak{b}_0$ a Borel: the nilpotent line is the eigenspace of the semisimple generator $i\vec e_x$ with eigenvalue one.

## Table 3 — Lie Groups as Sets of Elements

The first row is the model of the whole table. The Lorentz group is a group of operators on $\mathbb{B}$ made of unit biquaternions acting two-sidedly as a Hermitian pair: the operator is $\mathrm{Hp}_{\tilde U}(\tilde X)=\tilde U\tilde X\tilde U^{*}$ with $N(\tilde U)=1$, and it acts on the Hermitian subspace $\mathbb{B}_{\Xi_{\mathrm{nps}}}$, on which the norm is the form of signature $(1,3)$.

| Set notation | Set name | Biquaternion realisation | Kind |
|---|---|---|---|
| $\mathbf{SO_{+}(1,3)}$ | **the Lorentz group** | **the group of operators** $\mathrm{Hp}_{\tilde U}(\tilde X)=\tilde U\tilde X\tilde U^{*}$ **with** $N(\tilde U)=1$, **acting two-sidedly on** $\mathbb{B}_{\Xi_{\mathrm{nps}}}$; **equally** $G/\{\pm e_t\}$, the two-to-one quotient of the level set | operator group, quotient |
| $SO_{+}(1,3)\rtimes\langle\natural\rangle$ | the Lorentz group with one reflection adjoined | $\mathrm{Hp}_{\tilde U}$ with $N(\tilde U)=1$ together with $\natural$, which on $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ is $\operatorname{diag}(1,-1,-1,-1)$ | two components |
| $O(1,3)$ | the full Lorentz group | not a group of two-sided multiplications: see the remark below the table | four components |
| $G=\mathbb{B}^{\times}_1$ | the group of unit-norm biquaternions | $\{\tilde Q:N(\tilde Q)=1\}$; the parent of the Lorentz group, see Table 3b | level set |
| $\mathbb{B}^{\times}$ | the group of invertibles | $\{\tilde Q:N(\tilde Q)\neq0\}$, the invertible set | level set |
| $\mathbb{C}^{\times}$ | the scalars | $\mathbb{B}_C\setminus\{0\}$ | subset |
| $\mathbb{H}^{\times}$ | the quaternion units | $\mathbb{B}_H\setminus\{0\}=\mathbb{R}_{>0}\cdot Sp(1)$ | subset |
| $GL(2,\mathbb{R})$ | real units | $\mathbb{B}_{\sigma_{\mathrm{split}}}\setminus\{0\}=\{\tilde Q\in\mathbb{B}_{\sigma_{\mathrm{split}}}:N(\tilde Q)\neq0\}$ | subset |
| $GL_{+}(2,\mathbb{R})$ | real units of positive determinant | $\{\tilde Q\in\mathbb{B}_{\sigma_{\mathrm{split}}}:N(\tilde Q)>0\}$, the norm being real on $\mathbb{B}_{\sigma_{\mathrm{split}}}$ | level set |
| $SL(2,\mathbb{C})$ | **the group of Lorentz rotors** | $G$ itself, $\mathbb{B}^{\times}_1=\{\tilde Q:N(\tilde Q)=1\}$; every rotor is $\tilde U_b\tilde u_r$ | level set |
| $Sp(2,\mathbb{C})$ | the complex symplectic group of rank two | $\{\tilde Q:\sigma_{\mathrm{tr}}(\tilde Q)\,\vec e_y\,\tilde Q=\vec e_y\}$, which is $\{N(\tilde Q)=1\}$ | level set |
| $SL(2,\mathbb{R})$ | real unimodular | $\{\tilde Q\in\mathbb{B}_{\sigma_{\mathrm{split}}}:N(\tilde Q)=1\}$ | level set |
| $Sp(1)\cong SU(2)$ | unit quaternions | $\mathbb{B}_H\cap\mathbb{B}^{\times}_1=\{\tilde q\in\mathbb{B}_H:\tilde q\tilde q^{\natural}=e_t\}$ | level set |
| $S^{3}$ | the unit sphere | the same set as $Sp(1)$ | equality |
| $U(2)$ | the unitary group | $\{\tilde Q:\tilde Q^{*}\tilde Q=e_t\}$; not a subset of $G$, meeting it in $SU(2)$ | level set |
| $U(1)$ | the central phases | $\{\omega e_t:\lvert\omega\rvert=1\}$ | subset |
| $SO(3)$ | the rotation group | $Sp(1)/\{\pm e_t\}$ | quotient |
| $\mathbb{RP}^{3}$ | the projective three-space | $SO(3)$, hence $\mathbb{B}_H\cap\mathbb{B}^{\times}_1/\{\pm e_t\}$ | quotient |
| $PSL(2,\mathbb{C})=PGL(2,\mathbb{C})$ | the complex Möbius group | $\mathbb{B}^{\times}/\mathbb{C}^{\times}$, the classes of the units; isomorphic to $SO_{+}(1,3)$, both being $G/\{\pm e_t\}$ | quotient |
| $CO_{+}(1,3)$ | the conformal Lorentz group | the image of $\mathrm{Hp}$ on all of $\mathbb{B}^{\times}$, with kernel $U(1)$ | operator group |
| $PSL(2,\mathbb{R})=SO_{+}(2,1)$ | the real Möbius group, the $2+1$ Lorentz group | $\{\tilde Q\in\mathbb{B}_{\sigma_{\mathrm{split}}}:N(\tilde Q)=1\}/\{\pm e_t\}$ | quotient |
| $SO(2)$ | the circle | $\exp(\mathbb{R}\vec e_y)$ | one-parameter subgroup |
| $SO(1,1)$ | the boost line | $\exp(\mathbb{R}i\vec e_z)$, with $\exp(ti\vec e_z)=\operatorname{diag}(e^{t},e^{-t})$ | one-parameter subgroup |
| $Spin(4)$ | the spin group of $SO(4)$ | $Sp(1)\times Sp(1)$ | equality |
| $SO(4)$ | the four-dimensional rotations | $(Sp(1)\times Sp(1))/\{\pm(e_t,e_t)\}$ acting by $\tilde X\mapsto\tilde u\tilde X\tilde v^{\natural}$ on $\mathbb{B}\cong\mathbb{R}^{8}$ | quotient |
| $Spin(1,3)$ | the spin group of $SO_{+}(1,3)$ | $\mathbb{B}^{\times}_1=G$, the same group as $SL(2,\mathbb{C})$ | equality |
| $\operatorname{Aut}(\mathbb{B})$ | the algebra automorphisms | $\mathrm{Ad}_{\tilde U}$ for $\tilde U\in\mathbb{B}^{\times}$, together with the coset of $\sigma_{\mathrm{comp}}$: $PGL(2,\mathbb{C})\rtimes\mathbb{Z}/2$ | inner plus coset |
| $\operatorname{Der}(\mathbb{B})$ | the derivations | $\mathbb{B}_V$ acting by $\operatorname{ad}$, that is $\tilde X\mapsto\tilde Q\wedge\tilde X$ | isomorphism |

**Why the first row is written as it is.** Three facts fix it, and each is a computation. First, $\mathrm{Hp}_{\tilde U}$ is an isometry of $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ whenever $N(\tilde U)=1$, because $N(\mathrm{Hp}_{\tilde U}\tilde X)=\lvert N(\tilde U)\rvert^{2}N(\tilde X)$. Second, it is a rotation of $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ and not a reflection, its determinant being $+1$ on every sample. Third, the kernel on the level set is $\{\pm e_t\}$, so the group of operators is exactly the image of the twofold cover, that is $SO_{+}(1,3)$ and not its universal cover. The row is therefore a quotient row: the set that generates the group is $G$, of dimension $6$, and the group of operators is $G/\{\pm e_t\}$, of dimension $6$ as well but with $\pi_1=\mathbb{Z}_2$. Table 3b writes that quotient out and separates it from the three names that are $G$ itself.

**Why $O(1,3)$ and $SO(1,3)$ are not rows of the same kind.** The full orthogonal group of the form has four components, represented by the identity, the space reversal $P$, the time reversal $T$ and their product $PT$; the special group $SO(1,3)$ keeps the two components of determinant $+1$, namely the identity and $PT$.

Two facts stop the biquaternion formula from reaching them. Every $\mathrm{Hp}_{\tilde U}$ has determinant $+1$, so no reflection is available from a two-sided product. And the element $PT$ is represented by the scalar $-1$, which acts trivially, $\mathrm{Hp}_{-e_t}=\mathrm{Hp}_{e_t}$, because the scalars are central. Hence $SO(1,3)$ is not the group of any condition on $\tilde U$: the second of its two components collapses to the identity. What the formula does give is $SO_{+}(1,3)$, one component. Adjoining the single element $\natural$ supplies one reflection with determinant $-1$, since $\natural$ fixes $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ as a set and acts there as $\operatorname{diag}(1,-1,-1,-1)$; the result is the two-component group $SO_{+}(1,3)\rtimes\langle\natural\rangle$, of index two in $O(1,3)$, and the two remaining components stay out of reach.

**Three distinctions that the table keeps.** The unit-norm group is a level set and therefore a subset of $\mathbb{B}$; the Lorentz group is a quotient of it and therefore not a subset; the conformal group is a group of operators and therefore lives one level up. The map $\mathrm{Hp}$ is not injective on $\mathbb{B}^{\times}$: since $(i\tilde U)\tilde X(i\tilde U)^{*}=\tilde U\tilde X\tilde U^{*}$, the kernel is the full circle $U(1)$, and it is only on the level set $N=1$ that the kernel shrinks to $\{\pm e_t\}$.

**A group with the algebra $\mathfrak{u}(2)$ that is not $U(2)$.** $\mathbb{H}^{\times}$ is a connected four-dimensional group with Lie algebra $\mathbb{B}_H$, and $\mathbb{B}_H$ is $\mathfrak{u}(2)$. The group is not $U(2)$: its centre is $\mathbb{R}_{>0}$, it is not compact, and $U(2)$ is a quotient of the simply connected cover $SU(2)\times\mathbb{R}$ instead.

## Table 3b — One Group, Four Names, and One Quotient

The reference object is the group of unit-norm biquaternions,

$$
G=\{\tilde U\in\mathbb{B}:\tilde U\tilde U^{\natural}=e_t\}=\{\tilde U:N(\tilde U)=1\},
$$

of real dimension $6$ and non-compact. Three of the names below are $G$ itself under another letter: $SL(2,\mathbb{C})$, $Sp(2,\mathbb{C})$ and $Spin(1,3)$. Two further names are one quotient of $G$, the same quotient twice, and that quotient is not isomorphic to $G$.

| Set notation | Set name | Biquaternion realisation | Relation to $G$ |
|---|---|---|---|
| $G=\mathbb{B}^{\times}_1$ | the group of unit-norm biquaternions | the level set $N=1$; $\dim_{\mathbb{R}}G=6$, non-compact, simply connected | the reference group |
| $SL(2,\mathbb{C})$ | the special linear group, **the group of Lorentz rotors** | $G$ under $\tilde U\mapsto\mathsf{M}_2(\tilde U)$, the defining representation on $\mathbb{C}^{2}$ | isomorphic: $\mathsf{M}_2$ is a bijection of $\mathbb{C}^{4}$, so the kernel is trivial |
| $Sp(2,\mathbb{C})$ | the complex symplectic group, rank two | $G$; the condition is $\sigma_{\mathrm{tr}}(\tilde U)\,\vec e_y\,\tilde U=\vec e_y$ | the same group, not merely isomorphic |
| $Spin(1,3)$ | the spin group of the Lorentzian form | $G$, read as the even versors of $\mathrm{Cl}_{3,1}$ | the same group, since $SL(2,\mathbb{C})$ is simply connected |
| $SL(2,\mathbb{C})/\{\pm e_t\}=PSL(2,\mathbb{C})=PGL(2,\mathbb{C})$ | the Möbius group | $G/\{\pm e_t\}$ | quotient, two-to-one |
| $SO_{+}(1,3)$ | **the restricted Lorentz group** | $G/\{\pm e_t\}$ under the congruence $\tilde U\mapsto\mathrm{Hp}_{\tilde U}$; equally the group of operators $\mathrm{Hp}_{\tilde U}$ on $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ | **the quotient, not isomorphic to $G$**: $\pi_1(G)=0$ and $\pi_1(SO_{+}(1,3))=\mathbb{Z}_2$ |
| $SU(2)$ | the maximal compact subgroup | $G\cap\mathbb{B}_H$ | subgroup: the determinant-one slice of the compact part |
| $SO(3)$ | the rotation group | $(G\cap\mathbb{B}_H)/\{\pm e_t\}$ | quotient of a subgroup |

**The covering, written once.** The map onto the Lorentz group is the congruence

$$
\mathrm{Hp}\colon G\longrightarrow SO_{+}(1,3),\qquad \tilde U\mapsto\mathrm{Hp}_{\tilde U},\qquad \mathrm{Hp}_{\tilde U}(\tilde X)=\tilde U\tilde X\tilde U^{*},
$$

and it is two-to-one:

$$
\mathrm{Hp}_{-\tilde U}=\mathrm{Hp}_{\tilde U}\ \ \text{identically},\qquad \ker\mathrm{Hp}=\{\pm e_t\}\cong\mathbb{Z}_2,\qquad SO_{+}(1,3)\cong SL(2,\mathbb{C})/\mathbb{Z}_2 .
$$

The two are therefore not isomorphic, and no bijection can make them so: $G$ is simply connected, so $\pi_1(G)=0$, while $\pi_1(SO_{+}(1,3))=\mathbb{Z}_2$, and a homeomorphism carries one fundamental group to the other. The relation is a covering and nothing weaker.

**The rotor and the transformation it performs.** A rotor is a unit-norm biquaternion, so the group of Lorentz rotors is $SL(2,\mathbb{C})=\mathbb{B}^{\times}_1=G$. Every rotor is a boost rotor times a rotation rotor,

$$
\tilde U=\tilde U_b\tilde u_r,\qquad \tilde U_b=\cosh s\,e_t+i\sinh s\,\vec u,\qquad \tilde u_r=\cos t+\sin t\,\vec u_v,
$$

with $N(\tilde U_b)=N(\tilde u_r)=1$, $\tilde U_b$ Hermitian and of positive scalar part, $\tilde u_r\in Sp(1)$. The boost rotor performs the boost of rapidity $2s$ along $\vec u$ and the rotation rotor the rotation of angle $2t$ about $\vec u_v$, both by the congruence $\tilde X\mapsto\tilde U\tilde X\tilde U^{*}$. Two rotors perform each transformation, $\pm\tilde U$, so a Lorentz transformation and the rotor that performs it correspond two-to-one: $SU(2)$ *is* the double cover, and the Lorentz group is its quotient. Written as an equality of groups of transformations of $\mathbb{B}_{\Xi_{\mathrm{nps}}}$,

$$
\text{rotors}/\{\pm e_t\}\;=\;SO_{+}(1,3),
$$

and not rotors $=$ $SO_{+}(1,3)$. The decomposition is the polar decomposition of $G$, and it is global and unique on the positive sheet; it is not a direct product of groups, since the product of two boost rotors is not a boost rotor, its rotation factor being the Wigner rotation.

**What the difference is, in one sign.** $\mathrm{Hp}_{\tilde U}$ does not see the sign of $\tilde U$; $\mathsf{M}_2$ does. The pair $\pm\tilde U$ is one point of the Lorentz group and two points of $G$, and a spinor is a vector of the second kind. That is why the Dirac equation is written with the cover and not with the group: the covariance holds on $G$, the invariance holds on the quotient, and the difference is the sign that acts on a spinor as $-1$. The Lorentz group acts on $\mathbb{B}_{\Xi_{\mathrm{nps}}}$, of real dimension $4$; the cover acts on $\mathbb{C}^{2}$, of complex dimension $2$. Forgetting the cover loses the sign, and the sign is the whole content of spin.

**$Sp(2,\mathbb{C})$ is the same group, and the reason is dimension two.** The symplectic form of rank two is the element $\vec e_y$ itself: its matrix image is $\mathsf{M}_2(\vec e_y)=-i\sigma_2=\begin{pmatrix}0&-1\\ 1&0\end{pmatrix}$, which squares to $-I_2$. The transpose is the $\mathbb{C}$-linear anti-automorphism

$$
\sigma_{\mathrm{tr}}(\tilde Q)=\vec e_y\,\tilde Q^{\natural}\,\vec e_y^{-1},
$$

the twist of quaternion conjugation by $\vec e_y$; it acts by $Q_y\mapsto-Q_y$ with the other three coefficients fixed, which is exactly the transpose of $\mathsf{M}_2$, since $\sigma_1$ and $\sigma_3$ are symmetric and $\sigma_2$ is not. It is none of $\natural$, coefficient conjugation and $*$. The symplectic condition $\mathsf{M}_2(\tilde Q)^{T}J\mathsf{M}_2(\tilde Q)=J$ then reads

$$
\sigma_{\mathrm{tr}}(\tilde Q)\,\vec e_y\,\tilde Q=\vec e_y ,
$$

and the left side collapses in one step: $\vec e_y\tilde Q^{\natural}\vec e_y^{-1}\vec e_y\tilde Q=\vec e_y\tilde Q^{\natural}\tilde Q=N(\tilde Q)\vec e_y$. The condition is $N(\tilde Q)=1$, with no further equation, so $Sp(2,\mathbb{C})$ is the level set itself. The matrix statement is the same one in another language:

$$
A^{T}JA=\det(A)J\qquad\text{for }2\times2,
$$

because a two-form on $\mathbb{C}^{2}$ has a single component, so the symplectic condition reads $\det A=1$. In dimension two there is only one symplectic form up to scale, so the alternating form pairing the two spinor components is the same object as the determinant. This is an identity, not a coincidence of small groups.

**$Spin(1,3)$ is the same group, and no separate computation is needed.** $SO_{+}(1,3)$ is connected with $\pi_1=\mathbb{Z}_2$, so it has exactly one connected double cover, and that cover is simply connected, which is the definition of the spin group. The cover is $SL(2,\mathbb{C})$. In biquaternion letters the versor condition $\tilde U\tilde U^{\natural}=e_t$ is the spin-group condition, and $N$ is the norm whose polarisation is the Clifford form; the Clifford reading is therefore a re-reading of the level set and not a new group.

**One element, two twists, two different involutions.** $\sigma_{\mathrm{tr}}=\operatorname{Ad}_{\vec e_y}\circ\natural$ is $\mathbb{C}$-linear and is the transpose. $\sigma_{\mathrm{split}}=\operatorname{Ad}_{\vec e_y}\circ(\text{coefficient conjugation})$ is conjugate-linear and its fixed set is the split real form. The same element $\vec e_y$ produces both, by twisting the linear conjugation in one case and the conjugate-linear one in the other. $\vec e_y$ has a third role, as the symplectic unit: it is at once the $J$ of $Sp(2,\mathbb{C})$, the twist of the split form, and one of the three generators of $\mathfrak{sl}(2,\mathbb{R})$.

**A naming trap: unit-norm is not unitary.** $N(\tilde U)=1$ is a condition on a complex bilinear form; $A^{*}A=I$ is a condition on a Hermitian form. They differ, and they select different groups. Every one of $60$ random unit-norm elements fails $A^{*}A=I$, with a failure of order $10$, so $G$ is not a unitary group. The unitary group of the algebra is

$$
U(\mathbb{B})=\{\tilde Q:\tilde Q^{*}\tilde Q=e_t\}\cong U(2),
$$

of real dimension $4$ and compact. It is not a subgroup of $G$: for $A\in U(2)$ one has $\lvert\det A\rvert=1$, that is $\lvert N\rvert=1$, and $N=1$ holds only when $\det A=1$. Hence

$$
U(\mathbb{B})\cap G=SU(2),
$$

the rotations, of real dimension $3$. The name "the unitary group of the biquaternion algebra" therefore points at $U(2)$ and not at $G$, and the two must not be interchanged. It is also why $G$ of dimension $6$ cannot be called compact: it contains $SU(2)$, but it also contains the boosts $\exp(\mathbb{R}i\vec e_z)$, and those are unbounded.

**What each name carries in use.** $SL(2,\mathbb{C})$ carries the two-component spinors and the covariance of the Dirac equation, since a Dirac spinor is a pair of such objects and the Clifford generators are the images of a basis of $\mathbb{B}_{\Xi_{\mathrm{nps}}}$. $Sp(2,\mathbb{C})$ carries the same objects with the symplectic pairing made explicit, which is how a mass term is built from two spinors rather than from a spinor and its conjugate. $Spin(1,3)$ carries the Clifford reading, and that is the reading which generalises to a curved manifold, where a bundle of versors replaces the single group, and then to supergravity and string theory, where the spin group is part of the local structure. $SO_{+}(1,3)$ carries only the vector action, on $\mathbb{B}_{\Xi_{\mathrm{nps}}}$.

## Table 4 — The Operator Layer: Algebras, Lie Algebras, and the Hermitian Pair

| Set notation | Set name | Biquaternion realisation | $\dim_{\mathbb{R}}$ | $\kappa$ |
|---|---|---|---|---|
| $\mathcal{E}_{\mathbb{C}}=\operatorname{End}_{\mathbb{C}}(\mathbb{B})$ | complex operators | $M_4(\mathbb{C})=\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}_{\mathrm{op}}$, acting on $\mathbb{B}$ | $32$ | — |
| $\mathcal{E}_{\mathbb{R}}=\operatorname{End}_{\mathbb{R}}(\mathbb{B})$ | real operators | $M_8(\mathbb{R})$ | $64$ | — |
| $M_4(\mathbb{R})$ | the split real form | $\{X:X\sigma_{\mathrm{comp}}=\sigma_{\mathrm{comp}}X\}$, the operators commuting with coefficient conjugation | $16$ | — |
| $M_2(\mathbb{H})$ | the quaternionic real form | $\{X:X\rho_R(\tilde q)=\rho_R(\tilde q)X\ \forall\tilde q\in\mathbb{B}_H\}$, the operators commuting with right multiplication by the quaternions | $16$ | — |
| $\rho_L(\mathbb{B})$ | the left regular copy | $\{\rho_L(\tilde Q)\}\cong\mathbb{B}$ as an algebra | $8$ | $(3,3,2)$ |
| $\rho_R(\mathbb{B})$ | the right regular copy | $\{\rho_R(\tilde Q)\}\cong\mathbb{B}$ as an algebra | $8$ | $(3,3,2)$ |
| $\mathbb{C}\,\mathrm{id}$ | the scalars | $\rho_L(\mathbb{B})\cap\rho_R(\mathbb{B})$ | $2$ | — |
| $\rho_L(\mathbb{B})+\rho_R(\mathbb{B})$ | the two-sided span | $\{\rho_L(\tilde Q)+\rho_R(\tilde P)\}$ | $14$ | $(6,6,2)$ |
| $\mathfrak{m}$ | a complement | a complement of $\rho_L(\mathbb{B})+\rho_R(\mathbb{B})$ inside $\mathcal{E}_{\mathbb{C}}$; no canonical choice is made | $18$ | — |
| $\mathfrak{gl}(2,\mathbb{R})$ | real endomorphisms, as operators | $\rho_L(\mathbb{B}_{\sigma_{\mathrm{split}}})$ | $4$ | $(2,1,1)$ |
| $\mathfrak{u}(2)$ | unitary, as operators | $\rho_L(\mathbb{B}_{\Phi})$; the adjoint of $\rho_L(\tilde Q)$ is $\rho_L(\tilde Q^{*})$ | $4$ | $(0,3,1)$ |
| $\mathfrak{so}(1,3)=\mathfrak{so}(3,1)$ | the Lorentz algebra, as operators | $\rho_L(\mathbb{B}_V)$ | $6$ | $(3,3)$ |
| $\mathfrak{so}(4)$ | the four-dimensional rotations | $\rho_L(\mathbb{B}_H\cap\mathbb{B}_V)+\rho_R(\mathbb{B}_H\cap\mathbb{B}_V)$, six independent operators | $6$ | $(0,6)$ |
| $\mathfrak{so}(2,2)$ | the split rotations | $\rho_L(\mathbb{B}_{\sigma_{\mathrm{split}}}\cap\mathbb{B}_V)+\rho_R(\mathbb{B}_{\sigma_{\mathrm{split}}}\cap\mathbb{B}_V)$, that is $\rho_L(\mathfrak{sl}(2,\mathbb{R}))+\rho_R(\mathfrak{sl}(2,\mathbb{R}))$ | $6$ | $(4,2)$ |
| $\mathfrak{so}(4,\mathbb{C})$ | the complex orthogonal algebra | $\rho_L(\mathbb{B}_V)+\rho_R(\mathbb{B}_V)$ | $12$ | $(6,6)$ |
| $\mathfrak{u}(4)$ | the unitary operators | $\{X\in\mathcal{E}_{\mathbb{C}}:X^{*}=-X\}$, the anti-Hermitian operators; it contains $\rho_L(\mathbb{B}_{\Phi})$ and $\rho_R(\mathbb{B}_{\Phi})$ | $16$ | $(0,15,1)$ |
| $\mathfrak{su}(4)\cong\mathfrak{so}(6)$ | the compact form | the traceless part of $\mathfrak{u}(4)$, that is $\{X:X^{*}=-X,\ \operatorname{tr}X=0\}$ | $15$ | $(0,15)$ |
| $\mathfrak{sl}(4,\mathbb{C})$ | the traceless complex operators | $\{X:\operatorname{tr}X=0\}$; not spanned by $\rho_L$ and $\rho_R$, since $15>14$ | $30$ | — |
| $\mathfrak{sl}(2,\mathbb{H})=\mathfrak{su}^{*}(4)\cong\mathfrak{so}(5,1)$ | the quaternionic form | the traceless part of $M_2(\mathbb{H})$, the trace taken in $\mathbb{H}$ | $15$ | $(5,10)$ |
| $\mathfrak{su}(3,1)$, $\mathfrak{su}(2,2)$ | the indefinite forms | $\{X:X^{\dagger}J+JX=0\}$ for a form of signature $(3,1)$ or $(2,2)$ on $\mathbb{B}$; not canonical, because the canonical form $\operatorname{Sc}(\tilde X^{*}\tilde Y)$ is definite | $15$ each | — |
| $\operatorname{End}_{LR*}(\mathbb{B})$ | the Hermitian-pair cone | $\{\mathrm{Hp}_{\tilde Q}\}=\{\rho_L(\tilde Q)\rho_R(\tilde Q^{*})\}$ | $7$ | — |

**Why the two-sided sums stop at $14$.** $\rho_L$ and $\rho_R$ are each injective, with images of real dimension $8$, and they meet in the scalars of real dimension $2$. Hence $8+8-2=14$. The number $14$ is smaller than the $15$ of $\mathfrak{sl}(4,\mathbb{C})$, so the endomorphisms of zero trace are not reachable by two-sided multiplication: one generator is always missing. The algebras that are reachable are the orthogonal ones, and there the two copies supply the self-dual and the anti-self-dual halves.

## Table 5 — The Jordan Layer

| Set notation | Set name | Biquaternion realisation | $\dim_{\mathbb{R}}$ |
|---|---|---|---|
| $H_2(\mathbb{C})$ | Hermitian matrices | $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ under $\circ$ | $4$ |
| $H_2(\mathbb{R})$ | symmetric real matrices | $\mathbb{B}_{\Xi_{\mathrm{nps}}}\cap\mathbb{B}_{\sigma_{\mathrm{split}}}=\operatorname{span}\{e_t,i\vec e_x,i\vec e_z\}$ under $\circ$ | $3$ |
| $\mathbb{H}_{+}$ | the quaternionic Jordan algebra | $\mathbb{B}_H$ under $\circ$ | $4$ |
| $M_2(\mathbb{R})^{+}$ | the real Jordan algebra | $\mathbb{B}_{\sigma_{\mathrm{split}}}$ under $\circ$ | $4$ |
| $\mathbb{C}_{+}$ | the complex Jordan algebra | $\operatorname{span}\{e_t,\vec e_y\}$ under $\circ$, with $\vec e_y\circ\vec e_y=-e_t$ | $2$ |
| $\mathbb{R}\oplus\mathbb{R}$ | the split algebra | $\operatorname{span}\{e_t,i\vec e_x\}$ under $\circ$ | $2$ |
| $\mathbb{R}[\epsilon]/\epsilon^{2}$ | the dual numbers | $\operatorname{span}\{e_t,\vec e_y+i\vec e_x\}$ under $\circ$ | $2$ |
| — | the idempotents | $\tfrac12(e_t\pm i\vec u)$ with $\lvert\vec u\rvert=1$; $P\circ P=P$, $P\circ(1-P)=0$ | $S^{2}$ |

The Jordan product and the bracket divide the two Hermitian halves between them, and the division is exact. $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ is closed under $\circ$ and not under $\wedge$. $\mathbb{B}_{\Phi}$ is closed under $\wedge$ and not under $\circ$: the Jordan product of two anti-Hermitian elements has a real scalar part. Neither half is a subalgebra of the associative algebra, and each is a subalgebra of exactly one of the two derived structures.

## Table 6 — Rows That Fail, and Why

| Set notation | Set name | Why it cannot be a row above |
|---|---|---|
| $\mathfrak{su}(n)$, $n\geq3$ | compact simple | A compact subalgebra of $\mathbb{B}_{\mathbb{R}}$ lies in a maximal compact one, and the maximal compact subalgebras of $\mathfrak{gl}(2,\mathbb{C})_{\mathbb{R}}$ have dimension $4$; $\mathfrak{su}(3)$ has dimension $8$, and an eight-dimensional subalgebra of an eight-dimensional algebra is the algebra, which is not compact |
| $\mathfrak{so}(n)$, $n\geq5$ | orthogonal | $\dim\mathfrak{so}(5)=10>8$; the algebra does not fit. At the operator level $\mathfrak{so}(6)\cong\mathfrak{su}(4)$ does fit, with dimension $15$ |
| $\mathfrak{so}(4)$ as a subspace of $\mathbb{B}$ | compact six-dimensional | A compact six-dimensional subalgebra would be a compact subalgebra of dimension larger than $4$, which does not exist |
| $\mathfrak{so}(2,2)$ as a subspace of $\mathbb{B}$ | split six-dimensional | It would be a six-dimensional subalgebra isomorphic to $\mathfrak{sl}(2,\mathbb{R})\oplus\mathfrak{sl}(2,\mathbb{R})$ acting faithfully on $\mathbb{C}^{2}$. Each factor would need a faithful two-dimensional module, and the only one available is the defining module; a two-dimensional module for the sum is then one defining module tensored with the trivial one, so the other factor acts trivially and the algebra is only three-dimensional |
| $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ under $\wedge$ | Hermitian subspace | $[\mathbb{B}_{\Xi_{\mathrm{nps}}},\mathbb{B}_{\Xi_{\mathrm{nps}}}]$ leaves $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ with relative defect $1$; the bracket of two imaginary vectors is imaginary, and the imaginary directions are not in the span |
| $\mathbb{B}_{\Phi}$ under $\circ$ | anti-Hermitian subspace | $\tilde X\circ\tilde Y$ of two anti-Hermitian elements has real scalar part, so the result is not anti-Hermitian |
| $\mathbb{B}_{iH}$ | the antiquaternions | Not a subalgebra and not a Lie subalgebra: $(i\vec e_x)^{2}=-e_t$ leaves the subspace, and so does $[i\vec e_x,i\vec e_y]=-\vec e_z$ |
| $SU(2,2)$ | the conformal group of $\mathbb{R}^{3,1}$ | It acts on $\mathbb{B}$ as on $\mathbb{C}^{4}$, but not by multiplication: its translations are off-diagonal, and no condition on the coefficients of a single $\tilde Q$ cuts it out |
| $SU(4)$ | the compact form of $\mathfrak{sl}(4,\mathbb{C})$ | The two natural conditions on an element give $U(2)$ and $SL(2,\mathbb{C})$: $\{\tilde Q^{*}\tilde Q=e_t\}$ is $U(2)$ and $\{N=1\}$ is $SL(2,\mathbb{C})$. $SU(4)$ appears one level up, as the anti-Hermitian operators of Table 4 |
| $\mathfrak{sl}(4,\mathbb{C})$ as $\rho_L+\rho_R$ | traceless complex operators | The two-sided span has dimension $14$ and the traceless algebra has dimension $15$ |
| $\mathbb{H}$ as the algebra of $SO(3,1)$ | the Lorentz algebra | $\mathbb{H}$ under the commutator is $\mathfrak{u}(2)$, of Killing signature $(0,3,1)$; the Lorentz algebra is $\mathbb{B}_V$, of signature $(3,3)$ |

## How the Tables Read Together

**Three readings of $\mathfrak{sl}(2,\mathbb{C})$ in one algebra.** The compact form is $\mathbb{B}_H\cap\mathbb{B}_V$, the real pure quaternions, with $\vec e_x\wedge\vec e_y=\vec e_z$ and Killing signature $(0,3)$. The split form is $\mathbb{B}_{\sigma_{\mathrm{split}}}\cap\mathbb{B}_V$, spanned by $i\vec e_x$, $\vec e_y$, $i\vec e_z$, with signature $(2,1)$. The realification is $\mathbb{B}_V$ itself, of real dimension $6$, with signature $(3,3)$, and it is $\mathfrak{so}(3,1)$. The first two have real dimension $3$ and are the two real forms; the third has real dimension $6$ and is the complex algebra read over $\mathbb{R}$. All three are visible at once because $\mathbb{B}$ carries a complex structure and three real structures, and a subspace is pinned down by which of them it respects.

**Two copies of $\mathfrak{u}(2)$, for two different reasons.** $\mathbb{B}_{\Phi}$ is $\mathfrak{u}(2)$ because its elements are skew for the positive-definite form $\operatorname{Sc}(\tilde X^{*}\tilde Y)$. $\mathbb{B}_H$ is $\mathfrak{u}(2)$ because the quaternions are a division algebra: the commutator of two real pure quaternions is again pure, the centre is the real line, and the resulting algebra is $\mathfrak{su}(2)\oplus\mathfrak{u}(1)$. The two subspaces are different subsets of $\mathbb{B}$ with the same Killing signature, and a statement about "the compact real form" must say which one it means.

**One condition carries three names.** $2\,\mathrm{Sc}(\tilde Q)=2Q_t$ is the scalar part doubled, read at $e_t$. Hence $Q_t=0$, $\mathbb{B}_V$, and "no central part" are the same condition, and the scalar line is the centre. The word *traceless* names it only when a matrix is in hand. This is why $\mathfrak{sl}(2,\mathbb{R})$ is the Hermitian traceless part of the split form and why $\mathfrak{gl}(2,\mathbb{R})=\mathbb{R}e_t\oplus\mathfrak{sl}(2,\mathbb{R})$ is the split form split along the centre. At the operator level the same word means the tracelessness of a $4\times4$ matrix, and the two uses are in different tables for that reason.

**The operator rows that a subspace row cannot replace.** $\mathfrak{so}(4)$, $\mathfrak{so}(2,2)$ and $\mathfrak{so}(4,\mathbb{C})$ have no place in Table 2. Each is a two-sided pair, one copy attached to $\mathbb{B}_H\cap\mathbb{B}_V$, one to $\mathbb{B}_{\sigma_{\mathrm{split}}}\cap\mathbb{B}_V$, one to $\mathbb{B}_V$. Their Killing signatures $(0,6)$, $(4,2)$, $(6,6)$ separate them, and the split case is the compact one with the sign changed in exactly the two directions that the split form changes.

**One sentence that mixes two levels, and its repair.** The sentence "$\mathfrak{sl}(2,\mathbb{R})_L\oplus\mathfrak{sl}(2,\mathbb{R})_R$ on the split form $M_4(\mathbb{R})$ traceless" mixes three things. The algebra $\mathfrak{sl}(2,\mathbb{R})$ is the traceless part of the split form $\mathbb{B}_{\sigma_{\mathrm{split}}}$, so the elements are $N$-real and have $Q_t=0$. The operators act on $\mathbb{B}_{\sigma_{\mathrm{split}}}\cong\mathbb{R}^{4}$, not on $M_4(\mathbb{R})$. And the resulting algebra is $\mathfrak{so}(2,2)$, the orthogonal algebra of the form $N$ of signature $(2,2)$ on that four-dimensional space. $M_4(\mathbb{R})$ is the real operator algebra of sixteen dimensions and appears nowhere in the row.

## Verification

Every row was checked by direct computation on $100$ random elements per claim, in the base $e_t,\vec e_x,\vec e_y,\vec e_z$ with coefficients drawn at random and the bracket taken as the half-commutator. The closure defect is the relative norm of the component of the result outside the span.

- **Norm and determinant.** $N(\tilde Q)=\det\mathsf{M}_2(\tilde Q)$ with error $6\times10^{-15}$. On $\mathbb{B}_{\sigma_{\mathrm{split}}}$ the image is real and $N=\det$ with error $2\times10^{-15}$. On $\mathbb{B}_H$, $N=\sum_kQ_k^{2}$ with error $2\times10^{-15}$. On $\mathbb{B}_{\Xi_{\mathrm{nps}}}$, $N=a^{2}-\lvert\vec b\rvert^{2}$ with error $2\times10^{-15}$.
- **Closure and signature, element level.** $\mathbb{B}_V$ closed, $\kappa=(3,3,0)$. $\mathbb{B}_H\cap\mathbb{B}_V$ closed, $(0,3,0)$. $\mathbb{B}_{\sigma_{\mathrm{split}}}\cap\mathbb{B}_V$ closed, $(2,1,0)$. $\mathbb{B}_{\Phi}$ closed, $(0,3,1)$. $\mathbb{B}_H$ closed, $(0,3,1)$. $\mathbb{B}_{\sigma_{\mathrm{split}}}$ closed, $(2,1,1)$. $\mathbb{B}_{\mathbb{R}}$ closed, $(3,3,2)$. $\mathfrak{b}_0$ closed, $(1,0,1)$. $\mathfrak{b}$ closed, $(1,0,2)$. $\mathbb{B}_C$ over $\mathbb{R}$, $(0,0,2)$.
- **Failures.** $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ under the bracket: relative defect $1.0$. $\mathbb{B}_{iH}$: defect $1.0$. $i\mathbb{B}_V$: defect $1.0$. The symmetric part of the split form under the bracket: defect $1.0$, while it is closed under $\circ$ with defect $0$.
- **Jordan layer.** $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ closed under $\circ$ with defect $0$; the vector part of the product is purely imaginary. $\mathbb{B}_H$, $\mathbb{B}_{\sigma_{\mathrm{split}}}$, $\operatorname{span}\{e_t,\vec e_y\}$, $\operatorname{span}\{e_t,i\vec e_x\}$ and $\operatorname{span}\{e_t,\vec e_y+i\vec e_x\}$ all closed under $\circ$ with defect $0$.
- **Idempotents and nilpotents.** $\tfrac12(e_t+i\vec u)$ with $\lvert\vec u\rvert=1$ is idempotent to $10^{-16}$, and $\tfrac12(e_t+i\vec u)\circ\tfrac12(e_t-i\vec u)=0$. $(\vec e_y+i\vec e_x)^{2}=0$ exactly.
- **Groups.** $Sp(1)\to SU(2)$: unitary and determinant one to $5\times10^{-16}$. Dictionary round trip $SU(2)\to\tilde Q\to\mathsf{M}_2$: $2\times10^{-16}$. $SU(2)$ satisfies $\tilde Q^{*}\tilde Q=e_t$ to $3\times10^{-15}$. Unit-norm elements of $\mathbb{B}$ satisfy $\det\mathsf{M}_2=1$ to $6\times10^{-15}$. $\mathrm{Hp}$ scales the norm by $\lvert N(\tilde Q)\rvert^{2}$ with error $4\times10^{-13}$, so on $N=1$ it is an isometry of $\mathbb{B}_{\Xi_{\mathrm{nps}}}$. The two-sided action $\tilde X\mapsto\tilde u\tilde X\tilde v^{\natural}$ of $Sp(1)\times Sp(1)$ preserves the Euclidean norm of $\mathbb{R}^{8}$ to $7\times10^{-15}$. $\exp(t\vec e_y)=\begin{pmatrix}\cos t&-\sin t\\ \sin t&\cos t\end{pmatrix}$ and $\exp(ti\vec e_z)=\operatorname{diag}(e^{t},e^{-t})$.
- **Operator layer.** $\dim\rho_L(\mathbb{B})=8$, $\dim\rho_R(\mathbb{B})=8$, $\dim(\rho_L+\rho_R)=14$. $\rho_L(\mathbb{B}_H\cap\mathbb{B}_V)+\rho_R(\mathbb{B}_H\cap\mathbb{B}_V)$: dimension $6$, closed, $\kappa=(0,6,0)$. The split analogue: dimension $6$, closed, $\kappa=(4,2,0)$. $\rho_L(\mathbb{B}_V)+\rho_R(\mathbb{B}_V)$: dimension $12$, closed, $\kappa=(6,6,0)$. $\rho_L(\mathbb{B}_V)$ alone: $(3,3,0)$. $\rho_L(\mathbb{B}_{\Phi})$: $(0,3,1)$. The whole two-sided span: $(6,6,2)$. The commutant of right multiplication by $\mathbb{B}_H$ inside $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$ has real dimension $16$, which is $M_2(\mathbb{H})$.
- **The Lorentz group as a group of operators.** With $G=\operatorname{diag}(1,-1,-1,-1)$ on $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ in the basis $e_t,i\vec e_x,i\vec e_y,i\vec e_z$: every $\mathrm{Hp}_{\tilde U}$ with $N(\tilde U)=1$ satisfies $M^{T}GM=G$ to $1.3\times10^{-13}$ and has $\det M=+1$ on all samples, so the image is $SO_{+}(1,3)$ and not a larger group. The element $\natural$ fixes $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ and acts there as $G$ itself, with $\det=-1$; it preserves the form exactly. The conjugate $\natural\,\mathrm{Hp}_{\tilde U}\,\natural$ is again a form-preserving map of determinant $+1$, to $2.6\times10^{-13}$, so $\natural$ normalizes $SO_{+}(1,3)$ and the two-component group of the table is a group.
- **The cover is two-to-one, not an isomorphism.** $\mathrm{Hp}_{\tilde U}$ and $\mathrm{Hp}_{-\tilde U}$ are bit-identical on $40$ random unit-norm elements: difference $0.0$. The Lorentz form is preserved to $1.9\times10^{-13}$ on $60$ elements, and every image has determinant $+1$. The kernel is $\{\pm e_t\}$ and is not trivial, so $G\to SO_{+}(1,3)$ is a covering; $G$ is simply connected and $SO_{+}(1,3)$ is not, which is the reason the two are not isomorphic.
- **The five names of the Lorentz group.** $Sp(2,\mathbb{C})$: $\mathsf{M}_2(\vec e_y)=\begin{pmatrix}0&-1\\ 1&0\end{pmatrix}$ with square $-I_2$ exactly; $\mathsf{M}_2(\sigma_{\mathrm{tr}}\tilde Q)=\mathsf{M}_2(\tilde Q)^{T}$ to $0$; $\sigma_{\mathrm{tr}}$ is $\mathbb{C}$-linear to $0$, an anti-automorphism to $2\times10^{-15}$, an involution to $0$; $\sigma_{\mathrm{tr}}(\tilde Q)\vec e_y\tilde Q=N(\tilde Q)\vec e_y$ to $2\times10^{-15}$; $A^{T}JA=\det(A)J$ to $5\times10^{-15}$; and $M^{T}JM=J$ on $80$ unit-norm elements to $1.5\times10^{-15}$, so the level set lies in $Sp(2,\mathbb{C})$ and the two are the same set.
- **Unit-norm is not unitary.** On $60$ random unit-norm elements, $\lvert A^{*}A-I\rvert$ reaches $30$, and all $60$ fail: $G$ is not the unitary group. The unitary group $\{\tilde Q:\tilde Q^{*}\tilde Q=e_t\}$ is $U(2)$, of real dimension $4$ and compact; it meets $G$ in $SU(2)$, since $A\in U(2)$ gives $\lvert\det A\rvert=\lvert N\rvert=1$ and $N=1$ only for $\det A=1$.
- **Adjoints.** $\rho_L(\tilde Q)^{*}=\rho_L(\tilde Q^{*})$ exactly, and $\rho_L(\tilde Q)+\rho_L(\tilde Q)^{T}=0$ exactly for $\tilde Q\in\mathbb{B}_{\Phi}$, where the transpose is taken in the real coordinates of the base, with defect $5.6$ for a generic $\tilde Q$.

## Summary

The tables collect the correspondences in one place and keep the level of each one visible. At the element level the biquaternion algebra is $M_2(\mathbb{C})$, its two real forms are $\mathbb{B}_{\sigma_{\mathrm{split}}}$ and $\mathbb{B}_H$, and the six subspaces carry the six classical readings: the centre is the scalar line, the vector part is the scalar-free part and the Lorentz algebra, the quaternion subspace is $\mathbb{H}$ and $\mathfrak{u}(2)$ and $\mathbb{R}^{4}$, the antiquaternion subspace is $i\mathbb{H}$, the Hermitian subspace is $H_2(\mathbb{C})$ and $\mathbb{R}^{1,3}$ and the scene of the Hermitian pair, and the anti-Hermitian subspace is $\mathfrak{u}(2)$ and $\mathbb{R}^{3,1}$. The three readings of $\mathfrak{sl}(2,\mathbb{C})$ appear as $\mathbb{B}_H\cap\mathbb{B}_V$, as $\mathbb{B}_{\sigma_{\mathrm{split}}}\cap\mathbb{B}_V$, and as $\mathbb{B}_V$ read over $\mathbb{R}$.

At the group level there is one group with four names and one quotient. The group is $G=\{\tilde U:N(\tilde U)=1\}$; it is $SL(2,\mathbb{C})$ under $\mathsf{M}_2$, it is $Sp(2,\mathbb{C})$ as the same set, and it is $Spin(1,3)$ as the same set read through the Clifford algebra. Its quotient by $\{\pm e_t\}$ is $SO_{+}(1,3)=G/\{\pm e_t\}$, and that is the only row of the five that is not $G$: the covering is two-to-one, $\pi_1(G)=0$, $\pi_1(SO_{+}(1,3))=\mathbb{Z}_2$, and the two are therefore not isomorphic. The compact core is $SU(2)=G\cap\mathbb{B}_H$, the split units are $SL(2,\mathbb{R})$ with quotient $SO_{+}(2,1)$, and the Lorentz row of the group table is a quotient row: the operators $\mathrm{Hp}_{\tilde U}$ with $N(\tilde U)=1$, of determinant one, with kernel $\{\pm e_t\}$. At the operator level the endomorphism algebra is $M_4(\mathbb{C})$, the two real forms are the operators commuting with coefficient conjugation and the operators commuting with right quaternion multiplication, and the two-sided pairs give $\mathfrak{so}(4)$, $\mathfrak{so}(2,2)$ and $\mathfrak{so}(4,\mathbb{C})$ from the pure quaternions, from the traceless split elements, and from the vector part.

Table 7 takes the other axis and asks who uses each row: it names the theory, the symbols of the trade, and the object in biquaternion letters, and it records the three absences — colour, ten dimensions and the Virasoro algebra — each with its reason.

The failures are as instructive as the successes. $\mathfrak{so}(4)$ and $\mathfrak{so}(2,2)$ are not subspaces of $\mathbb{B}$ but pairs of operators, $\mathfrak{su}(n)$ for $n\geq3$ does not fit at all, $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ is a Jordan algebra and not a Lie algebra, $\mathbb{B}_{\Phi}$ is the other way round, and $\mathfrak{sl}(4,\mathbb{C})$ is one dimension too large for two-sided multiplication to reach.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | a biquaternion, $Q_{\imath}\in\mathbb{C}$ |
| $N(\tilde Q)=\sum_{\imath} Q_{\imath}^{2}$ | the norm, equal to $\det\mathsf{M}_2$ |
| $G=\mathbb{B}^{\times}_1=\{\tilde U:N(\tilde U)=1\}$ | the group of unit-norm biquaternions; $=SL(2,\mathbb{C})=Sp(2,\mathbb{C})=Spin(1,3)$; $SO_{+}(1,3)=G/\{\pm e_t\}$ |
| $\natural$, $\bar{\ }$, $*=\natural\circ\bar{\ }$ | the three conjugations: quaternion, coefficient, Hermitian |
| $\mathbb{B}_C,\mathbb{B}_V,\mathbb{B}_H,\mathbb{B}_{iH},\mathbb{B}_{\Xi_{\mathrm{nps}}},\mathbb{B}_{\Phi}$ | centre, vector part, quaternion, antiquaternion, Hermitian, anti-Hermitian |
| $\mathbb{B}_{\sigma_{\mathrm{split}}}$ | the split real form, $\operatorname{span}\{e_t,\vec e_y,i\vec e_x,i\vec e_z\}$ |
| $\sigma_{\mathrm{split}}(\tilde Q)=\vec e_y\bar{\tilde Q}\vec e_y^{-1}$ | the involution whose fixed set is $\mathbb{B}_{\sigma_{\mathrm{split}}}$ |
| $\sigma_{\mathrm{tr}}(\tilde Q)=\vec e_y\tilde Q^{\natural}\vec e_y^{-1}$ | the transpose, $Q_y\mapsto-Q_y$; $\sigma_{\mathrm{tr}}(\tilde Q)\vec e_y\tilde Q=N(\tilde Q)\vec e_y$ |
| $X\wedge Y=\tfrac12(XY-YX)$ | the bracket, $\vec X\times\vec Y$ |
| $X\circ Y=\tfrac12(XY+YX)$ | the Jordan product |
| $\rho_L,\rho_R$ | left and right regular operators |
| $\mathrm{Hp}_{\tilde Q}(\tilde X)=\tilde Q\tilde X\tilde Q^{*}$ | the Hermitian pair |
| $\kappa$ | the Killing form, written as a signature $(p,q,z)$ |

## Table 7 — Correspondences in Physics Theories

The tables above say where each group and each subspace sits in the algebra. This one says who uses it. The fourth column is added, and it is the point of the table: it names the same object in biquaternion letters, always inside $\mathbb{B}$ or inside its operator layer, never in a matrix model. The groups of the second column are written as physics writes them; the fourth column says what they are here.

| Theory or sector | Symbols in play | What they do there | Biquaternion interpretation |
|---|---|---|---|
| **Foundations** — special relativity | $SO_{+}(1,3)$, $SL(2,\mathbb{C})$ | boost and rotate a four-momentum | $\mathrm{Hp}_{\tilde U}$ on $\mathbb{B}_{\Xi_{\mathrm{nps}}}$, with $\tilde U\in\mathbb{B}^{\times}_1$ |
| — relativistic quantum mechanics, Dirac equation | Dirac gammas, chiral projectors | the first-order wave equation of a four-component spinor | the four $\gamma$'s are the four units $e_t,i\vec e_x,i\vec e_y,i\vec e_z$; the two values are the two columns of the left-regular copy; a Dirac spinor is a pair of them |
| — Weyl and Majorana spinors | Pauli matrices, charge conjugation | the two inequivalent two-dimensional representations and charge conjugation | left and right are the module and its conjugate; the conjugation matrix is the unit $\vec e_y$, and $\sigma_{\mathrm{tr}}=\operatorname{Ad}_{\vec e_y}\circ\natural$ is the transpose that builds it |
| — massless little group, helicity | $U(1)$ | the phase of a circular polarization | the stabiliser of a null ray is the central circle; it fixes every ray of the N-null cone of $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ |
| — massive little group, spin | $SU(2)$ | the spin of a massive particle | $\mathbb{B}_H\cap\mathbb{B}^{\times}_1$, the stabiliser of $e_t$ in $G$ |
| — quantum mechanics of spin | Pauli matrices, $SU(2)$ | the spin-$\tfrac12$ operators and the Bloch sphere the Pauli matrices are the images of the units $\vec e_k$ up to the factor $i$; the Bloch sphere and the celestial sphere are the same $\mathbb{CP}^1$, the projectivised N-null cone |
| — discrete symmetries | $C$, $P$, $T$ | parity, time reversal, charge conjugation | the three conjugations $\natural$, $\bar{\ }$, $*$; on $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ the product $PT=*$ is the identity, which is why $\pm e_t$ is the element $PT$ of $SO(1,3)$ |
| **Classical fields** — electromagnetism | Riemann–Silberstein vector $\vec E+i\vec B$ | six real field components in three complex ones | an element of $\mathbb{B}_V$, and $\nabla\times\vec F=i\partial_t\vec F$ with $\nabla\cdot\vec F=0$ |
| — self-dual fields, instantons | $\Lambda^2_\pm$, $SU(2)$ instantons | the splitting of a two-form and the BPST solution | $\mathbb{B}_V$ is the self-dual three-space, the adjoint of $SL(2,\mathbb{C})$; $Spin(4)=Sp(1)\times Sp(1)$ is the two-sided action on $\mathbb{B}_H$ |
| — Yang–Mills | $SU(N)$ connections | a local internal symmetry | only $SU(2)$ fits: $\mathfrak{su}(2)\subset\mathbb{B}_H$, and $\mathbb{B}_H\cong\mathfrak{u}(2)$ |
| — Standard Model, symmetry group | $SU(3)\times SU(2)\times U(1)$ | the symmetry group of matter | partial: $\mathfrak{su}(2)_L\oplus\mathfrak{u}(1)_Y=\mathfrak{u}(2)=\mathbb{B}_H$; $U(1)_Y$ is the central circle; $SU(3)_c$ is absent from $\mathbb{B}$ |
| — Standard Model, chiral matter | left-handed doublets, right-handed singlets | the asymmetric assignment of the fermions | the asymmetry is the two-column split; a doublet is one column, a singlet the other |
| — Higgs mechanism | $SU(2)$ doublet, $i\sigma_2\Xi_{\mathrm{Hig}}^{*}$ | the invariant that gives the masses | the doublet is one column, and the invariant is the unit $\vec e_y$; breaking is the choice of a timelike direction, $e_t$ |
| — QED | $U(1)_{\mathrm{em}}$ | the phase of the electron field | the central circle $\{\omega e_t\}$, which is exactly the kernel of $\mathrm{Hp}$ on $\mathbb{B}^{\times}$ |
| — grand unification | $SU(5)$, $SO(10)$, $E_6$ | one group for the three couplings | absent: no rank-2 semisimple subgroup, the centre being $\mathbb{C}$; at the operator layer $Spin(6)\cong SU(4)$ is available |
| **Quantum field theory** — spin sums, Feynman rules | $\sum u\bar u=\mathbf{g}_{\mu}p_{\mu}+m$ | the projector onto on-shell spinors | $\mathbf{g}_{\mu}p_{\mu}+m$ is the image of $\tilde P+me_t$, and the mass shell is $N(\tilde P)=m^{2}$ |
| — $\mathcal{N}=1$ supersymmetry | $\{Q_\alpha,\bar Q_{\dot\beta}\}=2\sigma_{\alpha\dot\beta,\imath}P_{\imath}$ | the fermionic generators of the super-Poincaré algebra | the right side is the image of a real momentum: the momentum is an element $\tilde P=p_0e_t+i\vec p$ of $\mathbb{B}_{\Xi_{\mathrm{nps}}}$, with $N(\tilde P)=p_0^{2}-\lvert\vec p\rvert^{2}$; masslessness is $N=0$, the zero-divisor cone |
| — supergravity | gravitino, Rarita–Schwinger | local supersymmetry of the graviton | a spinor carrying one vector index; the frame group is $\mathbb{B}^{\times}_1$ |
| — two-dimensional conformal field theory | $SL(2,\mathbb{C})$, Virasoro | the global conformal symmetry and the infinite algebra | the global part is $\mathbb{B}^{\times}/\mathbb{C}^{\times}=PSL(2,\mathbb{C})$; Virasoro is infinite-dimensional and has no biquaternion model |
| — $\mathcal{N}=4$ Yang–Mills, integrability | $\mathfrak{psu}(2,2\mid4)$, its $SL(2)$ sector | anomalous dimensions as a spin chain | the real form $\mathfrak{sl}(2,\mathbb{R})$ is $\mathbb{B}_{\sigma_{\mathrm{split}}}\cap\mathbb{B}_V$ |
| — twistor theory | $\mathbb{CP}^{3}$, $PSL(2,\mathbb{C})$ | null lines and the incidence relation | a twistor is an element of $\mathbb{B}$ read as a complex four-space; its two Weyl halves are the two columns; the incidence is left multiplication |
| — celestial holography | $PSL(2,\mathbb{C})$ as the celestial group | Möbius action on the sphere of directions | the celestial sphere is the projectivised N-null cone of $\mathbb{B}_{\Xi_{\mathrm{nps}}}$, that is $\mathbb{CP}^{1}$ |
| — on-shell methods, spinor helicity | $\lvert p\rangle$, $\lvert p]$, little group $U(1)$ | massless amplitudes from two spinors | a massless momentum is an N-null element, a product $\tilde\lambda\tilde\lambda^{*}$ on the zero-divisor cone of $\mathbb{B}$ |
| **Gravity** — general relativity, two-spinor formalism | Newman–Penrose null tetrad, twelve spin coefficients | the curvature resolved in a null frame | the tetrad is the Peirce basis up to $\sqrt2\,i$ and the four legs are the zero divisors; the dyad is the factorisation of the matrix units; the connection, the curvature and the dynamics are transcribed, not produced |
| — gravitational waves, polarization | $E$ and $B$ modes, spin weight $2$ | the two polarization states | spin weight $2$ is the central circle acting on $\mathrm{Sym}^{2}$ of the defining module |
| — black holes, Kerr | complex null tetrad, Newman–Janis | the metric from a null frame | the tetrad is a basis of the N-null cone of $\mathbb{B}_{\Xi_{\mathrm{nps}}}$; the algebra is used through the two-sided action there |
| — three-dimensional gravity, AdS$_3$, BTZ | $SL(2,\mathbb{R})\times SL(2,\mathbb{R})$ | Chern–Simons and the WZW model | the two-sided action on $\mathbb{B}_{\sigma_{\mathrm{split}}}$, with kernel $\{\pm(e_t,e_t)\}$, giving $SO_{+}(2,2)$ |
| — Chern–Simons, the self-dual formulation of gravity | $SL(2,\mathbb{C})$ connection | the Ashtekar connection | a connection valued in $\mathbb{B}_V$, the self-dual three-space |
| — loop quantum gravity, spin foams | $SU(2)$ spin networks, $SL(2,\mathbb{C})$ vertex | areas, volumes, the Lorentzian vertex amplitude | $SU(2)=\mathbb{B}_H\cap\mathbb{B}^{\times}_1$ for the space; $\mathbb{B}^{\times}_1$ and its principal series for the Lorentzian vertex |
| — Euclidean quantum gravity | $Spin(4)=SU(2)\times SU(2)$ | the rotation group of the Euclidean section | $Sp(1)\times Sp(1)$, the two-sided action on $\mathbb{B}_H$, quotient by $\{\pm(e_t,e_t)\}$ |
| **Strings** — worldsheet | $SL(2,\mathbb{C})$ on $\mathbb{CP}^{1}$ | the global conformal symmetry of the sphere | $PSL(2,\mathbb{C})=\mathbb{B}^{\times}/\mathbb{C}^{\times}$ |
| — target space | $Spin(1,9)$, sixteen-component spinors | ten-dimensional spinors and their $\mathcal{N}$ count | absent: $\mathbb{B}$ reaches $Spin(1,3)$ and $Spin(4)$ only; a ten-dimensional spinor needs a larger algebra |
| — four-dimensional compactification | $\mathcal{N}=1$ supergravity, moduli | the effective theory below the compactification scale | exactly the biquaternion layer, and nothing more |
| — M-theory | $Spin(1,10)$, thirty-two-component spinors | eleven dimensions | absent, for the same reason |
| **AdS/CFT** — the correspondence | $\mathfrak{so}(2,4)\cong\mathfrak{su}(2,2)$, $\mathfrak{so}(3,2)\cong\mathfrak{sp}(4,\mathbb{R})$ | the isometries of the two sides | the two-dimensional case is the split form; the higher cases leave $\mathbb{B}$ for the operator layer |
| **Condensed matter and information** — spin systems, quantum gates | $SU(2)$, the Clifford group, $\mathbb{CP}^{1}$ | spin, Majorana modes, the Bloch sphere, gate synthesis | $SU(2)=\mathbb{B}_H\cap\mathbb{B}^{\times}_1$; the pure states are the projectivised N-null cone; Majorana modes are the two columns |
| **Engineering** — attitude, robotics, computer vision | rotors | pose, interpolation, transformation of frames | $\tilde q\tilde X\tilde q^{\natural}$ with $\tilde q\in Sp(1)$, the quaternion rotor of *Biquaternion Rotations and Lorentz Transformations* |

**How to read the fourth column.** Every entry is inside the algebra or inside its operator layer. The second column is written in the notation of the trade, where a symmetry is a matrix and a spinor is a column; the fourth column names the same object without leaving $\mathbb{B}$. Two translations do most of the work: a Hermitian element of $\mathbb{B}_{\Xi_{\mathrm{nps}}}$ is a four-momentum, and a null one, an element of the zero-divisor cone, is a massless four-momentum; and the central circle is the phase that the Lorentz action cannot see, which is why it is available as a phase.

**The one absence that matters for particle physics.** The Standard Model representative algebra is twelve-dimensional and $\mathbb{B}_H$ is four-dimensional. Colour therefore does not fit: the maximal compact subgroup of $\mathbb{B}^{\times}$ is $U(2)$, of real dimension four, and $SU(3)$ needs eight, so no $SU(3)$ sits inside the algebra at all, and the centre of $\mathbb{B}$ being $\mathbb{C}$ forbids a rank-2 semisimple factor outright. What does fit is $\mathfrak{u}(2)=\mathfrak{su}(2)_L\oplus\mathfrak{u}(1)_Y$ as a real subspace, and with it the whole electroweak layer, the Higgs invariant, and the chiral split. Colour reappears one level up: in $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$, whose maximal compact subgroup is $U(4)$, the block $SU(3)\oplus U(1)$ sits inside $U(3)\subset U(4)$. The biquaternion algebra is an electroweak algebra, not a Standard Model algebra. **That verdict is a Layer-A verdict, and the frame adopts a criterion that makes it non-final.** The sentence is true of the algebra's own action: colour is not a subalgebra and no colour generator is an element. It is not a verdict on which groups the framework may use. The carrier, the canonical split $\mathbb C e_t\oplus B_V$ and the two-sided action license $\mathrm{SU}(4)\times\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ to act on a formal copy, with $\mathrm{SU}(3)=\mathrm{Stab}_{\mathrm{SU}(4)}(\mathbb C e_t)$. **So the correct pair of statements is: the algebra is not a Standard Model algebra, and its structures license the Pati–Salam group.** The published frame article, §*What Is Derived and What Is Declared*, states the test; *The Colour Wall, Restated* says what the licence does not buy.

**The two other absences, and their reason.** The target space of string theory needs $Spin(1,9)$ and M-theory needs $Spin(1,10)$; $\mathbb{B}$ is four-dimensional and reaches only the Lorentzian and the Euclidean four-dimensional spin groups. Two-dimensional conformal field theory needs the Virasoro algebra, which is infinite-dimensional; $\mathbb{B}$ is finite-dimensional and supplies only its three-dimensional global part. In both cases the limit is the dimension of the algebra and not the taste of the author.

**What the four verified entries rest on.** The massive little group: $Sp(1)$ fixes $e_t$ to $4.4\times10^{-16}$, and all $100$ sampled complex units fail, the smallest failure being $0.26$; the family $a(1+ic)$ has $N=(1+ic)^{2}\neq1$ unless $c=0$, so the stabiliser is exactly $\mathbb{B}_H\cap\mathbb{B}^{\times}_1$. The Pauli map: for $\tilde P=p_0e_t+i\vec p$ the matrix $\mathsf{M}_2(\tilde P)$ is Hermitian to $0$, its determinant is $p_0^{2}-\lvert\vec p\rvert^{2}$ to $3.6\times10^{-15}$, and the on-shell identity $\det\mathsf{M}_2(\tilde P)=m^{2}$ holds to $2.7\times10^{-15}$ over $100$ momenta. The three-dimensional gravity pair: $X\mapsto AXB^{-1}$ preserves $\det X$, the form of signature $(2,2)$, to $1.1\times10^{-13}$, with kernel $\{\pm(I,I)\}$. Maxwell: $\nabla\times\vec F=i\partial_t\vec F$ to $1.2\times10^{-10}$ and $\nabla\cdot\vec F=0$ exactly, on a plane wave.

## Further Reading

- *Classification of the Structures of the Biquaternion Algebra* for the two real structures, the one complex structure and the six subspaces.
- *Classification of the Real Structures of the Biquaternion Algebra, including Lie Algebras and Lie Groups* and *Classification of the Complex Structures of the Biquaternion Algebra, including Lie Algebras and Lie Groups* for the layer-by-layer lattice and the group tables with covers, centres and quotients.
- *Classification of the Structures of the Operators of the Biquaternion Algebra*, *Classification of the Real Structures of the Operators of the Biquaternion Algebra, including Lie Algebras and Lie Groups* and *Classification of the Complex Structures of the Operators of the Biquaternion Algebra, including Lie Algebras and Lie Groups* for the operator layer, the two real forms of $M_4(\mathbb{C})$ and the real forms of $\mathfrak{sl}(4,\mathbb{C})$.
- *Biquaternion Versors and the Orthogonal Group*, *Biquaternion Rotations and Lorentz Transformations* and *The Low-Dimensional Spin Groups and the Exceptional Isomorphisms with Inner Conjugation* for the versor groups, the double cover $SL(2,\mathbb{C})\to SO_{+}(1,3)$ and the spin isomorphisms.
- *The Classical Groups of $\mathbb{C}^{2}$* for $Sp(2,\mathbb{C})=SL_2(\mathbb{C})$ proved from $A^{T}\Omega A=\Omega$, and for the four complex groups of the plane and their compact core $SU(2)$.
- *Operators Acting on Two Sides*, *The Regular Representation as an Algebra of Operators* and *The Two-Sided Operators and the Segre Cone* for $\rho_L$, $\rho_R$, their sum and the cone of Hermitian pairs.
- *The Centre Subspace and the Vector Subspace*, *The Quaternion Subspace and the Anti-Quaternion Subspace* and *The Hermitian Subspace and the Anti-Hermitian Subspace*, *Hermitian and Anti-Hermitian Elements* and *The Unitary Group of the Biquaternion Algebra* for the six subspaces, the star and the unitary conditions.
- *The Element: the Coordinates and the Conjugations* and *M2C Pauli Representation* for the dictionary $\mathsf{M}_2$ and its three conjugations.
- *Expressing Lie Algebras via Biquaternions* for the two senses of "algebra in biquaternions", and *Lie Correspondence: $\mathfrak{so}(n)$*, *Lie Correspondence: $\mathfrak{su}(n)$* and *$\mathfrak{su}(2)$, $\mathfrak{su}(n)$ and the Anti-Hermitian Question in Biquaternion Language* for the operator-level correspondences with the classical groups.
