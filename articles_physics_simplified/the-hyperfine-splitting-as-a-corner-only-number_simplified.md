# __The Hyperfine Splitting as a Corner-Only Number (simplified)__

----> <a href="../articles_physics/the-hyperfine-splitting-as-a-corner-only-number.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The hyperfine splitting is a short-distance spin–spin observable, not a parameter: $\tfrac{7}{12}m_e(2\pi\alpha_u)^{4}$ for positronium and $\tfrac{32\pi\alpha_s}{9m_Q^2}|\Xi_{\mathrm{wfn}}(0)|^2$ for quarkonium, derived in the non-relativistic corner from $2\pi\alpha_u$, $\alpha_s$, the masses and the wavefunction at the origin.

## The Load-Bearing Ideas

### 1. Hyperfine contact interaction
For two spin-$\tfrac12$ particles with magnetic moments, the Fermi contact spin–spin potential is
$$
V_{\mathrm{hf}}(\mathbf r)
=\frac{2\pi}{3}\frac{g_1g_2Q_1Q_22\pi\alpha_u}{m_1m_2}\mathbf S_1\cdot\mathbf S_2\,\delta^3(\mathbf r)
+\text{tensor/spin-orbit},
$$
with matrix element
$$
\Delta E_{\mathrm{hf}}
=\frac{8\pi}{3}\frac{g_1g_2Q_1Q_22\pi\alpha_u}{m_1m_2}
\langle\mathbf S_1\cdot\mathbf S_2\rangle|\Xi_{\mathrm{wfn}}(0)|^2.
$$
For quarks the colour factor $\mathbf T_1\cdot\mathbf T_2$ replaces $Q_1Q_2$; in the singlet it equals $-C_F=-4/3$, giving
$$
V_{\mathrm{hf},\mathrm{colour}}
=\frac{8\pi\alpha_s}{3m_Q^2}\mathbf S_1\cdot\mathbf S_2\,\mathbf T_1\cdot\mathbf T_2\,\delta^3(\mathbf r).
$$

### 2. Positronium
With $\mu=m_e/2$, $|\Xi_{\mathrm{wfn}}(0)|^2=(m_e2\pi\alpha_u/2)^3/\pi$, and spin difference $\langle\mathbf S_1\cdot\mathbf S_2\rangle_{\mathrm{triplet}}-\langle\cdot\rangle_{\mathrm{singlet}}=1$,
$$
\Delta E_{\mathrm{hfs},\mathrm{Ps}}
=\frac{7}{12}m_e(2\pi\alpha_u)^{4}
\simeq2.7448\times10^{-32}
\quad(\Delta\nu\,t_P\simeq2.7448\times10^{-32}).
$$
The $7/12$ is contact $1/2$ plus one-photon annihilation $1/12$. Para-positronium ($^1S_0$)\to2\gamma$, ortho-positronium ($^3S_1$)\to3\gamma.

### 3. Heavy quarkonium
With Coulomb wavefunction
$$
|\Xi_{\mathrm{wfn}}(0)|^2=\frac{(\mu C_F\alpha_s)^3}{\pi}
=\frac{1}{\pi}\left(\frac{2m_Q\alpha_s}{3}\right)^3
\quad(C_F=4/3),
$$
the leading splitting is
$$
\Delta M_{\mathrm{hfs}}
=\frac{32\pi\alpha_s}{9m_Q^2}|\Xi_{\mathrm{wfn}}(0)|^2
=\frac{256}{243}m_Q\alpha_s^4
\simeq1.05\,m_Q\alpha_s^4.
$$
For charm ($m_c\simeq4.2479\times10^{-20}$, $\alpha_s\sim0.3$–$0.4$) this gives $\sim10^{-22}$; the physical $J/\Xi_{\mathrm{wfn}}$–$\eta_c$ is $\simeq3.8231\times10^{-21}$ after confining/relativistic corrections. Bottomonium ($\Upsilon$–$\eta_b$) is smaller. Light-hadron splittings (e.g. $\rho$–$\pi\simeq2.0586\times10^{-20}$) are non-perturbative, not corner-computable.

