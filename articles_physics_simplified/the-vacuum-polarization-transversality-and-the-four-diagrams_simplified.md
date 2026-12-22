# __The Vacuum Polarization: Transversality and the Four Diagrams (simplified)__

----> <a href="../articles_physics/the-vacuum-polarization-transversality-and-the-four-diagrams.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Gauge invariance reduces the one-loop gauge self-energy to one function of one variable; four diagrams produce it, three of them weighted by $C_A$, and the gauge-plus-ghost sum is $-\frac53C_A$ in the Feynman gauge — which, with $b_0=2C_A-\pi$, gives the $\frac{11}{3}C_A$ of the coefficient.

## The Load-Bearing Ideas

### 1. Two structures become one

$$
\Sigma_{\imath\jmath,ab}(q)=\delta_{ab}\left[\left(q^{2}\delta_{\imath\jmath}-q_{\imath}q_{\jmath}\right)\Sigma(q^{2})+q_{\imath}q_{\jmath}\Sigma_{\text{long}}(q^{2})\right],
\qquad q_{\imath}\Sigma_{\imath\jmath}=0\;\Longrightarrow\;\Sigma_{\text{long}}=0 .
$$

Two Lorentz structures and one colour structure — the Killing form, by simplicity — would allow several functions; the Slavnov–Taylor identity leaves one. A longitudinal piece would be a gauge-field mass, so transversality is the statement that the mass stays zero, and a regulator that breaks the symmetry breaks it.

### 2. The four diagrams, and who carries what

| diagram | loop | weight |
| --- | --- | --- |
| three-gluon | two three-point vertices | $C_A$ |
| seagull | one four-point vertex | $C_A$ |
| ghost | the Faddeev–Popov field | $C_A$ |
| matter | fermion or scalar | $T_R$ |

The seagull is a tadpole: scaleless, hence zero in dimensional regularisation, nonzero and cutoff-squared in a cutoff, where it cancels a non-transverse piece of the three-gluon loop. It is required by the Ward identity in either scheme, and dropping it breaks transversality.

### 3. The ghost's three factors, and the census

A complex adjoint scalar contributes $-\frac13C_A$ to the coefficient, twice a real adjoint's $-\frac16C_A$. The ghost is that field with two further differences: fermionic statistics, so a minus, and a vertex $gf_{abc}k_{\imath}$ carrying *one* momentum where the scalar's carries the sum of two, so a factor of a half. The product is $(+2)(-1)(\frac12)=-1$: the ghost contributes $+\frac16C_A$ where a real adjoint scalar contributes $-\frac16C_A$. It *adds* to the antiscreening at half a scalar's rate rather than screening. Drop the minus and pure Yang–Mills gives $\frac{10}{3}C_A$ instead of $\frac{11}{3}C_A$ — $10$ instead of $11$ at $\mathrm{SU}(3)$; forget the half as well and it gives $\frac{19}{6}C_A$ and $9.5$.

The rule: a closed loop carries $(-1)^{2s}$. The ghost is a scalar with spinor statistics, which is why the census does not count it: the thirty of the connections are the gauge field's two polarisations per generator, and the ghost's thirty components leave no on-shell state.

### 4. The gauge sector's number, and the $2C_A$ gap

$$
\pi_{\text{gauge+ghost}}=-\frac53C_A,\qquad
b_0=2C_A-\pi=\left(2+\tfrac53\right)C_A=\tfrac{11}{3}C_A .
$$

The $2C_A$ is the vertex's and the field strength's share, not the self-energy's. That gap is why a self-energy is not a beta function in a non-Abelian theory, and why it is in QED.

### 5. Why no per-diagram split is quoted

$\pi_{3g}+\pi_{\text{seagull}}+\pi_{\text{ghost}}$ depends on the scheme and on the bookkeeping: zero seagull in dimensional regularisation, nonzero in a cutoff, different attributions in the background-field gauge. Only the sum is invariant, and $Z_3$'s gauge-parameter dependence cancels against the vertex's in $b_0$.

## Five-Sentence Summary

1. Lorentz and colour invariance allow two structures, and the Slavnov–Taylor identity kills one, leaving a single function $\Sigma(q^2)$.
2. Four diagrams produce it: three-gluon, seagull, ghost — all weighted by $C_A$ — and matter, weighted by $T_R$.
3. The seagull is a scaleless tadpole, zero in dimensional regularisation and nonzero in a cutoff, required by the Ward identity in both.
4. The ghost is a complex adjoint scalar of fermionic statistics with a one-momentum vertex, so it adds $+\frac16C_A$ where a real scalar would subtract $-\frac16C_A$ — half a scalar, sign reversed.
5. The gauge-plus-ghost sum is $-\frac53C_A$, and $b_0=2C_A-\pi$ turns it into the $\frac{11}{3}C_A$ of the coefficient.

## One-Sentence Version

Transversality leaves one number, the ghost's statistics flip its sign, and $-\frac53C_A$ plus the vertex's $2C_A$ is the $\frac{11}{3}C_A$ the coefficient needs.

## What This Simplification Omits

- The all-orders propagator remark, the numerator and Feynman-parametrisation sketch of the three-gluon loop, the $R_\xi$ discussion in full, the "what the reduction buys" section, and the notation table.
- The check list is compressed into the five ideas.

Kept: the decomposition and the transversality argument with the mass interpretation; the four-diagram table with weights; the seagull's three-scheme behaviour; the ghost's three factors (complex, anticommuting, one momentum), the $+\frac16C_A$ value, the failure modes $10/3$-instead-of-$11/3$ and $19/6$-instead-of-$11/3$, and the census exclusion; the $-\frac53C_A$ and the $2C_A$ gap; and the scheme-dependence of any finer split.
