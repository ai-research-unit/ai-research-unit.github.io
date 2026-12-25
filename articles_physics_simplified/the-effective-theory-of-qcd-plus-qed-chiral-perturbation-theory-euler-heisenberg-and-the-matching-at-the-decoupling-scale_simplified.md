# __The Effective Theory of QCD+QED: Chiral Perturbation Theory, Euler–Heisenberg and the Matching at the Decoupling Scale (simplified)__

----> <a href="../articles_physics/the-effective-theory-of-qcd-plus-qed-chiral-perturbation-theory-euler-heisenberg-and-the-matching-at-the-decoupling-scale.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Below $\Lambda_{\mathrm{QCD}}$, QCD+QED becomes chiral perturbation theory for mesons with the photon as an external gauge field; below $m_e$ the photon becomes the Euler–Heisenberg effective theory; heavy fermions are integrated out at their masses with matching conditions.

## The Load-Bearing Ideas

### 1. Chiral perturbation theory with the photon
In the massless three-flavour limit the colour sector has $\mathrm{SU}(3)_L\times\mathrm{SU}(3)_R$ broken to $\mathrm{SU}(3)_V$, giving eight pseudoscalars ($\pi_{\pm},\pi_{0},K_{\pm},K_{0},\bar K_{0},\eta$). With the photon,
$$
\mathcal L_{\chi\mathrm{PT}}^{(2)}
=\frac{f_\pi^2}{4}\mathrm{tr}[D_{\imath} U D_{\imath} U^\dagger]
+\frac{f_\pi^2B_0}{2}\mathrm{tr}[M_q^\dagger U+U^\dagger M_q]+\cdots,
\qquad
D_{\imath} U=\partial_{\imath} U-i e A_{\imath}[Q,U].
$$
Because $Q=\mathrm{diag}(+\tfrac23,-\tfrac13,-\tfrac13)$ is not proportional to the identity, the photon couples to charged pions and kaons and splits electric-charge multiplets. The axial anomaly is carried by the Wess–Zumino–Witten term with the colour factor $N_c=3$:
$$
\mathcal L_{\mathrm{WZW}}\supset\frac{N_ce^2}{48\pi^2f_\pi}\pi_{0}\sum_{\imath,\jmath,\rho,\sigma}\varepsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}.
$$
Validity: momenta/masses well below $\sim4\pi f_\pi\sim3.2676\times10^{-20}$ and below integrated-out heavy-quark masses.

### 2. Integrating out heavy quarks
At each heavy quark mass $m_Q$ the flavour is removed, $\alpha_s$ is matched continuously, and $b_0$ increases by $\tfrac23$ per removed flavour. Loop effects generate higher-dimension operators suppressed by $1/m_Q^2$, such as the dipoles
$$
\frac{C_{f\gamma}}{m_Q}\bar f\sigma_{\imath\jmath}F_{\imath\jmath}f
+\frac{C_{fg}}{m_Q}\bar f\sigma_{\imath\jmath}G_{a,\imath\jmath}T_{a}f.
$$
At one loop in matching, $\alpha_s^{(N_f-1)}=\alpha_s^{(N_f)}+O(\alpha_s^2)$; $2\pi\alpha_u$ also matches across charged thresholds.

### 3. Euler–Heisenberg
Below the electron mass, integrating out the electron gives
$$
\mathcal L_{\mathrm{EH}}
=\frac{2(2\pi\alpha_u)^{2}}{45m_e^4}\left[(E^2-B^2)^2+7(\mathbf E\cdot\mathbf B)^2\right].
$$
This is dimension eight, suppressed by $m_e^{-4}$, and arises from the one-loop electron box. It describes vacuum birefringence, light-by-light scattering and Delbrück scattering. It contains no photon mass term and no electron–photon coupling (the electron is gone).

