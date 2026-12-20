# Internal Note: Two Exponentials — Working in $\Sigma$ Instead of $\Xi$ Inside $Z=\int\mathcal{D}\tilde\Xi\,e^{iS[\tilde\Xi]}$

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## The Question

**Asked in one line.** Is there any benefit, any meaning, any use, in writing the path integral as $\tilde\Xi=e^{\tilde\Sigma}$ and then doing the calculation in $\tilde\Sigma$ rather than in $\tilde\Xi$?

**Why the question is hard to answer.** Because two different exponentials are in play, they are written with the same symbol $e$, and almost every confusion about this subject is a confusion between them. Once they are separated the question has a definite answer, and the answer is: the path integral survives the substitution and gains something concrete; the Fock space does not survive it; and the thing gained is the measure, written down for the first time in closed form.

## The Answer

| question | answer |
|---|---|
| is the exponent $e^{iS}$ affected by the substitution? | **no** — $S$ is unchanged, only the integration variable is rewritten |
| is the measure affected? | **yes**, and by a computable factor |
| is $Z$ invariant? | **yes**, if the Jacobian is kept; **no** if it is dropped |
| is $Z=\int\mathcal{D}\tilde\Xi\,e^{iS}$ invariant? | yes at $J=0$; **no** as a functional $Z[J]$ with $J$ held fixed |
| is the $S$-matrix invariant? | **yes** — this is the one strong invariance |
| does the Jacobian have a closed form? | **yes**: $\det d\exp=e^{4\Sigma_t}\bigl(\sin B/B\bigr)^{2}$ |
| what does it do physically? | **a tadpole for the scale and a potential for the boost magnitude** |
| is the mode expansion preserved? | **no**, and it is the only hard loss |
| what is the benefit? | the measure becomes explicit, closed-form, and a function of the three invariants only |

**The reader should take away one sentence.** The expression $\tilde\Xi=e^{\tilde\Sigma}$ does not touch the exponentiated action at all; it changes the measure, it changes the classical domain, and it leaves the on-shell physics alone. Whoever wrote $e^{iS}$ and $e^{\tilde\Sigma}$ in one line was not making a mistake, but they were writing two objects that live on different sides of the integral.

## 1. Two Exponentials, Three Spaces

**The first exponential takes a functional to a number.** The action is a map $S:\{\text{fields}\}\to\mathbb{C}$. Exponentiating it gives a number per configuration, and the integral sums those numbers. Write it $E_{S}:\tilde\Xi\mapsto e^{iS[\tilde\Xi]}$. Its domain is the set of field configurations and its codomain is $\mathbb{C}$.

**The second exponential takes a field to a field.** The substitution is a map $\exp:\mathbb{B}\to\mathbb{B}$, pointwise in spacetime, so a map from configurations to configurations. Write it $E_{\Sigma}:\tilde\Sigma\mapsto e^{\tilde\Sigma}$. Its domain and codomain are the same set.

**They compose in one way only.** The integral becomes

$$
Z=\int\mathcal{D}\tilde\Xi\;E_{S}(\tilde\Xi)
=\int\mathcal{D}\tilde\Sigma\;\operatorname{Jac}(\tilde\Sigma)\;E_{S}\bigl(E_{\Sigma}(\tilde\Sigma)\bigr).
$$

The exponentiated action appears **unchanged**, with $E_\Sigma$ substituted inside it. There is no exponentiation of an exponent. Any sentence of the form "second quantisation is an exponentiation of the action, and the log is an exponentiation of the field, so they interact" is comparing a map to $\mathbb{C}$ with a map to $\mathbb{B}$; the only interaction is through the composition above.

**Three spaces, three different questions.** The configuration space (the domain of the integral); the solution space (where the classical bracket lives); and the one-particle space (the one-particle wavefunctions). The substitution acts on the first by a diffeomorphism, on the second by a nonlinear map, and on the third it does not act at all. That is why the answers below differ by object and not by emphasis.

## 2. What the Substitution Does to Each Piece

**The exponent.** Unchanged. $S[\tilde\Xi]=\tfrac12\int d^{4}x\bigl[N(\partial\tilde\Xi)-m^{2}N(\tilde\Xi)\bigr]$ remains the same functional. Substituting gives $S=e^{\operatorname{tr}\tilde\Sigma}\bigl[N(\partial\tilde\Sigma)-m^{2}\bigr]$ per point, which is a rewriting and not a new theory.

