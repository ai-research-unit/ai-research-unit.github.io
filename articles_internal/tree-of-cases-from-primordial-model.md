# __Reducing the Complete Primordial Density to Its Cases: The Full Expression, the Row Surgery, and the Particular Cases__

> Internal working note. Not an article: no menu links it and no sitemap lists it. The reduction is performed on the
> eleven numbered rows of *The Census Above $M_{\mathrm{VR}}$*, not on the five blocks and not on subcomponents.
> A case is a named selection of rows, together with the values of the coefficients those rows carry. Everything here
> is above $M_{\mathrm{VR}}$ only: the group is $\mathrm{SU}(4)$, the vacuum is $\Xi=0$, and no statement crosses into
> the broken phase.

## 1. The Object

The complete density is one object, written as five blocks plus two gauge rows:

$$
\mathcal L
=\mathcal L_{1}
+\mathcal L_{1/2}
+\mathcal L_{0}
+\mathcal L_{1/2\otimes0}
+\mathcal L_{1,\mathrm{top}}
+\mathcal L_{\mathrm{gf}}
+\mathcal L_{\mathrm{gh}}.
$$

Eleven rows carry a nonzero coefficient. They are numbered once, by the census, and every article of the category
cites those numbers:

| row | block | structure | constant | type |
|---|---|---|---|---|
| $1$ | $\mathcal L_{1}$ | $-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}$ | — | $AAA$, $AAAA$ |
| $2$ | $\mathcal L_{1/2}$ | $\sum_{f}\bar\xi_{f}\bigl(-i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}\bigr)\xi_{f}$ | — | $\bar\xi A\xi$ |
| $3$ | $\mathcal L_{0}$ | $\operatorname{tr}(D_{\imath}\Xi)^{\dagger}(D_{\imath}\Xi)$ | — | $A\Xi\Xi$, $AA\Xi\Xi$ |
| $4$ | $\mathcal L_{0}$ | $-\mu_{\Xi}\operatorname{tr}\Xi^{2}$ | $\mu_{\Xi}$ | two-point |
| $5$ | $\mathcal L_{0}$ | $-\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)^{2}$ | $\mu_{s}$ | two-point |
| $6$ | $\mathcal L_{0}$ | $-\lambda_{1}\operatorname{tr}\Xi^{4}$ | $\lambda_{1}$ | $\Xi\Xi\Xi\Xi$ |
| $7$ | $\mathcal L_{0}$ | $-\lambda_{2}\bigl(\operatorname{tr}\Xi^{2}\bigr)^{2}$ | $\lambda_{2}$ | $\Xi\Xi\Xi\Xi$ |
| $8$ | $\mathcal L_{0}$ | $-\lambda_{3}\bigl(\operatorname{tr}\Xi\bigr)^{2}\operatorname{tr}\Xi^{2}$ | $\lambda_{3}$ | $\Xi\Xi\Xi\Xi$ |
| $9$ | $\mathcal L_{0}$ | $-\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{4}$ | $\lambda_{4}$ | $\Xi\Xi\Xi\Xi$ |
| $10$ | $\mathcal L_{1/2\otimes0}$ | $y\,\bar\xi\Xi_{0}\xi+\text{h.c.}$ | $y$ | $\bar\xi\xi\Xi$ |
| $11$ | $\mathcal L_{1/2\otimes0}$ | $y'\bigl(\operatorname{tr}\Xi\bigr)\bar\xi\xi+\text{h.c.}$ | $y'$ | $\bar\xi\xi\Xi$ |

Rows $1$, $2$ and $3$ have coefficient $1$. Rows $4$ to $11$ have their constant as coefficient. That single fact
decides the whole surgery, and §3.1 states it as a lemma.

Three numbers describe the object, and each counts a different thing:

| count | value | arithmetic |
|---|---|---|
| rows | $11$ | $1+1+1+2+4+2$ |
| interaction types | $7$ | $2+1+2+1+1$ |
| constants in the eleven rows | $10$ | $1+2+4+3$ |

The seven types come from the rows as $2+1+2+1+1$: row $1$ carries two, row $2$ one, row $3$ two, rows $6$ to $9$
one between them, rows $10$ and $11$ one between them. Eleven rows give seven types because two groups of rows share
a shape.

The ten constants come as $1+2+4+3$: one coupling, two masses, four quartics, three Yukawa numbers. The ten is not
the model's fifteen. The five that close the fifteen are the doubling's, they belong to the broken phase, and this
note never adds them.

Two ledgers stand beside the rows and are never merged with them. Nineteen candidate structures, eighteen admissible,
seventeen canonical, eleven written. And two rows the group does not act on: the fixing, with the parameter $\zeta$,
and the ghosts, which share it. $\theta_{4}$ multiplies no row, because the fourth condition removed the structure
before the count began.

## 2. The Full Expression

### 2.1 The eleven-row writing

