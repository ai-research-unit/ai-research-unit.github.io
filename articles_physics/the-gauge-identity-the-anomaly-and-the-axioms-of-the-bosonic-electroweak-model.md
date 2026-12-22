# __The Gauge Identity, the Anomaly and the Axioms of the Bosonic Electroweak Model__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-gauge-identity-the-anomaly-and-the-axioms-of-the-bosonic-electroweak-model_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The axioms of the bosonic electroweak model are: four gauge connections of $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$; one complex scalar doublet with $Y=1/2$; local dimension-four terms; and four parameters. The quantum gauge identity (Ward/Slavnov–Taylor) holds and there is no perturbative gauge anomaly, because there are no chiral spin-half fields to produce a triangle anomaly.

**The answer.**

$$
\boxed{\;
G=\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y,\quad
4\text{ connections},\quad
1\text{ doublet},\quad
\dim\le4,\quad
4\text{ parameters};\;}
$$

$$
\boxed{\;
\mathcal S(\Gamma)=0,\qquad
\mathcal A_{\text{pert}}=0\ \text{identically (no chiral spin-half fields)}.\;}
$$

The first box is the field content and the second the quantum identity. The nonperturbative sphaleron winding is a property of the bosonic gauge field and carries no fermion-number anomaly because no fermion-number current exists.

## The Gauge Identity

The BRST identity (Slavnov–Taylor) of the gauge-fixed theory is

$$
\mathcal S(\Gamma)=0,
$$

which implies the Ward identities for the electromagnetic current and the Slavnov–Taylor identities for the non-abelian $W$ currents. The identity constrains the counterterms to gauge-invariant dimension-four operators and makes physical amplitudes independent of the gauge parameter $\zeta$.

The perturbative gauge anomaly is the failure of the regularised measure to be invariant under $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$. It is local and dimension four:

$$
\mathcal A\propto\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}
\left[A_2\operatorname{tr}(W_{\imath\jmath}W_{\rho\sigma})+B\,B_{\imath\jmath}B_{\rho\sigma}
+C\operatorname{tr}(\tau_{a}W_{\imath\jmath})B_{\rho\sigma}\right],
$$

with coefficients given by the triangle sums over left-handed chiral fields. In the bosonic electroweak model there are no chiral spin-half fields, so all three triangle sums are identically zero. The anomaly vanishes trivially; no hypercharge cancellation condition is required.

## Axioms and Consequences

| Axiom | Statement | Consequence |
|---|---|---|
| group | $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ | four connections; $\tan\theta_W=g_{\mathrm Y}/g$ |
| scalar | one complex doublet, $Y=1/2$ | breaking to $\mathrm{U}(1)_{\mathrm{em}}$; $M_W=\hat g\,v/2$, $M_Z=M_W/\cos\theta_W$ |
| dimension | local terms of dimension $\le4$ | renormalisability; four parameters |
| no spin-half fields | no chiral fields | no gauge anomaly; no fermion mass or mixing |
| no colour gauge | no $\mathrm{SU}(3)$ | no colour connection, vertex, ghost or $\theta$ term |

The three perturbative anomaly conditions of the parent Standard Model are empty here; there is no hypercharge assignment of matter fields to cancel. The doublet's hypercharge $Y=1/2$ is fixed by the electric charge of the eaten Goldstone and the definition of $Q=T_3+Y$; it is not constrained by an anomaly sum.

## The Topological Sector

The bosonic gauge theory has a nontrivial vacuum structure because $\pi_3(\mathrm{SU}(2))=Z$: there are winding-number sectors and a sphaleron saddle of [The Sphaleron](the-sphaleron-in-the-bosonic-electroweak-model-the-barrier-without-fermions.html). The theta term $\theta\,F\tilde F$ is a total derivative and is not included in the category's density; its coefficient is deleted with the vacuum-angle block.

The sphaleron is a classical saddle and does not violate any conserved fermion number, because the bosonic model has no fermion-number current and no spin-half field to carry it. The only charge is the gauge charge of the connections and the scalar doublet; the gauge symmetry is unbroken at the level of the quantum identity and the sphaleron winding does not change the physical spectrum.

## The Axioms Are Tight

From the axioms follow:

- the photon is massless;
- $M_W=\hat g\,v/2$ and $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$;
- the physical spectrum is $12$ degrees of freedom: three massive vectors at three polarisations, the photon at two, and the Higgs at one;
- the potential is stable under one-loop running because there is no Yukawa term;
- there is no colour coupling, no colour ghost, no $\theta_{\mathrm{QCD}}$ term and no colour anomaly;
- there is no spin-half field, no Yukawa coupling, no mixing matrix, no fermion mass and no perturbative gauge anomaly.

Conversely, the gauge identity, locality and the stated field content force the dimension-four Lagrangian of [The Complete Lagrangian Density](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html).

## The Axioms Stated Precisely

The bosonic electroweak model is defined by the following axioms:

