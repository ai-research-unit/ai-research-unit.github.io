# __The Lagrangian and the Skyrme Model (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-skyrme-model.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Skyrme model's equation is the stationarity of a two-term action over group-valued fields, the first term being the sigma model's and the second the unique four-derivative invariant at most quadratic in time derivatives — and the second term is required because the first alone has no soliton.

$$
S[\tilde{U}]=\int d^4r\Bigl[-\frac{f^2}{2}\mathrm{Sc}\bigl(\bar{j}_{\imath}j_{\imath}\bigr)+\frac{1}{16e^2}\mathrm{Sc}\bigl([j_{\imath},j_{\jmath}][j_{\imath},j_{\jmath}]\bigr)\Bigr],\qquad j_{\imath}=\tilde{U}^{\natural}\partial_{\imath}\tilde{U},
$$

with $f=f_\pi$ the decay constant, $e$ a dimensionless coupling, $j_{\imath}$ the flat Maurer–Cartan current and $\mathrm{Sc}$ the scalar part. What is not new: the Skyrme model is standard and its soliton, topological charge and baryon identification are imported — what the algebra supplies is that both terms are norms of one algebra-valued current, the four-derivative combination being the norm of that current's commutator.

## The Load-Bearing Ideas

### 1. Two terms, one equation

Write $\delta\tilde{U}=\tilde{U}\tilde{\alpha}$ with $\tilde{\alpha}\in\mathfrak{su}(2)$ vanishing at the boundary, so $\delta j_{\imath}=\partial_{\imath}\tilde{\alpha}+[j_{\imath},\tilde{\alpha}]$; the two-derivative term then gives, after one integration by parts, the term $\partial_{\imath}\bar{j}_{\imath}$, and the four-derivative term gives the divergence of a double commutator — the two together being the parent's equation.

The boundary condition is part of the variation: the field must approach a constant at spatial infinity for the energy to be finite, so $\tilde{\alpha}\to0$ there, which fixes the topological charge during the variation and makes it explore one sector at a time — without that restriction the equation has constant solutions in every sector.

The current is flat, $\partial_{\imath}j_{\jmath}-\partial_{\jmath}j_{\imath}+[j_{\imath},j_{\jmath}]=0$, and that flatness is what makes $[j_{\imath},j_{\jmath}]$ a measure of curvature rather than of the field's definition.

### 2. Derrick's argument: the first term alone has no soliton

Scaling a static configuration by $\digamma_{\mathrm{skr}}$, so that $\tilde{U}(\vec{r})\to\tilde{U}(\vec{r}/\digamma_{\mathrm{skr}})$:

| Term | Scaling | Consequence |
|---|---|---|
| two-derivative energy | $E_2(\digamma_{\mathrm{skr}})=E_2(1)/\digamma_{\mathrm{skr}}$ | one gradient in three dimensions gives $1/\digamma_{\mathrm{skr}}$ |
| four-derivative energy | $E_4(\digamma_{\mathrm{skr}})=\digamma_{\mathrm{skr}}\,E_4(1)$ | four gradients in three dimensions give $\digamma_{\mathrm{skr}}$ |

A stationary configuration must satisfy $dE/d\digamma_{\mathrm{skr}}=0$ at $\digamma_{\mathrm{skr}}=1$, hence $-E_2(1)+E_4(1)=0$: with only the two-derivative term $E_2(1)=0$, which forces a constant field and no soliton, while with both terms the identity is a virial relation and a minimiser exists with $E_4=E_2$ — so the first term alone is not merely inconvenient but provably solitonless in three dimensions.

Why the Skyrme term specifically: a term with four time derivatives would also scale as $\digamma_{\mathrm{skr}}$, but would give a Hamiltonian unbounded below and ghosts in the propagator, so the condition "at most quadratic in time derivatives" selects the commutator term, and that condition is what a Hamiltonian theory requires.

### 3. A soliton whose charge is a winding number

The configuration space is disconnected, and that is the physics: maps $\mathbb{S}^3\to\mathbb{S}^3$ fall into classes labelled by an integer, $\pi_3(\mathbb{S}^3)=\mathbb{Z}$, the integer being the integral of the topological density, so two configurations in different classes cannot be deformed into one another and the model has stable sectors that no energy argument produces.

Completing the square in the static energy gives the bound $E\ge6\pi^2\frac{f}{e}|N|$, with equality for a self-dual configuration — the model's version of a Bogomolny bound, saturated only approximately by the true minimiser, the gap being a few percent for the physical pion mass.

