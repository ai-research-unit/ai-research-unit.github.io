# __The Regulator and the Subtraction of Electrodynamics: $Z_3$, the Ward Identity, and the $\beta$ Function__


----> <a href="../articles_physics_simplified/the-regulator-and-the-subtraction-of-electrodynamics-z-three-the-ward-identity-and-the-beta-function_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The abelian sector has one coupling and one gauge field. How many divergent objects does it have,
which counterterm absorbs each, and what coefficient survives the subtraction?

**The claim.** The abelian sector has one divergent object, the photon's vacuum polarisation, and one counterterm,
$Z_3$. The Ward identity makes the vertex and the fermion self-energy diverge together, so the charge's renormalisation
is $Z_3$ alone. The $\beta$ function is $Z_3$'s residue, and the residue is scheme-independent at one loop.

**The answer.**

$$
\boxed{\;
Z_3=1-\frac{2e^{2}}{3}\frac{1}{\bar\epsilon},
\qquad
e_{\mathrm R}=Z_3^{-1/2}e_0,
\qquad
\beta(e)=\mu\frac{\mathrm de}{\mathrm d\mu}=\frac{2e^{3}}{3}
\;}
$$

per charged Dirac fermion of unit charge, with $\bar\epsilon$ the dimensional-regularisation pole. One scalar adds a
quarter of the fermion's coefficient.

**What it does not do.** It does not compute the finite part in full, and it does not choose a regulator: the section
after the divergence states the three the corpus uses and what each one costs. The one-loop slot computes the finite
part; this article states what the subtraction removes and what it leaves, and quotes the asymptotic form only to show
that the pole is not the whole integral.

## The One Divergence

The photon's self-energy is transverse,

$$
\Sigma_{\imath\jmath}(k)=\bigl(k^{2}\delta_{\imath\jmath}-k_{\imath} k_{\jmath}\bigr)\Sigma(k^{2}),
$$

and its divergent part is a constant times the transverse projector. The transversality is not an accident of the
calculation: it is the Ward identity, and it is what forbids the mass term $m_\gamma^{2}\delta_{\imath\jmath}$ that a
non-transverse polarisation would generate.

**The integral.** The one-loop diagram is a fermion loop with two photon legs. With the vertex $2\sqrt{2}\,\pi e\,L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$
and the fermion propagator of the rules article,

$$
i\Sigma_{\imath\jmath}(k)=+8\pi^{2}e^{2}\int \mathrm d^{4}q\,
\operatorname{tr}\left[iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\frac{i(i\sum_{\imath}(q+k)_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m)}{(q+k)^{2}-m^{2}}
iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\frac{i(i\sum_{\imath}q_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+m)}{q^{2}-m^{2}}\right].
$$

The two propagators are combined with Feynman parameters, the loop momentum is shifted, and the trace is taken with the
four-vector identities of the tree article. The result is finite except for one pole:

$$
\Sigma(k^{2})=4e^{2}\int_0^1\mathrm dx\,x(1-x)
\left[\frac{1}{\bar\epsilon}
+\ln\frac{m^{2}-x(1-x)k^{2}}{\mu^{2}}\right]+\text{finite},
\qquad
\int_0^1\mathrm dx\,x(1-x)=\frac16 .
$$

The integral of $x(1-x)$ is the whole coefficient. Multiplying $1/6$ by $4e^{2}$ gives
$2e^{2}/3$, which is the $Z_3$ of the box. In units of $2\pi\alpha_u$ (with $e^{2}=\alpha_u=1/861.023$) the same number is

$$
\frac{2e^{2}}{3}=\frac{4\pi2\pi\alpha_u}{12\pi^{2}}=\frac{2\pi\alpha_u}{3\pi},
\qquad
Z_3=1-\frac{2\pi\alpha_u}{3\pi}\frac{1}{\bar\epsilon}.
$$

**What the divergence is.** $\Sigma(k^{2})$ has a quadratic divergence and a logarithmic one. The quadratic one is a
photon mass, forbidden by gauge invariance; the logarithmic one is the field renormalisation. The regulator preserves
the gauge symmetry, so the quadratic piece cancels and only the logarithm survives. Dimensional regularisation makes
the statement literal: a power divergence is set to zero by the integration measure, and the logarithm is the pole
$1/\bar\epsilon$.