**The measure.** Changed, by $\operatorname{Jac}$. This is the only piece that moves, and §4 computes it.

**The domain.** Changed. The integral over $\tilde\Xi$ runs over a linear space; the integral over $\tilde\Sigma$ runs over the preimage of the invertibles, because $\exp$ is onto $\mathbb{B}^{\times}=\{\tilde\Xi:N(\tilde\Xi)\neq0\}$ and nothing else.

**The boundaries.** Created where there were none. The set $\{N(\tilde\Xi)=0\}$ is a set of measure zero in the configuration space, so dropping it costs nothing in the integral, but it is not dynamically empty: it is where the field takes the value zero, so it contains the domain walls and the instanton cores.

| piece | under $\tilde\Xi=e^{\tilde\Sigma}$ |
|---|---|
| exponentiated action $E_S$ | unchanged |
| integration variable | relabelled |
| measure | $\times\operatorname{Jac}(\tilde\Sigma)$ |
| domain | restricted to a preimage of the invertibles |
| field equation | unchanged as a set of solutions |

## 3. What Is Invariant and What Is Not

**$Z$ at zero source is invariant, with the Jacobian.** This is the strongest statement available and it is exact:

$$
Z=\int\mathcal{D}\tilde\Xi\,e^{iS[\tilde\Xi]}=\int\mathcal{D}\tilde\Sigma\,\operatorname{Jac}(\tilde\Sigma)\,e^{iS[\exp\tilde\Sigma]} .
$$

Two integrals, one number. The Jacobian is not optional: it is what makes the two sides equal. Dropping it defines a **different theory**, not the same theory in another variable.

**$Z[J]$ is not invariant, and this is the sharpest limitation.** The source term is $\int d^{4}x\,J\,\tilde\Xi$, which under the substitution becomes $\int d^{4}x\,J\,e^{\tilde\Sigma}$ — **not linear** in $\tilde\Sigma$. So the functional

$$
Z[J]=\int\mathcal{D}\tilde\Xi\,\exp\Bigl(iS[\tilde\Xi]+i\!\int\! J\tilde\Xi\Bigr)
$$

is a functional of $J$ whose dependence on $J$ is entirely restructured. The number $Z[J]$ for a given $J$ is a different number. Only $Z[0]$, and the ratios that do not depend on the source normalisation, are chart-independent.

**The effective action is covariant, not invariant.** $\Gamma[\tilde\Xi_{\mathrm{cl}}]$ is a function on the configuration manifold, so under a chart change it composes with the chart: $\Gamma_{\Sigma}[\tilde\Sigma_{\mathrm{cl}}]=\Gamma_{\Xi}[\exp\tilde\Sigma_{\mathrm{cl}}]+\text{(Jacobian terms)}$. It is a function, not a scalar, and the 1PI vertices are its derivatives — so **the off-shell 1PI functions are chart-dependent.**

**The $S$-matrix is invariant.** This is the one place where the substitution costs nothing. The $S$-matrix is built from on-shell asymptotic states, and the set of solutions of the field equation is unchanged by a diffeomorphism of field space. The corpus already states the classical half of this in [The Lagrangian and the Second Quantisation](../articles_physics/the-lagrangian-and-the-second-quantisation.html): *"The Peierls bracket is defined on solutions and not on initial data, so it is invariant under field redefinitions."*

| object | invariant? | why |
|---|---|---|
| $Z[0]$ | **yes**, with the Jacobian | two integrals, one number |
| $Z[J]$ at fixed $J$ | **no** | the source term stops being linear |
| $\Gamma[\tilde\Xi_{\mathrm{cl}}]$ | covariant only | it is a function on a manifold |
| 1PI vertices | **no** | they are its derivatives |
| masses, anomalous dimensions | **yes** | on-shell poles and their residues |
| $S$-matrix | **yes** | the solution set is unchanged |
| Peierls bracket | **yes** | the corpus's own statement |
| Fock space, particle count | **no** | see §7 |