Why that is a structural consequence and not a solution: the action tells us a stable sector exists and that its energy is bounded below by its winding number, but it does not give the profile, which requires solving the Euler–Lagrange equation for the profile function $F(r)$ in the hedgehog ansatz $\tilde{U}=\cos F(r)e_t+\sin F(r)\,\vec{r}/|\vec{r}|$ with $F(0)=\pi$ and $F(\infty)=0$. And the baryon identification is a hypothesis of the programme and not a consequence of the action: $N$ is identified with baryon number because the soliton has a baryon's quantum numbers, and the corpus records it as such.

### 4. Chiral currents plus a winding current

Both terms are invariant under $\tilde{U}\mapsto g_L\tilde{U}g_R^{*}$, so both contribute to the left and right currents and both are conserved — the vector current's conservation being the unbroken symmetry, the axial current's the one a mass term would break.

The topological current, $B_{\imath}=\frac{1}{24\pi^2}\varepsilon_{\imath\jmath k\rho}\mathrm{Sc}\bigl(j_{\jmath}[j_{\imath},j_\rho]\bigr)$, is conserved identically and not on shell, because it is a total derivative: its conservation is a Bianchi identity and not a symmetry's consequence, holding for every field whether or not the equation of motion is satisfied — and the distinction between a conserved current that follows from an equation and one that follows from an identity is the sharpest structural point of the article.

Translation invariance gives $T_{\imath\jmath}$ with contributions from both terms, the static energy being its time–time component, and the virial identity $E_4=E_2$ is the statement that the trace of the spatial part vanishes for the minimiser — the scale invariance of the two-term action restored by the balance of the two terms. There is no $\mathrm{U}(1)$ current, no central phase, and no second independent current beyond the chiral pair and the topological one.

### 5. What the action adds and what it relabels

| Item | Status |
|---|---|
| the second term's necessity | added — the Derrick identity is a statement about the action's scaling, available only when the action is written as a functional of a scaling family |
| the commutator form | added — the second term is the norm of the current's commutator, visible in the action and invisible in the equation |
| the virial relation | added — a relation between the two energies that no single equation displays |
| the "Skyrme term" | relabelled — not an extra term appended to a model but the second term of the derivative expansion |
| the topological charge | relabelled — not a charge of a symmetry but the degree of a map, with an identity for its conservation |
| stability | relabelled — not a dynamical statement about perturbations but the statement that the energy is bounded below by the winding number |

The distinction that matters: the action is real and the physics is topological, and what the variational principle adds is the ability to separate the two — the equation of motion is local, the charge is global, and the bound sits between them.

## Five-Sentence Summary

1. The Skyrme equation is the stationarity of a two-term action built from one flat current, the second term being the norm of that current's commutator.
2. The two-derivative term alone cannot support a soliton, since its energy scales as $1/\digamma_{\mathrm{skr}}$ while the four-derivative term scales as $\digamma_{\mathrm{skr}}$, and stationarity requires $E_4=E_2$.
3. The commutator form is selected among four-derivative invariants by requiring at most quadratic time derivatives, which avoids a Hamiltonian unbounded below.
4. Maps $\mathbb{S}^3\to\mathbb{S}^3$ have integer degree, so stable sectors exist with energy bounded by $E\ge6\pi^2(f/e)|N|$, saturated by a self-dual configuration up to a few percent.
5. The chiral currents are conserved by symmetry and the winding current by identity, the virial relation is the tracelessness of the spatial stress, and the baryon identification remains a hypothesis.

## One-Sentence Version

A two-term action on a flat group-valued current gives a soliton whose stability is a winding number and whose energy is bounded by $6\pi^2(f/e)|N|$, with the second term required because the first alone is provably solitonless.

## What This Simplification Omits

- The introduction's framing, the conventions section, the element-form derivation of the flatness identity, the hedgehog energy integrals, the open questions, the summary, the notation table, the further reading and the parent article's profile solution.

Kept: the claim with the full two-term action and every symbol glossed; the imported-physics caveat and the algebra's contribution; the variation with the anti-Hermitian parameter and both terms' contributions; the boundary condition's role in fixing the sector; the flatness identity; the Derrick scaling table with both laws and the boxed stationarity condition; the no-soliton proof and the virial reading; the time-derivative selection with the ghost argument; $\pi_3(\mathbb{S}^3)=\mathbb{Z}$; the $6\pi^2(f/e)|N|$ bound with the self-dual saturation and few-percent gap; the hedgehog ansatz with its boundary values; the action-guarantees-versus-solves distinction; the baryon hypothesis caveat; the chiral pair; the topological current with $1/24\pi^2$ and its identity status; the virial-trace reading; the absence of any $\mathrm{U}(1)$ current; and the adds/relabels table with the local-versus-global closing.
