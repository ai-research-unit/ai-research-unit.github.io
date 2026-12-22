# __The Gauge Identity, the Anomaly, and the Axioms of Electrodynamics__

----> <a href="../articles_physics_simplified/the-gauge-identity-the-anomaly-and-the-axioms-of-electrodynamics_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**What this article is.** The gauge slot of *Biquaternion Universe Quantum Electrodynamics*. It separates three things the
stub ran together: the Ward identity, which is an identity; the anomalies, which are two; and the axioms, which are
the framework's conditions and not the category's predictions.

**The claim.** The Ward identity is exact and is what makes the charge universal. The abelian BRST operator is free and
its cohomology is the physical state space. The axial and trace anomalies are two, they carry the same coefficient,
and the axial one is the only place the classical symmetry fails. The axioms are Wightman's and Osterwalder–Schrader's,
and the category satisfies them at the level of its perturbative expansion.

**The answer.**

$$
\boxed{\;
k_{\imath}\Gamma_{\imath}(p,p-k)=S^{-1}(p)-S^{-1}(p-k);
\qquad
\partial_{\imath} j^{5}_{\imath}=\frac{\alpha_u}{2}F_{\imath\jmath}\tilde F_{\imath\jmath};
\qquad
T_{\imath\imath}=\frac{\beta(e)}{2e}F_{\imath\jmath}F_{\imath\jmath}
\;}
$$

**What it does not do.** It does not prove the axioms for the interacting theory, which is an open problem for every
four-dimensional gauge theory. It states which axiom each construction uses and where the perturbative expansion
stands.

**Standing.** The conventions are those of *Algebra and Element Conventions*: the metric is $\delta_{\imath\jmath}$ with
four $+1$, the weight is $(1,-1,-1,-1)$, the charge is $e$ with $e^{2}=\alpha_u=1/861.023$ (unrationalized: Coulomb potential $e/r$, force $e_1e_2/r^{2}$) and $\alpha_u^{-1}=861.023$,
the quantum is $2\pi$, the gauge coupling $2\pi e$; the vertex below is $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$.

## The Ward Identity

The identity is the local phase's conservation written between two fermion states:

$$
k_{\imath}\Gamma_{\imath}(p,p-k)=S^{-1}(p)-S^{-1}(p-k).
$$

It is exact, it holds at every order, and it is not an anomaly: the right-hand side is the difference of two
propagators, and the left-hand side is the vertex's divergence. The identity is a statement about the same $e$ in the
three places the density slot counted.

**The identity between two momenta.** The contraction above is the on-shell special case of the uncontracted
Ward–Takahashi identity. For a proper vertex with an incoming fermion of momentum $p$ and an outgoing fermion of
momentum $p'$,

$$
(p'-p)_{\imath}\Gamma_{\imath}(p',p)=S^{-1}(p')-S^{-1}(p).
$$

**The tree-level check.** At tree level $\Gamma_{\imath}=iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ and $S^{-1}(p)=i\sum_{\imath} p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m$. Then

$$
i\sum_{\imath}(p'-p)_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}=i\sum_{\imath} p'_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-i\sum_{\imath} p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}=\bigl(i\sum_{\imath} p'_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m\bigr)-\bigl(i\sum_{\imath} p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m\bigr)=S^{-1}(p')-S^{-1}(p),
$$

with no remainder. The check fixes the normalisation: the vertex carries no charge here, since a $e$ in
$\Gamma_{\imath}$ would need $e$ on the right as well.

**The momentum transfer.** Put $p'=p-k$, so that $(p'-p)_{\imath}=-k_{\imath}$. The identity becomes
$-k_{\imath}\Gamma_{\imath}(p-k,p)=S^{-1}(p-k)-S^{-1}(p)$, which is the boxed form with the labels reversed. The $k$ is the
photon's momentum, and the longitudinal part is the two propagators' difference across the vertex.

**Beyond the tree: the split.** Write $\Gamma_{\imath}=iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}+\Lambda_{\imath}$ and
$S^{-1}(p)=i\sum_{\imath} p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m-\Sigma(p)$. The tree terms cancel and the identity leaves

$$
k_{\imath}\Lambda_{\imath}(p,p-k)=\Sigma(p-k)-\Sigma(p).
$$

The vertex's longitudinal content is therefore the self-energy's difference: a two-point computation fixes it.
Differentiating with respect to $k_{\jmath}$ and setting $k=0$ gives

