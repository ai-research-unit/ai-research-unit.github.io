# __The Gauge Identity, the Anomaly, and the Axioms of Electrodynamics (simplified)__

----> <a href="../articles_physics/the-gauge-identity-the-anomaly-and-the-axioms-of-electrodynamics.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The Ward identity $k_{\imath}\Gamma_{\imath}(p,p-k)=S^{-1}(p)-S^{-1}(p-k)$ is exact at every order and makes the charge universal, forcing $Z_1=Z_2$ and leaving the charge renormalised by $Z_3$ alone; the abelian BRST operator is free and nilpotent, and its cohomology is the physical state space; the anomalies are two, not three — the axial, $\partial_{\imath} j^{5}_{\imath}=\frac{\alpha_u}{2}F_{\imath\jmath}\tilde F_{\imath\jmath}$, one-loop exact and responsible for $\pi_{0}\to\gamma\gamma$, and the trace, $T_{\imath\imath}=\frac{\beta(e)}{2e}F_{\imath\jmath}F_{\imath\jmath}=\frac{e^{2}}{3}F_{\imath\jmath}F_{\imath\jmath}$, which is the running read as a quantum trace — and the axioms are Wightman's and Osterwalder–Schrader's, satisfied perturbatively and open beyond.

## The Load-Bearing Ideas

### 1. The identity, and why it is not an anomaly

The identity is the local phase's conservation between two fermion states, $(p'-p)_{\imath}\Gamma_{\imath}(p',p)=S^{-1}(p')-S^{-1}(p)$, exact at every order. At tree level $\Gamma_{\imath}=\mathbf{g}_{\imath}$ and $S^{-1}(p)=\mathbf{g}_{\imath} p_{\imath}-m$, so $(p'-p)_{\imath}\mathbf{g}_{\imath}=\mathbf{g}_{\imath} p'_{\imath}-\mathbf{g}_{\imath} p_{\imath}=S^{-1}(p')-S^{-1}(p)$ and the check fixes the normalisation. Putting $p'=p-k$ gives the boxed form with the labels reversed, $k$ being the photon's momentum and the longitudinal part the two propagators' difference. Beyond the tree, $\Gamma_{\imath}=\mathbf{g}_{\imath}+\Lambda_{\imath}$ and $S^{-1}(p)=\mathbf{g}_{\imath} p_{\imath}-m-\Sigma(p)$ leave $k_{\imath}\Lambda_{\imath}(p,p-k)=\Sigma(p-k)-\Sigma(p)$, so a two-point computation fixes the vertex's longitudinal content; differentiating at $k=0$ gives $\Gamma_{\jmath}(p,p)=\partial S^{-1}(p)/\partial p_{\jmath}$. Near the pole $\Gamma_{\jmath}=Z_1^{-1}\mathbf{g}_{\jmath}+\dots$ and $S^{-1}=Z_2^{-1}(\mathbf{g}_{\imath} p_{\imath}-m)+\dots$, so the identity reads $Z_1^{-1}\mathbf{g}_{\jmath}=Z_2^{-1}\mathbf{g}_{\jmath}$ and $Z_1=Z_2$. Hence $e_{\mathrm R}=Z_1^{-1}Z_2Z_3^{-1/2}e_0=Z_3^{-1/2}e_0$: the vertex and the fermion renormalise together and the charge runs only through $Z_3$. On $\Gamma_{\imath}=\mathbf{g}_{\imath} F_1(k^{2})+\frac{iS_{\imath\jmath}k_{\jmath}}{2m}F_2(k^{2})$ the identity fixes $F_1(0)=1$ and says nothing about $F_2(0)=\alpha_u=1.161\times10^{-3}$, since only the longitudinal slot is contracted with $k_{\imath}$.

### 2. BRST, and what the abelian case simplifies

The abelian operator is

$$
sA_{\imath}=\partial_{\imath} c,\qquad s\psi=-ie c\,\psi,\qquad s\bar c=B,\qquad sB=0,
$$

with $c,\bar c,B$ the ghost, antighost and auxiliary field. It is nilpotent, $s^{2}=0$, and the physical states are its cohomology at ghost number zero: $s^{2}A_{\imath}=\partial_{\imath}(sc)=0$, $s^{2}\bar c=sB=0=s^{2}B$, and $s(c\psi)=(sc)\psi-c(s\psi)=iec^{2}\psi=0$ because $c$ is Grassmann, so $s^{2}\psi=-ie\,s(c\psi)=0$. The abelian ghost is free — no self-interaction and no coupling beyond the derivative — so the cohomology coincides with the Gupta–Bleuler quotient. Gauge-parameter independence follows from the gauge-fixing fermion $\Psi=\bar c(\partial_{\imath} A_{\imath}+\tfrac{\xi}{2}B)$:

$$
s\Psi=B\,\partial_{\imath} A_{\imath}+\frac{\xi}{2}B^{2}-\bar c\,\partial^{2}c ,
$$

since $\xi\mapsto\xi'$ moves the action by the $s$-exact term $s[(\xi'-\xi)\bar cB/2]$, whose physical matrix element vanishes. The abelian $\xi$ is a coordinate.

