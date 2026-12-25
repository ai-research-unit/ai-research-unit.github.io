# __Black Hole Thermodynamics in Biquaternionic Form__

----> <a href="../articles_physics_simplified/black-hole-thermodynamics-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so $h=c_0=1$ and $\hbar=1/(2\pi)$; every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

A black hole is a thermodynamic system. Its horizon carries a temperature and an entropy, its mass satisfies a first law against variations of its area and its charges, and the relation among its mass and those charges is the Euler relation of a homogeneous system. The purpose of this article is to set out that thermodynamics inside the biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$, in the notation of the companion articles.

The structural spine is a single claim: the four laws of black hole mechanics are the ordinary laws of thermodynamics applied to the horizon. None of the four laws is a new physical law. Each is a geometric identity about a Killing horizon — the constancy of the surface gravity, the first law of Bardeen, Carter, and Hawking, the area theorem, the unattainability of the extremal limit — read through a **dictionary** that maps surface gravity to temperature and horizon area to entropy:

$$
\kappa \;\longleftrightarrow\; T = \frac{\kappa}{4\pi^{2}},
\qquad
A \;\longleftrightarrow\; S = \frac{\pi A}{2},
$$

in the Planck ratios of the Conventions below. What makes the dictionary more than a translation is that it is *consistent*: the geometric quantities defined on the horizon satisfy the thermodynamic relations, with coefficients that are fixed rather than fitted, and the scaling of the black-hole family promotes the first law into a further relation — the Smarr formula — that is not a tautology.

The temperature is not derived here. *Hawking Radiation in Biquaternionic Form* established, from the KMS structure and the mode mixing and verified independently against the Euclidean period, that

$$
T=\frac{\kappa}{4\pi^{2}},
$$

with $\kappa$ the surface gravity of the horizon. This article takes that result as its input, together with the framework interpretation that accompanies it — the horizon-generating flow as the modular flow, the modular Hamiltonian $H_{\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi}$ as a Hermitian element of $\mathbb{B}_{\Psi}$, and the Euclidean period as a period along the intrinsic imaginary time of $\mathbb{B}_{\Phi}$ — and asks what else the horizon's thermodynamics contains. The three things it contains are the **entropy**, the **first law**, and the **Smarr relation**.

Three traps organise the treatment, and one prohibition closes it.

1. The entropy is the area, and the area — not a volume — is the surprising fact. Section "The Entropy Is the Horizon Area" gives the reasons it is the area, and they are not a coincidence: the horizon's intrinsic geometry is two-dimensional; the first law's geometric conjugate to $\kappa$ is $\delta A$; dimensional analysis leaves the area in Planck areas as the only dimensionless combination; and the Euclidean section localises the entropy at the codimension-two locus where the time circle shrinks. The interior "volume" is not even a state function — it depends on the slicing and grows with the age of the hole.
2. The first law must be checked term by term. Its coefficient $\kappa/(8\pi G)$ and the signs of the angular-momentum and charge terms are fixed by the sign conventions of the horizon's angular velocity and potential. Section "The First Law, Term by Term" verifies all three terms for the general Kerr–Newman horizon, symbolically and numerically, and then on each specialisation separately.
3. The Smarr relation is a scaling statement. It is the Euler relation for a weighted-homogeneous mass, and Section "The Smarr Relation, by Scaling" derives it by scaling the black-hole family rather than quoting it. Its weights are $(2,2,1)$ for $(S,J,Ϙ)$, and they are exactly the scaling weights of the area, the angular momentum, and the charge under $g_{\imath\jmath}\to\digamma_{\mathrm{cfm}}^2 g_{\imath\jmath}$. Where an extra dimensionful parameter is present — a cosmological constant — the scaling argument acquires a correction, given in Section "Beyond the Asymptotically Flat Case".

The prohibition is that no microscopic counting is claimed. The entropy $S=\pi A/2$ is a thermodynamic and geometric statement here. The biquaternion framework supplies no microstate count and no horizon Hilbert space; a claim that the entropy has been *counted* would be a defect, and none is made. The framework's informational sector carries a von Neumann entropy functional on its own states, but that is a different object, and it is not the black-hole entropy.

What the framework contributes, and what it imports. The framework houses the effect and its thermodynamics: the material sector $\mathbb{B}_{\Phi}$ carries the four-vector charges — energy–momentum, angular momentum, current — whose horizon values are $(M,J,Ϙ)$; the informational sector $\mathbb{B}_{\Psi}$ carries the modular Hamiltonian of the horizon flow; the intrinsic imaginary time of $\mathbb{B}_{\Phi}$ is the direction whose compactification period is the inverse temperature. The framework does **not** supply the metric, the horizon geometry, the Euclidean action, or the area law: all of these are imported, exactly as in the parent article, and the algebra's role is that of a consistent home rather than a derivation. The gaps are collected in Section "What Is Established, What Is Interpretation, and the Gaps".

## Conventions and Units

The conventions are those of the companion articles, and none is redefined. The biquaternion algebra is $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$; the quaternion basis is $e_t=1,\vec e_x,\vec e_y,\vec e_z$ with $\vec e_{\imath}^2=-e_t$; the scalar imaginary is $i$, $i^2=-1$, commuting with every $\vec e_{\imath}$. The material (anti-Hermitian) subspace is $\mathbb{B}_{\Phi}$ and the informational (Hermitian) subspace is $\mathbb{B}_{\Psi}$, with $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ and $i\,\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$; $\mathbb{B}_{H}$ is the real-quaternion subspace and $\mathbb{B}_{C}=\mathbb{C}e_t$ the complex scalars. The material coordinate is $\tilde R_\Phi=i r'_t\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ with biquaternion norm $\langle\tilde R_\Phi\rangle_{\natural}=\tilde R_\Phi\tilde{R}_\Phi^{\natural}$, and the normalised Hermitian form is read as the bilinear pairing $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})$, inherited unchanged. The metric is the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$, and the interval on the material sector has inertia $(3,1)$. The surface gravity is the parent's: the **acceleration-normalized** $\kappa$, with $T=\kappa/4\pi^{2}$; the **frequency normalization** is $\kappa_\omega=\kappa$. The horizon is the null surface $f(r_+)=0$, generated by the Killing field $\zeta=\partial/\partial r'_t+\Omega\,\partial/\partial \theta_{\mathrm{azm}}$ that is null on it, normalized to $\zeta\cdot\zeta=-1$ at infinity; for the non-rotating case $\Omega=0$ and $\zeta=\partial/\partial r'_t$. This is the parent's $\zeta$ and its $\kappa$.

**Units.** The thermodynamic identities of a horizon are cleanest in the Planck ratios, and that is the working convention below. Every quantity is a ratio to its Planck scale: masses in Planck masses, areas in Planck areas, temperatures in Planck temperatures, entropies in units of the Planck entropy, angular momenta in units of the action constant, surface gravities in units of the Planck surface gravity and angular velocities in Planck angular velocities. A bare symbol below is its ratio to its scale, so $S$ is measured in units of the Planck entropy and

