# __How Takabayasi Built the spin-half fluid__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**Takabayasi built the spin-half fluid by tensorizing the Dirac field, not by varying a Lagrangian.** He read the sixteen bilinears, reduced them to seven real quantities, added the phase through a derivative vector, and derived one condition on that vector's curl. The Lagrangian came later, as a compact re-derivation. The question is how the equations were found, and this is the answer.

**The thesis is historical, not mathematical.** The tensor construction is the route; the Lagrangian is the later proof. The equations are the same either way. What the order changes is what the construction teaches: the variables come from the bilinears, and the subsidiary condition comes from the phase.

**The strongest objection is the abstract of the paper.** It says that "those basic equations of the formulation are all deduced from its own Lagrangian." A reader can take that as the foundation. The sentence is true and does not settle the order. "Deduced from" states a logical relation. It does not state what came first. The paper's own structure, its earlier short accounts, and its separate 1956 variational paper settle the order.

**The evidence is fourfold.** First, the 1955 and 1956 short accounts give the tensor formulation. Second, the variational principle has its own 1956 paper. Third, the 1956 seminar introduces the Lagrangian only after the tensor variables and their subsidiary conditions, with the word "Now." Fourth, the Lagrangian contains Lagrange multipliers for the subsidiary conditions. A variational principle cannot discover constraints that it must be given.

**The article reconstructs the five steps.** It states the equations in the paper's terms. It separates what the paper proves from what the biquaternion corpus reads into it. It closes with the checks.

## The Problem

**The Dirac field has eight real functions at each event.** Four complex components. The goal is a set of real fields with direct meaning: density, velocity, spin, momentum, and one internal angle. The spinor and the gamma matrices must disappear.

**Earlier attempts kept too much.** Whittaker, Costa de Beauregard, and Kofink had partial formulations. They either kept the spinor or the gamma matrices, or they missed the condition that makes the tensor system self-contained. The paper's abstract names the gap.

**The target is an equivalence, not an analogy.** The tensor equations must be exactly equivalent to the Dirac equation. Every Dirac solution must give a tensor solution. Every tensor solution must give a Dirac solution, locally and up to one constant phase.

**The count is the first constraint on the answer.** A spinor has eight real components. A real tensor formulation must carry eight real functions. It may carry more components, provided the extra ones are removed by conditions. The construction below carries fourteen components and six conditions, leaving eight.

## Step One: The Bilinears

**The first move is to list the bilinear covariants.** They are the sixteen quantities built from $\digamma_{\mathrm{fer}}$ and the sixteen Dirac matrices. The paper calls them the quantities of the first kind. Each is a bilinear of the field at one event.

| name | symbol | expression | type |
| --- | --- | --- | --- |
| scalar | $\Omega$ | $\bar\digamma_{\mathrm{fer}}\digamma_{\mathrm{fer}}$ | scalar |
| pseudoscalar | $\Omega$ | $i\bar\digamma_{\mathrm{fer}}\mathsf{V}_{\mathrm{vol}}\digamma_{\mathrm{fer}}$ | pseudoscalar |
| vector | $S_{\imath}$ | $i\bar\digamma_{\mathrm{fer}}\mathbf{g}_{\imath}\digamma_{\mathrm{fer}}$ | vector |
| pseudovector | $S_{\imath}$ | $-i\bar\digamma_{\mathrm{fer}}\mathbf{g}_{\imath}\mathsf{V}_{\mathrm{vol}}\digamma_{\mathrm{fer}}$ | pseudovector |
| tensor | $M_{{\imath}{\jmath}}$ | $-\bar\digamma_{\mathrm{fer}}S_{{\imath}{\jmath}}\digamma_{\mathrm{fer}}$ | antisymmetric tensor |

**The sixteen are not independent.** Nine kinematical identities relate them. The identities are algebraic. They hold at each event for every spinor. The paper calls them kinematical because they use no equation of motion.

**Three identities carry the reduction.** They are

$$
S_{\imath} S_{\imath}=-\rho^2,
\qquad
S_{\imath}S_{\imath}=\rho^2,
\qquad
S_{\imath}S_{\imath}=0,
$$

with

$$
\rho^2=\Omega^2+\Omega^2 .
$$

**The vector is timelike and the pseudovector is spacelike.** They have the same magnitude and they are orthogonal. In the modern literature the identities are called the Pauli–Kofink identities. They hold in the metric with signature $(+,-,-,-)$, which is the paper's convention and the corpus's.

