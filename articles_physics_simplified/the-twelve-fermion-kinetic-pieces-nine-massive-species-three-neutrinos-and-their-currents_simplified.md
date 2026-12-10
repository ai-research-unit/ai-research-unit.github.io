# __The Twelve Fermion Kinetic Pieces: Nine Massive Species, Three Neutrinos and Their Currents (simplified)__

----> <a href="../articles_physics/the-twelve-fermion-kinetic-pieces-nine-massive-species-three-neutrinos-and-their-currents.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The list has twelve fermion kinetic pieces, one per species — six quarks summed over colour, three charged leptons, three neutrinos — and twelve and not nine because nine species have a mass and three do not, but all twelve propagate:

$$
\mathcal{L}_{\mathrm{ferm}}=\sum_{f=1}^{12}i\,\bar{\tilde\Xi}_f\mathbf{g}_\mu\partial_\mu\tilde\Xi_f,\qquad \tilde\Xi_f\in\{u,t,d,s,b,e,\mu,\tau,\nu_e,\nu_\mu,\nu_\tau\},
$$

$$
12=6+3+3,\qquad 12\ \text{kinetic pieces},\quad 9\ \text{mass pieces}.
$$

A list that gives a field a coupling to a current and no free term is not a Lagrangian, and the count of kinetic pieces is the count of fields, not the count of masses.

**The block.** These twelve rows are $\mathcal L_{1/2}$ in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html).

## The Load-Bearing Ideas

### 1. One line, twelve rows

| Species | Colour | Value | Piece |
|---|---|---|---|
| $u,t$ | $\mathbf3$ | $L$, $R$ | $i\bar q\mathbf{g}_\mu\partial_\mu q$, summed over colour and flavour |
| $d,s,b$ | $\mathbf3$ | $L$, $R$ | the same, with the down-type flavour sum |
| $e,\mu,\tau$ | $\mathbf1$ | $L$, $R$ | $i\bar\ell\mathbf{g}_\mu\partial_\mu\ell$ |
| $\nu_e,\nu_\mu,\nu_\tau$ | $\mathbf1$ | $L$ only | $i\bar\nu_L\mathbf{g}_\mu\partial_\mu\nu_L$ |

The coefficient is one for all twelve — the one place in the list where twelve rows share a coefficient, and that coefficient is fixed by the canonical anticommutator rather than measured. That is why the twelve can be written as one sum and still counted as twelve rows: the census counts canonical terms.

The colour sum is inside one piece: a quark kinetic term summed over three colours is one row, because the three colours share one coefficient and one mass, and the same convention makes the three flavours of the up type one row and the three of the down type one row.

### 2. The difference between the nine and the three

The nine are Dirac, the three are Weyl:

$$
i\bar{\tilde\Xi}_f\mathbf{g}_\mu\partial_\mu\tilde\Xi_f\qquad\text{and}\qquad i\bar\nu_L\mathbf{g}_\mu\partial_\mu\nu_L=\tfrac12\,i\,\bar\nu\mathbf{g}_\mu(1-\mathsf{V}_{\mathrm{vol}})\partial_\mu\nu,
$$

with $\mathbf{g}_\mu$ the Dirac matrices, $\mathsf{V}_{\mathrm{vol}}$ the chirality operator matrix and the products summed with the metric weight $\varepsilon=(1,-1,-1,-1)$.

A Dirac field has two chiral components and a mass term couples them; a neutrino in this content has one, because there is no right-handed neutrino to couple to — the kinetic term survives the loss of the second component, the mass term does not. The difference is not a defect: the kinetic term of a Weyl field is a perfectly good dimension-four invariant of the residual group, since $\nu_L$ has $Q=0$ and no colour, and it is the *mass* term that the content forbids.

The projector $\tfrac12(1-\mathsf{V}_{\mathrm{vol}})$ is idempotent — it squares to itself — so writing the Weyl piece with it twice would give the same term; the display uses it once, which is why the factor is $\tfrac12$ and not $\tfrac14$.

### 3. The two currents each piece defines