$$
T=\frac{\kappa}{4\pi^{2}},
\qquad
S=\frac{\pi A}{2},
\qquad
dM=\frac{\kappa}{8\pi}\,dA+\Omega\,dJ+Ξ\,dϘ,
\qquad
M=2TS+2\Omega J+Ξ Ϙ .
$$

Dividing out $G$ alone and keeping it explicit, the same relations read

$$
S=\frac{\pi A}{2G},
\qquad
T=\frac{\kappa}{4\pi^{2}},
\qquad
dM=\frac{\kappa}{8\pi G}\,dA+\Omega\,dJ+Ξ\,dϘ,
\qquad
M=\frac{\kappa A}{4\pi G}+2\Omega J+Ξ Ϙ .
$$

The form with the explicit $1/G$ is the one in which the geometric coefficient is displayed; every other constant is already $1$, and $G=1$ in these units too, so the two forms agree.

The conjugate quantities are fixed by their physical meaning. $\Omega$ is the **angular velocity of the horizon**, $J$ the angular momentum, $Ξ$ the **electric potential** of the horizon relative to infinity, and $Ϙ$ the electric charge. The charge is normalized so that the Reissner–Nordström metric function is $f=1-2M/r+Ϙ^2/r^2$ and the potential is $Ξ=Ϙ/r_+$; the angular momentum is normalized so that the Kerr–Newman function has $a=J/M$ and $\mathcal{H}_{\mathrm{hor}}=r^2-2Mr+a^2+Ϙ^2$. With these normalizations the work terms are **positive** when angular momentum or charge of the same sign is added, which fixes the signs in the first law: $\Omega>0$ and $Ξ>0$ for a co-rotating, positively charged hole.

Throughout, $M$ is the mass (the total energy in Planck masses), $A$ the area of the horizon cross-section, $\beta=1/(2\pi T)$ the inverse temperature, and $r_\pm=M\pm\sqrt{M^2-a^2-Ϙ^2}$ the outer and inner horizon radii of the Kerr–Newman family.

## The Horizon as a Thermodynamic System

The four laws of black hole mechanics were formulated by Bardeen, Carter, and Hawking as geometric statements. It is worth placing them beside their thermodynamic counterparts before any computation, because the comparison is the spine of the article.

| Thermodynamics | Black-hole mechanics (geometric) |
|---|---|
| Zeroth: the temperature is uniform in equilibrium | the surface gravity $\kappa$ is constant over the horizon |
| First: $dE=T\,dS+\text{work}$ | $dM=\dfrac{\kappa}{8\pi G}\,dA+\Omega\,dJ+Ξ\,dϘ$ |
| Second: $\delta S\ge 0$ | the horizon area is non-decreasing, $\delta A\ge 0$ |
| Third: $T=0$ is unattainable | $\kappa=0$ (the extremal limit) is unattainable |

The **dictionary** that turns the right-hand column into the left is the pair of identifications

$$
\boxed{\;T=\frac{\kappa}{4\pi^{2}},
\qquad
S=\frac{\pi A}{2G}\;},
$$

the second being the Bekenstein–Hawking entropy (in the Planck ratios of the Conventions; the full restoration is there). With it, the geometric first law becomes the thermodynamic one, $dM=T\,dS+\Omega\,dJ+Ξ\,dϘ$, provided the coefficient in the area term is $1/(8\pi G)$ and the entropy is the area over $4G$. This is the sense in which the four laws "are" thermodynamics: the dictionary is fixed by the temperature, and the first law then determines the entropy's conjugate coefficient.

Why the horizon is a thermodynamic system at all. A thermodynamic system is specified by a small number of state variables, with an entropy and a temperature that are functions of them. The **no-hair theorem** — the uniqueness of the Kerr–Newman family among stationary, asymptotically flat electrovacuum black holes (Israel, Carter, Robinson, with later completions) — is what makes the horizon such a system: its state is $(M,J,Ϙ)$ and nothing else. There are no additional "hair" variables on which the area, the surface gravity, or the potentials could depend. The thermodynamic functions $A(M,J,Ϙ)$, $\kappa(M,J,Ϙ)$, $\Omega(M,J,Ϙ)$, and $Ξ(M,J,Ϙ)$ are therefore functions on a three-dimensional state space, and the first law is a one-form identity on that space, checked in Section "The First Law, Term by Term".

What is established here and what is read into it. The zeroth law ($\kappa$ constant over a Killing horizon, under the dominant energy condition), the area theorem, the unattainability statement, and the first law are established results of general relativity; the entropy $S=\pi A/(2G)$ is established by the Euclidean action and by Bekenstein's argument; the temperature is the established result of *Hawking Radiation in Biquaternionic Form*, the parent article. The **interpretation** is the interpretation of this structure through the framework — the horizon flow as modular flow, the entropy as a geometric rather than a state-counted quantity. The interpretation changes no number in the geometric laws, and the section "What Is Established, What Is Interpretation, and the Gaps" separates the two.

A caveat on the third law. The third-law entry in the table is the one place the analogy is strained, and it is worth flagging rather than smoothing. The unattainability statement holds in the sense that $\kappa$ cannot be driven to zero by a finite sequence of operations; but a black hole that *is* extremal has $T=\kappa/4\pi^{2}=0$ while its horizon area — and hence its entropy — remains finite and nonzero. A thermodynamic system with $T=0$ and $S\ne0$ is a degenerate ground state with a residual entropy, not a system obeying the Nernst postulate $S\to0$. The extremal limit is singular (the near-horizon geometry is not Rindler: for the extremal Reissner–Nordström hole it is $\mathrm{AdS}_2\times S^2$, and for extremal Kerr the near-horizon extremal Kerr geometry, and the surface gravity vanishes), and the third law's exact status is a standard open point of black-hole thermodynamics, not something this article resolves.

## The Temperature, Taken from the Hawking Article

The temperature is the parent's result, and this article uses it without rederiving it. For a horizon with surface gravity $\kappa$,

$$
T_{\mathrm H}=\frac{\kappa}{4\pi^{2}}
\ \text{in the Planck ratios},
$$

and for the Schwarzschild horizon, with $\kappa=1/(4GM)$ and $r_s=2GM$,

$$
T_{\mathrm H}=\frac{1}{16\pi^{2}G M}.
$$

Two features of the parent's result are used below and are not re-established here. First, $\kappa$ is the **redshifted** surface gravity — finite at the horizon, the limit of $a(r)\sqrt f$ for the static observer, not the divergent proper acceleration $a(r)$ — so the temperature is the same function of the state regardless of the observer. Second, the parent's strip width — what it calls the inverse temperature, a time — is the Euclidean period, $\beta=2\pi/\kappa=8\pi GM$, which is the length of the compact imaginary-time circle. That identification is the operational meaning of the imaginary time of $\mathbb{B}_{\Phi}$ and is the reason the thermodynamics below can be read as a statement about the horizon's own geometry rather than about a distant observer's detector.

The framework content inherited here is likewise the parent's: the horizon-generating flow is the modular flow, and its modular Hamiltonian $H_{\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi}$ is a Hermitian element of the informational sector $\mathbb{B}_{\Psi}$. The horizon's temperature is fixed by the period of that flow. The entropy developed in the next section is, by contrast, **not** a functional of an $\mathbb{B}_{\Psi}$ state; the framework supplies no such state for a horizon, and the distinction is kept explicit.

