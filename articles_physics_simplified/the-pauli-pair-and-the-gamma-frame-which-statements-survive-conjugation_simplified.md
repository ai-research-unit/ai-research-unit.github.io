# __The Pauli Pair and the Gamma Frame: Which Statements Survive Conjugation (simplified)__

----> <a href="../articles_physics/the-pauli-pair-and-the-gamma-frame-which-statements-survive-conjugation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A root of the unit fixes a Peirce frame whose $4\times4$ display is the $2\times2$ Pauli image written twice, so every fact about the bigger picture is the smaller one doubled or squared, and the two familiar displays — Pauli and gamma — carry an unmarked spatial direction that a relabelling test exposes: a statement that does not return itself under the exchange of two spatial units is a statement about the page and not about the algebra.

What is not claimed: no computation done in the Pauli or gamma display is wrong — the Clifford relations hold in every display, every trace and determinant is invariant, an amplitude computed with gammas is correct, and the Dirac equation written with the five gammas is the equation of the literature. The claim is about writing: a fundamental equation should not privilege a direction the physical reality does not contain, because the privilege then travels with the formula and cannot be distinguished from the physics.

## The Load-Bearing Ideas

### 1. The root, the Peirce frame and the tensor display

A root of the unit fixes a frame. For $\vec Z=\sum_{\imath\in\{x,y,z\}}a_{\imath}\vec e_{\imath}$ with $\vec Z^{2}=-(a_x^{2}+a_y^{2}+a_z^{2})e_t=e_t$, the condition is $a_x^{2}+a_y^{2}+a_z^{2}=-1$ — one complex equation in three unknowns, a family of real dimension four. The standard root is $\vec\Xi=i\vec u_{\mathrm r}$ — the root at the particular spatial direction, the state's own axis, which the algebra does not single out; here the worked example of it is $\vec e_z$ — giving

$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12\bigl(e_t+ i\vec u_{\mathrm r}\bigr),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12\bigl(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2}\bigr),
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\tfrac12\bigl(e_t- i\vec u_{\mathrm r}\bigr),\qquad
\vec\Pi_{\mathrm{nil},+-}=\tfrac12\bigl(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}\bigr),
$$

in the order $\mathcal{P}=(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+},\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--})$ (idempotents and nilpotents, the $\pm$ a sign pair). In that frame the sixteen matrices are monomial, unitary, of determinant one, with entries in $\mathbb{Z}[i]$, and the display is a tensor product:

$$
L(\tilde Q)=\mathrm{I}_2\otimes\mathsf{M}_2(\tilde Q),\qquad R(\tilde Q)=\mathsf{M}_2(\tilde Q)^{\mathsf{T}}\otimes\mathrm{I}_2 ,
$$

the idempotents being the first and fourth frame vectors and the stitch a pure swap, $R=\mathsf{P}L^{\mathsf{T}}\mathsf{P}$. Only the six coordinate roots keep the sparsity — $\pm i\vec e_x$, $\pm i\vec e_y$, $\pm i\vec e_z$ give one frame up to cyclic relabelling and the exchange of the idempotents; a root with two nonzero coordinates densifies every array.

### 2. The doubling rule

At size two the same data appear at half the size: $\operatorname{Tr}\mathsf{M}_2(\tilde Q)=2Q_t$, $\det\mathsf{M}_2(\tilde Q)=N$ (the quaternionic norm), spectrum $\{Q_t+iB,\ Q_t-iB\}$ with $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$, and rank in $\{0,1,2\}$.

| Quantity | Size two | Size four | Rule |
|---|---|---|---|
| trace | $2Q_t$ | $4Q_t$ | double |
| determinant of the image | $N$ | $N^{2}$ | square |
| characteristic polynomial | degree $2$ | its square | square |
| spectrum | $\eta_{\pm}$ once each | each twice | repeat |
| rank | $r$ | $2r$ | double |
| minimal polynomial | degree $2$ | degree $2$ | unchanged |

