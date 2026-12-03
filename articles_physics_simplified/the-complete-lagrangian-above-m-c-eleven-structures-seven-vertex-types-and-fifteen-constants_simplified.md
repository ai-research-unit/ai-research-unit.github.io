# __The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$ (simplified)__

----> <a href="../articles_physics/the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** "Complete" means complete at dimension four for this content, with the six scalar coefficients as declared and no bare fermion mass — eleven rows with nonzero coefficients, seven interaction types, ten constants, and three items outside the row count; the eleven rows are the Standard Model's five blocks, $\mathcal L_1+\mathcal L_{1/2}+\mathcal L_{1/2\otimes0}+\mathcal L_0+\mathcal L_{1,\mathrm{top}}$, with the gauge fixing and the ghosts outside:

$$
11\ \text{rows},\quad 7\ \text{types},\quad 10=1+2+4+3,\quad 19=11+6+1+1 .
$$

## The Load-Bearing Ideas

### 1. The assembly from the primordial force

One force, one connection, one coupling. The group is $\mathrm{SU}(4)$, and each block is one way its connection acts.

| carrier | representation | field | block |
|---|---|---|---|
| vector | adjoint, $\mathbf{15}$ | $A_{a,\imath}$ | $\mathcal L_1$ |
| spinor | $2\cdot\mathbf4\oplus2\cdot\bar{\mathbf4}$ | eight Weyl fields $\xi_f$ | $\mathcal L_{1/2}$ |
| scalar | $\mathbf{15}\oplus\mathbf1$ | Hermitian $4\times4$ matrix $\Xi$ | $\mathcal L_0$ |
| interaction | $\bar{\mathbf4}\otimes\mathbf4=\mathbf{15}\oplus\mathbf1$ | the two Yukawa contractions | $\mathcal L_{1/2\otimes0}$ |
| topological | the dual curvature square | $F\wedge F$ | $\mathcal L_{1,\mathrm{top}}$ |

The curvature gives $\mathcal L_1$; the covariant derivative on the quartet gives $\mathcal L_{1/2}$; the adjoint action on $\Xi$ gives $\mathcal L_0$; the invariant contraction $\bar\xi\Xi\xi$ gives $\mathcal L_{1/2\otimes0}$; the dual curvature square gives $\mathcal L_{1,\mathrm{top}}$. The fixing and the ghosts are not a sixth physical block.

The covariant derivatives are two, and both carry the one coupling:

$$
D_{\imath}\xi_f=\partial_{\imath}\xi_f-ig_4\sum_aA_{a,\imath}\bigl(t_a\otimes\mathbb{1}_2\bigr)\xi_f,\qquad D_{\imath}\Xi=\partial_{\imath}\Xi-ig_4\sum_aA_{a,\imath}\bigl[t_a,\Xi\bigr],
$$

the commutator on the scalar and the matrix on the fermion being the two ways one connection can act.

### 2. The five-block writing

With $V(\Xi)$ the potential of rows $4$–$9$ (the row table is below) and $\Xi_0=\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb{1}$ the traceless part,

$$
\mathcal L=\mathcal L_1+\mathcal L_{1/2}+\mathcal L_{1/2\otimes0}+\mathcal L_0+\mathcal L_{1,\mathrm{top}}+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}},
$$

with

$$
\begin{aligned}
\mathcal L_1&=-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath} &&\text{(row 1)},\\
\mathcal L_{1/2}&=\sum_{f=1}^8\bar\xi_f\bigl(-i{\textstyle\sum_{\imath}}\varepsilon_{\imath}\gamma_{\imath}D_{\imath}\bigr)\xi_f &&\text{(row 2)},\\
\mathcal L_0&=\operatorname{tr}(D_{\imath}\Xi)^{\dagger}(D_{\imath}\Xi)-V(\Xi) &&\text{(rows 3 to 9)},\\
\mathcal L_{1/2\otimes0}&=\sum_{\alpha,\beta}y_{\alpha\beta}\,\bar\xi_{\alpha}\Xi_0\,\xi_{\beta}+y'_{\alpha\beta}(\operatorname{tr}\Xi)\bar\xi_{\alpha}\xi_{\beta}+\text{h.c.} &&\text{(rows 10, 11)},\\
\mathcal L_{1,\mathrm{top}}&=\theta_4\frac{g_4^2}{16\pi^2}\sum_{\imath,\jmath,\kappa,\lambda}\varepsilon_{\imath}\varepsilon_{\jmath}\varepsilon_{\kappa}\varepsilon_{\lambda}\varepsilon_{\imath\jmath\kappa\lambda}\operatorname{tr}F_{\imath\jmath}F_{\kappa\lambda} &&\text{(no row)},\\
\mathcal L_{\mathrm{gf}}&=-\frac{1}{2\zeta}\sum_a\bigl(\partial_{\imath}A_{a,\imath}\bigr)^2,\\
\mathcal L_{\mathrm{gh}}&=-\sum_a\partial_{\imath}\bar c_aD_{\imath}c_a,
\end{aligned}
$$