## The Entropy Is the Horizon Area

The entropy of a black hole is the **Bekenstein–Hawking entropy**

$$
\boxed{\;S=\frac{\pi A}{2G}\;},
$$

and in the Planck ratios simply $S=\pi A/2$, with $A$ the area of the horizon cross-section. For Schwarzschild, $A=16\pi G^2M^2$ and $S=8\pi^{2}GM^2$; for Kerr–Newman,

$$
A=4\pi\left(r_+^2+a^2\right),
\qquad
a=\frac{J}{M},
\qquad
r_\pm=M\pm\sqrt{M^2-a^2-Ϙ^2}.
$$

Two facts in this formula are load-bearing, and neither is a coincidence: the entropy is the **area** rather than a volume, and its coefficient is **$\pi/2$** in these units — the reduced set's number $1/4$ multiplied by the $2\pi$ that the corpus's area unit carries.

### Why the Area, and Not a Volume

The interior of a black hole has a perfectly good coordinate volume on any given spatial slice, and a naive dimensional argument might suggest that the entropy, being extensive, should scale with it. The following reasons show why the state function is the area and why a volume could not play the role.

1. A state function must be determined by the state. The no-hair theorem fixes the state to $(M,J,Ϙ)$, and the horizon area $A(M,J,Ϙ)=4\pi(r_+^2+a^2)$ is a function of exactly those parameters. The interior has no such status. Inside the horizon the radial coordinate is time-like, so a "slice" is not a moment of time in the ordinary sense; different slicings of the same hole give different interior volumes, and on the maximal slices usually chosen the volume grows with the age of the hole. It is therefore not a function of $(M,J,Ϙ)$ at all, and cannot be a thermodynamic state function. The area is also the intrinsically defined quantity: it is the area of the horizon cross-section, independent of any slicing.

2. The first law's geometric conjugate to $\kappa$ is $\delta A$. The intensive quantity the horizon carries is the surface gravity $\kappa$, and the first law pairs it with the variation of the area, $(\kappa/8\pi G)\,\delta A$. There is no $\kappa\,\delta V$ term. The first law therefore singles out the area as the geometric variable conjugate to the horizon's temperature, and the entropy is the accumulation of that conjugate: $dS=(\delta A)/(4G)$ follows from $T\,dS=(\kappa/8\pi G)\,dA$ together with $T=\kappa/4\pi^{2}$.

3. Dimensions leave no other choice. With $G$ and the action constant all one, the only dimensionless combination linear in the horizon's own geometry is the area itself, $A$. A dimensionless entropy assembled from the horizon data must therefore be $S=\alpha\,A$ for a pure number $\alpha$, and the number is fixed to $1/4$ by reason 2. There is no corresponding dimensionless "volume per Planck volume" that is a state function, by reason 1.

4. The Euclidean section localises the entropy at the horizon. The Euclidean Schwarzschild (or Kerr–Newman) section is a "cigar"; the Euclidean time circle shrinks to a point at the horizon, a **codimension-two** locus. The on-shell gravitational action's horizon contribution is a boundary term at that locus and is proportional to its area; differentiating the resulting free energy with respect to the temperature gives $S=\pi A/(2G)$ (Gibbons and Hawking). This is the same Euclidean computation the Hawking article used to fix the period $\beta=2\pi/\kappa$, read as an action rather than as a period. The localisation is what makes the result an area and not a volume: the entropy is the contribution of the shrinking circle, and that circle shrinks on a two-surface, not on a three-volume.

5. The area is the monotone quantity. Bekenstein's original argument reaches the same conclusion from the second law. The classical area theorem makes $A$ non-decreasing, and the generalized second law requires $S_{BH}+S_{\text{matter}}$ to be non-decreasing; the geometric entropy consistent with both must be a function of the area, and the function is fixed by dimensional analysis and the first law to $A/(4G)$.

The area law is thus **forced** by the thermodynamics, not fitted to it. A volume law would fail at the first step: no volume determined by $(M,J,Ϙ)$ exists, and the scaling argument of the Smarr section would be inconsistent with a quantity of scaling weight three. The area, of weight two, is the quantity the Euler relation requires.

### The Geometric Coefficient Is Fixed; the Split Is Not

The coefficient of the area term is not free, and the cleanest way to see what is convention and what is content is to keep the reduced action visible in the two dictionary entries:

$$
T=\frac{\kappa}{4\pi^{2}},
\qquad
S=\frac{\pi A}{2G}.
$$

The product is where the geometry sits, and the two factors of $\hbar$ cancel in it:

$$
T\,dS=\frac{\kappa}{4\pi^{2}}\cdot\frac{\pi\,dA}{2G}=\frac{\kappa}{8\pi G}\,dA,
$$

which is exactly the geometric area term of Bardeen–Carter–Hawking. **The coefficient $\kappa/(8\pi G)$ is a statement of general relativity and carries no action; the partition of it between $T$ and $S$ is the one place the action enters.** In the Original Planck Units the reduced constant is the number $\frac{1}{2\pi}$, so the two entries read

$$
T=\frac{\kappa}{(2\pi)^{2}}=\frac{\kappa}{4\pi^{2}},
\qquad
S=\frac{\pi A}{2}=\frac{\pi A}{2G},
$$

and the product is unchanged, $T\,dS=\frac{\kappa}{8\pi}\,dA$. The familiar pair $T=\kappa/2\pi$, $S=A/4$ is the same pair in the reduced set, whose area unit is $2\pi l_P^{2}$; the corpus's area unit is $l_P^{2}$, hence the printed coefficients $\frac{1}{4\pi^{2}}$ and $\frac{\pi}{2}$. A reader comparing the corpus with a textbook should compare the product, which is invariant, and not the factors, which are not. Conversely, given the temperature and the first law, $dS=dM/T$ determines the entropy up to an additive constant, fixed by the Euclidean normalisation (equivalently, by requiring a zero-area horizon to carry no entropy).

### The Entropy Here Is Not a State Count

The formula $S=\pi A/2$ is **thermodynamic and geometric**. It is obtained from the first law and the Euclidean action; it is not obtained by counting microstates, and the biquaternion framework supplies no microstate count. A stationary black hole in this series has a three-parameter state $(M,J,Ϙ)$ and a geometric entropy; it has no horizon Hilbert space whose dimension would be $\exp(\pi A/(2G))$. Where a microscopic counting exists — in string theory and in loop quantum gravity — it is imported from those frameworks and is not part of this one; the agreement of a state count with $\pi A/(2G)$ in those settings is evidence for the area law, not a derivation of it here.

It is important not to conflate this entropy with the framework's own entropy functional. The informational sector $\mathbb{B}_{\Psi}$ carries the von Neumann functional $S(\tilde{Ϛ}_{\Psi})=-2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi})$ on its states (the biquaternion form of $-\mathrm{tr}(\rho\log\rho)$), and that functional is a transcription of the standard quantum-mechanical entropy of a qubit; the series records it as posited and not yet verified. It applies to a density matrix in $\mathbb{B}_{\Psi}$, and it is a different object from the black-hole entropy. The black-hole entropy is a property of the horizon's geometry; reading $S=\pi A/2$ as the von Neumann entropy of some $\mathbb{B}_{\Psi}$ state would require a horizon state that the framework does not provide. Whether such a state exists is the central open question of this article, and it is left as a question.