$$
\begin{aligned}
\mathcal L={}&
\underbrace{-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}}_{1}
\underbrace{{}+\sum_{f=1}^{8}\bar\xi_{f}\bigl(-i{\textstyle\sum_{\imath}}\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}\bigr)\xi_{f}}_{2}
\underbrace{{}+\operatorname{tr}\bigl(D_{\imath}\Xi\bigr)^{\dagger}\bigl(D_{\imath}\Xi\bigr)}_{3}\\
&{}\underbrace{{}-\mu_{\Xi}\operatorname{tr}\Xi^{2}}_{4}
\underbrace{{}-\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)^{2}}_{5}
\underbrace{{}-\lambda_{1}\operatorname{tr}\Xi^{4}}_{6}
\underbrace{{}-\lambda_{2}\bigl(\operatorname{tr}\Xi^{2}\bigr)^{2}}_{7}
\underbrace{{}-\lambda_{3}\bigl(\operatorname{tr}\Xi\bigr)^{2}\operatorname{tr}\Xi^{2}}_{8}
\underbrace{{}-\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{4}}_{9}\\
&{}\underbrace{{}+\sum_{\alpha,\beta}y_{\alpha\beta}\,\bar\xi_{\alpha}\Xi_{0}\,\xi_{\beta}+\text{h.c.}}_{10}
\underbrace{{}+y'_{\alpha\beta}\bigl(\operatorname{tr}\Xi\bigr)\bar\xi_{\alpha}\xi_{\beta}+\text{h.c.}}_{11},
\end{aligned}
$$

with $\Xi_{0}=\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb 1$ and the two covariant derivatives

$$
D_{\imath}\xi_{f}=\partial_{\imath}\xi_{f}-ig_{4}\sum_{a}A_{a,\imath}t_{a}\xi_{f},
\qquad
D_{\imath}\Xi=\partial_{\imath}\Xi-ig_{4}\sum_{a}A_{a,\imath}[t_{a},\Xi].
$$

The weight $\varepsilon_{\imath}$ and the sum over the four directions are written where the action article writes
them; the census's display is compact and drops them. The two are the same object, and no case below depends on which
of the two is printed.

### 2.2 The five-block writing

$$
\begin{aligned}
\mathcal L_{1}&=-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath} &&\text{(row 1)},\\
\mathcal L_{1/2}&=\sum_{f=1}^{8}\bar\xi_{f}\bigl(-i{\textstyle\sum_{\imath}}\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}\bigr)\xi_{f} &&\text{(row 2)},\\
\mathcal L_{0}&=\operatorname{tr}\bigl(D_{\imath}\Xi\bigr)^{\dagger}\bigl(D_{\imath}\Xi\bigr)-V(\Xi) &&\text{(rows 3 to 9)},\\
\mathcal L_{1/2\otimes0}&=y\,\bar\xi\Xi_{0}\xi+y'\bigl(\operatorname{tr}\Xi\bigr)\bar\xi\xi+\text{h.c.} &&\text{(rows 10, 11)},\\
\mathcal L_{1,\mathrm{top}}&=\theta_{4}\,\frac{g_{4}^{2}}{16\pi^{2}}\sum_{\imath,\jmath,\kappa,\lambda}\varepsilon_{\imath}\varepsilon_{\jmath}\varepsilon_{\kappa}\varepsilon_{\lambda}\varepsilon_{\imath\jmath\kappa\lambda}\operatorname{tr}F_{\imath\jmath}F_{\kappa\lambda} &&\text{(no row)}.
\end{aligned}
$$

Here $V$ is the sum of rows $4$ to $9$. The blocks are the spin decomposition and the rows are the census's
numbering. The two are not rival objects: a block is one, two or seven rows, and no case below is stated in blocks
alone.

### 2.3 What the expression does not contain

Four kinds of absence, and a case must not be confused with any of them.

**Six declared zeros.** Rows $12$ to $17$: the bare fermion mass, the linear term, the three cubics and the fifth
quartic. They are admissible and carry zero coefficients. A case cannot revive one, because reviving one is a longer
ledger and not a value.

**The forbidden vector mass.** Forbidden, not declined: $m^{2}\operatorname{tr}\sum_{\imath}\varepsilon_{\imath}A_{\imath}A_{\imath}$
is not invariant under the local transformation. No coefficient would make it a row.

**No tower.** No $F^{3}$, no Pauli term, no four-fermion term. The cut is at dimension four.

**One second scalar kinetic term.** $(\partial_{\imath}\operatorname{tr}\Xi)^{2}$ is admissible and removed by a
normalisation. It is a point in a one-parameter space of bases, not a case.

### 2.4 What each row supplies

The rows are the surgical unit, and each one is one of two things: a kinetic term whose interior carries the
interaction, or a monomial whose coefficient is the parameter.