and

$$
V(\Xi)=\mu_{\Xi}\operatorname{tr}\Xi^2+\mu_s(\operatorname{tr}\Xi)^2+\lambda_1\operatorname{tr}\Xi^4+\lambda_2(\operatorname{tr}\Xi^2)^2+\lambda_3(\operatorname{tr}\Xi)^2\operatorname{tr}\Xi^2+\lambda_4(\operatorname{tr}\Xi)^4.
$$

The row numbers are the census's, so every later article that cites a row still finds it.

| block | rows | constants |
|---|---|---|
| $\mathcal L_1$ | $1$ | $g_4$ |
| $\mathcal L_{1/2}$ | $2$ | $g_4$ |
| $\mathcal L_{1/2\otimes0}$ | $10$, $11$ | $y$, $y'$ |
| $\mathcal L_0$ | $3$–$9$ | $g_4$, $\mu_{\Xi}$, $\mu_s$, $\lambda_1,\dots,\lambda_4$ |
| $\mathcal L_{1,\mathrm{top}}$ | no row | $\theta_4$ |
| $\mathcal L_{\mathrm{gf}}$, $\mathcal L_{\mathrm{gh}}$ | outside the eleven | $\zeta$ |

These are the Standard Model's five blocks. The difference is the group, the content, and the two gauge rows that an unbroken phase must carry.

### 3. The interactions, type by type

| type | block | row | constant | realisations |
|---|---|---|---|---|
| $AAA$ | $\mathcal L_1$ | $1$ | $g_4$ | $80$ nonzero brackets of $105$ pairs |
| $AAAA$ | $\mathcal L_1$ | $1$ | $g_4^2$ | $120$ symmetric pairs |
| $\bar\xi A\xi$ | $\mathcal L_{1/2}$ | $2$ | $g_4$ | one $\gamma_{\imath}$, $15$ generators, two blocks |
| $A\Xi\Xi$ | $\mathcal L_0$ | $3$ | $g_4$ | $15$ |
| $AA\Xi\Xi$ | $\mathcal L_0$ | $3$ | $g_4^2$ | $120$ symmetric pairs |
| $\Xi\Xi\Xi\Xi$ | $\mathcal L_0$ | $6$–$9$ | $6$ | four monomials |
| $\bar\xi\xi\Xi$ | $\mathcal L_{1/2\otimes0}$ | $10$, $11$ | $8$ | two structures |

The fifth column counts arrays and not couplings: $80$ is not eighty couplings and $120$ is not a hundred and twenty — the coupling is one number in each row and the arrays are the components the group forces it into. Row $1$ carries both gauge vertices with their ratio fixed, the quartic being the square of the commutator, so it exists because the triple does and a theory with no triple vertex has no quartic one. Row $2$ carries one gamma structure and hence one vertex shape, since at dimension four the bilinear can carry $\gamma_{\imath}$ and nothing else, the Pauli term being dimension five. Row $3$ produces the two mixed vertices with one and two generator indices, a hundred and twenty and not two hundred and twenty-five because $\operatorname{tr}[A_a,\Xi]^{\dagger}[A_b,\Xi]$ is symmetric in the pair. Rows $6$–$9$ are one shape with four monomials and no vertex separates $\lambda_1$ from $\lambda_2$: the amplitude is $\lambda_1\mathcal{O}_1+\dots+\lambda_4\mathcal{O}_4$ on the four external legs, and four constants stand behind that vertex and not six because rows $4$ and $5$ are quadratic and $\partial^4(\mu_{\Xi}\operatorname{tr}\Xi^2)=0$ identically. Rows $10$ and $11$ are one shape in the Feynman rules and two rows in the ledger, which is why eleven rows give seven types and not eleven.

### 4. The gauge rows and the two nineteens

$$
\underbrace{11+6+1+1}_{\text{candidates}}=19\qquad\text{against}\qquad \underbrace{11+6+2}_{\text{rows}}=19 .
$$