## The Boundary Datum of the Horizon

The horizon is a null surface, and in the polar chart of the boost it is the locus where the chart's scale collapses. This is the geometric reading behind the area law, and it is worth isolating because it says exactly what the area is the measure of.

**The collapse.** A static observer near a non-extremal Killing horizon is, in the near-horizon Rindler chart, related to the horizon's generator by a boost whose rapidity diverges as the horizon is approached. Write the rotor on the two idempotents of its axis, $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_\zeta),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_\zeta)$, with $\theta_{\mathrm{rap}}$ the rapidity of the boost:

$$
\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}})=e^{\theta_{\mathrm{rap}}/2}\,\tilde\Pi_{\mathrm{id},++} + e^{-\tilde{Ξ}/2}\,\tilde\Pi_{\mathrm{id},--} .
$$

The component along $\tilde\Pi_{\mathrm{id},--}$ vanishes and the component along $\tilde\Pi_{\mathrm{id},++}$ diverges, so the rotor has no limit. The renormalised rotor does:

$$
e^{-\tilde{Ξ}/2}\,\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}})\longrightarrow\tilde\Pi_{\mathrm{id},++},
\qquad \tilde{Ξ}\to\infty,
$$

a Hermitian idempotent on the zero-divisor cone. The horizon is therefore the boundary of the polar chart, not a value of the word: no finite Lorentz transformation is null, and the limit is a null element. The frame at the horizon is lightlike, and the transformation that would carry a static frame to it does not exist as an invertible element.

The rate and the measure. The boundary datum has two pieces. The **rate** is the surface gravity: the rapidity grows along the orbit at the proper rate $a$, its redshifted value at the horizon is $\kappa$, and the imaginary rapidity is periodic with period $2\pi$, so the corresponding proper-time period is

$$
\beta=\frac{2\pi}{\kappa}.
$$

The **measure** is the area $A$ of the horizon cross-section, the transverse measure of the codimension-two locus on which the time circle shrinks. The first piece is the algebra's limit; the second is the geometry's. The pair $(\beta,A)$ is the boundary datum from which the temperature and the entropy are read,

$$
T=\frac{1}{2\pi\beta}=\frac{\kappa}{4\pi^{2}},
\qquad
S=\frac{\pi A}{2G},
$$

and the coefficient $\pi/2$ is fixed by the Euclidean action, not by the collapse.

**The reading.** The polar word explains why the entropy is an area: the collapse is codimension two, so the locus that carries the boundary datum is a surface, not a volume. It does not explain why the coefficient is $1/4$, and it does not count microstates. The area law is the measure of the collapse; the collapse is the algebra's contribution, and the measure is the geometry's. The area term of the first law, $(\kappa/8\pi G)\,\delta A$, is the variation of this datum: $\kappa$ is the rate, $\delta A$ the variation of the measure, and the product is the heat term $T\,\delta S$.

**The boundary.** The horizon is not an element of $\mathbb{B}$. The algebra contains the boost at every finite rapidity and the null idempotent as a boundary value; it does not contain the horizon's metric, its area, or its Euclidean action. The Cartan amplitude of the horizon flow is the boost factor, not a density matrix, and reading $S=\pi A/(2G)$ as the von Neumann entropy of a horizon state would require a state the framework does not supply. The entropy here remains geometric, as the preceding section argues in detail.

## The First Law, Term by Term

The first law of black hole mechanics is

$$
\boxed{\;dM=\frac{\kappa}{8\pi G}\,dA+\Omega\,dJ+Ξ\,dϘ
\qquad\longleftrightarrow\qquad
dM=T\,dS+\Omega\,dJ+Ξ\,dϘ\;},
$$

in the Planck ratios, with the dictionary of the Conventions. In the explicit checks below $G$ is divided out as well — equivalently, it is absorbed into the normalization of the mass and the area — so that the coefficient in the area term is $\kappa/8\pi$. Everything on the right is a function of the state $(M,J,Ϙ)$, and the statement is an identity among one-forms on that three-dimensional space. The coefficients are not free: the $\kappa/(8\pi G)$ multiplies $\delta A$, and $\Omega$ and $Ξ$ are the horizon's angular velocity and electric potential. This section checks all three terms on the general Kerr–Newman horizon.

### The Kerr–Newman Horizon

With $G$ divided out, the Kerr–Newman solution has

$$
\mathcal{H}_{\mathrm{hor}}=r^2-2Mr+a^2+Ϙ^2,
\qquad
a=\frac{J}{M},
\qquad
r_\pm=M\pm\sqrt{M^2-a^2-Ϙ^2},
$$

and the horizon quantities are

$$
A=4\pi\left(r_+^2+a^2\right),
\qquad
\kappa=\frac{r_+-r_-}{2\left(r_+^2+a^2\right)},
\qquad
\Omega=\frac{a}{r_+^2+a^2},
\qquad
Ξ=\frac{Ϙ\,r_+}{r_+^2+a^2}.
$$

The first law is equivalent to the three derivative identities

$$
\frac{\partial A}{\partial M}=\frac{8\pi}{\kappa},
\qquad
\frac{\partial A}{\partial J}=-\frac{8\pi\,\Omega}{\kappa},
\qquad
\frac{\partial A}{\partial Ϙ}=-\frac{8\pi\,Ξ}{\kappa},
$$

obtained by comparing the coefficient of $dM$, $dJ$, and $dϘ$ on the two sides. All three were verified symbolically on the general Kerr–Newman family (with $M,J,Ϙ$ as independent parameters and $a=J/M$), and each vanishes identically. The signs are the content of the second and third: the area *decreases* when angular momentum or charge is added at fixed mass, which is why the work terms in $dM$ are positive and why the identities carry minus signs.

### The Specialisations

Each known case was checked separately, so that the general identity is not certified only by the case that suggested it.

- Schwarzschild ($J=Ϙ=0$): $a=0$, $r_+=2M$, $A=16\pi M^2$, $\kappa=1/(4M)$, $T=1/(16\pi^{2}M)$, $S=8\pi^{2}M^2$. The first law reduces to $dM=T\,dS$: indeed $T\,dS=(1/16\pi^{2}M)\cdot 16\pi^{2}M\,dM=dM$.
- Reissner–Nordström ($J=0$): $r_\pm=M\pm\sqrt{M^2-Ϙ^2}$, $A=4\pi r_+^2$, $\kappa=(r_+-r_-)/(2r_+^2)$, $Ξ=Ϙ/r_+$. The first law is $dM=(\kappa/8\pi)\,dA+Ξ\,dϘ$, and both derivative identities hold; the Smarr limit $M=2TS+Ξ Ϙ$ is verified below.
- Kerr ($Ϙ=0$): $r_+=M+\sqrt{M^2-a^2}$, $A=8\pi Mr_+$, $\Omega=a/(2Mr_+)$, and the first law is $dM=(\kappa/8\pi)\,dA+\Omega\,dJ$; the identity $\partial A/\partial J=-8\pi\Omega/\kappa$ holds.

