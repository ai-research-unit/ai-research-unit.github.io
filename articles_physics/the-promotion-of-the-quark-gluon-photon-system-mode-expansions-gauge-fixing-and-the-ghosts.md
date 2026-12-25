# __The Promotion of the Quark-Gluon-Photon System: Mode Expansions, Gauge Fixing and the Ghosts__

----> <a href="../articles_physics_simplified/the-promotion-of-the-quark-gluon-photon-system-mode-expansions-gauge-fixing-and-the-ghosts_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** To promote the classical QCD+QED density to a quantum action one quantises the nine gauge fields, the nine charged Dirac species, and the Faddeev–Popov ghosts of the colour factor. The photon needs no ghost because it is abelian. The physical content is eighteen massless gauge-boson polarisation states (sixteen gluon, two photon) and eighty-four massive fermionic states. There is no scalar mode.

**The one-line statement.** Fix the gauges, add the ghost only for $\mathrm{SU}(3)_c$, expand the fields in modes, and count the physical degrees of freedom: the ghosts cancel the unphysical gluon polarisations and nothing else.

**Where this sits.** This is the quantum bridge between [The Complete Lagrangian Density of QCD+QED](the-complete-lagrangian-density-of-qcd-plus-qed.html) and the loop articles. It matches the QCD parent [The Promotion of QCD](../articles_physics/the-promotion-of-the-gluon-quark-system-mode-expansions-the-gauge-fixed-action-and-the-ghost.html), with the photon block added from the QED parent.

## Gauge Fixing

The classical density is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$; a gauge choice is needed to invert the quadratic kernels. Two common choices:

**Covariant gauges.** Add
$$
\mathcal L_{\mathrm{gf}}
=-\frac1{2\xi}\sum_{a,\imath}\big(\partial_{\imath} G_{a,\imath}\big)^2
-\frac1{2\zeta}\sum_{\imath}\big(\partial_{\imath} A_{\imath}\big)^2.
$$
The gluon propagator becomes
$$
\frac{-i}{k^2+i0}\left(\delta_{\imath\jmath}-(1-\xi)\frac{k_{\imath} k_{\jmath}}{k^2}\right)\delta_{ab},
$$
and the photon propagator has the same form with $\delta_{ab}$ removed and $\zeta$ in place of $\xi$. The parameters $\xi,\zeta$ are gauge parameters, not physical inputs; physical amplitudes are independent of them.

**Coulomb gauge.** Choose $\nabla\cdot\mathbf G_{a}=0$ and $\nabla\cdot\mathbf A=0$. The colour ghost remains and the non-abelian Gauss law is solved with the instantaneous Coulomb term; the photon ghost decouples. This gauge makes the physical polarisations explicit.

**Other gauges.** Axial and light-cone gauges are used for specific amplitudes; the ghost structure depends on the gauge but the physical count does not.

## The Ghosts

For the colour factor, the Faddeev–Popov determinant is ghost-valued:
$$
\mathcal L_{\mathrm{gh}}
=\sum_{a,b,\imath}\bar c_{a}\left(-\partial^2\delta_{ab}-g_s f_{abc}\partial_{\imath} G_{c,\imath}\right)c_{b},
$$
with the sign of the structure-constant term fixed by the convention for the covariant derivative; equivalently $\mathcal L_{\mathrm{gh}}=\sum_a\bar c_{a}(-\partial_{\imath} D_{\imath,ab})c_{b}$ with $D_{\imath,ab}=\partial_{\imath}\delta_{ab}+g_s f_{acb}G_{c,\imath}$. The fields $c_{a},\bar c_{a}$ are Grassmann-valued, carry one adjoint colour index each, and are unphysical. Their role is to cancel the two unphysical polarisations of the gluon.

**Why no photon ghost.** The $\mathrm{U}(1)$ factor is abelian: $f_{abc}=0$, so the ghost Lagrangian has no gauge-field coupling and the ghost decouples as a free complex scalar determinant. It cancels a constant (the gauge-fixing determinant), and the photon has its two physical polarisations directly. There is no ghost–photon vertex and no two-photon–ghost vertex.

**Ghost–gluon vertex.** The term $-g_s f_{abc}(\partial_{\imath}\bar c_{a})G_{c,\imath}c_{b}$ gives one ghost–ghost–gluon vertex, proportional to $g_s f_{abc}$ with one momentum. It is required for gauge invariance of loops with gluons and is treated in the Feynman-rules article.

