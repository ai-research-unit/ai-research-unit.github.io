# A Pure SU(5) Model: Five Lines, Twenty-Four Generators, and the Coefficient $85/6$

*Status of this note.* The $\mathrm{SU}(5)$ row of the comparison. Nothing in the corpus uses it; it is here because the progression $b_0=17n/6$ has to be checked at a step where the arithmetic cannot be confused with a familiar number. Five lines, twenty-four generators, one coupling, and the same rule for the matter: $n$ Dirac fermions in the fundamental, one real adjoint scalar.

## What the Model Is

| element | content |
| --- | --- |
| carrier | $\mathbb C^5$, five lines |
| group | $\mathrm{SU}(5)$, the unitary group of the carrier |
| algebra | $\mathfrak{su}(5)$, twenty-four real dimensions, rank $4$ |
| gauge fields | twenty-four, the adjoint |
| coupling | one, $g_5$ |
| fermions | five Dirac, i.e. ten Weyl in $5(\mathbf5\oplus\bar{\mathbf5})$ |
| scalars | one Hermitian $5\times5$, i.e. $n^2=25$ real entries |
| factors | none |

## The Twenty-Four

$$
\dim\mathfrak{su}(5)=25-1=24,\qquad \text{rank}=4 .
$$

The index facts are the same as at every $n\ge2$: $T(\mathbf5)=\tfrac12$, $T(\mathbf{24})=C_A=5$, $T(\mathbf1)=0$.

## What the Group Acts On

$\mathbf5\not\cong\bar{\mathbf5}$, so the cubic anomaly cancels only between equal counts of the module and its conjugate. The minimal legal content is one $\mathbf5\oplus\bar{\mathbf5}$ — two Weyl fields, one Dirac field. The rule takes it five times.

| condition | status in $\mathrm{SU}(5)$ |
| --- | --- |
| cubic anomaly | cancels for equal $\mathbf5$ and $\bar{\mathbf5}$ |
| $\mathrm{SU}(5)^{3}$ with one pair | $1(+1)+1(-1)=0$ |
| global anomaly $\pi_4(\mathrm{SU}(5))$ | $0$ |
| mixed $\mathrm{U}(1)$ | absent: one factor |

**The count.** Ten Weyl fields at two states each: twenty states, which is five Dirac at four states each. The colour is not multiplied in a second time; it is carried by $N_f=5$ in the coefficient.

## The Scalar Sector

One Hermitian $5\times5$ matrix is $\mathbf{24}\oplus\mathbf1$: twenty-four real entries in the adjoint and one in the trace. The index is $T_Sn_s=5+0=5$.

The twenty-five carry **two** masses and not twenty-five. Writing $\Xi=\Xi_0+\tfrac15(\operatorname{tr}\Xi)\mathbb1$,

$$
\operatorname{tr}\Xi^2=\operatorname{tr}\Xi_0^2+\tfrac15\bigl(\operatorname{tr}\Xi\bigr)^{2},
\qquad
m^2_{\mathbf{24}}=\mu_\Xi,\qquad
m^2_{\mathbf1}=\mu_\Xi+5\mu_s ,
$$

with the five $\operatorname{tr}\mathbb1$ of the carrier. Both are parameters and nothing forbids either: the scalar mass is neither forbidden (as the vector's is) nor declined (as the fermion's is). The twenty-four are exactly degenerate and the trace is not, which is a count of invariants and not an accident; the general argument, the ratio $1+n\rho$ and the statement that the degeneracy is radiatively exact are in [the comparison](su-comparison.html) §8. A line-breaking at $D=\operatorname{diag}(4,-1,-1,-1,-1)$ breaks $2(n-1)=8$ generators and eats eight real components, leaving $(n-1)^2+1=17$.

## The Beta Function

$$
b_0=\frac{11}{3}C_A-\frac{4}{3}T_RN_f-\frac16T_Sn_s ,
\qquad C_A=5,\quad T_R=\tfrac12,\quad N_f=5,\quad T_Sn_s=5 .
$$