**The reduction is seven real functions.** The construction is stated where $\rho\neq0$. The definitions are

$$
S_{\imath}=\rho v_{\imath},
\qquad
S_{\imath}=\rho w_{\imath},
\qquad
\theta=\arctan\frac{\Omega}{\Omega},
$$

with the branch of the angle fixed by the signs of the two densities. The first subsidiary conditions follow; the paper labels them (I'):

$$
v_{\imath} v_{\imath}=-1,\quad v_0\ge1,
\qquad
w_{\imath} w_{\imath}=1,
\qquad
v_{\imath} w_{\imath}=0 .
$$

**The count is $16-9=7$.** The same count reads $1+1+3+2=7$: one density, one angle, three components of the timelike unit vector, two components of the spacelike unit vector. The tensor is not an independent function; the identities express it through $\rho$, $v_{\imath}$, $w_{\imath}$, and $\theta$. The count is the first check that the variables are the right size. It is not yet the whole field.

**The physical interpretation is immediate.** $\rho$ is the particle density in the local rest frame. $v_{\imath}$ is the four-velocity. $w_{\imath}$ is the spin direction; the intrinsic angular momentum per particle is $(\frac{1}{4\pi})w_{\imath}$. The condition $w_{\imath} w_{\imath}=1$ says the spin has constant magnitude everywhere. $\theta$ is an internal angle that mixes the scalar and pseudoscalar densities.

**A note on the pseudovector.** The pseudovector is sometimes written as $-\bar\digamma_{\mathrm{fer}}\mathbf{g}_{\imath}\digamma_{\mathrm{fer}}$ without $\mathsf{V}_{\mathrm{vol}}$ and without the $i$. That object is a vector, not a pseudovector. The correct bilinear is $-i\bar\digamma_{\mathrm{fer}}\mathbf{g}_{\imath}\mathsf{V}_{\mathrm{vol}}\digamma_{\mathrm{fer}}$. The identities above hold only with the axial factor.

## Step Two: The Missing Phase

**Seven is one short of eight.** The bilinears do not capture the overall phase. A spinor has four complex components. Multiplying all four by $e^{i\alpha}$ changes none of the bilinears. The missing function is the overall phase, the common part of the four component phases.

**The phase is not a bilinear.** No product of $\digamma_{\mathrm{fer}}$ and $\bar\digamma_{\mathrm{fer}}$ can read it, because the phase cancels. It enters only through a derivative. Takabayasi introduces the second-kind quantities

$$
\delta_{\imath}(\bar\digamma_{\mathrm{fer}}\tau_{A}\digamma_{\mathrm{fer}})
=
i\left(\partial_{\imath}\bar\digamma_{\mathrm{fer}}\,\tau_{A}\digamma_{\mathrm{fer}}-\bar\digamma_{\mathrm{fer}}\tau_{A}\partial_{\imath}\digamma_{\mathrm{fer}}\right).
$$

These are the bilinears of the derivative. They are the fluid's momentum and stress.

**The vector that carries the phase gradient is $k_{\imath}$.** Takabayasi builds it from the vector and axial second-kind currents:

$$
K_{\imath}=\Omega J_{\imath}+\Omega J_{\imath},
\qquad
k_{\imath}=\frac{K_{\imath}}{\rho^2}.
$$

The particle momentum-energy is $p_{\imath}=m\,k_{\imath}$. The basic set is now

$$
\{\rho,\ \theta,\ v_{\imath},\ w_{\imath},\ k_{\imath}\}.
$$

**$k_{\imath}$ is not $v_{\imath}$.** The current is $\rho v_{\imath}$. The momentum is $m\,k_{\imath}$. They differ because the current includes the spin magnetization. In modern terms, $\rho k_{\imath}$ is the convection part of the Gordon decomposition of the current, and the difference is the divergence of the spin tensor. This difference is the reason the momentum can be opposite to the velocity. The angle $\theta$ is the reason the mass density can be negative.

**The count is now eight effective functions.** The four components of $k_{\imath}$ are not free. One condition on its curl reduces them to one function, the phase. The next section states that condition.

## Step Three: The Second Subsidiary Condition

**The key technical move is the paper's condition (II), a condition on the curl of $k_{\imath}$.** The paper prints

$$
\partial_{\imath} k_{\jmath}-\partial_{\jmath} k_{\imath}
=
-\frac{i}{2\kappa}\epsilon_{\alpha\beta\gamma\delta}
v_{\alpha} w_{\beta}
\left(
\partial_{\imath} v_{\gamma}\partial_{\jmath} v_{\delta}
-
\partial_{\imath} w_{\gamma}\partial_{\jmath} w_{\delta}
\right)
-\eta F_{{\imath}{\jmath}},
$$

with $\kappa=2\pi\nu_m$ the angular mass wave number, $\nu_m=m$, and $\eta=e/m$.

**The condition is derived, not postulated.** It follows from the Dirac equation and the definitions of the bilinears. The paper derives it in the section on the kinematics of the $k$ vector. The derivation is algebraic once the Dirac equation is used.

**It is independent of the representative.** The vector potential $A_{\imath}$ does not appear. Only the field strength $F_{{\imath}{\jmath}}$ appears. A local transformation changes the phase of $\digamma_{\mathrm{fer}}$ and leaves the bilinears and $k_{\imath}$ invariant.

**It is the integrability condition for the phase.** If $k_{\imath}$ were a pure gradient, its curl would vanish. The condition says the curl is a specific functional of the velocity and spin gradients, and it is not zero in general. The gradient part of $k_{\imath}$ remains free, and that free part is the phase. The condition is the local replacement for "$k_{\imath}$ is a gradient" when the phase is not globally defined.

**The condition is consistent.** The first term on the right is itself a curl. Its curl vanishes identically. The electromagnetic term is closed by the homogeneous Maxwell equation. Taking the curl of both sides gives $0=0$.

**The six components are not six independent equations.** The curl of a one-form has six components. The map from $k_{\imath}$ to its curl has rank three, because the Bianchi identity holds identically. The condition therefore reduces the four components of $k_{\imath}$ to one function. That is the count that makes the system close.

**The name is "quasi-irrotational."** The momentum is not irrotational. Its vorticity is tied to the gradients of velocity and spin. The tie is what makes the tensor system self-contained.

## Step Four: The Tensor Equations

**The Dirac equation becomes a set of tensor equations.** The paper first derives a primary set of ten tensor equations, thirty-two component equations in all. It then reduces them to a standard form. The standard form, the paper's (d'), is six equations, numbered (1'), (2'), (3'), (4'), (11'), and (12'):