The last row is the exception: the characteristic polynomial squares and the minimal polynomial does not, because the square of a minimal polynomial is not minimal — the element has two eigenmodes and not four. The doubling is bookkeeping and not physical multiplicity: the column index is not a value, not a generation, not a particle label, because the two columns are the dimensions of the module and the two minimal left ideals they correspond to are isomorphic.

### 3. The Pauli correspondence, and the one-sidedness of the qubit

| Unit | Matrix | Hermitian |
|---|---|---|
| $e_t$ | $\mathrm{I}_2$ | yes |
| $\vec e_{\imath}$ | $-i\sigma_{\imath}$ | no |
| $i\vec e_{\imath}$ | $\sigma_{\imath}$ | yes |

$$
\mathsf{M}_2(\tilde Q)=Q_t\mathrm{I}_2-i\bigl(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3\bigr),
$$

with $\sigma_1,\sigma_2,\sigma_3$ the Pauli matrices, and $\mathsf{M}_2(\tilde Q^{*})=\mathsf{M}_2(\tilde Q)^{\dagger}$, so the fixed space of ${}^{*}$ is carried onto the Hermitian matrices. The factor $i$ is forced and the sign is forced: a real $2\times2$ matrix of square $-\mathrm{I}_2$ is a complex structure on $\mathbb{R}^{2}$, and three anticommuting ones are the quaternionic structure; the algebra whose vectors square to $-e_t$ needs the coefficient field to supply the $i$ that turns $\sigma_{\imath}$ into $-i\sigma_{\imath}$, while the alternative assignment keeps the squares and fails the products.

There is no second side at size two. The right action there is the ordinary product $\mathsf{A}\mapsto\mathsf{A}\,\mathsf{M}_2(\tilde Q)$, not left multiplication by a matrix unless the matrix is scalar; the transposition and the conjugation coincide, the conjugating matrix being $\varepsilon=i\sigma_2$ with $\varepsilon^{\mathsf{T}}=-\varepsilon$, $\varepsilon^{2}=-\mathrm{I}_2$:

$$
\mathsf{M}_2(\tilde Q^{\natural})=\varepsilon\,\mathsf{M}_2(\tilde Q)^{\mathsf{T}}\varepsilon^{-1}.
$$

At size four the two operations separate, and that separation is what the regular picture buys: the $2\times2$ image is a model of the module, and anything needing the algebra as a carrier — a commutator of two multiplications, a two-sided operator, the Peirce corners — has no home at that size.

### 4. Left carries, right couples: the mass is a right action

Left multiplication composes forward, $L(\tilde Q_2\tilde Q)=L(\tilde Q_2)L(\tilde Q)$, which is associativity read on the left; right multiplication carries the product backwards, $R(\tilde Q_2\tilde Q)=R(\tilde Q)R(\tilde Q_2)$. Left multiplication preserves the column index, so a term coupling the two columns cannot be a left action. The coupling is the right multiplication by the column swap

$$
J=i\vec e_x,\qquad J^{2}=e_t,\qquad \mathsf{M}_2(J)=\sigma_1,\qquad R_J(\tilde Q)=\tilde QJ ,
$$

and $R_J$ exchanges the two columns with $R_J^{2}=\mathrm{I}$. The coupling element must be invertible, because the mass is a bijection between the copies — one coefficient in each direction; a nilpotent cannot serve: for $\vec\Pi_{\mathrm{nil},-+}$ the matrix is $E_{21}$, the right multiplication carries the first column into the second and annihilates the second, so the map has rank two and no inverse — a one-way copy flip, not a mass. Boundary: the statement is structural, says which kind of action can couple and that the element must lie off the cone; it gives the coupling no value and produces no mass spectrum.

### 5. The defect is the unmarked direction