$$
\Gamma_{\jmath}(p,p)=\frac{\partial S^{-1}(p)}{\partial p_{\jmath}},
\qquad\text{equivalently}\qquad
\Lambda_{\jmath}(p,p)=-\frac{\partial\Sigma(p)}{\partial p_{\jmath}}.
$$

**Why $Z_1=Z_2$.** Near the pole the renormalised objects are
$S^{-1}(p)=Z_2^{-1}(i\sum_{\imath} p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m)+\dots$ and $\Gamma_{\jmath}=Z_1^{-1}iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}+\dots$, with
$\Gamma_{\imath}=Z_1\Gamma_{\mathrm{bare},\imath}$, $S=Z_2S_{\mathrm{bare}}$ and
$A_{\imath}=Z_3^{1/2}A_{\mathrm{bare},\imath}$. The derivative identity at $i\sum_{\imath} p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}=m$ reads
$Z_1^{-1}iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}=Z_2^{-1}iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}$, so

$$
Z_1=Z_2 .
$$

The equality is exact at every order, and relates two divergent constants without making either finite.

**The consequence.** $Z_1=Z_2$, so the vertex and the fermion field renormalise together and the charge is renormalised
by $Z_3$ alone. The universality of the charge — one number for the coupling, the source and the response — is this
identity's content. [The Vector Ward Identity](the-vector-ward-identity-and-why-the-charge-is-not-renormalised.html)
expands the proof.

**The charge in the corpus's convention.** The physical charge is the zero-momentum value of the amputated vertex
with the external legs' residues included,
$e_{\mathrm R}=Z_1^{-1}Z_2Z_3^{-1/2}e_0$. With $Z_1=Z_2$ the two fermionic factors cancel and

$$
e_{\mathrm R}=Z_3^{-1/2}e_0 .
$$

That is the precise content of "renormalised by $Z_3$ alone": the vertex and the fermion field renormalise by one
number and it divides out. The charge still runs; the running is $Z_3$'s residue.

**What the identity does not fix.** Decompose the vertex on the two structures the current allows,

$$
\Gamma_{\imath}=iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\,F_1(k^{2})+\frac{iS_{\imath\jmath}k_{\jmath}}{2m}F_2(k^{2}).
$$

The identity fixes $F_1(0)=1$, the charge, and says nothing about $F_2(0)=\alpha_u=1.161\times10^{-3}$, the
anomalous moment. $F_1$ is the longitudinal slot and $F_2$ the transverse, and only the longitudinal is contracted
with $k_{\imath}$; a reader who expects both has confused the two.

**Why it is not an anomaly.** An anomaly is a classical symmetry that the quantum theory fails to preserve. The Ward
identity is a classical identity that the quantum theory preserves, and the preservation is what the regulator's
gauge invariance buys. The distinction is the article's first correction to the stub, which called the Ward identity
one of "the three anomalies".

## BRST

The abelian BRST operator is

$$
sA_{\imath}=\partial_{\imath} c,\qquad s\tilde{Ξ}=-ie c\,\tilde{Ξ},\qquad s\bar c=B,\qquad sB=0,
$$

with $c$ the ghost, $\bar c$ the antighost and $B$ the auxiliary field. The operator is nilpotent, $s^{2}=0$, and the
physical states are its cohomology at ghost number zero.

**Nilpotency, checked.** Applying $s$ twice, $s^{2}A_{\imath}=\partial_{\imath}(sc)=0$, and
$s^{2}\bar c=sB=0=s^{2}B$. On the fermion, $s(c\tilde{Ξ})=(sc)\tilde{Ξ}-c(s\tilde{Ξ})=iec^{2}\tilde{Ξ}=0$ because $c$ is Grassmann and
$c^{2}=0$, so $s^{2}\tilde{Ξ}=-ie\,s(c\tilde{Ξ})=0$. Nilpotency is what makes $\ker s/\operatorname{im}s$ a complex.

**What the abelian case simplifies.** The ghost is free: it has no self-interaction and no coupling to the gauge field
beyond the derivative, because the structure constants vanish. The BRST cohomology is therefore the same as the
Gupta–Bleuler quotient, and the two constructions agree. In the non-abelian case the ghost circulates in loops and the
cohomology is the only practical definition; here either definition works.

**What BRST buys.** Gauge-parameter independence. The gauge-fixing term is $s$-exact, so a change of $\xi$ changes the
action by an $s$-exact term, and the cohomology is unchanged. The physical amplitudes' $\xi$-independence is this
statement read at the propagator. [BRST Symmetry](brst-symmetry-in-biquaternionic-form.html) states the construction.

