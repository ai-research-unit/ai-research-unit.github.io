# __The Current Algebra of Electrodynamics: The Vector, the Axial, and the Charge in the Polar Chart__

----> <a href="../articles_physics_simplified/the-current-algebra-of-electrodynamics-the-vector-the-axial-and-the-charge-in-the-polar-chart_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** The canonical brackets are supposed to fix a field theory once and for all: equal times, a delta
function, and the conjugate pair. Why, then, does electrodynamics need a second algebra — the algebra of currents — and
why does its most quoted relation carry a term that no canonical bracket produces? The question is sharpest in the
abelian case, where there are no structure constants to blame. With one circle and free fields, what is left for an
algebra to say?

**The claim.** The abelian charges commute, so the algebra is trivial at the charge level. The current-level algebra
is not: the equal-time commutator of the charge density with the current carries a Schwinger term, a c-number that
fixes the algebra's representation. The axial current closes on the same algebra with an anomalous divergence, and the
polar chart writes the charge density as the density's amplitude squared.

**The answer.**

$$
\boxed{\;
[Q,Q']=0,
\qquad
[j_0(\vec x),j_k(\vec y)]=i\partial_k\delta^{3}(\vec x-\vec y)
+\text{the Schwinger term},
\qquad
\rho_Q=e\,\tilde{Ξ}^{\natural}\tilde{Ξ}
\;}
$$

**What it does not do.** It does not construct the non-abelian algebra, and it does not break the symmetry
spontaneously. It states the abelian algebra and its representation. It does not compute the Schwinger term's
coefficient from first principles; the coefficient is the vacuum polarisation's, and the one-loop slot carries it.

**Standing.** The conventions are those of *Algebra and Element Conventions* and *Frame and Metric Conventions*: the
metric is $\delta_{\imath\jmath}$ with four $+1$, the weight is $\varepsilon=(1,-1,-1,-1)$, the measure is
$\mathrm d^4r_\Phi$, the charge is $e$ with $e^{2}=\alpha_u=1/861.023$ (unrationalized: Coulomb potential $e/r$, force $e_1e_2/r^{2}$), and the constant of action is $1$, so the angle
$\theta=2\pi S$ is the phase and one quantum of action is one unit of the count.

## The Two Levels

**Why a separate algebra exists.** The canonical brackets are brackets of fields. A current is a bilinear in the
fields, so its bracket is not the field's bracket: the map from fields to currents is quadratic, and a quadratic map
turns a commutator into a sum of anticommutators. The current algebra is therefore a different object, and in the
abelian case it is the *only* place where the quadratic structure is visible. At the charge level the quadratic
structure integrates away; at the density level it leaves a contact term.

| level | the object | its bracket | what fixes the bracket |
|---|---|---|---|
| charge | $Q=\int\mathrm d^{3}x\,j_0(\vec x)$ | $[Q,Q']=0$ | the group is abelian, and the contact term is a total divergence |
| density | $j_0(\vec x)=e\,n(\vec x)$ | $[j_0(\vec x),j_0(\vec y)]=0$ for $(\vec x-\vec y)^{2}>0$ | locality, and the bilinear is neutral |
| vector current | $j_k(\vec x)=e\,n v_k$ | $[j_0,j_k]=i\partial_k\delta^{3}+S_k\delta^{3}$ | canonical normalisation, and $S_k$ is the Schwinger term |
| axial current | $j^{5}_k(\vec x)$ | the same form, with $S^{5}_k$ | the triangle, which fixes $S^{5}_k$ and cannot remove it |

**The charges commute, and the proof is an integration.** Write the two charges as integrals and commute them:

$$
[Q,Q']=\int\mathrm d^{3}x\int\mathrm d^{3}y\,\bigl[j_0(\vec x),j'_0(\vec y)\bigr].
$$

The integrand is a distribution supported on the light cone. At equal time two distinct points are spacelike
separated, so the integrand vanishes for $\vec x\neq\vec y$, and the double integral collapses to a contact term at
$\vec x=\vec y$. For the abelian current the contact term is a total spatial divergence, $\partial_k(\cdots)\delta^{3}$,
whose integral is a surface term at infinity and vanishes for fields that fall off. So $[Q,Q']=0$ follows from
locality and conservation, not from an assumption about the group beyond its being abelian.

**What superselection means, exactly.** The vanishing is the statement that a state's charge is a label. Take a local
operator $\mathcal O$ and suppose it shifts the charge by $q_\mathcal O$, so that $[Q,\mathcal O]=q_\mathcal O\mathcal O$.
Then for two charge eigenstates,

$$
\langle v_{q'},[Q,\mathcal O]v_q\rangle=(q'-q)\,\langle v_{q'},\mathcal O v_q\rangle
=q_\mathcal O\,\langle v_{q'},\mathcal O v_q\rangle ,
$$

so $\langle v_{q'},\mathcal O v_q\rangle$ vanishes unless $q'=q+q_\mathcal O$. A local operator built from fields carries a
fixed charge, and the Hilbert space decomposes into sectors that no local operator connects. The decomposition is the
charge's conservation in its strongest form: not a conserved matrix element, but a block-diagonal Hamiltonian.

**The charge's expression.** Read the density slot as an operator:

$$
Q=2\pi e\sum_f Q_f\int\mathrm d^{3}x\,\tilde{Ξ}_f^{\dagger}\tilde{Ξ}_f ,
$$

the number operator weighted by the charges. The factor $2\pi$ is the one-quantum conversion: the phase
$\theta=2\pi S$ is a pure number, its conjugate is the number, and one quantum of action is one unit of the count. The
eigenvalues are therefore integer multiples of $e Q_f$, and the charge is quantised because the number is.

**A worked density.** For copper the conduction-electron density is $n=5.65\times10^{-75}$, so the charge
density is $\rho_Q=en=3.41\times10^{-2}\times5.65\times10^{-75}=1.93\times10^{-76}$. The number
density is the amplitude squared, $\tilde{Ξ}^{\natural}\tilde{Ξ}=n$, and the charge density is that number times the one charge
$e$. Nothing in the multiplication knows about the phase, which is why the density and the current are independent
data at this level.

## The Vector Current

The equal-time commutator of the charge density with the current is

$$
[j_0(\vec x),j_k(\vec y)]=i\partial_k\delta^{3}(\vec x-\vec y)
+\text{a c-number term}.
$$

**The first term.** It is the classical part: the charge density generates the current's divergence, and its support is
the contact point $\vec x=\vec y$. The derivative is forced, because the commutator of a density with a current carries
one more index than a delta. The coefficient is the canonical normalisation — one in the article's units, not a
dynamical number.

**The Schwinger term.** The c-number term is the Schwinger term, and it is the one-loop effect in the commutator. It is
not a consequence of the classical algebra, and it is the reason the current algebra's representation is not the naive
one. A c-number in a commutator is a central extension: it shifts no operator, changes no equation of motion, and yet
changes the representation, because a central charge is what fixes the two-point function's short-distance behaviour.
The term is the same object as the vacuum polarisation's divergent part, read in the equal-time language: the loop that
screens a test charge is the loop that produces the contact term.

**The abelian simplification.** There are no structure constants, so the term is a central extension of an abelian
algebra and its coefficient is the only non-trivial data. Whether it vanishes is a dynamical question, and the vector
case answers it below.

**The regulated value, and why it is zero.** Integrate the commutator over $\vec x$. The derivative term integrates to a
surface and vanishes, so

$$
[Q,j_k(\vec y)]=\int\mathrm d^{3}x\,[j_0(\vec x),j_k(\vec y)]=S_k(\vec y),
$$

and the c-number *is* the charge's commutator with the current. But the current is neutral and gauge invariant: $Q$
generates the constant phase shift $\varsigma\mapsto\varsigma+e\chi$, and $j_k$ is built from
$\partial_k\varsigma-e A_k$, which that shift does not move. Hence $[Q,j_k]=0$ and $S_k=0$. The formal contact
term is removable by a gauge-invariant regulator, and the regulated abelian vector algebra has no central charge.

**What survives.** The derivative term survives: the density and the current do not commute at coincident points, even
though their integrated charges do. That is the precise sense in which the algebra is trivial at the charge level and
non-trivial at the current level.

**Where a non-zero coefficient lives.** Three settings make the c-number non-zero, and the table separates them.

| setting | the c-number $S_k$ | status |
|---|---|---|
| $3+1$ vector, regulated | $0$ | a removable contact term; $[Q,j_k]=0$ |
| $3+1$ axial | $\propto e^{2}\epsilon_{0kji}\partial_jA_i$ | fixed by the triangle; the regulator cannot remove it |
| $1+1$ vector (Schwinger model) | $e^{2}/\pi$ | a genuine central charge, $c=1$; the photon acquires the mass $e/\sqrt{\pi}$ |

The $1+1$ entry is the cleanest illustration: there the central charge is one, the bosonised radius is $1/\sqrt{\pi}$,
and the would-be massless photon is the massive boson. The $3+1$ axial entry is the anomaly's equal-time face, and its
coefficient is the same $\alpha_u/2$ that the divergence carries. The vector entry is the abelian case's
simplification, stated as a number and not as a hope.

## The Axial Current

The axial current obeys the same equal-time algebra, with the same Schwinger term, and its divergence is the anomaly:

$$
\partial_{\imath} j^{5}_{\imath}=\frac{\alpha_u}{2}F\tilde F+2m\left(\bar{\tilde{Ξ}}\,\tilde{Ξ}\,\vec e_z\right) .
$$

**The divergence's coefficient, in numbers.** With $e^{2}=\alpha_u$ the anomaly coefficient is

$$
\frac{e^{2}}{2}=\frac{\alpha_u}{2}
=\frac{1}{861.023\times2}=5.81\times10^{-4}.
$$

It is loop-suppressed and dimensionless, and it is the model's one anomaly: one species, nothing sums against it.

**The mass term, in numbers.** The coefficient $2m$ is a frequency. For the electron,
$2m_e=2\times1.670\times10^{-23}=3.34\times10^{-23}$,
which is $2m$ with the constant of action at one. The mass term is what breaks the axial symmetry explicitly; the anomaly is
what breaks it after the mass is taken to zero.

**The algebra's role.** The axial charge's commutator with the pseudoscalar density is the chiral rotation's. Writing
$P=\bar{\tilde{Ξ}}\,\tilde{Ξ}\,\vec e_z$ and rotating $\tilde{Ξ}\mapsto\tilde{Ξ}\,e^{2\pi\alpha_u\vec e_z}$, the bilinear moves by
$\delta P=2i2\pi\alpha_u\,\bar{\tilde{Ξ}}\tilde{Ξ}$, so $[Q_5,P]=2i\,\bar{\tilde{Ξ}}\tilde{Ξ}$ at equal times. The algebra therefore ties the
pseudoscalar to the scalar condensate, and the anomaly makes the axial charge non-conserved. The
Goldberger–Treiman relation is the algebra's textbook consequence: $g_Am_N=f_\pi g_{\pi NN}$, and the numbers
$1.27\times3.068\times10^{-20}=3.895\times10^{-20}$ against $3.010\times10^{-21}\times4.313\times10^{-22}=1.298\times10^{-42}$ agree to about two per cent. The
relation is quoted as the algebra's illustration and not as the model's content: the model has one species and no pion.

**The vector-axial commutator.** $[Q,j^{5}_{\imath}]=0$ in the abelian case at equal time, because the vector charge
commutes with the axial current's density. The vanishing is the statement that the vector symmetry does not rotate the
axial one, and it is the abelian case's simplification again: the two currents are separate bilinears, and the vector
charge sees only the vector combination.

**What the anomaly does to the algebra.** The axial charge is not conserved, so its commutator with the Hamiltonian is
the integrated anomaly, a c-number. The algebra still closes, and the closure is the statement that the anomaly shifts
the divergence by a fixed multiple of $F\tilde F$ and changes no commutator among the currents.

**The axial current has its own momentum-space Gordon decomposition, and it is the vector one with the two slots exchanged.** This is the one place where the vector and axial currents differ *structurally* rather than by a coefficient, and the difference is a single minus sign.

Write $p$ and $p_2$ for the incoming and outgoing momenta, so that the average $(p+p_2)_{\imath}/2$ and the transfer $(p_2-p)_{\imath}$ are the two independent momenta available. The vector identity reads

$$
\bar w_2\,e_{\imath}\,w\,\vec e_{\mathrm{spt}(\imath)}
=\frac{(p+p_2)_{\imath}}{2m}\,\bar w_2\,w
+\frac{i}{m}\sum_{\jmath}\varepsilon_{\jmath}\,(p_2-p)_{\jmath}\,\bar w_2\,\Sigma_{\imath\jmath}w,
$$

with the **average momentum in the convection slot** and the **transfer in the spin slot** — the textbook Gordon form, and the statement that the convection term is what the two momenta agree about while the spin term is what they disagree about. The axial companion is the same product with the chirality basis operator attached, $\tilde Q\mapsto-i\tilde Q\vec e_z$, and it reads

$$
\bar w_2\,e_{\imath}\,w\,\vec e_z\vec e_{\mathrm{spt}(\imath)}
=\frac{(p_2-p)_{\imath}}{2m}\,\bar w_2\bigl(-i\,w\,\vec e_z\bigr)
+\frac{i}{m}\sum_{\jmath}\varepsilon_{\jmath}\,(p_2+p)_{\jmath}\,\bar w_2\bigl(-i\,\Sigma_{\imath\jmath}w\,\vec e_z\bigr),
$$

where the roles have **swapped**: the transfer now sits in the convection slot and the average in the spin slot.

**Why the swap, and why it is not an extra fact.** The axial vertex is a *real* action: the two imaginary units multiply to $+1$, $(ie_{\imath})\cdot(-i)=e_{\imath}$, so unlike the vector vertex it carries no $i$ at all. The chirality basis operator then acts by exchanging the value, and **exchanging the value reverses the sign of the weight part of a product and leaves the bivector part alone** — because the two units $\vec e_x,\vec e_y$ exchange the value while their products are $\pm e_t,\pm\vec e_z$ and keep it. The convection term is the weight part and the spin term is the bivector part; so the operator puts a minus on one and not the other, and exchanging the two momenta is what that asymmetry looks like in the identity. **The slot exchange is the axial vertex's reality read as a sign.**

That is worth stating in an article about current algebra because it is a statement about the currents' *structure*, not about their coupling: the vector and axial currents differ in the Gordon split by which momentum multiplies which slot, and the difference is fixed by the algebra's weight/bivector grading rather than by a choice.

## The Polar Chart

$$
\rho_Q=e\,\tilde{Ξ}^{\natural}\tilde{Ξ}=e\,n,
\qquad
\vec j_Q=e\,n\,\vec v,
\qquad
\vec v=\frac{\nabla\varsigma-e\vec A}{m}.
$$

**The density as an amplitude.** Write the field as $\tilde{Ξ}=\sqrt{n}\,U$ with $U$ a unit element of the group: in the
abelian case $U=e^{2\pi i\varsigma}$, and in the corpus's algebra $U$ carries the phase, the boost and the rotor. The
charge density is the amplitude squared: the charge is the number, and the number is the amplitude's modulus squared.

**The current as a flow.** The current is the density times the velocity, and the velocity is the gauge-invariant phase
gradient: the fluid slot's identity, read as an operator identity. It is exact for the scalar and is the central-class
identity for the Dirac field, where the velocity is the boost's direction.

**Base-valued versus internal.** The velocity in the display is a vector of the base: one tangent vector at each point,
differentiable along itself. The object $U^{\natural}\partial_{\imath} U$ is not: it is an algebra element at each point,
one per base direction, and it is a connection rather than a velocity. In the abelian case the two coincide up to the
factor $2\pi i$, because a $U(1)$ connection is a pure gradient and a pure gradient is a one-form; that coincidence is
why the abelian fluid has a velocity and the non-abelian matrix fluid has only a balance. The polar chart is the case in
which the internal object collapses to a base vector, and the collapse is the abelian simplification in its fluid form.

**Gauge invariance, in one line.** Under $\varsigma\mapsto\varsigma+e\chi$ and
$A_{\imath}\mapsto A_{\imath}+\partial_{\imath}\chi$, the combination moves by $e\partial_{\imath}\chi-e\partial_{\imath}\chi=0$. The
velocity is therefore gauge invariant, and the phase is not; the phase's only gauge-invariant content is its gradient
modulo the connection. A closed loop in space encloses a phase winding of $2\pi$ per flux quantum $1/e$; for the
electron that quantum is $1/e=29.3$.

**The canonical bracket.** The phase and the number are conjugate, $[\varsigma(\vec x),n(\vec y)]=\frac{i}{2\pi}\delta^{3} (\vec x-\vec y)$,
and the bracket is the chart's definition of the density as the momentum of the phase. Integrating it
against the charge gives

$$
[Q,\varsigma(\vec y)]=2\pi e\int\mathrm d^{3}x\,[n(\vec x),\varsigma(\vec y)]
=-ie ,
$$

so the charge shifts the phase by $e$: $e^{iQ2\pi\alpha_u}\varsigma e^{-iQ2\pi\alpha_u}=\varsigma+e2\pi\alpha_u$. That is the
canonical statement in its integrated form, and it is exact.

**The chart's check.** The density's commutator with the current follows from the same bracket:
$[n(\vec x),j_k(\vec y)]=n(\vec y)\,\partial_{y,k}[n(\vec x),\varsigma(\vec y)]/m$, a total derivative of a delta, so it
integrates to zero. The local contact term is present and its integral — the charge's commutator with the current —
vanishes, which is the abelian algebra's content reproduced by the chart.

**A worked flow.** With $n=5.65\times10^{-75}$ and a drift speed $v=3.34\times10^{-12}$, the current
is $j=e nv=en v=3.41\times10^{-2}\times5.65\times10^{-75}\times3.34\times10^{-12}=2.60\times10^{-122}$. The
same numbers give the London scale: with the phase frozen, $\vec j=-(e^{2}n/m)\vec A$, so
$\nabla^{2}\vec B=(e^{2}n/m)\vec B$ and the penetration depth is $\lambda=1/\omega_p=4.44\times10^{26}$
at this density.

## Zitterbewegung, and the Two Frequencies

**The claim.** The trembling motion is the interference of the positive- and negative-frequency branches, its frequency is twice the rest-energy phase's rate, and the algebra's sector split does **not** explain it.

**The standard picture.** The velocity operator has eigenvalues $\pm1$, so a Dirac particle has no sharp velocity; a wave packet built from both branches has a mean position carrying a rapid oscillation. For a particle at rest the trembling frequency is $2\nu_m=2m=3.34\times10^{-23}$ for the electron, and the amplitude is $\lambda_m/4\pi=1/(4\pi m)=4.77\times10^{21}$.

**Why the frequency doubles.** With $\theta_{\mathrm{rst}}=r'_t\,2\pi\nu_m$ the free-evolution phase is $\exp(-i\theta_{\mathrm{rst}})=\cos\theta_{\mathrm{rst}}\,e_t-\sin\theta_{\mathrm{rst}}\,(ie_t)$. The trembling phase is the **square** of that phase, since it is an interference of a branch with its conjugate, so its frequency is twice the sector-rotation frequency. The relation is one of scale and phase, not of identity: the mass sets both rates.

**What the Gordon split says about it.** The spin term of the Gordon decomposition — the divergence of $\bar{\tilde{Ξ}}S_{\imath\jmath}\tilde{Ξ}$ — is the current the trembling contributes; the convection term is the mean motion. The split of the current into mean and spin parts and the split of the position into mean and trembling part are the same separation read at two levels, which is why the spin term is the place the trembling is visible in an observable.

**What does not survive.** The tempting identification $\pm$-energy parts $=$ the two sectors $\mathbb{B}_{\Phi}/\mathbb{B}_{\Psi}$ is **false**. The energy sign is fixed by a map that multiplies on the right; the sector is fixed by a conjugation of the value. The two decompositions cut the same space along different planes, and the interference is between energy branches, which are not the sectors. So the split does no work beyond relabelling the Hermitian decomposition *here*, and this is a place where the framework's structure is present without being explanatory.

**What survives.** A relation of scale and phase: the mass term and the two sectors are simultaneously visible, the trembling frequency is twice the sector rotation, and the amplitude is the Compton wavelength over $4\pi$. That is a legitimate point of contact between the Dirac solutions and the sector decomposition, and it is not an identity.

## What It Does Not Do

It does not give the non-abelian algebra, where the structure constants make the charges non-commuting and the
Schwinger term is joined by the triangle's. The abelian algebra is the case in which the only obstruction is the
contact term, and the non-abelian case is where the algebra itself becomes dynamical.

It does not break the symmetry spontaneously. The axial charge's non-conservation is the anomaly's, not a Goldstone's,
and the pion is the anomaly's pseudoscalar, not a Goldstone boson of a broken exact symmetry. A Goldstone boson requires
a symmetry that is exact at the level of the measure and broken by the vacuum; the axial symmetry here is broken by the
measure, and no vacuum choice restores it.

It does not compute the Schwinger term's coefficient. The coefficient is the vacuum polarisation's, and the one-loop
slot carries it; this article states the algebra's form and the abelian case's regulated value, and leaves the
non-abelian coefficient to the loop articles.

## Checks

1. The charges. $[Q,Q']=0$; the double integral collapses to a contact term and the contact term is a total divergence.
2. The superselection. $\langle v_{q'},\mathcal O v_q\rangle\propto\delta_{q',q+q_\mathcal O}$: a local operator carries a fixed charge.
3. The eigenvalues. $Q=2\pi e\sum_fQ_fN_f$; integer multiples of $e Q_f$.
4. The charge density. Copper: $n=5.65\times10^{-75}$, $\rho_Q=1.93\times10^{-76}$.
5. The commutator's support. $[j_0,j_k]=i\partial_k\delta^{3}+S_k\delta^{3}$; both terms at $\vec x=\vec y$.
6. The current at the drift speed $3.34\times10^{-12}$. $j=2.60\times10^{-122}$.
7. The vector Schwinger term. Zero after regulation; $[Q,j_k]=0$ because the current is neutral.
8. The $1+1$ coefficient. $e^{2}/\pi$; central charge $c=1$; photon mass $e/\sqrt{\pi}$.
9. The axial coefficient. $e^{2}/2=\alpha_u/2=5.81\times10^{-4}$.
10. The mass term. The coefficient is
    $3.34\times10^{-23}$ for the electron, twice its mass.
11. The vector-axial bracket. $[Q,j^{5}_{\imath}]=0$ at equal time.
12. The polar density. $\rho_Q=e n$ with $n=\tilde{Ξ}^{\natural}\tilde{Ξ}$.
13. The phase bracket. $[\varsigma,n]=\frac{i}{2\pi}\delta^{3}$; $[Q,\varsigma]=-ie$.
14. The London depth. $\lambda=1/\omega_p=4.44\times10^{26}$ at $n=5.65\times10^{-75}$.

## Summary

The abelian charges commute, so the charge algebra is trivial and the charges are superselected. The current algebra is
not trivial: the equal-time commutator carries the Schwinger term, a c-number central extension whose coefficient is
the vacuum polarisation's. In the regulated abelian vector case the coefficient vanishes, because the current is
neutral and the charge's commutator with it is zero; the derivative term survives, and it is the local statement that
the density and the current do not commute at coincident points.

The axial current closes on the same algebra with an anomalous divergence, and the polar chart writes the charge density
as $e n$ and the current as $e n\vec v$. The chart's commutators reproduce the algebra, which is the
consistency check. The anomaly's coefficient is $\alpha_u/2$, the mass term's is $2m$, and the $1+1$ central charge
is one.

## Summary of Notation

| symbol | meaning |
|---|---|
| $Q$ | the vector charge |
| $j_0,j_k$ | the charge density and current |
| $j^{5}_{\imath}$ | the axial current |
| $S_k$ | the Schwinger term, the c-number in the equal-time commutator |
| $n$ | $\tilde{Ξ}^{\natural}\tilde{Ξ}$, the number density |
| $\varsigma$ | the phase, the velocity's potential |
| $e$ | the charge, with $e^{2}=\alpha_u=1/861.023$ (unrationalized: Coulomb potential $e/r$, force $e_1e_2/r^{2}$) |

## Further Reading

- [Current Algebra](the-current-algebra.html). The general construction.
- [The Gordon Decomposition of the Dirac Current](the-current-algebra-of-electrodynamics-the-vector-the-axial-and-the-charge-in-the-polar-chart.html). The algebra's currents in the corpus's form.
- [The Vector Ward Identity](the-vector-ward-identity-and-why-the-charge-is-not-renormalised.html). The identity the algebra encodes.
- [The Gauge Identity and the Axioms](the-gauge-identity-the-anomaly-and-the-axioms-of-electrodynamics.html). The anomaly beside the algebra.
- [The Electrodynamic Fluid](the-electrodynamic-fluid-three-charts-and-the-multi-fluid-rule.html). The polar chart in full.
- [The Axial Anomaly with One Species](anomalies-and-anomaly-cancellation.html). The divergence's coefficient.
- [Goldstone's Theorem](goldstones-theorem-in-biquaternionic-form.html). The axial algebra's consequence.
- [The QED Piece](the-qed-piece-one-charge-matrix-and-the-charge-table-it-fixes.html). Where the charges come from.