### A Numerical Spot Check

As an independent check at a point that is neither Schwarzschild nor extremal, take $M=1$, $J=0.5$, $Ϙ=0.3$ (so that $M^2-a^2-Ϙ^2=0.66>0$ and the horizon exists). The horizon quantities are

$$
A=44.4197\ldots,\quad
\kappa=0.229830\ldots,\quad
\Omega=0.141450\ldots,\quad
Ξ=0.153819\ldots,
$$

$$
T=\frac{\kappa}{4\pi^{2}}=0.00582166\ldots,\qquad
S=\frac{\pi A}{2}=69.7743\ldots .
$$

The first law holds at this point: the three central-difference combinations $(\kappa/8\pi)\,\partial A/\partial M-1$, $(\kappa/8\pi)\,\partial A/\partial J+\Omega$, and $(\kappa/8\pi)\,\partial A/\partial Ϙ+Ξ$ vanish to better than $10^{-12}$ in a $30$-digit computation, and the same computation verifies the Smarr residual below to machine precision. The check uses the general charged and rotating case, not the Schwarzschild case from which the area law is easiest to guess.

**Sign convention, stated once.** The angular-velocity and potential terms are positive because $\Omega$ and $Ξ$ are the horizon values in the representative where they vanish at infinity and because adding angular momentum or charge of the same sign increases the mass. A reader using the opposite sign for $Ξ$ (potential of infinity relative to the horizon) or the opposite convention for the direction of rotation must flip the corresponding term; the geometric identities above fix the convention, since $\kappa$, $A$, and $r_\pm$ are sign-definite.

## The Smarr Relation, by Scaling

The Smarr relation is often quoted as

$$
M=2TS+2\Omega J+Ξ Ϙ=\frac{\kappa A}{4\pi G}+2\Omega J+Ξ Ϙ,
$$

but it is not an independent law: it is the **Euler relation** for a weighted-homogeneous mass, and the weights are fixed by how the black-hole family scales. Deriving it that way shows both why it holds and where it fails.

### The Scaling of the Family

Consider the Kerr–Newman family with $G$ divided out. A global scaling of the metric, $g_{\imath\jmath}\to\digamma_{\mathrm{cfm}}^2 g_{\imath\jmath}$, maps a solution with parameters $(M,J,Ϙ)$ to a solution with

$$
(M,J,Ϙ)\;\longrightarrow\;(\digamma_{\mathrm{cfm}} M,\ \digamma_{\mathrm{cfm}}^2 J,\ \digamma_{\mathrm{cfm}} Ϙ).
$$

The weights follow from where the charges sit in the asymptotic fields: $M$ is the coefficient of $1/r$ in $g_{tt}$ (weight one), $J$ the coefficient of $1/r^2$ in the frame-dragging function (weight two, an angular momentum), and $Ϙ$ the coefficient of $1/r$ in the Coulomb field (weight one, a charge). Under the same scaling the horizon data transform as

$$
r_+\to\digamma_{\mathrm{cfm}} r_+,
\qquad
A\to\digamma_{\mathrm{cfm}}^2 A,
\qquad
S\to\digamma_{\mathrm{cfm}}^2 S,
\qquad
\kappa\to\frac{\kappa}{\digamma_{\mathrm{cfm}}},
\qquad
T\to\frac{T}{\digamma_{\mathrm{cfm}}},
\qquad
\Omega\to\frac{\Omega}{\digamma_{\mathrm{cfm}}},
\qquad
Ξ\toΞ,
$$

each verified symbolically: the radius and the area are lengths and areas, the surface gravity is an inverse length, the angular velocity is an inverse length, and the dimensionless potential is invariant.

### The Euler Relation

Because the family has this one-parameter scaling and no other dimensionful parameter, the mass can be written as a function $M(S,J,Ϙ)$ of the entropy and the charges, and the scaling statement above is exactly the statement that $M$ is **weighted-homogeneous**:

$$
M\!\left(\digamma_{\mathrm{cfm}}^2 S,\ \digamma_{\mathrm{cfm}}^2 J,\ \digamma_{\mathrm{cfm}} Ϙ\right)=\digamma_{\mathrm{cfm}}\,M(S,J,Ϙ).
$$

Differentiating with respect to $\alpha$ at $\alpha=1$ gives the Euler relation for these weights,

$$
2S\,\frac{\partial M}{\partial S}+2J\,\frac{\partial M}{\partial J}+Ϙ\,\frac{\partial M}{\partial Ϙ}=M.
$$

The first law supplies the partial derivatives: $T=\partial M/\partial S$, $\Omega=\partial M/\partial J$, and $Ξ=\partial M/\partial Ϙ$ are precisely its intensive coefficients. Substituting,

$$
\boxed{\;M=2TS+2\Omega J+Ξ Ϙ=\frac{\kappa A}{4\pi G}+2\Omega J+Ξ Ϙ\;},
$$

where the second form uses $T=\kappa/4\pi^{2}$ and $S=\pi A/(2G)$, so that $2TS=\kappa A/(4\pi G)$. This is the Smarr relation, and it was obtained by scaling.

### Verification

The relation was verified symbolically on the general Kerr–Newman family in the form $M-2TS-2\Omega J-Ξ Ϙ=0$ (with the horizon quantities as defined above), and separately on each specialisation:

- Schwarzschild: $J=Ϙ=0$ gives $M=2TS$. With $T=1/(16\pi^{2}M)$ and $S=8\pi^{2}M^2$, $2TS=M$.
- Reissner–Nordström: $M=2TS+Ξ Ϙ$; symbolically $2TS+Ξ Ϙ-M$ reduces to zero.
- Kerr: $M=2TS+2\Omega J$, symbolically zero.
- Kerr–Newman: the full four-term identity, symbolically zero and numerically zero at $M=1$, $J=0.5$, $Ϙ=0.3$.

### The Parent's Temperature Closes the Thermodynamics

The Smarr relation is where the parent's temperature is used a second time, and where the area law is recovered rather than assumed. Take Schwarzschild. The parent gives $T=1/(16\pi^{2}M)$; the Smarr relation $M=2TS$ then gives

$$
S=\frac{M}{2T}=8\pi^{2}M^2=\frac{\pi A}{2},
$$

the area law, independent of the Euclidean computation. Equivalently, integrating the first law $dS=dM/T$ gives $S=8\pi^{2}M^2+\text{const}$, and the Smarr relation fixes the constant to zero. For Kerr–Newman the same logic requires the derivative identities of the previous section together with the scaling weights; the result is again $S=\pi A/2$. Thus the parent's temperature, the first law, and the scaling homogeneity of the family are jointly sufficient for the entropy and the Smarr relation, and the three are mutually consistent. The agreement is a check, not a derivation from a microstate count.

## Beyond the Asymptotically Flat Case

The scaling derivation of the previous section is not a general theorem about any horizon. It used two facts: that the family's parameters are exactly $(M,J,Ϙ)$, and that a scaling of the metric maps the family to itself. A **cosmological constant breaks the second fact**. Under $g_{\imath\jmath}\to\digamma_{\mathrm{cfm}}^2 g_{\imath\jmath}$ the Ricci tensor is unchanged while $\Lambda g_{\imath\jmath}$ scales, so the scaled metric is a solution of a different theory unless $\Lambda=0$. Equivalently, $\Lambda$ has dimensions of inverse length squared and does not scale with the metric; it is a new dimensionful parameter, and the mass is no longer a function of $(S,J,Ϙ)$ alone at fixed $\Lambda$.