The Pauli matrices are $\sigma_1=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $\sigma_2=\begin{pmatrix}0&-i\\i&0\end{pmatrix}$, $\sigma_3=\begin{pmatrix}1&0\\0&-1\end{pmatrix}$. Two carry $i$ or zeros on the diagonal; the third is real and diagonal — a difference between three positions in a list, produced by the order in which the list was built: the root is $\vec\Xi=i\vec e_z$, the idempotents are built from $\vec e_z$, and $\sigma_3$ is the matrix of the unit the root was made from. The direction is in the frame, and the array reports it. In the gamma set the same thing happens in another shape: $\vec e_x$ sits in the left slot of $\gamma_0$, $\vec e_z$ in the right slot of $\gamma_3$ and $\gamma_5$, $\vec e_y$ in the right slot of three of them, and $\gamma_1,\gamma_2$ carry two at once, so three units of one rotation orbit appear as three unrelated objects.

The relabelling test. Apply the automorphism exchanging two spatial units, re-read, compare:

- $\vec e_{\imath}^{2}=-e_t$ returns itself with the index renamed — a fact about $\mathbb{B}$;
- $\sigma_3=\operatorname{diag}(1,-1)$ does not return itself — under the exchange of $\vec e_z$ with $\vec e_x$ the diagonal member becomes the first — a fact about the page.

Both are printed as equalities, in the same font, with no marker, so a writer who copies the second into a rotated context produces a formula wrong without being detectable as wrong.

The defect is not that the display has a direction — a frame is legitimate whenever the physics supplies one (a Stern–Gerlach apparatus, a beam, a background field breaking isotropy), and the practice is then to name it and use it. The defect is that the direction is unmarked: a sentence $\sigma_3[\vec u]$ with $\vec u$ the axis would be complete and rotatable; the sentence $\sigma_3$ with no axis is incomplete, cannot be rotated, and the notation has no place to put the missing name. The signs are the model of the other case: time is distinguished from space by the squares, $e_t^{2}=+e_t$ and $\vec e_{\imath}^{2}=-e_t$, an asymmetry carried by an object of the algebra, where it cannot be lost and needs no declaration. An asymmetry the physics has belongs in an object; a direction the physics does not have belongs nowhere.

### 6. The gamma frame, and the switch between displays

The five operators are five of the sixteen basis operators, in the coefficient frame:

$$
\gamma_0=iL_{e_t}R_{\vec e_x},\quad \gamma_1=iL_{\vec e_x}R_{\vec e_y},\quad \gamma_2=iL_{\vec e_y}R_{\vec e_y},\quad \gamma_3=iL_{\vec e_z}R_{\vec e_y},\quad \gamma_5=-iL_{e_t}R_{\vec e_z},
$$

satisfying the Clifford relations with sign vector $\varepsilon=(1,-1,-1,-1)$:

$$
\{\gamma_{\imath},\gamma_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}\mathrm{I}_4,\qquad (\gamma_{\imath})^{2}=-\mathrm{I}_4,\qquad \gamma_5^{2}=\mathrm{I}_4,\qquad \{\gamma_{\imath},\gamma_5\}=0,
$$

$$
\operatorname{tr}(\gamma_{\imath}\gamma_{\jmath})=4\varepsilon_{\imath}\delta_{\imath\jmath},\qquad
\operatorname{tr}(\gamma_5\gamma_{\imath}\gamma_{\jmath}\gamma_\rho\gamma_\sigma)=-4i\,\epsilon_{\imath\jmath\rho\sigma}.
$$

The frame is not canonical: if $S\in GL_4(\mathbb{C})$ then $S\gamma_{\imath}S^{-1}$ satisfy the same relations, so the frames form a homogeneous space under $GL_4(\mathbb{C})$, and the subgroup preserving the span of the generators is the Clifford group, acting on the frame by Lorentz transformations. The gamma set is one frame among a bundle of them, and the section is a dictionary and not a derivation.

One matrix carries the Peirce frame onto the axis-free one:

$$
C_{\Pi}=\frac12
\begin{pmatrix}
1&0&0&1\\
0&i&i&0\\
0&1&-1&0\\
i&0&0&-i
\end{pmatrix},
\qquad
L_{\mathrm{pau}}(\tilde Q)=C_{\Pi}^{-1}L_{\mathrm{axf}}(\tilde Q)\,C_{\Pi},
$$

