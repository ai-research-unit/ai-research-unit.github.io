# __The Group Theory the Coefficient Needs: Casimirs, Indices, and the Adjoint Trace (simplified)__

----> <a href="../articles_physics/the-group-theory-the-coefficient-needs-casimirs-indices-and-the-adjoint-trace.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The one-loop coefficient uses four numbers — $C_A$, $T_R$, $N_f$, $T_Sn_s$ — and the one identity among them that the scalar term depends on is $T(\text{adjoint})=C_A$; the index is a trace of two generators and never the dimension of anything.

## The Load-Bearing Ideas

### 1. The three definitions

$$
\operatorname{tr}_R(t_at_b)=T(R)\delta_{ab},\qquad
f_{acd}f_{bcd}=C_A\delta_{ab},\qquad
\sum_at_at_a=C_2(R)\mathbb 1_R ,
$$

with the corpus's normalisation $T(\text{fundamental})=\tfrac12$, hence $C_A=N$ and $C_F=\frac{N^{2}-1}{2N}$ at $\mathrm{SU}(N)$. Only ratios of indices are convention-free; rescaling $t_a\to\lambda t_a$ rescales every index and every Casimir by $\lambda^2$.

### 2. The identity, in three lines

$$
\sum_a\operatorname{tr}_R(t_at_a)=d_A\,T(R)=C_2(R)\dim R
\;\Longrightarrow\;
T(\text{adjoint})=C_A .
$$

This is what makes the corpus's Hermitian $4\times4$ scalar contribute $-\frac16\cdot4=-\frac23$ and not $-\frac16\cdot16=-\frac83$. Using the dimension would move $b_0$ from $\frac{34}{3}$ to $\frac{28}{3}$.

### 3. The table, at the corpus's ranks

| $N$ | $2$ | $3$ | $4$ | $5$ | $6$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- |
| $C_A=T(\text{adj})$ | $2$ | $3$ | $4$ | $5$ | $6$ | $10$ |
| $C_F$ | $0.75$ | $1.3333$ | $1.875$ | $2.4$ | $2.9167$ | $4.95$ |
| $\dim(\text{adj})$ | $3$ | $8$ | $15$ | $24$ | $35$ | $99$ |

$T_R=\tfrac12$ at every $N$ — the one $N$-independent entry. $C_A/T_R=2N$, which is the factor by which the adjoint outweighs one fundamental; $C_A/C_F=\frac{2N^2}{N^2-1}=\frac94$ at $N=3$ is a different ratio and is not a beta-function input.

### 4. Real, complex, pseudo-real

$T_Sn_s=\sum_{\text{real scalars}}T(R_i)$: a complex scalar counts twice, a real or pseudo-real one counts once per real irreducible component.

| content | $T_Sn_s$ | term |
| --- | --- | --- |
| Hermitian $4\times4$ of $\mathrm{SU}(4)$ | $4+0=4$ | $-\tfrac23$ |
| complex doublet of $\mathrm{SU}(2)$ | $2\cdot\tfrac12=1$ | $-\tfrac16$ |
| real adjoint of $\mathrm{SU}(2)$ | $T(\mathbf3)=2$ | $-\tfrac13$ |

The doublet's $1$ is two real doublets at $\tfrac12$ each, verified by the Standard Model's $\frac{19}{6}$, which needs it.

### 5. One factor, one coupling, one coefficient

Schur's lemma leaves one invariant bilinear form, hence one trace, one coupling, one $C_A$, one $b_0$. An Abelian factor breaks it: there the index is a charge squared and no normalisation is canonical, which is why a $\mathrm{U}(1)$ coefficient without its normalisation is meaningless.

### 6. The degenerate rank

At $\mathrm{SU}(1)$: no generators, no gauge field, no matter but singlets of index $0$, so $b_0=0$ from the content. The formulas $C_A=N$ and $T(\text{adj})=N$ return $1$ at $N=1$, where no such field exists: the content and the formula disagree there, and the row is kept because the disagreement locates which entries are structural.

## Five-Sentence Summary

1. Two traces and one normalisation give everything: $T(R)$, $C_A$, $C_2(R)$, with $T_R=\tfrac12$ for the fundamental.
2. The identity $T(R)d_A=C_2(R)\dim R$ converts index to dimension, and its adjoint case is $T(\text{adjoint})=C_A$.
3. The primordial scalar is $\mathbf{15}\oplus\mathbf1$ with index $4+0=4$, so its term is $-\frac23$; using sixteen components would give $-\frac83$ and $b_0=\frac{28}{3}$.
4. A simple group has one invariant bilinear, hence one coupling and one coefficient; an Abelian factor has no canonical normalisation at all.
5. The whole group theory of the phase is the row $N=4$: $C_A=4$, $T_R=\tfrac12$, $T_Sn_s=4$.

## One-Sentence Version

The index is a trace and not a dimension, $T(\text{adjoint})=C_A$, and at $\mathrm{SU}(4)$ the three inputs are $4$, $\tfrac12$, $4$ — from which $-\frac16\cdot4=-\frac23$ follows and not $-\frac16\cdot16$.

## What This Simplification Omits

- The normalisation's convention-freedom argument in full, the other-representation indices (antisymmetric and symmetric two-index tensors), the singlet's vanishing explained, and the notation table.
- The check list is folded into the six ideas.

Kept: the definitions with the corpus's normalisation; the three-line derivation of the adjoint identity and the $\frac{34}{3}$-versus-$\frac{28}{3}$ comparison; the table at six ranks with the two ratios distinguished; the real/complex/pseudo-real rule and its three worked cases including the doublet's $1$; Schur's lemma and the Abelian exception; and the degenerate rank.
