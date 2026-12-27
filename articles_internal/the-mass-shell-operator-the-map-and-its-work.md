# __The Mass-Shell Operator: One Map, Two Slots, and Its Work in the Corpus__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$ and $e^{2}=\alpha_u=1/861.023$; the signed charge is $q=Qe$ with electron $Q=-1$, the Coulomb potential is $e/r$, and the force is $e_1e_2/r^{2}$. The symbol $q$ in covariant derivatives, currents and charge labels is this signed charge or the corresponding eigenvalue; chiral labels $q_L,q_R$ name the two values rather than separate elementary charges.


## Introduction

**The claim.** The corpus has one mass-shell operator, and it is a real-valued map on the material sector with one free slot and one fixed datum:

$$
\boxed{\;\mathcal{M}(\tilde Q_{\Phi})=N(\tilde Q_{\Phi})-N(\tilde P_{\Phi})=N(\tilde Q_{\Phi})+m^{2},\qquad
\tilde Q_{\Phi}\in\mathbb{B}_{\Phi},\qquad N(\tilde P_{\Phi})=-m^{2}\;}
$$

The free slot is the element at which the operator is read. The fixed datum is the particle's own momentum, $\tilde P_{\Phi}=m\tilde V_{\Phi}$ with $\langle\tilde V_{\Phi}\rangle_{\natural}=-1$ and $m$ an inserted constant of the species. The second equality holds because the norm is multiplicative: $N(m\tilde V_{\Phi})=m^{2}N(\tilde V_{\Phi})=-m^{2}$.

**Why a map and not a formula.** A formula equates numbers. A map has a domain, an argument and a value, and the operator's entire content is that $\mathcal{M}(\tilde Q_{\Phi})=0$ is one equation in the four real coefficients of $\tilde Q_{\Phi}$. That sentence cannot be written about a symbol with no argument. When the corpus wrote $\mathcal{M}(\tilde P_{\Phi})=\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}+m^{2}$ it named the fixed datum in the argument position, and the equation $\mathcal{M}=0$ then read as a statement about $m$ rather than about the free element. The repair is two slots and two letters, and it changes no number.

**What this article decides.** It fixes the definition and its domain; shows that the two slots cannot be identified and what happens when they are; lists the six places the corpus uses the map and what each one takes from it; states what the map does not do; and records the name collision with the modular operator.

**What was recomputed.** The identity $N(\tilde V_{\Phi})=-1$ on a unit material velocity; $N(\tilde P_{\Phi})=-m^{2}$ to $1.7\times10^{-16}$; the equality of the two writings of the map on one hundred random material elements, worst error $4.4\times10^{-16}$; the vanishing of the map on one hundred constructed on-shell momenta, worst $2.1\times10^{-15}$; its non-vanishing on one hundred off-shell momenta, smallest value $0.0796$ and no zero; real-valuedness on one hundred elements, largest imaginary part $0$; the sign law on one hundred elements balanced between the three regions, thirty-four spacelike, thirty-three inside the shell, thirty-three beyond it, no violation; the scaling law at three values of the scale; multiplicativity of the norm on one hundred random pairs, worst error $3.1\times10^{-15}$; the quotient writing $m^{2}\bigl(1-N(\tilde Q_{\Phi}\tilde P_{\Phi}^{-1})\bigr)$, equal to the map to $4.4\times10^{-15}$; the failure of additivity, by $9.9$ on a sample pair; the approach of $\mathcal{M}D_F$ to the identity, $8.8\times10^{-9}$ at $\epsilon=10^{-8}$; the extraction of a residue $2.3$ from a model propagator at steps $\pm10^{-6}$; and positivity of the Euclidean operator at one hundred grid points. Units with the speed one and mass $m=0.7$ except where a dimension is at issue.

## The Map

**The domain is the material sector and the value is real there.** The material element carries an imaginary temporal coefficient and three real spatial ones, $\tilde Q_{\Phi}=iq'_te_t+\vec Q_{\Phi}$ with $q'_t=E$. Its norm is

$$
N(\tilde Q_{\Phi})=\tilde Q_{\Phi}\tilde Q_{\Phi}^{\natural}=\Bigl(iE\Bigr)^{2}+\vec p^{\,2}=-E^{2}+\vec p^{\,2},
$$

real, of inertia $(3,1)$. The map is therefore a real function of four real numbers, and its level sets are hypersurfaces.

**Developed.** With every coefficient written,

