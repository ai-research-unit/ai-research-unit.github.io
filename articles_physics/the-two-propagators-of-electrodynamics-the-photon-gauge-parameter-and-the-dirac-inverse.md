# __The Two Propagators of Electrodynamics: The Photon, the Gauge Parameter, and the Dirac Inverse__

----> <a href="../articles_physics_simplified/the-two-propagators-of-electrodynamics-the-photon-gauge-parameter-and-the-dirac-inverse_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**What this article is.** The two internal lines of the category in full: the photon's, with its gauge parameter, and
the fermion's, as the inverse of the free Dirac operator.

**The claim.** A propagator is the inverse of the quadratic operator. The photon's operator has a zero mode — the
gauge direction — so it is not invertible until a gauge is fixed, and the gauge parameter $\xi$ labels the family of
inverses. The Dirac operator is invertible, and its inverse is the matrix $S(p)$. The scalar adds a third, and all
three are the only internal lines.

**The answer.**

$$
\boxed{\;
D_{\imath\jmath}(k)=\frac{-i}{k^{2}+i\epsilon}\left(\delta_{\imath\jmath}-(1-\xi)\frac{k_{\imath} k_{\jmath}}{k^{2}}\right),
\qquad
S(p)=\frac{i}{i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m+i\epsilon},
\qquad
\Delta(k)=\frac{i}{k^{2}-m_0^{2}+i\epsilon}
\;}
$$

**What it does not do.** It does not dress the propagators. The self-energy and the vacuum polarisation are the
one-loop slot's, and the dressed propagator is a resummation the category states but does not perform.

**Standing.** The metric is $\delta_{\imath\jmath}$ with four $+1$, the weight is $\varepsilon=(1,-1,-1,-1)$, the
charge is $e$ with $e^{2}=\alpha_u=1/861.023$ (unrationalized: Coulomb potential $e/r$, force $e_1e_2/r^{2}$); the rationalized amplitude coupling is $\hat e=2\sqrt{2}\,\pi e$, and $h$ enters only through $\theta=2\pi S$. The inverse
momentum $k$ is the Fourier variable conjugate to $\mathrm d^4r_\Phi$, so a derivative brings down $-ik_{\imath}$ and the
propagator's poles are the mass shell's.

## The Inverse of a Quadratic Operator

**The equation.** A propagator is the kernel that inverts the free quadratic operator. In position space

$$
K_x\,D(x-y)=-i\,\delta^{4}(x-y),
$$

and the Fourier transform turns the convolution into the algebraic statement $K(k)D(k)=-i$. The $-i$ is not part of
the operator: the algebraic inverse of $K(k)$ is $1/K(k)$, and the Feynman rule multiplies it by $-i$ so that a
diagram's value is a product of $-i$'s, one per line.

**The $i\epsilon$ is a boundary condition.** The operator's poles are real, so $1/K(k)$ is ambiguous at them, and the
prescription is the choice of contour. Shifting $p_0\mapsto p_0+i\epsilon$ puts both poles below the axis and gives the
retarded Green's function; shifting the other way gives the advanced one; the Feynman choice moves the two poles in
opposite directions, the positive-energy one below and the negative-energy one above, and is the one whose kernel is
the time-ordered product's expectation value. The Lorentz-invariant way to write it is
$k^{2}\to k^{2}+i\epsilon$: the shift is positive in the timelike region and is the same statement in every frame.

**Why the inverse is the propagator and not a new object.** The Gaussian of
[The Generating Functional](the-generating-functional-of-electrodynamics-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html)
has the inverse operator as the kernel of its source bilinear, so its second source-derivative is that inverse. The
propagator is therefore read off the free action; the three lines below are three quadratic operators and nothing
else.

**The table of the three.**

| line | the operator $K(k)$ | the algebraic inverse | the pole |
|---|---|---|---|
| photon | $k^{2}\delta_{\imath\jmath}-(1-\tfrac{1}{\xi})k_{\imath} k_{\jmath}$ | $\frac{1}{k^{2}}P_{\mathrm T,\imath\jmath}+\frac{\xi}{k^{2}}P_{\mathrm L,\imath\jmath}$ | $k^{2}=0$ |
| fermion | $i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m$ | $\frac{i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m}{p^{2}-m^{2}}$ | $p^{2}=m^{2}$ |
| scalar | $k^{2}-m_0^{2}$ | $\frac{1}{k^{2}-m_0^{2}}$ | $k^{2}=m_0^{2}$ |