| rows | kind | what a case may do to it | what a case may not do |
|---|---|---|---|
| $1$ | kinetic, interior carries $AAA$, $AAAA$ | empty the interior by $g_{4}=0$; delete the row | add a mass to the connection |
| $2$ | kinetic, interior carries $\bar\xi A\xi$ | empty the interior; delete the row; delete rows $10$, $11$ with it | give a fermion a bare mass |
| $3$ | kinetic, interior carries $A\Xi\Xi$, $AA\Xi\Xi$ | empty the interior; delete the row | constrain $\operatorname{tr}\Xi=0$ |
| $4$, $5$ | monomial | set the coefficient to zero, which deletes the row | give the connection a mass |
| $6$–$9$ | monomial | set one or all coefficients to zero | add a fifth quartic |
| $10$, $11$ | monomial | set one or both to zero | add a generation index |

Rows $4$ to $9$ are one block and four independent coefficients. A case may delete one quartic and keep three. Nothing
ties them, and the boundedness cone $\lambda_{1}+\lambda_{2}\ge0$, $\lambda_{1}+4\lambda_{2}\ge0$ is a condition on
the region and not on the count.

Rows $10$ and $11$ carry three physical numbers between them: $\lvert y\rvert$, $\lvert y'\rvert$ and $\arg(y'/y)$,
after the one axial rotation. A case that keeps both rows keeps three numbers. A case that keeps one keeps one, because
the relative phase needs a second structure to be relative to.

## 3. The Row Surgery

### 3.1 Two kinds of coefficient, and the lemma they give

**Lemma.** Zeroing $g_{4}$ deletes no row. Zeroing any other coefficient deletes exactly the rows it owns.

*Proof.* Read the display of §2.1. Rows $1$, $2$ and $3$ have coefficient $1$ and carry $g_{4}$ inside the curvature
and inside the two covariant derivatives; setting $g_{4}=0$ empties their interiors and leaves the three rows in the
expression. Rows $4$ to $11$ have their constant as the coefficient of the whole row; setting that constant to zero
removes the row, because a row with coefficient zero is not a row.

**Corollary 1.** The row count falls only by deleting rows. It never falls by zeroing $g_{4}$.

**Corollary 2.** The type count falls in two ways: by deleting a row, or by zeroing $g_{4}$, which kills the five
types the covariant derivative feeds and leaves the two it does not.

Corollary 2 is the whole content of the force-free case, and it is the reason that case is not a deletion.

### 3.2 The operations

| operation | effect | example |
|---|---|---|
| keep | the row survives | pure Yang–Mills keeps row $1$ |
| delete a row | the row is absent | no Yukawa deletes rows $10$, $11$ |
| delete a block | every row of the block is absent | no fermions deletes rows $2$, $10$, $11$ |
| zero an owned coefficient | the rows it owns are deleted | $\lambda_{1}=0$ deletes row $6$ |
| specialise the coupling | three interiors empty, no row deleted | $g_{4}=0$ |
| keep a coefficient free | the row survives with a free parameter | every case that keeps rows $4$ to $9$ |
| set a parameter with no row | nothing changes in the expression | $\theta_{4}=0$ |

Seven operations and not more. A case is a sequence of them, and every case in §5 is a short sequence.

### 3.3 Three refusals, and they are the difference from the Standard Model's note

The Standard Model's reduction has a field list to restrict: one generation, two generations, leptons only. This
reduction has none, and the reason is structural.

**No field restriction.** The quartet index is the gauge index. A subset of $\mathbf4$ is not a representation of
$\mathrm{SU}(4)$, and a subset of $\mathbf4\oplus\bar{\mathbf4}$ breaks the pairing that cancels the cubic anomaly. So
there is no "one-generation" case and no "electron-only" case above $M_{\mathrm{VR}}$. There is one fermion multiplet
or none.

**No basis change.** Below $M_{\mathrm{VR}}$ the note on the Standard Model has a mass basis and a gauge basis, and a
case may choose. Above $M_{\mathrm{VR}}$ there is no condensate, hence no mass basis; there is one basis, and the
15-generator frame is fixed by the normalisation $\operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab}$.

**No row creation.** A case may not add a Proca mass, a bare fermion mass, a cubic or a fifth quartic. Each of those
is a longer ledger and belongs to the boundary article's list, not to this note's tree.

## 4. The Case Tree

Each branch is one move and each leaf is one named case. Nineteen cases and two parameter-only entries, and the name
given here is the name used in the subsection and in the master table.