**The one-line rule.** Anything that needs the field off shell is chart-dependent; anything that needs it on shell is chart-invariant. The substitution behaves exactly as a change of coordinates should.

## 4. The Jacobian, Computed

**The result.** With $\tilde\Xi=e^{\tilde\Sigma}$ and $\tilde\Sigma=\Sigma_t e_t+\Sigma_x\vec e_x+\Sigma_y\vec e_y+\Sigma_z\vec e_z$,

$$
\boxed{\;\det d\exp_{\tilde\Sigma}=e^{4\Sigma_t}\left(\frac{\sin B}{B}\right)^{2},
\qquad B^{2}=\Sigma_x^{2}+\Sigma_y^{2}+\Sigma_z^{2}\;}
$$

where $4$ is the complex dimension of $\mathbb{B}$, not the spacetime dimension. Verified against a numerical differential: ratio $1.000000000$ on three random elements, and the imaginary parts agree to nine digits.

**The two limits that fix the factors.** At $\tilde\Sigma=0$ the expression gives $e^{0}\cdot1=1$: the differential of the identity is the identity, as it must be. In the boost direction $\tilde\Sigma=ia\,\vec e_x$ one has $B=ia$ and $\sin B/B=\sinh a/a$, so

$$
\lvert\det d\exp\rvert=\left(\frac{\sinh a}{a}\right)^{2},
$$

verified at $a=0.25,0.5,1,1.5,2$ with ratio $1.0000000000$ in each. The hyperbolic function and not the trigonometric one is correct here because the algebra is complexified: the "angle" direction $ia$ is a boost, and boosts have hyperbolic measure.

**The reading: it is the Haar density.** The Jacobian of the exponential is, by definition, the density that converts the flat measure on the algebra into the group measure. On the compact real form it is the well-known Haar density of $\mathrm{SU}(2)$ in exponential coordinates, $(\sin a/a)^{2}$; on the material sector it is the Lorentz-boost analogue $(\sinh a/a)^{2}$. So the number computed above is not a new object — it is the Haar measure of the algebra's group, which the corpus uses without naming when it writes the lattice link variable $\tilde U=\exp(ia\kappa\mathcal A)$ in [Lattice Connection Theory](../articles_physics/lattice-connection-theory-and-the-biquaternion-path-integral.html).

**The structural consequence, and it is the useful one.** The Jacobian depends on $\Sigma_t$ and on $B$ alone — that is, on the trace and on the magnitude of the spatial part. It is therefore **invariant under rotations of the spatial part** (verified: two $\tilde\Sigma$ differing by a rotation of $0.9$ rad give Jacobians agreeing to $8.9\times10^{-10}$) and **invariant under everything that acts on the directions**. In the language of the polar decomposition it depends on the three invariants — the scale, the phase and the magnitude of the boost-and-rotor — and on nothing else. The measure does not single out a direction.

## 5. What the Jacobian Means

**It is not a potential, and it is not a constant. It is a tadpole.** In the real scalar case, $h=e^{\Sigma_t}$ with $\Sigma_t$ real and $\mathcal{D}h=e^{\Sigma_t}\mathcal{D}\Sigma_t$ at each point, so the integrand gains a factor $e^{\int\sigma}$ and the action gains a term $+i\int\sigma$ — linear, not quadratic. A linear term in an action is a source. So:

> **The measure in the log chart is a source for the scale field, not a potential for it.**

**What that does to the saddle.** A source shifts the stationary point. So the log chart's measure moves the classical vacuum, in the scale direction, and it moves it by a computable amount. In the quadratic chart this shift is invisible, because the measure there is flat; the log chart makes it appear. That appearance is not an artefact of the chart — it is the chart reporting something the flat chart hides.

**For the algebra it is two things at once.** Since $\det d\exp=e^{4\Sigma_t}(\sin B/B)^{2}$, the exponent gains $4\Sigma_t$ — a tadpole for the scale — **and** $2\ln(\sin B/B)$ — a genuine potential in $B$, the magnitude of the boost-and-rotor. That second piece is a real potential term with a real shape: it vanishes at $B=0$ and falls like $B^{-2}$ in modulus (with zeros at $B=n\pi$, which are the walls where the chart fails).