$$
\mathcal{M}(\tilde Q_{\Phi})=-E^{2}+\vec p^{\,2}+m^{2}.
$$

The numerator is the residual of the dispersion relation, and the operator is that residual with the two terms carrying the dimension of an energy squared. It is central, so it multiplies every component of a field by the same number and commutes with the two sectors.

**The two slots are of different kinds.** A parameter is not a variable, and the semicolon is the corpus's way of saying so.

| slot | glyph | status | fixed by |
| --- | --- | --- | --- |
| free argument | $\tilde Q_{\Phi}\in\mathbb{B}_{\Phi}$ | ranges over the sector | the question asked |
| fixed datum | $\tilde P_{\Phi}=m\tilde V_{\Phi}$ | one element per species | the particle, through $m$ |

**What is legitimate and what is not.** The norm is multiplicative and never additive, so the map is a difference of norms and cannot be rewritten as one norm.

| writing | status | reason |
| --- | --- | --- |
| $N(\tilde Q_{\Phi})-N(\tilde P_{\Phi})$ | correct | two norms, two arguments |
| $N(\tilde Q_{\Phi})+m^{2}$ | correct, and equal | $N(\tilde P_{\Phi})=-m^{2}$ |
| $N(\tilde Q_{\Phi}-\tilde P_{\Phi})$ | wrong | the norm is not additive and not linear |
| $m^{2}\bigl(1-N(\tilde Q_{\Phi}\tilde P_{\Phi}^{-1})\bigr)$ | legal but obscure | by multiplicativity it equals the map, verified to $4.4\times10^{-15}$ |
| $N+m^{2}$ | ill-formed | the norm is a function; written bare it has no value |

**The last row is the defect that cost the corpus its argument.** A bare norm symbol is not a number, and an expression containing one accepts whichever element the reader has in mind. Until this repair the conventions entry wrote the norm without its argument, in the two forms $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}=N$ and "the shell value is $N=-m^{2}$": it equated an element with a function-with-a-hole, then supplied a second element without naming it. Both forms are quoted here as specimens and appear nowhere else in this article.

## The Zero Set

**The shell is a level set, and the level is the mass term.** $\mathcal{M}(\tilde Q_{\Phi})=0$ is

$$
-E^{2}+\vec p^{\,2}+m^{2}=0\iff E^{2}=\vec p^{\,2}+m^{2}\iff E=\pm E_{\vec p},
$$

one real equation in four real variables: a three-dimensional set, two sheets, asymptotic to the light cone and meeting the axis at $E=\pm m$. Computed on one hundred constructed momenta the largest residual is $2.1\times10^{-15}$; on one hundred off-shell momenta the smallest value is $0.0796$ and the count of zeros is zero.

**Four values fix the map completely, and each is a physical statement.**

| point | value | reading |
| --- | --- | --- |
| $\tilde Q_{\Phi}=0$ | $+m^{2}$ | the map is not identically zero |
| on the shell | $0$ | the dispersion relation |
| $\tilde Q_{\Phi}=2\tilde P_{\Phi}$ | $-3m^{2}=-1.47$ | doubled momentum, three levels below |
| spacelike, $\vec p^{\,2}=1$, $E=0$ | $+1.49$ | outside the light cone |

**The scaling law is one line.** Because the norm is homogeneous of degree two, $\tilde Q_{\Phi}=\lambda\tilde P_{\Phi}$ gives

$$
\mathcal{M}(\lambda\tilde P_{\Phi})=(1-\lambda^{2})\,m^{2},
$$

verified at $\lambda=\tfrac12,2,3$ as $+0.3675$, $-1.47$ and $-3.92$. The whole one-parameter family of radial departures from the shell is therefore known in closed form, and the sign changes exactly at the shell.

**The sign is one inequality, and it is not the timelike-spacelike split.** $\mathcal{M}>0$ where $N(\tilde Q_{\Phi})>-m^{2}$, which is the spacelike region **together with** the timelike interior of the shell; $\mathcal{M}<0$ only in the timelike region beyond the shell, where $E^{2}>\vec p^{\,2}+m^{2}$. On one hundred elements balanced between the three regions the classification held without exception: thirty-four spacelike positive, thirty-three inside the shell positive, thirty-three beyond it negative. The statement "negative on the timelike side" is false for the interior half of that side.

**The massless case is the cone.** At $m=0$ the map is $N(\tilde Q_{\Phi})$ itself and its zero set is the material light cone, which is the material part of the zero-divisor set of the algebra. The massless limit is therefore the boundary of the shell and not a limiting value of a formula.