**The gauge-fixing fermion.** The $\xi$-independence is one line. With
$\Psi=\bar c(\partial_{\imath} A_{\imath}+\tfrac{\xi}{2}B)$,

$$
s\Psi=B\,\partial_{\imath} A_{\imath}+\frac{\xi}{2}B^{2}-\bar c\,\partial^{2}c ,
$$

the gauge-fixing and ghost terms. A change $\xi\mapsto\xi'$ moves the action by the $s$-exact term
$s[(\xi'-\xi)\bar cB/2]$, and an $s$-exact insertion has no physical matrix element. The abelian $\xi$ is a coordinate.

## The Axial Anomaly

The axial current is $j^{5}_{\imath}=\bar{\tilde{Ξ}}\,\vec e_{\imath}\,\tilde{Ξ}\,\vec e_z\vec e_{\mathrm{spt}(\imath)}$. Classically it is conserved when $m=0$; quantum
mechanically it is not:

$$
\partial_{\imath} j^{5}_{\imath}=\frac{\alpha_u}{2}F_{\imath\jmath}\tilde F_{\imath\jmath}
+2m\left(\bar{\tilde{Ξ}}\,\tilde{Ξ}\,\vec e_z\right) .
$$

**The triangle.** The divergence is the triangle diagram's, and the diagram is the only one that contributes. The
coefficient is exact at one loop: the higher orders do not change it, because the anomaly is a topological property of
the fermion determinant.

**Why the coefficient is one number.** The AVV amplitude's three longitudinal contractions are not
independent: the external momenta sum to zero and the loop trace is cyclic, so their sum vanishes identically.
Two can be imposed — the two vector Ward identities — and the third is then fixed. The fixed value is the anomaly: the coefficient is a theorem, not a choice of regulator.

**Why the higher orders do not change it.** A two-loop divergence is the one-loop one times the vertex and
self-energy corrections, which cancel by the identity that gives $Z_1=Z_2$; Fujikawa's Jacobian is a one-loop
determinant. No renormalisation multiplies it.

**The two Ward identities.** The vector Ward identity is exact and the axial one is anomalous. The pair is the
statement that a regulator cannot preserve both, and the dimensional regulator preserves the vector one. The axial
anomaly is therefore the price of the vector's exactness, and the vector is the one the category needs.

**The physical consequence.** $\pi_{0}\to\gamma\gamma$ proceeds through the anomaly, and its rate

$$
\Gamma(\pi_{0}\to\gamma\gamma)=\frac{(2\pi\alpha_u)^{2}m_{\pi}^{3}}{64\pi^{3}f_{\pi}^{2}}
$$

agrees with the measured lifetime once $f_\pi$ is the measured decay constant. The anomaly is the reason the process
exists at all: the classical axial symmetry would forbid it. [Anomalies and Anomaly Cancellation](anomalies-and-anomaly-cancellation.html)
computes the triangle.

**The bracket is one.** For the pion the rate carries the charge factor of its constituents,

$$
\Gamma(\pi_{0}\to\gamma\gamma)=\frac{(2\pi\alpha_u)^{2}m_{\pi}^{3}}{64\pi^{3}f_{\pi}^{2}}
\bigl[N_{c}(Q_u^{2}-Q_d^{2})\bigr]^{2},
\qquad
N_{c}(Q_u^{2}-Q_d^{2})=3\Bigl(\frac49-\frac19\Bigr)=1 .
$$

The bracket is one, so the display above is the full result and not a normalisation. The three is the
colour multiplicity and the difference of squares is the up-down split; the product being one is 't Hooft matching
in its smallest instance — the quark triangle and the pion coupling carry the same coefficient.

**The numbers.** With $m_\pi=4.41\times10^{-21}$ and $f_\pi=3.02\times10^{-21}$,
and $\alpha_u^{-1}=861.023$,

$$
\Gamma=\frac{(5.325\times10^{-5})\,(8.58\times10^{-62})}
{64\pi^{3}\,(9.12\times10^{-42})}
=2.52\times10^{-28},
\qquad
\tau=\frac{1}{2\pi\Gamma}=6.29\times10^{26},
$$

against the measured $6.21\times10^{26}$. The few-per-cent agreement is the anomaly's signature: once
$f_\pi$ is measured the rate is not free.

## The Theta Term Is This Anomaly Read Backwards

**Two names for one coefficient.** A term

$$
\theta\,\frac{\alpha_u}{2}\,\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}
$$

in the functional, with $\theta$ a parameter, and the axial anomaly above carry the **same coefficient**, and the reason is not a coincidence of normalisation: an axial rotation $\tilde{Ξ}\mapsto\tilde{Ξ}\,e^{2\pi\alpha_u\vec e_z}$ **shifts** $\theta$ by $4\pi\alpha_u$. The anomaly is the statement that the axial rotation is not a symmetry because it **moves a parameter**; the $\theta$ term is the statement that the parameter it moves is **observable**. **One structure, seen from its two sides** — from the transformation, and from the functional.

**Why a total derivative is not invisible.** The anomaly density is a total derivative, so it cannot appear in the local equations of motion; a reader who concludes that it therefore does nothing is half right. It is invisible in the **equations** and visible in the **measure** — that is exactly what Fujikawa's Jacobian says — so the physics it changes is the physics of boundary data: the transported axial charge, the instanton number, the vacuum's $\theta$ dependence. **A total derivative can be a parameter and not an effect**, and the anomaly is the proof.

**Why this content's four-term list has no $\theta$.** The census of the density lists four terms and $\theta\,\epsilon F F$ is not among them. That is a **choice of the model**, not a consequence of the algebra: nothing in the algebra forbids the term — it is built from $F$ and the volume form, both present — and the corpus's construction simply does not include it. **The anomaly is what makes the choice physical**: with the anomaly present, the omitted term would have been a genuine parameter had it been included, and its absence is a statement about this model rather than a bookkeeping convention. **A term whose coefficient cannot be removed by a field redefinition is a parameter; the anomaly is that irreducibility.**

**And cancellation is a constraint, not a repair.** In the Standard Model the anomaly cancels because the species' charges are **chosen** so that $\sum_i Q_i^{2}=0$ for the abelian factor and the cubic Casimirs sum to zero for the non-abelian ones. That is a constraint on the **matter content**, discovered after the content was fixed, and it is satisfied by a particular multiplet structure. **It is not a property of the triangle, and it is not available diagram by diagram.** For one species the sum is $Q^{2}\neq0$ and the anomaly is present; to remove it one would have to add a species, which is a different model and not a corrected version of this one. **One species means the anomaly is a feature of the specification**, and stating it is the honest move — the alternative is a model with an extra fermion nobody asked for.

## The Trace Anomaly

The classical stress tensor is traceless in four dimensions when the masses vanish. Quantum mechanically,

$$
T_{\imath\imath}=\frac{\beta(e)}{2e}F_{\imath\jmath}F_{\imath\jmath}
=\frac{e^{2}}{3}F_{\imath\jmath}F_{\imath\jmath}
$$

for one charged fermion. The coefficient is the $\beta$ function's, and the identity is the statement that the
anomaly's coefficient and the running's coefficient are one number.

**The algebra of the coefficient.** For one Dirac species
$\beta(e)=\mathrm d e/\mathrm d\ln\mu=-b_0e^{3}/2$ with $b_0=-\tfrac43$, so

$$
\beta(e)=\frac{2e^{3}}{3},
\qquad
\frac{\beta(e)}{2e}
=\frac{1}{2e}\cdot\frac{2e^{3}}{3}
=\frac{e^{2}}{3},
$$

which is the coefficient displayed: the $\beta$ that runs the coupling and the coefficient of $F^{2}$ are one
number.

**The content's coefficient.** The species sum multiplies both, $b_0=-\tfrac43\sum_fQ_f^{2}$ with
$\sum_fQ_f^{2}=\tfrac{14}{3}$, so $b_0=-\tfrac{56}{9}$ and the electromagnetic trace for the full content is

$$
\frac{\beta(e)}{2e}=\frac{14e^{2}}{9} .
$$

It is the electromagnetic block; the gluons add their own $\beta$.

**Why the two anomalies are one.** Both are the fermion determinant's response to a background: the axial anomaly is
the response to a chiral rotation and the trace anomaly the response to a scale transformation. The same triangle
computes both, and the coefficients agree because the trace of the triangle is the same integral.

**What the trace anomaly is not.** It is not a violation of energy conservation: $\partial_{\imath} T_{\imath\jmath}=0$ still
holds, and the trace is the anomaly. It is not a mass generation: the anomaly does not give the photon a mass.

## The Two Anomalies, Not Three

The stub listed "the axial, the trace and the conformal" as three, and called the trace "the third of the three
anomalies" after the Ward identity and BRST. The correction is:

- the Ward identity is an identity, not an anomaly;
- BRST is a cohomology, not an anomaly;
- the axial and the trace are the two anomalies, and the conformal anomaly is the trace anomaly's name in a
  conformal theory, not a third object.

**Why the confusion is worth recording.** The three are often listed together because they are the three places a
classical symmetry can fail. Only two of them are failures of a symmetry; the third is the identity that survives.

**What the abelian case does not need.** The Standard Model's cancellation sums charge cubes over species; the abelian
coefficient is not that sum — it carries $e^{2}$, one power per vector leg. For this content the cubic sum is

$$
\sum_f Q_f^{3}
=3\Bigl(\frac23\Bigr)^{3}+3\Bigl(-\frac13\Bigr)^{3}+3(-1)^{3}
=\frac89-\frac19-3=-\frac{20}{9},
$$

which is not zero, and nothing in the abelian slot requires it to be. Importing $\sum_fQ_f^{3}=0$ here imports a
non-abelian condition this content neither satisfies nor needs.

## The Axioms

**Wightman.** The fields are operator-valued distributions on a common invariant domain; the spectrum of the momentum
operator lies in the forward cone; the vacuum is unique and cyclic; and the fields transform covariantly. The
reconstruction theorem recovers the theory from the vacuum expectations. [The Wightman Axioms](the-wightman-axioms-fields-as-distributions-the-spectrum-condition-and-the-reconstruction.html)
states them.

**Osterwalder–Schrader.** The Euclidean correlators satisfy reflection positivity, symmetry and the cluster property,
and the reconstruction recovers a relativistic theory. Reflection positivity is the axiom the perturbative
construction is hardest to verify, and the category's expansion satisfies it order by order. [The Osterwalder–Schrader Axioms](the-osterwalder-schrader-axioms-in-biquaternionic-form.html)
states them.

**Where the category stands.** The free theory satisfies both sets. The interacting theory satisfies them
perturbatively, order by order, and the non-perturbative statement is open. The category does not claim more, and the
article says so.

**What is not an axiom.** Gauge invariance is a redundancy of the description and not a property of the state space;
the physical states are the cohomology's, and the gauge choice is a representative. The vacuum's uniqueness is a
choice of sector, not a theorem.

## The Four Categories

| object | what it is | exact? | what it constrains | the article's instance |
|---|---|---|---|---|
| identity | an equality of Green's functions that follows from a local symmetry | yes, at every order | the vertex given the propagators; $Z_1=Z_2$ | $k_{\imath}\Gamma_{\imath}=S^{-1}(p)-S^{-1}(p-k)$ |
| cohomology | closed states modulo exact states of a nilpotent operator | yes, algebraically | the physical state space | $H_{0}(s)=\ker s/\operatorname{im}s$ |
| anomaly | a classical symmetry the quantum theory fails to preserve | the coefficient is one-loop exact | the divergence of a current; the pion rate | $\partial_{\imath} j^{5}_{\imath}=\frac{\alpha_u}{2}F\tilde F$ |
| axiom | a condition on the correlation functions | assumed, not derived | which theories exist | Wightman; Osterwalder–Schrader |

**Why the four are not interchangeable.** An identity is a theorem about a symmetry that survives; an anomaly is a
theorem about one that does not. A cohomology uses the surviving symmetry to define states, and an axiom is a
condition the construction must meet and cannot prove. The stub read the identity and the cohomology as two further
anomalies and counted the trace and the conformal as two objects; the table is the correction.

## Checks

1. The tree level. $i\sum_{\imath}(p'-p)_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}=i\sum_{\imath} p'_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-i\sum_{\imath} p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}=S^{-1}(p')-S^{-1}(p)$.
2. The Ward identity. $k_{\imath}\Gamma_{\imath}=S^{-1}(p)-S^{-1}(p-k)$; exact.
3. $Z_1=Z_2$. From $\Gamma_{\jmath}(p,p)=\partial S^{-1}/\partial p_{\jmath}$; the charge renormalised by $Z_3$,
   $e_{\mathrm R}=Z_3^{-1/2}e_0$.
4. BRST. Nilpotent; free ghost in the abelian case.
5. The cohomology. Physical states at ghost number zero.
6. The axial anomaly. $\alpha_u/2$ times $F\tilde F$; one-loop exact.
7. The vector Ward identity. Exact; the axial one anomalous.
8. The pion decay. The anomaly's rate agrees with the measured lifetime.
9. The pion bracket. $N_c(Q_u^{2}-Q_d^{2})=3(\tfrac49-\tfrac19)=1$; $\Gamma=2.52\times10^{-28}$, $\tau=6.29\times10^{26}$.
10. The trace anomaly. $e^{2}/3$ times $F^{2}$.
11. The trace algebra. $\beta(e)=2e^{3}/3$, $\beta/(2e)=e^{2}/3$.
12. The anomaly count. Two, not three.
13. The cubic sum. $-\tfrac{20}{9}$ for this content, not zero; the abelian coefficient is $e^{2}$.
14. The axioms. Satisfied perturbatively; the non-perturbative statement open.

## Summary

The Ward identity is exact and makes the charge universal. BRST is nilpotent and its cohomology is the physical
space; the abelian ghost is free, so the cohomology and the Gupta–Bleuler quotient agree.

The anomalies are two: the axial, $\alpha_u F\tilde F/2$, which makes $\pi_{0}\to\gamma\gamma$ possible; and
the trace, $\beta F^{2}/(2e)$, which is the running read as a quantum trace. The conformal anomaly is the trace
anomaly's other name.

The axioms are Wightman's and Osterwalder–Schrader's, satisfied perturbatively and open non-perturbatively. Gauge
invariance is a redundancy, not an axiom, and the stub's "three anomalies" is a miscount.

**The derivation in one line.** The identity contracts $(p'-p)_{\imath}\Gamma_{\imath}=S^{-1}(p')-S^{-1}(p)$; differentiating
gives $Z_1=Z_2$ and leaves $Z_3$. The pion's $2.52\times10^{-28}$ and the trace's $\beta/(2e)=e^{2}/3$, or
$14e^{2}/9$ for $\sum Q^{2}=\tfrac{14}{3}$, are the numbers it fixes.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Gamma_{\imath}$ | the vertex |
| $S(p)$ | the fermion propagator |
| $c,\bar c,B$ | ghost, antighost, auxiliary field |
| $j^{5}_{\imath}$ | the axial current |
| $\tilde F_{\imath\jmath}$ | $\tfrac12\sum_{\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\rho\sigma}$ |
| $T_{\imath\jmath}$ | the stress tensor |
| $Z_1,Z_2,Z_3$ | vertex, fermion and photon renormalisation constants |
| $F_1,F_2$ | the charge and magnetic form factors |
| $\Sigma(p)$ | the fermion self-energy |
| $N_c$ | colour multiplicity, three |
| $f_\pi$ | pion decay constant, $3.02\times10^{-21}$ |
| $\beta(e)$ | the beta function |

## Further Reading

- [The Vector Ward Identity](the-vector-ward-identity-and-why-the-charge-is-not-renormalised.html). The identity and its consequence.
- [BRST Symmetry](brst-symmetry-in-biquaternionic-form.html). The nilpotent operator and the cohomology.
- [Anomalies and Anomaly Cancellation](anomalies-and-anomaly-cancellation.html). The triangle and the pion rate.
- [The Trace Anomaly](the-trace-anomaly-the-same-coefficient-read-as-a-quantum-trace.html). The same coefficient read as a trace.
- [The Conformal Anomaly](the-conformal-anomaly-in-biquaternionic-form.html). The trace anomaly in a conformal theory.
- [The Index Theorem and the Zero-Mode Count](the-index-theorem-and-the-zero-mode-count-in-biquaternionic-form.html). The topological side.
- [The Wightman Axioms](the-wightman-axioms-fields-as-distributions-the-spectrum-condition-and-the-reconstruction.html). The framework's first set.
- [The Osterwalder–Schrader Axioms](the-osterwalder-schrader-axioms-in-biquaternionic-form.html). The framework's second set.
- [The Gauge Identity and the Axioms of the Free Layer](the-free-gauge-structure-invariance-without-a-vertex.html). The free-layer counterpart.
- [Anomalies and Anomaly Cancellation](anomalies-and-anomaly-cancellation.html). The cancellation conditions, and why the abelian slot does not impose the cubic one.
- [The Census Rule of Electrodynamics](the-census-rule-of-electrodynamics-one-charge-matrix-and-the-four-term-list.html). The charge sums $\sum Q^{2}$ and $\sum Q^{4}$ used in the trace's content coefficient.