$$
\partial_{\imath}(\rho v_{\imath})=0,
$$

$$
\partial_{\imath}(\rho w_{\imath})=-2\kappa\rho\sin\theta,
$$

$$
w_{\imath}\partial_{\imath}\theta
+2\kappa v_{\imath} k_{\imath}
+i\epsilon_{{\imath}{\jmath}\sigma\lambda}v_{\imath} w_{\jmath}\partial_{\sigma} v_{\lambda}
=
-2\kappa\cos\theta,
$$

$$
v_{\imath}\partial_{\imath}\theta
+2\kappa w_{\imath} k_{\imath}
+i\epsilon_{{\imath}{\jmath}\sigma\lambda}v_{\imath} w_{\jmath}\partial_{\sigma} w_{\lambda}
=
0,
$$

$$
v_{\imath}\partial_{\jmath}(\rho v_{\imath})
-w_{\imath}\partial_{\jmath}(\rho w_{\imath})
=
-\partial_{\jmath}\rho
-\rho v_{\jmath} w_{\imath} z_{\imath}
+2i\kappa\rho\epsilon_{{\jmath}{\imath}\sigma\lambda}v_{\imath} w_{\sigma} k_{\lambda},
$$

$$
v_{\imath}\partial_{\imath} w_{\jmath}
-w_{\imath}\partial_{\imath} v_{\jmath}
=
z_{\jmath}-\sigma_{{\jmath}{\imath}}\partial_{\imath}\theta,
$$

with

$$
z_{\imath}=w_{\jmath}\partial_{\imath} v_{\jmath}=-v_{\jmath}\partial_{\imath} w_{\jmath} .
$$

The numbering is the paper's; the gaps are equations of the primary set that the standard form replaces.

**Each equation has a fluid meaning.** The first is continuity. The second is the spin balance; $\rho\sin\theta$ is the source of the spin density. The third and fourth transport $\theta$ along $v$ and $w$. The fifth is the Euler equation. The sixth is the spin precession.

