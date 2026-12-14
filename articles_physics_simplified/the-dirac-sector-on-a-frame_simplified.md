# __The Dirac Sector on a Frame (simplified)__

----> <a href="../articles_physics/the-dirac-sector-on-a-frame.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Dirac field is the only matter in the corpus that sees the frame rather than only the metric, and its frame variation splits into a symmetric part that the dictionary handles unchanged and an antisymmetric part $\Xi$ that is a total divergence — $T_{\mathrm{can},[\imath\jmath]}=-\frac12\sum_c\varepsilon_c\partial_cS_{c\imath\jmath}$, verified to $2.2\times10^{-10}$ — so that antisymmetry carries no charge yet remains the local source of torsion.

**Symbols:** $\tilde\Xi$ the biquaternion-valued spinor in the informational sector $\mathbb B_\Psi$, $\bar{\tilde\Xi}$ its conjugate; $\tilde E_{\Phi,\imath}$ the frame legs with Gram matrix $g_{\imath\jmath}$ and inverse $G_{\imath\jmath}$, $\tilde F_{\Phi,\imath}=G_{\imath\jmath}\tilde E_{\Phi,\jmath}$ the dual frame, $\digamma_{\mathrm{met}}$ the flat metric, $\varepsilon_a$ its signs; $D_{\imath}=\partial_{\imath}+\vec\Gamma_{\imath}$ the derivative with $\vec\Gamma_{\imath}$ the spin connection valued in the six-dimensional Lie subspace; $S_{\mathrm D}$ the Dirac action, $m$ the mass, $|g|=|\det g|$; $T_{\mathrm{can},\imath\jmath}=\frac{i}{2}\bar{\tilde\Xi}\mathbf{g}_{\imath}\partial_{\jmath}\tilde\Xi-\frac{i}{2}(\partial_{\jmath}\bar{\tilde\Xi})\mathbf{g}_{\imath}\tilde\Xi$ the canonical stress, $\mathbf{g}_{\imath}$ the frame basis operators, $S_{c\imath\jmath}=\bar{\tilde\Xi}\mathbf{g}_c\Sigma_{\imath\jmath}\tilde\Xi$ the spin tensor, $\Sigma_{\imath\jmath}=\frac{i}{2}[\mathbf{g}_{\imath},\mathbf{g}_{\jmath}]$; $\Theta_{\mathrm{sym}}$ and $\Xi$ the symmetric and antisymmetric parts of the frame derivative, $E_{\imath a}$ the frame matrix; $k_1,k_2$ wave momenta, $u_{\imath}$ a four-velocity, $\vec\Omega_{\imath}$ the rotor connection's logarithmic derivative, $\tau_{k\jmath}$ the torque.

## The Load-Bearing Ideas

### 1. The Dirac action depends on the frame in three ways, and only one can be antisymmetric

The action is $S_{\mathrm D}[\tilde\Xi;\tilde E_\Phi]=\int d^{4}x\sqrt{|g|}\,\bar{\tilde\Xi}(\tilde F_{\Phi,\imath}D_{\imath}-m)\tilde\Xi$, and its frame dependence is of three kinds at once: through the measure $\sqrt{|g|}$, as for every field; through the dual frame $\tilde F_{\Phi,\imath}=G_{\imath\jmath}\tilde E_{\Phi,\jmath}$, which is the metric entering a first-order operator and so produces a symmetric contribution; and through the connection $\vec\Gamma_{\imath}$, which is not a function of $g$ alone, since local Lorentz invariance fixes the form of the connection's transformation but not the connection itself. So the result has the shape $\delta S_{\mathrm D}/\delta E_{\imath a}=\sqrt{|g|}[\Theta_{\mathrm{sym},\imath\jmath}+\Xi_{\imath\jmath}](E\digamma_{\mathrm{met}})_{\jmath a}$ with $\Theta_{\mathrm{sym}}$ symmetric and $\Xi$ antisymmetric; the dictionary of the first article applies to the symmetric part unchanged, and $\Xi$ is a genuinely new term. And $\Xi$ cannot be dropped by an argument from the count: it is six numbers at a point but it is not the six-dimensional redundancy — the redundancy is the kernel of the frame-to-metric map, while $\Xi$ is a nonzero value on that same index pair, a different six.

### 2. The antisymmetric part is a divergence

For the Dirac field the antisymmetric part of the canonical stress is not an independent object but a total divergence, and the corpus's Belinfante relation states which: $T_{\mathrm{can},[\imath\jmath]}=-\frac12\sum_c\varepsilon_c\partial_cS_{c\imath\jmath}$, with the factor $\frac12$ and the minus sign; the only thing the article adds is the verification. The verification used two plane waves with momenta $k_1=(2.104,1.2,0.8,0.6)$ and $k_2=(1.700,-0.4,1.0,0.9)$, on shell for $m=1$, with random normalised positive-energy spinors, superposed, and the canonical stress computed.