## The Photon Propagator

The quadratic Maxwell operator is

$$
\bigl(D^{-1}\bigr)_{\imath\jmath}(k)=\bigl(k^{2}\delta_{\imath\jmath}-k_{\imath} k_{\jmath}\bigr),
$$

and it has a zero mode: $k_{\imath}$ is annihilated by it, which is the gauge direction. An operator with a zero mode has
no inverse, and the gauge fixing is what removes the zero mode.

**The projectors.** Split the unit metric into the two subspaces the momentum defines,

$$
P_{\mathrm T,\imath\jmath}=\delta_{\imath\jmath}-\frac{k_{\imath} k_{\jmath}}{k^{2}},
\qquad
P_{\mathrm L,\imath\jmath}=\frac{k_{\imath} k_{\jmath}}{k^{2}},
$$

with $P_{\mathrm T}+P_{\mathrm L}=\delta$, $(P_{\mathrm T})^{2}=P_{\mathrm T}$, $(P_{\mathrm L})^{2}=P_{\mathrm L}$ and
$P_{\mathrm T}P_{\mathrm L}=0$. The Maxwell operator is $k^{2}P_{\mathrm T}$: its eigenvalues are $k^{2}$ on the three
transverse directions and $0$ on the longitudinal one, and the zero eigenvalue is the gauge direction of the previous
paragraph, made a projector.

**The gauge-fixing term.** Adding $-\frac{1}{2\xi}(\partial_{\imath} A_{\imath})^{2}$ changes the operator to
$k^{2}\delta_{\imath\jmath}-(1-\frac{1}{\xi})k_{\imath} k_{\jmath}=k^{2}P_{\mathrm T}+\frac{k^{2}}{\xi}P_{\mathrm L}$, which is
invertible for $\xi\neq0$. The eigenvalues are $k^{2}$ three times and $k^{2}/\xi$ once, so the determinant is
$(k^{2})^{4}/\xi$ per mode: the fixing lifts the zero eigenvalue and nothing else.

**The inverse.** Invert eigenvalue by eigenvalue,

$$
\bigl(D^{-1}\bigr)^{-1}=\frac{1}{k^{2}}P_{\mathrm T}+\frac{\xi}{k^{2}}P_{\mathrm L}
=\frac{1}{k^{2}}\Bigl(\delta_{\imath\jmath}-(1-\xi)\frac{k_{\imath} k_{\jmath}}{k^{2}}\Bigr),
$$

and multiply by $-i$ for the rule. The result is the display of the introduction. The check is one line:

$$
\bigl(k^{2}P_{\mathrm T}+\tfrac{k^{2}}{\xi}P_{\mathrm L}\bigr)
\Bigl(\tfrac{1}{k^{2}}P_{\mathrm T}+\tfrac{\xi}{k^{2}}P_{\mathrm L}\Bigr)
=P_{\mathrm T}+P_{\mathrm L}=\delta .
$$

**The gauge parameter.** $\xi=1$ is Feynman gauge, $\xi=0$ is Landau gauge, and the physical amplitudes are independent
of $\xi$ when the external photons are transverse and the current is conserved.

| gauge | $\xi$ | the propagator | the operator |
|---|---|---|---|
| Feynman | $1$ | $-i\delta_{\imath\jmath}/(k^{2}+i\epsilon)$ | $k^{2}\delta_{\imath\jmath}$, the fixing cancels the longitudinal part |
| Landau | $0$ | $-iP_{\mathrm T,\imath\jmath}/(k^{2}+i\epsilon)$ | the transverse part only; the longitudinal mode is a constraint |
| general | $\xi$ | the display | $k^{2}P_{\mathrm T}+(k^{2}/\xi)P_{\mathrm L}$ |

