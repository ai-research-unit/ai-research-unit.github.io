# __The Two Masses Above $M_{\mathrm{VR}}$: One Traceless Block, One Trace and No Third (simplified)__

----> <a href="../articles_physics/the-two-masses-above-m-c-one-traceless-block-one-trace-and-no-third.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Rows $4$ and $5$ are the only masses the phase carries, and they are one quadratic form read in two orthogonal blocks — fifteen traceless directions degenerate at $\mu_{\Xi}$ and the single trace direction at $\mu_{\Xi}+4\mu_s$, the four being $\operatorname{tr}\mathbb{1}$ — with no third mass admissible because those two monomials are the whole of degree two.

## The Load-Bearing Ideas

### 1. The two rows are one form in two blocks, and there is no third

$$
\mathcal{L}_{\text{quad}}=-\mu_{\Xi}\operatorname{tr}\Xi^2-\mu_s\bigl(\operatorname{tr}\Xi\bigr)^2,\qquad \operatorname{tr}\Xi^2=\operatorname{tr}\Xi_0^2+\tfrac14s^2,\qquad \bigl(\operatorname{tr}\Xi\bigr)^2=s^2,
$$

with $s\equiv\operatorname{tr}\Xi$ and $\Xi_0=\Xi-\tfrac14s\,\mathbb{1}$: there is no cross term, because $\operatorname{tr}\Xi_0=0$ — the traceless part and the trace are orthogonal under the trace form — so the quadratic form is already block-diagonal and the two masses need no diagonalisation. Both signs are negative and both coefficients positive above $M_{\mathrm{VR}}$: a positive coefficient with a negative sign gives a minimum at $\Xi=0$, which is the symmetric phase, while a negative coefficient would give a maximum and no phase to describe; and the region $\mu_{\Xi}>0$, $\mu_s>0$ is a region and not a tuning, every point in it being a phase.

And there is no third because the invariant ring of a Hermitian $4\times4$ matrix has exactly two quadratic monomials, $\operatorname{tr}\Xi^2$ and $(\operatorname{tr}\Xi)^2$, counted as the $2$ in $1,2,3,5$: a third quadratic would have to be built from the same two.

### 2. Where each mass sits, and where the four comes from

| block | monomial | coordinate | mass squared |
|---|---|---|---|
| fifteen traceless | $\operatorname{tr}\Xi_0^2=\tfrac12\sum_a\chi_a^2$ | $\chi_a$ | $\mu_{\Xi}$ |
| the trace | $\tfrac14s^2$ | $\tau=s/\sqrt2$ | $\mu_{\Xi}+4\mu_s$ |

With $\Xi_0=\chi_at_a$ and $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$ the potential is $-\tfrac12\mu_{\Xi}\sum\chi_a^2$, so the mass squared is $\mu_{\Xi}$ on all fifteen — the degeneracy exact and the group's, since fifteen directions at one number is what a single invariant of degree two means, and any split of the fifteen would need a second structure this potential does not have. Along $\Xi=c\mathbb{1}$ the two monomials are in the ratio

$$
\frac{\bigl(\operatorname{tr}\Xi\bigr)^2}{\operatorname{tr}\Xi^2}\Bigg\rvert_{\Xi=c\mathbb{1}}=\frac{(4c)^2}{4c^2}=4=\operatorname{tr}\mathbb{1},
$$

which is the origin of the four: the trace monomial counts the four lines squared, the quadratic counts them once.

And the factor of two lives in the coordinate and not in the physics: with $\operatorname{tr}(\partial\Xi)^2=\tfrac12\sum(\partial\chi_a)^2+\tfrac14(\partial s)^2$ the canonical trace field is $\tau=s/\sqrt2$, and in $\tau$ the potential is $-\tfrac12(\mu_{\Xi}+4\mu_s)\tau^2$ — so the physical mass is $\mu_{\Xi}+4\mu_s$ and the Hessian in $s$ is half of it. A reader who differentiates in $s$ and finds $\mu_{\Xi}/2+2\mu_s$ has found the coordinate. Why two numbers and not one: if $\mu_s=0$ the trace joins the fifteen and the scalar is a degenerate sixteen at one mass; the ratio $\mu_s/\mu_{\Xi}$ is the phase's one dimensionless number in the scalar sector and it is a parameter and not a convention, since no field redefinition removes it — the canonical basis moves both masses together, not their ratio.

### 3. The vector mass cannot be written, and the fermion mass is declined

A mass term for a connection is invariant under the group and not under the gauge: $\operatorname{tr}\sum_{\imath}\varepsilon_{\imath} A_{\imath} A_{\imath}$ is untouched by $A\mapsto UAU^{\dagger}$ and destroyed by $A\mapsto UAU^{\dagger}+(i/g)U\partial_{\imath} U^{\dagger}$, the cross term being linear in the derivative and not a total derivative. So the obstruction is locality and not invariance, which is the whole reason a massive vector needs a scalar. Below $M_{\mathrm{VR}}$ the mass form is $m^2(X)=v^2\operatorname{tr}(X^{\dagger}[D,[D,X]])$, one number for the six that feel the vacuum and zero for the nine that do not, with $32v^2$ for the six; above $M_{\mathrm{VR}}$ there is no $v$, so there is no such form and all fifteen are massless exactly and not approximately — the row absent because invariance forbids it rather than because the corpus declined it.