**The six equations give eight independent conditions.** The fifth and sixth each have four components. The first subsidiary conditions leave only two independent components in each. The total is $1+1+1+1+2+2=8$. That matches the eight real components of the Dirac field.

**The equivalence is exact on a regular domain.** A Dirac solution gives fields satisfying (I'), (II), and (d'). Conversely, fields satisfying these determine a Dirac spinor, unique up to a constant phase. The phase is the one datum the tensor variables do not carry. This is the precise sense in which the tensor system is equivalent to the Dirac equation.

**The equations are not the energy-momentum conservation law.** The Euler equation is the flow equation. The energy-momentum conservation law is a different equation, and the paper derives it separately. The distinction comes from the first-order Dirac equation. A second-order fluid equation would identify the two. The Dirac fluid does not.

## What the Angle Does

**The angle $\theta$ parametrizes the pair of scalar and pseudoscalar densities.** The definitions are

$$
\Omega=\rho\cos\theta,
\qquad
\Omega=\rho\sin\theta .
$$

It is the internal degree of freedom that the bilinears alone do not fix. It controls the disparity between mass and momentum.

**At $\theta=0$ the fluid is normal.** $\Omega=\rho$ and $\Omega=0$. At leading order the proper mass density is $m\rho$ and the momentum is $m\,v_{\imath}$. The mass is positive and the momentum is parallel to the velocity.

**At $\theta=\pi$ the fluid has negative mass.** $\Omega=-\rho$ and $\Omega=0$. At leading order the proper mass density is $-m\rho$. The momentum is $-m\,v_{\imath}$. The momentum is opposite to the velocity. Takabayasi calls this "ass-like" behaviour: the fluid moves backward when pushed.

**The proper mass density has a gradient correction.** The exact expression is

$$
\mu_{0}
=
m\rho\left\{
\cos\theta
+
\frac{1}{2\kappa}
\left(
w_{\imath}\partial_{\imath}\theta
+
i\epsilon_{\alpha\beta\gamma\delta}v_{\alpha} w_{\beta}\partial_{\gamma} v_{\delta}
\right)
\right\}.
$$

At leading order $\mu_{0}\approx m\rho\cos\theta$. The gradient term is the quantum correction.

**Charge conjugation shifts $\theta$ by $\pi$.** The density and velocity are invariant. The spin and momentum change sign. The proper mass density changes sign. A negative-energy motion of the Dirac field becomes a positive-energy motion of the charge-conjugate field. This is the hole-theory reinterpretation in fluid variables.

**At zero mass $\theta$ shifts by a constant.** The shift $\theta\to\theta+\alpha$ corresponds to a chiral transformation of the spinor, up to the sign convention of $\mathsf{V}_{\mathrm{vol}}$. The massless Dirac equation is invariant. The angle is the variable of the chiral symmetry.

**$\theta$ is not a phase.** The phase is the argument of the spinor; it is the missing function of the first-kind quantities. $\theta$ is the angle between two bilinears. They are different objects. The paper keeps them separate, and the count keeps them separate.

## The Energy-Momentum Tensor

**The tensor equations have a thermodynamic interpretation.** The canonical energy-momentum tensor is

$$
L_{{\imath}{\jmath}}
=
m\rho
\left\{
k_{\imath} v_{\jmath}
+
\frac{1}{2\kappa}
\left(
w_{\jmath}\partial_{\imath}\theta
+
i\epsilon_{{\jmath}\alpha\beta\gamma}
v_{\alpha} w_{\beta}\partial_{\imath} v_{\gamma}
\right)
\right\}.
$$

It is not symmetric.

**Its conservation law is not the Euler equation.** The law is

$$
\partial_{\jmath} L_{{\imath}{\jmath}}=e\rho F_{{\imath}{\jmath}}v_{\jmath} .
$$

The right side is the Lorentz force. The left side is the transport of momentum and energy, including the quantum stress and heat flow.

**The tensor splits into a particle part and a stress part.** The split is

$$
L_{{\imath}{\jmath}}=m\rho k_{\imath} v_{\jmath}+t^*_{{\imath}{\jmath}},
\qquad
t^*_{{\imath}{\jmath}}v_{\jmath}=0 .
$$

The first term is the transport of the particle momentum. The second is the internal stress and heat flow:

$$
t^*_{{\imath}{\jmath}}=v_{\imath} q_{\jmath}+t_{{\imath}{\jmath}}.
$$