The scaling argument can be repaired by promoting the cosmological constant to a thermodynamic variable. Writing the pressure

$$
P=-\frac{\Lambda}{8\pi G},
$$

and letting $V$ be its conjugate, the **extended first law** is

$$
dM=T\,dS+\Omega\,dJ+Ξ\,dϘ+V\,dP,
\qquad
V=\left(\frac{\partial M}{\partial P}\right)_{S,J,Ϙ},
$$

and the mass is weighted-homogeneous in $(S,J,Ϙ,P)$ with weights $(2,2,1,-2)$ — the last being the weight of $P$ under the scaling. Euler's relation then gives the **corrected Smarr formula**

$$
\boxed{\;M=2TS+2\Omega J+Ξ Ϙ-2PV\;}.
$$

The correction is therefore a term $-2PV$, absent in the asymptotically flat case, and it is not a small rescaling of the flat relation but a genuinely new term proportional to the volume conjugate to $\Lambda$.

**The Schwarzschild–AdS check.** With $G$ divided out, with the metric function $f=1-2M/r-\Lambda r^2/3$ and $\Lambda<0$ for anti-de Sitter, the horizon condition $f(r_+)=0$ gives

$$
M=\frac{r_+}{2}-\frac{\Lambda r_+^3}{6},
\qquad
T=\frac{1}{8\pi^{2}}\left(\frac{1}{r_+}-\Lambda r_+\right),
\qquad
S=2\pi^{2}r_+^2,
\qquad
V=\frac{4\pi r_+^3}{3},
\qquad
P=-\frac{\Lambda}{8\pi}.
$$

Substituting these, $M-2TS+2PV$ reduces identically to zero; and independently, $V=(\partial M/\partial P)_S=4\pi r_+^3/3$, so the volume in the extended first law is the same quantity. The flat relation is the $\Lambda\to0$ limit, where the correction vanishes.

**A caveat.** The **thermodynamic volume** $V$ and the exact form of the corrected relation are subtle beyond the static case: for general rotating and charged AdS black holes the volume is not simply the geometric volume of the horizon, and its definition and properties are a matter of continuing work. The relation displayed above is the standard extended-thermodynamics form, verified here for Schwarzschild–AdS; a claim of the corrected Smarr relation for a general AdS black hole would need its own check. The point for this article is the structural one: the flat Smarr relation is exact, and if it is claimed beyond the asymptotically flat case it acquires the $-2PV$ correction, because the scaling homogenisation that produced it is broken by the dimensionful $\Lambda$.

## What Is Established, What Is Interpretation, and the Gaps

**Established (physics).**

- The four laws of black hole mechanics: the constancy of $\kappa$ over a Killing horizon, the first law $dM=(\kappa/8\pi G)\,dA+\Omega\,dJ+Ξ\,dϘ$, the area theorem $\delta A\ge0$ under the dominant energy condition, and the unattainability of $\kappa=0$.
- The no-hair theorem: a stationary, asymptotically flat electrovacuum black hole is a member of the Kerr–Newman family and its state is $(M,J,Ϙ)$.
- The Hawking temperature $T=\kappa/4\pi^{2}$ (the parent's result), including the Euclidean period $\beta=2\pi/\kappa$.
- The Bekenstein–Hawking entropy $S=\pi A/(2G)$, from the Euclidean action and Bekenstein's argument.
- The first law, verified term by term for Kerr–Newman and each specialisation.
- The Smarr relation $M=2TS+2\Omega J+Ξ Ϙ$, derived by scaling and verified; and its extension $M=2TS+2\Omega J+Ξ Ϙ-2PV$ with a cosmological constant, verified for Schwarzschild–AdS.

**Established (algebra).**

- The sectors $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$, the quaternion subspace $\mathbb{B}_{H}$, the complex scalars $\mathbb{B}_{C}$, the biquaternion norm $\langle\tilde{Q}\rangle_{\natural}=\tilde{Q}\tilde{Q}^{\natural}$, and the plain form $\langle\tilde{Ϛ}_{\Psi},\tilde H_\Psi\rangle_{*}=\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})$, read as the bilinear pairing $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})$.
- The intrinsic imaginary time $i r'_t$ of $\mathbb{B}_{\Phi}$, whose compactification period is the inverse temperature, and the KMS condition of the parent.
- The modular Hamiltonian $H_{\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi}$ of the horizon flow as a Hermitian element of $\mathbb{B}_{\Psi}$.
- The boost word in the two-term form $\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}})=e^{\theta_{\mathrm{rap}}/2}\tilde\Pi_{\mathrm{id},++} + e^{-\tilde{Ξ}/2}\tilde\Pi_{\mathrm{id},--}$, whose renormalised limit $\tilde{Ξ}\to\infty$ is the null idempotent $\tilde\Pi_{\mathrm{id},++}$.
- The charges $(M,J,Ϙ)$ as material-sector Noether quantities: energy–momentum is an $\mathbb{B}_{\Phi}$ four-vector, angular momentum the associated bivector, and charge the time component of the conserved current.

**Interpretation.**

- That the horizon-generating Killing flow is the modular flow (the Bisognano–Wichmann/Hartle–Hawking identification, imported), so that the thermodynamic temperature is the modular temperature. The parent already reads the KMS imaginary time as the intrinsic imaginary time of $\mathbb{B}_{\Phi}$.
- That the entropy is a geometric property of the horizon rather than the von Neumann entropy of an $\mathbb{B}_{\Psi}$ state. This is an interpretation consistent with the algebra; it is not a derivation, and it is the interpretation that keeps the framework honest about the missing microstate count.
- That the horizon is the boundary of the polar chart of the boost, and that the area is the measure of the collapsing codimension-two locus. This reads the area law as the boundary datum of the collapse; it does not derive the coefficient $1/4$ or the horizon geometry.

**Gaps, left visible.**

- *No microstate count.* The framework has no horizon Hilbert space and no counting of states; the area law is imported and its microscopic interpretation belongs to other frameworks. No statistical derivation is claimed.
- *The framework's own entropy functional is a different, unverified object.* $S(\tilde{Ϛ}_{\Psi})=-2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi})$ on $\mathbb{B}_{\Psi}$ is the qubit von Neumann entropy, not the black-hole entropy; it is recorded elsewhere in the series as posited and not yet verified, and it is not used here.
- *No metric and no dynamics.* The framework contains no black-hole geometry; the metric is an imported frame field, and the local-scale route to gravity is too rigid to contain black-hole exteriors. Nothing in the algebra determines the horizon or the scaling family.
- *No backreaction.* Evaporation, the lifetime, the generalized second law with the emitted radiation, and the information question are not computed. With no microstates, the framework cannot address the Page curve, and no attempt is made.
- *The third law is strained.* Extremal holes have $T=0$ and $S\ne0$; the near-horizon geometry is not Rindler. The analogy with the Nernst postulate is incomplete and is left so.
- *No empirical contact.* Every statement here agrees with the standard theory; the framework supplies no correction to any of the thermodynamic quantities. Hawking radiation has not been observed for gravitational black holes, and no horizon entropy has been measured directly.

