# __The Generating Functional of the Standard Model: Sources, Fixing, the Ghosts and the Angle__

----> <a href="../articles_physics_simplified/the-generating-functional-of-the-standard-model-sources-fixing-the-ghosts-and-the-angle_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** The broken phase has forty-nine rows and nineteen parameters. What is its generating functional, and which of the four things the density carries — sources, a fixing, ghosts, an angle — is a choice and which is forced?

**The answer.**

$$
\boxed{\;Z[\tilde J]=\int\mathcal{D}A\,\mathcal{D}H\,\mathcal{D}\tilde{Ξ}\,\mathcal{D}\bar{\tilde{Ξ}}\,\mathcal{D}c\,\mathcal{D}\bar c\;
\exp\Bigl(i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}}+i\theta_{\mathrm{QCD}}\Bigr),
\qquad \theta_{\mathrm{act}}=2\pi\,\mathrm{Re}\,S,\qquad
\theta_{\mathrm{QCD}}=\theta\,n;\;}
$$

one integral, four carriers, and a source on each; a fixing with one parameter or four; twelve ghost fields; and one angle that multiplies no row.

**Three statements, and the third is the one a reader forgets.** The roster is the broken phase's content and not a list of convenience: twelve gauge fields, one real scalar, twelve species in twenty-four chiral slots, and the ghosts that the fixing forces. The fixing is where the model makes a choice — unitary gauge against $R_{\xi}$, one parameter against four — and the choice changes the determinants and not the physics. And the angle enters as a phase per winding and not as a term in the measure, so it is a parameter of $Z$ that no source can probe.

**The scope.** Below $M_{\mathrm{VR}}$, at $\langle H\rangle=v/\sqrt2$ with $v=8.05\times10^{-18}$, over the forty-nine rows of the density, at the order of the density and one loop only where a determinant is quoted.

**Position.** The first article of the chain that follows *The Complete Action of the Standard Model*, and the model's instantiation of step 6. The general statements are [The Generating Functional](the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html)'s; the fixing is [Fixing the Representative](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html)'s; the chiral measure is [Anomalies and Anomaly Cancellation](anomalies-and-anomaly-cancellation.html)'s. What is kept here is the roster over this model's rows, the two gauges read against each other, and the one sentence that separates the expansion point from a gauge choice.

## The Roster over Forty-Nine Rows

**A source per carrier, and the carriers are the content's.** The broken phase's content is twelve gauge fields, one real scalar, twelve species in twenty-four chiral slots; the fixing adds twelve ghosts. The roster follows.

| source | multiplies | statistics | real slots | what its derivative gives |
|---|---|---|---:|---|
| $J_{A}$ | the twelve gauge fields | even | $12\times4=48$ components | $\langle A\rangle_{\tilde J}$ |
| $J_{H}$ | the scalar doublet $H$ | even | $4$ real components | $\langle H\rangle_{\tilde J}$, the order parameter’s response, and the Goldstones’ |
| $J_{\tilde{Ξ}},\bar J_{\bar{\tilde{Ξ}}}$ | the twenty-four chiral slots | odd | $24$ species slots | the fermion bilinears and the chiral correlators |
| $J_{c},\bar J_{\bar c}$ | the twelve ghosts | odd | $12$ pairs | the ghost correlators, and no shift of the vacuum |

**Four real components and not one, because the integral is written in $R_\xi$.** The density’s unitary-gauge form has one real scalar; the covariant form the integral uses has the doublet’s four — the physical $H$ and the three Goldstones that the fixing keeps and that the longitudinal vectors absorb only in the unitary limit. A roster written with one scalar slot would lose the three fields that carry the $\zeta$-dependence, and with them the Ward identity the rest of the article uses. The gauge fields are counted at four components for the same reason: in unitary gauge they would be twelve vectors of three components plus the eaten Goldstones, which is the same content counted twice.

**Why the fermion sources are chiral and this is not a detail.** The broken phase's fermions are chiral: the twenty-four slots split into twelve species with definite handedness under the surviving group, and a source on a left-handed slot is independent of a source on a right-handed one. A vector-like source would generate only the sum of the two and would lose exactly the correlators the anomaly is about. The general article's rule — an odd field takes an odd source — is satisfied, and the chiral split is the model's addition to it.