**Why Feynman gauge is the simplest.** At $\xi=1$ the fixing term's $k_{\imath} k_{\jmath}$ cancels the Maxwell operator's
$-k_{\imath} k_{\jmath}$ exactly, the operator is $k^{2}\delta_{\imath\jmath}$, and the propagator is $-i\delta_{\imath\jmath}/k^{2}$. The
simplicity is the price of propagating a longitudinal and a timelike component that the constraint would have
removed; the compensation is that the Ward identity removes them from every physical amplitude.

**Why Landau gauge is the transverse one.** At $\xi=0$ the fixing is a hard constraint $\partial_{\imath} A_{\imath}=0$, the
longitudinal eigenvalue is infinite, and the propagator is $-iP_{\mathrm T}/k^{2}$. The equation it solves is
$\bigl(k^{2}\delta_{\imath\jmath}-k_{\imath} k_{\jmath}\bigr)D_{\jmath\rho}=-iP_{\mathrm T,\imath\rho}$ and not $-i\delta_{\imath\rho}$: it is
a pseudo-inverse, and the projector on the right is the statement that the longitudinal mode is not propagated.

**The pole and the residue.** The pole is at $k^{2}=0$, and the residue is $-i$ times a projector. In Feynman gauge the
residue is $-i\delta_{\imath\jmath}$; the trace of the residue is $-4i$, and the two physical polarisations are the two
transverse directions. The residue's projector, not its normalisation, is what says the photon has two states.

**The Coulomb-gauge comparison.** $\partial_iA_i=0$ gives a propagator with an instantaneous piece,
$D_{00}=i/\mathbf k^{2}$ and $D_{ij}=-i(\delta_{ij}-k_ik_j/\mathbf k^{2})/k^{2}$ with $D_{0i}=0$. The physical
amplitudes agree with the covariant family's, which is the statement that the gauge is a choice of representative;
the article states the covariant family because it is the one the diagram slot uses.

## Why the Parameter Cancels

**The statement.** $\partial\mathcal{M}/\partial\xi=0$ for every physical amplitude, and the reason is one line of
algebra plus one conservation law.

**The algebra.** A change $\xi\mapsto\xi'$ changes the propagator by

$$
D_{\imath\jmath}(\xi')-D_{\imath\jmath}(\xi)=\frac{i(\xi-\xi')\,k_{\imath} k_{\jmath}}{k^{4}},
$$

a term proportional to $k_{\imath} k_{\jmath}$ and nothing else. So the $\xi$-dependence of any diagram sits entirely in its
longitudinal-photon exchanges, and the question is only whether those contractions vanish.

**The contraction.** Take the one-photon exchange between two currents,

$$
J_{1\imath}\,D_{\imath\jmath}\,J_{2\jmath}
=-\frac{i\,J_1\cdot J_2}{k^{2}}
+\frac{i(1-\xi)(k\cdot J_1)(k\cdot J_2)}{k^{4}},
$$

and use $k\cdot J=0$, which is $\partial_{\imath} J_{\imath}=0$ in momentum space. The second term vanishes and the first does not
depend on $\xi$. The amplitude is $-iJ_1\cdot J_2/k^{2}$ in every gauge, which is the Coulomb form in momentum space.

**Why the hypothesis is not decoration.** Contract the propagator with the momentum itself:

$$
k_{\imath} D_{\imath\jmath}k_{\jmath}=\frac{-i}{k^{2}}\Bigl(k^{2}-(1-\xi)\frac{k^{2}k^{2}}{k^{2}}\Bigr)=-i\xi .
$$

A purely longitudinal source — one with $J_{\imath}\propto k_{\imath}$ — therefore gives an amplitude proportional to $\xi$, and no
Ward identity saves it, because such a source is not conserved. The theorem's hypothesis, conservation, is exactly
what excludes the counterexample.

**The external leg.** The same argument at an external photon: the residual gauge invariance of the amplitude is
$\epsilon_{\imath}\mapsto\epsilon_{\imath}+\lambda k_{\imath}$, and the amplitude is invariant only if $k_{\imath}\mathcal{M}_{\imath}=0$; a
longitudinal polarisation then decouples. The cancellation is diagram by diagram once the identity is used, and not a
cancellation between diagrams — a distinction that matters when a subset of diagrams is computed.
[The Propagator Table and the Gauge Parameter](the-two-propagators-of-electrodynamics-the-photon-gauge-parameter-and-the-dirac-inverse.html)
states the two-step proof and the polynomial argument in $(\xi-1)$.

