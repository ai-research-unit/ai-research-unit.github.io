# __The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$ (simplified)__

----> <a href="../articles_physics/the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**The assembly.** Above $M_{\mathrm{VR}}$ there is one force. The group is $\mathrm{SU}(4)$, and every term is built from its one connection $A_{a,\imath}$, its curvature $F_{\imath\jmath}$, its one coupling $g_4$, and the representations the group admits.

**The result.** The complete density is five physical blocks plus the two gauge rows:

$$
\mathcal L=\mathcal L_1+\mathcal L_{1/2}+\mathcal L_0+\mathcal L_{1/2\otimes0}+\mathcal L_{1,\mathrm{top}}+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}}.
$$

The five physical blocks are the gauge kinetic term, the fermion kinetic term, the scalar kinetic and potential term, the Yukawa term, and the topological term. The gauge-fixing and ghost rows are not a sixth physical block; an unbroken phase has no vacuum to supply a gauge, so a usable expression carries them.

**The counts.** Eleven rows carry a nonzero coefficient: row 1 is $\mathcal L_1$, row 2 is $\mathcal L_{1/2}$, rows 3–9 are $\mathcal L_0$, rows 10–11 are $\mathcal L_{1/2\otimes0}$, and $\mathcal L_{1,\mathrm{top}}$ has no row. They give seven interaction types and ten constants: one coupling $g_4$, two scalar masses $\mu_\Xi,\mu_s$, four quartics $\lambda_1,\dots,\lambda_4$, and three physical Yukawa numbers in $y,y'$. The gauge parameter $\zeta$ sits in the fixing row; the angle $\theta_4$ has no row.

**The two ledgers.** Nineteen candidate structures enter the census: eleven written, six declared zero, one removed by canonical normalisation, and one total derivative. The row ledger is also nineteen: the same eleven, the same six zeros, and the two gauge rows. The two extra entries are not the same objects, and the equality is arithmetic.

## The Load-Bearing Ideas

### 1. The assembly from the primordial force

One force, one connection, one coupling. The group is $\mathrm{SU}(4)$, and each block is one way its connection acts.

| carrier | representation | field | block |
|---|---|---|---|
| vector | adjoint, $\mathbf{15}$ | $A_{a,\imath}$ | $\mathcal L_1$ |
| spinor | $\mathbf4\oplus\bar{\mathbf4}$ | eight Weyl fields $\xi_f$ | $\mathcal L_{1/2}$ |
| scalar | $\mathbf{15}\oplus\mathbf1$ | Hermitian $4\times4$ matrix $\Xi$ | $\mathcal L_0$ |
| interaction | $\bar{\mathbf4}\otimes\mathbf4=\mathbf{15}\oplus\mathbf1$ | the two Yukawa contractions | $\mathcal L_{1/2\otimes0}$ |
| topological | the dual curvature square | $F\wedge F$ | $\mathcal L_{1,\mathrm{top}}$ |

The curvature gives $\mathcal L_1$; the covariant derivative on the quartet gives $\mathcal L_{1/2}$; the adjoint action on $\Xi$ gives $\mathcal L_0$; the invariant contraction $\bar\xi\Xi\xi$ gives $\mathcal L_{1/2\otimes0}$; the dual curvature square gives $\mathcal L_{1,\mathrm{top}}$. The fixing and the ghosts are not a sixth physical block.

The covariant derivatives are two, and both carry the one coupling:

$$
D_{\imath}\xi_f=\partial_{\imath}\xi_f-ig_4\sum_aA_{a,\imath}\bigl(t_a\otimes\mathbb{1}_2\bigr)\xi_f,\qquad D_{\imath}\Xi=\partial_{\imath}\Xi-ig_4\sum_aA_{a,\imath}\bigl[t_a,\Xi\bigr],
$$

the commutator on the scalar and the matrix on the fermion being the two ways one connection can act.

### 2. The five-block decomposition

With $V(\Xi)$ the potential of rows $4$–$9$ (the row table is below) and $\Xi_0=\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb{1}$ the traceless part,