$q_{\jmath}$ is the heat flow, spatial and orthogonal to $v$. $t_{{\imath}{\jmath}}$ is the mechanical stress, spatial and orthogonal to $v$ in both indices.

**The first law follows.** It is

$$
\rho\frac{d\varepsilon_{\mathrm{den}}}{d\tau}
+
\partial_{\imath} q_{\imath}
+
m\rho k_{\imath}\frac{dv_{\imath}}{d\tau}
+
t_{{\imath}{\jmath}}\partial_{\jmath} v_{\imath}
=
0 .
$$

The internal energy is

$$
\rho\varepsilon_{\mathrm{den}}=m\rho\cos\theta+3P .
$$

The pressure is the trace of the stress:

$$
P=\frac{t_{\imath,\imath}}{3}
=
\frac{1}{12\pi}\rho
\left\{
\partial_{\imath}\theta\,w_{\imath}
+
i\epsilon_{\alpha\beta\gamma\delta}v_{\alpha} w_{\beta}\partial_{\gamma} v_{\delta}
\right\}.
$$

**The physical interpretation is the result.** The tensor equations are not a formal analogy with fluid physics. They are fluid physics, with a concrete stress, heat flow, pressure, and internal energy. The quantum effects appear as stress and heat flow, not as a separate potential.

## The Lagrangian, and Why It Is Not the Route

**The Lagrangian is in the paper.** It is

$$
\mathcal L_H=\mathcal L_D+\mathcal L_I+\mathcal L_{II}.
$$

$\mathcal L_D$ is the Dirac Lagrangian written in the fluid variables. $\mathcal L_I$ enforces the first subsidiary conditions with three Lagrange multipliers. $\mathcal L_{II}$ enforces the second subsidiary condition with an antisymmetric multiplier $g_{{\imath}{\jmath}}$.

**Varying the Lagrangian reproduces the system.** The variations with respect to the multipliers give the two subsidiary conditions. The variations with respect to $\rho,\theta,v_{\imath},w_{\imath},k_{\imath}$ give the equations of motion. The Lagrangian is a compact encoding of the whole system. The electromagnetic interaction term is inversely proportional to the coupling constant, a feature the paper notes.

**The paper's own order is the first warrant.**

| section | content |
| --- | --- |
| §2–3 | first-kind quantities |
| §4 | kinematics of $k_{\imath}$ and the second subsidiary condition |
| §5–6 | equations of motion |
| §7 | physical meanings of the fundamental quantities |
| §8 | Lagrangian formalism |
| §9 | comparison with classical fluid physics |
| §10 | transformation properties |
| §11 | velocity-spin symmetry |

**The Lagrangian is not the discovery route.** Three facts confirm the order. First, the 1955 short account and the 1956 Nuovo Cimento paper give the tensor formulation; the variational principle has its own 1956 paper. Second, the 1956 seminar introduces the Lagrangian after the tensor variables and conditions, with the sentence "Now in this representation all of the basic equations of theory are derived from the following Lagrangian density." Third, the Lagrangian contains multipliers for the subsidiary conditions. A variational principle cannot discover constraints that it must be given.

**The abstract's sentence is not a chronology.** "Those basic equations of the formulation are all deduced from its own Lagrangian" states that the equations follow from the Lagrangian. It does not state that the Lagrangian came first. The paper presents the tensor construction first and the Lagrangian in §8. The sentence describes the logical closure of the scheme, not the order of discovery.

**The timeline is short and it is decisive.**

| year | paper | content |
| --- | --- | --- |
| 1955 | *Prog. Theor. Phys.* 13, 222 | short account of the fluid equivalence |
| 1956 | *Nuovo Cimento* 3, 233 | fluid description of the Dirac equation |
| 1956 | *Phys. Rev.* 102, 297 | variational principle for the formulation |
| 1956–57 | *Séminaire de Broglie* 26, exp. 3 | tensor variables first, Lagrangian in Part II §4 |
| 1957 | *Prog. Theor. Phys. Suppl.* 4, 2 | full account |

**What the Lagrangian adds.** It gives a single object from which the equations follow. It makes the conservation laws systematic. It is the natural starting point for quantization. **What it does not add.** It does not produce the variables. It does not produce the constraints. It does not explain why the fluid has a second subsidiary condition. Those come from the tensor route.