```
Complete primordial density  (eleven rows, seven types, ten constants)
│
├─ coupling branch: g4 = 0
│  ├─ The force-free case ................ all eleven rows kept, interiors empty .... 11 rows, 2 types, 9 constants
│  ├─ The global matter case ............. row 1 deleted ......................... 10 rows, 2 types, 9 constants
│  ├─ The scalar-matrix model ............ rows 1, 2, 10, 11 deleted .............. 7 rows, 1 type, 6 constants
│  ├─ The free Maxwell case .............. rows 2 to 11 deleted ................... 1 row, 0 types, 0 constants
│  ├─ The free Weyl case ................. rows 1, 3 to 11 deleted ................ 1 row, 0 types, 0 constants
│  └─ The free Klein–Gordon case ......... rows 1, 2, 5 to 11 deleted ............. 2 rows, 0 types, 1 constant
│
├─ Yukawa branch
│  ├─ The no-Yukawa case ................. rows 10, 11 deleted .................... 9 rows, 6 types, 7 constants
│  ├─ The traceless-Yukawa case .......... y' = 0 ................................. 10 rows, 7 types, 8 constants
│  └─ The trace-Yukawa case .............. y = 0 .................................. 10 rows, 7 types, 8 constants
│
├─ scalar branch
│  ├─ The massless-scalar case ........... μΞ = μs = 0 ............................ 9 rows, 7 types, 8 constants
│  ├─ The degenerate-scalar case ......... μs = 0 ................................. 10 rows, 7 types, 9 constants
│  ├─ The massless-traceless case ........ μΞ = 0 .................................. 10 rows, 7 types, 9 constants
│  ├─ The no-self-coupling case .......... λ1 to λ4 = 0 ........................... 7 rows, 6 types, 6 constants
│  └─ The no-potential case .............. rows 4 to 9 deleted .................... 5 rows, 6 types, 4 constants
│
├─ block branch
│  ├─ The no-fermion case ................ rows 2, 10, 11 deleted ................. 8 rows, 5 types, 7 constants
│  ├─ The pure Yang–Mills case ........... rows 2 to 11 deleted ................... 1 row, 2 types, 1 constant
│  └─ The no-scalar case ................. rows 3 to 11 deleted ................... 2 rows, 3 types, 1 constant
│
├─ free branch
│  ├─ The free massive case .............. g4 = 0, λ = 0, y = y' = 0 .............. 4 rows, 0 types, 2 constants
│  └─ The free massless case ............. g4 = 0, μ = λ = 0, y = y' = 0 .......... 2 rows, 0 types, 0 constants
│
└─ parameter branch: no case of the density
   ├─ The zero-angle entry ............... θ4 = 0 ................................. no row changes
   └─ The fixing-parameter entry ......... ζ arbitrary ............................ no row changes
```

Two branches carry most of the content. The coupling branch changes the algebra, and the block branch changes the
content. Nothing in the tree does both.

## 5. The Particular Cases

Nineteen cases and two parameter-only entries. Each is named in bold in its first line, and that name is the one the
tree and the master table use. The three counts are rows kept, interaction types surviving, and free constants of the
kept rows.

### A. The coupling branch: $g_{4}=0$

#### The force-free case

**The force-free case.** Kept: all eleven rows.
Deleted: nothing.
Changed: the curvature becomes $\mathrm{d}A$; both covariant derivatives become ordinary derivatives; the local
symmetry becomes local $[\mathrm{U}(1)]^{15}$ on the connections and nothing on the matter, while global
$\mathrm{SU}(4)$ survives.

$$
\mathcal L_{g_{4}=0}
=15\,\mathcal L_{\mathrm{conn}}+8\,\mathcal L_{\xi}+\mathcal L_{\Xi}+\mathcal L_{Y}+15\,\mathcal L_{\mathrm{gf}}.
$$

The multiplicity on the first term is the number of connections; the multiplicity on the second is the number of Weyl
fields, eight, carrying sixteen states. The force-free article writes the second multiplicity as $16$, counting states
rather than row-2 summands; the two descriptions differ by the helicity doubling and by nothing else.

Three auxiliary entries behave differently and none of them is a row. The fixing stays, because fifteen connections
still need one; the ghosts drop out, because with the structure constants gone their determinant stops depending on
the fields; and the topological density is absent, because this note writes it with the prefactor $g_{4}^{2}/16\pi^{2}$
of the density article, which vanishes at $g_{4}=0$. The force-free article writes the same term without that
prefactor, which is a rescaling of $\theta_{4}$; the two writings differ in the convention and not in the count, since
no row is involved either way.

Rows $11$, types $2$, constants $9$: $\mu_{\Xi}$, $\mu_{s}$, the four quartics and the three Yukawa numbers. Only the
quartic and the Yukawa survive, because only they were never fed by the covariant derivative.

#### The global matter case

**The global matter case.** Kept: rows $2$ to $11$.
Deleted: row $1$.
Changed: nothing else. The connection is gone and $g_{4}$ is zero, so the matter sector is a global-$\mathrm{SU}(4)$
theory with a matrix scalar, eight Weyl fields and the two Yukawa rows.

$$
\mathcal L=8\,\mathcal L_{\xi}+\mathcal L_{\Xi}+\mathcal L_{Y}.
$$

Rows $10$, types $2$, constants $9$. This is the case that isolates the scalar matrix and the Yukawa block from the
gauge sector, and it is a complete theory on its own: a global $\mathrm{SU}(4)$ model with a $4\times4$ Hermitian
scalar, four Dirac fermions and one Yukawa matrix.

#### The scalar-matrix model

**The scalar-matrix model.** Kept: rows $3$ to $9$.
Deleted: rows $1$, $2$, $10$, $11$.
Changed: $g_{4}=0$, so row $3$ is a free kinetic term and the scalar potential is the whole dynamics.