**Other ghosts.** There are no weak, scalar, or Faddeev–Popov ghosts in this category because those factors are absent. There is no scalar field to give the photon a Proca ghost.

## Mode Expansions

**Gluon.** In a box of volume $V$, with colour index $a$ and physical polarisation $\lambda=1,2$,
$$
G_{a,\imath}(x)=\sum_{\mathbf k,\lambda}\frac{1}{\sqrt{2\omega_kV}}\left(\epsilon_{\lambda,\imath}(\mathbf k)a_{\mathbf k,a,\lambda}e^{-ik\cdot x}+\epsilon_{\lambda,\imath}^{*}(\mathbf k)a_{\mathbf k,a,\lambda}^{\dagger}e^{ik\cdot x}\right),
\qquad \omega_k=|\mathbf k|.
$$
Eight colours times two polarisations give sixteen creation/annihilation pairs. The polarisation vectors are transverse in the chosen gauge.

**Photon.** The same expansion for $A_{\imath}$ with a single colour label and two polarisations, giving two pairs. The photon polarisation vectors satisfy the same transversality condition.

**Quarks.** Each of the six Dirac flavours, with colour index $i=1,2,3$,
$$
q_f(x)=\sum_{\mathbf p,s}\frac{1}{\sqrt{2E_pV}}\left(u_s(\mathbf p)b_{f,i,\mathbf p,s}e^{-ip\cdot x}+v_s(\mathbf p)d_{\mathbf p,f,i,s}^{\dagger}e^{ip\cdot x}\right),
\qquad E_p=\sqrt{\mathbf p^2+m_f^2}.
$$
The antiparticle modes are the negative-frequency part of the same Dirac field. Each species has four states per momentum (two spins, particle and antiparticle); with six flavours and three colours this gives $72$ fermionic states per momentum shell.

**Charged leptons.** Each of the three species, colour singlet, has the same expansion with $E_p=\sqrt{\mathbf p^2+m_\alpha^2}$, giving $3\times4=12$ states. Together with quarks the two chiralities of the Dirac fields sum to $84$.

**No scalar and no neutrino modes.** There is no mode expansion for a scalar doublet, a Higgs, a $W$, a $Z$ or a neutrino.

## Degrees of Freedom

| Field | Components off shell | Ghost? | Physical states per momentum |
|---|---:|---|---:|
| gluoned $G_{a,\imath}$ | $8\times4=32$ | yes (cancels 16) | 16 |
| photon $A_{\imath}$ | $4$ | no (decouples) | 2 |
| quarks | $6\times3\times4=72$ | no | 72 |
| charged leptons | $3\times4=12$ | no | 12 |
| **Total bosonic** | | | **18** |
| **Total fermionic** | | | **84** |

**Gauss law and constraints.** The temporal components $G_{a,0}$ and $A_0$ are non-dynamical; they enforce the colour and electric Gauss-law constraints on physical states. In Coulomb gauge the longitudinal gluon and photon modes are eliminated and the constraints become explicit; in covariant gauge they are handled by the BRST cohomology with the ghost fields. In either case the physical count is the table above.

**Ghost counting.** Each complex adjoint ghost field has $8$ components counted twice (ghost and antighost), giving $16$ unphysical Grassmann degrees; these cancel the $16$ unwanted gluon polarisations (two per colour), leaving the $16$ transverse gluons. The photon has no such cancellation because it has only two transverse polarisations to begin with.

## The Quantum Action and the Path Integral

The generating functional is
$$
Z[J,\eta,\bar\eta]
=\int\mathcal D G\,\mathcal D A\,\mathcal D q\,\mathcal D\bar q\,\mathcal D\ell\,\mathcal D\bar\ell\,\mathcal D\bar c\,\mathcal D c\;
\exp\!\left(i\int\mathrm d^4x\left[\mathcal L_{\mathrm{QCD+QED}}+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{gh}}+\text{sources}\right]\right).
$$
The measure includes only the fields listed: no scalar, no weak bosons, no neutrinos, no CKM parameters. The ghosts are integrated with Grassmann measure; they contribute dimensionless determinants and affect loops with gluons.

## Checks

