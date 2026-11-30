# __The Closed-Time-Path Action: One Action on Two Branches (simplified)__

----> <a href="../articles_physics/the-closed-time-path-action-one-action-on-two-branches.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A dissipative equation has no action on one history — that is Helmholtz's theorem, and it is exact — and it has an action on two histories, one forward along a contour and one backward, with the branches identified at the final time: the closed-time-path action is that object, and it is how the corpus's dissipative fluid acquires a variational origin without pretending the theorem does not hold.

## The Load-Bearing Ideas

### 1. The contour, the doubled field, and the identity that makes it safe

Take the time axis from an initial time to $t_f$ and back. The field takes a value on the forward branch and one on the backward branch, agreeing at $t_f$ where the contour turns:

$$
\tilde\Xi_+(t_f)=\tilde\Xi_-(t_f).
$$

The initial condition is not paired — the state at the initial time is the density matrix and the two branches leave it in opposite directions — so the contour is a closed loop with one open end, exactly the structure a density matrix's evolution has. The generating functional is

$$
Z[J_+,J_-]=\int\mathcal D\tilde\Xi_+\,\mathcal D\tilde\Xi_-\ \exp\Bigl(iS[\tilde\Xi_+]-iS[\tilde\Xi_-]+i\!\int\!J_+\tilde\Xi_+-i\!\int\!J_-\tilde\Xi_-\Bigr),
$$

with $S$ the action in units of the action quantum and $\tilde\Xi_\pm$ the field on each branch: the action is the *difference* of the branches' actions — forward evolution minus backward, which is what a trace over a density matrix produces.

The identity that makes it a bookkeeping device: set $J_+=J_-=J$; the branches' contributions cancel exactly, the contour closes, and

$$
Z[J,J]=1 .
$$

A generating functional equal to one at coincident sources generates only connected correlations between different times — the doubling has introduced no new dynamics, only a bookkeeping for the two ends of a correlation function. That identity is the reason the formalism is safe, and a reader who checks one equation in this article should check that one. The physical combinations are $J_{\mathrm{cl}}=\tfrac12(J_++J_-)$ (the mean source) and $J_{\mathrm{q}}=J_+-J_-$ (the difference); the difference couples to the quantum component and is set to zero at the end, and $J_{\mathrm{q}}=0$ is the statement that the branches are treated alike, i.e. that the evolution is unitary.

### 2. Two variations, and where a dissipative equation comes from

$$
\frac{\delta S}{\delta\tilde\Xi_+}=J_+,\qquad \frac{\delta S}{\delta\tilde\Xi_-}=J_-,
$$

the field equation on each branch — for a closed system two copies of one equation, coupled only through the final-time identification, with nothing dissipative appeared and nothing that should have. Couple the field to an environment and integrate the environment out, and the exponent gains a term depending on both branches:

$$
\exp\bigl(iS[\tilde\Xi_+]-iS[\tilde\Xi_-]\bigr)\ \longrightarrow\ \exp\bigl(iS[\tilde\Xi_+]-iS[\tilde\Xi_-]\bigr)\,\mathcal F[\tilde\Xi_+,\tilde\Xi_-],
$$

with $\mathcal F$ the influence functional — nonlocal in time, not a difference of two single-branch actions, and where every dissipative term in the corpus ultimately lives: a reader who wants the origin of a transport coefficient looks here, one who wants its constitutive form looks in the hydrodynamic articles. In the classical limit (contour width small, field near-classical) the variation with respect to the quantum component produces a Langevin equation: the deterministic part is the classical equation with friction, the stochastic part a source whose correlation is fixed by the functional's imaginary part — one action, two branches, and a stochastic equation as the classical limit; the noise is not added, it is what remains of the other branch.

### 3. The Keldysh rotation: one kernel, three components