**The power counting.** The photon self-energy has superficial degree $D=2$: four powers of momentum from the loop
measure against one power from each of the two fermion propagators, with no derivative at the vertices. A quadratic
divergence would need a dimension-two counterterm, and the only one available is a photon mass. Gauge invariance
removes it, and the surviving $D=0$ logarithm is the $Z_3$. The fermion self-energy has $D=1$, but the would-be
linear divergence is absent in the gauge-invariant regulator; the surviving logarithm is proportional to
$i\sum_{\imath} p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m$ and splits between $Z_2$ and $\delta m$. The vertex has $D=0$ and one logarithm, and the Ward
identity is the statement that the two logarithms are equal.

**What the divergence is not.** It is not a fermion mass divergence: the fermion mass is protected by value at one
loop only in the sense that it is proportional to $m_f$, and the proportionality is the statement that the massless
theory stays massless. It is not a coupling divergence of the vertex alone: the vertex diverges, and its divergence
cancels against the fermion self-energy's by the Ward identity.

**The finite part.** At large $k^{2}$ the logarithm dominates,

$$
\Sigma(k^{2})\to\frac{2\pi\alpha_u}{3\pi}\left(\ln\frac{k^{2}}{m^{2}}-\frac53\right),
$$

and the constant $5/3$ comes from
$\int_0^1x(1-x)\ln(x(1-x))\mathrm dx=2\times(-5/36)=-5/18$, multiplied by the $4\alpha_u$:
$4\alpha_u\times(-5/18)=-10\pi\alpha_u/(9\pi)=(2\pi\alpha_u/3\pi)(-5/3)$. This is the finite part the
subtraction leaves, and it is the one-loop slot's.

## The Regulator

**The three.** A divergence is not a number until a cutoff is put on the integral, and the category uses three: a
momentum cutoff $\Lambda$, a heavy Pauli–Villars partner of mass $M$, and dimensional continuation away from four. Each
returns the same coefficient $2\pi\alpha_u/3\pi$ and a different bookkeeping of what the subtraction removes.

| regulator | what it gives for $Z_3$ | what it costs |
|---|---|---|
| cutoff | $1-\dfrac{2\pi\alpha_u}{3\pi}\ln\dfrac{\Lambda^{2}}{m^{2}}$ | breaks gauge invariance; the quadratic piece $\propto\Lambda^{2}/m^{2}$ is gauge-dependent and would carry a photon mass |
| Pauli–Villars | $1-\dfrac{2\pi\alpha_u}{3\pi}\ln\dfrac{M^{2}}{m^{2}}$ | a heavy ghost with wrong-sign metric; unitarity only below $M$ |
| dimensional | $1-\dfrac{2\pi\alpha_u}{3\pi}\dfrac{1}{\bar\epsilon}$, $\bar\epsilon^{-1}=\dfrac{2}{4-d}-\gamma_{\mathrm E}+\ln4\pi$ | the quadratic piece vanishes identically, and $-iR_{\vec e_z}$ needs a prescription that keeps the axial Ward identity |

**The dictionary.** The three agree because a logarithm is a logarithm: $\ln(\Lambda^{2}/m^{2})$,
$\ln(M^{2}/m^{2})$ and $\bar\epsilon^{-1}$ differ by constants and by the scale at which the finite part is quoted, and
the coefficient multiplies all three. That coefficient is the residue, and it is what the $\beta$ function is. The
constants are the scheme, and the scheme is the finite part's business, which is why minimal subtraction is the
cheapest choice: it removes $\bar\epsilon^{-1}$ and nothing else, so the finite part is unambiguous once the scale is
named.

**The quadratic piece.** In a cutoff it is present and proportional to $\Lambda^{2}\delta_{\imath\jmath}$, which is not the
transverse projector and therefore not $F^{2}$. The Ward identity forbids it: a gauge-invariant photon self-energy has
no $\delta_{\imath\jmath}$ term, so the quadratic piece must cancel against a counterterm of the same shape, and the
cancellation is the statement that no photon mass is generated. Dimensional continuation makes the statement automatic
by having no dimensionful parameter to build $\Lambda^{2}$ from. Pauli–Villars makes it automatic by cancelling the
heavy partner's quadratic term against the light fermion's.

