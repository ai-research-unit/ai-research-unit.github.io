# __The Regulator and the Subtraction of Electrodynamics: $Z_3$, the Ward Identity, and the $\beta$ Function (simplified)__


----> <a href="../articles_physics/the-regulator-and-the-subtraction-of-electrodynamics-z-three-the-ward-identity-and-the-beta-function.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The abelian sector has one divergent object, the photon's transverse vacuum polarisation, and one counterterm, $Z_3$; the Ward identity makes the vertex and the fermion self-energy diverge together, so the charge's renormalisation is $Z_3$ alone. The $\beta$ function is $Z_3$'s residue, and the residue is scheme-independent at one loop:
$$
Z_3=1-\frac{2e^{2}}{3}\frac{1}{\bar\epsilon},
\qquad
e_{\mathrm R}=Z_3^{-1/2}e_0,
\qquad
\beta(e)=\mu\frac{\mathrm de}{\mathrm d\mu}=\frac{2e^{3}}{3},
$$
per unit-charge Dirac fermion, with $\bar\epsilon$ the dimensional-regularisation pole; a scalar adds a quarter.

## The Load-Bearing Ideas

### 1. The one divergence and its coefficient

The photon's self-energy is transverse, $\Sigma_{\imath\jmath}(k)=\bigl(k^{2}\delta_{\imath\jmath}-k_{\imath} k_{\jmath}\bigr)\Sigma(k^{2})$, the transversality being the Ward identity, which forbids the mass term $m_\gamma^{2}\delta_{\imath\jmath}$. The one-loop diagram is a fermion loop with two photon legs,
$$
i\Sigma_{\imath\jmath}(k)=+8\pi^{2}e^{2}\int \mathrm d^{4}q\,
\operatorname{tr}\left[\mathbf{g}_{\imath}\frac{i(\mathbf{g}_{\imath}(q_{\imath}+k_{\imath})+m)}{(q+k)^{2}-m^{2}}
\mathbf{g}_{\jmath}\frac{i(\mathbf{g}_{\imath} q_{\imath}+m)}{q^{2}-m^{2}}\right],
$$
and it is finite except for one pole:
$$
\Sigma(k^{2})=4e^{2}\int_0^1\mathrm dx\,x(1-x)
\left[\frac{1}{\bar\epsilon}
+\ln\frac{m^{2}-x(1-x)k^{2}}{\mu^{2}}\right]+\text{finite},
\qquad
\int_0^1\mathrm dx\,x(1-x)=\frac16 .
$$
The integral of $x(1-x)$ is the whole coefficient: $1/6$ times $4e^{2}$ gives $2e^{2}/3$, the $Z_3$ of the box, and with $e^{2}=\alpha_u=1/861.023$ the same number is $2e^{2}/3=4\pi2\pi\alpha_u/(12\pi^{2})=2\pi\alpha_u/(3\pi)$. The divergence has a quadratic piece, a photon mass forbidden by gauge invariance, and a logarithmic one, the field renormalisation; the regulator preserves the gauge symmetry, so only the logarithm survives as the pole $1/\bar\epsilon$. Power counting confirms it: $D=2$, since four loop powers meet two propagators, so a quadratic divergence would need a dimension-two counterterm — only a photon mass, removed by gauge invariance — and the $D=0$ logarithm is $Z_3$. The fermion self-energy has $D=1$ with no linear divergence in the gauge-invariant regulator, its logarithm splitting between $Z_2$ and $\delta m$; the vertex has $D=0$, and the Ward identity makes the two logarithms equal. At large $k^{2}$ the finite part is $\Sigma\to(2\pi\alpha_u/3\pi)(\ln(k^{2}/m^{2})-5/3)$, the $5/3$ from $\int_0^1x(1-x)\ln(x(1-x))\mathrm dx=-5/18$.

### 2. The Ward identity and $Z_1=Z_2$