**Physical bosonic count.** $8\times2+2=18$, matching the eighteen polarisation states of [The Content and Coefficients of QCD+QED](the-content-and-coefficients-of-qcd-plus-qed-nine-vectors-nine-charged-fermions-and-twelve-parameters.html).

**Fermionic count.** $6\times3\times4+3\times4=72+12=84$, matching the nine massive Dirac species counted with colour.

**Ghost structure.** One adjoint Grassmann ghost pair per colour generator (eight pairs); no ghost for $\mathrm{U}(1)_{\mathrm{em}}$. Ghosts are not external states and are absent from the physical S-matrix.

**Gauge independence.** Any physical amplitude is independent of $\xi$ and $\zeta$; the propagators and ghost loops combine to enforce this. The check is performed at one loop in [The Two Beta Functions of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html).

**No forbidden modes.** No scalar, $W$, $Z$, or neutrino mode is present.

## Summary

Promoting QCD+QED to quantum theory requires gauge fixing for both factors and Faddeev–Popov ghosts only for the colour factor. The mode expansions give sixteen gluon and two photon polarisation states, plus seventy-two quark and twelve charged-lepton states (counting colour and spin). There are no scalar, weak or neutrino modes. The ghosts cancel the unphysical gluon polarisations, and the photon ghost decouples because the abelian factor has no ghost–gauge coupling.

## Extended Review: Derivation, Limits, and Consistency

The promotion turns the classical density into a quantum path integral. It adds a gauge-fixing term for the colour and abelian connections, a ghost determinant for the non-abelian factor, and canonical mode expansions for the propagating fields. The ghost is an adjoint scalar that couples only to gluons.

The quantum construction starts from the generating functional with sources for the gauge fields and the fermion bilinears. The quadratic gauge kernel is not invertible along gauge orbits, so a gauge-fixing term and a Faddeev–Popov determinant are introduced. For the gluon the ghost is an adjoint scalar with a colour-dependent operator; for the photon the ghost decouples in the abelian gauge-fixing sector, or the photon propagator is written with a gauge parameter and the Ward identity removes the parameter from physical amplitudes. The quark loop couples to both gauge fields, so its colour trace and electric charge factor multiply in every closed fermion loop. The lepton loop couples only to the photon and carries no colour factor.

The propagator and vertex list follows from expanding the density around the quadratic terms. There is a gluon propagator, a photon propagator, and a Dirac propagator for each of the nine species. The vertices are the quark–gluon vertex with $g_sT_{a}$, the quark–photon vertex with $eQ_f$, the lepton–photon vertex with $eQ_\alpha$, the three-gluon vertex with $g_s f_{abc}$, and the four-gluon vertex with $g_s^2$. There is no three-photon or four-photon vertex, no photon–gluon–gluon vertex, and no lepton–gluon vertex. Ghosts couple to the gluon through the non-abelian gauge-fixing operator, but not to the photon. Every vertex factor is fixed by gauge invariance once the generator and curvature normalisations are chosen.

Loop integrals inherit this factorisation. A closed quark loop attached to gluons carries a colour trace such as $\mathrm{tr}(T_{a}T_{b})=\tfrac12\delta_{ab}$ and a charge factor from its photon attachments; a closed lepton loop carries no colour trace. The gluon self-energy receives gluon, ghost, and quark contributions, while the photon self-energy receives quark and charged-lepton contributions. The mixed two-point function vanishes at every loop order because $\mathrm{tr}(T_{a})=0$; the first mixed amplitudes have external legs such as $gg\gamma$ and are finite at one loop because no dimension-four local counterterm with three gauge fields exists. The counterterm list is correspondingly small: two gauge couplings, nine fermion masses, field and mass renormalisations, and the theta angle.

The renormalisation program is most transparent in a mass-independent subtraction scheme. Divergences are local polynomials in external momenta and masses, so they are absorbed into the twelve parameters and the field normalisations. The Ward identity for the abelian current keeps the electric charge unrenormalised in the on-shell sense, while the non-abelian Slavnov–Taylor identity relates the gluon and ghost self-energies and the quark–gluon vertex. At one loop the beta coefficients are $b_0=7$ with all six quark flavours active and $b_{\mathrm{em}}=32/3$ with all nine charged species active; at thresholds the active content changes and the coefficients step. The signs are opposite in physics: asymptotic freedom in the colour sector, screening in the electromagnetic sector. No scalar, weak-boson, or neutrino loop contributes because those fields are not present.