1. **Gauge group.** The local gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$, with three $\mathrm{SU}(2)_L$ connections $W_{a,\imath}$ and one hypercharge connection $B_{\imath}$.
2. **Scalar representation.** There is one complex scalar doublet $H$ in the fundamental of $\mathrm{SU}(2)_L$ with hypercharge $Y_{\mathrm{hch}}=\tfrac12$. There are no other scalar fields.
3. **Locality and dimension.** The Lagrangian is local and contains operators of mass dimension at most four. It is Lorentz invariant and Hermitian.
4. **Parameters.** There are four independent parameters: $g$, $g_{\mathrm Y}$, $\mu^2$ and $\lambda$, or equivalently $g$, $g_{\mathrm Y}$, $v$ and $m_h$ after the tadpole condition.
5. **Absence of spin-half and colour fields.** There are no spin-half fields, no colour gauge group, no colour connections and no gluons. These are structural deletions, not fields set to zero.

The axioms are minimal in the sense that no further field or interaction is required for renormalisability and gauge invariance. The gauge group fixes the connection content; the scalar representation fixes the hypercharge and the electric charge through $Q=T_3+Y$; locality and dimension four fix the five operators of the density; the tadpole condition trades $\mu^2$ for $v$. Every other quantity in the model — the vector masses, the Higgs couplings, the gauge self-interactions and the running coefficients — is a consequence of these axioms.

## The Gauge Identity and BRST

The quantum gauge identity is the Slavnov–Taylor identity

$$
\mathcal S(\Gamma)=0,
$$

which is the quantum version of the BRST invariance of the gauge-fixed action. The BRST charge $Q_{\mathrm{BRST}}$ is nilpotent, $Q_{\mathrm{BRST}}^2=0$, and acts on the gauge connections, ghosts, antighosts and scalar fields. The physical Hilbert space is the ghost-number-zero cohomology of $Q_{\mathrm{BRST}}$. The Slavnov–Taylor identity implies the Ward identities for the unbroken $\mathrm{U}(1)_{\mathrm{em}}$ current and the Slavnov–Taylor identities for the non-abelian $\mathrm{SU}(2)_L$ currents, and it ensures that physical amplitudes are independent of the gauge parameter $\xi$. It also constrains the divergent counterterms to gauge-invariant dimension-four operators, which is the basis of the renormalisability proof of [The Regulator and the Subtraction](the-regulator-and-the-subtraction-of-the-bosonic-electroweak-model-gauge-fixing-the-slavnov-taylor-identity-and-the-counterterms.html).

The identity holds at tree level and at every loop order in a gauge-invariant regulator. The only possible obstruction is the gauge anomaly, which is the failure of the regularised measure to preserve the BRST symmetry. The anomaly is a local dimension-four polynomial in the curvatures and ghosts with coefficients given by the triangle sums over chiral spin-half fields. In the bosonic model there are no chiral spin-half fields, so the coefficients are empty sums and the anomaly vanishes identically. There is no need to cancel hypercharge traces between quarks and leptons, as in the parent Standard Model; the anomaly-free condition is satisfied trivially. There is also no Witten global $\mathrm{SU}(2)$ anomaly, which requires an odd number of chiral $\mathrm{SU}(2)$ doublets; here there are zero chiral doublets. The nonperturbative sphaleron structure is not an anomaly of the gauge symmetry in this sense; it is a topological property of the gauge-field configuration space and does not imply a violation of any fermion number because no fermion-number current exists.

## Consequences of the Axioms

From the axioms follow a number of structural statements:

- **Photon masslessness.** The vacuum $H_0=(0,v/\sqrt2)^T$ is annihilated by $Q=T_3+Y$; the unbroken $\mathrm{U}(1)_{\mathrm{em}}$ protects the photon mass. The neutral mass matrix has a zero eigenvalue identically.
- **Vector masses.** The scalar kinetic term gives $M_W=\hat g\,v/2$ and $M_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,v/2$; the mass ratio $M_Z/M_W=1/\cos\theta_W$ and the tree-level custodial relation $\rho=1$ follow from the single-doublet structure.
- **Physical spectrum.** The broken phase has three massive vectors with three polarisations each, the photon with two and the Higgs with one, total $12$; the symmetric phase has four massless vectors (eight) plus four real scalars, total $12$.
- **Gauge self-interactions.** The two triple and four quartic vertices are fixed by $g,g_{\mathrm Y}$ (or $e,\theta_W$); there is no independent triple or quartic coupling.
- **Higgs couplings.** The $hVV$, $h^2VV$, $h^3$ and $h^4$ couplings are fixed by $M_W,M_Z,m_h,v$; there is no independent scalar cubic or quartic parameter beyond $m_h$ and $v$.
- **Stability.** The one-loop quartic beta is positive at the physical point because there is no top-Yukawa term; the potential is stable under one-loop running, with a triviality Landau pole at an exponentially high scale.
- **Absences.** There is no colour coupling, colour ghost, $\theta_{\mathrm{QCD}}$ term or colour anomaly; there is no spin-half field, Yukawa coupling, mixing matrix, fermion mass or perturbative gauge anomaly.

