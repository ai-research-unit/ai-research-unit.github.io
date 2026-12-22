# __The Promotion of the Quark-Gluon-Photon System: Mode Expansions, Gauge Fixing and the Ghosts (simplified)__

----> <a href="../articles_physics/the-promotion-of-the-quark-gluon-photon-system-mode-expansions-gauge-fixing-and-the-ghosts.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Quantising QCD+QED needs gauge fixing for both factors and Faddeev–Popov ghosts only for the colour factor; the physical content is eighteen massless gauge-boson states and eighty-four massive fermionic states.

## The Load-Bearing Ideas

### 1. Gauge fixing
The covariant choice adds
$$
\mathcal L_{\mathrm{gf}}=-\frac1{2\xi}(\partial_{\imath} G_{a,\imath})^2-\frac1{2\zeta}(\partial_{\imath} A_{\imath})^2.
$$
The gluon propagator is $-i\left(\delta_{\imath\jmath}-(1-\xi)k_{\imath} k_{\jmath}/k^2\right)\delta_{ab}/(k^2+i0)$, and the photon propagator is the same without $\delta_{ab}$ and with $\zeta$. The parameters $\xi,\zeta$ are unphysical; amplitudes are independent of them. Coulomb gauge fixes $\nabla\cdot\mathbf G_{a}=\nabla\cdot\mathbf A=0$.

### 2. Ghosts only for colour
For the non-abelian factor,
$$
\mathcal L_{\mathrm{gh}}=\bar c_{a}\big(-\partial^2\delta_{ab}-g_s f_{abc}\partial_{\imath} G_{c,\imath}\big)c_{b},
$$
with Grassmann-valued adjoint ghosts $c_{a},\bar c_{a}$. They cancel the two unphysical polarisations of each gluon. The photon is abelian ($f_{abc}=0$), so its ghost decouples; there is no ghost–photon vertex. No weak or scalar ghosts exist.

### 3. Mode expansions
- Gluon: eight colours times two transverse polarisations, with the usual $1/\sqrt{2\omega_kV}$ expansion and creation/annihilation operators $a_{\mathbf k,a,\lambda}^{\dagger}$.
- Photon: one colour label times two polarisations.
- Quarks: six flavours, three colours, particle/antiparticle and two spins each; $6\times3\times4=72$ states.
- Charged leptons: three species, colour singlets; $3\times4=12$ states.

### 4. Degrees of freedom
| Field | Off-shell components | Ghost? | Physical states |
|---|---:|---|---:|
| gluons | 32 | yes (cancels 16) | 16 |
| photon | 4 | no (decouples) | 2 |
| quarks | 72 | no | 72 |
| charged leptons | 12 | no | 12 |
| **Bosonic total** | | | **18** |
| **Fermionic total** | | | **84** |

The temporal components are non-dynamical and enforce Gauss's law; in covariant gauge BRST cohomology selects physical states, in Coulomb gauge the constraints are explicit.

### 5. Path integral
$$
Z=\int\mathcal DG\,\mathcal DA\,\mathcal Dq\,\mathcal D\bar q\,\mathcal D\ell\,\mathcal D\bar\ell\,\mathcal D\bar c\,\mathcal Dc\;
e^{i\int d^4x(\mathcal L_{\mathrm{QCD+QED}}+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}})}.
$$
No scalar, weak boson, neutrino or CKM parameter enters the measure.


### 6. Additional review points
- Gauge fixing is required to invert the quadratic kernels of the gluon and photon propagators.
- The non-abelian factor contributes a Faddeev–Popov ghost determinant; the abelian factor does not produce a propagating ghost.
- Ghosts are adjoint Grassmann scalars coupled to gluons through the gauge-fixing operator, not through a classical three-field vertex.
- Mode expansion keeps two physical polarisations per massless vector and cancels the unphysical modes against the gauge condition and ghosts.
- The gauge parameters appear only in propagators and drop out of the physical S-matrix by the Ward and Slavnov–Taylor identities.

### Why this article is longer than a bare definition

The full article derives the gauge-fixing terms and ghost action, writes the mode expansions and propagators, and explains how the residual gauge condition removes unphysical polarisations and how the gauge parameters cancel.


### 7. Key checks and limits

**Derivation snapshot.** The naive gauge-field measure is redundant along gauge orbits, so the path integral is written with a gauge-fixing condition $\partial_{\imath} G_{a,\imath}-\omega_{a}=0$ and $\partial_{\imath} A_{\imath}-\omega=0$, averaged over Gaussian $\omega$ with parameters $\zeta$ and $\xi$. The Faddeev–Popov determinant for the colour factor is represented by an adjoint Grassmann scalar $c_{a},\bar c_{a}$ with ghost action $\bar c_{a}(-\partial^2\delta_{ab}-g_s f_{abc}\partial_{\imath} G_{c,\imath})c_{b}$; the abelian determinant is field-independent and can be absorbed into the normalisation, so no photon ghost couples.

**Counting check.** The colour sector has one ghost determinant (adjoint Grassmann scalar); the abelian sector has no propagating ghost. Gauge parameters $\zeta,\xi$ appear only in propagators and cancel from physical amplitudes.

**Limit check.** Set $g_s=0$: the ghost action reduces to a free scalar determinant that decouples, leaving the QED gauge-fixing sector. Set $e=0$: the photon gauge-fixing disappears, leaving the Yang–Mills ghost system.


**Place in the category.** The promotion turns The Complete Lagrangian Density into the generating functional of The Chain of QCD+QED and the Feynman rules of The Feynman Rules. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
Promoting QCD+QED to a quantum theory adds gauge-fixing terms for both gauge factors and Faddeev–Popov ghosts only for the non-abelian factor. The gluon ghosts cancel the unphysical gluon polarisations, while the abelian photon ghost decouples. Mode expansions give sixteen gluon polarisation states, two photon states, seventy-two quark states and twelve charged-lepton states counting colour and spin. The temporal components are constrained by Gauss's law, leaving eighteen physical bosonic and eighty-four fermionic states. No scalar, weak or neutrino mode appears.

## The One-Sentence Version
Gauge fixing plus colour-only Faddeev–Popov ghosts promote QCD+QED to a quantum theory with eighteen physical gauge-boson states and eighty-four massive fermionic states.

## What This Simplification Omits
The full propagator derivations, the BRST and Coulomb-gauge constraint details, the ghost–gluon vertex formula, and the explicit mode-expansion normalisations are compressed. The full article lists the expansions and the path-integral measure.