## Open Questions

1. Is there a horizon state in $\mathbb{B}_{\Psi}$ whose von Neumann entropy is $\pi A/(2G)$? This is the central framework question. The entropy functional $S(\tilde{Ϛ}_{\Psi})=-2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi})$ exists on $\mathbb{B}_{\Psi}$ but acts on a finite-dimensional state; a horizon would need a state (or a limit of states) whose entropy equals the area law. If such a state exists, the area law becomes a statement about the algebra; if not, the entropy remains geometric and the framework remains descriptive.

2. Is the area intrinsically geometric, or can the algebra see it? The biquaternion norm is pointwise and cannot produce an area; the horizon area is a global object of the imported manifold. Is there any algebraic quantity — a limit of the modular operator, a trace over a growing algebra, a boundary term — that reduces to the area in the appropriate limit?

3. Does the algebra carry the scaling? The Smarr derivation rests on the weighted homogeneity $M(\digamma_{\mathrm{cfm}}^2S,\digamma_{\mathrm{cfm}}^2J,\digamma_{\mathrm{cfm}} Ϙ)=\digamma_{\mathrm{cfm}} M$. Is the scaling of the family visible as a scaling of the frame field $\tilde E_{\Phi,\imath}$ or of the connection, and is there an algebraic statement of the Euler relation?

4. The cosmological-constant correction. Is the thermodynamic volume $V$ algebraically meaningful, and does the framework have anything to say about the AdS case, where the boundary description is itself informational? The $-2PV$ term is currently imported.

5. Extremal horizons. The near-horizon geometry of an extremal hole is not Rindler ($\mathrm{AdS}_2\times S^2$ for the extremal Reissner–Nordström hole, the near-horizon extremal Kerr geometry for the extremal Kerr hole), and the modular flow is not the boost. Does the framework distinguish extremal from non-extremal horizons, and does it say anything about the third law?

6. Backreaction and the information question. Without microstates the framework cannot follow the emitted radiation's entanglement or the Page curve. Can the framework be extended so as to have a state-counting mechanism at all, or is the geometric entropy its final word on the subject?

7. Empirical contact. The thermodynamics here is standard and supplies no discriminating prediction. Is there any regime — strong curvature, the extremal limit, a modified dispersion or a second light cone from the series' list of sign patterns — in which the horizon's thermodynamics would differ from the standard account, or is the framework's contribution structural only?

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit, and reversing the pair is the only discrete freedom. Here the declared axis is the axis of the horizon's normal, which is null, and the projection read is the side of the horizon. The two future rays along that axis are the null elements $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r})$, with vanishing natural norm; the Killing field that generates the horizon is null on it and its spatial part is the declared axis, so the future null normal is one of the two rays, and the side of the horizon read below is the choice of ray. The identity of the two rays with the two projectors is derived in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html).

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The four laws of black hole mechanics are the ordinary laws of thermodynamics applied to the horizon, through the dictionary $T=\kappa/4\pi^{2}$, $S=\pi A/(2G)$ in the Planck ratios (with $G$ kept explicit). The temperature is the parent's result $T=\kappa/4\pi^{2}$, taken as input: $\kappa$ is the redshifted surface gravity, constant over the horizon, and the inverse temperature is the Euclidean period $2\pi/\kappa$. The no-hair theorem gives the horizon a three-parameter state $(M,J,Ϙ)$, which is what makes the thermodynamic description possible.

The entropy is the **Bekenstein–Hawking entropy** $S=\pi A/(2G)$. It is the **area**, not a volume, and this is forced rather than coincidental: the area is a state function of $(M,J,Ϙ)$ while the interior volume is slicing-dependent; the first law's geometric conjugate to $\kappa$ is $\delta A$; dimensional analysis leaves the area in Planck areas as the only dimensionless combination; the Euclidean section localises the entropy at the codimension-two locus where the time circle shrinks; and the area is the monotone quantity of Bekenstein's second-law argument. The coefficient $1/4$ is fixed by $T\,dS=(\kappa/4\pi^{2})(d\pi A/(2G))=\kappa\,dA/(8\pi G)$. The entropy is thermodynamic and geometric; it is not a count of microstates, and no such count is claimed.

The **first law** $dM=(\kappa/8\pi G)\,dA+\Omega\,dJ+Ξ\,dϘ=T\,dS+\Omega\,dJ+Ξ\,dϘ$ was checked term by term for the general Kerr–Newman horizon, with the area's derivatives in mass, angular momentum, and charge matching the conjugate quantities in magnitude and sign, and separately on the Schwarzschild, Reissner–Nordström, and Kerr specialisations and at a numerical point with both rotation and charge.

The **Smarr relation** $M=2TS+2\Omega J+Ξ Ϙ=\kappa A/(4\pi G)+2\Omega J+Ξ Ϙ$ was derived by scaling: the Kerr–Newman family satisfies $(M,J,Ϙ)\to(\digamma_{\mathrm{cfm}} M,\digamma_{\mathrm{cfm}}^2J,\digamma_{\mathrm{cfm}} Ϙ)$ under $g_{\imath\jmath}\to\digamma_{\mathrm{cfm}}^2g_{\imath\jmath}$, so $M$ is weighted-homogeneous of weights $(2,2,1)$ and Euler's theorem gives the relation with the first law's conjugates. With the parent's temperature it fixes the entropy to $S=\pi A/2$ for Schwarzschild, so the temperature, the first law, and the scaling homogeneity close the thermodynamics. A cosmological constant breaks the scaling and the relation acquires the correction $-2PV$, verified for Schwarzschild–AdS.

