# __The QCD+QED Fluid: The Gluon, Quark, Photon and Charged-Lepton Charts and the Multi-Fluid Rule (simplified)__

----> <a href="../articles_physics/the-qcd-plus-qed-fluid-the-gluon-quark-photon-and-charged-lepton-charts-and-the-multi-fluid-rule.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The QCD+QED fluid is a multi-fluid system with four charts — gluon, quark, photon and charged lepton — whose summed stress-energy and summed electric current are conserved, whose colour current is covariantly conserved with the gluon field, and with no scalar, weak or neutrino chart.

## The Load-Bearing Ideas

### 1. The four charts
| Chart | Fields | Spin | Colour | Charge | Currents |
|---|---|---|---|---|---|
| Gluon | 8 gauge fields | 1 | adjoint | 0 | colour |
| Quark | 6 Dirac flavours (+ antiparticles) | 1/2 | triplet | $+\tfrac23,-\tfrac13$ | colour, electric, quark number |
| Photon | 1 gauge field | 1 | singlet | 0 | electric |
| Charged lepton | 3 Dirac species (+ antiparticles) | 1/2 | singlet | $-1$ | electric, lepton number |

No scalar, weak ($W,Z$) or neutrino chart exists.

### 2. Total stress-energy and currents
$$
T_{\imath\jmath}=T_{\text{gluon},\imath\jmath}+T_{\text{quark},\imath\jmath}+T_{\text{photon},\imath\jmath}+T_{\text{lepton},\imath\jmath},
\qquad \partial_{\imath} T_{\imath\jmath}=0.
$$
The electric current is
$$
J_{\mathrm{em},\imath}=\sum_fQ_f\bar q_f\mathbf{g}_{\imath} q_f+\sum_\alpha Q_\alpha\bar\ell_\alpha\mathbf{g}_{\imath}\ell_\alpha,
\qquad \partial_{\imath} J_{\mathrm{em},\imath}=0,
$$
with $Q_g=Q_\gamma=0$. The colour current $J_{a,\imath}=\sum_f\bar q_f\mathbf{g}_{\imath} T_{a} q_f$ satisfies $D_{\imath} J_{a,\imath}=0$ together with the gluon field; it is not a globally conserved total because gluons carry colour and only colour-singlet asymptotic states exist. Quark number and total lepton number are conserved non-gauged currents.

### 3. The multi-fluid rule
1. Add the stress-energy tensors: each chart exchanges energy-momentum through $g_s$ and $e$, and only the sum is conserved.
2. Add the currents: the photon couples with $e$ to the summed quark + lepton electric current; the gluon couples with $g_s$ to the quark colour current; there is no direct photon–gluon mixing.
3. Give each chart its own distribution function and flow velocity; collisions redistribute energy-momentum and charge while totals are conserved.
4. Couplings are fixed by the charges: $eQ_i$ and $g_sT_{a}$, with no new fluid parameter.
5. No chart for deleted fields.

### 4. Kinetic description and perfect-fluid limit
For each species, $p_{\imath}\partial_{\imath} f_i+C_i[f]=S_i[f_g,f_q,f_\gamma,f_\ell]$, with moments giving $T_{i,\imath\jmath}$ and $J_{i,\imath}$. In local equilibrium with common temperature and chemical potentials,
$$
T_{\imath\jmath}=(\varepsilon+p)u_{\imath} u_{\jmath}-pg_{\imath\jmath},
$$
with $\varepsilon,p$ summed over charts and $J_{\mathrm{em},\imath}=\sum_i q_i n_i u_{\imath}$ in the common rest frame.

### 5. Checks
Total electric charge and total energy-momentum are conserved; colour is covariantly conserved locally; the coupling matrix $Q_g=Q_\gamma=0$, $Q_q\in\{+\tfrac23,-\tfrac13\}$, $Q_\ell=-1$ exhausts the electric couplings.


### 6. Additional review points
- The total stress tensor is the sum of gluon, quark, photon, and charged-lepton pieces, and it is conserved as a whole.
- Each component exchanges energy and momentum through its gauge interaction; the quark participates in both colour and electric exchanges.
- Conserved charges are net electric charge and net quark flavour numbers when no weak conversion is present.
- Below $\Lambda_{\mathrm{QCD}}$, coloured components hadronise into colour-singlet hadrons while photon and lepton components remain an electromagnetic fluid.
- Colour neutrality is imposed on the total physical state; the multi-fluid exchange terms are fixed by the gauge currents.

### Why this article is longer than a bare definition

The full article writes the component stress tensors and exchange terms, derives total conservation, discusses the hot and confined fluid regimes, and explains the constraints from colour neutrality and charge conservation.


### 7. Key checks and limits

**Derivation snapshot.** The total stress tensor is the sum of the gauge-field and fermion contributions; the divergence of each component's stress tensor equals the force density it receives from the other components, and the sum of the force densities vanishes by the field equations, so the total is conserved. A gluon–quark fluid exchanges energy and momentum through the colour interaction; a photon–charged-lepton fluid exchanges through the electromagnetic interaction; the quark participates in both exchanges because it carries both colour and electric charge.

**Counting check.** The total stress tensor is the sum of gauge and fermion pieces, and its conservation follows from the field equations; the quark appears in both the colour and electric currents, while the photon does not enter the colour current.

**Limit check.** Set the colour coupling to zero: the gluon and quark fluids decouple from the colour exchange, leaving a QED fluid of charged species plus a free colour multiplicity. Set the electric coupling to zero: the photon and lepton fluids decouple, leaving the colour fluid.


**Place in the category.** The fluid equations follow from The Field Equation and are applied in The Thermodynamics of QCD+QED and The Photon Gas and the Pair Plasma. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
The fluid has gluon, quark, photon and charged-lepton charts, each with its own stress-energy tensor and currents. The sum of the stress-energy tensors is conserved, and the sum of quark and lepton electric currents is conserved and sources the photon. The colour current is covariantly conserved together with the gluon field and has no global conserved total. Each chart may have its own flow velocity, with interactions redistributing energy and charge; in equilibrium they merge into a perfect fluid with summed $\varepsilon$ and $p$. No scalar, weak or neutrino chart is present.

## The One-Sentence Version
Four charts (gluon, quark, photon, charged lepton) combine by adding stress-energy and electric current, with colour current covariantly conserved and no scalar, weak or neutrino chart.

## What This Simplification Omits
The explicit stress-energy expressions, the distribution-function Boltzmann equations, the colour-fluid discussion, and the detailed absence checks are compressed. The full article states the equations and the checks.
