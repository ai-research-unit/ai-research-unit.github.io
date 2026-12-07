# __The Axion and the Peccei–Quinn Mechanism in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-axion-and-the-peccei-quinn-mechanism-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The framework hosts the Peccei–Quinn symmetry natively — it is the exact central $\mathrm{U}(1)$ of the algebra, and the axion is the phase of a central scalar — but it does not supply the QCD anomaly that gives the axion its mass.

$$
\tilde{\Xi}=\frac{\rho}{\sqrt2}\exp\!\bigl(i\,a/f_a\bigr)e_t\in\mathbb{B}_C,\qquad a\longmapsto a+2\pi f_a,
$$

with $\mathbb{B}_C=\mathrm{span}_\mathbb{R}\{e_t,ie_t\}\cong\mathbb{C}$ the centre, $\rho$ the radial mode, $a$ the axion field and $f_a$ its decay constant.

The problem it answers: the theta term of QCD is forbidden by no symmetry, so its coefficient should be of order unity, yet the bound on the neutron electric dipole moment requires $|\bar\theta|\lesssim10^{-10}$ — and the Peccei–Quinn mechanism resolves this by promoting $\bar\theta$ to a field that relaxes to zero.

## The Load-Bearing Ideas

### 1. The symmetry, and the two modes of the central scalar

The unimodular part of the centre is the group of central phases $\mathrm{U}(1)_{\mathbb{B}}=\{\exp(i\theta_{\mathrm{cen}})e_t\}$, and a central scalar $\tilde{\Xi}=\xi e_t$ with $\xi=\frac{\rho}{\sqrt2}\exp(i\theta_{\mathrm{axn}})$ transforms as $\tilde{\Xi}\mapsto\exp(i\theta_{\mathrm{cen}})\tilde{\Xi}$, i.e. $\theta_{\mathrm{axn}}=a/f_a\mapsto a/f_a+\theta_{\mathrm{cen}}$.

The kinetic term of the central scalar shows the two modes:

$$
-\mathrm{Sc}\bigl((\tilde{\nabla}_\Phi)^{\natural}\tilde{\Xi}^{*}\tilde{\nabla}_\Phi\tilde{\Xi}\bigr)=\frac12\bigl[(\partial\rho/\partial r'_t)^2-(\vec{\nabla}_\Phi\rho)^2\bigr]+\frac{\rho^2}{2f_a^2}\bigl[(\partial a/\partial r'_t)^2-(\vec{\nabla}_\Phi a)^2\bigr],
$$

the radial mode $\rho=\sqrt2v_0+\cdots$ massive from the Peccei–Quinn potential, and the angular mode $a$ canonical once $\rho$ is replaced by its expectation value $\sqrt2v_0=f_a$. The angular field is the axion, and its coupling to the rest of the theory is entirely through the symmetry-breaking.

The symmetry must be global: the framework's abelian minimal coupling attaches the group to the centre and makes it local, whereas the Peccei–Quinn symmetry must be global — and the same central phase has two possible fates at breaking, either eaten by the abelian connection and made massive, as in the Higgs mechanism, or surviving as the axion.

### 2. The anomaly-generated potential relaxes $\bar\theta$ to zero

Nonperturbative QCD generates

$$
V(\bar\theta_{\text{eff}})=\Lambda^4\Bigl[1-\cos\Bigl(\bar\theta+\frac{a}{f_a}\Bigr)\Bigr]+O\Bigl(\frac{\partial^2}{f_a^2}\Bigr),
$$

with $\Lambda$ the QCD scale and the omission denoting higher-derivative terms of the chiral expansion; the potential is periodic in the total angle with period $2\pi$, exactly as the theta dependence is, and its minimum sits at $a/f_a+\bar\theta=0\pmod{2\pi}$, hence $\bar\theta_{\text{eff}}=0$ — the dynamical relaxation of strong CP.

Expanding about the minimum, $V(a)=\frac{\Lambda^4}{2f_a^2}a^2+O(a^4)$, so $m_a^2=\Lambda^4/f_a^2$ and $m_a=\Lambda^2/f_a$: the mass is inversely proportional to the breaking scale, and the axion is light when $f_a$ is large.

### 3. The mass, matched to the chiral Lagrangian

The coefficient $\Lambda^2$ is fixed by matching the theta vacuum's topological susceptibility to the chiral Lagrangian:

$$
\Lambda^2=\frac{\sqrt{m_um_d}}{m_u+m_d}m_\pi f_\pi,
$$

the geometric mean of the light-quark masses over their sum times the pion mass and decay constant.

| Quantity | Value |
|---|---|
| inputs | $m_\pi=4.418\times10^{-27}$, $f_\pi=3.006\times10^{-27}$, $\sqrt{m_um_d}/(m_u+m_d)=0.466$ |
| $\Lambda^2$ | $6.182\times10^{-42}$ |
| $\Lambda$ | $2.487\times10^{-21}$ — the QCD scale, as it must be |
| $m_a$ | $1.894\times10^{-34}\times\frac{3.268\times10^{-8}}{f_a}$ |