**The one place the choice shows.** The axial current's triangle. A regulator that does not preserve the chiral
symmetry generates a spurious term in $\partial_{\imath} j^{5}_{\imath}$, and the coefficient of that term is
$\alpha_u/2$ per unit charge squared whether or not the symmetry was wanted. Pauli–Villars with a mass term breaks
it; naive dimensional regularisation breaks it; the 't Hooft–Veltman prescription keeps it and reproduces the same
anomaly from the regulated triangle. The anomaly is therefore regulator-independent in value and regulator-dependent in
derivation — the one place in the category where the choice is visible in the answer rather than only in the
intermediate steps.

**What the regulator is not.** It is not a physical scale. Nothing in the category chooses $\Lambda$ or $M$; the
renormalised charge is what survives their removal, and the removal is the limit in which they appear only inside the
logarithm of a ratio. A regulator that survived into an answer would be a prediction of new physics, and this category
makes none.

## The Ward Identity

The identity is

$$
k_{\imath}\Gamma_{\imath}(p,p-k)=S^{-1}(p)-S^{-1}(p-k),
$$

with $\Gamma_{\imath}$ the vertex and $S$ the fermion propagator. It is the abelian Ward–Takahashi identity, and it is
exact: the local phase's conservation is the statement.

**The tree check.** The bare vertex is $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ and the bare inverse propagator is $i\sum_{\imath} p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$, so

$$
i\sum_{\imath} k_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}
=\bigl(i\sum_{\imath} p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m\bigr)-\bigl(i\sum_{\imath}(p-k)_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m\bigr)
=S^{-1}(p)-S^{-1}(p-k).
$$

Between on-shell spinors the right-hand side vanishes, $\bar u(p)[S^{-1}(p)-S^{-1}(p-k)]u(p-k)=0$, which is the
statement $k_{\imath} J_{\imath}=0$ for the conserved current. The identity is the off-shell version of the same conservation.

**The all-orders argument.** Insert the momentum $k$ into the vertex and use
$i\sum_{\imath} k_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}=(i\sum_{\imath} p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m)-(i\sum_{\imath}(p-k)_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m)$ on the internal line. The two terms are the same diagram with
the internal fermion propagator replaced by its inverse at $p$ and at $p-k$, and the difference telescopes into the
difference of the two fermion self-energies. A shift of the loop momentum is the only step, and dimensional
regularisation preserves it for the logarithm; the quadratic piece, which would make the shift ambiguous, is absent by
transversality. This is why the identity is exact rather than one-loop.

**The consequence for the constants.** Write the vertex and the propagator as $Z_1$ and $Z_2$ times their bare values.
The identity, written in renormalised quantities, is
$k_{\imath} Z_1\Gamma_{\mathrm{bare},\imath}=Z_2^{-1}(S_{\mathrm{bare}})^{-1}(p)-Z_2^{-1}(S_{\mathrm{bare}})^{-1}(p-k)$,
and the bare identity makes the two sides equal, so

$$
Z_1=Z_2 .
$$

The charge's renormalisation is then

$$
e_{\mathrm R}=Z_1^{-1}Z_2Z_3^{-1/2}e_0=Z_3^{-1/2}e_0 ,
$$

and the two fermionic constants cancel. The charge is renormalised by the photon field alone, which is the precise
sense in which the abelian charge is not renormalised by the vertex.

**The values.** In Feynman gauge the three constants are

| constant | one-loop value | divergence | gauge dependence |
|---|---|---|---|
| $Z_1$ | $1-\dfrac{2\pi\alpha_u}{4\pi}\dfrac{1}{\bar\epsilon}$ | vertex | yes |
| $Z_2$ | $1-\dfrac{2\pi\alpha_u}{4\pi}\dfrac{1}{\bar\epsilon}$ | fermion field | yes |
| $Z_3$ | $1-\dfrac{2\pi\alpha_u}{3\pi}\dfrac{1}{\bar\epsilon}$ | photon field | yes |
| $Z_1/Z_2$ | $1$ exactly | none | no |