With $\tilde\Xi_{\mathrm{cl}}=\tfrac12(\tilde\Xi_++\tilde\Xi_-)$ and $\tilde\Xi_{\mathrm{q}}=\tilde\Xi_+-\tilde\Xi_-$, the quadratic part of the doubled action is

$$
S_{\mathrm{CTP}}^{(2)}=\int\tilde\Xi_{\mathrm{q}}\hat K_{\mathrm{adv}}\tilde\Xi_{\mathrm{cl}}+\int\tilde\Xi_{\mathrm{cl}}\hat K_{\mathrm{ret}}\tilde\Xi_{\mathrm{q}}+\int\tilde\Xi_{\mathrm{q}}\hat K_{\mathrm{K}}\tilde\Xi_{\mathrm{q}},
$$

with $\hat K_{\mathrm{ret}}$, $\hat K_{\mathrm{adv}}$, $\hat K_{\mathrm{K}}$ the retarded, advanced and Keldysh kernels.

| component | what it multiplies | what its variation gives | what it is |
|---|---|---|---|
| $\tilde\Xi_{\mathrm{q}}\hat K_{\mathrm{adv}}\tilde\Xi_{\mathrm{cl}}$ | mean field × difference | the mean field's equation, with the Keldysh term as source | the retarded response |
| $\tilde\Xi_{\mathrm{cl}}\hat K_{\mathrm{ret}}\tilde\Xi_{\mathrm{q}}$ | difference × mean field | the difference's equation | the advanced response |
| $\tilde\Xi_{\mathrm{q}}\hat K_{\mathrm{K}}\tilde\Xi_{\mathrm{q}}$ | difference squared | the noise's correlation | the Keldysh component, the fluctuation |

The structure is the content: the first two are two orderings of one kernel — hence retarded and advanced responses are transposes — and the third is symmetric and quadratic in the difference, so it is the only term surviving when the mean field is zero: it is the fluctuation spectrum. A single-branch action has no place for the third term, because a single branch has no difference. In the fluid's language, varying $\tilde\Xi_{\mathrm{q}}$ gives the mean field's transport equation with the influence functional's real part as friction and its imaginary part as source, and varying $\tilde\Xi_{\mathrm{cl}}$ gives the response equation — the first is the fluid's equation of motion, the second its linear response, the two halves of one variation. The fluctuation–dissipation theorem is then one sentence about the kernel: the real and imaginary parts of $\hat K_{\mathrm{K}}$ are not independent — the symmetric part is fixed by the antisymmetric part and the temperature — which is why a dissipative coefficient and a noise correlation are one number at a given temperature, the theorem being the statement that $\hat K_{\mathrm{K}}$ comes from one kernel and not two.

### 4. Where the dissipation went: the Rayleigh function and the price

The Rayleigh function $\mathcal R=\tfrac12\gamma\dot\xi^{2}$ ($\gamma$ a friction coefficient, $\xi$ a coordinate, $\dot\xi$ its rate), whose force $\partial\mathcal R/\partial\dot\xi$ enters beside the conservative force, is the real part of the influence functional's kernel in the doubled action, and the noise is its imaginary part: one kernel, two readings, the reading fixed by whether it multiplies $\tilde\Xi_{\mathrm{cl}}\tilde\Xi_{\mathrm{q}}$ or $\tilde\Xi_{\mathrm{q}}^{2}$.

Why Helmholtz's theorem is not violated: it says there is no $\mathcal L(\xi,\dot\xi)$ whose variation gives the damped equation at a local multiplier — it says nothing about a functional of two fields. The doubled action's variation gives the damped equation only after the environment is integrated out, and the equation so obtained is stochastic: the deterministic damped equation is the mean of a Langevin equation and is not the variation of anything on one branch. The theorem stands; the CTP action lives beside it, not against it. The corpus's sentence about the viscous term is therefore exact and incomplete: *the viscous term has no action* is right on one branch, and the corrected sentence is: the viscous term has no action on one history, and its action on two histories is the influence functional — not a weakening of the claim, but the claim plus its location.