The identity is $k_{\imath}\Gamma_{\imath}(p,p-k)=S^{-1}(p)-S^{-1}(p-k)$, with $\Gamma_{\imath}$ the vertex and $S$ the fermion propagator, and it is exact. The tree check is one line: $k_{\imath}\mathbf{g}_{\imath}=\mathbf{g}_{\imath} k_{\imath}=(\mathbf{g}_{\imath} p_{\imath}-m)-(\mathbf{g}_{\imath}(p_{\imath}-k_{\imath})-m)=S^{-1}(p)-S^{-1}(p-k)$, which between on-shell spinors vanishes, the statement $k_{\imath} J_{\imath}=0$. At all orders the inserted momentum replaces the internal propagator by its inverse at $p$ and $p-k$, so the difference telescopes; the shift is exact for the logarithm, the quadratic piece being absent by transversality. Writing $\Gamma_{\imath}=Z_1\Gamma_{\mathrm{bare},\imath}$, $S=Z_2S_{\mathrm{bare}}$ and $A_{\imath}=Z_3^{1/2}A_{\mathrm{bare},\imath}$, the identity in renormalised quantities and the bare identity together give $Z_1=Z_2$, and the charge's renormalisation is

| constant | one-loop value | divergence | gauge dependence |
|---|---|---|---|
| $Z_1$ | $1-\dfrac{2\pi\alpha_u}{4\pi}\dfrac{1}{\bar\epsilon}$ | vertex | yes |
| $Z_2$ | $1-\dfrac{2\pi\alpha_u}{4\pi}\dfrac{1}{\bar\epsilon}$ | fermion field | yes |
| $Z_3$ | $1-\dfrac{2\pi\alpha_u}{3\pi}\dfrac{1}{\bar\epsilon}$ | photon field | yes |
| $Z_1/Z_2$ | $1$ exactly | none | no |

$$
e_{\mathrm R}=Z_1^{-1}Z_2Z_3^{-1/2}e_0=Z_3^{-1/2}e_0 .
$$
The individual constants are gauge-dependent, but a change of gauge moves $Z_1$ and $Z_2$ together, so the ratio is the physical statement and it is exact. Expanding $Z_3^{-1/2}$ gives $1+2\pi\alpha_u/(6\pi\bar\epsilon)$, so the renormalised charge is the bare one times $1+3.87\times10^{-4}/\bar\epsilon$ at $\alpha_u=1.161410\times10^{-3}$; the size is the one-loop coefficient, not a free parameter.

### 3. The counterterm

Minimal subtraction adds
$$
\mathcal L_{\mathrm{ct}}
=-\tfrac14\delta Z_3\,F_{\imath\jmath}F_{\imath\jmath}
+\delta Z_2\,\bar\psi \mathbf D_\partial\psi
-\delta m\,\bar\psi\psi ,
$$
with $\delta Z_3=-2e^{2}/(3\bar\epsilon)$, $\delta Z_2=\delta Z_1$ and $\delta m$ proportional to $m$ at one loop. The counterterm is local, dimension four, and of the same shape as the terms the fields slot admitted, so the subtraction never introduces a structure the list does not contain — the renormalisability of the category in one sentence. The shape is forced: the divergent part of every Green's function is a polynomial in the external momenta of the same degree as the term that produced it — the photon self-energy's is $k^{2}\delta_{\imath\jmath}-k_{\imath} k_{\jmath}$, the $F^{2}$ vertex; the fermion self-energy's is $\mathbf{g}_{\imath} p_{\imath}-m$; the vertex's is $\mathbf{g}_{\imath}$ — and there is no fourth shape, because the abelian list has no fourth structure. The subtraction is the list read backwards.

### 4. The beta function