The individual values are gauge-dependent: a change of the gauge parameter moves $Z_1$ and $Z_2$ by the same amount
and leaves the ratio. The ratio is the physical statement, and it is exact. Expanding $Z_3^{-1/2}$ gives
$1+2\pi\alpha_u/(6\pi\bar\epsilon)$, so the renormalised charge exceeds the bare one by the divergent factor
$1+3.87\times10^{-4}/\bar\epsilon$ at $\alpha_u=1.161410\times10^{-3}$; the size is the one-loop coefficient, not a free parameter.

**Why this matters.** In a non-abelian theory the analogous identity involves the ghost and the triple-gauge vertex, and
the cancellation is a conspiracy of four constants. Here it is one line, and the line is the whole difference.
[The Vector Ward Identity](the-vector-ward-identity-and-why-the-charge-is-not-renormalised.html) expands the proof.

## The Counterterm

The minimal subtraction adds

$$
\mathcal L_{\mathrm{ct}}
=-\tfrac14\delta Z_3\,F_{\imath\jmath}F_{\imath\jmath}
+\delta Z_2\left(-\sum_{\imath}\bar{\tilde{Ξ}}\,\vec e_{\imath}(\partial_{\imath}\tilde{Ξ})\,\vec e_{\mathrm{spt}(\imath)}\right)
-\delta m\,\bar{\tilde{Ξ}}\tilde{Ξ} ,
$$

with $\delta Z_3=-2e^{2}/(3\bar\epsilon)$, $\delta Z_2=\delta Z_1$ and $\delta m$ proportional to $m$ at one
loop. The counterterm is local, of dimension four, and of the same shape as the terms the fields slot admitted: the
subtraction never introduces a structure the list does not contain, which is the renormalisability of the category in
one sentence.

**Why the shape is forced.** The divergent part of every Green's function is a polynomial in the external momenta of
the same degree as the term that produced it. The photon self-energy's divergence is $k^{2}\delta_{\imath\jmath}-k_{\imath} k_{\jmath}$,
which is the $F^{2}$ vertex; the fermion self-energy's is $i\sum_{\imath} p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$, which is the kinetic and mass vertices; the
vertex's is $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$, which is the vertex itself. There is no fourth shape, because the abelian list has no fourth
structure. The subtraction is the list read backwards.

**The finite part.** Minimal subtraction removes the pole and nothing else, so the finite part is the scheme's. The
one-loop slot computes it, and the running is the finite part's scale dependence. [The Renormalisation Group](the-renormalization-group-in-biquaternionic-form.html)
states the group the subtraction belongs to.

## The Beta Function

The $\beta$ function is the residue of $Z_3$:

$$
\beta(e)=\mu\frac{\mathrm de}{\mathrm d\mu}
=-\frac{2\sqrt{2}\,\pi e}{2}\,\mu\frac{\mathrm d\ln Z_3}{\mathrm d\mu}
=\frac{2e^{3}}{3} .
$$

**The derivation of the middle step.** Write $\ln Z_3=\delta Z_3$ at one loop and use the pole's scale dependence,
$1/\bar\epsilon=2/(4-d)-\gamma_E+\ln4\pi+\ln(\mu^{2}/m^{2})$, so that
$\mu\,\mathrm d(1/\bar\epsilon)/\mathrm d\mu=2$. Then

$$
\mu\frac{\mathrm d\delta Z_3}{\mathrm d\mu}
=-\frac{2e^{2}}{3}\times2=-\frac{4e^{2}}{3},
\qquad
\beta(2\sqrt{2}\,\pi e)=-\frac{e}{2}\left(-\frac{4e^{2}}{3}\right)
=\frac{2e^{3}}{3} .
$$

The factor $2$ is the two logarithms in $\ln\mu^{2}$, and the factor $1/2$ is $Z_3^{-1/2}$'s. Their product is the
$1/12$ of the box; the $1/\pi^{2}$ is the loop's.

**The coefficient.** One Dirac fermion of unit charge gives $1/(12\pi^{2})$; $N_f$ fermions with charges $Q_f$ give
$\sum_fQ_f^{2}/(12\pi^{2})$; one charged scalar gives a quarter of a fermion's, $1/(48\pi^{2})$. The sums are the
category's whole dependence on its content, and the content is the charge table's. With the nine species of the charge
matrix, $\sum_fQ_f^{2}=14/3$, so

