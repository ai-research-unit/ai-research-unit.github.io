# __The One-Loop Coefficient of Electrodynamics: Vacuum Polarisation, the Vertex, and the Running__


----> <a href="../articles_physics_simplified/the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** This is the one-loop slot of *Biquaternion Universe Quantum Electrodynamics*, and its question is how many
independent numbers a single loop carries. Three diagrams present themselves — the fermion bubble on the photon line,
the triangle at the vertex and the fermion self-energy — and the article asks which of their divergent parts are
independent, which of their finite parts are measured, and what each finite part is called in the laboratory. It names
the three one-loop objects, states which combinations are independent, and computes the finite parts that are measured.

**The claim.** The one-loop correction has three objects — vacuum polarisation, vertex and self-energy — but only two
independent constants, because the Ward identity ties the vertex to the self-energy. All three are finite after the
regulator slot's subtraction, and their finite parts are the running of the charge, the anomalous magnetic moment and
the Uehling potential.

**The answer.**

$$
\boxed{\;
\Sigma(k^{2})\Big|_{k^{2}\gg m^{2}}=\frac{2\pi\alpha_u}{3\pi}\left(\ln\frac{k^{2}}{m^{2}}-\frac53\right),
\qquad
F_2(0)=\alpha_u,
\qquad
V_{\mathrm{Uehling}}(r)=-\frac{e^{2}}{r}\Bigl(1+\frac{2\pi\alpha_u}{4\sqrt{\pi}}\,\frac{e^{-2mr}}{(mr)^{3/2}}+\cdots\Bigr)
\;}
$$

**What it does not do.** It does not compute two loops, and it does not compute the hadronic vacuum polarisation. The
first is a longer calculation of the same kind; the second is outside the category, because the category's charged
content is the fermion list and not the bound states of QCD.

**Standing.** The conventions are those of *Algebra and Element Conventions* and *Frame and Metric Conventions*: the
metric carries four $+1$, the weight is $\varepsilon=(1,-1,-1,-1)$, the charge is $e$ with $e^{2}=\alpha_u=1/861.023$ (unrationalized: Coulomb potential $e/r$, force $e_1e_2/r^{2}$), and
$h$ enters only through the angle $\theta=2\pi S$. The loop is the one the regulator slot subtracts, and the
subtraction is dimensional regularisation's.

## The Three Objects