The $\beta$ function is the residue of $Z_3$:
$$
\beta(e)=-\frac{e}{2}\,\mu\frac{\mathrm d\ln Z_3}{\mathrm d\mu}
=\frac{2e^{3}}{3} .
$$
Write $\ln Z_3=\delta Z_3$ at one loop and use $1/\bar\epsilon=2/(4-d)-\gamma_E+\ln4\pi+\ln(\mu^{2}/m^{2})$, so that $\mu\,\mathrm d(1/\bar\epsilon)/\mathrm d\mu=2$; then $\mu\,\mathrm d\delta Z_3/\mathrm d\mu=-4e^{2}/3$ and $\beta=-\frac{e}{2}(-4e^{2}/3)=\frac{2e^{3}}{3}$. The factor $2$ is the two logarithms in $\ln\mu^{2}$ and the $1/2$ is $Z_3^{-1/2}$'s; their product is the $1/12$ of the box. One Dirac fermion of unit charge gives $1/(12\pi^{2})$, $N_f$ fermions with charges $Q_f$ give $\sum_fQ_f^{2}/(12\pi^{2})$, and one charged scalar gives a quarter of a fermion's, $1/(48\pi^{2})$. With the nine species of the charge matrix, $\sum_fQ_f^{2}=14/3$, so
$$
\beta(e)=\frac{14}{3}\frac{2e^{3}}{3}=\frac{28e^{3}}{9},
\qquad
\beta(\alpha_u)=\frac{4}{3}\alpha_u^{2}\sum_fQ_f^{2}=\frac{56\alpha_u^{2}}{9},
$$
and in the $1/(2\pi\alpha_u)$ variable the slope is $-\frac{2}{3\pi}\sum Q^{2}=-0.990$, so the inverse fine-structure constant falls by one unit per $\Delta\ln\mu=1.01$. The sign is positive — the charge grows with the scale — and it is the sign of the positivity of the spectral density, $\mathrm{Im}\,\Sigma(k^{2})>0$, not a choice: the vacuum polarisation screens. The one-loop coefficient is scheme-independent: $e'=e(1+ae^{2}+\cdots)$ changes only the two-loop term. The pole is where $1/e^{2}(\mu)=1/e^{2}(\mu_0)-\frac{4}{3}\ln(\mu/\mu_0)$ vanishes, at $\mu=\mu_0\exp(3/(4e^{2}))$ with $3/(4e^{2})=3/(4\alpha_u)=645.7$, so $\mu\approx10^{280}\mu_0$; the $280$ is $645.7/\ln10$, and the number is "unreachable", not a scale.

### 5. Which regulator

Three regulators give the same coefficient and different bookkeeping:

| regulator | what it gives for $Z_3$ | what it costs |
|---|---|---|
| cutoff $\Lambda$ | $1-\dfrac{2\pi\alpha_u}{3\pi}\ln\dfrac{\Lambda^{2}}{m^{2}}$ | breaks gauge invariance; the quadratic piece $\propto\Lambda^{2}/m^{2}$ would carry a photon mass |
| Pauli–Villars $M$ | $1-\dfrac{2\pi\alpha_u}{3\pi}\ln\dfrac{M^{2}}{m^{2}}$ | a heavy ghost with wrong-sign metric; unitarity only below $M$ |
| dimensional | $1-\dfrac{2\pi\alpha_u}{3\pi}\dfrac{1}{\bar\epsilon}$ | the quadratic piece vanishes; $\mathsf{V}_{\mathrm{vol}}$ needs a prescription that keeps the axial Ward identity |

They agree because a logarithm is a logarithm: $\ln(\Lambda^{2}/m^{2})$, $\ln(M^{2}/m^{2})$ and $\bar\epsilon^{-1}$ differ by constants and by the scale, and the coefficient multiplying all three is the residue — which is the $\beta$ function. Minimal subtraction is the cheapest because it removes $\bar\epsilon^{-1}$ and nothing else, so the finite part is unambiguous once the scale is named.

The quadratic piece is where the choice shows first. In a cutoff it is $\propto\Lambda^{2}\delta_{\imath\jmath}$, not the transverse projector and therefore not $F^{2}$; the Ward identity forbids it, so it must cancel against a counterterm of that shape, and the cancellation is the statement that no photon mass is generated. Dimensional continuation makes it automatic by having no dimensionful parameter, and Pauli–Villars makes it automatic by cancelling the heavy partner against the light fermion.

The place the choice reaches the answer is the axial triangle. A regulator that does not preserve the chiral symmetry generates a spurious term in $\partial_{\imath} j^{5}_{\imath}$, of coefficient $\alpha_u/2$ per unit charge squared, whether or not the symmetry was wanted. Pauli–Villars with a mass term breaks it, naive dimensional regularisation breaks it, and the 't Hooft–Veltman prescription keeps it and reproduces the same anomaly from the regulated triangle — the anomaly being regulator-independent in value and regulator-dependent in derivation. The regulator is not a physical scale: nothing chooses $\Lambda$ or $M$, and one that survived into an answer would be a prediction of new physics, which this category makes none.

