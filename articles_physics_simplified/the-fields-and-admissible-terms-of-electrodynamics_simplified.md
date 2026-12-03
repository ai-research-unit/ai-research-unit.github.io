# __The Fields and Admissible Terms of Electrodynamics: The Photon, the Charged Fermions, and the Dimension-Four List (simplified)__

----> <a href="../articles_physics/the-fields-and-admissible-terms-of-electrodynamics.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Electrodynamics has one massless photon — the connection of $U(1)_{\mathrm{em}}$ — one Dirac field per charged fermion and an optional charged complex singlet, and at dimension four its density is the boxed $\mathcal L^{(4)}=-\tfrac14 F_{\mu\nu}F_{\mu\nu}+\sum_{f\in\mathrm{ch}}\bar\psi_f\,i\gamma_\mu D_\mu\psi_f-\sum_{f\in\mathrm{ch}}m_f\bar\psi_f\psi_f+\bigl[(D_\mu\Xi)^{\natural}(D_\mu\Xi)-m_0^{2}\Xi^{\natural}\Xi-\tfrac{\varpi_{\mathrm{cpl}}}{4}\bigl(\mathrm{Sc}(\Xi^{\natural}\Xi)\bigr)^{2}\bigr]$, with $D_\mu=\partial_\mu+\frac{2\pi iϙ}{h}A_\mu$ the one covariant derivative and $ϙ$ the one charge: six structures, $2N_f+4$ with the scalar, carrying $N_f+3$ parameters — twelve for $N_f=9$ with the scalar, ten after the projection's rotation.

## The Load-Bearing Ideas

### 1. The content

| field | spin | mass | charge | on-shell states |
|---|---|---|---|---|
| photon $A_\mu$ | $1$ | $0$ | $0$ | two, transverse |
| fermion $\psi_f$ | $\tfrac12$ | $m_f$ | $ϙQ_f$ | two, the two helicities |
| scalar $\Xi$ (optional) | $0$ | $m_0$ | $ϙ$ | two, particle and antiparticle |

The photon is the Maxwell field and not the Proca field: no $A_\mu A_\mu$ term is admitted, so its masslessness is the absence of a row and not the tuning of a coefficient. The fermions are Dirac fields, one per charged species. The scalar is a complex singlet, kept because the abelian sector can carry it and because the projection of the Standard Model's scalar doublet onto its charged component is a singlet. There is no $\mathrm{SU}(2)$ doublet, no colour triplet, no generation matrix, no Yukawa coupling and no right-handed neutrino: the content is the projection's survivors.

### 2. One group and its three consequences

The group is $U(1)_{\mathrm{em}}$, its irreducible representations are one-dimensional, and a representation is a single rational number in units of the charge quantum: the field of charge $Q_f$ transforms as $\psi_f\mapsto e^{2\pi iQ_f\theta/h}\psi_f$ under the phase $e^{2\pi i\theta/h}$. Three consequences follow: the structure constants vanish, so there is no adjoint representation and no adjoint trace; the field strength is $F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu$ with no commutator; and the gauge field is neutral, so the photon does not carry the charge it mediates. The photon is the connection and the fermions are its charged modules; the connection is not a module, entering only through its curvature.

### 3. The dimension-four list and its count

Six structures are counted once each. The curvature $F_{\mu\nu}F_{\mu\nu}$ is one, its coefficient fixed by the normalisation of $A_\mu$ so it carries no parameter: the residue of the field rescaling is the charge, counted at the vertex, and the $-$ sign makes the energy positive. The kinetic term $\bar\psi_f i\gamma_\mu D_\mu\psi_f$ is one per species, its coefficient fixed by the normalisation of $\psi_f$, and its derivative contains the charge. The mass $\bar\psi_f\psi_f$ is one per species with coefficient $m_f$, so nine charged species give nine masses; it is the only term pairing the chiralities, and the reason the free fermion's helicities are not separately conserved. Three scalar structures follow: the kinetic $(D_\mu\Xi)^{\natural}(D_\mu\Xi)$, the mass $\Xi^{\natural}\Xi$ and the quartic $\bigl(\mathrm{Sc}(\Xi^{\natural}\Xi)\bigr)^{2}$, written with the scalar part because the singlet's only invariant quartic is the square of its norm, carrying $m_0$ and $\varpi_{\mathrm{cpl}}$. The count is thus one curvature, $N_f$ kinetic terms, $N_f$ masses and three scalar terms — $2N_f+4$ structures — with $N_f$ masses, $m_0$, $\varpi_{\mathrm{cpl}}$ and $ϙ$ as parameters, $N_f+3$ numbers, twelve for $N_f=9$ with the scalar and ten after the rotation.

### 4. The vertex is the derivative expanded

