# __The Fields and Admissible Terms of the Massless-Scalar Case: Fifteen Connections, Eight Weyl Fields and a Nine-Row Display (simplified)__

----> <a href="../articles_physics/the-fields-and-admissible-terms-of-the-massless-scalar-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Two row deletions change nothing about the fields or about what $\mathrm{SU}(4)$ admits. The roster
stays at fifteen connections, eight Weyl fields and one Hermitian scalar; the census stays at nineteen
candidates, eighteen admissible and seventeen canonical; only the written list falls from eleven rows to nine,
with gaps at rows $4$ and $5$. What does change is the reading of the sixteen: with both quadratics gone, both
the fifteen traceless directions and the trace are massless and dynamical, and the trace is no longer a
spectator.

## The Load-Bearing Ideas

### 1. A row is a term, not a field

| carrier | count | representation | components |
|---|---|---|---|
| connection | $15$ | adjoint $\mathbf{15}$ | $15$ |
| Weyl field | $8$ | $\mathbf4\oplus\bar{\mathbf4}$ | $16$ states |
| scalar | $1$ | Hermitian $4\times4$ | $16$ real |

Nothing here depends on a coefficient. The sixteen of the scalar is $4^{2}$, not $15+1$: the trace is a field
with a kinetic term. The case imposes no constraint — it does not set $\operatorname{tr}\Xi=0$; it deletes the
trace's mass and keeps the trace.

### 2. The census is a property of the group

| rung | count | condition |
|---|---|---|
| candidates | $19$ | dimension-four invariants, one kinetic term per field |
| admissible | $18$ | total derivative removed |
| canonical | $17$ | second scalar kinetic term removed by rescaling |
| written | $11\to9$ | coefficients declared zero, conjugates counted once |

Only the last rung moves. A vanishing coefficient does not stop the group from writing the monomial, so the
case has *fewer terms written* and the same terms *available*. The constants fall $10\to8=1+4+3$ while the
structures stay nineteen: three counts, three numbers.

### 3. The nine rows, with the gaps kept

Rows $1$–$3$ (gauge, fermion and scalar kinetic, all with $g_{4}$), rows $6$–$9$ (the four quartics) and rows
$10$–$11$ (the two Yukawa structures) are present. Row $4$ is $-\mu_{\Xi}\operatorname{tr}\Xi^{2}$ and row $5$
is $-\mu_{s}(\operatorname{tr}\Xi)^{2}$, and both are deleted. The gaps stay open because renumbering would make
the case's row $6$ a different object from the parent's row $6$ and would shift every cross-reference in the
corpus. $\operatorname{tr}\Xi^{2}$ and $(\operatorname{tr}\Xi)^{2}$ are different monomials: the first weights
all sixteen components equally, the second counts only the diagonal sum.

### 4. The split, with no quadratic in either block

$$
\Xi=\chi_{a}t_{a}+\frac{s}{4}\mathbb 1,\qquad \operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab},\qquad
V=\lambda_{1}\operatorname{tr}\Xi_{0}^{4}+\lambda_{2}\bigl(\operatorname{tr}\Xi_{0}^{2}\bigr)^{2}
+\lambda_{3}s^{2}\operatorname{tr}\Xi_{0}^{2}+\lambda_{4}s^{4}.
$$

There is no $\tfrac12\mu_{\Xi}\chi^{2}$ and no $\mu_{s}s^{2}$. Both blocks are massless at the origin, and they
mix away from it through $\lambda_{3}$, which is why the sixteen cannot be read as fifteen plus an inert singlet.

### 5. Four ray inequalities are not the cone

Boundedness requires the quartic to be non-negative on the reference directions:

$$
\lambda_{1}+\lambda_{2}+\lambda_{3}+\lambda_{4}\ge0,
\qquad
\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4}\ge0,
$$

reducing on the two-quartic slice to $\lambda_{1}+\lambda_{2}\ge0$ and $\lambda_{1}+4\lambda_{2}\ge0$. These are
*necessary* checks, one direction at a time; a quartic form on a sixteen-dimensional cone can pass every ray test
and still be unbounded on a mixed direction. The sufficient condition is a copositivity analysis, carried by the
action article, and the ray inequalities must never be presented as the cone.

### 6. The boundary does not move

The parent's six declared zeros — the bare fermion mass, the two cubics and the remaining contractions — are
inherited unchanged, because none of them mentions a quadratic coefficient. $\theta_{4}$ multiplies a total
derivative and was never a row. The fifth quartic stays unwritten: deleting a mass cannot make an interaction
admissible that was not, nor turn a declared zero into a written row.

## What This Simplification Omits

- The full row table with every term, the checks list, the notation table and further reading.

Kept: the roster; the census ladder; the nine rows with gaps at four and five and the reason the gaps stay; the
$\chi,s$ decomposition with both quadratics absent; the mixing through $\lambda_{3}$; the four ray inequalities
with the warning that they are not the cone; and the unchanged boundary.
