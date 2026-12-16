# __The Fields and Admissible Terms of the Massless-Traceless Case: Fifteen Connections, Eight Weyl Fields and a Ten-Row Display (simplified)__

----> <a href="../articles_physics/the-fields-and-admissible-terms-of-the-massless-traceless-case.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A deletion of a row changes the written list, not the content. At $\mu_{\Xi}=0$ the roster is
fifteen connections in the adjoint, eight Weyl fields in $\mathbf4\oplus\bar{\mathbf4}$ (sixteen states) and one
Hermitian $4\times4$ scalar (sixteen real components); the census ladder $19\to18\to17\to11$ keeps its first
three rungs and ends at ten; and the one thing that moves is the meaning of the $\mathbf{15}\oplus\mathbf1$
split, which stops being a bookkeeping device and becomes the mass split.

## The Load-Bearing Ideas

### 1. A row is a term, not a field

$\mu_{\Xi}$ multiplies $\operatorname{tr}\Xi^{2}$. Setting it to zero deletes a term. No field is removed, no
representation changes, no index disappears. The scalar still has sixteen real components, and the trace
component still has its kinetic term.

### 2. The scalar's sixteen is $4^{2}$, not $15+1$

The first index is the gauge index of the quartet and the second is the conjugate's. $\operatorname{tr}\Xi$ is
the singlet contraction, $\Xi_{0}$ the adjoint one. The split is a fact about the representation:
$\mathbf{4}\otimes\bar{\mathbf4}=\mathbf{15}\oplus\mathbf1$. It is not a constraint, and the case never imposes
$\operatorname{tr}\Xi=0$.

### 3. The census does not move

| rung | count | condition |
|---|---|---|
| candidates | $19$ | invariants of dimension $\le4$, one kinetic term per field |
| admissible | $18$ | total derivative removed |
| canonical basis | $17$ | second scalar kinetic term rescaled away |
| written | $11\to10$ | coefficients declared zero |

The first three rungs never mention a coefficient: they count what the group can write, and the group is
untouched. The case declares one structure absent from its expression; it does not remove it from the list.

### 4. Ten rows with a gap at row four

| row | term | coefficient |
|---|---|---|
| $1$ | $-\tfrac14F_{\imath\jmath}F_{\imath\jmath}$ | $g_{4}$ |
| $2$ | $\bar\xi \mathbf{D}\xi$ | $g_{4}$ |
| $3$ | $\operatorname{tr}(D_{\imath}\Xi)^{2}$ | $g_{4}$ |
| $4$ | $-\mu_{\Xi}\operatorname{tr}\Xi^{2}$ | **deleted** |
| $5$ | $-\mu_{s}(\operatorname{tr}\Xi)^{2}$ | $\mu_{s}$ |
| $6$–$9$ | the four quartics | $\lambda_{1},\dots,\lambda_{4}$ |
| $10$ | $y\bar\xi\Xi_{0}\xi$ | $y$ |
| $11$ | $y'(\operatorname{tr}\Xi)\bar\xi\xi$ | $y'$ |

The gap stays open. Renumbering would make the case's row $5$ a different object from the parent's row $5$, and
every cross-reference in the corpus would shift meaning.

### 5. The six zeros and the angle are inherited

The bare fermion mass, the cubics and the remaining contractions are absent for reasons that never mention
$\mu_{\Xi}$, and $\theta_{4}$ still multiplies a total derivative and carries no row. A total derivative does
not notice a mass coefficient.

### 6. What a deletion cannot do

- **No electron-only case.** The quartet index is the gauge index; one line of $\mathbf4$ is not a
  representation.
- **No generation-count case.** The generation index is inert; no coefficient chooses how many copies exist.
- **No split Yukawa block.** Rows $10$ and $11$ are untouched, so the fermion mass matrix keeps both
  structures and still sees fifteen scalar directions plus the trace.

### 7. What it can do: reorganise the sixteen

In the parent the sixteen are a massive fifteen and a massive trace, split by $\mu_{s}$ on top of
$\mu_{\Xi}$. At $\mu_{\Xi}=0$ the same group-theoretic split carries a different statement: one representation
is massless and the other is at $4\mu_{s}$.

## The Counts at a Glance

| count | parent | the case |
|---|---|---|
| connections / Weyl / scalar components | $15$ / $16$ / $16$ | same |
| candidates, admissible, canonical | $19$, $18$, $17$ | same |
| written rows | $11$ | $10$ |
| constants in the rows | $10=1+2+4+3$ | $9=1+1+4+3$ |
| declared zeros | $6$ | $6$ |
| angle without a row | $1$ | $1$ |

### 5. The determinant is the only shape

By Cayley–Hamilton, for traceless $\Xi_{0}$,

$$
\operatorname{tr}\Xi_{0}^{4}=\tfrac12\bigl(\operatorname{tr}\Xi_{0}^{2}\bigr)^{2}-4\det\Xi_{0},
$$

so on the hyperplane the four quartics collapse to two, and

$$
\lambda_{1}\operatorname{tr}\Xi_{0}^{4}+\lambda_{2}\bigl(\operatorname{tr}\Xi_{0}^{2}\bigr)^{2}
=\Bigl(\tfrac{\lambda_{1}}{2}+\lambda_{2}\Bigr)\bigl(\operatorname{tr}\Xi_{0}^{2}\bigr)^{2}-4\lambda_{1}\det\Xi_{0}.
$$

The first term is the radius; the second is the only direction dependence. Hence $\operatorname{tr}\mathsf U_{\mathrm{dir}}^{4}\in[\tfrac14,\tfrac{7}{12}]$ with the ends at $E$ and $D$, and the whole direction problem is one number.

### 6. The census and the identity count different things

The census counts monomials the group can write (nineteen, eighteen, seventeen, eleven). The identity is about
*functions on a submanifold*. Both are true and neither contradicts the other: the row list keeps
$\lambda_{3},\lambda_{4}$, and the hyperplane potential does not use them.

## Checks

1. The roster depends on no coefficient.
2. The first three census rungs are unchanged; the fourth is ten.
3. The gap at row $4$ preserves the parent's numbering.
4. The constants are $9=1+1+4+3$.
5. The six zeros and $\theta_{4}$ are inherited.
6. The Yukawa block keeps both rows.

## One-Sentence Version

A row is deleted and nothing else: the same fifteen connections, eight Weyl fields and sixteen scalar
components, the same nineteen-structure census, and only the meaning of the fifteen-plus-one split changes.
