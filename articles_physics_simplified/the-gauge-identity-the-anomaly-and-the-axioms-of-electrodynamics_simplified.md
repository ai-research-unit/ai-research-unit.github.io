# __The Gauge Identity, the Anomaly, and the Axioms of Electrodynamics (simplified)__

----> <a href="../articles_physics/the-gauge-identity-the-anomaly-and-the-axioms-of-electrodynamics.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The Ward identity $k_\mu\Gamma_\mu(p,p-k)=S^{-1}(p)-S^{-1}(p-k)$ is exact at every order and makes the charge universal, forcing $Z_1=Z_2$ and leaving the charge renormalised by $Z_3$ alone; the abelian BRST operator is free and nilpotent, and its cohomology is the physical state space; the anomalies are two, not three — the axial, $\partial_\mu j^{5}_\mu=\frac{ϙ^{2}}{16\pi^{2}}F_{\mu\nu}\tilde F_{\mu\nu}$, one-loop exact and responsible for $\pi^{0}\to\gamma\gamma$, and the trace, $T_{\mu\mu}=\frac{\beta(ϙ)}{2ϙ}F_{\mu\nu}F_{\mu\nu}=\frac{ϙ^{2}}{24\pi^{2}}F_{\mu\nu}F_{\mu\nu}$, which is the running read as a quantum trace — and the axioms are Wightman's and Osterwalder–Schrader's, satisfied perturbatively and open beyond.

## The Load-Bearing Ideas

### 1. The identity, and why it is not an anomaly

The identity is the local phase's conservation between two fermion states, $(p'-p)_\mu\Gamma_\mu(p',p)=S^{-1}(p')-S^{-1}(p)$, exact at every order. At tree level $\Gamma_\mu=\mathbf{g}_\mu$ and $S^{-1}(p)=\mathbf{g}_\mu p_\mu-m$, so $(p'-p)_\mu\mathbf{g}_\mu=\mathbf{g}_\mu p'_\mu-\mathbf{g}_\mu p_\mu=S^{-1}(p')-S^{-1}(p)$ and the check fixes the normalisation. Putting $p'=p-k$ gives the boxed form with the labels reversed, $k$ being the photon's momentum and the longitudinal part the two propagators' difference. Beyond the tree, $\Gamma_\mu=\mathbf{g}_\mu+\Lambda_\mu$ and $S^{-1}(p)=\mathbf{g}_\mu p_\mu-m-\Sigma(p)$ leave $k_\mu\Lambda_\mu(p,p-k)=\Sigma(p-k)-\Sigma(p)$, so a two-point computation fixes the vertex's longitudinal content; differentiating at $k=0$ gives $\Gamma_\nu(p,p)=\partial S^{-1}(p)/\partial p_\nu$. Near the pole $\Gamma_\nu=Z_1^{-1}\mathbf{g}_\nu+\dots$ and $S^{-1}=Z_2^{-1}(\mathbf{g}_\mu p_\mu-m)+\dots$, so the identity reads $Z_1^{-1}\mathbf{g}_\nu=Z_2^{-1}\mathbf{g}_\nu$ and $Z_1=Z_2$. Hence $ϙ_{\mathrm R}=Z_1^{-1}Z_2Z_3^{-1/2}ϙ_0=Z_3^{-1/2}ϙ_0$: the vertex and the fermion renormalise together and the charge runs only through $Z_3$. On $\Gamma_\mu=\mathbf{g}_\mu F_1(k^{2})+\frac{iS_{\mu\nu}k_\nu}{2m}F_2(k^{2})$ the identity fixes $F_1(0)=1$ and says nothing about $F_2(0)=\alpha_u=1.161\times10^{-3}$, since only the longitudinal slot is contracted with $k_\mu$.

### 2. BRST, and what the abelian case simplifies

The abelian operator is

$$
sA_\mu=\partial_\mu c,\qquad s\psi=-iϙ c\,\psi,\qquad s\bar c=B,\qquad sB=0,
$$

with $c,\bar c,B$ the ghost, antighost and auxiliary field. It is nilpotent, $s^{2}=0$, and the physical states are its cohomology at ghost number zero: $s^{2}A_\mu=\partial_\mu(sc)=0$, $s^{2}\bar c=sB=0=s^{2}B$, and $s(c\psi)=(sc)\psi-c(s\psi)=iϙc^{2}\psi=0$ because $c$ is Grassmann, so $s^{2}\psi=-iϙ\,s(c\psi)=0$. The abelian ghost is free — no self-interaction and no coupling beyond the derivative — so the cohomology coincides with the Gupta–Bleuler quotient. Gauge-parameter independence follows from the gauge-fixing fermion $\Psi=\bar c(\partial_\mu A_\mu+\tfrac{\xi}{2}B)$:

$$
s\Psi=B\,\partial_\mu A_\mu+\frac{\xi}{2}B^{2}-\bar c\,\partial^{2}c ,
$$

since $\xi\mapsto\xi'$ moves the action by the $s$-exact term $s[(\xi'-\xi)\bar cB/2]$, whose physical matrix element vanishes. The abelian $\xi$ is a coordinate.