The price, in three parts: the field is doubled (every correlation function becomes a matrix of four components, the physical one an off-diagonal entry); the object is a pair of histories, not a history (a single path has no action, the pair does); the noise is irreducible — setting the Keldysh component to zero while keeping the friction violates the fluctuation–dissipation theorem, so a "purely dissipative" CTP action is not a consistent truncation, which is the formalism's honest statement that dissipation and fluctuation are one thing.

### 5. Three doublings that are not the same

The algebra has two sectors; the CTP has two branches; the spinor has two chiralities — three doublings, three meanings. The sectors double the reality type ($\mathbb{B}_{\Phi}$ anti-Hermitian, $\mathbb{B}_{\Psi}$ Hermitian), paired by the Hermitian form, the second copy being the informational reading of the same element; the closed time path doubles the history, paired by the final-time identification and the influence functional, the second copy being the other end of a correlation; the chirality doubles the spinor's two hands, paired by the gamma structure. A reader who identifies them will expect the Keldysh component to be a sector projection, which it is not: the Keldysh component is a correlation and the sector split is a reality type. The test is one line: a sector split is fixed by the field's Hermiticity and does not depend on the state; a branch split is fixed by the contour and the state's initial condition. The one honest overlap: the algebra's doubling supplies a convenient place to store the doubled field, the pair $(\tilde\Xi_+,\tilde\Xi_-)$ being carried in the two sectors' directions — a convenience of storage, not an identity of meaning.

## What It Does Not Give

- No action on one history — impossible by Helmholtz, and not claimed.
- No transport coefficients in closed form — only their origin as moments of the influence functional; the values need a model of the environment and a computation.
- No removal of the noise — a truncated CTP action with friction and no noise is inconsistent, so the dissipative articles must carry both or state which limit they take.
- No settled initial condition — the contour's open end carries the density matrix, and a full treatment needs its specification; the corpus's equilibrium articles take it thermal, which is what makes the fluctuation–dissipation theorem applicable; a non-equilibrium initial state needs its own statement and this article does not supply one.

## Five-Sentence Summary

1. A dissipative equation has no action on one history by Helmholtz's theorem and has one on two, and the closed-time-path action is the difference of the branches' actions plus an influence functional.
2. Its generating functional equals one at coincident sources, which is why the doubling is a bookkeeping device and not a second theory, and $J_{\mathrm{q}}=0$ restores unitarity.
3. For a closed system the variation gives two copies of one equation and nothing dissipative appears; the dissipation is what an environment leaves behind, nonlocal in time, and its classical limit is a Langevin equation whose noise is what remains of the other branch.
4. The Keldysh rotation splits the quadratic action into retarded, advanced and Keldysh components, the third being the fluctuation spectrum surviving at zero mean field, and the fluctuation–dissipation theorem is the statement that the three come from one kernel.
5. The Rayleigh function is the real part of that kernel and the noise its imaginary part, so the viscous term has no action on one history and its action on two is the influence functional — at the price of a doubled field, a pair of histories and an irreducible noise.

## One-Sentence Version

The closed-time-path action is one action on two branches whose difference plus an influence functional carries every dissipative term, whose Keldysh-rotated quadratic form gives retarded, advanced and fluctuation components from one kernel, and whose price is a doubled field, a pair of histories and a noise that cannot be switched off while the friction is kept.

## What This Simplification Omits

- The introduction's placement among the departures and its list of established items, the detailed derivation of the classical limit, the three-doublings table rendered here as prose, and the summary, notation table and further reading.

Kept: the contour with the identification and the open end; the generating functional with its normalisation identity and the two source combinations; the two variations and the influence functional with the Langevin limit; the Keldysh table and the theorem as one kernel; the Rayleigh identification with the Helmholtz discussion and the corrected sentence; the three-part price; the three doublings with the one-line test; and all four "does not give" items.
