# __The Current Algebra of Electrodynamics: The Vector, the Axial, and the Charge in the Polar Chart (simplified)__

----> <a href="../articles_physics/the-current-algebra-of-electrodynamics-the-vector-the-axial-and-the-charge-in-the-polar-chart.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The abelian charges commute, so the algebra is trivial at the charge level, while the current level carries the Schwinger term and the axial anomaly: $[Q,Q']=0$, $[j_0(\vec x),j_k(\vec y)]=i\partial_k\delta^{3}(\vec x-\vec y)+\text{the Schwinger term}$, and $\rho_Q=e\,\psi^{\natural}\psi$. The c-number fixes the representation, the axial current closes on the same algebra with an anomalous divergence, and the polar chart writes the charge density as the amplitude squared.

## The Load-Bearing Ideas

### 1. The two levels, and why the charges commute

The canonical brackets bracket fields, but a current is a bilinear, and a quadratic map turns a commutator into a sum of anticommutators; the current algebra is therefore a different object, the only place the quadratic structure is visible in the abelian case.

| level | the object | its bracket | what fixes the bracket |
|---|---|---|---|
| charge | $Q=\int\mathrm d^{3}x\,j_0(\vec x)$ | $[Q,Q']=0$ | abelian group; the contact term is a total divergence |
| density | $j_0(\vec x)=e\,n(\vec x)$ | $[j_0(\vec x),j_0(\vec y)]=0$ for $(\vec x-\vec y)^2>0$ | locality; the bilinear is neutral |
| vector current | $j_k(\vec x)=e\,n v_k$ | $[j_0,j_k]=i\partial_k\delta^3+S_k\delta^3$ | canonical normalisation; $S_k$ is the Schwinger term |
| axial current | $j^{5}_k(\vec x)$ | the same form, with $S^{5}_k$ | the triangle, which fixes $S^{5}_k$ and cannot remove it |

The commutativity is an integration: $[Q,Q']=\int\mathrm d^3x\int\mathrm d^3y\,[j_0(\vec x),j'_0(\vec y)]$ is supported on the light cone, vanishes at equal times for $\vec x\neq\vec y$, and collapses to a contact term that for the abelian current is a total spatial divergence, whose integral is a surface term at infinity. Locality and conservation, not the group beyond its being abelian, give $[Q,Q']=0$.

### 2. Superselection and the charge's expression

If a local operator shifts the charge by $q_\mathcal O$, then $\langle q'|[Q,\mathcal O]|q\rangle=(q'-q)\langle q'|\mathcal O|q\rangle=q_\mathcal O\langle q'|\mathcal O|q\rangle$, so $\langle q'|\mathcal O|q\rangle$ vanishes unless $q'=q+q_\mathcal O$: the Hilbert space splits into sectors no local operator connects. As an operator the charge is the number weighted by the charges,

$$
Q=2\pi e\sum_f Q_f\int\mathrm d^{3}x\,\psi_f^{\dagger}\psi_f ,
$$

with the $2\pi$ the one-quantum conversion, so the eigenvalues are integer multiples of $e Q_f$. For copper $n=5.65\times10^{-75}$ gives $\rho_Q=en=3.41\times10^{-2}\times5.65\times10^{-75}=1.93\times10^{-76}$, the number density being $\psi^{\natural}\psi=n$.

### 3. The vector current and the Schwinger term

The equal-time commutator is $[j_0(\vec x),j_k(\vec y)]=i\partial_k\delta^3(\vec x-\vec y)+\text{a c-number}$. The derivative term is classical: the density generates the current's divergence, the derivative is forced by the index count, and its coefficient is the canonical normalisation. The c-number is the Schwinger term, a central extension that shifts no operator and changes no equation of motion yet changes the representation, because a central charge fixes the two-point function's short-distance behaviour. Integrating over $\vec x$ gives $[Q,j_k(\vec y)]=S_k(\vec y)$, but the current is neutral and gauge invariant — the charge shifts $\varsigma\mapsto\varsigma+e\chi$, and $j_k$ is built from $\partial_k\varsigma-e A_k$, which that shift does not move — so $[Q,j_k]=0$ and the regulated vector coefficient vanishes. The derivative term survives: density and current do not commute at coincident points even though their integrated charges do.

| setting | the c-number $S_k$ | status |
|---|---|---|
| $3+1$ vector, regulated | $0$ | a removable contact term; $[Q,j_k]=0$ |
| $3+1$ axial | $\propto e^{2}\epsilon_{0kji}\partial_jA_i$ | fixed by the triangle; the regulator cannot remove it |
| $1+1$ vector (Schwinger model) | $e^{2}/\pi$ | a genuine central charge, $c=1$; the photon acquires the mass $e/\sqrt{\pi}$ |

### 4. The axial current and its anomaly

The axial current obeys the same equal-time algebra, with the same Schwinger term, and its divergence is the anomaly:

$$
\partial_{\imath} j^{5}_{\imath}=\frac{\alpha_u}{2}F\tilde F+2m\bar\psi i\mathsf{V}_{\mathrm{vol}}\psi .
$$

With $e^{2}=\alpha_u$ the anomaly coefficient is $\alpha_u/2=1/(861.023\times2)=5.81\times10^{-4}$, loop-suppressed, dimensionless and the model's only anomaly because one species sums against nothing. The mass coefficient $2m$ is a frequency: for the electron $2m_e=3.34\times10^{-23}$. The algebra ties the pseudoscalar to the scalar condensate — with $P=\bar\psi i\mathsf{V}_{\mathrm{vol}}\psi$, $\delta P=2i2\pi\alpha_u\bar\psi\psi$, so $[Q_5,P]=2i\bar\psi\psi$ — and Goldberger–Treiman $g_Am_N=f_\pi g_{\pi NN}$ illustrates it: $1.27\times3.068\times10^{-20}=3.895\times10^{-20}$ against $3.010\times10^{-21}\times4.313\times10^{-22}$, about two per cent. The vector charge commutes with the axial current, $[Q,j^{5}_{\imath}]=0$, and the anomaly shifts the divergence by a fixed multiple of $F\tilde F$ without changing any commutator.

### 5. The axial Gordon companion: the two slots exchanged

**The vector and axial currents differ structurally, not just by a coefficient**, and the difference is one sign. In momentum space, with average $(p+p_2)/2$ and transfer $p_2-p$, the vector Gordon identity puts the **average in the convection slot** and the **transfer in the spin slot**: convection is what the two momenta agree about, spin what they disagree about. The axial companion puts them the **other way round** — transfer in convection, average in spin.

**Why, without an extra fact.** The axial vertex is a *real* action: $(ie_{\imath})\cdot(-i)=e_{\imath}$, so it carries no $i$. The chirality basis operator then exchanges the value, and exchanging the value **reverses the weight part and leaves the bivector part alone** (the units $\vec e_x,\vec e_y$ exchange the value; their products $\pm e_t,\pm\vec e_z$ keep it). Convection is the weight part, spin the bivector part; so the operator puts a minus on one and not the other, and the slot exchange is that asymmetry read as a sign.

### 6. The polar chart

$$
\rho_Q=e\,\psi^{\natural}\psi=e\,n,
\qquad
\vec j_Q=e\,n\,\vec v,
\qquad
\vec v=\frac{\nabla\varsigma-e\vec A}{m}.
$$

With $\psi=\sqrt{n}\,U$, $U=e^{2\pi i\varsigma}$ in the abelian case, the charge density is the amplitude squared and the current is density times velocity; the velocity is the gauge-invariant phase gradient. It is a vector of the base — one tangent vector at each point — while $U^{\natural}\partial_{\imath} U$ is an algebra element and a connection rather than a velocity; the two coincide up to $2\pi i$ in the abelian case because a $U(1)$ connection is a pure gradient. Under $\varsigma\mapsto\varsigma+e\chi$ and $A_{\imath}\mapsto A_{\imath}+\partial_{\imath}\chi$ the combination moves by $e\partial_{\imath}\chi-e\partial_{\imath}\chi=0$, so velocity is gauge invariant and phase is not; a closed loop encloses $2\pi$ per flux quantum $1/e$, which is $1/e=29.3$.

### 7. The chart's bracket and a worked flow

The phase and number are conjugate, $[\varsigma(\vec x),n(\vec y)]=\frac{i}{2\pi}\delta^3(\vec x-\vec y)$, and integrating against the charge gives $[Q,\varsigma(\vec y)]=-ie$, so the charge shifts the phase by $e$. The density's commutator with the current follows from the same bracket, $[n(\vec x),j_k(\vec y)]=n(\vec y)\partial_{y,k}[n(\vec x),\varsigma(\vec y)]/m$, a total derivative of a delta that integrates to zero — the abelian algebra reproduced by the chart. With $n=5.65\times10^{-75}$ and $v=3.34\times10^{-12}$, $j=e nv=2.60\times10^{-122}$; with the phase frozen $\vec j=-(e^2n/m)\vec A$, so $\nabla^2\vec B=(e^2n/m)\vec B$ and $\lambda=c/\omega_p=4.44\times10^{26}$.

### 8. Zitterbewegung, and what the sector split does not explain

The trembling is the interference of the $\pm$-frequency branches: angular frequency $2m=3.34\times10^{-23}$ and amplitude $1/(2m)=2.99\times10^{22}$ for the electron, the reduced constant adding the $2\pi$ when the phase is read as an angle. The frequency is twice the rest-energy phase's rate because the trembling phase is the **square** of the evolution phase. The spin term of the Gordon split is the current this trembling contributes. What fails is the identification of the $\pm$-energy parts with the two sectors: the energy sign comes from a right-multiplication and the sector from a conjugation, so they cut the space differently. A relation of scale and phase survives; an identity does not.

## What the Article Does Not Claim

- It does not construct the non-abelian algebra, where structure constants make the charges non-commuting.
- It does not break the axial symmetry spontaneously: the non-conservation is the anomaly's, not a Goldstone's.
- It does not compute the Schwinger coefficient from first principles; the coefficient is the vacuum polarisation's.
- It does not treat the pion: the model has one species, and Goldberger–Treiman is an illustration.
- It does not make the regulated $3+1$ vector algebra centrally extended.

## Five-Sentence Summary

1. The abelian charges commute and are superselected, with $\langle q'|\mathcal O|q\rangle\propto\delta_{q',q+q_\mathcal O}$.
2. The current algebra is not trivial: the equal-time commutator carries the derivative term and the Schwinger term, a c-number central extension.
3. In the regulated vector case the coefficient vanishes because the current is neutral, so $[Q,j_k]=0$ while the local derivative term survives.
4. The axial current closes with the anomaly $\alpha_u F\tilde F/2+2m\bar\psi i\mathsf{V}_{\mathrm{vol}}\psi$, whose coefficient is $\alpha_u/2=5.81\times10^{-4}$.
5. The polar chart writes $\rho_Q=e n$ and $\vec j_Q=e n\vec v$, and its bracket reproduces the algebra.

## One-Sentence Version

The abelian charges commute and are superselected, the current commutator carries a Schwinger term whose regulated vector coefficient vanishes, the axial current closes with an anomaly of coefficient $\alpha_u/2$, and the polar chart writes the charge as $e n$.

## What This Simplification Omits

- The non-abelian construction, the full proofs of the commutator's support, the anomaly's loop computation, the fluid's base-valued-versus-internal discussion in full, the second chart check, the checks list, the summary of notation, the summary, and the further reading.

Kept: the boxed algebra; the two-level table and the integration proof of $[Q,Q']=0$; superselection and the charge expression with the copper density; the vector commutator with the derivative and Schwinger terms; the three-setting table with $0$, the axial coefficient and $e^{2}/\pi$; the axial divergence, $\alpha_u/2=5.81\times10^{-4}$, $2m_e=3.34\times10^{-23}$ and Goldberger–Treiman; the axial Gordon companion with the two slots exchanged and the weight/bivector reason; the polar chart with $\rho_Q$, $\vec j_Q$ and gauge invariance; and the phase bracket, the $2.60\times10^{-122}$ current and $\lambda=4.44\times10^{26}$.
