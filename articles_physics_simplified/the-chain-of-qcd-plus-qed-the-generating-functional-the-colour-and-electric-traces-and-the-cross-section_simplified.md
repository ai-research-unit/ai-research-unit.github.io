# __The Chain of QCD+QED: The Generating Functional, the Colour and Electric Traces and the Cross Section (simplified)__

----> <a href="../articles_physics/the-chain-of-qcd-plus-qed-the-generating-functional-the-colour-and-electric-traces-and-the-cross-section.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The route from the QCD+QED action to a cross-section goes through the generating functional with sources for the nine gauge fields and nine charged species, LSZ reduction to amplitudes, factorisation of colour and electric traces, and the averaged squared-amplitude cross-section formula.

## The Load-Bearing Ideas

### 1. The generating functional
$$
Z=\int\mathcal DG\,\mathcal DA\,\mathcal Dq\,\mathcal D\bar q\,\mathcal D\ell\,\mathcal D\bar\ell\,\mathcal D\bar c\,\mathcal Dc\;
e^{i\int d^4x(\mathcal L_{\mathrm{GF+gh}}+\mathcal L_{\mathrm{src}})}.
$$
Sources exist for the gluon, photon, six quarks, three charged leptons and colour ghosts — no scalar, weak boson or neutrino source. $Z=e^{iW}$ generates connected correlators; the Legendre transform gives the effective action $\Gamma$.

### 2. From $Z$ to the S-matrix
LSZ reduction extracts external transverse gluons and photons (polarisation vectors), quarks and charged leptons (Dirac spinors), and antiquarks (conjugate spinors). Ghosts have no external states; they enter only loops. The Slavnov–Taylor identities enforce gauge invariance of the correlators; the abelian Ward identities enforce photon transversality.

### 3. Colour and electric traces factorise
Every amplitude splits as
$$
\mathcal M=\mathcal M_{\mathrm{Lor/spin}}\times\mathcal C_{\mathrm{colour}}\times\mathcal Q_{\mathrm{charge}}.
$$
Colour rules: $\mathrm{Tr}(T_{a})=0$, $\mathrm{Tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$, $f_{acd}f_{bcd}=3\delta_{ab}$, and an external quark line carries $(T_{a_1}T_{a_2}\cdots)_{ij}$. Charge rules: $Q_f=+\tfrac23,-\tfrac13$ for quarks and $Q_\alpha=-1$ for leptons, with colour factor $N_c$ for a closed quark loop and $1$ for a lepton loop. The key sums are
$$
\sum_\psi N_cQ_\psi^2=3\left(3\cdot\frac49+3\cdot\frac19\right)+3=8,
\qquad
\frac1{N_c}\sum_{a,ij}T_{a,ij}(T_{a,ij})^*=C_F=\frac43.
$$
A quark loop with one photon and one gluon has $\mathrm{Tr}(T_{a})\sum_fQ_f=0$.

### 4. The cross-section formula
$$
d\sigma=\frac{1}{4\sqrt{(p_1\cdot p_2)^2-m_1^2m_2^2}}\,
\overline{|\mathcal M|^2}\,
(2\pi)^4\delta^4\!\left(p_1+p_2-\sum_fp_f\right)
\prod_f\frac{d^3p_f}{(2\pi)^32E_f}.
$$
$\overline{|\mathcal M|^2}$ averages initial colour and spin and sums over final ones.

### 5. Examples
- $e_{+}e_{-}\to\mu_{+}\mu_{-}$: $\overline{|\mathcal M|^2}=e^4(1+\cos^2\theta)$, $d\sigma/d\Omega=(2\pi\alpha_u)^{2}(1+\cos^2\theta)/(4s)$, $\sigma=16\pi^3\alpha_u^2/(3s)$.
- $e_{+}e_{-}\to q\bar q$: same photon diagram times $N_cQ_f^2=3Q_f^2$, giving the $R$-ratio.
- $q\bar q\to g\gamma$: amplitude $\propto g_s eQ_fT_{a,ij}$, colour-averaged square carries $C_F=\tfrac43$ and $Q_f^2$.

No weak, scalar, neutrino or CKM element enters the chain.


### 6. Additional review points
- The generating functional with sources produces Green functions; amputation and on-shell projection produce the S-matrix.
- Closed quark loops carry colour traces and electric charge products; closed lepton loops carry only charge products.
- External colour averaging divides by $N_c$ or $N_c^2-1$, and final colour sums multiply by the representation dimension.
- Colour algebra uses $T_{a}T_{a}=C_F$, $f_{acd}f_{bcd}=C_A$, and the Jacobi identity; $C_F=4/3$, $C_A=3$.
- The cross section follows from the spin- and colour-summed squared amplitude and relativistic phase space, reducing to QCD or QED in the appropriate limit.

### Why this article is longer than a bare definition

The full article follows the chain from path integral to connected functions to S-matrix to cross section, writes the colour traces and averaging factors, and shows how the mixed terms factorise into colour and charge pieces.


### 7. Key checks and limits

**Derivation snapshot.** The generating functional $Z[J,\eta,\bar\eta]$ includes sources for the gauge fields and fermions, with the gauge-fixed action and ghost determinant. Taking functional derivatives gives the Green functions; dividing out disconnected pieces gives the connected functions, and the Legendre transform gives the effective action.

**Counting check.** A closed quark loop contributes a colour trace and a charge product; a closed lepton loop contributes only the charge product. External colour averaging uses $1/N_c$ or $1/(N_c^2-1)$.

**Limit check.** Set $g_s=0$: all colour traces reduce to $N_c$ factors for the species count and external coloured legs disappear, leaving the QED chain. Set $e=0$: all charge factors disappear, leaving the QCD chain.


**Place in the category.** The chain starts from The Promotion and produces The Feynman Rules and The Tree Amplitudes. The regulator and identities are in The Regulator and Subtraction. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
The generating functional of QCD+QED has sources for the nine gauge fields, nine charged fermion species and colour ghosts only. LSZ reduction converts its correlators into amplitudes with transverse gauge bosons and on-shell fermions, with ghosts confined to loops. Colour traces from $T_{a}$ and $f_{abc}$ and electric factors from $Q_\psi$ and $e$ factorise out of every amplitude. The cross-section is the flux factor times the initial-averaged, final-summed squared amplitude times phase space. The key numbers are $\sum_\psi N_cQ_\psi^2=8$ and $C_F=\tfrac43$, with no weak or scalar contribution.

## The One-Sentence Version
The action's generating functional yields amplitudes whose colour and charge traces factorise, and the cross-section is their averaged square integrated over phase space.

## What This Simplification Omits
The detailed LSZ derivation, the connected/1PI and vacuum-energy discussion, the explicit Slavnov–Taylor derivation, and the full trace algebra are compressed. The full article supplies the trace rules, the examples and the checks.
