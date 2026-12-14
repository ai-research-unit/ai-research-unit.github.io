# __The Quenched and Theta-Zero Cases: One Fermion Loop Removed and CP-Conserving QCD+QED (simplified)__

----> <a href="../articles_physics/the-quenched-and-theta-zero-cases-one-fermion-loop-removed-and-cp-conserving-qcd-plus-qed.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The quenched case removes closed fermion loops (giving $b_0=11$ and losing unitarity); the theta-zero case sets $\theta_{\mathrm{QCD}}=0$ (giving CP-conserving QCD+QED with eleven parameters and no axion).

## The Load-Bearing Ideas

### 1. The quenched case
Set the fermion determinant to one (remove closed sea-quark loops) while keeping valence quarks in external fields. Then:
$$
b_0^{\mathrm{quenched}}=11-\frac23N_{\mathrm{sea}}=11,
$$
the pure Yang–Mills value. In the photon sector, removing quark loops subtracts $5$ from $\sum_\psi N_cQ_\psi^2=8$:
- if lepton loops are retained, sum $=3$, $b_{\mathrm{em}}=\tfrac43\cdot3=4$;
- if all closed fermion loops are removed, $b_{\mathrm{em}}=0$;
- if only one specified loop is removed (e.g. the top quark), the changes are additive per species: $\Delta b_0=+\tfrac23$, $\Delta b_{\mathrm{em}}=-\tfrac{16}{9}$; removing a charged lepton changes $b_{\mathrm{em}}$ by $-\tfrac43$ only.
The quenched approximation is non-unitary (optical theorem violated; negative probabilities possible where a closed fermion loop is needed). It is a computational approximation, not a coupling limit.

### 2. The theta-zero case
Set $\theta_{\mathrm{QCD}}=0$:
$$
\mathcal L_{\theta=0}=\mathcal L_{\mathrm{QCD+QED}}\big|_{\theta_{\mathrm{QCD}}=0}.
$$
The parameter count drops from 12 to 11 ($g_s$, $e$, nine masses). With real positive masses, $\bar\theta=0$. Since the category has no CKM matrix, this is a CP-conserving theory: no strong CP-odd source, no permanent electric dipole moment from $\theta$, no theta-dependent vacuum energy. Instantons still exist and the topological susceptibility is nonzero, but the theta vacuum is CP-symmetric; the axial anomaly, confinement, chiral perturbation theory and the Wess–Zumino–Witten term are unaffected. No axion is introduced.

### 3. Comparison table
| Case | Parameters | $b_0$ | $b_{\mathrm{em}}$ | Unitary? | CP |
|---|---:|---:|---:|---|---|
| Full QCD+QED | 12 | 7 | $32/3$ | yes | θ source |
| Quenched | 12 | 11 | 4 or 0 | no | θ source |
| Theta-zero | 11 | 7 | $32/3$ | yes | CP-conserving |

### 4. What remains and what is lost
Theta-zero loses only the theta parameter and its CP-odd effects; instantons, anomaly, confinement and anomaly matching remain. Quenched loses all closed-loop screening and unitarity but retains valence-quark dynamics and confinement.

### 5. Absence checks
No weak, scalar or neutrino content in either case; no axion in the theta-zero case; no CKM phase to provide CP violation.


### 6. Additional review points
- Quenching sets the fermion determinant to one, keeping valence fermions but removing closed fermion loops.
- The quenched running coefficient loses the quark-loop term, giving $b_0=11$ with no active quark loops, and the photon vacuum polarisation loses fermion loops.
- Quenching violates unitarity and is an approximation, not a consistent quantum theory.
- Setting $\theta_{\mathrm{QCD}}=0$ leaves eleven parameters, makes the density CP-conserving, and removes the strong CP-odd source.
- Instantons still exist at theta zero; the axial anomaly is unchanged because it is independent of theta.

### Why this article is longer than a bare definition

The full article derives the quenched determinant and its effect on the beta functions and photon polarisation, explains the unitarity violation, and distinguishes setting theta to zero from removing the anomaly or the instanton configurations.


### 7. Key checks and limits

**Derivation snapshot.** In the path integral the fermion determinant gives the weight of closed quark and lepton loops. Quenching replaces it by a constant, so the fermion propagator is still present on valence lines but no virtual fermion loop can close; consequently the gluon self-energy loses its $N_f$ quark-loop contribution and $b_0$ becomes $11$ instead of $7$ with six active quarks, and the photon self-energy loses the quark and lepton vacuum polarisation.

**Counting check.** Quenching sets the fermion determinant to one: valence fermion lines remain, closed loops disappear, $b_0\to11$ and the photon vacuum polarisation loses fermion loops; unitarity fails. Theta-zero sets $\theta_{\mathrm{QCD}}=0$: eleven parameters, CP-conserving, instantons remain.

**Limit check.** In the full theory with six active quarks, $b_0=7$; the quenched limit raises it to $11$. In the theta-zero case, the axial anomaly is unchanged because it does not depend on the value of theta; only the CP-odd topological source is removed.


**Place in the category.** The quenched and theta-zero cases complete The Particular Cases of QCD+QED. The beta coefficients are in The One-Loop Coefficient, and the theta physics is in The Angle the Classical Limit Cannot See. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
Quenching sets the fermion determinant to one, giving $b_0=11$ and removing the quark contribution to the photon vacuum polarisation, with $b_{\mathrm{em}}=4$ if lepton loops remain or $0$ if all loops are removed. The quenched approximation violates unitarity and is not a coupling limit. The theta-zero case sets $\theta_{\mathrm{QCD}}=0$, leaving eleven parameters and a CP-conserving theory with intact instantons and anomaly. The missing theta-angle effects include CP-odd observables such as a permanent electric dipole moment. Neither case adds an axion, weak sector, scalar or CKM phase.

## The One-Sentence Version
Quenching removes closed fermion loops and unitarity, giving $b_0=11$, while setting $\theta_{\mathrm{QCD}}=0$ gives a CP-conserving eleven-parameter theory without an axion.

## What This Simplification Omits
The detailed path-integral determinant discussion, the quenched chiral logarithm and $\eta'$ artefacts, the list of theta-dependent observables, and the per-species additive bookkeeping are compressed. The full article states the table and the checks.