| Quantity | Value |
| --- | --- |
| largest entry of $T_{\mathrm{can}}-T_{\mathrm{can}}^{\mathsf T}$, one plane wave | $4.4\times10^{-16}$ |
| largest entry of $T_{\mathrm{can}}-T_{\mathrm{can}}^{\mathsf T}$, two plane waves | $0.812$ |
| relative error of $T_{\mathrm{can},[\imath\jmath]}=-\frac12\sum_c\varepsilon_c\partial_cS_{c\imath\jmath}$, two plane waves | $2.2\times10^{-10}$ |

The first row is the corpus's "one mode is a dust" and it is exact: a single plane wave's canonical stress is symmetric, so a field of constant spin has no antisymmetric part. The second row is the same statement contrapositively: two waves differ in spin, and the antisymmetry appears at $0.812$. The third row is the relation itself.

### 3. Conserved charge and local density must be separated

A total divergence integrates to a boundary term, which vanishes for a localised field, so $\int d^{3}x\,\Xi_{0\imath}=0$ and the antisymmetric part contributes nothing to the total energy–momentum. But at a point the antisymmetric part is as real as the symmetric one: it is not measurable as a charge, yet it is the source a torsion equation would have, and it does not vanish except for constant spin. That division is the sector's contribution: the frame variation's antisymmetric part exists, is a divergence, carries no charge, and is nevertheless the local source of torsion.

### 4. The spin tensor, the Frenkel condition and the torque

The corpus carries the spin tensor as twenty-four components cut to twelve by the Frenkel condition: $S_{k\imath\jmath}$ is antisymmetric in its last two indices, so $4\times6=24$ components, and the Frenkel condition $\sum_{\imath}\varepsilon_{\imath} S_{k\imath\jmath}u_{\imath}=0$ removes twelve, leaving twelve. On a frame the Frenkel condition is the vanishing of the scalar part of the spin current along the flow, and the spin conservation article derives it as exactly that. The torque is recorded as $\sum_{\imath\in\{x,y,z\}}\partial_{\imath} S_{\Psi,k,k\jmath}=\tau_{k\jmath}$ with $\tau_{k\jmath}=\frac12(\sum_\rho\varepsilon_\rho\Omega_{k\rho}S_{\rho\jmath}-\sum_\rho\varepsilon_\rho\Omega_{\jmath\rho}S_{\rho k})$, $\vec\Omega_{\imath}$ the rotor connection's logarithmic derivative; its kernel is the connection along the spin, so for a rotor turning about the spin axis the torque vanishes and for any other axis it does not. The link: the torque is the antisymmetric object that balances the divergence of the spin current, and the frame variation's antisymmetric part is the same object read from the other side.

### 5. What is established and what is left open

Established: the action's three dependencies, of which only the connection can produce an antisymmetric variation; the divergence relation verified to $2.2\times10^{-10}$ with the corpus's factor and sign; its vanishing for constant spin at $4.4\times10^{-16}$ and its value $0.812$ for a two-wave superposition; and its charge-free but locally real character. Left open: the connection — $\vec\Gamma_{\imath}$, equivalently $\vec\Omega_{\imath}$, is not determined by the matter action's stationarity, and the sector gives the form of $\Xi$ but not the value of the connection; the coefficient — whether the torsional coupling of the corpus's spin tensor reproduces $\Xi$ with a coefficient fixed by the Dirac action's own normalisation is not computed, and that is the quantitative half of the torsion route; and the gravitational side — as everywhere in this section, the first term of the stationary condition is absent.

## What the Article Does Not Claim

It does not claim the antisymmetric part is an independent object: it is a total divergence. It does not claim it carries charge: the integral over a localised field vanishes. It does not claim it is negligible locally: it is the torsion source. It does not claim a single plane wave has an antisymmetric part: it is symmetric to $4.4\times10^{-16}$. It does not claim the spin connection is derived: it is not determined by stationarity. It does not claim the torsional coefficient is computed. It does not claim the gravitational half of the balance exists.

## Five-Sentence Summary

1. The Dirac action sees the frame through the measure, the dual frame and the connection, and only the connection can produce an antisymmetric frame variation.
2. That antisymmetric part is the divergence of the spin tensor, with the corpus's factor one half and its minus sign.
3. It vanishes for one plane wave at $4.4\times10^{-16}$ and reaches $0.812$ for two, with the relation verified to $2.2\times10^{-10}$.
4. Being a divergence it carries no charge, but locally it is real and is what a torsion equation would source.
5. The spin tensor's twenty-four components reduce to twelve under Frenkel, the torque's kernel is the connection along the spin, and the connection's value and the torsional coefficient remain open.

## One-Sentence Version

The Dirac field's frame variation has an antisymmetric part that is a total divergence — charge-free yet locally the torsion source — and that is exactly the sense in which the field sees the frame rather than only the metric.

## What This Simplification Omits

- The transcription of the Belinfante comparison into the corpus's index conventions; the derivation of the Frenkel condition; the notation table and further reading.

Kept: the claim; the symbol list; the three dependencies and the split into symmetric and antisymmetric; the divergence relation with its factor and sign; the verification table with all three numbers and both momenta; the charge-versus-density division; the spin count, Frenkel condition and torque; the open items; every non-claim.