### 4. Matching chain
| Regime | Theory | Active fields |
|---|---|---|
| $\mu>m_t$ | full QCD+QED | 6 quarks, 3 leptons, gluon, photon |
| $m_t>\mu>m_b$ | $N_f=5$ | 5 quarks, 3 leptons |
| $m_b>\mu>m_c$ | $N_f=4$ | 4 quarks, 3 leptons |
| $m_c>\mu>\Lambda_{\mathrm{QCD}}$ | $N_f=3$ | 3 quarks, 3 leptons |
| $\Lambda_{\mathrm{QCD}}>\mu>m_e$ | $\chi$PT + photon | mesons, photon, leptons |
| $\mu<m_e$ | Euler–Heisenberg | photon only |

Matching at each threshold makes observables continuous; the theta term remains $\theta_{\mathrm{QCD}}$ throughout, with no independent electromagnetic theta angle.

### 5. Absence checks
No scalar, weak boson, neutrino or CKM entry appears at any level of the chain.


### 6. Additional review points
- Below $\Lambda_{\mathrm{QCD}}$, chiral perturbation theory describes colour-singlet mesons with the photon as an external gauge field.
- The charge matrix on light quarks is not proportional to the identity, so electromagnetism breaks vector flavour symmetry and shifts charged-meson masses by $O(2\pi\alpha_u)$.
- Below the electron mass, the electron is integrated out and the photon theory becomes the Euler–Heisenberg effective Lagrangian.
- At each fermion threshold the effective couplings are matched so physical amplitudes are continuous.
- Low-energy constants in the meson theory are non-perturbative inputs; heavy-fermion matching is perturbative when the fermion is heavy compared with the external scale.

### Why this article is longer than a bare definition

The full article derives the chiral symmetry breaking pattern with the photon, writes the Euler–Heisenberg operators, and explains the matching conditions and the division between perturbative heavy-fermion matching and non-perturbative meson inputs.


### 7. Key checks and limits

**Derivation snapshot.** In the massless three-flavour limit the colour sector has chiral symmetry $\mathrm{SU}(3)_L\times\mathrm{SU}(3)_R$, broken spontaneously by the quark condensate to the diagonal vector group and producing eight pseudoscalar mesons. The photon couples through the charge matrix $Q=\mathrm{diag}(+2/3,-1/3,-1/3)$ on the light quarks; because this matrix is not proportional to the identity, electromagnetism breaks the vector flavour symmetry explicitly and gives charged pions and kaons a Coulomb mass shift proportional to $2\pi\alpha_u$.

**Counting check.** Below $\Lambda_{\mathrm{QCD}}$ the degrees of freedom are colour-singlet mesons plus the photon; below $m_e$ the electron is integrated out and the photon Lagrangian gains Euler–Heisenberg operators. The matching conditions ensure continuity at each threshold.

**Limit check.** Set $e=0$: the chiral Lagrangian loses the photon coupling and the charged-meson Coulomb shifts. Set $g_s=0$: the meson sector is absent and the effective theory is the purely electromagnetic Euler–Heisenberg theory below the lepton masses.


**Place in the category.** The matching uses The Threshold Scales and the running of The Running of the Two Couplings. The decoupling corner is The Decoupling Corner. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
Below the QCD scale the category is described by chiral perturbation theory of the pseudoscalar mesons coupled to the photon through $[Q,U]$. The Wess–Zumino–Witten term, fixed by $N_c=3$ and the axial anomaly, gives the $\pi_{0}\gamma\gamma$ coupling. Heavy quarks are integrated out at their masses with continuous $\alpha_s$ matching and suppressed dipole operators. Below the electron mass the photon becomes the Euler–Heisenberg theory with coefficients $\propto(2\pi\alpha_u)^{2}/m_e^4$. No scalar, weak, neutrino or CKM content occurs in any effective description.

## The One-Sentence Version
The effective-theory chain runs from full QCD+QED through heavy-quark thresholds and chiral perturbation theory with the photon to the Euler–Heisenberg photon theory.

## What This Simplification Omits
The chiral power-counting details, the operator matching at higher orders, the list of physical Euler–Heisenberg effects, and the effective-theory table's matching constants are compressed. The full article gives the Lagrangian terms, the matching relations and the checks.