Conversely, the gauge identity, locality, the field content and the dimension-four restriction force the Lagrangian of [The Complete Lagrangian Density](the-complete-lagrangian-density-of-the-bosonic-electroweak-model.html). The five operators are the unique gauge-invariant dimension-four operators built from the four connections and the doublet. Any additional operator would either exceed dimension four, break one of the gauge symmetries, or require a field that is absent. Thus the axioms determine the model completely, with no freedom beyond the four parameters and the choice of field normalization.

## The Topological Sector and the Anomaly Distinction

The bosonic gauge theory has a nontrivial vacuum structure because $\pi_3(\mathrm{SU}(2))=Z$: the space of gauge-field configurations has winding-number sectors, and there is a static sphaleron saddle between adjacent vacua. The theta term $\theta F_{a,\imath\jmath}\widetilde F_{a,\imath\jmath}$ is a total derivative and is not included in the density; its coefficient is deleted with the vacuum-angle block. The sphaleron is a classical saddle of the bosonic energy functional and contributes to the finite-temperature transition rate; it changes the Chern–Simons number by one.

It is important to distinguish this topological statement from the anomaly statement. In the parent Standard Model with chiral fermions, the anomaly equation relates the change of Chern–Simons number to a change of fermion number, and the sphaleron is said to violate baryon and lepton number. In the bosonic model there is no fermion-number current and no chiral spin-half field, so there is no anomaly equation of that form and no fermion-number observable to change. The sphaleron remains a bosonic saddle and a topological transition, but it does not violate any number conservation law because no such number is carried by the fields. The gauge anomaly vanishes identically, and the topological sector is purely bosonic.

## Checks on the Axioms and Identity

First, the field content is four connections and one doublet, with dimension-four locality and four parameters. Second, the Slavnov–Taylor identity holds, the counterterms are gauge invariant and physical amplitudes are $\xi$-independent. Third, the perturbative anomaly coefficients vanish identically because there are no chiral spin-half fields; no hypercharge cancellation condition is imposed. Fourth, there is no Witten global anomaly because there are no chiral doublets. Fifth, there is no colour anomaly, colour theta term or colour instanton; the sphaleron winding is bosonic and carries no fermion number. Sixth, the physical content is a massless photon, massive $W_{\pm}$ and $Z$, and one Higgs, with twelve states. Seventh, the consequences listed above follow from the axioms and exhaust the structure of the model. These checks show that the axioms are tight and that the gauge identity and trivial anomaly are consistent with the complete density and the four-parameter counting.

## Standing

The parent axioms are [The Gauge Identity, the Anomaly and the Axioms of the Electroweak Model](the-gauge-identity-the-anomaly-and-the-axioms-of-the-electroweak-model.html). The regulator is [The Regulator and the Subtraction of the Bosonic Electroweak Model](the-regulator-and-the-subtraction-of-the-bosonic-electroweak-model-gauge-fixing-the-slavnov-taylor-identity-and-the-counterterms.html). The sphaleron is [The Sphaleron in the Bosonic Electroweak Model](the-sphaleron-in-the-bosonic-electroweak-model-the-barrier-without-fermions.html).

## Checks

1. Four connections, one doublet, dimension-four terms, four parameters.
2. Slavnov–Taylor identity holds; counterterms gauge invariant and $\zeta$-independent.
3. Anomaly coefficients vanish identically because there are no chiral spin-half fields.
4. No hypercharge anomaly cancellation condition is imposed.
5. No colour anomaly, colour theta term or colour instanton; sphaleron winding is bosonic and carries no fermion number.
6. Physical content: massless photon, massive $W_{\pm},Z$, one Higgs, $12$ states.

## Summary

The bosonic electroweak model is defined by four gauge connections, one scalar doublet, dimension-four locality and four parameters. The Slavnov–Taylor identity holds and the perturbative gauge anomaly vanishes identically because there are no chiral spin-half fields.

The sphaleron winding is the only topological structure; it carries no fermion-number anomaly or violation because no fermion-number current exists. There is no colour anomaly, no theta term and no colour sector.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal S(\Gamma)$ | Slavnov–Taylor operator |
| $\mathcal A$ | Gauge anomaly density |
| $\theta_W$ | Weinberg angle |
| $Y$ | Hypercharge |

## Further Reading

- [The Gauge Identity, the Anomaly and the Axioms of the Electroweak Model](the-gauge-identity-the-anomaly-and-the-axioms-of-the-electroweak-model.html). The parent with fermions.
- [The Sphaleron in the Bosonic Electroweak Model](the-sphaleron-in-the-bosonic-electroweak-model-the-barrier-without-fermions.html). The topological sector.
- [The Regulator and the Subtraction of the Bosonic Electroweak Model](the-regulator-and-the-subtraction-of-the-bosonic-electroweak-model-gauge-fixing-the-slavnov-taylor-identity-and-the-counterterms.html). The quantum identity in the counterterms.