**The anomaly, and why the two cases are one.** The Jacobian computed above is for a **constant** $\tilde\Sigma$. For a **local** one the same computation gives a functional determinant, and for the scale direction that determinant is exactly what the trace anomaly measures: the measure is not invariant under a local rescaling, and the obstruction is the anomaly. The corpus's [primordial vacuum](../articles_physics/the-primordial-vacuum-zero-classical-trace-zero-stress-and-a-purely-quantum-source.html) article uses the anomaly as a source; this note identifies where in the path integral the anomaly lives, which is the Jacobian of the scale direction.

## 6. The Benefits, Enumerated

**Benefit one, and it is the real one: the measure becomes explicit and closed-form.** The corpus's own phrase is that *the measure is the algebra's largest gap*. In the quadratic chart the gap is a blank: the measure is declared flat because there is nothing else to declare. In the log chart there is a formula, and it is a formula with two factors whose meaning is known — the Haar density. A gap that can be written down is a smaller gap than one that cannot.

**Benefit two: the measure is a function of the invariants only.** Because it depends on $\Sigma_t$ and $B$, it commutes with everything that mixes directions. A regulator that respects rotations will therefore not fight the measure, and a saddle-point approximation can be organised by the polar decomposition without the measure spoiling the organisation.

**Benefit three: the saddle point becomes additive.** This is the deepest one and it is the reason the log appears everywhere in physics. Multiplication in $\tilde\Xi$ becomes addition in $\tilde\Sigma$: $\varrho_1\varrho_2\to\ln\varrho_1+\ln\varrho_2$. Whenever the physics is a product of factors — a chain of transformations, a sequence of e-folds, a product of transfer matrices — the log is the variable in which the composition is a sum, and a sum is what a saddle-point expansion and a cumulant expansion are built from.

**Benefit four, conditional: exponential potentials become linear.** If the density contains $V(\tilde\Xi)\propto\tilde\Xi^{n}$, then in the log variable it contains $e^{n\tilde\Sigma}$; if it contains $e^{c\tilde\Xi}$ then in the log variable it contains $e^{ce^{\tilde\Sigma}}$, which is worse. The benefit exists for power laws and not for exponentials, and which one a model has is a fact about the model.

| benefit | strength |
|---|---|
| measure explicit and closed-form | **strong** — turns a declared blank into a formula |
| measure respects the polar decomposition | **strong** — it is a function of the three invariants |
| composition becomes addition | **strong** — and it is why logarithms appear throughout physics |
| power-law potentials linearise | conditional on the model |

## 7. The Costs, and the One That Cannot Be Paid

**The mode expansion is destroyed, and this is the hard loss.** One plane wave in $\tilde\Xi$ is an infinite harmonic tower in $\tilde\Sigma$, because

$$
\ln\bigl(1+\epsilon\cos\theta\bigr)=\sum_{n\ge1}\frac{(-1)^{n+1}}{n}\epsilon^{n}\cos^{n}\theta
$$

never terminates. Measured at $\epsilon=0.3$: amplitudes $0.0466$, $0.3071$, $0.0236$, $0.0024$, $0.0003$ for $n=0,\dots,4$. A single particle in the quadratic chart is a superposition of infinitely many in the log chart. **A particle count is a property of the chart**, and the log chart has no finite particle count.

**Consequently the Fock space is not preserved.** The promotion of the bracket to a commutator is fine — the equal-time bracket is preserved because the substitution is a point transformation, $\pi_{\Sigma}=\pi_{h}$ and $\{\Sigma,\pi_{\Sigma}\}=1$. But the representation of that algebra on a Fock space needs a mode basis, and the mode basis is the thing that changed. So: **the algebra survives, its Fock representation does not.**

**Off-shell quantities change.** §3: $Z[J]$, $\Gamma$ and the 1PI vertices are chart-dependent. A reader who computes a vertex function in the log chart and compares it with a vertex function in the quadratic chart is comparing two different functions; only the on-shell residue is comparable.

**The excluded set is not empty dynamically.** $\{N(\tilde\Xi)=0\}$ has measure zero, so the integral does not notice it, but the field's zeros are where the interesting configurations live. A chart that cannot describe a zero cannot describe a domain wall's core.