**Why the ghost count is twelve and not one.** The fixing is imposed on the group the density is written on, $\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)$: eight generators from the colour octet and four from the electroweak factor, three for $\mathrm{SU}(2)$ and one for the hypercharge. Twelve is the dimension of that group. The fixing is written *before* the breaking, which is why the electroweak part contributes four pairs and not the two that the broken group $\mathrm{SU}(3)_{c}\times\mathrm{U}(1)_{\mathrm{em}}$ would give — a ghost count taken after the breaking would be ten, and the two eaten Goldstones would be missing from exactly the place their cancellation is needed.

**The forty-nine rows are not the roster.** The rows are the invariants of the density; the roster is the carriers they are built from. Four carriers give four sources, and the forty-nine rows are what those carriers' derivatives generate. A count that adds the two numbers is a count of two different things, which is the trap the census's three confirmations exist to avoid: $47+2=49$ rows, $47+6=53$ vertices, $47-11-8-8=20$ blocks.

## The Fixing: Unitary against $R_{\xi}$

**What a fixing has to do.** The quadratic part of the broken phase's Lagrangian is not invertible: it is flat along the gauge orbits, because a pure gauge configuration has $F=0$ and the density is quadratic in $F$. A fixing functional makes it invertible, and the functional chosen here is a Gaussian in a gauge condition $G_{a}$ with one weight $\zeta$.

**Two gauges, one formula.** The electroweak fixing carries one functional per generator,

$$
G_{a}=\sum_{\imath}\frac{\partial W_{a,\imath}}{\partial R_{\imath}}-\zeta M_{W}\xi_{a},
\qquad
G_{Z}=\sum_{\imath}\frac{\partial Z_{\imath}}{\partial R_{\imath}}-\zeta M_{Z}\xi_{0},
$$

with the neutral entries written in $(W_{1},W_{2},W_{3},B)$ as $\partial\cdot W_{3}-\zeta M_{W}\xi_{3}$ and $\partial\cdot B+\zeta M_{Y}\xi_{3}$. At $\zeta\to0$ the condition is the Landau-type one and the Goldstones are massless, their poles sitting on top of the transverse ones; at $\zeta\to\infty$ the Goldstones are frozen at their mass $\zeta M$ and the gauge is the unitary one. The interpolation is not a family of theories: it is one theory written with one parameter whose value cancels on shell.

**What the two gauges do to the determinants.**

- **Unitary gauge** removes the Goldstone and ghost determinants entirely, at the price of a propagator that grows like $p^{2}/M^{2}$ at high momentum — which makes a loop integral at this rung non-renormalisable by power counting and forces the computation into a different gauge.
- **$R_{\xi}$** keeps the Goldstones and the ghosts, keeps every propagator falling like $1/p^{2}$, and moves the $\zeta$-dependence into a pole at $p^{2}=\zeta M^{2}$ shared by the Goldstone and the ghost. At $\zeta=1$ that pole coincides with the physical one, and the cancellation of the $\zeta$-dependence is a cancellation of residues.

**The choice, stated as a choice.** Unitary gauge is a statement about external states and $R_{\xi}$ is a statement about loops; a computation that mixes them without saying so is computing in one gauge and reading in another. The corpus's fixing article makes the choice explicit, and this article inherits it: the integral is written in $R_{\xi}$ with one common $\zeta$, and the four parameters $\zeta_{W},\zeta_{Z},\zeta_{A},\zeta_{g}$ are available where a computation needs them separately.

**The QCD fixing is the ordinary one.** Three colours give eight generators and eight ghosts, the Lorenz condition with one parameter, and no Goldstone because $\mathrm{SU}(3)_{c}$ is unbroken. The two fixings are independent, which is why the ghost sector is a sum of two parts and why the $\zeta$-dependence of the electroweak part cannot be cancelled by the QCD part.

## The Ghosts, and What They Are For