$$
\mathcal L=\mathcal L_1+\mathcal L_{1/2}+\mathcal L_0+\mathcal L_{1/2\otimes0}+\mathcal L_{1,\mathrm{top}}+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}},
$$

with

$$
\begin{aligned}
\mathcal L_1&=-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath} &&\text{(row 1)},\\
\mathcal L_{1/2}&=\sum_{f=1}^8\bar\xi_f\bigl(-i{\textstyle\sum_{\imath}}\varepsilon_{\imath}\mathbf{g}_{\imath}D_{\imath}\bigr)\xi_f &&\text{(row 2)},\\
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
| $\mathcal L_0$ | $3$–$9$ | $g_4$, $\mu_{\Xi}$, $\mu_s$, $\lambda_1,\dots,\lambda_4$ |
| $\mathcal L_{1/2\otimes0}$ | $10$, $11$ | $y$, $y'$ |
| $\mathcal L_{1,\mathrm{top}}$ | no row | $\theta_4$ |
| $\mathcal L_{\mathrm{gf}}$, $\mathcal L_{\mathrm{gh}}$ | outside the eleven | $\zeta$ |

These are the Standard Model's five blocks. The difference is the group, the content, and the two gauge rows that an unbroken phase must carry.

### 3. The interactions, type by type

| type | block | row | constant | realisations |
|---|---|---|---|---|
| $AAA$ | $\mathcal L_1$ | $1$ | $g_4$ | $80$ nonzero brackets of $105$ pairs |
| $AAAA$ | $\mathcal L_1$ | $1$ | $g_4^2$ | $120$ symmetric pairs |
| $\bar\xi A\xi$ | $\mathcal L_{1/2}$ | $2$ | $g_4$ | one $\mathbf{g}_{\imath}$, $15$ generators, two blocks |
| $A\Xi\Xi$ | $\mathcal L_0$ | $3$ | $g_4$ | $15$ |
| $AA\Xi\Xi$ | $\mathcal L_0$ | $3$ | $g_4^2$ | $120$ symmetric pairs |
| $\Xi\Xi\Xi\Xi$ | $\mathcal L_0$ | $6$–$9$ | $6$ | four monomials |
| $\bar\xi\xi\Xi$ | $\mathcal L_{1/2\otimes0}$ | $10$, $11$ | $3$ | two structures |

The fifth column counts arrays and not couplings: $80$ is not eighty couplings and $120$ is not a hundred and twenty — the coupling is one number in each row and the arrays are the components the group forces it into. Row $1$ carries both gauge vertices with their ratio fixed, the quartic being the square of the commutator, so it exists because the triple does and a theory with no triple vertex has no quartic one. Row $2$ carries one gamma structure and hence one vertex shape, since at dimension four the bilinear can carry $\mathbf{g}_{\imath}$ and nothing else, the Pauli term being dimension five. Row $3$ produces the two mixed vertices with one and two generator indices, a hundred and twenty and not two hundred and twenty-five because $\operatorname{tr}[A_a,\Xi]^{\dagger}[A_b,\Xi]$ is symmetric in the pair. Rows $6$–$9$ are one shape with four monomials and no vertex separates $\lambda_1$ from $\lambda_2$: the amplitude is $\lambda_1\mathcal{O}_1+\dots+\lambda_4\mathcal{O}_4$ on the four external legs, and four constants stand behind that vertex and not six because rows $4$ and $5$ are quadratic and $\partial^4(\mu_{\Xi}\operatorname{tr}\Xi^2)=0$ identically. Rows $10$ and $11$ are one shape in the Feynman rules and two rows in the ledger, which is why eleven rows give seven types and not eleven.

### 4. The gauge rows and the two ledgers

