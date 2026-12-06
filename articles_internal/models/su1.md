# A Pure SU(1) Model: One Line, No Generators, and the Coefficient $0$

*Status of this note.* The $\mathrm{SU}(1)$ row, and the boundary of the comparison. It is included because the progression $b_0=17n/6$ is usually presented starting at $n=2$, and the reason it has to start there is visible only at $n=1$. Nothing in the corpus uses this case; it is a control.

## What the Model Is

| element | content |
| --- | --- |
| carrier | $\mathbb C^1$, one line |
| group | $\mathrm{SU}(1)=\{1\}$, the trivial group |
| algebra | $\mathfrak{su}(1)=\{0\}$, zero dimensions, rank $0$ |
| gauge fields | none |
| coupling | none: nothing to couple |
| fermions | one Dirac, i.e. two Weyl singlets (four states) |
| scalars | one real, i.e. $n^2=1$ entry |
| factors | none |

A one-dimensional unitary group of determinant one is the trivial group. There is no generator, no bracket, no adjoint, no coupling and no gauge field. What remains is a free theory of one Dirac fermion and one real scalar.

## The Zero Generators

$$
\dim\mathfrak{su}(1)=1-1=0 .
$$

This is the first place the comparison's arithmetic has to be handled rather than applied. Three of its constants are usually written as functions of $n$, and all three degenerate:

| constant | usual value | at $n=1$ | why |
| --- | --- | --- | --- |
| $C_A$ | $n$ | $0$ | the adjoint is the singlet, $T(\mathbf1)=0$ |
| $T_R=T(\text{fund})$ | $\tfrac12$ | $0$ | the fundamental is the singlet, whose index is zero |
| $T_Sn_s$ | $n$ | $0$ | the adjoint is the singlet again |

The reason is one fact stated three times: **the Dynkin index of the trivial representation is zero.** At every $n\ge2$ the fundamental is non-trivial and the three constants are non-zero; at $n=1$ the group has only the singlet and every index vanishes.

## What the Group Acts On

The group acts trivially. There is no colour index, no conjugate to distinguish ($\mathbf1=\bar{\mathbf1}$), no cubic anomaly to cancel, and no global anomaly, since $\pi_4(\mathrm{SU}(1))=0$.

So nothing constrains the fermion count. One Dirac field is a choice, and it is the choice the rule $N_f=n$ makes.

## The Beta Function

$$
b_0=\frac{11}{3}C_A-\frac{4}{3}T_RN_f-\frac16T_Sn_s
=\frac{11}{3}\cdot0-\frac43\cdot0\cdot1-\frac16\cdot0=0 .
$$

| contribution | the number | its term |
| --- | --- | --- |
| the connections | $C_A=0$ | $0$ |
| the fermions | $T_R=0$ | $0$ |
| the scalar | $T_Sn_s=0$ | $0$ |
| total | | $\mathbf{0}$ |

**The formula $17n/6$ would say $17/6$ here, and that is the point of the row.** The progression is derived by setting $C_A=n$, $T_R=\tfrac12$, $T_Sn_s=n$ and $N_f=n$. At $n=1$ the first and second substitutions are false — there is no adjoint and the fundamental is trivial — so $17n/6$ is the formula extrapolated past its domain, not the group's coefficient. The true value is $0$.

## The Ledger Row

| | value |
| --- | --- |
| lines $n$ | $1$ |
| generators $n^2-1$ | $0$ |
| rank $n-1$ | $0$ |
| fundamental self-conjugate? | trivially |
| Weyl fields | $2$ |
| Dirac fermions | $1$ |
| real scalars | $1$ |
| on-shell degrees of freedom | $0+4+1=5$ |
| thermal weight $g_*$ | $0+1+\tfrac78\cdot4=4.5$ |
| $b_0$ | $0$ |

## What Is Derived and What Is Declared

| item | status |
| --- | --- |
| $\mathrm{SU}(1)$, no generators | derived |
| every index zero | derived: the only representation is trivial |
| the absence of a coupling | derived: nothing to gauge |
| **one Dirac fermion** | **declared** (the rule $N_f=n$) |
| $b_0=0$ | derived |
| $b_0=17/6$ | **false here**: the formula's substitutions do not hold |

## The Checks

| claim | check | result |
| --- | --- | --- |
| the dimension | $1-1$ | $0$ |
| the rank | maximal torus | $0$ |
| $C_A$ | $T(\mathbf1)$ | $0$ |
| $T_R$ | $T(\mathbf1)$ | $0$ |
| the gauge term | $\tfrac{11}{3}\cdot0$ | $0$ |
| the fermion term | $-\tfrac43\cdot0\cdot1$ | $0$ |
| the scalar term | $-\tfrac16\cdot0$ | $0$ |
| the coefficient | $0-0-0$ | $0$ |
| $17n/6$ at $n=1$ | $\tfrac{17}{6}$ | **disagrees** |

## Distinctions That Are Easy to Lose

**$17n/6$ has a domain.** It is the value of the coefficient when the content is $n$ Dirac fundamentals and one real adjoint scalar. At $n=1$ there is no adjoint and every index is zero; the formula's inputs do not exist.

**A zero coefficient is not "no running".** With no coupling there is nothing to run. The coefficient is zero because every term is zero, not because two non-zero terms cancelled.

**Nothing constrains the content, and that is a statement about the group.** At $n\ge3$ the cubic anomaly and the pairing fix a minimum; at $n=2$ a parity does; at $n=1$ the group is silent and the count is pure declaration.

## Summary

One line, no generators, no coupling. One Dirac fermion and one real scalar, five on-shell states. Every index is zero because the only representation is trivial, so $b_0=0$ exactly, and the progression $17n/6$ — which gives $17/6$ at $n=1$ — is shown here to be a formula with a domain that starts at $n=2$.

## Further Reading

- [The Model Comparison](su-comparison.html). All seven rows, and where the rule stops holding.
- [A Pure SU(2) Model](su2.html). The first non-trivial case, where the group fixes the count.
- [A Pure SU(10) Model](su10.html). The other end.