**They are the Jacobian, written as a field.** The Faddeev–Popov identity inserts unity as $\mathcal{J}_{\mathrm{FP}}[A]\int\mathcal{D}U\,\delta(G[A_{U}])=1$, and the $\delta$-functional is traded for a Gaussian weight, leaving the determinant of the operator $\partial G/\partial\alpha$. Writing that determinant as an integral over Grassmann fields is what puts twelve ghosts in the action.

**Three statements about them, each a check.**

- **Their number is the group's dimension.** Twelve: eight for $\mathrm{SU}(3)_{c}$ and four for the electroweak factor at the unbroken level. A fourth-generation-like counting error would show up here first.
- **Their masses are $\zeta$-dependent.** The ghost's mass term is proportional to $\zeta M^{2}$, the same $\zeta M^{2}$ as the Goldstone's, and the coincidence is not an accident: the two are the two halves of one Jacobian.
- **They cancel nothing by themselves.** The ghost's contribution to a loop is a determinant raised to $-1$, and it cancels the unphysical part of the vector's determinant. A computation that drops the ghosts does not get a gauge-invariant answer; it gets a $\zeta$-dependent one.

**What they do to $Z$.** The ghost integral is a determinant, the determinant is field-dependent at a general background, and at the broken vacuum it is field-independent in the same sense as the primordial connection's: the masses come from $v$ and not from the fluctuation. That is why the one-loop results of this phase can be quoted as determinants of the matter sector with the gauge sector's silent — and why they are silent only at the vacuum.

## $\theta_{\mathrm{QCD}}$: The Angle as a Phase

**The angle multiplies no row, and that is the nineteenth parameter's whole story.** Eighteen constants carry the forty-seven rows; the nineteenth multiplies none of them, and its integral is the winding number:

$$
\theta_{\mathrm{QCD}}\;=\;\theta\,n,
\qquad
n=\frac{g_{s}^{2}}{32\pi^{2}}\int d^{4}x\,F_{a,\imath\jmath}\tilde F_{a,\imath\jmath}\in\mathbb Z .
$$

So in $Z$ the angle is a phase $e^{i\theta n}$ multiplying each topological sector, and it is not a term in the measure, not a source and not a coupling.

**Three consequences.**

- **The phase is periodic in $\theta$ with period $2\pi$**, because $n$ is an integer. A shift $\theta\to\theta+2\pi$ is a relabelling of the sectors and not a change of theory.
- **It is $CP$-odd.** $\theta\to-\theta$ is $CP$, so a nonzero $\theta$ breaks $CP$ in the strong sector, and the corpus's measured bound on the neutron's electric dipole moment is what makes $\theta$ small in the world.
- **It has a susceptibility.** $\chi_{t}=\partial^{2}E/\partial\theta^{2}\big|_{\theta=0}$ is the second derivative of the vacuum energy, and it is the quantity a lattice computation reports; the corpus's lattice category has the object and not the number.

**Why it is not removable here.** Above $M_{\mathrm{VR}}$ the analogous angle is removed by a chiral rotation of the sixteen, because the rotation is a symmetry of the measure and the phase is a total derivative. Below $M_{\mathrm{VR}}$ the rotation that would remove $\theta$ is the axial $\mathrm{U}(1)_{A}$, and it is anomalous: the rotation moves $\theta$ and simultaneously changes the measure, so the angle cannot be rotated away without moving something else. The failure of the removal at this rung is the axial anomaly, read as a statement about a parameter rather than about a triangle.

## The Angle's Arithmetic: The Winding, and Why a Rotation Moves It

**The density is a total derivative, and that is what makes the angle a parameter.** In four dimensions the pseudoscalar density is the divergence of a Chern–Simons current,

$$
\sum_{a,\imath,\jmath}F_{a,\imath\jmath}\tilde F_{a,\imath\jmath}=\sum_{\imath}\partial_{\imath}K_{\imath},
\qquad
K_{\imath}=2\sum_{\jmath,\rho,\sigma}\sum_a\epsilon_{\imath\jmath\rho\sigma}\Bigl(A_{a,\jmath}\partial_{\rho}A_{a,\sigma}+\tfrac{2}{3}g_{s}\sum_{b,c}f_{abc}A_{a,\jmath}A_{b,\rho}A_{c,\sigma}\Bigr),
$$