$$
\mathcal L=\sum_{\imath}\varepsilon_{\imath}\operatorname{tr}\bigl(\partial_{\imath}\Xi\bigr)^{\dagger}\bigl(\partial_{\imath}\Xi\bigr)
-\mu_{\Xi}\operatorname{tr}\Xi^{2}-\mu_{s}\bigl(\operatorname{tr}\Xi\bigr)^{2}
-\lambda_{1}\operatorname{tr}\Xi^{4}-\lambda_{2}\bigl(\operatorname{tr}\Xi^{2}\bigr)^{2}
-\lambda_{3}\bigl(\operatorname{tr}\Xi\bigr)^{2}\operatorname{tr}\Xi^{2}-\lambda_{4}\bigl(\operatorname{tr}\Xi\bigr)^{4}.
$$

Rows $7$, types $1$, constants $6$. The masses are the phase's: fifteen at $\mu_{\Xi}$ and the trace at
$\mu_{\Xi}+4\mu_{s}$.

#### The three free prototypes

Three cases delete all but one row, and each is a multiplicity of one free field. They are the smallest cases in the
tree and the only ones with no interaction at all.

**The free Maxwell case.** Keeps row $1$ and deletes rows $2$ to $11$. Fifteen abelian connections, no constant, no
mass, no interaction type. It is the $g_{4}=0$ component of the connection, written as its own theory.

**The free Weyl case.** Keeps row $2$ and deletes rows $1$ and $3$ to $11$. Eight Weyl fields carrying sixteen
states, no constant, no mass, no interaction type. This is the matter content with the connection removed and the
Yukawa rows switched off.

**The free Klein–Gordon case.** Keeps rows $3$ and $4$ and deletes the rest. Sixteen real scalars at the one mass
$\mu_{\Xi}$, one constant, no interaction type. Setting $\mu_{s}=0$ with row $5$ deleted is exactly the degenerate
case's mass; keeping row $5$ as well would add the trace mass and is not this prototype.

No one of the three is a case of the gauge group. Each is a case of the content, and each is a limit of the
force-free case rather than a truncation of the gauge theory.

### B. The Yukawa branch

#### The no-Yukawa case

**The no-Yukawa case.** Kept: rows $1$ to $9$.
Deleted: rows $10$, $11$.
Changed: nothing else. The fermions are massless at every value of every remaining constant, and no mass is reachable
from the ledger.

$$
\mathcal L=\mathcal L_{1}+\mathcal L_{1/2}+\mathcal L_{0}+\mathcal L_{1,\mathrm{top}}.
$$

Rows $9$, types $6$, constants $7$. The two fermion blocks are row $2$ and nothing else: the vertex survives and the
mass does not exist. This is the case in which the sixteen states are exactly massless, and the corpus's claim that
the condensate is the only source of fermion mass is at its sharpest.

#### The traceless-Yukawa case

**The traceless-Yukawa case.** Kept: all rows except $11$. Set $y'=0$.

Rows $10$, types $7$, constants $8$. Write the condensate as $\Xi=t\,\mathbb 1+vD$ with $\operatorname{tr}D=0$. The
traceless part is $\Xi_{0}=vD$ at every $t$, so the mass matrix is $yvD$ and carries no trace at all:
$m_{\ell}=-3yv$ and $m_{q}=+yv$. The ratio is exactly $-3$ at every value of the trace and every value of $y$, so this
is the case in which the mass relation stops being a relation and becomes a constant.

#### The trace-Yukawa case

**The trace-Yukawa case.** Kept: all rows except $10$. Set $y=0$.

Rows $10$, types $7$, constants $8$. The mass matrix is $y'\operatorname{tr}\Xi$ times the identity in the quartet
index, so all four lines are degenerate and there is no ratio to speak of. The case has a mass and no flavour, and it
is the sharpest illustration that the ratio comes from the traceless structure and from the diagonal $(-3,1,1,1)$.

### C. The scalar branch

Each of the five sub-cases below is one substitution in rows $4$ to $9$, and each is exact.

#### The massless-scalar case

**The massless-scalar case.** $\mu_{\Xi}=\mu_{s}=0$: rows $4$, $5$ deleted.

Rows $9$, types $7$, constants $8$. Sixteen massless scalars with all four quartics present. The two masses are the
only dimensionful coefficients in the whole density, so this case is exactly the classically scale-invariant point:
every constant left — $g_{4}$, the four quartics and the three Yukawa numbers — is dimensionless. The dilatation is
not a symmetry of the group, and the group does not supply it; the case supplies it by deleting two rows. The minimum
is still $\Xi=0$, because the quartics are positive on the cone, but its curvature is zero in all sixteen directions.

#### The degenerate-scalar case

**The degenerate-scalar case.** $\mu_{s}=0$: row $5$ deleted.

Rows $10$, types $7$, constants $9$. All sixteen scalars sit at $\mu_{\Xi}$, and the accidental $\mathrm{O}(16)$ of
the quadratic form is exact. This is the case the corpus's "the scalar is a sixteen" reading describes, and it is one
value away from the complete density: the trace mass $\mu_{\Xi}+4\mu_{s}$ is the only thing the trace term buys.