$$
j_{V,f,\mu}=\bar{\tilde\Xi}_f\mathbf{g}_\mu\tilde\Xi_f,\qquad j_{A,f,\mu}=\bar{\tilde\Xi}_f\mathbf{g}_\mu\mathsf{V}_{\mathrm{vol}}\tilde\Xi_f.
$$

Eleven and one, in effect: a Dirac species defines both currents, while a left-handed neutrino defines one combination only, $j_V-j_A$, because $(1-\mathsf{V}_{\mathrm{vol}})$ acting on a left-handed field returns twice the field — so the count of independent currents is $9\times2+3\times1=21$.

The currents matter here rather than in the interaction articles because each interaction piece couples one of them to one connection: the photon to $j_V$ with the charge as coefficient, the gluon to the colour current, the $Z$ to a fixed combination of $j_V$ and $j_A$, and the $W$ to the left-handed charged current — the kinetic pieces are what make the currents conserved.

The axial current is not conserved by the mass: $\partial_\mu j_{A,f,\mu}=2im_f\bar{\tilde\Xi}_f\mathsf{V}_{\mathrm{vol}}\tilde\Xi_f$ (summed with the weight), so the mass pieces break the axial symmetry explicitly, and that divergence is the axial anomaly's classical partner.

### 4. Why the pieces are not nine

The propagation argument: a field that appears in a current must have a propagator, and the propagator is the inverse of the quadratic operator the kinetic piece supplies — deleting the three neutrino kinetic terms would leave the neutral-current and charged-current pieces with external neutrino legs and no internal ones, which is not a theory of anything.

The counting argument: the forty-seven is a count of the terms of one Lagrangian, and a term coupling $\bar\nu$ to $e$ and $W$ is in the list while a term propagating $\nu$ is not — the second is required for the first to be usable; the asymmetry would also show in the parameters, since the three neutrino kinetic pieces carry no parameter, so deleting them would remove three rows and no constants.

The one reading under which nine is correct: if the census counted only pieces with free parameters, the neutrino kinetics, the photon kinetic, the gluon kinetic and the $W$ kinetic would all be excluded, and the count would be a count of parameters in disguise — the category does not use that convention, and says so once in the census rule.

## Five-Sentence Summary

1. Twelve kinetic pieces, $6+3+3$, give one free term per species with a single coefficient fixed by the canonical anticommutator, while the colour and flavour sums sit inside single rows.
2. Nine of the species are Dirac with two chiral components and a mass, and three are Weyl with one component and no mass term, the neutrino's piece carrying the projector $\tfrac12(1-\mathsf{V}_{\mathrm{vol}})$ once because it is idempotent.
3. Each Dirac species defines a vector and an axial current while each neutrino defines only $j_V-j_A$, giving $9\times2+3\times1=21$ independent currents.
4. The mass breaks the axial current explicitly, with divergence $2im_f$ times the pseudoscalar bilinear, which is the classical partner of the axial anomaly.
5. The count is not nine because a field that appears in a current must propagate, and because the three neutrino kinetics carry no parameter — only a count of parameter-carrying pieces would give nine.

## One-Sentence Version

Twelve fermion kinetic pieces, one per species with a single canonical coefficient, are nine Dirac and three Weyl, define twenty-one independent currents, and must number twelve because a field that carries a current has to propagate.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, and the cross-references to the Dirac-equation, census, nine-masses and anomaly articles.

Kept: the claim with both boxed displays; the twelve-not-nine reason; the standing; the full four-row species table; the single-coefficient argument and its anticommutator origin; the colour-sum convention with the flavour reading; both Dirac and Weyl pieces with the projector identity; the argument that the content decides the value; the not-a-defect argument with $Q=0$ and colour; the idempotence and the $\tfrac12$-versus-$\tfrac14$ remark; both current definitions; the $j_V-j_A$ reading and the $9\times2+3\times1=21$ count; the interaction-coupling list; the axial divergence with $2im_f$ and the anomaly link; and all three arguments of the "why not nine" section.
