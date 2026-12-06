# A Pure SU(6) Model: Six Lines, Thirty-Five Generators, and the Coefficient $17$

*Status of this note.* The $\mathrm{SU}(6)$ row. Its interest is that the coefficient comes out an integer — $17$ exactly — which makes it the natural place to check that $17n/6$ is arithmetic and not a fit to the $n=4$ case.

## What the Model Is

| element | content |
| --- | --- |
| carrier | $\mathbb C^6$, six lines |
| group | $\mathrm{SU}(6)$, the unitary group of the carrier |
| algebra | $\mathfrak{su}(6)$, thirty-five real dimensions, rank $5$ |
| gauge fields | thirty-five, the adjoint |
| coupling | one, $g_6$ |
| fermions | six Dirac, i.e. twelve Weyl in $6(\mathbf6\oplus\bar{\mathbf6})$ |
| scalars | one Hermitian $6\times6$, i.e. $n^2=36$ real entries |
| factors | none |

## The Thirty-Five

$$
\dim\mathfrak{su}(6)=36-1=35,\qquad \text{rank}=5,\qquad T(\mathbf6)=\tfrac12,\quad T(\mathbf{35})=C_A=6 .
$$

## What the Group Acts On

$\mathbf6\not\cong\bar{\mathbf6}$, and the cubic anomaly cancels between equal counts of the module and its conjugate. The rule takes six pairs.

**The count.** Twelve Weyl fields at two states each: twenty-four states, which is six Dirac at four states each. The colour is not multiplied in a second time; it is carried by $N_f=6$ in the coefficient.

## The Scalar Sector

One Hermitian $6\times6$ matrix is $\mathbf{35}\oplus\mathbf1$: thirty-five real entries plus the trace. $T_Sn_s=6+0=6$.

## The Beta Function

$$
b_0=\frac{11}{3}C_A-\frac{4}{3}T_RN_f-\frac16T_Sn_s
=22-4-1=17 .
$$

| contribution | the number | its term |
| --- | --- | --- |
| the thirty-five connections | $C_A=6$ | $+\tfrac{11}{3}\cdot6=+22$ |
| the twelve Weyl fields | $N_f=6$ Dirac | $-\tfrac43\cdot\tfrac12\cdot6=-4$ |
| the scalar | $T_Sn_s=6+0$ | $-\tfrac16\cdot6=-1$ |
| total | | $\mathbf{17}$ |

**The integer is a coincidence of $n=6$.** The denominator $6$ in $17n/6$ clears because $n$ is a multiple of six; it says nothing about the group beyond that.

## The Ledger Row

| | value |
| --- | --- |
| lines $n$ | $6$ |
| generators $n^2-1$ | $35$ |
| rank $n-1$ | $5$ |
| fundamental self-conjugate? | no |
| Weyl fields | $12$ |
| Dirac fermions | $6$ |
| real scalars | $36$ |
| on-shell degrees of freedom | $70+24+36=130$ |
| thermal weight $g_*$ | $70+36+\tfrac78\cdot24=127$ |
| $b_0$ | $22-4-1=17$ |

## What Is Derived and What Is Declared

| item | status |
| --- | --- |
| $\mathrm{SU}(6)$, the thirty-five, the rank five | derived, given the carrier |
| anomaly cancellation by pairing | derived, given a vector-like pair |
| the thirty-six scalars | derived, given one Hermitian matrix |
| **six Dirac fermions** | **declared** (the rule $N_f=n$) |
| $b_0=17$ | derived from the declared content |

## The Checks

| claim | check | result |
| --- | --- | --- |
| the dimension | $36-1$ | $35$ |
| the rank | maximal torus | $5$ |
| the gauge term | $\tfrac{11}{3}\cdot6$ | $22$ |
| the fermion term | $-\tfrac43\cdot\tfrac12\cdot6$ | $-4$ |
| the scalar term | $-\tfrac16\cdot6$ | $-1$ |
| the coefficient | $22-4-1$ | $17$ |
| $17n/6$ at $n=6$ | $17$ | agrees |
| the degrees of freedom | $70+24+36$ | $130$ |
| the thermal weight | $70+36+21$ | $127$ |

## Distinctions That Are Easy to Lose

**An integer answer is not a derivation.** $b_0=17$ is exact given the content; the content is the rule.

**Thirty-six scalars are one matrix.** Counting the adjoint and the singlet separately would give two declarations where the model has one.

**Large groups cost more degrees of freedom quadratically.** The on-shell count grows as $3n^2+4n-2$: $130$ here against $62$ at $n=4$.

## Summary

Six lines, thirty-five generators, rank five, one coupling. Six Dirac fermions, twenty-four on-shell states. Thirty-six scalars. The coefficient is $22-4-1=17$, which is $17n/6$ at $n=6$ and an integer only because six divides six.

## Further Reading

- [The Model Comparison](su-comparison.html). All seven rows.
- [A Pure SU(5) Model](su5.html). One step down.
- [A Pure SU(10) Model](su10.html). The far end of the scan.