### 3. The axial anomaly

The axial current $j^{5}_\mu=\bar\psi\mathbf{g}_\mu\mathsf{V}_{\mathrm{vol}}\psi$ is conserved classically when $m=0$ and not quantum mechanically:

$$
\partial_\mu j^{5}_\mu=\frac{ϙ^{2}}{16\pi^{2}}F_{\mu\nu}\tilde F_{\mu\nu}+2m\bar\psi i\mathsf{V}_{\mathrm{vol}}\psi .
$$

The divergence is the triangle's, and the triangle is the only contributing diagram; the coefficient is exact at one loop because the anomaly is a topological property of the fermion determinant. It is one number because the AVV amplitude's three longitudinal contractions are not independent — the external momenta sum to zero and the trace is cyclic — so two vector Ward identities can be imposed and the third is fixed: the coefficient is a theorem, not a regulator choice. Higher orders cannot change it: two-loop corrections cancel by $Z_1=Z_2$, and Fujikawa's Jacobian is a one-loop determinant. Hence $\pi^{0}\to\gamma\gamma$, which the classical axial symmetry would forbid, has rate

$$
\Gamma(\pi^{0}\to\gamma\gamma)=\frac{(2\pi\alpha_u)^{2}m_{\pi}^{3}}{64\pi^{3}f_{\pi}^{2}}
\bigl[N_{c}(Q_u^{2}-Q_d^{2})\bigr]^{2},
\qquad
N_{c}(Q_u^{2}-Q_d^{2})=3\Bigl(\frac49-\frac19\Bigr)=1 ,
$$

so the bracket is one and the expression is the full result — 't Hooft matching. With $\alpha_u^{-1}=861.023$,
the pion constants $m_\pi=4.41\times10^{-21}$ and $f_\pi=3.02\times10^{-21}$ give $\Gamma=2.52\times10^{-28}$ and $\tau=1/(2\pi\Gamma)=6.29\times10^{26}$ against the measured $6.21\times10^{26}$. The vector identity is exact and the axial one anomalous: no regulator preserves both, the dimensional regulator keeps the vector one, and the axial anomaly is the price of the vector's exactness.

### 4. The theta term is this anomaly read backwards

A term $\theta\,\frac{ϙ^{2}}{16\pi^{2}}\epsilon_{\mu\nu\rho\sigma}F_{\mu\nu}F_{\rho\sigma}$ and the axial anomaly carry the **same coefficient**, because an axial rotation shifts $\theta$ by $4\pi\alpha_u$. **The anomaly says the rotation moves a parameter; the theta term says the parameter is observable** — one structure from its two sides.