The biquaternion framework houses the thermodynamics — the material sector $\mathbb{B}_{\Phi}$ for the charges and the intrinsic imaginary time, the informational sector $\mathbb{B}_{\Psi}$ for the modular Hamiltonian of the horizon flow — and it imports the geometry, the Euclidean action, and the area law. It contains no microstate count, no horizon state whose entropy is the area, and no correction to the standard numbers. The gaps are stated rather than filled.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $\mathbb{B}_{\Phi}$ | Material sector: imaginary time, real space; home of the four-vectors |
| $\mathbb{B}_{\Psi}$ | Informational sector: real time, imaginary space; home of $H_{\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi}$ |
| $\mathbb{B}_{C}$, $\mathbb{B}_{H}$ | Complex scalars; real-quaternion subspace |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Scalar imaginary, $i^2=-1$ |
| $\tilde R_\Phi=i r'_t\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ | Material coordinate |
| $\langle\tilde{Q}\rangle_{\natural}=\tilde{Q}\tilde{Q}^{\natural}$ | Biquaternion norm |
| $M$ | Mass (total energy in Planck masses) |
| $J$, $Ϙ$ | Angular momentum, electric charge |
| $a=J/M$ | Kerr rotation parameter |
| $r_\pm=M\pm\sqrt{M^2-a^2-Ϙ^2}$ | Outer and inner Kerr–Newman horizons |
| $A=4\pi(r_+^2+a^2)$ | Horizon area |
| $\kappa=(r_+-r_-)/(2(r_+^2+a^2))$ | Surface gravity (acceleration normalization) |
| $\Omega=a/(r_+^2+a^2)$ | Horizon angular velocity |
| $Ξ=Ϙr_+/(r_+^2+a^2)$ | Horizon electric potential |
| $T=\kappa/4\pi^{2}$ | Hawking temperature (from the parent) |
| $S=\pi A/(2G)$ | Bekenstein–Hawking entropy |
| $\beta=1/(2\pi T)=2\pi/\kappa$ | Inverse temperature, Euclidean period |
| $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_\zeta),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_\zeta)$, $\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}})=e^{\theta_{\mathrm{rap}}/2}\tilde\Pi_{\mathrm{id},++} + e^{-\tilde{Ξ}/2}\tilde\Pi_{\mathrm{id},--}$ | Idempotents of the boost axis and the boost rotor; the horizon limit of the renormalised rotor is $\tilde\Pi_{\mathrm{id},++}$ |
| $dM=(\kappa/8\pi G)\,dA+\Omega\,dJ+Ξ\,dϘ$ | First law (Planck ratios) |
| $M=2TS+2\Omega J+Ξ Ϙ$ | Smarr relation |
| $\Lambda$, $P=-\Lambda/(8\pi G)$, $V$ | Cosmological constant, pressure, thermodynamic volume |
| $M=2TS+2\Omega J+Ξ Ϙ-2PV$ | Smarr relation with a cosmological constant |
| $H_{\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi}$ | Modular Hamiltonian (Hermitian, in $\mathbb{B}_{\Psi}$) |
| $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_\zeta),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_\zeta)$ | Idempotents of the horizon-generating boost; the renormalised rotor tends to $\tilde\Pi_{\mathrm{id},++}$ |
| $(\beta,A)$ | Boundary datum: Euclidean period and horizon area |

## Further Reading

**Companion articles (this series).**

- [Hawking Radiation in Biquaternionic Form](hawking-radiation-in-biquaternionic-form.html), the parent: the surface gravity, the Hawking temperature, the Euclidean period, and the KMS identification of the horizon flow.
- [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html), for the infinite-rapidity limit and the null idempotent.
- [The Exponential and Its Three Pairings](the-exponential-and-its-three-pairings.html), for the scale collapse and the two regimes.
- [The KMS Condition and the Biquaternion Framework](the-kms-condition-and-the-biquaternion-framework.html), for the imaginary-time strip, the intrinsic imaginary time of $\mathbb{B}_{\Phi}$, and the modular Hamiltonian in $\mathbb{B}_{\Psi}$.
- [The Modular Hamiltonian in Biquaternionic Form](the-modular-hamiltonian-in-biquaternionic-form.html), for the modular generator, its spectral form, and the Gibbs structure.
- [The Bisognano–Wichmann Theorem under the Biquaternion Framework](the-bisognano-wichmann-theorem-under-the-biquaternion-framework.html), for the wedge/horizon identification of the modular flow with the boost.
- [The Unruh Effect in Biquaternionic Form](the-unruh-effect-in-biquaternionic-form.html), the sibling: the Rindler horizon and the surface gravity as a boost parameter.
- [Curved Spacetime and the Biquaternion Framework](curved-spacetime-and-the-biquaternion-framework.html), for the frame-field route to the metric and why the framework generates no black-hole geometry of its own.
- [The Einstein Field Equations in the Biquaternion Framework: The Linearised Dictionary and the Non-Linear Gap](the-einstein-field-equations-in-the-biquaternion-framework-the-linearised-dictionary-and-the-non-linear-gap.html), for the status of the dynamics and of an action for the frame.
- [Four-Vectors and the Interval](four-vectors-and-the-interval.html) and [States, Observables and the Born Weight](states-observables-and-the-born-weight.html), for the sectors, the four-vectors, and the operator algebra.
- [Noether's Theorem in Biquaternionic Form](noethers-theorem-in-biquaternionic-form.html), for the conserved four-momentum, angular momentum, and current that become the horizon charges.
- [Introduction to the Biquaternion Universe](introduction-to-the-biquaternion-universe.html), for the algebra and the notation.
- [Quantum Thermodynamics in Biquaternionic Form](quantum-thermodynamics-in-biquaternionic-form.html), for the standard thermodynamic functionals on $\mathbb{B}_{\Psi}$ and the Gibbs state of a qubit.
- [The Partition Function in Biquaternionic Form](the-partition-function-in-biquaternionic-form.html), for the thermal trace and its imaginary-time formulation.

**Standard references.**

- J. D. Bekenstein, "Black holes and entropy," *Physical Review D* 7 (1973) 2333–2341, and "Generalized second law of thermodynamics in black-hole physics," *Physical Review D* 9 (1974) 3292–3300, for the entropy-area proposal and the generalized second law.
- J. M. Bardeen, B. Carter, and S. W. Hawking, "The four laws of black hole mechanics," *Communications in Mathematical Physics* 31 (1973) 161–170, for the four laws and the surface gravity.
- S. W. Hawking, "Gravitational radiation from colliding black holes," *Physical Review Letters* 26 (1971) 1344–1346, for the area theorem, and "Particle creation by black holes," *Communications in Mathematical Physics* 43 (1975) 199–220, for the temperature and the breakdown of the area theorem by evaporation.
- L. Smarr, "Mass formula for Kerr black holes," *Physical Review Letters* 30 (1973) 71–73, and erratum 30 (1973) 521, for the mass formula.
- G. W. Gibbons and S. W. Hawking, "Action integrals and partition functions in quantum gravity," *Physical Review D* 15 (1977) 2752–2756, for the Euclidean action and the entropy $\pi A/(2G)$.
- B. Carter, "Axisymmetric black hole has only two degrees of freedom," *Physical Review Letters* 26 (1971) 331–333; W. Israel, "Event horizons in static vacuum space-times," *Physical Review* 164 (1967) 1776–1779; D. C. Robinson, "Uniqueness of the Kerr black hole," *Physical Review Letters* 34 (1975) 905–906, for the no-hair theorem.
- M. Christodoulou and C. Rovelli, "How big is a black hole?," *Physical Review D* 91 (2015) 064046, and S. A. Hayward, "The volume of a black hole," (2015), for the slicing dependence of the interior volume.
- D. Kastor, S. Ray, and J. Traschen, "Enthalpy and the mechanics of AdS black holes," *Classical and Quantum Gravity* 26 (2009) 195011, and B. P. Dolan, "The cosmological constant and the black hole equation of state," *Classical and Quantum Gravity* 28 (2011) 125020, for the extended first law and the $\Lambda$-corrected Smarr relation.
- R. M. Wald, *Quantum Field Theory in Curved Spacetime and Black Hole Thermodynamics* (University of Chicago Press, 1994), for the standard treatment of the four laws, the Euclidean section, and the entropy.
- A. Strominger and C. Vafa, "Microscopic origin of the Bekenstein–Hawking entropy," *Physics Letters B* 379 (1996) 99–104, for an example of a microscopic state count in an external framework; it is cited as external and is not used in the derivations of this article.
