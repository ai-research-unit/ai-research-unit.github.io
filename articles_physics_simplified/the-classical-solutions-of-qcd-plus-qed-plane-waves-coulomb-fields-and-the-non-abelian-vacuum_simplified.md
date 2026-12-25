# __The Classical Solutions of QCD+QED: Plane Waves, Coulomb Fields and the Non-Abelian Vacuum (simplified)__

----> <a href="../articles_physics/the-classical-solutions-of-qcd-plus-qed-plane-waves-coulomb-fields-and-the-non-abelian-vacuum.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The classical solutions are plane waves for photon and gluon, Coulomb fields for electric charge, a perturbative colour-Coulomb potential, and a winding-numbered non-abelian vacuum that the photon does not have.

## The Load-Bearing Ideas

### 1. Plane waves
Photon: $\Box A_{\imath}=0$ in Lorenz gauge, with $A_{\imath}=\epsilon_{\imath} e^{-i\omega t+i\mathbf k\cdot\mathbf x}$ and $\omega=|\mathbf k|$, two transverse polarisations. Gluon: eight copies of the same linearised solution, giving sixteen states. Maxwell solutions superpose; Yang–Mills solutions do not because of the nonlinear term $g_sf_{abc}G_{b}G_{c}$.

### 2. Coulomb fields
For a static point charge $Q_{\mathrm{tot}}$,
$$
A_0(r)=\frac{eQ_{\mathrm{tot}}}{r},\qquad
\mathbf E=\frac{eQ_{\mathrm{tot}}}{r^2}\hat{\mathbf r}.
$$
In the colour sector the linearised one-gluon exchange gives
$$
V_{q\bar q}(r)=-\frac{C_F\alpha_s}{r},\qquad C_F=\frac43,
$$
valid at short distance only; at long distance confinement replaces it.

### 3. Pure gauge and the non-abelian vacuum
$G_{a,\imath}=\frac{i}{g_s}U^{-1}\partial_{\imath} U$ has zero curvature. For the abelian factor all such configurations connect to $A_{\imath}=0$ on $\mathbb R^4$ (trivial bundle, no theta angle). For $\mathrm{SU}(3)$ the map $U$ carries an integer winding number
$$
n[U]=\frac{1}{24\pi^2}\int d^3x\,\varepsilon_{ijk}\mathrm{tr}\big[(U^{-1}\partial_iU)(U^{-1}\partial_jU)(U^{-1}\partial_kU)\big]\in\mathbb Z.
$$
The classical vacuum is a set of copies $|n\rangle$; an instanton tunnels $|n\rangle\to|n+1\rangle$; the theta vacuum is
$$
|\theta_{\mathrm{QCD}}\rangle=\sum_n e^{in\theta_{\mathrm{QCD}}}|n\rangle.
$$

### 4. What is absent
No magnetic monopole source in Maxwell. No 't Hooft–Polyakov monopole because there is no adjoint scalar. No scalar lump or Q-ball. No photon instanton, no weak or neutrino solution. Gribov copies are a non-perturbative colour-sector issue, absent abelianly.


### 6. Additional review points
- Free photons and gluons both have two transverse polarisations per colour component.
- The photon equation is linear, so plane waves superpose; the gluon equation is nonlinear, so generic plane-wave superpositions fail.
- The abelian Coulomb solution is $A_0=eQ/r$; the colour analogue is modified by self-interaction and confinement.
- The colour vacuum includes topological theta sectors; the abelian vacuum has no theta parameter.
- A single special gluon plane wave can behave abelian-like only when its colour and polarisation commute.

### Why this article is longer than a bare definition

The full article contrasts the linear wave equation of the photon with the nonlinear Yang–Mills equation, writes the Coulomb solution, and explains why the colour vacuum has topological sectors and a non-perturbative long-distance regime.


### 7. Key checks and limits

**Derivation snapshot.** In the free limit the photon satisfies $\partial^2A_{\jmath}-\partial_{\jmath}\partial_{\imath} A_{\imath}=0$, which in Lorenz gauge reduces to $\partial^2A_{\jmath}=0$ with two transverse polarisations. The gluon in the free limit satisfies the same wave equation for each colour component, but the non-abelian self-coupling makes the full equation nonlinear: a sum of plane waves is not a solution because the quadratic and cubic terms generate new harmonics.

**Counting check.** The free photon has two transverse plane-wave polarisations; each of the eight gluon colour components also has two in the free limit, but the interacting gluon equation is nonlinear and does not superpose plane waves.

**Limit check.** Set $g_s=0$: the gluon equation linearises into eight abelian copies and plane waves superpose. Set $e=0$: the Coulomb field disappears and only the colour non-abelian solutions remain.


**Place in the category.** The solutions are classified after The Solutions of QCD+QED and before The Applications of QCD+QED. The non-relativistic Coulomb corner is in The Non-Relativistic Corner. The parent limits are obtained by setting the other coupling to zero, and the boundary statements above identify which fields and parameters are deleted.

## Five-Sentence Summary
The photon and gluon have free plane-wave solutions with $\omega=|\mathbf k|$ and two transverse polarisations each, but only Maxwell is linear so only photon waves superpose freely. Electric charges produce the Coulomb field $A_0=eQ/r$, and quarks in a colour singlet have the perturbative potential $-C_F\alpha_s/r$. Pure-gauge colour configurations carry an integer winding number and give a set of classical vacua $|n\rangle$, whereas the abelian pure gauges are all trivial on $\mathbb R^4$. Instantons tunnel between winding sectors and the theta vacuum superposes them. No monopole or scalar soliton exists because there is no scalar field.

## The One-Sentence Version
QCD+QED classically has plane waves, $1/r$ Coulomb fields, a perturbative colour-Coulomb potential, and a winding-numbered colour vacuum leading to the theta superposition, with no photon instanton and no scalar soliton.

## What This Simplification Omits
The explicit pure-gauge transformation, the details of Gribov copies, the colour-factor dependence of the quark–quark potential, and the full solution table are compressed. The full article gives the solution table and the consistency checks.
