# __The Complete Lagrangian Density of the Primordial Model Above $M_{\mathrm{VR}}$ (simplified)__

----> <a href="../articles_physics/the-complete-lagrangian-above-m-c-eleven-structures-seven-vertex-types-and-fifteen-constants.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** "Complete" means complete at dimension four for this content, with the six scalar coefficients as declared and no bare fermion mass — eleven rows with nonzero coefficients, seven interaction types, fifteen constants, and three items outside the row count:

$$
11\ \text{rows},\quad 7\ \text{types},\quad 15=1+2+4+8,\quad 19=11+6+1+1 .
$$

## The Load-Bearing Ideas

### 1. The assembly

$$
\begin{aligned}
\mathcal{L}={}&
\underbrace{-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}}_{1}
\underbrace{{}+\sum_{f=1}^{16}\bar\xi_f\bigl(-i{\textstyle\sum_{\imath}}\varepsilon_{\imath}\gamma_{\imath}D_{\imath}\bigr)\xi_f}_{2}
\underbrace{{}+\operatorname{tr}\bigl(D_{\imath}\Xi\bigr)^{\dagger}\bigl(D_{\imath}\Xi\bigr)}_{3}\\[3pt]
&{}\underbrace{{}-\mu_{\Xi}\operatorname{tr}\Xi^2}_{4}
\underbrace{{}-\mu_s\bigl(\operatorname{tr}\Xi\bigr)^2}_{5}
\underbrace{{}-\lambda_1\operatorname{tr}\Xi^4}_{6}
\underbrace{{}-\lambda_2\bigl(\operatorname{tr}\Xi^2\bigr)^2}_{7}
\underbrace{{}-\lambda_3\bigl(\operatorname{tr}\Xi\bigr)^2\operatorname{tr}\Xi^2}_{8}
\underbrace{{}-\lambda_4\bigl(\operatorname{tr}\Xi\bigr)^4}_{9}\\[3pt]
&{}\underbrace{{}+\sum_{\alpha,\beta}y_{\alpha\beta}\,\bar\xi_{\alpha}\Xi_0\,\xi_{\beta}+\text{h.c.}}_{10}
\underbrace{{}+y'_{\alpha\beta}\bigl(\operatorname{tr}\Xi\bigr)\bar\xi_{\alpha}\xi_{\beta}+\text{h.c.}}_{11}\\[3pt]
&{}\underbrace{-\frac{1}{2\zeta}\sum_a\bigl(\partial_{\imath}A_{a,\imath}\bigr)^2}_{\mathrm{gf}}
\underbrace{{}-\sum_a\partial_{\imath}\bar c_aD_{\imath}c_a}_{\mathrm{gh}}
\underbrace{{}+\theta_4\sum_{\imath,\jmath,\kappa,\lambda}\varepsilon_{\imath}\varepsilon_{\jmath}\varepsilon_{\kappa}\varepsilon_{\lambda}\varepsilon_{\imath\jmath\kappa\lambda}\operatorname{tr}F_{\imath\jmath}F_{\kappa\lambda}}_{\theta_4},
\end{aligned}
$$

with $\Xi_0=\Xi-\tfrac14(\operatorname{tr}\Xi)\mathbb{1}$ the traceless part. The last line is not among the eleven: its first two terms are rows the group does not act on and the third is not a row at all, and the expression is complete only with them — a computation needs a gauge and therefore a fixing and its ghosts, and the vacuum angle is a parameter of the theory whether or not it is written.

The covariant derivatives are two, and both carry the one coupling:

$$
D_{\imath}\xi_f=\partial_{\imath}\xi_f-ig_4\sum_aA_{a,\imath}\bigl(t_a\otimes\mathbb{1}_2\bigr)\xi_f,\qquad D_{\imath}\Xi=\partial_{\imath}\Xi-ig_4\sum_aA_{a,\imath}\bigl[t_a,\Xi\bigr],
$$

the commutator on the scalar and the matrix on the fermion being the two ways one connection can act: the scalar carries one line index up and one down, so the adjoint action is the only invariant derivative, while the fermion carries the quartet index and not the copy index, hence $t_a\otimes\mathbb{1}_2$.

### 2. The interactions, type by type

| type | row | constant | realisations |
|---|---|---|---|
| $AAA$ | $1$ | $g_4$ | $80$ nonzero brackets of $105$ pairs |
| $AAAA$ | $1$ | $g_4^2$ | $120$ symmetric pairs |
| $\bar\xi A\xi$ | $2$ | $g_4$ | one $\gamma_{\imath}$, $15$ generators, two blocks |
| $A\Xi\Xi$ | $3$ | $g_4$ | $15$ |
| $AA\Xi\Xi$ | $3$ | $g_4^2$ | $120$ symmetric pairs |
| $\Xi\Xi\Xi\Xi$ | $6$–$9$ | $6$ | four monomials |
| $\bar\xi\xi\Xi$ | $10$, $11$ | $8$ | two structures |

The fourth column counts arrays and not couplings: $80$ is not eighty couplings and $120$ is not a hundred and twenty — the coupling is one number in each row and the arrays are the components the group forces it into. Row $1$ carries both gauge vertices with their ratio fixed, the quartic being the square of the commutator, so it exists because the triple does and a theory with no triple vertex has no quartic one. Row $2$ carries one gamma structure and hence one vertex shape, since at dimension four the bilinear can carry $\gamma_{\imath}$ and nothing else, the Pauli term being dimension five. Row $3$ produces the two mixed vertices with one and two generator indices, a hundred and twenty and not two hundred and twenty-five because $\operatorname{tr}[A_a,\Xi]^{\dagger}[A_b,\Xi]$ is symmetric in the pair. Rows $6$–$9$ are one shape with four monomials and no vertex separates $\lambda_1$ from $\lambda_2$: the amplitude is $\lambda_1\mathcal{O}_1+\dots+\lambda_4\mathcal{O}_4$ on the four external legs, and four constants stand behind that vertex and not six because rows $4$ and $5$ are quadratic and $\partial^4(\mu_{\Xi}\operatorname{tr}\Xi^2)=0$ identically. Rows $10$ and $11$ are one shape in the Feynman rules and two rows in the ledger, which is why eleven rows give seven types and not eleven.

### 3. The last line, and the two nineteens

$$
\underbrace{11+6+1+1}_{\text{candidates}}=19\qquad\text{against}\qquad \underbrace{11+6+2}_{\text{rows}}=19 .
$$

The left is the census's ladder — eleven written, six declared zero, one removed by canonical normalisation, one removed as a total derivative; the right is the row count — the same eleven, the same six zeros, and the two gauge rows the group does not act on. The normalisation term and the vacuum angle are on one side and the fixing and the ghosts on the other, and each pair cancels, which is why the two nineteens are equal and not the same. The fixing and the ghosts carry one parameter between them, and it is not physical: $\zeta$ cancels from every observable, and the ghost's interactions belong to $\zeta$'s row and not to the eleven. The broken phase's complete Lagrangian omits both and is right to, being written in unitary gauge, which exists there because the Goldstones are eaten and the physical field basis is available; a phase with no vacuum has no such basis, so an unbroken Lagrangian carries the fixing and its ghosts or it cannot be used — and this is the one line on which the two complete expressions differ. $\theta_4$ carries no row: the structure it multiplies is a total derivative, so the fourth condition removed it before the row count began, and the angle survives as a parameter with no piece in the expression. The ledger therefore has three kinds of entry — fifteen parameters in the eleven rows, one in the fixing, one in no row at all: seventeen, of which fifteen multiply a row of the expression above.

### 4. The closure, in both directions

The ladder's four rungs are four kinds of absence: the third term $(\partial_{\imath}\operatorname{tr}\Xi)^2$ is admitted by the four conditions and removed by canonical normalisation, the fourth is $\theta_4$ removed by the fourth condition, and neither is a zero coefficient — which is why the ladder has four rungs and not two. The audit closes in both directions, every constant reaching a vertex and every vertex tracing to a row:

$$
\{g_4\}\cup\{\mu_{\Xi},\mu_s\}\cup\{\lambda_1,\dots,\lambda_4\}\cup\{y,y'\}=15 .
$$

A count of appearances would give twenty-one, because one constant can reach several types; the union gives fifteen, and fifteen is the number of constants the theory has. Two controls: $\theta_4$ reaches no vertex, which is correct and not a failure, its structure being a total derivative with no interaction; and the ghost reaches a vertex that belongs to $\zeta$'s row and not to the eleven, which is also correct, a gauge choice producing its own interactions. What the closure cannot check: it cannot check a value, a sign, or whether a structure nobody wrote exists — it checks presence, row and power, and it says so.

### 5. What is not in it

No term above dimension four: no $F^3$, no Pauli term, no four-fermion term, the cut being the census rule's and the tower above it infinite. No bare fermion mass: it is invariant and admissible and is declared zero, the condensate being the one source of fermion mass the ledger holds — the model's most consequential and most contestable declaration. No vector mass: it is forbidden and not declined, a mass term for a connection in the adjoint of a simple group not being invariant, and the fifteen stay massless until a vacuum picks a direction. And no scale: $\mu_{\Xi}$ is a coefficient and not a vacuum expectation, and $M_{\mathrm{VR}}$ enters the expression nowhere — it is the scale at which the Lagrangian above stops being the right description.

## Five-Sentence Summary

1. Eleven rows, seven types and fifteen constants, with a last line of gauge fixing, ghosts and $\theta_4$ that completes the expression without belonging to the eleven.
2. The two covariant derivatives are a commutator on the scalar and $t_a\otimes\mathbb{1}_2$ on the fermion, both carrying the one coupling.
3. The seven types are read off the rows, and their realisation counts — eighty brackets, a hundred and twenty pairs, fifteen generators — are arrays and not couplings.
4. The last line makes two different nineteens equal: eleven plus six plus one plus one for the candidates against eleven plus six plus two for the rows, with the normalisation term and the angle on one side and the fixing and ghosts on the other.
5. The audit closes both ways with a union of fifteen, appearance counts would give twenty-one, and the expression contains nothing above dimension four, no bare mass, no vector mass and no scale.

## One-Sentence Version

Eleven rows and seven types built from fifteen constants, completed by a last line of fixing, ghosts and an angle that carries no row, with the audit closing in both directions to fifteen.

## What This Simplification Omits

- The introduction's remarks on scope and purpose, the checks, the summary, and the notation table and further reading; the per-vertex articles' derivations are left to their own simplifications.

Kept: the full assembly with the last line and the traceless-part definition; both covariant derivatives; the seven-type table; every realisation count and the arrays-not-couplings warning; both nineteens; the unitary-gauge contrast; the $\theta_4$ no-row statement and the seventeen-entry ledger; the four rungs; the union display and the twenty-one appearances; both controls; and all four "not in it" items.