so its integral over a closed manifold is zero and its integral over $\mathbb R^{4}$ is a surface term at infinity. Two consequences follow and they are the whole section: the operator adds no local dynamics, and its integral depends only on the behaviour at the boundary.

**The quantisation.** For the surface term to be a property of the field and not of the gauge, it must be invariant under a large gauge transformation, and the invariance forces the integral to be an integer multiple of $32\pi^{2}/g_{s}^{2}$:

$$
n=\frac{g_{s}^{2}}{32\pi^{2}}\int d^{4}x\,F\tilde F\in\mathbb Z .
$$

The argument is the one the corpus states for the analogous primordial object: a large gauge transformation with unit winding changes $K$'s surface integral by $32\pi^{2}/g_{s}^{2}$, and a phase $e^{i\theta n}$ is well defined only if the change is absorbed by $2\pi$. So $\theta$ is an angle in the literal sense — a coordinate on a circle — and the period is $2\pi$ and not a convention.

**Why a chiral rotation moves it, and what it cannot move.** The axial rotation of the quarks is anomalous, and the anomaly is exactly this density: rotating the quark fields by $\alpha$ shifts

$$
\theta\;\longrightarrow\;\theta+2\,\mathrm{tr}\,\alpha ,
$$

and simultaneously rotates the mass matrix, so the combination

$$
\bar\theta=\theta+\arg\det M_{q}
$$

is invariant. That is the physical angle: the strong $CP$ parameter is not $\theta$ alone, and a computation that quotes $\theta$ without the mass matrix's phase is quoting a gauge-dependent half of one number. In this phase with real Yukawas, $\arg\det M_{q}=0$ or $\pi$, so $\bar\theta$ and $\theta$ differ by a discrete amount and the distinction is invisible in practice — which is exactly why it must be stated, because a reader who later introduces a phase will need it.

**Why the parameter cannot be removed here, stated as arithmetic.** Above $M_{\mathrm{VR}}$ the analogous rotation is a symmetry of the sixteen and it moves the measure by nothing, so the primordial $\theta_{4}$ is rotated away to zero in one step. Below, the rotation that would remove $\theta$ is the same axial rotation, and it moves the measure by the anomaly; so the removal moves the angle into the mass matrix's phase and back. The angle is unremovable for the reason a coordinate is unremovable from a circle: a rotation is a change of coordinate, and the invariant is the point, not the coordinate.

**Three checks the arithmetic offers.**

- **The period is $2\pi$ and the density's integral is an integer**, so $\theta$ and $\theta+2\pi$ are the same theory and a physical quantity must be periodic. The topological susceptibility $\chi_{t}=\partial^{2}E/\partial\theta^{2}$ is the curvature of that circle's energy, and it is what a lattice computation reports.
- **The operator's dimension is four and its coefficient is dimensionless**, so $\theta$ does not run: a change of scale cannot move a coordinate on a circle, which is [the subtraction article](the-subtraction-and-the-nineteen-parameters-what-the-counterterms-do-not-add.html)'s statement read as arithmetic rather than as topology.
- **The angle is $CP$-odd and the observable is an electric dipole moment.** $\theta\to-\theta$ under $CP$, so a nonzero $\bar\theta$ induces a neutron electric dipole moment linear in $\bar\theta$; the measured bound is what makes the parameter small in the world, and the corpus quotes the bound and not a derivation of its smallness.

**What the section adds to the roster.** One item: the angle is the only entry in this phase's parameter list whose value is fixed by a measurement of $CP$ violation rather than by a cross section, and the only one whose smallness the theory does not explain. That is a statement about the list, and it is the one place where the nineteen are not nineteen of a kind.

## The Chiral Measure and the Four Conditions

**The measure of a chiral fermion is not invariant, and the anomaly is what the non-invariance is.** The chiral measure's phase changes under a rotation of the fields by the index of the Dirac operator, and the change is the triangle coefficient $\mathrm{tr}_{R}[T_{a}\{T_{b},T_{c}\}]$. For $Z$ to be a functional of the gauge field alone, the coefficients must vanish for every triple of generators the theory gauges, and that is a condition on the spectrum.