### 3. The axial anomaly

The axial current $j^{5}_{\imath}=\bar\psi\mathbf{g}_{\imath}\mathsf{V}_{\mathrm{vol}}\psi$ is conserved classically when $m=0$ and not quantum mechanically:

$$
\partial_{\imath} j^{5}_{\imath}=\frac{\alpha_u}{2}F_{\imath\jmath}\tilde F_{\imath\jmath}+2m\bar\psi i\mathsf{V}_{\mathrm{vol}}\psi .
$$

The divergence is the triangle's, and the triangle is the only contributing diagram; the coefficient is exact at one loop because the anomaly is a topological property of the fermion determinant. It is one number because the AVV amplitude's three longitudinal contractions are not independent — the external momenta sum to zero and the trace is cyclic — so two vector Ward identities can be imposed and the third is fixed: the coefficient is a theorem, not a regulator choice. Higher orders cannot change it: two-loop corrections cancel by $Z_1=Z_2$, and Fujikawa's Jacobian is a one-loop determinant. Hence $\pi_{0}\to\gamma\gamma$, which the classical axial symmetry would forbid, has rate

$$
\Gamma(\pi_{0}\to\gamma\gamma)=\frac{(2\pi\alpha_u)^{2}m_{\pi}^{3}}{64\pi^{3}f_{\pi}^{2}}
\bigl[N_{c}(Q_u^{2}-Q_d^{2})\bigr]^{2},
\qquad
N_{c}(Q_u^{2}-Q_d^{2})=3\Bigl(\frac49-\frac19\Bigr)=1 ,
$$

so the bracket is one and the expression is the full result — 't Hooft matching. With $\alpha_u^{-1}=861.023$,
the pion constants $m_\pi=4.41\times10^{-21}$ and $f_\pi=3.02\times10^{-21}$ give $\Gamma=2.52\times10^{-28}$ and $\tau=1/(2\pi\Gamma)=6.29\times10^{26}$ against the measured $6.21\times10^{26}$. The vector identity is exact and the axial one anomalous: no regulator preserves both, the dimensional regulator keeps the vector one, and the axial anomaly is the price of the vector's exactness.

### 4. The theta term is this anomaly read backwards

A term $\theta\,\frac{\alpha_u}{2}\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}$ and the axial anomaly carry the **same coefficient**, because an axial rotation shifts $\theta$ by $4\pi\alpha_u$. **The anomaly says the rotation moves a parameter; the theta term says the parameter is observable** — one structure from its two sides.