### 6. What is not subtracted, and the numbers

The fermion mass is multiplicatively renormalised with a divergence proportional to $m_f$, so a massless fermion stays massless; the photon mass is not generated, because the regulator preserves gauge invariance; the $\theta$ angle needs and admits no counterterm, since $F\tilde F$ is a total derivative; and the axial anomaly's divergence is finite and not subtracted, the one place where the regulator's consistency matters. The finite magnetic moment survives: at zero momentum $a=(g-2)/2=\alpha_u=1.1614\times10^{-3}$, against the measured $0.00115965$ and $g=2.00231930$, the difference $1.7\times10^{-6}$ being the finite two-loop and hadronic series. The running's numbers are $\alpha_u^{-1}(0)=861.023$ and $\alpha_u^{-1}(M_Z)=803.934$, a difference $9.09$, split into leptons $2.57+1.43+0.84=4.84$ and hadrons $4.25$ — the one entry the category does not compute. Treating all nine species as massless from $m_e$ to $M_Z$ gives $0.990\times12.09=11.97$, overcounting by $2.88$ because the $c$, $b$ and $\tau$ thresholds switch on only above their masses.

### 7. Seven counterterms, one identity, one protected zero

Seven structures in the functional give seven counterterms: $\delta Z_A$; $\delta Z_\psi$ and $\delta m_\psi$; $\delta Z_\Xi$ and $\delta m_\Xi$; $\delta q$; and $\delta\varpi$. The Ward identity $Z_1=Z_2$ gives $\delta q/q=\tfrac12\delta Z_A$, so one divergence is dependent and six are independent — the factor $\tfrac12$ is the field strength's square root at a three-field vertex. The seventh, a photon mass, is not merely absent but **forbidden**: a mass term breaks the local phase symmetry, and the same identity that makes the vacuum polarisation transverse forbids We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

the counterterm that would cancel it. So $\delta m_A^{2}=0$ at every order, and $m_\gamma<3.27\times10^{-47}$ is a test of the protection rather than of a tuning.

## What the Article Does Not Claim

- It does not compute the finite part; the one-loop slot does.
- It does not choose a regulator: the three are equivalent in coefficient and different only in bookkeeping, so none is a physical scale.
- It does not generate a photon mass, a $\theta$ counterterm or an anomaly; the regulator preserves the symmetries that forbid them.

## Five-Sentence Summary

1. The abelian sector has one divergence, the transverse vacuum polarisation, and one counterterm, $Z_3=1-2e^{2}/(3\bar\epsilon)=1-2\pi\alpha_u/(3\pi\bar\epsilon)$.
2. The integral $\int_0^1x(1-x)\mathrm dx=1/6$ times $4e^{2}$ is the whole coefficient, the quadratic divergence cancelling and the logarithm becoming the pole.
3. The exact Ward identity makes $Z_1=Z_2$, so $e_{\mathrm R}=Z_3^{-1/2}e_0$ and the charge is renormalised by the photon field alone.
4. The $\beta$ function is $Z_3$'s residue, $2e^{3}/3$ per unit-charge fermion, $28e^{3}/9$ for the nine species, positive and therefore screening.
5. Nothing is subtracted that the fields slot did not admit, and the numbers that survive are $861.023$, $803.934$ and the constants of the table.

## One-Sentence Version

One transverse vacuum polarisation gives one counterterm $Z_3$, the exact Ward identity cancels the fermionic pair in the charge, and $Z_3$'s residue is the positive one-loop $\beta$ function whose pole sits at $10^{280}$ times the reference scale.

## What This Simplification Omits

- The conventions preamble, the checks list, the notation table and the further reading.

Kept: the transverse polarisation and the $1/6$ coefficient; the divergence's split and power counting; the Ward identity with the tree check, the telescoping argument and the constant table; the counterterm and the shape argument; the $\beta$ derivation, coefficient, sign, scheme-independence and pole; the three regulators with their dictionary and the quadratic piece; and the unsubtracted list with $a=\alpha_u$ and the running numbers.