The mass formula matches the standard value of about $1.870\times10^{-34}$ at $f_a=3.268\times10^{-8}$, to within the spread of the quark-mass inputs. The couplings are the anomaly's, not the algebra's: $g_{a\gamma\gamma}=\frac{\alpha}{2\pi f_a}\bigl(\frac{E}{N}-1.92\bigr)$ to two photons, and derivative couplings suppressed by $1/f_a$ to fermions, both model-dependent in the anomaly ratio $E/N$; the misalignment abundance $\Omega_ah^2\sim0.1\bigl(f_a/3.268\times10^{-8}\bigr)^{7/6}$ makes $f_a\sim5.23\times10^{-16}$–$3.268\times10^{-8}$ the window in which the axion can be the dark matter.

### 4. The anomalous coupling is compatible with the periodicity

The Peccei–Quinn current is anomalous, its divergence being the topological density,

$$
\sum_{\imath}\varepsilon_{\imath}\frac{\partial j_{PQ,\imath}}{\partial R_{\imath}}=\frac{1}{32\pi^2}\sum_{\imath,\jmath,a}F_{\imath\jmath a}F_{\mathrm{dual},\imath\jmath a},
$$

and that density is itself a total derivative, $\sum F F_{\mathrm{dual}}=\sum\varepsilon_{\imath}\partial J_{\mathrm{cs},\imath}/\partial R_{\imath}$ with $J_{\mathrm{cs}}$ the Chern–Simons current.

So the axion can couple to the connections through the topological density, and the theta term's charge is quantised, $\frac{1}{32\pi^2}\int d^4r\,FF_{\mathrm{dual}}=\varkappa\in\mathbb{Z}$: under the shift $a\to a+2\pi f_a$ the action changes by $2\pi\varkappa$ and $\exp(i\delta S)=1$, so the periodicity of the axion field is compatible with the anomaly.

The potential is exactly the theta vacuum's energy dependence on the theta parameter, $V(\bar\theta_{\text{eff}})=E_{\text{vac}}(\bar\theta_{\text{eff}})-E_{\text{vac}}(0)$, so the mechanism promotes that parameter to a field rather than computing it.

### 5. What the framework does and does not supply

It supplies the exact global phase symmetry and the periodic field: the one exact global $\mathrm{U}(1)$ of the classical biquaternion algebra is the central phases, the Peccei–Quinn symmetry is precisely a global $\mathrm{U}(1)$ of scalar phases, and the axion is a central and hence singlet field — no isospin, no triplet index, no electric charge — whose kinetic term is the central scalar's with the radial mode frozen.

It does not supply the anomaly that breaks the symmetry, the value of $\theta_{\mathrm{vac}}$, or the axion's couplings to photons and fermions: the coupling $\frac{a}{f_a}FF_{\mathrm{dual}}$ requires the QCD field strength, its dual, and the fermionic measure that makes the axial rotation anomalous, and those belong to the general connection apparatus and the spinor sector. The framework supplies the density and the periodicity, not the value.

## Five-Sentence Summary

1. The strong CP problem is that the theta term is forbidden by no symmetry yet $|\bar\theta|\lesssim10^{-10}$ is required, and the Peccei–Quinn mechanism answers it by making $\bar\theta$ a field.
2. The framework's centre is a $\mathrm{U}(1)$ of central phases, so the Peccei–Quinn symmetry is native and the axion is the phase $a$ of a central scalar, with $a\mapsto a+2\pi f_a$.
3. The anomaly generates $V=\Lambda^4[1-\cos(\bar\theta+a/f_a)]$, whose minimum at $a/f_a+\bar\theta=0\pmod{2\pi}$ relaxes $\bar\theta_{\text{eff}}$ to zero and whose curvature gives $m_a=\Lambda^2/f_a$.
4. Matching to the chiral Lagrangian gives $\Lambda^2=\frac{\sqrt{m_um_d}}{m_u+m_d}m_\pi f_\pi=6.182\times10^{-42}$ and a mass matching about $1.870\times10^{-34}$ at $f_a=3.268\times10^{-8}$.
5. The anomaly's charge is an integer, so the shift changes the action by $2\pi\varkappa$ and the periodicity survives — but the anomaly, $\theta_{\mathrm{vac}}$ and the photon and fermion couplings are imported, not supplied.

## One-Sentence Version

The framework supplies the Peccei–Quinn symmetry as its own central phase and the axion as that phase's field, while the anomaly that gives the axion its potential and mass $m_a=\Lambda^2/f_a$ — and so the relaxation of $\bar\theta$ to zero — remains imported.

## What This Simplification Omits

- The introduction's companion-article list, the theta-parameter section's derivation, the eaten-Goldstone discussion in full, the biquaternion-reading section, the open questions, the summary, the notation table and the further reading.

Kept: the claim with the central-scalar parametrisation and the shift; the strong CP statement with the $10^{-10}$ bound; the central $\mathrm{U}(1)$ and its transformation law; the two-mode kinetic term with $\rho=\sqrt2v_0$ and $f_a$; the global-versus-local distinction and the two fates of the central phase; the potential with its period and minimum; $\bar\theta_{\text{eff}}=0$; $m_a^2=\Lambda^4/f_a^2$; the chiral matching formula and every numerical input and output in the table; the $\sim1.870\times10^{-34}$ comparison; $g_{a\gamma\gamma}$ with $E/N$; the derivative fermion couplings; the misalignment abundance with $7/6$ and the $5.23\times10^{-16}$–$3.268\times10^{-8}$ window; the anomalous divergence and its total-derivative character; the quantised charge and $2\pi\varkappa$ shift; the theta-vacuum energy identification; and the singlet status of the axion with the three unsupplied items.