**The map cannot be made to vanish by choosing $m$.** The temptation is to read the shell equation as a definition of the mass, $m^{2}=-N(\tilde Q_{\Phi})$, at whatever element is in hand. Substituting that into the map returns

$$
m^{2}:=-N(\tilde Q_{\Phi})
\quad\Longrightarrow\quad
\mathcal{M}(\tilde Q_{\Phi})=N(\tilde Q_{\Phi})-N(\tilde Q_{\Phi})=0\ \text{ at every element}.
$$

That is an identity, and it says nothing: the level has been replaced by a function of the point, so the equation is satisfied before any physics enters. Evaluated at one hundred test points the return is zero to the last bit. The conventions state the reason the substitution is unavailable: no scale is derived by the algebra, and $h$, $c$, the thermal constant and $G$ — each $1$ here — are inserted where the structure requires a scale, as are $m$ and $q$. $m$ is an input; the shell is an equation for the free element.

**The signature of that error is visible in the notation.** In the correct writing the mass slot is the number $m^{2}$, with no argument. In the collapsed reading the same slot becomes $N(\tilde Q_{\Phi})$, a function of the free element. Whenever a "mass" in a denominator carries an argument, the level set has been replaced by the point and the operator has lost its content.

## Use 1: The Propagator

**The propagator is the inverse of the map.** In momentum space

$$
D_F(\tilde Q_{\Phi})=\frac{1}{\mathcal{M}(\tilde Q_{\Phi})-i\epsilon},
$$

so the pole set is the zero set of the map and nothing else. The product $\mathcal{M}D_F=\mathcal{M}/(\mathcal{M}-i\epsilon)$ tends to one off the pole; computed at $\mathcal{M}=-1.1425$ with $\epsilon=10^{-8}$ the deviation is $8.8\times10^{-9}$. On the pole the product is the residue.

**The residue is read in the map's own variable.** For a two-point function $D(\mathcal{M})=Z/\mathcal{M}+c_0+c_1\mathcal{M}+\cdots$,

$$
Z=\lim_{\mathcal{M}\to0}\mathcal{M}\,D_F,
$$

and a symmetric step $\delta=\pm10^{-6}$ gives $\delta D(\delta)=2.3000004$ and $2.2999996$ for $Z=2.3$, whose mean is $2.300000$ to the last digit. There is no other variable in which the residue is defined: the pole is a level of $\mathcal{M}$, not a level of $E$ or of $\vec p$ separately.

**Centrality is what makes one factor enough.** $\mathcal{M}(\tilde Q_{\Phi})$ is a complex number, hence central, so it commutes with the left and right multiplications of the algebra and multiplies all four complex components of a biquaternion field identically. On real momenta it is also real, so it commutes with the conjugation $\flat=-{}^{*}$ and does not mix the two sectors. A single scalar factor therefore amputates a leg of a scalar field with no internal index disturbed.

**The free field fixes the normalization.** For $Z=1$ the amputated two-point function is exactly $1$: amputation removes the only propagator the free theory had, so the free S-matrix is the identity. The overall sign is a convention: relative to the standard wave operator the map carries a factor $-1$ per leg, which is a choice about external states and not a physical difference.

## Use 2: Amputation and the Reduction Formula

**The map is the symbol of the wave operator, up to a sign.** The kinetic operator $-\Box_{\Phi}+4\pi^{2}\nu_m^{2}$ with $\nu_m=m$ has momentum symbol $\mathcal{M}(\tilde Q_{\Phi})$, and the action's operator $\Box_{\Phi}-4\pi^{2}\nu_m^{2}$ has symbol $-\mathcal{M}(\tilde Q_{\Phi})$. Amputation in momentum space is multiplication by the inverse propagator, equivalently by the negative of the wave operator's symbol.

**In the reduction formula the map appears once per leg.** Each external leg is Fourier transformed, amputated by $\mathcal{M}(\tilde Q_{\Phi,j})$ on its own momentum, put on the shell by taking $\mathcal{M}(\tilde Q_{\Phi,j})\to0$, and divided by $\sqrt Z$. The on-shell condition is the zero set of the same map that performed the amputation, which is why one symbol serves both steps.

**The spin case uses the map twice.** For a field with spin the amputation is the action $\mathcal{A}_p-m$ on the element, and the second-order operator of the pair is