$$
\beta(e)=\frac{14}{3}\frac{2e^{3}}{3}=\frac{28e^{3}}{9},
\qquad
\beta(\alpha_u)=\frac{4}{3}\alpha_u^{2}\sum_fQ_f^{2}=\frac{56\alpha_u^{2}}{9},
$$

where the second form uses $2\pi\alpha_u$: $\beta(2\pi\alpha_u)=\frac{2(2\pi\alpha_u)^{2}}{3\pi}\sum_fQ_f^{2}$, while $\beta(\alpha_u)=2e\beta(e)=\frac{4}{3}\alpha_u^{2}\sum_fQ_f^{2}$. In the $1/(2\pi\alpha_u)$ variable the slope is $-\frac{2}{3\pi}\sum Q^{2}=-0.990$: the inverse fine-structure constant falls by one unit per $\Delta\ln\mu=1.01$.

**The sign.** Positive: the charge grows with the scale. The physical picture is screening: the vacuum polarisation
puts virtual pairs between the probe and the charge, and at short distance the screening is incomplete, so the
effective charge is larger. The sign is the same sign as the positivity of the spectral density,

$$
\mathrm{Im}\,\Sigma(k^{2})=\frac{2\pi\alpha_u}{3}\left(1+\frac{2m^{2}}{k^{2}}\right)
\sqrt{1-\frac{4m^{2}}{k^{2}}}\;\theta(k^{2}-4m^{2})>0,
$$

and it is not a choice.

**What is scheme-independent.** The one-loop coefficient. Two schemes differ by a redefinition of the coupling,
$e'=e(1+ae^{2}+\cdots)$, and