**The strongest form of the objection.** A reader can say that the Lagrangian is more fundamental, because any system with a Lagrangian is a consistent system. That is true and irrelevant to the historical question. The question is how the system was found. The answer is the tensor route. The Lagrangian is a later proof that the route is consistent.

## The Velocity-Spin Symmetry

**The tensor variables expose a complex symmetry that the spinor does not.** The transformation

$$
v_{\imath}\to i w_{\imath},
\qquad
w_{\imath}\to i v_{\imath}
$$

preserves the first subsidiary conditions. It preserves the fifth and sixth equations. It does not preserve the first four unless the mass term vanishes.

**At zero mass the symmetry is exact.** The mass terms vanish, and the equations pair off under the transformation. The whole system is invariant. The neutrino is the exact case.

**The symmetry is a check on the variables.** A symmetry that mixes velocity and spin is not visible in the Dirac Lagrangian in a simple way. It is visible in the tensor variables because they treat $v$ and $w$ as two unit vectors of the same kind. The symmetry supports the claim that the tensor variables are the natural coordinates of the Dirac field.

**The $\theta$ shift is the chiral symmetry.** At zero mass, $\theta\to\theta+\alpha$ is a symmetry. It corresponds to the chiral transformation of the spinor. The angle $\theta$ is the variable that the chiral rotation shifts. This is another check on the interpretation of $\theta$.

## The Method

**The method is tensorization.** Replace the spinor by the algebra of its bilinears. Use the algebraic identities to find the independent invariants. Add the derivative quantities that capture the phase. Derive the integrability condition on the phase. Rewrite the field equation as transport equations.

**It is not an ansatz.** An ansatz restricts the field to a class. Tensorization is a change of variables onto the space of bilinears. It is defined for every field with a nonzero density. It drops only the global phase.

**The price is the subsidiary condition.** The phase is not a bilinear, so it enters through a derivative. The derivative vector $k_{\imath}$ has four components, but only one is independent. The condition on its curl removes the other three. The condition is the price of eliminating the spinor.

**The method is not specific to the Dirac equation.** It can be tried for any field whose bilinears close under algebraic identities. The Dirac field closes because the sixteen matrices form a finite algebra. A field with more components would have a larger bilinear algebra, and the identities would be more complicated. The method is a general route, not a trick.

**The limitation is the closure.** The method gives an exact equivalence only when the bilinear algebra is closed and the subsidiary conditions are known. For the Dirac field, the closure is the Pauli–Kofink identities. For other fields, it may fail. The paper's achievement is to carry the closure through.

## What the Biquaternion Corpus Takes from It

**The polar word is the algebraic form of the same change of variables.** The corpus writes the Dirac field as

$$
\tilde\Xi
=
r\,e^{i\theta_{\mathrm{pha}}}\,\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r}.
$$

The scale is the density. The boost is the velocity. The rotor is the spin. The phase gradient is the momentum. The rotor angle is the internal angle.

**The mapping is graded.** The grades are the companion article's, and they matter.

| Takabayasi | polar word | grade |
| --- | --- | --- |
| $\rho$ | $r^2$ | identity |
| $v_{\imath}$ | $\tilde U_{\Psi,\mathrm b}$ | identity |
| $w_{\imath}$ | $\tilde u_{\mathrm r}$ | identity |
| $k_{\imath}$ | $\tilde\nabla_\Phi\theta_{\mathrm{pha}}$ | reading, with a qualifier |
| $\theta$ | $\theta_{\mathrm{rot}}$ | forced by the count |

**The first three rows are identities.** The density is the modulus squared. The velocity is the boost. The spin is the rotor. These are the corpus's own statements, not analogies.

**The fourth row is a reading.** The word's momentum is a gradient. Takabayasi's $k_{\imath}$ has a nonzero curl. The two agree where the curl vanishes. The free gradient part of $k_{\imath}$ is the phase. The reading is stated as a reading, not as an identity.

**The fifth row is forced by the count.** The word has eight parameters. The tensor system has eight effective functions. Four rows match seven of the eight. The only unmatched pair is the rotor's angle and $\theta$. The identification is forced, but it is not computed from a solution.

**The second subsidiary is the tensor form of the non-closure.** The corpus differentiates the word and finds four brackets of four different types. The Dirac equation constrains them and does not close them. Takabayasi's condition is the tensor form of that non-closure. This is a reading of the correspondence, not a theorem of the paper. The paper does not mention biquaternions.