With the charge matrix inserted, the one derivative separates the free kinetic term from the whole interaction,
$$
\bar\psi_f\,i\gamma_\mu D_\mu\psi_f
=\bar\psi_f\,i\gamma_\mu\partial_\mu\psi_f
-\frac{2\pi ϙ}{h}\bar\psi_f\gamma_\mu A_\mu Q_f\psi_f ,
$$
so the vertex's coefficient is $\frac{2\piϙ}{h}Q_f$, its sign fixed by the sign inside the derivative, a three-point structure. The scalar's derivative is the same, but its square contributes two structures:
$$
(D_\mu\Xi)^{\natural}(D_\mu\Xi)
=(\partial_\mu\Xi)^{\natural}(\partial_\mu\Xi)
+\frac{2\piϙ}{h}A_\mu\bigl[\Xi^{\natural}i\overleftrightarrow{\partial}_\mu\Xi\bigr]
+\Bigl(\frac{2\piϙ}{h}\Bigr)^{2}A_\mu A_\mu\,\Xi^{\natural}\Xi ,
$$
with $\Xi^{\natural}i\overleftrightarrow{\partial}_\mu\Xi=\Xi^{\natural}i\partial_\mu\Xi-(\partial_\mu\Xi^{\natural})i\Xi$; the middle term is the scalar's three-point vertex, with a momentum factor where the fermion's has none, and the last is the seagull, a four-point structure with two photons and no derivative. The seagull is not a new row: it is the second-order term of one expansion, its coefficient fixed by the vertex's and carrying no independent parameter — counting it separately is counting the Taylor series' second term as a new function. The fermion has no seagull because its vertex carries no momentum factor, so $\bar\psi\gamma A\gamma A\psi$ is dimension six and outside the list.

### 5. Forbidden terms and the ledger

The group forbids the $AA$ vertex (the structure constants vanish), $F^{3}$ (three abelian strengths trace to zero), a photon mass $A_\mu A_\mu$ (it breaks the local phase) and a separate axial coupling (a parity-odd vertex requires a gauged axial current, and the group is vector-like). The truncation forbids $F^{4}$ and $(F\tilde F)^{2}$ at dimension eight — the Euler–Heisenberg structures, loop-induced — the four-fermion operators at six, $\bar\psi\sigma_{\mu\nu}F_{\mu\nu}\psi$ at five and the scalar's $\Xi^{6}$, $|\Xi|^{6}$ at six. $F\tilde F$ is the one term that is neither: gauge and Lorentz invariant and dimension four, so the group does not forbid it, but it is the total derivative $\partial_\mu(\epsilon_{\mu\nu\rho\sigma}A_\nu F_{\rho\sigma})$, contributes nothing to the equations of motion, and its coefficient is the $\theta$ angle the projection omits. The category keeps twenty rows, $20=1+9+1+9$ — curvature, nine charged kinetic terms, one abelian vertex, nine charged masses — with ten parameters, nine masses and one charge. The dimensions say why: $[A_{\imath}]=1$, $[\psi_f]=\tfrac32$, $[\Xi]=1$, $[\partial_{\imath}]=1$, $[F_{\imath\jmath}]=2$, so every row totals four; the fermion's half-integer dimension is why its list is two rows long and why $(\bar\psi\psi)^{2}$ sits at six. The composites are the same arithmetic: $uud$ gives $\tfrac23+\tfrac23-\tfrac13=+1$ and $udd$ gives $0$.

## What the Article Does Not Claim

- It does not write the coefficients into an action or vary anything; the density slot does both.
- It does not derive the content from the Standard Model: the projection deletes row by row, and this article takes the survivors.
- It does not compute a loop coefficient or an effective operator; those belong to the effective theory.
- It does not fix $ϙ$'s value, nor admit a flavour-changing coupling, because $Q$ is diagonal and the photon neutral.
- It does not establish that the bound states exist: with no confining dynamics, the composite table is a consistency check on the charges.

## Five-Sentence Summary

1. The content is one massless photon, one Dirac field per charged fermion and an optional charged singlet, with no $A_\mu A_\mu$ row.
2. The group is $U(1)_{\mathrm{em}}$, every representation is one-dimensional, and the vanishing structure constants remove the adjoint, the self-coupling and the $AA$ vertex at once.
3. The dimension-four list is the curvature, one kinetic term and one mass per species and three scalar terms: $2N_f+4$ structures carrying $N_f+3$ parameters, twelve before the rotation and ten after.
4. The vertex is the one derivative expanded, with coefficient $\frac{2\piϙ}{h}Q_f$, and the scalar's seagull follows with coefficient $(\frac{2\piϙ}{h})^{2}$ and no independent parameter.
5. $F\tilde F$ is a total derivative with an omitted $\theta$, and twenty display rows survive with every absence named.

## One-Sentence Version

One massless photon, the charged Dirac fields and an optional charged singlet, under a group whose structure constants vanish, give a six-structure dimension-four list whose one vertex is a derivative expanded and whose every other term is excluded by the group or by the truncation.

## What This Simplification Omits

- The conventions preamble, the checks list, the free-layer deletion, the notation table and the further reading.

Kept: the content table; the one-dimensional representations and their three consequences; the six structures with the $2N_f+4$, $N_f+3$ counts; both expansions of the derivative, with the vertex and the seagull; the forbidden list with the $F\tilde F$ exception; and the twenty-row ledger with the dimensions.
