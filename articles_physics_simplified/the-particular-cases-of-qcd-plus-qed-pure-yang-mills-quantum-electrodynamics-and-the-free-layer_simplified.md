# __The Particular Cases of QCD+QED: Pure Yang–Mills, Quantum Electrodynamics and the Free Layer (simplified)__

----> <a href="../articles_physics/the-particular-cases-of-qcd-plus-qed-pure-yang-mills-quantum-electrodynamics-and-the-free-layer.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** QCD+QED contains three distinguished sub-cases: pure Yang–Mills (8 gluons, 0 fermions, 2 parameters, $b_0=11$), the QED case (1 photon, 9 charged species, 10 parameters, $b_{\mathrm{em}}>0$), and the free layer (9 free gauge fields, 9 free fermions, only the nine masses).

## The Load-Bearing Ideas

### 1. The table
| Case | Gauge fields | Fermion species | Parameters | Beta coefficients |
|---|---:|---:|---|---|
| Full QCD+QED | 9 | 9 charged | 12 | $b_0=7$, $b_{\mathrm{em}}=\tfrac{32}{3}$ |
| Pure Yang–Mills | 8 | 0 | 2 ($g_s,\theta$) | $b_0=11$ |
| QED case | 1 | 9 charged | 10 ($e$, 9 masses) | $b_{\mathrm{em}}=\tfrac{32}{3}$ (with $N_c=3$) |
| Free layer | 9 | 9 charged | 9 masses | $0$, $0$ |

### 2. Pure Yang–Mills
$$
\mathcal L_{\mathrm{YM}}=-\frac14G_{a,\imath\jmath}G_{a,\imath\jmath}
+\frac{\theta_{\mathrm{QCD}}g_s^2}{32\pi^2}G_{a}\tilde G_{a}.
$$
No quarks, no photon, no charged leptons; two parameters $g_s,\theta_{\mathrm{QCD}}$. $b_0=\tfrac{11}{3}C_A=11>0$ (maximal asymptotic freedom for $\mathrm{SU}(3)$); confinement with glueballs; $\mathbb Z_3$ deconfinement transition; instantons and theta vacuum; no chiral symmetry or chiral condensate; no axial anomaly (no quarks); $\Lambda_{\mathrm{YM}}$ generated from $g_s$.

### 3. The QED case
$$
\mathcal L_{\mathrm{QED}}
=-\frac14F_{\imath\jmath}F_{\imath\jmath}
+\sum_{i=1}^9\bar\psi_i(\mathbf D_\partial-eQ_i\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath} A_{\imath}-m_i)\psi_i.
$$
One photon, nine charged Dirac species (six quark flavours, three charged leptons), ten parameters $e$ and nine masses; no theta (no abelian instantons). Colour may remain as an ungauged $N_c=3$ degeneracy: then $\sum N_cQ_\psi^2=8$ and $b_{\mathrm{em}}=\tfrac{32}{3}$; if quarks are colour singlets ($N_c=1$), the total is $\tfrac{14}{3}$ and $b_{\mathrm{em}}=\tfrac{56}{9}$. Screening, Ward transversality, Euler–Heisenberg below $m_e$, pair plasma at finite $T$; no confinement, no colour interaction, no theta.

### 4. The free layer
With $g_s=e=0$:
$$
\mathcal L_{\mathrm{free}}
=-\frac14\sum_a(\partial_{\imath} G_{a,\jmath}-\partial_{\jmath} G_{a,\imath})^2
-\frac14F_{\imath\jmath}F_{\imath\jmath}
+\sum_{i=1}^9\bar\psi_i(\mathbf D_\partial-m_i)\psi_i.
$$
9 massless free vectors (18 states) and 9 massive free Dirac fermions (36 states); only the nine masses are parameters; no interactions, no anomalies, no theta, no confinement, no running. It is the $O(e^0g_s^0)$ benchmark of perturbation theory.

### 5. Checks
Ward identities and transversality in the QED case; pure Yang–Mills has no fermion loops; parameter counts: 2, 10, 9 vs 12 for the full category; the quenched and theta-zero cases complete the set in the companion article.


### 6. Additional review points
- Pure Yang–Mills keeps eight gluons, $g_s$, and theta; it has $b_0=11$ and no fermions or axial anomaly.
- The QED case keeps the photon and all nine charged Dirac species with $e$ and nine masses; the photon self-energy is transverse and there is no confinement.
- The free layer sets both couplings to zero and keeps only the nine masses plus free massless vectors and massive Dirac fields.
- The quenched case removes closed fermion loops, changing beta coefficients and breaking full unitarity; the theta-zero case sets theta to zero.
- Deleting fields differs from taking a coupling to zero; the table records which operation produces each case.

### Why this article is longer than a bare definition

The full article tabulates each sub-case with its field content, parameters, beta coefficient, and anomaly inventory, and distinguishes field deletion from coupling limits.


### 7. Key checks and limits

**Derivation snapshot.** The sub-cases are related by two operations: deleting a field row and setting a coupling to zero. Pure Yang–Mills deletes the photon, all nine fermions, and the electric coupling, leaving eight gluons, $g_s$, and theta; its beta coefficient is $b_0=\tfrac{11}{3}C_A=11$ and it has no axial anomaly because no fermion carries chiral charge.

**Counting check.** Pure Yang–Mills: 8 gauge fields, 0 fermions, 2 parameters, $b_0=11$. QED case: 1 gauge field, 9 charged Dirac species, 10 parameters. Free layer: 9 massless vectors, 9 massive Dirac species, 9 masses and no coupling. Quenched: fermion loops removed; theta-zero: theta set to zero.

**Limit check.** Setting $g_s=0$ in the QED case changes nothing about the photon; setting $e=0$ in pure Yang–Mills is the same theory; setting both to zero gives the free layer. Deleting the photon and leptons from the full category gives pure QCD, not pure Yang–Mills, because the quarks remain.


**Place in the category.** The cases are developed in The Pure Yang–Mills Case, The Quantum Electrodynamics Case, The Free Layer, and The Quenched and Theta-Zero Cases. The neighbouring theory map is in The Neighbouring Objects. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
Pure Yang–Mills has eight gluons, no fermions and two parameters, with $b_0=11$, confinement and a theta vacuum. The QED case has one photon and nine charged species, ten parameters, no theta and a positive $b_{\mathrm{em}}$ (with colour multiplicity $N_c=3$ or set to one). The free layer has nine free gauge fields and nine free massive fermions, with only the nine masses as parameters. These sub-cases are obtained by deleting fields and switching off couplings from QCD+QED. The full category combines them with $b_0=7$, $b_{\mathrm{em}}=32/3$ and twelve parameters.

## The One-Sentence Version
Pure Yang–Mills, the QED case and the free layer exhaust the field-deletion limits of QCD+QED, with parameter counts 2, 10 and 9 respectively.

## What This Simplification Omits
The detailed glueball and deconfinement discussion, the Euler–Heisenberg and positronium remarks, the full free-layer state count derivation, and the table notes on the quenched/theta-zero cases are compressed. The full article gives the checks.