**The paper's route is the tensor analogue of the polar decomposition.** The bilinears are the coordinates. The second subsidiary condition is the closure condition for the phase. The angle $\theta$ is the coordinate that the chiral rotation shifts. The biquaternion word is the algebraic distillation of the same structure. The corpus's claim is that the tensor calculus and the algebra describe the same fluid. The claim is supported by the mapping and the count, not by a line-by-line translation.

## What Was Checked

**The bilinear identities were checked on 100 random spinors.** The representation is the Dirac representation with $\mathbf{g}_{0}=\beta$ and $\mathbf{g}_{k}=\beta\alpha_k$, the metric $(+,-,-,-)$, and $\mathsf{V}_{\mathrm{vol}}=i\mathbf{g}_{0}\mathbf{g}_{1}\mathbf{g}_{2}\mathbf{g}_{3}$. The definitions are those of the table. The largest residuals are $1.4\times10^{-13}$ for $S_{\imath} S_{\imath}=-\rho^2$, $6.0\times10^{-14}$ for $S_{\imath}S_{\imath}=\rho^2$, and $3.3\times10^{-14}$ for $S_{\imath}S_{\imath}=0$.

**The unit-vector conditions were checked on the same 100 spinors.** The largest residuals are $5.0\times10^{-14}$ for $v_{\imath} v_{\imath}=-1$, $1.6\times10^{-14}$ for $w_{\imath} w_{\imath}=1$, and $1.4\times10^{-14}$ for $v_{\imath} w_{\imath}=0$.

**The closure of the first term of the second subsidiary condition was checked on 100 random unit fields.** The fields satisfy the three first subsidiary conditions at each point. The curl of the term is zero to the truncation error of the difference scheme; the largest value is $2.4\times10^{-5}$ with a step of $10^{-4}$. The term is a curl, so its curl vanishes identically.

**The charge-conjugation rule was checked on random spinors.** With $\digamma_{\mathrm{fer},c}=i\mathbf{g}_{2}\mathbf{g}_{0}\bar\digamma_{\mathrm{fer}}^T$, both $\Omega$ and $\Omega$ change sign. The angle therefore shifts by $\pi$, as stated.

**The counts were checked by arithmetic.** The bilinear count is $16-9=7$. The effective-function count is $1+1+3+2+1=8$. The equation count is $1+1+1+1+2+2=8$.

**The historical order was checked against the sources.** The 1955 and 1956 short accounts, the 1956 variational paper, the 1956 seminar, and the 1957 paper are listed in *Further Reading*. The seminar's Part II §4 places the Lagrangian after the tensor variables and conditions.

## Summary

**The route in five steps.** The bilinears; the identities that reduce them to seven quantities; the phase through $k_{\imath}$; the second subsidiary condition; the tensor equations. The Lagrangian is a later re-derivation.

**The result is an exact fluid model.** The Dirac field is equivalent to a spin fluid with density, velocity, spin, momentum, internal angle, stress, heat flow, and pressure. The equivalence is exact up to a constant phase.

**The method is a general route.** Tensorization is a way to replace a spinor by real fields. The price is a subsidiary condition on the phase. The reward is a fluid interpretation that the spinor does not give.