## The Dirac Propagator

The free Dirac operator is $-\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\partial_{\imath}-m$, and its Fourier transform is $i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m$. The inverse
is the matrix

$$
S(p)=\frac{i}{i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m+i\epsilon}
=\frac{i(i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m)}{p^{2}-m^{2}+i\epsilon},
$$

with the numerator from the algebraic identity $(i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m)(i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m)=p^{2}-m^{2}$.

**The Clifford identity.** The algebra is $\{iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}},iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}I_4$ with the metric $\delta_{\imath\jmath}=(1,1,1,1)$ and the weight $\varepsilon=(1,-1,-1,-1)$, so
$\bigl(i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\bigr)^{2}=p^{2}$ and the product above is the difference of two squares. The same identity is what makes the
inverse a matrix and not a scalar: the operator is a $4\times4$ matrix at every $p$, and its inverse is the matrix on
the right of the display.

**Verification.** Multiplying the two factors gives
$(i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m)\cdot i(i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m)/(p^{2}-m^{2})=i$, which is the statement $K S=-i$ of the first section with
$K=i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m$.

**The poles.** The propagator has poles at $p^{2}=m^{2}$, and the $i\epsilon$ prescription puts the positive-energy
pole below the axis and the negative-energy pole above. The prescription is the Feynman one, and it is what makes the
propagator the time-ordered product's expectation.

| pole | the position | which half-plane | what it does |
|---|---|---|---|
| positive energy | $p_0=+E-i\epsilon$ | below the axis | the particle propagates forward in time |
| negative energy | $p_0=-E+i\epsilon$ | above the axis | the antiparticle propagates backward in time |

**The residue.** Near the pole the numerator is on shell and equals $2m$,
$i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m\to2m$, so
$S\approx2mi/(p^{2}-m^{2})$, and since $p^{2}-m^{2}\approx2m(p_0-E)$ near the positive pole,
$S\approx i/(p_0-E)$. The residue in $p_0$ is $i$, and the $2m$ is the spin sum's normalisation: on shell the two
spinors' completeness relation cancels it.

**The spin structure.** The numerator $i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m$ is the sum over the two spin states' spinors,
$\sum_su_s(p)\bar u_s(p)=i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m$. The identity is what makes the spin sums close in the amplitudes, and it is
the reason a fermion line's trace is a Dirac trace. The negative-energy sum is the same object with the mass's sign
reversed, $\sum_sv_s(p)\bar v_s(p)=i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m$, and the two together are the statement that the four components
split into two particles and two antiparticles.

**The traces.** A closed fermion line is a trace, and the trace table is short:

$$
\mathrm{tr}\,\mathbf 1=4,\qquad
\mathrm{tr}\,\bigl(iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\,iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\bigr)=4\varepsilon_{\imath}\delta_{\imath\jmath},\qquad
\mathrm{tr}\,\bigl(iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\,iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\,iL_{e_{\alpha}}R_{\vec e_{\mathrm{spt}(\alpha)}}\,iL_{e_{\beta}}R_{\vec e_{\mathrm{spt}(\beta)}}\bigr)
=4\bigl(\varepsilon_{\imath}\delta_{\imath\jmath}\varepsilon_\alpha\delta_{\alpha\beta}
-\varepsilon_{\imath}\delta_{\imath\alpha}\varepsilon_{\jmath}\delta_{\jmath\beta}
+\varepsilon_{\imath}\delta_{\imath\beta}\varepsilon_{\jmath}\delta_{\jmath\alpha}\bigr),
$$

with every trace of an odd number of frame basis operators zero. The $4$ is the dimension of the spinor space, and it is the factor
that multiplies every closed fermion loop.

**The massless limit.** At $m=0$ the propagator is $-i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}/p^{2}$, with the single pole at $p^{2}=0$. Because
$\{i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}},-iR_{\vec e_z}\}=0$ when $m=0$, the massless propagator anticommutes with $-iR_{\vec e_z}$; a mass term is
precisely the piece that does not, so the mass is the only chirality-changing parameter in the quadratic operator.
That is why a massless fermion's on-shell states have definite helicity and why a mass is a mixing of the two chiral
halves.