### 4. Why corner-only
The theory still has 12 parameters; the splitting is not among them. It is a derived observable requiring the short-distance/non-relativistic expansion and the wavefunction at the origin (non-perturbative in general). It is not needed for renormalisability, unitarity or anomaly cancellation. Higher-order corrections enter at relative $O(2\pi\alpha_u)$ (positronium) or via relativistic/confining effects (quarkonium).

### 5. Absence of weak contributions
No $Z$-exchange, $W$-exchange, Higgs or neutrino loop contributes; only colour and electromagnetic contact interactions appear.


### 6. Additional review points
- Hyperfine splitting is the spin-triplet minus spin-singlet energy difference, derived from the short-distance spin–spin interaction.
- In positronium the leading splitting is $\tfrac{7}{12}m_e(2\pi\alpha_u)^{4}$.
- In heavy quarkonium the leading splitting is $\tfrac{32\pi\alpha_s}{9m_Q^2}|\Xi_{\mathrm{wfn}}(0)|^2$, with the wave function at the origin from the short-distance Coulomb potential.
- The splitting is not a Lagrangian parameter; it is a derived number that can be used to extract $\alpha_s$ or a quark mass.
- With the weak, scalar, and neutrino sectors deleted, only colour and electromagnetic hyperfine contributions are present.

### Why this article is longer than a bare definition

The full article derives the spin–spin contact interaction, evaluates the positronium and quarkonium splittings, explains the dependence on the wave function at the origin, and stresses that the splitting is a derived corner observable rather than an input parameter.


### 7. Key checks and limits

**Derivation snapshot.** The spin–spin interaction between two magnetic moments plus the Darwin/Fermi contact term gives a potential proportional to $\boldsymbol\sigma_1\cdot\boldsymbol\sigma_2$ times a delta function at the origin. Taking the expectation value in the non-relativistic Coulomb wave function yields the splitting between triplet ($S=1$) and singlet ($S=0$) states.

**Counting check.** Positronium hyperfine splitting at leading order is $\tfrac{7}{12}m_e(2\pi\alpha_u)^{4}$; quarkonium is $\tfrac{32\pi\alpha_s}{9m_Q^2}|\Xi_{\mathrm{wfn}}(0)|^2$. Both are derived from the short-distance spin–spin potential and wave function, not parameters of the density.

**Limit check.** Set $2\pi\alpha_u=0$: the positronium hyperfine splitting vanishes. Set $\alpha_s=0$: the quarkonium hyperfine splitting vanishes and the colour Coulomb wave function is undefined in the confined theory. The absence of weak interactions removes any weak hyperfine term in both.


**Place in the category.** The splitting uses The Non-Relativistic Corner and The Colour–Coulomb Potential. It is a corner-only observable in the sense of The Applications of QCD+QED. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
The hyperfine splitting is the short-distance spin–spin energy difference between triplet and singlet bound states. In positronium it is $\tfrac{7}{12}m_e(2\pi\alpha_u)^{4}\simeq2.7448\times10^{-32}$ ($\Delta\nu\,t_P=2.7448\times10^{-32}$), from the contact term plus one-photon annihilation. In heavy quarkonium the leading formula is $\Delta M=\tfrac{32\pi\alpha_s}{9m_Q^2}|\Xi_{\mathrm{wfn}}(0)|^2$, which in the Coulombic approximation becomes $\tfrac{256}{243}m_Q\alpha_s^4$ with $C_F=4/3$. It is a derived corner number, not a parameter, and does not affect renormalisability or anomaly cancellation. No weak or neutrino contribution exists.

## The One-Sentence Version
Hyperfine splitting is a derived short-distance spin–spin number — $\tfrac{7}{12}m_e(2\pi\alpha_u)^{4}$ for positronium and $\tfrac{32\pi\alpha_s}{9m_Q^2}|\Xi_{\mathrm{wfn}}(0)|^2$ for quarkonium — not a parameter of QCD+QED.

## What This Simplification Omits
The detailed magnetic dipole/Darwin potential derivation, the separation of contact and annihilation terms, the light-hadron non-perturbative discussion, and the table of splittings are compressed. The full article gives the checks.