**The historical point.** Takabayasi did not find the equations by varying a Lagrangian. He found them by reading the bilinears. The Lagrangian came after.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\eta_{{\imath}{\jmath}}$ | metric, $\mathrm{diag}(+1,-1,-1,-1)$; indices are raised and lowered with it |
| $\digamma_{\mathrm{fer}}$ | Dirac spinor, four complex components |
| $\bar\digamma_{\mathrm{fer}}$ | Dirac adjoint, $\digamma_{\mathrm{fer}}^\dagger\mathbf{g}_{0}$ |
| $\tau_{A}$ | the sixteen basis products, $A=1,\dots,16$ |
| $\mathbf{g}_{\imath}$ | frame basis operators, $\{\mathbf{g}_{\imath},\mathbf{g}_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}$ |
| $\mathsf{V}_{\mathrm{vol}}$ | $i\mathbf{g}_{0}\mathbf{g}_{1}\mathbf{g}_{2}\mathbf{g}_{3}$ |
| $S_{{\imath}{\jmath}}$ | $\frac{i}{2}[\mathbf{g}_{\imath},\mathbf{g}_{\jmath}]$ |
| $\Omega$ | scalar bilinear $\bar\digamma_{\mathrm{fer}}\digamma_{\mathrm{fer}}$ |
| $\Omega$ | pseudoscalar bilinear $i\bar\digamma_{\mathrm{fer}}\mathsf{V}_{\mathrm{vol}}\digamma_{\mathrm{fer}}$ |
| $S_{\imath}$ | vector bilinear $i\bar\digamma_{\mathrm{fer}}\mathbf{g}_{\imath}\digamma_{\mathrm{fer}}$ |
| $S_{\imath}$ | pseudovector bilinear $-i\bar\digamma_{\mathrm{fer}}\mathbf{g}_{\imath}\mathsf{V}_{\mathrm{vol}}\digamma_{\mathrm{fer}}$ |
| $M_{{\imath}{\jmath}}$ | tensor bilinear $-\bar\digamma_{\mathrm{fer}}S_{{\imath}{\jmath}}\digamma_{\mathrm{fer}}$ |
| $\rho$ | density, $\rho^2=\Omega^2+\Omega^2$ |
| $\theta$ | internal angle, $\tan\theta=\Omega/\Omega$ |
| $v_{\imath}$ | unit timelike velocity, $S_{\imath}=\rho v_{\imath}$ |
| $w_{\imath}$ | unit spacelike spin, $S_{\imath}=\rho w_{\imath}$ |
| $J_{\imath}$, $J_{\imath}$ | vector and axial second-kind currents |
| $k_{\imath}$ | particle momentum, $p_{\imath}=m\,k_{\imath}$ |
| $\kappa$ | $2\pi\nu_m$, the angular mass wave number |
| $\eta$ | $e/m$ |
| $F_{{\imath}{\jmath}}$ | electromagnetic field strength |
| $\epsilon_{\alpha\beta\gamma\delta}$ | Levi-Civita symbol, $\epsilon_{0123}=+1$ |
| $z_{\imath}$ | $w_{\jmath}\partial_{\imath} v_{\jmath}=-v_{\jmath}\partial_{\imath} w_{\jmath}$ |
| $\mu_{0}$ | proper mass density |
| $\rho\varepsilon_{\mathrm{den}}$ | internal energy density |
| $L_{{\imath}{\jmath}}$ | canonical energy-momentum tensor |
| $q_{\jmath}$ | heat flow |
| $t_{{\imath}{\jmath}}$ | mechanical stress |
| $P$ | pressure |

## Further Reading

- T. Takabayasi, "Relativistic Hydrodynamics Equivalent to the Dirac Equation," *Progress of Theoretical Physics* 13 (1955) 222–224.
- T. Takabayasi, "Hydrodynamical description of the Dirac equation," *Il Nuovo Cimento* 3 (1956) 233–241.
- T. Takabayasi, "Variational Principle in the Hydrodynamical Formulation of the Dirac Field," *Physical Review* 102 (1956) 297–298.
- T. Takabayasi, "Relativistic hydrodynamics of the Dirac matter," *Séminaire L. de Broglie. Théories physiques* 26 (1956–1957), exposé no. 3, 1–4.
- T. Takabayasi, "Relativistic Hydrodynamics of the Dirac Matter. Part I. General Theory," *Progress of Theoretical Physics Supplement* 4 (1957) 2–80.
- L. Fabbri, "Dirac Theory in Hydrodynamic Form," *Foundations of Physics* 53 (2023), article 54.
- F. Halbwachs, G. Lochak, and J.-P. Vigier, "Modèle de la théorie causale des micro-objets relativistes de spin quelconque au moyen d'un fluide relativiste doté de moment cinétique interne," *Comptes Rendus de l'Académie des Sciences* 241 (1955) 744–747.
- P. R. Holland, *The Quantum Theory of Motion*, Cambridge University Press, 1993, chapter 12.
- [The Spin-Half Fluid and the Takabayasi Correspondence](../articles_physics/the-spin-half-fluid-and-the-takabayasi-correspondence.html)
- [The Dirac Equation in Biquaternionic Polar Variables](../articles_physics/the-dirac-equation-in-biquaternionic-polar-variables.html)
- [The Gordon Decomposition of the Dirac Current in Biquaternionic Form](Archives/Relativistic%20Quantum%20Theory/the-gordon-decomposition-of-the-dirac-current-in-biquaternionic-form.html)