$$
(\mathcal{A}_p-m)(\mathcal{A}_p+m)\tilde{\Xi}=-\bigl(N(\tilde Q_{\Phi})+m^{2}\bigr)\tilde{\Xi}=-\mathcal{M}(\tilde Q_{\Phi})\,\tilde{\Xi},
$$

so the pole of every leg still sits on the same level set, while the residue is the numerator $\mathcal{A}_p+m$, which the propagator article identifies as the spin sum over the two solutions. The map supplies the pole; the dynamics supplies the residue. Confusing the two is the error that makes an operator look like an amplitude.

## Use 3: The Shell Measure and Phase Space

**The invariant measure is the delta function of the map.** The on-shell integral is

$$
\int d^{4}p\;\delta\bigl(\mathcal{M}(\tilde Q_{\Phi})\bigr)\,H_{\mathrm{hvs}}(p_0)\,f(p)
=\int d^{4}p\;\delta\bigl(N(\tilde Q_{\Phi})+m^{2}\bigr)H_{\mathrm{hvs}}(p_0)\,f(p),
$$

and the delta resolves into the two sheets with the Jacobian $1/(2E)$,

$$
\delta\bigl(N(\tilde Q_{\Phi})+m^{2}\bigr)=\frac{1}{2E}\Bigl[\delta(p_0-E)+\delta(p_0+E)\Bigr],
$$

so the familiar $\frac{1}{2E}$ is a Jacobian and not a convention. **Invariance is inherited from the level set.** The map depends on the element only through $N(\tilde Q_{\Phi})$, and $\mathcal{M}=0$ is one equation in the four coefficients, so the set it cuts is the hyperboloid on which the interval takes its fixed value and the measure carried on that set is the hyperboloid's own, not a frame-dependent density. The invariant-measure article constructs it as the homogeneous-space measure of the shell and records the $\frac{1}{2E}$ as the Jacobian of the delta function.

**The dimension of the delta function is the inverse of the map's.** $\mathcal{M}$ carries the dimension of an energy squared, so $\delta(\mathcal{M})$ carries its inverse, and the product with $d^{4}p$ is dimensionless in the standard normalization. A delta function of a bare norm symbol would have the same dimension and no defined argument; the dimension check alone does not catch the error, which is why the argument must be written.

## Use 4: The Determinant, the Effective Action and the Thermal Free Energy

**One loop is a trace of a logarithm of the map.** At a mode the fluctuation operator is central and equal to the map, $S^{(2)}=\kappa\,e_t$ with $\kappa=\mathcal{M}(\tilde Q_{\Phi})$. On the two-complex-dimensional module its determinant is the square of the single value,

$$
\det\bigl(S^{(2)}\bigr)\Big|_{\text{module}}=\kappa^{2},\qquad \Gamma_1=\tfrac12\,\mathrm{tr}\log S^{(2)},\qquad \log Z=-\tfrac12\,\mathrm{tr}\log\mathcal{M},
$$

so the one-loop effective action is a functional of the same object that defines the propagator, and the factor two is the module's dimension rather than a convention. The functional determinant article states the central case in exactly this form.

**The Euclidean operator is a different map with the same skeleton.** The analytic continuation replaces the indefinite norm by the definite Hermitian form on the same element,

$$
\mathcal{M}_E(\tilde P_{\Phi,E})=\langle\tilde P_{\Phi,E},\tilde P_{\Phi,E}\rangle_{*}+m^{2}=k_{\mathrm{eu}}^{2}+m^{2}>0,
$$

positive at every grid point, minimum $m^{2}=0.49$ at $k_{\mathrm{eu}}=0$. The Lorentzian map has a zero set and therefore a pole; the Euclidean map has neither. **That difference is the whole content of the Wick rotation at this level:** the rotation changes the norm from indefinite to definite, so it changes a level set into a strictly positive function.

**Thermally the consequence is analyticity.** Because $\mathcal{M}_E>0$ on the Matsubara grid, $D_E=1/\mathcal{M}_E$ is bounded and real-analytic there, the Gaussian converges, and the free energy is a sum over modes with no pole and no prescription. The thermal formalism therefore needs the definite operator and states the Lorentzian one only to identify what was continued.

## Use 5: The Off-Shellness Variable

**The map is the natural measure of distance from the shell.** The dimensionless ratio

$$
\frac{\mathcal{M}(\tilde Q_{\Phi})}{m^{2}}=1-\lambda^{2}\quad\text{on}\quad \tilde Q_{\Phi}=\lambda\tilde P_{\Phi}
$$