**The four conditions, verified and transcribed.** $\sum Y=0$, $\sum Y^{3}=0$, $\sum YT_{3}^{2}=0$, and the sum over the triplet index: four conditions on the hypercharges and the multiplicities, verified generation by generation in [the anomaly article](anomalies-and-anomaly-cancellation.html) and **transcribed** rather than derived. The framework has no chiral symmetry group of its own — the central phase is vector-like — so it cannot derive the spectrum from which the conditions are read, and the article says so in as many words.

**What the conditions do to $Z$.** They make the measure's phase cancel between the twelve species, so $Z$'s dependence on the gauge field is through the action and not through a phase. Without them the integral would be a section of a line bundle rather than a function, and every statement about a correlator would need a choice of trivialisation.

**What they do not do.** They do not fix the hypercharges uniquely, they do not explain why the spectrum is what it is, and they do not make the theory anomaly-free at every order: the four conditions are the triangle's, and the higher-order consistency conditions are separate and are not checked here.

## $\langle H\rangle=v/\sqrt2$ as the Expansion Point, and Why It Is Not a Gauge Choice

**The distinction, in one paragraph.** A gauge choice says which representative of an orbit is written; an expansion point says which field configuration the perturbation series is organised about. The vacuum expectation value is the second and not the first: $\langle H\rangle=v/\sqrt2$ with $v=8.05\times10^{-18}$ is a statement about the minimum of the potential, invariant under the gauge group in the sense that every gauge copy of it is also a minimum. The fixing then chooses one copy, and the two operations are independent — which is why the theory has both a Higgs mechanism and a gauge parameter, and why neither implies the other.

**Three consequences for the roster.**

- **The scalar's source probes a nonzero background.** $\langle H\rangle_{\tilde J}$ at $\tilde J=0$ is $v/\sqrt2$ and not zero, so the one-point function of the scalar is a number the model supplies rather than a number the calculation returns. That is the difference from the primordial rung, where the same object is zero.
- **The fermion and vector masses are $v$'s.** $M_{W}=gv/2$, $M_{Z}=\sqrt{g^{2}+g'^{2}}\,v/2$, $m_{f}=y_{f}v/\sqrt2$: three relations, one parameter, and the reason the phase has nineteen parameters and not twenty-two.
- **The Goldstones are the fluctuation's.** Three of the four scalar components are the Goldstones of the broken generators, and they are in the roster as part of $H$; their coupling to the sources is what makes the equivalence theorem a statement about $Z$ rather than about an amplitude.

**The one sentence that keeps this article honest.** The expansion point is a property of the potential; the gauge is a property of the integral; and a computation that confuses them will attribute a gauge dependence to the vacuum or an invariance to the fixing.

## The Measure, Written Out

**Four measures, and three of them are ordinary.** The gauge measure is the translation-invariant one on the affine space of connections, one factor per simple or Abelian piece; the scalar's is the flat measure on one real component; the ghost's is Berezin on twelve fields. None of the three carries a phase, and none of them is where the theory's subtleties live.

**The fermion's does.** The twenty-four chiral slots are not a vector-like set: left-handed and right-handed slots transform in conjugate representations, and the measure that is invariant under one rotation is not invariant under the other. The invariant object is the product of the two measures with a phase, and the phase is the Jacobian of the rotation:

$$
\mathcal{D}\tilde{Ξ}\,\mathcal{D}\bar{\tilde{Ξ}}\;\longrightarrow\;
\mathcal{D}\tilde{Ξ}\,\mathcal{D}\bar{\tilde{Ξ}}\;\exp\Bigl(i\,2\pi\,\mathcal{A}[\alpha,A]\Bigr),
\qquad
\mathcal{A}[\alpha,A]=\frac{1}{2\pi}\cdot\frac{1}{16\pi^{2}}\int\alpha\,\mathrm{tr}\bigl[F\tilde F\bigr]+\cdots,
$$

where the coefficient is the triangle's. The statement is worth separating from the action's: the density is invariant under the chiral rotation, and the measure is not. That difference *is* the anomaly, and everything the corpus says about anomaly cancellation is a statement about this line.