#### The massless-traceless case

**The massless-traceless case.** $\mu_{\Xi}=0$: row $4$ deleted.

Rows $10$, types $7$, constants $9$. The fifteen traceless directions have no quadratic term and are stabilised by the
quartics alone; the trace sits at $4\mu_{s}$. The case is a minimum only inside the boundedness cone, and outside it
the flat directions run away. Fifteen massless scalars and one massive one is the sharpest available picture of the
$\mathbf{15}\oplus\mathbf{1}$ split, because the split is then a mass split and nothing else.

#### The no-self-coupling case

**The no-self-coupling case.** $\lambda_{1}=\dots=\lambda_{4}=0$: rows $6$ to $9$ deleted.

Rows $7$, types $6$, constants $6$. Two masses, one coupling and three Yukawa numbers. The scalar is a massive free
matrix coupled to the fermions through the two Yukawa rows, so the scalar integral is Gaussian and the fermion
determinant is the whole of the dynamics.

#### The no-potential case

**The no-potential case.** $\mu_{\Xi}=\mu_{s}=\lambda_{1}=\dots=\lambda_{4}=0$: rows $4$ to $9$ deleted.

Rows $5$, types $6$, constants $4$. The scalar is a free matrix and the whole scalar dynamics is the two Yukawa rows.
The density carries no dimensionful parameter, and it carries no scalar self-coupling either, so the scalar integral
is exactly Gaussian and the fermion determinant is the whole of the interaction. This is the smaller of the two
scale-invariant points; the other is the massless-scalar case above, which keeps the quartics.

### D. The block branch

#### The no-fermion case

**The no-fermion case.** Kept: rows $1$, $3$ to $9$.
Deleted: rows $2$, $10$, $11$.

$$
\mathcal L=\mathcal L_{1}+\mathcal L_{0}.
$$

Rows $8$, types $5$, constants $7$. A $\mathrm{SU}(4)$ Yang–Mills theory with a scalar in $\mathbf{15}\oplus\mathbf{1}$.
The scalar mass is unprotected here as in every case — no symmetry forbids $\mu_{\Xi}$ — and deleting the fermions
removes the sector that would generate the mass radiatively. This is the case in which the phase's hierarchy problem
stands alone.

#### The no-scalar case

**The no-scalar case.** Kept: rows $1$, $2$.
Deleted: rows $3$ to $11$.

$$
\mathcal L=\mathcal L_{1}+\mathcal L_{1/2}.
$$

Rows $2$, types $3$, constants $1$. A $\mathrm{SU}(4)$ gauge theory with four Dirac fermions in the fundamental and
one coupling. This is the case with the largest overlap with the lattice literature, and the only one in the tree whose
content is a familiar gauge theory.

#### The pure Yang–Mills case

**The pure Yang–Mills case.** Kept: row $1$.
Deleted: rows $2$ to $11$.

$$
\mathcal L=-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}.
$$

Row $1$, types $2$, constants $1$. The eighty nonzero brackets of the hundred and five pairs are the whole dynamics, and
the topological density is the only term the case could add. It cannot: $\theta_{4}$ is removable above
$M_{\mathrm{VR}}$.

### E. The free branch

The free layer is $g_{4}=0$ together with the deletion of every interaction row that remains.

#### The free massive case

**The free massive case.** $g_{4}=0$, $\lambda=0$, $y=y'=0$: rows $2$, $3$, $4$, $5$ kept.

Rows $4$, types $0$, constants $2$. Eight Weyl fields at $m=0$ and sixteen scalars at the two phase masses. Every
vertex is momentum-independent, and the theory is a sum of free propagators.

#### The free massless case

**The free massless case.** $g_{4}=0$, $\mu=\lambda=0$, $y=y'=0$: rows $2$, $3$ kept.

Rows $2$, types $0$, constants $0$. Sixty-two real degrees of freedom and no parameter. This is the phase's
zero-parameter point, and it is the only case with no constant at all.

### F. The parameter branch

#### The zero-angle entry ($\theta_{4}=0$)

**The zero-angle entry.** No row changes. The angle multiplies a total derivative, so no coefficient in the eleven rows moves and no type is
lost. The case is a parameter of the Lagrangian and not of the $S$-matrix, and above $M_{\mathrm{VR}}$ it is a
parameter of neither: every fermion is massless, so the axial rotation removes the angle outright. $\theta_{4}=0$ is
therefore not a case that selects a theory. It is a redundancy written in the language of a parameter.

#### The fixing-parameter entry ($\zeta$)

**The fixing-parameter entry.** No row changes and no observable depends on it. $\zeta$ is a case in the sense that it may be given any value, and it
is not a case in the sense that the value selects nothing.

The two entries are why a coefficient is not always a row-owner. A coefficient may own a row, sit inside a row, or own
nothing: $\zeta$ owns a row the group does not act on, and $\theta_{4}$ owns nothing at all.

## 6. What a Case May Not Do

Five refusals, and each one is a move a reader is likely to attempt.