The left is the census's ladder — eleven written, six declared zero, one removed by canonical normalisation, one removed as a total derivative; the right is the row count — the same eleven, the same six zeros, and the two gauge rows the group does not act on. The normalisation term and the vacuum angle are on one side and the fixing and the ghosts on the other, and each pair cancels, which is why the two nineteens are equal and not the same. The fixing and the ghosts carry one parameter between them, and it is not physical: $\zeta$ cancels from every observable, and the ghost's interactions belong to $\zeta$'s row and not to the eleven. The broken phase's complete Lagrangian omits both and is right to, being written in unitary gauge, which exists there because the Goldstones are eaten and the physical field basis is available; a phase with no vacuum has no such basis, so an unbroken Lagrangian carries the fixing and its ghosts or it cannot be used — and this is where the two complete expressions differ. $\theta_4$ carries no row: the structure it multiplies is a total derivative, so the fourth condition removed it before the row count began, and the angle survives as a parameter with no piece in the expression. The ledger therefore has three kinds of entry — fifteen parameters in the eleven rows, one in the fixing, one in no row at all: seventeen, of which fifteen multiply a row of the expression above.

### 5. The closure, in both directions

The ladder's four rungs are four kinds of absence: the third term $(\partial_{\imath}\operatorname{tr}\Xi)^2$ is admitted by the four conditions and removed by canonical normalisation, the fourth is $\theta_4$ removed by the fourth condition, and neither is a zero coefficient — which is why the ladder has four rungs and not two. The audit closes in both directions, every constant reaching a vertex and every vertex tracing to a row:

$$
\{g_4\}\cup\{\mu_{\Xi},\mu_s\}\cup\{\lambda_1,\dots,\lambda_4\}\cup\{y,y'\}=15 .
$$

A count of appearances would give twenty-one, because one constant can reach several types; the union gives fifteen, and fifteen is the number of constants the theory has. Two controls: $\theta_4$ reaches no vertex, which is correct and not a failure, its structure being a total derivative with no interaction; and the ghost reaches a vertex that belongs to $\zeta$'s row and not to the eleven, which is also correct, a gauge choice producing its own interactions. What the closure cannot check: it cannot check a value, a sign, or whether a structure nobody wrote exists — it checks presence, row and power, and it says so.

### 6. What is not in it

No term above dimension four: no $F^3$, no Pauli term, no four-fermion term, the cut being the census rule's and the tower above it infinite. No bare fermion mass: it is invariant and admissible and is declared zero, the condensate being the one source of fermion mass the ledger holds — the model's most consequential and most contestable declaration. No vector mass: it is forbidden and not declined, a mass term for a connection in the adjoint of a simple group not being invariant, and the fifteen stay massless until a vacuum picks a direction. And no scale: $\mu_{\Xi}$ is a coefficient and not a vacuum expectation, and $M_{\mathrm{VR}}$ enters the expression nowhere — it is the scale at which the Lagrangian above stops being the right description.

## Five-Sentence Summary

1. Eleven rows, seven types and ten constants, with the gauge fixing, ghosts and $\theta_4$ that complete the expression without belonging to the eleven.
2. The two covariant derivatives are a commutator on the scalar and $t_a\otimes\mathbb{1}_2$ on the fermion, both carrying the one coupling.
3. The seven types are read off the rows, and their realisation counts — eighty brackets, a hundred and twenty pairs, fifteen generators — are arrays and not couplings.
4. The gauge rows make two different nineteens equal: eleven plus six plus one plus one for the candidates against eleven plus six plus two for the rows, with the normalisation term and the angle on one side and the fixing and ghosts on the other.
5. The audit closes both ways with a union of fifteen, appearance counts would give twenty-one, and the expression contains nothing above dimension four, no bare mass, no vector mass and no scale.

## One-Sentence Version

Eleven rows and seven types built from ten constants, completed by the gauge fixing, ghosts and an angle that carries no row, with the audit closing in both directions to fifteen.

## What This Simplification Omits

- The introduction's remarks on scope and purpose, the checks, the summary, and the notation table and further reading; the per-vertex articles' derivations are left to their own simplifications.

Kept: the assembly from the one force, the five-block writing, the traceless-part definition and the gauge rows; both covariant derivatives; the seven-type table; every realisation count and the arrays-not-couplings warning; both nineteens; the unitary-gauge contrast; the $\theta_4$ no-row statement and the seventeen-entry ledger; the four rungs; the union display and the twenty-one appearances; both controls; and all four "not in it" items.