A total derivative is invisible in the **equations** and visible in the **measure** (Fujikawa's Jacobian), so what it changes is the physics of boundary data: transported axial charge, instanton number, vacuum $\theta$-dependence. **The census's four terms omit $\theta\epsilon FF$ as a choice**, and the anomaly is what makes the omission physical: an irreducible coefficient is a parameter.

**Cancellation is a constraint on matter content, not a repair.** $\sum_iQ_i^{2}=0$ is satisfied by a chosen multiplet, not by a triangle; with one species the sum is $Q^{2}\neq0$ and the anomaly is a feature of the specification — removing it would mean adding a fermion nobody asked for.

### 5. The trace anomaly

The classical stress tensor is traceless in four dimensions for vanishing masses; quantum mechanically,

$$
T_{\imath\imath}=\frac{\beta(e)}{2e}F_{\imath\jmath}F_{\imath\jmath}
=\frac{e^{2}}{3}F_{\imath\jmath}F_{\imath\jmath}
$$

for one charged fermion. The coefficient is the $\beta$ function's, so the anomaly's coefficient and the running's are one number: with $\beta(e)=\mathrm d e/\mathrm d\ln\mu=-b_0e^{3}/2$ and $b_0=-\tfrac43$, $\beta(e)=2e^{3}/3$ and $\beta(e)/(2e)=e^{2}/3$. The species sum multiplies both, $b_0=-\tfrac43\sum_fQ_f^{2}$ with $\sum_fQ_f^{2}=\tfrac{14}{3}$, giving $b_0=-\tfrac{56}{9}$ and the full electromagnetic trace $\beta(e)/(2e)=14e^{2}/9$. Both anomalies are the fermion determinant's response to a background — the axial to a chiral rotation, the trace to a scale transformation — and the same triangle computes both. The trace anomaly breaks neither energy conservation ($\partial_{\imath} T_{\imath\jmath}=0$) nor masslessness: the photon stays massless.

### 6. Two anomalies and the axioms

The stub's three are a miscount: the Ward identity is an identity, BRST a cohomology, and the axial and the trace are the two anomalies, the conformal anomaly being the trace's name in a conformal theory.

| object | what it is | exact? | what it constrains |
|---|---|---|---|
| identity | an equality of Green's functions from a local symmetry | every order | the vertex from the propagators; $Z_1=Z_2$ |
| cohomology | closed modulo exact states of a nilpotent operator | algebraically | the physical state space |
| anomaly | a classical symmetry the quantum theory fails to preserve | coefficient one-loop exact | a current's divergence; the pion rate |
| axiom | a condition on the correlation functions | assumed, not derived | which theories exist |

The axioms are Wightman's — fields as operator-valued distributions on a common domain, a forward-cone momentum spectrum, a unique cyclic vacuum, covariance and reconstruction — and Osterwalder–Schrader's — reflection positivity, symmetry and clustering of Euclidean correlators, with reconstruction recovering a relativistic theory. The free theory satisfies both sets; the interacting theory satisfies them order by order perturbatively, and the non-perturbative statement is open. Gauge invariance is a redundancy, not an axiom. Nor does the abelian slot need the cubic cancellation: for this content $\sum_fQ_f^{3}=3(\tfrac23)^{3}+3(-\tfrac13)^{3}+3(-1)^{3}=-\tfrac{20}{9}$, not zero, and the abelian coefficient carries $e^{2}$, one power per vector leg, so importing $\sum_fQ_f^{3}=0$ imports a non-abelian condition this content neither satisfies nor needs.

## What the Article Does Not Claim

- It does not prove the axioms for the interacting theory: the non-perturbative statement is open.
- It does not count the Ward identity or BRST as anomalies: both are theorems about a symmetry that survives.
- It does not make the trace anomaly a third object: the conformal anomaly is its name in conformal theory.
- It does not impose $\sum_fQ_f^{3}=0$: the abelian coefficient carries $e^{2}$ and the cubic sum is $-\tfrac{20}{9}$.
- It does not call gauge invariance an axiom, nor the vacuum's uniqueness a theorem.

## Five-Sentence Summary

1. The identity $(p'-p)_{\imath}\Gamma_{\imath}=S^{-1}(p')-S^{-1}(p)$ is exact, and differentiating it gives $Z_1=Z_2$, so $e_{\mathrm R}=Z_3^{-1/2}e_0$ and only $F_1(0)=1$ is fixed.
2. The abelian BRST operator is nilpotent with a free ghost, so its cohomology at ghost number zero is the physical space and equals the Gupta–Bleuler quotient.
3. The axial anomaly $\alpha_u F\tilde F/2$ is one-loop exact and yields $2.52\times10^{-28}$ and $6.29\times10^{26}$ for the pion through a bracket $N_c(Q_u^{2}-Q_d^{2})=1$.
4. The trace anomaly $\beta F^{2}/(2e)=e^{2}F^{2}/(24\pi^{2})$ is the running's coefficient, and $14e^{2}/9$ for the full content.
5. The anomalies are two, not three, and the axioms hold perturbatively but not yet beyond.

## One-Sentence Version

The Ward identity is exact and makes the charge universal, BRST's cohomology is the physical space, and the only two anomalies are the axial and the trace — the conformal anomaly being the trace's other name — while the axioms hold order by order and are unproved non-perturbatively.

## What This Simplification Omits

- The conventions preamble (metric $\delta_{\imath\jmath}$, weight $(1,-1,-1,-1)$, the charge is $e$ with $e^{2}=\alpha_u=1/861.023$ (unrationalized: Coulomb potential $e/r$, force $e_1e_2/r^{2}$), $\alpha_u^{-1}=861.023$, quantum $2\pi$, gauge coupling $2\pi e$), the checks list, the summary, the notation table and the further reading.

Kept: the tree check, momentum transfer, vertex split and differentiation, $Z_1=Z_2$ with $e_{\mathrm R}=Z_3^{-1/2}e_0$, and the $F_1/F_2$ split; the BRST transformations, nilpotency, free ghost, gauge-fixing fermion and $\xi$-exactness; the axial display, contraction argument, one-loop exactness, pion bracket and the $2.52\times10^{-28}$/$6.29\times10^{26}$ numbers; the trace algebra with $\tfrac{14}{3}$, $-\tfrac{56}{9}$ and $14e^{2}/9$; the two-not-three correction, four-category table, axioms and $-\tfrac{20}{9}$ cubic sum.