The loop expansion is organised by the number of closed loops and by the power of the two couplings. Because the photon has no self-interaction, the electromagnetic sector is abelian and its Ward identity holds at every order; because the gluon has a self-interaction, the colour sector requires ghosts and the Slavnov–Taylor identity. The two identities play the same role for their respective gauge groups: they protect gauge invariance, relate vertices and self-energies, and constrain the counterterm list. The mixed sector obeys both identities simultaneously. A calculation that treats the two gauge fields as if they were independent but forgets the quark's two couplings will violate one of the two identities, usually through a longitudinal term in a mixed vertex.

Renormalisability follows from power counting and gauge invariance. The propagators fall as $1/p^2$ (or $1/p$ for fermions), the vertices are dimension four or less, and the gauge-fixing terms are quadratic; the superficial degree of divergence is bounded as in Yang–Mills and QED. The only allowed counterterms are the twelve parameters, the field normalisations, and the gauge-fixing/ghost terms. The theta term is not renormalised multiplicatively in perturbation theory because it is a total derivative; it can be shifted by a chiral rotation only when the corresponding anomaly is included. The article's quantum checks verify this finite list and do not introduce a new counterterm for the mixed sector.

The naive gauge-field measure is redundant along gauge orbits, so the path integral is written with a gauge-fixing condition $\partial_{\imath} G_{a,\imath}-\omega_{a}=0$ and $\partial_{\imath} A_{\imath}-\omega=0$, averaged over Gaussian $\omega$ with parameters $\zeta$ and $\xi$. The Faddeev–Popov determinant for the colour factor is represented by an adjoint Grassmann scalar $c_{a},\bar c_{a}$ with ghost action $\bar c_{a}(-\partial^2\delta_{ab}-g_s f_{abc}\partial_{\imath} G_{c,\imath})c_{b}$; the abelian determinant is field-independent and can be absorbed into the normalisation, so no photon ghost couples. The quadratic kernels are then invertible and give the gluon propagator with gauge parameter $\zeta$, the photon propagator with $\xi$, and the Dirac propagators. The mode expansion writes each massless vector in terms of two transverse polarisations plus longitudinal and timelike modes that cancel against ghosts or are removed by the residual gauge condition; the physical Hilbert space has positive norm. The ghost couples to the gluon through the gauge-fixing operator with a momentum-dependent vertex, not through a local three-field vertex of the classical density. The mode expansion is the bridge to the Feynman rules: it identifies the external states, the propagators, and the ghost vertices, while leaving the physical S-matrix independent of $\zeta$ and $\xi$.

### Consistency Audit

| Check | What is verified | Result in this article |
|---|---|---|
| Field content | gauge fields, fermion species, colour and charge assignments | nine gauge fields (eight gluons, one photon) and nine charged Dirac species; discrete colour and charge data as stated above |
| Parameter count | couplings, masses, angle; no derived scale counted | twelve continuous parameters: $g_s$, $e$, nine masses, and $\theta_{\mathrm{QCD}}$ |
| Gauge invariance | curvature squares, covariant Dirac terms, mass terms, theta term | every retained term is invariant under $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{\mathrm{em}}$ |
| Limits | $g_s\to0$, $e\to0$, both to zero; QCD and QED parents | reduce to the stated parent or particular case |
| Forbidden content | weak bosons, scalar doublet, Yukawa terms, neutrinos, flavour mixing | absent except in statements of what is deleted |
| Quantum checks | vector anomalies, axial anomaly, beta signs, Ward/Slavnov–Taylor identities | vector anomalies cancel; axial anomaly remains; signs as stated |

The ultraviolet and infrared limits provide two sharp consistency tests. In the ultraviolet, the one-loop coefficients make the colour coupling decrease and the electric coupling increase; the theory is asymptotically free in the colour sector and has a Landau pole in the abelian sector at exponentially high scales within the one-loop approximation. In the infrared, quarks and gluons confine and coloured degrees of freedom are absent from the physical spectrum, while the photon remains massless and the charged leptons and hadrons appear as gauge-singlet asymptotic states. The quantum article must state that confinement is a property of the spectrum and vacuum, not a term added to the density or a modification of the propagator by hand.