is zero on the shell, positive inside it and outside the light cone, and negative beyond it. No other scalar in the corpus has these properties: $E$ alone changes under a boost, $\vec p^{\,2}$ alone is not frame-independent, and the norm alone is not zero on the shell. The map depends on the frame only through the norm, vanishes exactly on the shell, and carries the mass term as its unit.

**It is the expansion variable of the two-point function.** The regular part of $D_F$ is written $c_0+c_1\mathcal{M}+c_2\mathcal{M}^{2}+\cdots$, and the residue is the coefficient of $\mathcal{M}^{-1}$. Any truncation scheme stated in the corpus in terms of "distance from the shell" is a truncation in this variable, whether or not the symbol is used.

## Use 6: A Numerical Test of Any Momentum Routine

**One line decides whether a momentum is on shell.** Evaluate $\mathcal{M}$ on the element and require machine zero; then evaluate it off shell and require the opposite. The test is frame-independent, and dimensionless after division by $m^{2}$.

**The test has two failure modes, and both are visible in this review.** The first is a bare norm symbol: the expression accepts whichever element the reader supplies, so the test can be run on the fixed datum and pass vacuously, returning zero for every momentum in the world. The second is a wrong dispersion relation: with $E_{\vec p}=\sqrt{\vec p^{\,2}+m^{2}}$ in place of $\sqrt{\vec p^{\,2}+m^{2}}$ no momentum can reach the level set, and the test fails for reasons that look like arithmetic. Both were present in the corpus; the first in the notation of the operator, the second in the opening line of the reduction article, which read $E_{\vec p}=\sqrt{\vec p^{\,2}+m^{2}}$.

## What the Map Does Not Do

**It does not define the mass.** $m$ is inserted, one number per species, and the level set is not a definition of its label. Reading the level set as a definition is the collapse, and the collapse is empty.

**It is not additive.** $\mathcal{M}(\tilde Q_{\Phi,1}+\tilde Q_{\Phi,2})\neq\mathcal{M}(\tilde Q_{\Phi,1})+\mathcal{M}(\tilde Q_{\Phi,2})$, because the norm is quadratic and multiplicative rather than linear. A sum of two momenta is not a difference of two levels.

**It is not a real function on the whole algebra.** Off both sectors the norm is complex, the level sets have codimension two, and they separate nothing, so no shell and no mass can be read. The domain restriction to $\mathbb{B}_{\Phi}$ is what makes $\mathcal{M}=0$ a hypersurface; it is not a convenience.

**It does not determine the residue.** The residue is $Z$ for a scalar and $\mathcal{A}_p+m$ for a field with spin. Those are dynamical; the map supplies only the pole.

**Its sign is a convention at the level of the wave operator.** The map is fixed; the factor $-1$ per leg between "inverse propagator" and "wave operator's symbol" is a choice about external states.

## The Name Collision

**The glyph $\mathcal{M}$ carries several objects in the corpus, and only one of them is this map.** The others are subscripted or contextual, and the rule that keeps them apart is the conventions' own: a named object takes a calligraphic letter and a subscript that spells it.

| glyph | object | where |
| --- | --- | --- |
| $\mathcal{M}(\tilde Q_{\Phi})$ | the mass-shell operator | this article |
| $\mathcal{M}_{\mathrm{mod}}$ | the modular operator of Tomita–Takesaki | fifteen articles |
| $\mathcal{M}_{\omega,\xi_{\mathrm{alt}}}$ | the Araki relative modular operator | relative entropy |
| $\mathcal{M}_{ij}$ | the charge inertia tensor | Larmor precession |
| $\mathcal{M}_{\text{vac}}$ | the vacuum manifold | the vacuum as an idempotent |
| $\mathcal{M}_E$ | the Euclidean mass-shell operator | Matsubara, thermal |
| $\mathcal{M}$ | the carrier module over the internal algebra, and an algebra of observables | CCM independence, confinement |
| $\mathcal{M}(\dots)$ | a scattering amplitude, in the standard notation | electroweak fixing, Compton |

**The two that must never be confused are the mass-shell operator and the amplitude.** They are written with the same letter and with an argument list, and one is a real central scalar while the other is a complex number for a process. The mass-shell operator always has the argument $\tilde Q_{\Phi}$ and always the offset $m^{2}$; the amplitude never does.

## Summary of Notation