**It may not add a row.** The Proca mass, the bare fermion mass, the three cubics and the fifth quartic are rows $12$
to $17$ with zero coefficients, and a case that wants one wants a longer ledger. The bare mass is the tempting repair
and it costs two parameters and the model's one quantitative statement.

**It may not restrict the field list.** The quartet index is the gauge index. Half a quartet is not a representation,
and half a $\mathbf4\oplus\bar{\mathbf4}$ fails the anomaly pairing. There is no one-generation case.

**It may not constrain the scalar.** $\operatorname{tr}\Xi=0$ is a property of the declared vacuum below
$M_{\mathrm{VR}}$, not a condition on the field. A case may set $\mu_{s}=0$, and the trace is then massless; it may not
delete the trace.

**It may not choose a mass basis.** There is no condensate above $M_{\mathrm{VR}}$, so there is one basis and no case
changes it.

**It may not cross $M_{\mathrm{VR}}$.** Every case that would produce a Proca mass, a nine-and-six split of the
fifteen, a $32v^{2}$ or a $D$-shaped vacuum needs the condensate. Those are the restructuring's cases, and the tree
above stops at the boundary.

Three further moves are cases in form and not in content. Deleting row $1$ alone leaves the connection with no
propagator while row $3$ still carries $g_{4}$; that is a constrained system and not a local theory, and the honest
move for it is $g_{4}=0$. Setting $\lambda_{1}<0$ leaves the symmetric point as a saddle; it is the branch the
restructuring reads and not a case of this phase. Adding the rows that evenness removed, rows $13$ to $16$, or the
fifth quartic, row $17$, is a longer ledger.

## 7. Master Table

The block columns give the surviving content and the last three columns give the counts.

| case | $\mathcal L_{1}$ | $\mathcal L_{1/2}$ | $\mathcal L_{0}$ | $\mathcal L_{1/2\otimes0}$ | $\mathcal L_{1,\mathrm{top}}$ | rows | types | const. |
|---|---|---|---|---|---|---|---|---|
| The complete density | row $1$ | row $2$ | rows $3$–$9$ | rows $10$, $11$ | $\theta_{4}$ | $11$ | $7$ | $10$ |
| The force-free case | $15\times$ free | $8$ free | full, $g_{4}=0$ | rows $10$, $11$ | none | $11$ | $2$ | $9$ |
| The global matter case | — | $8$ free | full, $g_{4}=0$ | rows $10$, $11$ | none | $10$ | $2$ | $9$ |
| The scalar-matrix model | — | — | full, $g_{4}=0$ | — | none | $7$ | $1$ | $6$ |
| The no-Yukawa case | row $1$ | row $2$ | rows $3$–$9$ | — | $\theta_{4}$ | $9$ | $6$ | $7$ |
| The traceless-Yukawa case | row $1$ | row $2$ | rows $3$–$9$ | row $10$ | $\theta_{4}$ | $10$ | $7$ | $8$ |
| The trace-Yukawa case | row $1$ | row $2$ | rows $3$–$9$ | row $11$ | $\theta_{4}$ | $10$ | $7$ | $8$ |
| The massless-scalar case | row $1$ | row $2$ | rows $3$, $6$–$9$ | rows $10$, $11$ | $\theta_{4}$ | $9$ | $7$ | $8$ |
| The degenerate-scalar case | row $1$ | row $2$ | rows $3$, $4$, $6$–$9$ | rows $10$, $11$ | $\theta_{4}$ | $10$ | $7$ | $9$ |
| The massless-traceless case | row $1$ | row $2$ | rows $3$, $5$–$9$ | rows $10$, $11$ | $\theta_{4}$ | $10$ | $7$ | $9$ |
| The no-self-coupling case | row $1$ | row $2$ | rows $3$–$5$ | rows $10$, $11$ | $\theta_{4}$ | $7$ | $6$ | $6$ |
| The no-potential case | row $1$ | row $2$ | row $3$ | rows $10$, $11$ | $\theta_{4}$ | $5$ | $6$ | $4$ |
| The no-fermion case | row $1$ | — | rows $3$–$9$ | — | $\theta_{4}$ | $8$ | $5$ | $7$ |
| The no-scalar case | row $1$ | row $2$ | — | — | $\theta_{4}$ | $2$ | $3$ | $1$ |
| The pure Yang–Mills case | row $1$ | — | — | — | $\theta_{4}$ | $1$ | $2$ | $1$ |
| The free Maxwell case | $15\times$ free | — | — | — | none | $1$ | $0$ | $0$ |
| The free Weyl case | — | $8$ free | — | — | none | $1$ | $0$ | $0$ |
| The free Klein–Gordon case | — | — | rows $3$, $4$ | — | none | $2$ | $0$ | $1$ |
| The free massive case | — | $8$ free | rows $3$, $4$, $5$ | — | none | $4$ | $0$ | $2$ |
| The free massless case | — | $8$ free | row $3$ | — | none | $2$ | $0$ | $0$ |

The scalar masses, which the table above does not carry:

| case | scalar spectrum |
|---|---|
| rows $4$, $5$ kept | $15$ at $\mu_{\Xi}$, $1$ at $\mu_{\Xi}+4\mu_{s}$ |
| row $4$ only | $16$ at $\mu_{\Xi}$ |
| row $5$ only | $15$ at $0$, $1$ at $4\mu_{s}$ |
| neither | $16$ at $0$ |
| either, with $g_{4}=0$ | unchanged: $g_{4}$ is not a mass |

The vector masses are zero in every row of the table, and the reason is invariance and not a value. The zero-angle
entry and the fixing-parameter entry do not appear: neither changes a row, a type or a constant.

## Summary

The complete primordial density is one object with eleven numbered rows, seven interaction types and ten constants,
plus two gauge rows and one angle. A particular case is a truncation of it: a named set of rows and a named set of
coefficients. The surgical unit is the row.

The surgery has one lemma. Rows $1$ to $3$ have coefficient $1$ and carry $g_{4}$ inside; rows $4$ to $11$ have their
constant as coefficient. So $g_{4}=0$ deletes no row and kills five types, while every other coefficient deletes the
rows it owns. That single fact separates the force-free case from every other case in the tree, and it is why that
case is the only one that changes the algebra while keeping the content.

The tree has five branches. The coupling branch changes what the fields do; the Yukawa, scalar, block and free
branches change which fields are there. The four largest cases are the force-free case, the no-Yukawa case, the
no-fermion case and the no-scalar case. The four smallest are the free Maxwell case, the free Weyl case, the free
Klein–Gordon case and the free massless case, and the last of them carries no constant at all.

Three freedoms the Standard Model's reduction has are absent here. There is no field list to restrict, because the
quartet index is the gauge index. There is no mass basis to choose, because there is no condensate. There is no row to
add, because the six zeros and the forbidden vector mass are a longer ledger.

## Summary of Notation

| symbol | meaning |
|---|---|
| row | one of the eleven numbered structures with a nonzero coefficient |
| type | a distinct interaction shape; seven in all |
| constant | a coefficient of the eleven rows; ten in all |
| $g_{4}$ | the one coupling; inside rows $1$, $2$, $3$; owns no row |
| $\mu_{\Xi}$, $\mu_{s}$ | coefficients of rows $4$, $5$; masses squared |
| $\lambda_{1}$–$\lambda_{4}$ | coefficients of rows $6$–$9$ |
| $y$, $y'$ | coefficients of rows $10$, $11$; three physical numbers |
| $\zeta$ | coefficient of the fixing row; no observable depends on it |
| $\theta_{4}$ | the vacuum angle; no row, and removable above $M_{\mathrm{VR}}$ |
| $\Xi_{0}$ | $\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb 1$, the traceless part |
| force-free | the case $g_{4}=0$: eleven rows, two types, nine constants |

## Further Reading

- [The Particular Cases Above $M_{\mathrm{VR}}$: One Constant Inside a Row, Fourteen Rows, and the Difference From a Regime](../articles_physics/the-particular-cases-above-m-c-one-constant-inside-a-row-fourteen-rows-and-the-difference-from-a-regime.html). The published prose version of §3 and §5.
- [The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$](../articles_physics/the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html). The expression this note reduces.
- [The Census Above $M_{\mathrm{VR}}$](../articles_physics/the-census-above-m-c-nineteen-structures-eighteen-admissible-eleven-written.html). The row numbering and the four rungs.
- [The Coefficients Above $M_{\mathrm{VR}}$](../articles_physics/the-coefficients-above-m-c-fifteen-constants-one-gauge-parameter-and-one-angle-without-a-row.html). The ten, and the two outside the eleven.
- [The Boundary of the List Above $M_{\mathrm{VR}}$](../articles_physics/the-boundary-of-the-list-above-m-c-the-bare-mass-the-cubics-and-theta-four.html). The six zeros and the one forbidden structure.
- [The Particular Case With No Force](../articles_physics/the-particular-case-with-no-force-above-vr-fifteen-constants-to-fourteen-and-no-proca-equation.html). The one branch that changes the algebra.
- [The Primordial Potential](../articles_physics/the-primordial-potential-one-symmetric-minimum-above-m-c.html). The symmetric minimum and the branch that leaves it.
- [The Two Masses Above $M_{\mathrm{VR}}$](../articles_physics/the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third.html). Rows $4$ and $5$, and the $4\mu_{s}$.
- [The Yukawa Block Above $M_{\mathrm{VR}}$](../articles_physics/the-yukawa-block-above-m-c-two-matrices-eight-numbers-and-no-phase.html). Rows $10$ and $11$, and the three numbers.
- [Reducing the Complete Standard Model Density to Its Cases](tree-of-cases-from-standard-model.html). The same reduction below $M_{\mathrm{VR}}$, where the field list is a freedom.
- [The Approximations of the Primordial Phase](approximations-of-the-primordial-phase.html). The other axis: five corners in external parameters, and the two numbers that exist — one error bar, one bound.