**Why the measure's phase must cancel between species.** The phase is a functional of the rotation's parameter and of the gauge field. For $Z$ to be a functional of the gauge field alone — that is, for the theory to be a theory of one field and not a section of a bundle — the phases of the twelve species must sum to zero for every parameter and every gauge field. That is exactly the four conditions, read as a statement about the measure rather than about a triangle diagram, and it is why the conditions are called cancellation conditions and not consistency conditions: something is being cancelled, and it is this phase.

**The sign conventions, and the two that matter.** A closed fermion loop carries a minus, and a closed ghost loop carries a minus; the two minus signs come from the Berezin measure and from the determinant's exponent, and they are the reason the beta functions' signs are what they are. A computation that treats a ghost loop as a bosonic one gets the sign of the asymptotic freedom wrong, which is the largest error this section can prevent.

**What the measure does not do.** It does not fix the normalisation of $Z$: an overall constant multiplies every correlator and cancels in every ratio, which is why the corpus never quotes it. It does not depend on $\zeta$: the fixing changes the action and not the measure, and that asymmetry is the reason the $\zeta$-dependence cancels in amplitudes and not in $\Gamma$.

## Checks

1. **The roster closes.** $48+1+24+12=85$ source slots; the content is $12\times4+1+24=73$ field slots and the ghosts add $12$, and the difference is the gauge redundancy the fixing removes from the field count and not from the sources. $\checkmark$
2. **The ghost count is the group's dimension.** Eight for $\mathrm{SU}(3)_{c}$ and four for the electroweak factor, twelve in all; a thirteenth would be a generator the group does not have. $\checkmark$
3. **The angle is a phase.** $\theta_{\mathrm{QCD}}=\theta n$ with $n\in\mathbb Z$, periodic in $\theta$ with period $2\pi$, and absent from the row list: $18+1=19$. $\checkmark$
4. **The four conditions are the triangle's.** $\sum Y$, $\sum Y^{3}$, $\sum YT_{3}^{2}$ and the triplet sum; each vanishes generation by generation. $\checkmark$
5. **The masses come from one number.** $M_{W}$, $M_{Z}$ and $m_{f}$ are $v$ times a coupling or a Yukawa, so the three are not three parameters. $\checkmark$

## Summary

The Standard Model's generating functional is one integral over four carriers, with a source on each and a fixing that forces twelve ghosts into the roster. The fixing is where the model chooses — unitary gauge or $R_{\xi}$, one parameter or four — and the choice moves the determinants and not the physics. The angle is the nineteenth parameter and it is a phase per winding sector, not removable here because the rotation that would remove it is anomalous. The chiral measure is where the four cancellation conditions live, and they are transcribed and not derived. And the expansion point is $v/\sqrt2$, a property of the potential and not of the gauge.

## Summary of Notation

| symbol | meaning |
|---|---|
| $J_{A},J_{H},J_{\tilde{Ξ}},J_{c}$ | the four sources, on the gauge fields, the scalar, the chiral slots and the ghosts |
| $\zeta$ (or $\zeta_{W},\zeta_{Z},\zeta_{A},\zeta_{g}$) | the gauge parameter or parameters of the fixing |
| $\theta$ | the strong $CP$ angle, the nineteenth parameter |
| $n$ | the winding number, $\frac{g_{s}^{2}}{32\pi^{2}}\int F\tilde F$ |
| $\chi_{t}$ | the topological susceptibility, $\partial^{2}E/\partial\theta^{2}$ |

## Further Reading

- [The Generating Functional: The Source, the Vacuum Subtraction and the Taylor Expansion](the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html), the general statement.
- [Fixing the Representative in the Electroweak Theory](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html), for $R_{\xi}$, the ghosts and the equivalence theorem.
- [Anomalies and Anomaly Cancellation](anomalies-and-anomaly-cancellation.html), for the chiral measure and the four conditions.
- [The Complete Lagrangian Density of the Standard Model](the-complete-lagrangian-density-of-the-standard-model.html), for the rows and the parameter count.
- [Electroweak Symmetry Breaking](electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.html), for $v$ and the three mass relations.