| diagram | the object | what it corrects |
|---|---|---|
| the fermion bubble on the photon line | $\Sigma_{\imath\jmath}(k)$ | the photon propagator, hence the charge |
| the triangle | $\Gamma_{\imath}(p,p')$ | the vertex, hence the magnetic moment |
| the fermion self-energy | $\Sigma(p)$ | the fermion propagator, its mass and its field |

**Why three and not four.** The scalar, if kept, adds a bubble and a seagull, but they are the same two objects with
different coefficients. The category's one-loop is the fermion's, and the scalar's is a quarter of it. The quarter is
not an approximation: the Dirac trace carries four components against the scalar's one, so every coefficient the
scalar produces is the fermion's divided by four, and no new object appears.

**The divergence bookkeeping.** Each object has one divergent part, and the divergent parts pair with the counterterms
of the regulator slot. Written as a table, the one-loop content of the category is three lines:

| object | divergent part | counterterm | finite part |
|---|---|---|---|
| $\Sigma_{\imath\jmath}$ | $(k_{\imath} k_{\jmath}-k^{2}g_{\imath\jmath})\,\delta\Sigma$ | $Z_3$ | the running, the Uehling potential |
| $\Gamma_{\imath}$ | $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\,\delta\Gamma$ | $Z_1$ | $F_2(0)$, the anomalous moment |
| $\Sigma$ | $\delta m+\delta Z_2\,(i\sum_{\imath} p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m)$ | $Z_2,\ \delta m$ | the mass's scale dependence |

**Why they are not independent.** The Ward identity makes the vertex's divergence equal the self-energy's, so the
vertex and the self-energy share one counterterm. The independent constants are two: $Z_3$ for the photon and $Z_2$
for the fermion, with the vertex's equal to $Z_2$. The table's four counterterm symbols therefore collapse to three,
and the three divergent objects to two constants — which is why the loop is called a two-constant calculation.

## The Vacuum Polarisation

The one-loop photon self-energy is the fermion bubble,

$$
\Sigma_{\imath\jmath}(k)=-8\pi^{2}e^{2}\int \mathrm d^{4}p\,\;
\mathrm{tr}\bigl[iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\,S(p)\,iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\,S(p-k)\bigr],
$$

and the trace leaves a transverse tensor times a scalar integral.

**The trace.** With $S(p)=i(i\sum_{\imath} p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m)/(p^{2}-m^{2})$ the trace is
$4[2p_{\imath} p_{\jmath}-p_{\imath} k_{\jmath}-p_{\jmath} k_{\imath}+g_{\imath\jmath}(m^{2}-p^{2}+p\cdot k)]$. The $p_{\imath} p_{\jmath}$ term carries the
divergence, and the rest reorganises, after the shift below, into the transverse projector times a scalar. That is the
whole of the tensor algebra; no separate cancellation is needed, because the projector is the only rank-two tensor
available that vanishes at $k=0$.

**The Feynman parameter.** Combining the two denominators with a parameter $x$ on the second, shifting
$p\mapsto p+xk$ and dropping the odd term makes the numerator symmetric, and the angular integral is a scalar. What
survives is one dimension:

$$
\Sigma(k^{2})=\frac{4\pi\alpha_u}{\pi}\int_0^{1}\mathrm dx\,x(1-x)
\ln\frac{m^{2}}{m^{2}-k^{2}x(1-x)}.
$$

**The constant.** At $k^{2}\gg m^{2}$ the logarithm splits, up to the $i\pi$ of the timelike continuation, into
$\ln(k^{2}/m^{2})+\ln[x(1-x)]$. The two integrals are the ones the constant comes from:

$$
\int_0^1 x(1-x)\,\mathrm dx=\frac16,
\qquad
\int_0^1 x(1-x)\ln[x(1-x)]\,\mathrm dx=-\frac{5}{18}.
$$

The first multiplies the logarithm and gives $\frac{2\pi\alpha_u}{3\pi}\ln(k^{2}/m^{2})$; the second gives
$-\frac{10\pi\alpha_u}{9\pi}$, which is $-\frac53$ times the first coefficient. That is the origin of the $\frac53$: a
weighted logarithm, not a fitted number.

After the subtraction the integral keeps its form — the subtraction removes the divergence and leaves the finite part —
and for $k^{2}\gg m^{2}$ it becomes $\frac{2\pi\alpha_u}{3\pi}(\ln(k^{2}/m^{2})-\frac53)$. The $\frac53$ is the finite part's
constant; the logarithm is the scale dependence the $\beta$ function integrates.

**The sign.** The spectral density is positive, so the imaginary part is positive above threshold and the real part
increases with $k^{2}$. That is screening: the effective charge grows with the scale, which is the $\beta$ function's
positive sign read as a finite part.

**The spectral density.** Above the pair threshold the polarisation's imaginary part is the pair production, and it has
the closed form

$$
\operatorname{Im}\Sigma(k^{2})=\frac{2\pi\alpha_u}{3}\Bigl(1+\frac{2m^{2}}{k^{2}}\Bigr)
\sqrt{1-\frac{4m^{2}}{k^{2}}},\qquad k^{2}>4m^{2}.
$$

It vanishes at $k^{2}=4m^{2}$ like the square root of the excess energy, and it tends to $\frac{2\pi\alpha_u}{3}$ at large
$k^{2}$, the residue that the real part's logarithm differentiates to. The two limits are the article's check on the
finite part: the same coefficient $\frac{2\pi\alpha_u}{3\pi}$ appears in the real logarithm and in the asymptotic imaginary
constant.

**The threshold.** Below $2m$ the logarithm is real and the correction is a small negative constant; above $2m$ the
polarisation has an imaginary part, which is the statement that the photon can fluctuate into a pair. The imaginary
part is the cross section's, by the optical theorem, and it is the first place the category's content shows in a
propagator.

**The Uehling potential.** The Fourier transform of the corrected propagator gives a correction to the Coulomb
potential that falls exponentially beyond the Compton wavelength of the loop fermion. The correction is the
polarisation's finite part, and it is the first quantum correction to a classical force. The coefficient in front of
the exponential is $2\pi\alpha_u/(4\sqrt{\pi})=1.03\times10^{-3}$, and at $r=1/m$ the correction carries $e^{-2}=0.135$, so
the potential differs from Coulomb by $1.4\times10^{-4}$ at one Compton wavelength and by far less outside.
[What the One-Loop Coefficient Is For](what-the-one-loop-coefficient-is-for-in-electrodynamics.html)
computes the potential and its atomic effect.

## The Vertex

The vertex correction is

$$
\Gamma_{\imath}(p,p')=iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\,F_1(q^{2})+\frac{iS_{\imath\jmath}q_{\jmath}}{2m}F_2(q^{2}),
$$

with $q=p'-p$. The two form factors are the charge and the magnetic moment, and at one loop

$$
F_1(0)=1+\frac{2\pi\alpha_u}{3\pi}\Bigl(\ln\frac{m}{\mu_{\mathrm{IR}}}+\cdots\Bigr),
\qquad
F_2(0)=\alpha_u.
$$

**The form factors' division of labour.** $F_1$ multiplies the structure the tree vertex already has, so it is the
charge's correction and its value at $q^{2}=0$ is the wavefunction renormalisation. $F_2$ multiplies a structure the
tree vertex does not have, $S_{\imath\jmath}q_{\jmath}$, which is a magnetic moment; its value at $q^{2}=0$ is therefore a new
number, not a correction to an old one. That division is why the moment is the cleaner test: $F_1(0)$ is tied to
$Z_2$, and $F_2(0)$ is tied to nothing and is a pure prediction.

**The magnetic moment.** $F_2(0)$ is the anomalous moment, $a=(g-2)/2=\alpha_u=1.1614\times10^{-3}$. It is the
one-loop coefficient's most precise test, and the measured value agrees to twelve digits after the two- and
three-loop terms are added. The one-loop term alone is $0.116$ per cent of the moment; the two-loop term is
$-0.328\,478\,965(2\alpha_u)^{2}$, smaller by a factor $2\alpha_u\approx2.3\times10^{-3}$, and the three-loop term
smaller again. The coefficient $1/(2m)$ in front of the second structure is the same one that fixes $g=2$ at tree
level and is untouched by the renormalisation; the Ward identity $q_{\imath}\Gamma_{\imath}=0$ forces the divergent part onto
the first structure, so nothing divergent reaches the second and the anomaly is finite with no counterterm of its own.

**The infrared.** $F_1$ has an infrared logarithm, because the vertex with a soft photon exchanged is not
infrared-finite by itself. The logarithm cancels against the bremsstrahlung's when the two are added, and the sum is
the observable. The cancellation is the Bloch–Nordsieck theorem's, and it is why the category prints the vertex with a
regulator and the cross section without one. The cancellation is not a small correction: the logarithm is
$\ln(m/\mu_{\mathrm{IR}})$ and diverges as $\mu_{\mathrm{IR}}\to0$, so only the sum has a limit.

## The Sectors of the Three Structures: Why the Charge's Correction Is Absorbed and the Moment's Is Not

**The division of labour is usually stated and never explained.** $F_1$ multiplies a structure the tree vertex already has, so its $q^{2}=0$ value is absorbed by $Z_2$; $F_2$ multiplies a structure the tree vertex lacks, so its value is a new number. That is true of any theory with a vector vertex. What the biquaternion algebra adds is a **reason**: the two structures are not two terms of one kind, they are **three objects in three different sectors**, and a structure's sector is the sector of the observable it multiplies.

**The split is exact and has no third term.** Take the product of the two directions a vertex carries — one from the fermion line, one from the right multiplier that the on-shell condition supplies. That product separates into a **symmetric** part, which is the metric $\varepsilon_{\imath}$ on the diagonal and zero off it, and an **antisymmetric** part, which is the bivector $\mathcal G_{\imath\jmath}=-i\,c_{\imath}c_{\jmath}$ with the minus from the reversal $\vec e_y\vec e_x=-\vec e_z$. Written as a Gordon identity for an on-shell pair,

$$
\bar w_2\big(c_{\imath}w\big)
=\underbrace{\frac{(p+p_2)_{\imath}}{2m}\,\bar w_2 w}_{\text{convection}}
+\underbrace{\frac{i}{2m}\sum_{\jmath\neq\imath}\varepsilon_{\jmath}q_{\jmath}\;\bar w_2\big(\mathcal G_{\imath\jmath}w\big)}_{\text{bivector}} ,
$$

and **there is no third term**: the momentum sum multiplies the central direction and is what the charge multiplies, the momentum difference multiplies a bivector and is what the moment multiplies. The split is a property of the product of two directions and not an approximation.

**The three structures land in three strata, and the assignment is forced.** A rotation-type bivector acts as a left multiplication by $i\vec e_m$, which the star fixes, $(i\vec e_m)^{*}=i\vec e_m$; it is therefore Hermitian and lies in the **informational** sector $\mathbb{B}_{\Psi}$. A boost-type bivector is two-sided, $i\vec e_{\imath}(\cdot)\vec e_z$, and the star reverses the order and conjugates each factor, $(aQb)^{*}=b^{*}Q^{*}a^{*}$; with $(i\vec e_{\imath})^{*}=i\vec e_{\imath}$ and $\vec e_z^{*}=-\vec e_z$ the two factors' classes are opposite, so the insertion is anti-Hermitian and lies in the **material** sector $\mathbb{B}_{\Phi}$. The convection term is central, in neither.

$$
\boxed{\;\text{magnetic: }i\vec e_m\in\mathbb{B}_{\Psi}\ \text{(Hermitian)},\qquad
\text{electric: }i\vec e_{\imath}(\cdot)\vec e_z\in\mathbb{B}_{\Phi}\ \text{(anti-Hermitian)},\qquad
\text{convection: }e_t\in\mathbb{R}e_t\;}
$$

**The rule, and it is the reason this belongs in this article.** *A vertex structure's sector is the sector of the observable it multiplies.* The magnetic structure's direction is $i\vec e_m$, and the spin generator is $\tilde S_{\Psi,m}=\frac{1}{4\pi}i\vec e_m$ — **the same direction, in the same sector, with the same star eigenvalue.** So the anomalous moment is an $\mathbb{B}_{\Psi}$ effect correcting an $\mathbb{B}_{\Psi}$ observable, and the anomaly's sector is not a label attached afterwards but the sector of the thing being corrected.

**And that explains the absorption asymmetry, which is the point.** $F_1$'s correction multiplies the convection structure, which is **central**: a central correction has no sector to distinguish it from the kinetic term, so it is indistinguishable from a rescaling of the field and is absorbed by $Z_2$. $F_2$'s correction multiplies an **informational** structure, and the informational sector is not where the kinetic term lives, so the correction cannot be absorbed by anything and stands as a number. **The charge's correction is absorbable because it is central; the moment's is a prediction because it is not.** That is the same statement as the standard "a structure the tree vertex already has versus one it does not", read in the algebra's own vocabulary — and the vocabulary is what makes the two cases visibly different rather than distinguished by inspection.

**What the sector reading does not do.** It does not compute the loop, and it does not fix $2\pi\alpha_u$. It names **which object** the anomaly multiplies, and therefore which sector carries the correction; the coefficient is the theory's and $2\pi\alpha_u$ is empirical. That is the same division the minimal-coupling article draws: the algebra names the axis, and physics fixes the magnitude and orientation.

## The Self-Energy

The fermion self-energy corrects the propagator,

$$
S'(p)=\frac{i}{i\sum_{\imath} p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m-\Sigma(p)},
$$

and its divergent part is absorbed by $Z_2$ and $\delta m$. The finite part is the mass's scale dependence, and the
mass's anomalous dimension is proportional to $m$: a massless fermion stays massless.

**The anomalous dimension.** Writing the mass's running as $\mathrm dm/\mathrm d\ln\mu=-\gamma_m m$, the one-loop value
is $\gamma_m=3\alpha_u=3.48\times10^{-3}$. The number is small, which is why the electron's mass is nearly
scale-independent between the atomic and the $Z$ scales; but it is not zero, and its proportionality to $m$ is the
statement that the correction vanishes in the chiral limit.

**What the self-energy does not do.** It does not generate a mass for a massless fermion in the abelian sector at one
loop. The proportionality to $m$ is the chiral symmetry's statement, and it is the one place where the category's
masslessness is protected by a symmetry rather than by a tuning.

## The Cancellation

The three objects are not three predictions. The Ward identity makes the vertex's divergence equal the self-energy's,
so the combination that enters a physical amplitude is finite after $Z_2$ alone. The remaining constant is $Z_3$, and
its residue is the $\beta$ function.

**The identity, written as an equation.** $Z_1=Z_2$ is the abelian Ward identity at one loop. The vertex's
counterterm equals the fermion's, so the two cancel in every amplitude in which the fermion legs are on shell, and the
only surviving renormalisation is the photon's. The count is therefore two constants, not three, and the two are the
photon's field and the fermion's field.

**Why the cancellation is exact.** It is the local phase's conservation, and it holds at every order. The abelian
sector's one-loop is therefore a two-constant calculation, and the two constants are the photon's field and the
fermion's. The non-abelian case needs the ghost and the triple vertex; here the identity is one line.

## The Running

The finite part's scale dependence is the running:

$$
2\pi\alpha_u(\mu)=\frac{\alpha_0}{1-\frac{2\alpha_0}{3\pi}\ln(\mu/\mu_0)} ,
$$

which is the $\beta$ function integrated at one loop. The coefficient $\frac{2\alpha_0}{3\pi}$ is the same
$\frac{2\pi\alpha_u}{3\pi}$ of the polarisation, read at the scale instead of at the momentum. [The Running of the Charge](the-running-of-the-charge-the-thresholds-and-the-piecewise-coupling.html)
integrates it across the thresholds; [The Vacuum Polarisation for One Abelian Charge](the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running.html)
carries the diagram.

**One species, worked.** For the electron alone and $\mu_0=m_e$, the logarithm to $m_Z$ is
$\ln(91.19/0.000511)=12.09$, so the shift in the inverse charge is $\frac{2}{3\pi}\times12.09=2.57$ and
$\alpha_u^{-1}(m_Z)=861.023-2.57=134.47$. Adding the muon and the heavier species moves the number down towards the
measured $803.934$; the bookkeeping is the running article's and the arithmetic here is the single-species check.

**The two-loop remark.** The denominator's linear form is the one-loop solution. A two-loop term adds a
$\ln\ln$ piece and bends the line by a fraction of the one-loop shift, which is why the linear formula is quoted to the
per-mille and not to the per-cent over the range from the electron to the $Z$.

## What the One Loop Does Not Do

It does not compute the two-loop coefficient, which is known and is not the category's business. It does not compute
the hadronic vacuum polarisation, which requires the bound states of QCD and is an input, not a calculation. It does
not compute the electroweak contributions to the magnetic moment, which belong to the parent category.

**The boundary.** The one-loop coefficient is the category's own. Everything beyond it is either a longer
calculation of the same kind or an input from a category the projection deleted, and the article says which.

## Checks

1. The objects. Three: bubble, triangle, self-energy.
2. The independent constants. Two: $Z_3$ and $Z_2$; $Z_1=Z_2$.
3. The trace. $4[2p_{\imath} p_{\jmath}-p_{\imath} k_{\jmath}-p_{\jmath} k_{\imath}+g_{\imath\jmath}(m^{2}-p^{2}+p\cdot k)]$, transverse afterwards.
4. The parameter integral. Weight $\int_0^1x(1-x)=\tfrac16$.
5. The constant. $\int_0^1x(1-x)\ln[x(1-x)]=-\tfrac{5}{18}$, giving $-\tfrac53$.
6. The polarisation. $\frac{2\pi\alpha_u}{3\pi}(\ln(k^{2}/m^{2})-\frac53)$ at large $k^{2}$.
7. The coefficient. $2\pi\alpha_u/(3\pi)=7.74\times10^{-4}$.
8. The sign. Positive spectral density; screening.
9. The spectral density. $\frac{2\pi\alpha_u}{3}(1+2m^{2}/k^{2})\sqrt{1-4m^{2}/k^{2}}$, vanishing at $2m$.
10. The threshold. Imaginary part above $2m$.
11. The magnetic moment. $F_2(0)=\alpha_u=1.1614\times10^{-3}$.
12. The infrared. Logarithm cancels against bremsstrahlung.
13. The mass. $\gamma_m=3\alpha_u=3.48\times10^{-3}$, proportional to $m$.
14. The running. $\alpha_0/(1-\frac{2\alpha_0}{3\pi}\ln(\mu/\mu_0))$; the electron alone moves $861.023\to134.47$.

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## Summary

Three one-loop objects, two independent constants. The bubble gives the running and the Uehling potential; the triangle
gives the anomalous moment; the self-energy gives the mass's scale dependence. The Ward identity ties the vertex to the
self-energy, so the charge's renormalisation is the photon's alone.

The finite parts are the measured ones: $2\pi\alpha_u/(3\pi)$ in the polarisation, $\alpha_u$ in the moment, and the
logarithm that runs the charge. The $\frac53$ is a weighted logarithm, $\int_0^1x(1-x)\ln[x(1-x)]=-\frac{5}{18}$, so it
is computed and not chosen. The two-loop and the hadronic pieces are outside the category, and the article names them
as outside.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Sigma(k^{2})$ | the scalar vacuum polarisation |
| $F_1,F_2$ | the vertex form factors |
| $\mathcal G_{\imath\jmath}=-i\,c_{\imath}c_{\jmath}$ | the bivector of a pair of directions |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | the informational and material sectors; Hermitian and anti-Hermitian insertions |
| $i\vec e_m$, $i\vec e_{\imath}(\cdot)\vec e_z$ | the rotation (single-element) and boost (two-sided) bivector actions |
| $\Sigma(p)$ | the fermion self-energy |
| $2\pi\alpha_u$ | the rationalized fine-structure constant, $2\pi e^{2}$ |
| $m$ | the loop fermion's mass |
| $V_{\mathrm{Uehling}}$ | the corrected Coulomb potential |
| $\mu_{\mathrm{IR}}$ | the infrared regulator |
| $Z_1,Z_2,Z_3$ | vertex, fermion and photon field renormalisations |
| $\gamma_m$ | the mass's anomalous dimension |

## Further Reading

- [The Vacuum Polarisation for One Abelian Charge](the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running.html). The bubble in full.
- [What the One-Loop Coefficient Is For](what-the-one-loop-coefficient-is-for-in-electrodynamics.html). The polarisation's atomic effect, in the three-term bookkeeping that keeps the Uehling term's sign and size straight.
- §*The Sectors of the Three Structures: Why the Charge's Correction Is Absorbed and the Moment's Is Not*, above. The triangle's finite part, and which sector carries it.
- [The Running of the Charge](the-running-of-the-charge-the-thresholds-and-the-piecewise-coupling.html). The integrated beta function.
- [The Regulator and the Subtraction](the-regulator-and-the-subtraction-of-electrodynamics-z-three-the-ward-identity-and-the-beta-function.html). What the loop is subtracted against.
- [The One-Loop Coefficient: One Formula, Four Inputs](the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html). The general coefficient.
- [The Fermion Loop](the-fermion-loop-a-dirac-trace-one-parameter-integral-and-the-four-thirds.html). The trace and the four-thirds.
- [The Scalar Loop and Its Seagull](the-scalar-loop-and-its-seagull-one-sixth-and-the-factor-of-four.html). The scalar's quarter.