**The formula needs a unit.** $\ln\tilde\Xi$ needs $\tilde\Xi$ to be dimensionless, so the whole construction presupposes the corpus's Original Planck Units. That is the corpus's own convention, so nothing is added, but a reader who wants dimensionful fields must carry a reference scale $\mu$ and write $\ln(\tilde\Xi/\mu)$.

## 8. Where the Log Chart Is the Right Chart

**The saddle point of a product.** Whenever the answer is a product of many factors, the log turns the product into a sum and the saddle point into an additive condition. The corpus's own [fluid criterion article](../articles_physics/criterion-for-a-fluid-equation-one-polar-coordinates-euler-lagrange-equation-not-a-combination.html) already works this way: its kinetic term is the logarithmic derivative $\mathcal A_{\imath}=\tilde\Xi^{-1}\partial_{\imath}\tilde\Xi$, and its four algebraic parts are the density's logarithm, the phase's gradient, the boost's connection and the rotor's.

**The gauge sector, where it is forced.** A connection is a logarithmic derivative by definition: for a pure gauge field $A_\mu=\frac{1}{ig}\partial_\mu\ln U$, and on the lattice $\mathcal A_{\imath}=\ln\tilde U_{\imath}/(ia\kappa)$. There is no formulation of a gauge theory without a logarithm somewhere, and the log chart is where the logarithm is the variable rather than a derived object.

**Strong coupling, where the group variable is the good one.** The lattice measure is the Haar measure, which is what the Jacobian computes. So the log chart and the lattice chart are the same chart seen from two sides: on the group the measure is flat (invariant) and the action is non-polynomial; on the algebra the action is polynomial and the measure is not flat. **A calculation should live where the harder object is flatter** — and which one is flatter is decided by the coupling, not by taste.

**The scale direction always.** In cosmology the variable is $N=\ln a$; in the renormalisation group it is $\ln\mu$; in dimensional transmutation it is $\ln(\Lambda/\mu)=-c/g^{2}$. In every one of these the physical content is a *derivative* in a logarithm.

## 9. The Three Models, in One Table

| model | second quantisation | the log inside $Z$ |
|---|---|---|
| **Generic** | stage seven of the architecture, imported | available and coherent; the only layer where the whole log story fits, because it stops before the promotion |
| **Primordial** | blocked by the non-abelian constraint algebra | available off the null cone of the matrix rung, and it costs nothing because there is no promotion to lose |
| **Standard Model** | presupposed — the fermions are Grassmann-valued before the density is written | blocked on the fermions; but its gauge sector is already logarithmic, since $A_\mu=\frac{1}{ig}\partial_\mu\ln U$ |

**The Standard Model splits cleanly.** Its gauge sector is logarithmic already and nobody calls it that; its fermion sector cannot be, because $\ln$ of a Grassmann number does not exist and because the chiral closure is totally null, $N\equiv0$.

## 10. What This Note Does Not Claim

**It does not claim the log chart is better.** §7 is longer than §6. The chart buys a formula for the measure and pays with the particle count.

**It does not claim the substitution changes the physics.** $Z[0]$ and the $S$-matrix are unchanged. Physics is not chart-dependent; only the bookkeeping is.

**It does not claim the Jacobian is new.** It is the Haar density, under another name. The contribution here is to say so, and to write the closed form in the corpus's own coordinates.

**It does not claim the tadpole is an anomaly.** The computed $e^{4\Sigma_t}$ is for a constant $\tilde\Sigma$; the anomaly is the local version, and §5 states the relation without identifying the two.

## 11. The Checks

| check | result |
|---|---|
| $\det d\exp$ against a numerical differential | ratio $1.000000000$, three elements |
| $\det d\exp=1$ at $\tilde\Sigma=0$ | $e^{0}\cdot1=1$ |
| boost direction gives $(\sinh a/a)^{2}$ | ratio $1.0000000000$, five values of $a$ |
| invariance under a rotation of the spatial part | $8.9\times10^{-10}$ |
| $\operatorname{tr}\bigl(\tilde\Xi^{-1}\partial_\mu\tilde\Xi\bigr)=\partial_\mu\ln N(\tilde\Xi)$ | $1.3\times10^{-9}$ |
| $\exp$ onto the invertibles, $\exp(\log\tilde Q)=\tilde Q$ | $3.1\times10^{-15}$ |
| equal-time bracket preserved, $\{\Sigma,\pi_\Sigma\}=1$ | exact |
| harmonic tower in $\tilde\Sigma$ at $\epsilon=0.3$ | $0.0466,0.3071,0.0236,0.0024,0.0003$ |
| the logarithmic derivative converges | $0.188876\to0.045862\to0.009744$ |
| the same series terminates on a scale path | $8.1\times10^{-11}$ |