A fermion mass is invariant and is not written: the content is $2\cdot\mathbf4\oplus2\cdot\bar{\mathbf4}$, vector-like, so $\bar{\mathbf4}\otimes\mathbf4$ contains a singlet and $\sum_{\alpha,\beta}m_{\alpha\beta}\bar\xi_{\alpha}\xi_{\beta}$ exists — it is row $12$, its coefficient is zero, and the zero is a decline, because the phase has no vacuum and the masses are made below $M_{\mathrm{VR}}$ by the Yukawa matrix. The two zeros are not the same zero: the vector mass is a zero invariance forces, no coefficient making it a row; the fermion mass is a zero the author chooses, every coefficient making it a row, and the choice buys a Yukawa sector with one matrix index instead of a bare mass with none. What the decline costs is the whole flavour structure: no mixing matrix, no phase, no hierarchy, and all eight numbers waiting in the Yukawa block.

### 4. No direction among the fifteen

The quadratic form is built from the trace, so it is invariant under the whole of $\mathrm{SU}(4)$ and distinguishes no generator — the same statement as the absence of a vector mass, written on the scalar side: a potential with one number on the fifteen cannot prefer a direction, because preferring one would need a second invariant carrying an index. The direction exists in the algebra and is invisible to the Lagrangian:

$$
iD=\operatorname{diag}(-3i,i,i,i),\qquad \operatorname{tr}D^2=12,
$$

the traceless part of the symmetric sum of the three diagonal generators, whose sum is diagonal with one line distinguished, up to the removed trace and the factor the sum carries; its norm $12$ is the number that reappears as the vacuum direction's trace norm. The free parts cannot name it: a massless connection propagates in every direction of the adjoint equally, and the degeneracy of the fifteen at $\mu_{\Xi}$ is the scalar image of the same fact — so above $M_{\mathrm{VR}}$ the number $12$ is a property of an array, not a mass, and the direction becomes an object only at $M_{\mathrm{VR}}$, where a vacuum sets one component of $\Xi$ and the fifteen split into nine and six.

### 5. What the two masses are not

They are not $v$ and not $m_h$: $\mu_{\Xi}$ is a mass squared of a scalar with no expectation value, while $m_h^2=2\mu^2$ is a broken-phase object with a different field content and a different normalisation. They are not tunings: the symmetric phase needs both positive and every positive pair is a symmetric phase, the tuning question belonging to the branch where one crosses zero. And there is no tadpole to cancel: a linear term $c\operatorname{tr}\Xi$ is row $13$ with a zero coefficient, and the zero is forced — a linear term is not stationary at $\Xi=0$, so a symmetric vacuum sets it to zero rather than choosing it — and a mass row and a tadpole row are different kinds of row.

## Five-Sentence Summary

1. Two rows make one quadratic form in two blocks, with no cross term because the traceless part and the trace are orthogonal, so no diagonalisation is needed.
2. The fifteen traceless directions are degenerate at $\mu_{\Xi}$ because one degree-two invariant cannot split them, and the trace sits at $\mu_{\Xi}+4\mu_s$ because on $\Xi=c\mathbb{1}$ the two monomials stand in the ratio $4=\operatorname{tr}\mathbb{1}$.
3. The canonical trace field is $\tau=\operatorname{tr}\Xi/\sqrt2$, so the Hessian in the coordinate $s$ reads $\mu_{\Xi}/2+2\mu_s$, half the physical mass, and $\mu_s/\mu_{\Xi}$ is a genuine parameter.
4. The vector mass is forbidden by locality rather than invariance and the fermion mass is declined rather than forbidden, the decline costing the phase all flavour structure.
5. No direction is preferred among the fifteen, though $iD$ with $\operatorname{tr}D^2=12$ sits in the algebra, and neither mass is $v$, $m_h$, a tuning or a tadpole.

## One-Sentence Version

Two monomials at degree two give the phase its only two masses — $\mu_{\Xi}$ on the degenerate fifteen and $\mu_{\Xi}+4\mu_s$ on the single trace, with $4=\operatorname{tr}\mathbb{1}$ and the canonical trace field $\operatorname{tr}\Xi/\sqrt2$ — and nothing else at degree two can exist.

## What This Simplification Omits

- The introduction's pointers to the restructuring and the note on what the article is not about, the summary, and the notation table and further reading.

Kept: both rows and the orthogonality; the positivity region; the no-third argument; both blocks with the $\tfrac12\sum\chi_a^2$ form; the $4=\operatorname{tr}\mathbb{1}$ ratio; the $\tau$ coordinate and the half-Hessian warning; the $\mu_s/\mu_{\Xi}$ parameter; the locality obstruction with the covariant shift; the below-VR mass form with $32v^2$; the declined fermion mass with its cost; the two zeros distinguished; the direction argument with $\operatorname{tr}D^2=12$; and all three "are not" statements.