$$
\beta'(e')=\beta(e)\frac{\mathrm de'}{\mathrm de}
=\frac{2e^{3}}{3}\bigl(1+3ae^{2}\bigr)+\cdots
=\frac{2e'^{3}}{3}+\cdots,
$$

so the difference changes the two-loop coefficient and not the one-loop one.
[The Second Coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html) states the
statement precisely, with the caveat that "scheme-independent" is the coefficient of the first two terms in a
mass-independent scheme.

**The pole.** $1/e^{2}(\mu)=1/e^{2}(\mu_0)-\frac{4}{3}\ln(\mu/\mu_0)$ vanishes at
$\mu=\mu_0\exp(3/(4e^{2}))$, the Landau pole. The exponent is

$$
\frac{3}{4e^{2}}=\frac{3}{4\alpha_u}=645.7
\quad(\alpha_u^{-1}=861.023),
$$

so the pole sits at $\mu\approx10^{280}\mu_0$: the $280$ is $645.7/\ln10$. Its existence is the statement that the
abelian sector is not asymptotically free, and it is not a prediction of new physics. A reader who meets the number
$10^{280}$ should read it as "unreachable", not as a scale.

**The running's numbers.** The integrated one-loop solution with the thresholds is

| quantity | value | where it comes from |
|---|---|---|
| $\alpha_u^{-1}(0)$ | $861.023$ | the atomic measurements |
| $\alpha_u^{-1}(M_Z)$ | $803.934$ | the $Z$ scale |
| $\Delta\alpha_u^{-1}$ | $9.09$ | the difference |
| leptons: $e,\mu,\tau$ | $2.57+1.43+0.84=4.84$ | the $\ln(M_Z^{2}/m_l^{2})$ terms |
| hadrons | $4.25$ | an input, not a calculation |
| all nine species massless | $11.97$ | $0.990\times\ln(91188/0.511)$ |

The last row is the warning: treating all nine species as massless from $m_e$ to $M_Z$ overcounts by $2.88$, because
the $c$, $b$ and $\tau$ thresholds switch their contributions on only above their masses. The observed $9.09$ is the
sum of the lepton $4.84$ and the hadronic $4.25$; the hadronic piece is the one number in the table that the category
does not compute.

## Seven Counterterms, One Identity, One Protected Zero

**The claim.** The model needs **seven** counterterms, one per independent structure of the functional; **one** Ward identity makes one of them dependent; and **one** counterterm a naive count would demand is **forbidden** — the photon's mass. Seven, six independent, one protected zero is the model's whole statement about renormalisability.

**The seven.** $\delta Z_A$ for the photon's transverse divergence, $\delta Z_{\tilde{Ξ}}$ and $\delta m_{\tilde{Ξ}}$ for the fermion's wavefunction and mass, $\delta Z_\Xi$ and $\delta m_\Xi$ for the scalar's, $\delta q$ for the vertex, $\delta\varpi$ for the quartic. Seven because the functional has seven independent structures — one kinetic per carrier, one mass per matter carrier, one vertex, one quartic — and a counterterm must match a structure the functional has.

**The identity.** $\delta q/q=\tfrac12\,\delta Z_A$. The Ward identity $Z_1=Z_2$ makes the vertex's renormalisation equal the fermion's, so $Z_q=Z_1^{-1}Z_2Z_A^{-1/2}=Z_A^{-1/2}$ and one divergence is not independent. The factor of $\tfrac12$ is the field strength's square root at a three-field vertex; a missing half gives a beta function wrong by two.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The protected zero.** $\delta m_A^{2}=0$, protected rather than assumed: a photon mass term would break the local phase symmetry, and the same Ward identity that makes the vacuum polarisation transverse forbids the counterterm that would cancel it. With no mass term and no mechanism to generate one, the photon is exactly massless — a prediction confirmed to twenty orders of magnitude, $m_\gamma<3.27\times10^{-47}$.

**What the count buys.** A reader with the inventory can read off the model's divergences without computing a loop: seven structures, six independent, one forbidden. The count is also the reason the theory is renormalisable in the strict sense — no structure missing, none added.

## What Is Not Subtracted

**The fermion mass.** It is multiplicatively renormalised and its divergence is proportional to $m_f$. A massless
fermion stays massless, which is the chiral symmetry's protection at one loop.

**The photon mass.** It is not generated, because the regulator preserves gauge invariance. A gauge-breaking regulator
would generate it, and the generation would be an artefact.

**The $\theta$ angle.** $F\tilde F$ is a total derivative, so no counterterm is needed and none is admitted. The
omission is the projection's, and the regulator respects it.

**The anomaly.** The axial current's divergence is finite and not subtracted. It is the next slot's subject, and it is
the one place where the regulator's consistency matters: a regulator that breaks the axial symmetry would generate a
spurious anomaly, and the dimensional one does not.

**The finite magnetic moment.** The subtraction leaves the vertex's finite part, and its value at zero momentum is
$a=(g-2)/2=\alpha_u=1.1614\times10^{-3}$ at one loop. The measured value is $0.00115965$, $g=2.00231930$: the
difference, $1.7\times10^{-6}$, is the two-loop and hadronic series, and it is finite. Nothing about it is subtracted.

## Checks

1. The divergent object. The photon self-energy, transverse; one $Z_3$.
2. The pole's coefficient. $\int_0^1x(1-x)\mathrm dx=1/6$; $1/6\times4e^{2}=2e^{2}/3$.
3. The $2\pi\alpha_u$ form. $Z_3=1-2\pi\alpha_u/(3\pi\bar\epsilon)$; $2e^{2}/3=2\pi\alpha_u/(3\pi)$.
4. The large-$k^{2}$ part. $\Sigma\to(2\pi\alpha_u/3\pi)(\ln(k^{2}/m^{2})-5/3)$.
5. The constants. $Z_1=Z_2=1-\alpha_u/2\bar\epsilon)$ in Feynman gauge; ratio $1$ exactly.
6. The beta. $\beta(e)=2e^{3}/3$; $\beta(\alpha_u)=4\alpha_u^{2}/3$ per species.
7. The weight. $b=2/3$ per species in $\mathrm d(2\pi\alpha_u)/\mathrm d\ln\mu=b\alpha_u^{2}/\pi$.
8. The content. $\sum Q^{2}=14/3$; $b=28/9=3.111$; $\beta(e)=28e^{3}/9$.
9. The slope. $-b/\pi=-0.990$; $\Delta(2\pi\alpha_u)^{-1}=1$ per $\Delta\ln\mu=1.01$.
10. The massless run. $0.990\times12.09=11.97$, against the observed $9.09$.
11. The split. Leptons $4.84$ (2.57, 1.43, 0.84) plus hadrons $4.25$.
12. The values. $\alpha_u^{-1}(0)=861.023$; $\alpha_u^{-1}(M_Z)=803.934$.
13. The Landau pole. $3/(4e^{2})=645.7$; $\mu=10^{280}\mu_0$.
14. The magnetic moment. $a=\alpha_u=1.1614\times10^{-3}$; measured $0.00115965$, $g=2.00231930$.
15. The three regulators. Cutoff $\ln(\Lambda^{2}/m^{2})$, Pauli–Villars $\ln(M^{2}/m^{2})$, dimensional
$\bar\epsilon^{-1}$: one coefficient $2\pi\alpha_u/3\pi$ in all three.
16. The dictionary. $\bar\epsilon^{-1}=2/(4-d)-\gamma_{\mathrm E}+\ln4\pi$; $\ln4\pi-\gamma_{\mathrm E}=1.9538$.
17. The quadratic piece. Cutoff: $\propto\Lambda^{2}\delta_{\imath\jmath}$, not the transverse projector; dimensional:
absent, no dimensionful parameter.
18. The anomaly's coefficient. $\alpha_u/2=5.81\times10^{-4}$ in every regulator that preserves the axial Ward
identity, and the same value generated spuriously by one that does not.

## Summary

The abelian sector has one divergence, the transverse vacuum polarisation, and one counterterm, $Z_3$, with the
fermionic pair cancelling by the Ward identity. The charge is renormalised by the photon field alone.

The $\beta$ function is $Z_3$'s residue, $2e^{3}/3$ per unit-charge fermion, positive and therefore
screening. The one-loop coefficient is scheme-independent; the two-loop one is not. The Landau pole exists and is
unreachable: the exponent is $645.7$ and the scale is $10^{280}$ times the reference.

Nothing is subtracted that the fields slot did not admit: no photon mass, no $\theta$ term, no anomaly. The
subtraction is local, dimension four, and of the list's shape, which is the category's renormalisability. The numbers
that survive are the two couplings, $861.023$ and $803.934$, and the three constants of the table.

The regulator is a choice and the answer does not depend on it. Cutoff, Pauli–Villars and dimensional continuation
return the same coefficient $2\pi\alpha_u/3\pi$ against $\ln(\Lambda^{2}/m^{2})$, $\ln(M^{2}/m^{2})$ and $\bar\epsilon^{-1}$
respectively; they differ in whether a quadratic piece appears and in what the quadratic piece costs. The one place the
choice reaches the answer is the axial triangle, and there it reaches it as the same number $\alpha_u/2$, obtained
twice.

## Summary of Notation

| symbol | meaning |
|---|---|
| $Z_3$ | the photon field's renormalisation constant |
| $Z_1,Z_2$ | the vertex and fermion field constants, equal by the Ward identity |
| $\bar\epsilon$ | the dimensional-regularisation pole |
| $\Sigma_{\imath\jmath}(k)$ | the vacuum polarisation, transverse |
| $\beta(e)$ | $\mu\,\mathrm de/\mathrm d\mu$ |
| $\delta Z_3$ | the counterterm coefficient, $-2e^{2}/(3\bar\epsilon)$ |
| $\mu$ | the subtraction scale |
| $b$ | $2/3$ per species in $\mathrm d(2\pi\alpha_u)/\mathrm d\ln\mu=b\alpha_u^{2}/\pi$ |
| $\Lambda$, $M$ | the cutoff and the Pauli–Villars mass |
| $\gamma_{\mathrm E}$ | Euler's constant, $0.5772$ |

## Further Reading

- [The Vacuum Polarisation for One Abelian Charge](the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running.html). The diagram this article subtracts.
- [The Vector Ward Identity](the-vector-ward-identity-and-why-the-charge-is-not-renormalised.html). Why $Z_1=Z_2$ and the charge is renormalised by $Z_3$ alone.
- [The Beta Function as the Residue of a Counterterm](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html). The general statement.
- [The Second Coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html). What is and is not scheme-independent.
- [The Renormalisation Group](the-renormalization-group-in-biquaternionic-form.html). The group the subtraction belongs to.
- [The Schwinger–Dyson Equations and the Ward–Takahashi Identities](the-schwinger-dyson-equations-and-the-ward-takahashi-identities-in-biquaternionic-form.html). The identities in the algebra.
- [The One-Loop Coefficient of Electrodynamics](the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running.html). The finite parts.
- [The Running of the Charge](the-running-of-the-charge-the-thresholds-and-the-piecewise-coupling.html). The beta function integrated.