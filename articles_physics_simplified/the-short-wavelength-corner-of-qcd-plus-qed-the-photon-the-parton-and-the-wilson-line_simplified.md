# __The Short-Wavelength Corner of QCD+QED: The Photon, the Parton and the Wilson Line (simplified)__

----> <a href="../articles_physics/the-short-wavelength-corner-of-qcd-plus-qed-the-photon-the-parton-and-the-wilson-line.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** At $Q\gg\Lambda_{\mathrm{QCD}}$, QCD+QED is asymptotically free quarks and gluons probed by a pointlike photon via one-photon exchange only, with photon splitting into $q\bar q$ at order $2\pi\alpha_u$ and gauge-invariant parton distributions defined with Wilson lines.

## The Load-Bearing Ideas

### 1. The photon as probe
$$
J_{\mathrm{em},\imath}=\sum_fQ_f\bar q_f\mathbf{g}_{\imath} q_f+\sum_\alpha Q_\alpha\bar\ell_\alpha\mathbf{g}_{\imath}\ell_\alpha,
\qquad
\mathcal L_{\mathrm{int}}=-eA_{\imath} J_{\mathrm{em},\imath}.
$$
There is no $Z$ or $W$ exchange and no neutrino probe: the structure functions are purely electromagnetic, coupling through $Q_f^2$ in the cross-section. At high $Q$, $2\pi\alpha_u(Q)$ is small and $\alpha_s(Q)\ll1$ thanks to $b_0=7$.

### 2. Partons and photon splitting
The partons are six quark flavours and the gluon octet; the photon itself has a resolved content
$$
\gamma\to q\bar q,\qquad \gamma\to\ell_{+}\ell_{-},
$$
with splitting functions proportional to $2\pi\alpha_u N_cQ_q^2$. Hard cross-sections factorise:
$$
d\sigma_{\ell H\to\ell X}
=\sum_i\int dx\,f_{i/H}(x,\mu)f_{i/\ell}(y,\mu)\,d\hat\sigma_{\ell i\to\ell i}(Q^2,\mu)+\text{photon-splitting terms}.
$$
PDFs evolve by DGLAP with $\alpha_s(\mu)$ (and $2\pi\alpha_u(\mu)$ for lepton/photon content); jets hadronise with perturbative jet cross-sections and fragmentation functions.

### 3. The Wilson line
Gauge-invariant bilinears need a Wilson line:
$$
\mathcal O_\Gamma(x,y)=\bar q_f(x)\Gamma\mathcal W(x,y)q_f(y),
\qquad
\mathcal W(x,y)=\mathcal P\exp\!\left[i\int_y^x dz_{\imath}\left(g_sT_{a}G_{a,\imath}+eQ_fA_{\imath}\right)\right].
$$
The quark PDF is the matrix element of this bilinear with a light-like Wilson line:
$$
f_{q/H}(x,\mu)=\int\frac{d\xi_{-}}{4\pi}e^{-ixP_{+}\xi_{-}}
\langle H(P)|\bar q(\xi_{-})\Bigl(i\sum_{\imath} n_{\imath} L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\Bigr)\mathcal W(\xi_{-},0)q(0)|H(P)\rangle.
$$
Gluon PDFs use an adjoint Wilson line; the cusp anomalous dimension has colour and electric contributions (the latter suppressed by $2\pi\alpha_u$). For operators of nonzero electric charge the electromagnetic phase is required.

### 4. Absence checks
No $Z$ structure functions, no $W$ charged current, no neutrino probe, no scalar-mediated process; the photon remains massless and non-self-interacting.


### 6. Additional review points
- At $Q\gg\Lambda_{\mathrm{QCD}}$ the colour coupling is small and quarks and gluons behave as point-like partons.
- The photon probes through the electromagnetic current and can also split into a quark–antiquark pair at order $e^2$.
- Gauge-invariant parton densities require a colour Wilson line connecting the quark bilinear; the photon is a colour singlet.
- Hard coefficients are expanded in $\alpha_s(Q)$ and $2\pi\alpha_u(Q)$, while parton distribution functions are non-perturbative and evolved by DGLAP.
- There is no $Z$ or $W$ exchange in this corner; the probe is purely electromagnetic.

### Why this article is longer than a bare definition

The full article writes the electromagnetic current, derives the need for the Wilson line, explains the factorisation of hard coefficients and parton densities, and distinguishes this short-distance regime from the confining infrared.


### 7. Key checks and limits

**Derivation snapshot.** The photon interacts through the electromagnetic current $J_{\imath}=\sum_\psi eQ_\psi\bar\psi\mathbf{g}_{\imath}\psi$, so the deep-inelastic structure functions are matrix elements of products of this current. Because quarks carry colour, a gauge-invariant operator cannot be a bare bilinear $\bar q(x)\mathbf{g}_{\imath} q(0)$; it requires a Wilson line $\mathcal W(x,0)=\mathcal P\exp[ig_s\int_0^xT_{a}G_{a,\imath} dz_{\imath}]$ connecting the two points, which makes the operator invariant under both colour and electromagnetic gauge transformations.

**Counting check.** At short distance the hard coefficients are small because $\alpha_s\to0$; the parton densities are gauge-invariant because they include a colour Wilson line. The photon couples through $eQ_\psi$ and there is no weak boson exchange.

**Limit check.** Set $g_s=0$: the Wilson line becomes the identity and the parton densities reduce to free quark number densities, the QED short-distance limit. Set $e=0$: the photon probe disappears and only gluon-initiated hard processes remain.


**Place in the category.** The corner uses What the Coefficient Is For and The Applications of QCD+QED. Its confining counterpart is The Strong-Coupling Corner. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
At short wavelengths the photon resolves pointlike quarks and leptons through one-photon exchange only. Asymptotic freedom with $b_0=7$ makes the hard colour subprocess perturbative. The photon has a resolved $q\bar q$ and $\ell_{+}\ell_{-}$ content at order $2\pi\alpha_u$. Gauge-invariant parton densities require Wilson lines carrying colour and electromagnetic connections, and their evolution follows DGLAP. There are no $Z$, $W$ or neutrino probes.

## The One-Sentence Version
At $Q\gg\Lambda_{\mathrm{QCD}}$ the theory is asymptotically free partons probed electromagnetically, with photon splitting and Wilson-line-defined gauge-invariant parton distributions.

## What This Simplification Omits
The explicit DGLAP splitting functions, the resolved-photon and jet/fragmentation details, the TMD/soft-function discussion, and the cusp anomalous dimension details are compressed. The full article contains the table and checks.