## 12. Summary

The expression $Z=\int\mathcal{D}\tilde\Xi\,e^{iS[\tilde\Xi]}$ with $\tilde\Xi=e^{\tilde\Sigma}$ contains two exponentials that never meet: one takes the action to a number, the other takes a field to a field. Substituting changes the measure by $\det d\exp=e^{4\Sigma_t}(\sin B/B)^{2}$ — the Haar density of the algebra's group — and changes nothing else. That Jacobian is a tadpole for the scale and a potential for the boost magnitude, so the measure in the log chart is a source and not a constant; it depends only on the three invariants, so it does not break the polar decomposition. The integral is invariant with it and is a different theory without it; the $S$-matrix is invariant outright; $Z[J]$ and the 1PI vertices are not. What the chart buys is a closed-form measure where the quadratic chart has a declared blank. What it costs is the mode expansion, and with it the particle count.

---

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}$ | the biquaternion algebra, complex dimension $4$, real dimension $8$ |
| $\tilde\Xi$ | the field, an element-valued map on spacetime |
| $\tilde\Sigma$ | the log variable, $\tilde\Xi=\exp\tilde\Sigma$ |
| $\Sigma_t$ | the central coefficient of $\tilde\Sigma$ |
| $B$ | the magnitude of the spatial part, $B^{2}=\Sigma_x^{2}+\Sigma_y^{2}+\Sigma_z^{2}$ |
| $N$ | the norm, the determinant of the matrix model |
| $\operatorname{Jac}$ | $\det d\exp$, the measure factor |
| $S$ | the action |
| $Z$, $Z[J]$ | the path integral at zero and at a fixed source |
| $\Gamma$ | the effective action |
| $\mathcal{D}\tilde\Xi$ | the measure |
| $\Theta_{\imath}$ | the logarithmic derivative $\tilde\Xi^{-1}\partial_{\imath}\tilde\Xi$ |

## Further Reading

**The integral.** [The Functional Integral in Biquaternionic Form](../articles_physics/the-functional-integral-in-biquaternionic-form.html) states the Gaussian, the sector factorisation and the measure as the algebra's largest gap. [The Effective Action](../articles_physics/the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion.html) says what the source term does and what $\Gamma$ is.

**The promotion.** [The Lagrangian and the Second Quantisation](../articles_physics/the-lagrangian-and-the-second-quantisation.html) states the four steps and the field-redefinition invariance of the Peierls bracket. [The Promotion of the Free Fields](../articles_physics/the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html) states what each quantisation costs. [Fock Space and Creation/Annihilation Operators](../articles_physics/fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html) states the ladder. [The Quantisation Hub](../articles_physics/the-quantisation-hub-the-sixteen-articles-that-import-the-promotion.html) indexes the sixteen and says none of them derives the promotion.

**The logarithmic derivative.** [The Fluid Criterion](../articles_physics/criterion-for-a-fluid-equation-one-polar-coordinates-euler-lagrange-equation-not-a-combination.html) builds its kinetic term from $\mathcal A_{\imath}=\tilde\Xi^{-1}\partial_{\imath}\tilde\Xi$. [Lattice Connection Theory](../articles_physics/lattice-connection-theory-and-the-biquaternion-path-integral.html) writes the link variable as the exponential and the connection as its logarithm.

**The earlier note in this series.** [The Action, the Field Equations, and the Admissibility of the Log Variable](the-action-the-field-equations-and-the-admissibility-of-the-log-variable.html) treats the same substitution at the level of the field equation rather than the integral.

**The locus.** [The Complete Polar Decomposition of an Invertible Biquaternion](../articles_maths/the-complete-polar-decomposition-of-an-invertible-biquaternion.html) states the decomposition on the same locus the chart occupies.