| symbol | reading |
| --- | --- |
| $N(\tilde Q)=\tilde Q\tilde Q^{\natural}$ | the quaternionic norm; complex on $\mathbb{B}$, real on each sector; always written with its argument |
| $\tilde Q_{\Phi}\in\mathbb{B}_{\Phi}$ | the free material element, the argument of the map; not the particle's momentum |
| $\tilde P_{\Phi}=m\tilde V_{\Phi}$ | the particle's own momentum, fixed; $N(\tilde P_{\Phi})=-m^{2}$; the letter is never generic |
| $\langle\tilde V_{\Phi}\rangle_{\natural}=-1$ | the fixed norm of the velocity element, the same for every particle |
| $m$ | the mass, an inserted constant of the species; never a function of the argument |
| $\mathcal{M}(\tilde Q_{\Phi})=N(\tilde Q_{\Phi})-N(\tilde P_{\Phi})$ | the mass-shell operator; $=N(\tilde Q_{\Phi})+m^{2}$ |
| $\mathcal{M}(\tilde Q_{\Phi})=0$ | the mass shell, a three-dimensional level set, two sheets |
| $\mathcal{M}(\lambda\tilde P_{\Phi})=(1-\lambda^{2})m^{2}$ | the radial scaling law |
| $D_F=1/(\mathcal{M}-i\epsilon)$ | the propagator, with the pole on the zero set |
| $Z=\lim_{\mathcal{M}\to0}\mathcal{M}D_F$ | the residue, hence the wave-function renormalization |
| $\delta(\mathcal{M})$ | the on-shell measure; $1/(2E)$ is its Jacobian |
| $\mathcal{M}_E=k_{\mathrm{eu}}^{2}+m^{2}$ | the Euclidean continuation, positive with no zero set |
| $\frac{\mathcal{M}}{m^{2}}$ | the dimensionless off-shellness of an element |

## Further Reading

- [The LSZ Reduction Formula in Biquaternionic Form](../articles_physics/the-lsz-reduction-formula-in-biquaternionic-form.html), for the operator's definition at the head of the findings, the amputation per leg, and the dimensional form of $E_{\vec p}$.
- [The Feynman Propagator in Biquaternionic Form](../articles_physics/the-feynman-propagator-in-biquaternionic-form.html), for $D_F=1/(\mathcal{M}-i\epsilon)$ and the Feynman shift as a deformation of the scalar.
- [The Functional Determinant in Biquaternionic Form](../articles_physics/the-functional-determinant-in-biquaternionic-form.html), for $\log Z=-\tfrac12\mathrm{tr}\log\mathcal{M}$.
- [The Functional Integral in Biquaternionic Form](../articles_physics/the-functional-integral-in-biquaternionic-form.html), for the kinetic operator's symbol.
- [The Generating Functional and the Effective Action in Biquaternionic Form](../articles_physics/the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html), for the relative sign of the source kernel and the classical field.
- [The Matsubara Thermal Formalism in Biquaternionic Form](../articles_physics/the-matsubara-thermal-formalism-in-biquaternionic-form.html), for $\mathcal{M}_E=k_{\mathrm{eu}}^{2}+m^{2}$ and the analyticity of the thermal propagator.
- [The Invariant Measure on the Mass Shell](../articles_physics/the-invariant-measure-on-the-mass-shell.html), for $\delta\bigl(N(\tilde Q_{\Phi})+m^{2}\bigr)$ and the $\frac{1}{2E}$ Jacobian.
- [The Null Four-Momentum: What the Cone Derives and What Must Be Added](../articles_physics/the-null-four-momentum.html), for why the mass is readable on the material sector and nowhere else.
- [The N Norm: Mass, Angle and the Cone](../articles_physics/the-complete-polar-decomposition-of-a-regular-biquaternion.html), for the multiplicativity of the norm and the level sets as shells.
- [Mass: The Definition, the Representatives and the Limits](mass-definition-and-interpretations.html), for the single definition of the mass and the six readings of it.
- [Correspondences between the Common Elements of the Material and the Informational Sectors](../articles_physics/correspondences-between-the-common-elements-of-the-material-and-the-informational-sectors.html), for the $\tilde P_{\Phi}$ and $\tilde Q_{\Phi}$ rows, and [Physics Units and the Original Planck Units](../articles_physics/physics-units-and-the-original-planck-units.html), for the operator's dimension.
- [Introduction to the Biquaternion Universe](../articles_physics/introduction-to-the-biquaternion-universe.html), for the material part $\tilde Q_{\Phi}$ and the informational part $\tilde Q_{\Psi}$ of a general element.