with $\det C_{\Pi}=-\tfrac14$ and $C_{\Pi}^{-1}=2C_{\Pi}^{\dagger}$. The switch is two independent $2\times2$ Hadamard blocks and mixes no direction: one block joins $\{e_t,\vec e_z\}$ to the idempotent pair, the other joins $\{\vec e_x,\vec e_y\}$ to the nilpotent pair. Every invariant survives — products, anticommutators, traces, determinants, spectra, ranks, eigenvalue count — which is why a correspondence between two articles in different displays is a sentence and not a computation.

Two further readings of the same picture: a boost stores half its rapidity in the element and the whole of it in the congruence — $\tilde B_{\imath}=\cosh\frac{\upsilon_{\mathrm{rnd}}}{2}e_t+\sinh\frac{\upsilon_{\mathrm{rnd}}}{2}i\vec e_z$ with $\mathsf{M}_2(\tilde B_{\imath})=\operatorname{diag}(e^{k/2},e^{-k/2})$, the two-sided operator having $e^{k},1,1,e^{-k}$ — and the same factor appears for a rotation of angle $\theta$ as $e^{\pm i\theta/2}$ against $e^{\pm i\theta}$, so at $\theta=2\pi$ the spinor returns with a sign and the vector unchanged; and the central phase is the fibre $e^{i\theta}e_t\mapsto e^{i\theta}\mathrm{I}_2$, acting trivially in the two-sided operator, so a phase cannot be an observable.

## Five-Sentence Summary

1. A root of the unit fixes a Peirce frame — the standard root $i\vec u_{\mathrm r}$, the root at the particular spatial direction, of which $i\vec e_z$ is the worked example, with a four-real-parameter family of alternatives, only six coordinate roots keeping the sparsity — and gives the tensor display $L=\mathrm{I}_2\otimes\mathsf{M}_2$, $R=\mathsf{M}_2^{\mathsf{T}}\otimes\mathrm{I}_2$.
2. The $4\times4$ image is the $2\times2$ image written twice: additive quantities double, multiplicative ones square, the spectrum repeats, and the minimal polynomial alone stays at degree two.
3. The Pauli correspondence maps $e_t$ to $\mathrm{I}_2$, $\vec e_{\imath}$ to $-i\sigma_{\imath}$ and $i\vec e_{\imath}$ to $\sigma_{\imath}$, giving a one-sided qubit picture in which transposition and conjugation coincide through $\varepsilon=i\sigma_2$.
4. Left multiplication carries and preserves the column index, so the mass is a right multiplication by an invertible element such as $J=i\vec e_x$, never by a nilpotent.
5. Pauli and gamma displays carry an unmarked spatial direction — the relabelling test separates the algebra's $\vec e_{\imath}^{2}=-e_t$ from the page's $\sigma_3=\operatorname{diag}(1,-1)$ — though no computation in them is wrong.

## One-Sentence Version

The two displays are the same algebra at half size with one side, and their only defect is a direction left unmarked in the notation, which a relabelling test detects and the axis-free display avoids.

## What This Simplification Omits

- The readings I.2.p (the Peirce frame as a choice of axis) and I.2.q (the element's own diagonalising chart with its singularity at $B=Q_z$), the migration rules, the Summary of Notation and the Further Reading.

Kept: the root condition with the four-parameter family, the standard idempotents and nilpotents, the tensor display and pure-swap stitch, the six sparse roots; the full doubling table and the column-index caution; the Pauli correspondence table and formula, the forced factor, the one-sidedness with $\varepsilon=i\sigma_2$; the left/right composition laws with the mass as $J=i\vec e_x$ and the nilpotent failure; the relabelling test with both statements; the unmarked-direction argument with the $\sigma_3[\vec u]$ comparison and the time-as-sign model; the five gammas with their Clifford relations, traces, non-canonical frame and the switch $C_{\Pi}$ with $\det=-\tfrac14$; the half-rapidity and central-phase readings; and the explicit statement that no such computation is wrong.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*