| contribution | the number | its term |
| --- | --- | --- |
| the twenty-four connections | $C_A=5$ | $+\tfrac{11}{3}\cdot5=+\tfrac{55}{3}=+18.333$ |
| the ten Weyl fields | $N_f=5$ Dirac | $-\tfrac43\cdot\tfrac12\cdot5=-\tfrac{10}{3}=-3.333$ |
| the scalar | $T_Sn_s=5+0$ | $-\tfrac16\cdot5=-\tfrac56=-0.833$ |
| total | | $\mathbf{\tfrac{85}{6}=14.167}$ |

The same three-term structure at every $n$ gives $b_0=17n/6$; at $n=5$ that is $85/6$. The intermediate numbers $55/3$ (gauge alone) and $15$ (with fermions) are components, not answers.

## The Ledger Row

| | value |
| --- | --- |
| lines $n$ | $5$ |
| generators $n^2-1$ | $24$ |
| rank $n-1$ | $4$ |
| fundamental self-conjugate? | no |
| Weyl fields | $10$ |
| Dirac fermions | $5$ |
| real scalars | $25$ |
| scalar masses above, $\mu_\Xi$ / $\mu_\Xi+5\mu_s$ | $\mu_\Xi$ (the $\mathbf{24}$) / $\mu_\Xi+5\mu_s$ (the trace) |
| scalars eaten / surviving | $8$ / $17$ |
| vector masses above | $0$ for all twenty-four, by theorem |
| fermion masses above | $0$ for all ten Weyl fields, by declaration |
| on-shell degrees of freedom | $48+20+25=93$ |
| thermal weight $g_*$ | $48+25+\tfrac78\cdot20=90.5$ |
| $b_0$ | $\tfrac{55}{3}-\tfrac{10}{3}-\tfrac56=\tfrac{85}{6}$ |

## What Is Derived and What Is Declared

| item | status |
| --- | --- |
| $\mathrm{SU}(5)$, the twenty-four, the rank four | derived, given the carrier |
| anomaly cancellation by pairing | derived, given a vector-like pair |
| the twenty-five scalars | derived, given one Hermitian matrix |
| **five Dirac fermions** | **declared** (the rule $N_f=n$) |
| $b_0=85/6$ | derived from the declared content |

## The Checks

| claim | check | result |
| --- | --- | --- |
| the dimension | $25-1$ | $24$ |
| the rank | maximal torus | $4$ |
| $T(\mathbf{24})$ | $C_A$ | $5$ |
| the fermion term | $-\tfrac43\cdot\tfrac12\cdot5$ | $-\tfrac{10}{3}$ |
| the scalar term | $-\tfrac16\cdot5$ | $-\tfrac56$ |
| the coefficient | $\tfrac{55}{3}-\tfrac{10}{3}-\tfrac56$ | $\tfrac{85}{6}$ |
| $17n/6$ at $n=5$ | $\tfrac{85}{6}$ | agrees |
| the degrees of freedom | $48+20+25$ | $93$ |
| the thermal weight | $48+25+17.5$ | $90.5$ |

## Distinctions That Are Easy to Lose

**The pattern is linear in $n$, and that is a property of the rule.** Both matter terms carry one factor of $n$ — $N_f=n$ by declaration and $T_Sn_s=n$ by the adjoint — so each step adds $17/6$ identically. The progression tests the arithmetic, not the physics.

**$N_f=n$ is a rule, not a measurement.** At $n=4$ it coincides with the corpus's content. At $n=5$ nothing in nature supplies five Dirac quintets; the row is the rule evaluated.

**Twenty-four is not "twenty-four gauge bosons of the Standard Model".** The Standard Model's twelve are a product of three groups. This is one simple group with twenty-four generators.

## Summary

Five lines, twenty-four generators, rank four, one coupling. Five Dirac fermions, twenty on-shell states. Twenty-five scalars. The coefficient is $\tfrac{55}{3}-\tfrac{10}{3}-\tfrac56=\tfrac{85}{6}$, and it is $17\cdot5/6$ because the rule makes every term linear in $n$.

## Further Reading

- [The Model Comparison](su-comparison.html). All seven rows.
- [A Pure SU(4) Model](su4.html). The same construction at the corpus's own group.
- [A Pure SU(6) Model](su6.html). One step up.