**Why the fermion has no gauge parameter.** The Dirac operator is invertible without a fixing, because the fermion
field has no gauge redundancy of its own. The gauge redundancy is the photon's, and the fermion's propagator is
therefore parameter-free.

## The Scalar's Propagator

$$
\Delta(k)=\frac{i}{k^{2}-m_0^{2}+i\epsilon},
$$

the inverse of the free Klein–Gordon operator. It is the third internal line, and it is present only when the scalar is
kept. [The Klein–Gordon Propagator](the-klein-gordon-propagator-and-its-greens-functions-in-biquaternionic-form.html)
states its Green's functions.

**The residue.** Near the pole, $k^{2}-m_0^{2}\approx2m_0(k_0-m_0)$, so $\Delta\approx i/(2m_0(k_0-m_0))$: the residue
is $i/2m_0$ in $k_0$, the relativistic normalisation that the scalar's single component carries. There is no numerator
to cancel it, which is the statement that the scalar has no spin sum.

**The massless limit.** At $m_0=0$ the propagator is $i/k^{2}$, the Coulomb Green's function's momentum-space form; its
static three-dimensional transform is the Coulomb Green's function $1/(4\pi r)$ for a unit source. With the corpus unrationalized coupling, the potential between static charges is $e_1e_2/r$; the mass adds the exponential and the unit-source Green's function becomes the Yukawa one, $e^{-m_0r}/(4\pi r)$.

**Why it is simpler.** A scalar has one component and no gauge redundancy, so its propagator is the simplest of the
three. The complexity of the photon's is the gauge's, and the complexity of the fermion's is the spin's.

## The Three Lines Compared

| line | the pole | the residue | the numerator | the gauge parameter | on-shell states |
|---|---|---|---|---|---|
| photon | $k^{2}=0$ | $-iP_{\mathrm T,\imath\jmath}$ | none | $\xi$ | two transverse |
| fermion | $p^{2}=m^{2}$ | $i$ in $p_0$ | $i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m$ | none | two spin |
| scalar | $k^{2}=m_0^{2}$ | $i/2m_0$ | none | none | one |

The table is the free theory's whole content: the poles are the masses, the residues are the normalisations, the
numerators are the spins, and the one gauge parameter is the one redundancy.

## What the Propagators Are Not

They are not the dressed propagators. The self-energy and the vacuum polarisation correct them, and the corrected
propagator is the geometric series the one-loop slot states. The tree propagators are the series' first term.

They are not the fields' Green's functions in a fixed background. A background field changes the operator, and the
propagator becomes the background's inverse. The background-field method states the change.

**The dressing's shape.** Writing the corrected inverse as $K-\Sigma$, the corrected propagator is
$D+D\,\Sigma\,D+\cdots$, the geometric series in the self-energy insertion. For the photon the insertion is the
polarisation tensor, and its transversality is what keeps the corrected propagator transverse and the gauge parameter
irrelevant at every order.

**The residue is the wavefunction.** The one-loop correction changes the residue from $-i$ to $-iZ_3$ for the photon
and from $i$ to $iZ_2$ for the fermion, and those two constants are the fields' renormalisations. The tree table's
unit residues are the statement $Z_3=Z_2=1$ at tree order, not a theorem about the quantum theory.

## Checks