A second limit is heavy-fermion decoupling. When one fermion mass is much larger than the external momentum, its loop is expanded in inverse powers of the mass and matched onto local operators. Leading dimension-four terms renormalise the gauge couplings and the gauge kinetic terms; higher-dimension operators are suppressed by $1/m^2$ and above. Matching is perturbative because the heavy fermion is weakly coupled at its own mass scale, except in the colour sector near $\Lambda_{\mathrm{QCD}}$ where confinement requires a hadronic effective theory rather than a quark-gluon loop expansion.

The third check is the anomaly. Vector gauge anomalies cancel pairwise because every retained Dirac species is vector-like: left and right transform in the same representation with the same charge. The axial anomaly does not cancel; its colour coefficient counts the quark flavours and its electromagnetic coefficient sums $N_cQ_f^2$ over quarks and $Q_\alpha^2$ over charged leptons. The anomaly is a one-loop triangle effect and is exact, not a scheme-dependent truncation. Its presence does not spoil renormalisability or gauge invariance because the anomalous current is the axial current, not a gauged current; the gauged vector currents remain conserved.

### Worked Checks and Exercises

1. **Counting check.** The colour sector has one ghost determinant (adjoint Grassmann scalar); the abelian sector has no propagating ghost. Gauge parameters $\zeta,\xi$ appear only in propagators and cancel from physical amplitudes. Reproduce the count from the terms displayed in the article and explain why the derived scale $\Lambda_{\mathrm{QCD}}$, the group constant $N_c=3$, and the normalisation constants are not parameters.
2. **Limit check.** Set $g_s=0$: the ghost action reduces to a free scalar determinant that decouples, leaving the QED gauge-fixing sector. Set $e=0$: the photon gauge-fixing disappears, leaving the Yang–Mills ghost system. Identify which terms disappear and which discrete labels remain, then compare with the corresponding QCD, QED, or free-layer article.
3. **Boundary and review check.** Verify that no retained equation contains a scalar, weak boson, neutrino, Yukawa, or flavour-mixing entry. If a sentence mentions such an object, it must be stating only what is deleted or comparing with the Standard Model parent.

### Relation to the Rest of the Category

The promotion turns [The Complete Lagrangian Density](the-complete-lagrangian-density-of-qcd-plus-qed.html) into the generating functional of [The Chain of QCD+QED](the-chain-of-qcd-plus-qed-the-generating-functional-the-colour-and-electric-traces-and-the-cross-section.html) and the Feynman rules of [The Feynman Rules](the-qcd-plus-qed-feynman-rules-three-propagators-the-quark-gluon-and-quark-photon-vertices-and-the-tree-amplitudes.html).

The review standard for this article is agreement with the two parent descriptions: [the QCD category](../physics.html#biquaternion-universe-quantum-chromodynamics-qcd) and [the QED category](../physics.html#biquaternion-universe-quantum-electrodynamics-qed), together with the full Standard Model comparison in [The Complete Lagrangian Density of the Standard Model](../articles_physics/the-complete-lagrangian-density-of-the-standard-model.html). The article is complete when every displayed equation is fixed by those definitions, every number is either derived or clearly labelled as an input or a corner approximation, and every cross-link points to an existing article in the corpus.

## Further Reading

- [The Promotion of QCD: Mode Expansions, Gauge Fixing and the Ghosts](../articles_physics/the-promotion-of-the-gluon-quark-system-mode-expansions-the-gauge-fixed-action-and-the-ghost.html) — the colour factor's ghosts and modes.
- [The Complete Lagrangian Density of QCD+QED](the-complete-lagrangian-density-of-qcd-plus-qed.html) — the classical density promoted here.
- [The QCD+QED Feynman Rules](the-qcd-plus-qed-feynman-rules-three-propagators-the-quark-gluon-and-quark-photon-vertices-and-the-tree-amplitudes.html) — the propagators and vertices that follow.
- [The Free Layer of QCD+QED](the-free-layer-of-qcd-plus-qed-one-photon-eight-gluons-and-nine-charged-fermions.html) — the free mode expansions.
- [The Two Beta Functions of QCD+QED](the-one-loop-coefficient-of-qcd-plus-qed-the-two-beta-functions-the-sign-of-b-0-and-the-screening-of-alpha.html) — where gauge independence is used.