A total derivative is invisible in the **equations** and visible in the **measure** (Fujikawa's Jacobian), so what it changes is the physics of boundary data: transported axial charge, instanton number, vacuum $\theta$-dependence. **The census's four terms omit $\theta\epsilon FF$ as a choice**, and the anomaly is what makes the omission physical: an irreducible coefficient is a parameter.

**Cancellation is a constraint on matter content, not a repair.** $\sum_iQ_i^{2}=0$ is satisfied by a chosen multiplet, not by a triangle; with one species the sum is $Q^{2}\neq0$ and the anomaly is a feature of the specification — removing it would mean adding a fermion nobody asked for.

### 5. The trace anomaly

The classical stress tensor is traceless in four dimensions for vanishing masses; quantum mechanically,

$$
T_{\mu\mu}=\frac{\beta(ϙ)}{2ϙ}F_{\mu\nu}F_{\mu\nu}
=\frac{ϙ^{2}}{24\pi^{2}}F_{\mu\nu}F_{\mu\nu}
$$

for one charged fermion. The coefficient is the $\beta$ function's, so the anomaly's coefficient and the running's are one number: with $\beta(ϙ)=\mathrm dϙ/\mathrm d\ln\mu=-b_0ϙ^{3}/(16\pi^{2})$ and $b_0=-\tfrac43$, $\beta(ϙ)=ϙ^{3}/(12\pi^{2})$ and $\beta(ϙ)/(2ϙ)=ϙ^{2}/(24\pi^{2})$. The species sum multiplies both, $b_0=-\tfrac43\sum_fQ_f^{2}$ with $\sum_fQ_f^{2}=\tfrac{14}{3}$, giving $b_0=-\tfrac{56}{9}$ and the full electromagnetic trace $\beta(ϙ)/(2ϙ)=7ϙ^{2}/(36\pi^{2})$. Both anomalies are the fermion determinant's response to a background — the axial to a chiral rotation, the trace to a scale transformation — and the same triangle computes both. The trace anomaly breaks neither energy conservation ($\partial_\mu T_{\mu\nu}=0$) nor masslessness: the photon stays massless.

### 6. Two anomalies and the axioms

The stub's three are a miscount: the Ward identity is an identity, BRST a cohomology, and the axial and the trace are the two anomalies, the conformal anomaly being the trace's name in a conformal theory.

| object | what it is | exact? | what it constrains |
|---|---|---|---|
| identity | an equality of Green's functions from a local symmetry | every order | the vertex from the propagators; $Z_1=Z_2$ |
| cohomology | closed modulo exact states of a nilpotent operator | algebraically | the physical state space |
| anomaly | a classical symmetry the quantum theory fails to preserve | coefficient one-loop exact | a current's divergence; the pion rate |
| axiom | a condition on the correlation functions | assumed, not derived | which theories exist |

The axioms are Wightman's — fields as operator-valued distributions on a common domain, a forward-cone momentum spectrum, a unique cyclic vacuum, covariance and reconstruction — and Osterwalder–Schrader's — reflection positivity, symmetry and clustering of Euclidean correlators, with reconstruction recovering a relativistic theory. The free theory satisfies both sets; the interacting theory satisfies them order by order perturbatively, and the non-perturbative statement is open. Gauge invariance is a redundancy, not an axiom. Nor does the abelian slot need the cubic cancellation: for this content $\sum_fQ_f^{3}=3(\tfrac23)^{3}+3(-\tfrac13)^{3}+3(-1)^{3}=-\tfrac{20}{9}$, not zero, and the abelian coefficient carries $ϙ^{2}$, one power per vector leg, so importing $\sum_fQ_f^{3}=0$ imports a non-abelian condition this content neither satisfies nor needs.

## What the Article Does Not Claim

- It does not prove the axioms for the interacting theory: the non-perturbative statement is open.
- It does not count the Ward identity or BRST as anomalies: both are theorems about a symmetry that survives.
- It does not make the trace anomaly a third object: the conformal anomaly is its name in conformal theory.
- It does not impose $\sum_fQ_f^{3}=0$: the abelian coefficient carries $ϙ^{2}$ and the cubic sum is $-\tfrac{20}{9}$.
- It does not call gauge invariance an axiom, nor the vacuum's uniqueness a theorem.

## Five-Sentence Summary

1. The identity $(p'-p)_\mu\Gamma_\mu=S^{-1}(p')-S^{-1}(p)$ is exact, and differentiating it gives $Z_1=Z_2$, so $ϙ_{\mathrm R}=Z_3^{-1/2}ϙ_0$ and only $F_1(0)=1$ is fixed.
2. The abelian BRST operator is nilpotent with a free ghost, so its cohomology at ghost number zero is the physical space and equals the Gupta–Bleuler quotient.
3. The axial anomaly $ϙ^{2}F\tilde F/(16\pi^{2})$ is one-loop exact and yields $2.52\times10^{-28}$ and $6.29\times10^{26}$ for the pion through a bracket $N_c(Q_u^{2}-Q_d^{2})=1$.
4. The trace anomaly $\beta F^{2}/(2ϙ)=ϙ^{2}F^{2}/(24\pi^{2})$ is the running's coefficient, and $7ϙ^{2}/(36\pi^{2})$ for the full content.
5. The anomalies are two, not three, and the axioms hold perturbatively but not yet beyond.

## One-Sentence Version

The Ward identity is exact and makes the charge universal, BRST's cohomology is the physical space, and the only two anomalies are the axial and the trace — the conformal anomaly being the trace's other name — while the axioms hold order by order and are unproved non-perturbatively.

## What This Simplification Omits

- The conventions preamble (metric $\delta_{\mu\nu}$, weight $(1,-1,-1,-1)$, $ϙ^{2}/(4\pi)=2\pi\alpha_u$, $\alpha_u^{-1}=861.023$, quantum $2\pi$, gauge coupling $2\piϙ$), the checks list, the summary, the notation table and the further reading.

Kept: the tree check, momentum transfer, vertex split and differentiation, $Z_1=Z_2$ with $ϙ_{\mathrm R}=Z_3^{-1/2}ϙ_0$, and the $F_1/F_2$ split; the BRST transformations, nilpotency, free ghost, gauge-fixing fermion and $\xi$-exactness; the axial display, contraction argument, one-loop exactness, pion bracket and the $2.52\times10^{-28}$/$6.29\times10^{26}$ numbers; the trace algebra with $\tfrac{14}{3}$, $-\tfrac{56}{9}$ and $7ϙ^{2}/(36\pi^{2})$; the two-not-three correction, four-category table, axioms and $-\tfrac{20}{9}$ cubic sum.