1. The inverse equation. $K(k)D(k)=-i$; the algebraic inverse is $1/K$, and the $-i$ is the rule's.
2. The projectors. $P_{\mathrm T}+P_{\mathrm L}=\delta$; $(P_{\mathrm T})^{2}=P_{\mathrm T}$; $P_{\mathrm T}P_{\mathrm L}=0$.
3. The eigenvalues. $k^{2}$ three times and $k^{2}/\xi$ once; determinant $(k^{2})^{4}/\xi$.
4. The zero mode. $\bigl(k^{2}\delta_{\imath\jmath}-k_{\imath} k_{\jmath}\bigr)k_{\jmath}=0$ before the fixing.
5. Feynman gauge. $\xi=1$: $D=-i\delta_{\imath\jmath}/k^{2}$, the operator $k^{2}\delta_{\imath\jmath}$.
6. Landau gauge. $\xi=0$: $D=-iP_{\mathrm T,\imath\jmath}/k^{2}$, and $D^{-1}D=-iP_{\mathrm T}$.
7. The longitudinal contraction. $k_{\imath} D_{\imath\jmath}k_{\jmath}=-i\xi$; nonzero for every $\xi\neq0$.
8. The exchange. $J_1DJ_2=-iJ_1\cdot J_2/k^{2}$ for conserved currents, in every gauge.
9. The Dirac square. $(i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m)(i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m)=p^{2}-m^{2}$; $\{iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}},iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}$.
10. The poles. $p_0=\pm E\mp i\epsilon$; positive below the axis, negative above.
11. The residue. $2mi/(p^{2}-m^{2})\to i/(p_0-E)$; the $2m$ is the spin sum.
12. The traces. $\mathrm{tr}\,\mathbf 1=4$, $\mathrm{tr}\,\bigl(iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\,iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\bigr)=4\varepsilon_{\imath}\delta_{\imath\jmath}$, odd traces zero.
13. The scalar. Residue $i/2m_0$; one component; no $\xi$.
14. The count. Two lines, three with the scalar; two transverse photon states and two fermion spins.

## Summary

A propagator is the inverse of the quadratic operator. The photon's operator has the gauge zero mode, so the gauge
fixing is needed and the inverse carries the parameter $\xi$; the parameter cancels from physical amplitudes by the
Ward identity. The Dirac inverse is the operator $i(i\sum_{\imath}\varepsilon_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m)/(p^{2}-m^{2}+i\epsilon)$, with the spin sum as its
numerator. The scalar adds a third, parameter-free line.

The three lines differ in three places only: the pole, which is the mass; the residue, which is the normalisation; and
the numerator, which is the spin. A fourth difference — the gauge parameter — belongs to one line, and it is the one
redundancy of the category. The projectors make the photon's structure exact: $k^{2}$ on the transverse subspace and
$k^{2}/\xi$ on the longitudinal one.

The dressed propagators are the geometric series in the self-energy, and the one-loop slot is where the series' second
term is computed. Nothing in this article depends on that term: the two inverses are the free theory's, and the free
theory is exact at the order it is written.

## Summary of Notation

| symbol | meaning |
|---|---|
| $D_{\imath\jmath}(k)$ | the photon propagator |
| $\xi$ | the gauge parameter |
| $P_{\mathrm T},P_{\mathrm L}$ | the transverse and longitudinal projectors |
| $S(p)$ | the Dirac propagator |
| $\Delta(k)$ | the scalar propagator |
| $i\epsilon$ | the Feynman prescription |
| $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ | the frame basis operator of the coordinate, $\{iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}},iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}I_4$ |
| $Z_2,Z_3$ | the fermion and photon wavefunction renormalisations |

## Further Reading

- [The Feynman Propagator](the-feynman-propagator-in-biquaternionic-form.html). The general construction.
- [The Klein–Gordon Propagator and Its Green's Functions](the-klein-gordon-propagator-and-its-greens-functions-in-biquaternionic-form.html). The scalar's.
- [The Chain of Electrodynamics](the-chain-of-electrodynamics-the-propagators-the-generating-functional-and-the-cross-section.html). Where the two lines sit.
- [The QED Feynman Rules](the-qed-feynman-rules-two-propagators-the-vertex-and-the-tree-amplitudes.html). The rules that use them.
- [The Propagator Table and the Gauge Parameter](the-two-propagators-of-electrodynamics-the-photon-gauge-parameter-and-the-dirac-inverse.html). The cancellation theorem in full.
- [The Vacuum Polarisation](the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running.html). The photon's dressing.
- [The Vector Ward Identity](the-vector-ward-identity-and-why-the-charge-is-not-renormalised.html). Why $\xi$ cancels.
- [Canonical Quantisation of the Maxwell Field](the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html). The modes behind the propagator.
- [The Hamiltonian and the Constraints](the-hamiltonian-and-the-constraints-of-electrodynamics-gauss-law-as-a-first-class-constraint.html). The gauge zero mode's origin.
