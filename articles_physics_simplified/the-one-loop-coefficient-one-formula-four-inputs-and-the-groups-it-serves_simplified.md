# __The One-Loop Coefficient: One Formula, Four Inputs, and the Groups It Serves (simplified)__

----> <a href="../articles_physics/the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Any non-Abelian gauge theory has the one-loop coefficient $b_0=\frac{11}{3}C_A-\frac43T_RN_f-\frac16T_Sn_s$, with three universal numerical coefficients and four inputs a group supplies; the formula is imported standard field theory, and the corpus's $\frac{34}{3}$ is one evaluation of it among many.

## The Load-Bearing Ideas

### 1. The formula and its two normalisations

$$
\beta_g=\mu\frac{dg}{d\mu}=-\frac{g^3}{16\pi^2}b_0,\qquad
b_0=\frac{11}{3}C_A-\frac{4}{3}T_RN_f-\frac{1}{6}T_Sn_s,
\qquad
T_Sn_s\equiv\sum_{\text{real scalars}}T(R_i).
$$

The same line as a line in $1/\alpha$: $1/\alpha(\mu)=1/\alpha(\mu_0)+\frac{b_0}{2\pi}\ln(\mu/\mu_0)$, so $b_0>0$ is a falling coupling and $b_0<0$ is a growing one.

### 2. What the group supplies, and what it does not

Four inputs: $C_A$ (the adjoint Casimir), $T_R$ (the index of one matter multiplet), $N_f$ (the number of Dirac fermions), $T_Sn_s$ (the same index summed over real scalars). In the corpus's normalisation $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$: $C_A=N$, $T_R=\tfrac12$, $C_F=\frac{N^2-1}{2N}$, $T(\text{adjoint})=C_A=N$.

The dimension of a representation never enters on its own. The adjoint of $\mathrm{SU}(4)$ contributes $T=4$, not fifteen; the adjoint of $\mathrm{SU}(2)$ contributes $2$, not three. Dimension counts degrees of freedom; index counts the coefficient.

### 3. Three rows, one per spin, and the ghost's two minus signs

| sector | coefficient | in units of |
| --- | --- | --- |
| gauge and ghost | $+\tfrac{11}{3}$ | $C_A$ |
| fermion, spin $\tfrac12$ | $-\tfrac43$ | $T_RN_f$ |
| scalar, spin $0$, real | $-\tfrac16$ | $T_Sn_s$ |

The ghost is a complex adjoint scalar of an anticommuting field: the Grassmann minus sign and the complex-scalar minus sign cancel, so it *adds* to the gluon's antiscreening. Omit it, or give it a scalar's sign, and $\frac{11}{3}$ is simply wrong.

A finer split of the $\frac{11}{3}$ — three-gluon loop against seagull against ghost — is gauge- and bookkeeping-dependent, and so is the transverse self-energy's $\frac53C_A$; only the sum is invariant, and $\frac{11}{3}-\frac53=2C_A$ is the vertex's and the field strength's share.

### 4. Why $\overline{\mathrm{MS}}$ and not a cutoff

Three reasons: a sharp cutoff breaks the gauge symmetry that makes the transverse projection well defined; dimensional regularisation turns the divergence into a single pole $\frac{1}{\bar\epsilon}$ whose coefficient *is* the beta function; and it keeps scaleless integrals at zero. The price is that the scheme is not a four-dimensional object, and the algebra does not host it — the same gap [the renormalization-group article](../articles_physics/the-renormalization-group-in-biquaternionic-form.html) states.

### 5. The sign, which is the physics

Asymptotic freedom is $b_0>0$, and the competition is $\frac{11}{3}C_A$ against $\frac43T_RN_f+\frac16T_Sn_s$. The adjoint index exceeds the fundamental's by $2N$, so antiscreening wins unless the matter is enormous: $N_f<21$ at $\mathrm{SU}(4)$ with one adjoint scalar, against the phase's four.

### 6. What the section is, and where each number is proved

Fourteen articles: the object and its residue; the four inputs; the gauge sector; the matter sector; then five derivation articles; then four checks. The three coefficients are not quoted — each is derived, and twice:

| number | derived by | cross-checked by |
| --- | --- | --- |
| $\frac43$ | the Dirac trace, the projector, $\int_0^1x(1-x)=\frac16$ | QED's measured $-\frac43$ |
| $\frac16$ | the numerator's $\frac4d$, the same sixth, the seagull | the Standard Model's $\frac{19}{6}$ |
| $\frac{11}{3}$ | $3C_A$ (exact $\mathcal{N}=1$) minus $\frac23C_A$ (computed) | $\frac53C_A$ self-energy $+2C_A$ vertex; background field |

The framework is imported; it does not come from $\mathbb{B}$; it does not decide where the coupling starts or whether the theory confines.

## Five-Sentence Summary

1. The one-loop coefficient of any non-Abelian gauge theory is $\frac{11}{3}C_A-\frac43T_RN_f-\frac16T_Sn_s$, with four inputs and three universal numbers, each derived in this section and each derived twice.
2. The three numbers are properties of the spins $1$, $\frac12$, $0$; the four inputs are properties of the group and its content; nothing else enters.
3. The adjoint's index is its Casimir, $T(\text{adjoint})=C_A$, which is why one Hermitian $4\times4$ scalar contributes $-\frac23$ and not $-\frac16\cdot16$.
4. Positivity of $b_0$ is asymptotic freedom; the gauge term wins because the adjoint index exceeds the fundamental's by $2N$.
5. The primordial phase's $\frac{34}{3}$ is one evaluation, and the section's purpose is that every later number be an evaluation rather than an assertion.

## One-Sentence Version

Four inputs, three universal coefficients, one formula: $b_0=\frac{11}{3}C_A-\frac43T_RN_f-\frac16T_Sn_s$, of which the corpus's $\frac{34}{3}$ is the $\mathrm{SU}(4)$ row.

## What This Simplification Omits

- The literature-positioning of the three articles the section fills, the per-article descriptions of the eight companion articles, the scheme's three justifications in full, the failure-mode paragraph, and the notation table.
- The list of what the formula decides and does not decide is kept only in compressed form.

Kept: the formula and both of its normalisations; the four inputs and their values; the index-versus-dimension warning with both numbers; the three rows with the ghost's sign argument; the gauge-dependence of the split; the $\overline{\mathrm{MS}}$ reasons and the algebra's non-hosting of the scheme; the asymptotic-freedom inequality and $21$ at $\mathrm{SU}(4)$; the proof ledger with its six determinations; the fourteen-article arc; and the six checks in compressed form.