The two ledgers were stated in the introduction. The candidate side has the eleven written, the six zeros, the normalisation removal and the total derivative; the row side has the eleven written, the six zeros, the two gauge rows. The two extra entries on the candidate side are not the same objects as the two gauge rows, and the equality is arithmetic, not identity. The fixing and the ghosts carry one parameter between them, and it is not physical: $\zeta$ cancels from every observable, and the ghost's interactions belong to $\zeta$'s row and not to the eleven. The broken phase's complete Lagrangian omits both and is right to, being written in unitary gauge, which exists there because the Goldstones are eaten and the physical field basis is available; a phase with no vacuum has no such basis, so an unbroken Lagrangian carries the fixing and its ghosts or it cannot be used — and this is where the two complete expressions differ. $\theta_4$ carries no row: the structure it multiplies is a total derivative, so the fourth condition removed it before the row count began, and the angle survives as a parameter with no piece in the expression. The ledger therefore has three kinds of entry: ten constants in the eleven rows, one gauge parameter $\zeta$ in the fixing, and one angle $\theta_4$ with no row. The ghost shares $\zeta$'s row.

### 5. The closure, in both directions

The ladder's four rungs are four kinds of absence: the third term $(\partial_{\imath}\operatorname{tr}\Xi)^2$ is admitted by the four conditions and removed by canonical normalisation, the fourth is $\theta_4$ removed by the fourth condition, and neither is a zero coefficient — which is why the ladder has four rungs and not two. The audit closes in both directions, every constant that multiplies a row reaching a vertex and every vertex tracing to a row:

$$
\underbrace{1}_{g_4}
+\underbrace{2}_{\imath_{\Xi},\imath_s}
+\underbrace{4}_{\lambda_1,\dots,\lambda_4}
+\underbrace{3}_{y,y'}
=10 .
$$

A count of appearances would count the same constant several times, because one constant can reach several types; the union over the rows gives ten, and ten is the number of constants the eleven rows carry. Two controls: $\theta_4$ reaches no vertex, which is correct and not a failure, its structure being a total derivative with no interaction; and the ghost reaches a vertex that belongs to $\zeta$'s row and not to the eleven, which is also correct, a gauge choice producing its own interactions. What the closure cannot check: it cannot check a value, a sign, or whether a structure nobody wrote exists — it checks presence, row and power, and it says so.

### 6. What is not in it

No term above dimension four: no $F^3$, no Pauli term, no four-fermion term, the cut being the census rule's and the tower above it infinite. No bare fermion mass: it is invariant and admissible and is declared zero, the condensate being the one source of fermion mass the ledger holds — the model's most consequential and most contestable declaration. No vector mass: it is forbidden and not declined, a mass term for a connection in the adjoint of a simple group not being invariant, and the fifteen stay massless until a vacuum picks a direction. And no scale: $\mu_{\Xi}$ is a coefficient and not a vacuum expectation, and $M_{\mathrm{VR}}$ enters the expression nowhere — it is the scale at which the Lagrangian above stops being the right description.

## Five-Sentence Summary

1. Eleven rows, seven types and ten constants, with the gauge fixing, ghosts and $\theta_4$ that complete the expression without belonging to the eleven.
2. The two covariant derivatives are a commutator on the scalar and $t_a\otimes\mathbb{1}_2$ on the fermion, both carrying the one coupling.
3. The seven types are read off the rows, and their realisation counts — eighty brackets, a hundred and twenty pairs, fifteen generators — are arrays and not couplings.
4. The two ledgers are both nineteen but not the same list: eleven written plus six zeros plus one normalisation and the total derivative among the candidates, and eleven written plus six zeros plus the two gauge rows among the rows; the equality is arithmetic.
5. The audit closes both ways with a union of ten, an appearance count that reuses constants, and an expression that contains nothing above dimension four, no bare mass, no vector mass and no scale.

## One-Sentence Version

Eleven rows and seven types built from ten constants, completed by the gauge fixing, ghosts and an angle that carries no row, with the audit closing in both directions to ten.

## What This Simplification Omits

- The introduction's remarks on scope and purpose, the checks, the summary, and the notation table and further reading; the per-vertex articles' derivations are left to their own simplifications.

Kept: the assembly from the one force, the five-block decomposition, the traceless-part definition and the gauge rows; both covariant derivatives; the seven-type table; every realisation count and the arrays-not-couplings warning; both ledgers; the unitary-gauge contrast; the $\theta_4$ no-row statement and the twelve-entry ledger; the four rungs; the union display and the appearance count; both controls; and all four "not in it" items.
