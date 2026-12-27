# __Black Hole Thermodynamics in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/black-hole-thermodynamics-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

One convention is worth stating at the head, because it is the only place the reduced action enters the dictionary. The temperature and the entropy are $T=\kappa/4\pi^{2}$ and $S=\pi A/2$, the corpus values with $\hbar=1/(2\pi)$ and $G=1$. Their product is $\kappa\,dA/(8\pi G)$, which carries no action and is the geometric coefficient of Bardeen–Carter–Hawking. The familiar pair $T=\kappa/2\pi$, $S=A/4$ is the same pair read in a reduced set whose area unit is $2\pi l_P^{2}$. Compare the product across conventions, never the factors.

**Claim.** The four laws of black hole mechanics are the ordinary laws of thermodynamics applied to the horizon, under the dictionary $\kappa\leftrightarrow T=\kappa/4\pi^{2}$ and $A\leftrightarrow S=\pi A/2$, and the dictionary is consistent rather than merely a translation: the first law holds term by term on the Kerr–Newman family, the Smarr relation follows as the Euler relation of a weighted-homogeneous mass, and the area law is recovered rather than assumed — while the entropy remains a thermodynamic and geometric statement with no microstate count behind it.

**Symbols:** $M$ mass, $J$ angular momentum, $Ϙ$ charge, $a=J/M$; $r_\pm=M\pm\sqrt{M^2-a^2-Ϙ^2}$ the horizon radii, $\mathcal H_{\mathrm{hor}}=r^2-2Mr+a^2+Ϙ^2$ the horizon function, $A=4\pi(r_+^2+a^2)$ the horizon area; $\kappa$ the redshifted surface gravity, $\Omega=a/(r_+^2+a^2)$ the angular velocity, $\Xi=Ϙ r_+/(r_+^2+a^2)$ the electric potential; $S$ entropy, $T$ temperature, $\beta=2\pi/\kappa$ the imaginary-time period; $r_s=2M$ the Schwarzschild radius; $\digamma_{\mathrm{cfm}}$ a constant conformal scaling factor, $\alpha$ its derivative parameter; $\tilde U_{\Psi,\mathrm b}$ a boost rotor with rapidity $\theta_{\mathrm{rap}}$, $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ idempotents, $\tilde\Xi$ the chart's collapse parameter; $\tilde{Ϛ}_\Psi$ a state in the informational sector $\mathbb B_\Psi$, $\mathrm{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. The four laws are thermodynamics, and the dictionary is consistent

None of the four laws is a new physical law: each is a geometric identity about a Killing horizon, and the dictionary $\kappa\leftrightarrow T=\kappa/4\pi^{2}$, $A\leftrightarrow S=\pi A/2$ (in the Planck ratios) makes the geometric quantities satisfy the thermodynamic relations with coefficients that are fixed rather than fitted. The temperature is not derived here: the Hawking article established $T_{\mathrm H}=\kappa/2\pi$ in the Planck ratios, with $\kappa$ the *redshifted* surface gravity — finite at the horizon, the limit of $a(r)\sqrt f$ for the static observer — and for Schwarzschild, with $\kappa=1/(4M)$ and $r_s=2M$, $T_{\mathrm H}=1/(8\pi M)$. The framework content inherited is the parent's: the horizon-generating flow is the modular flow, with modular Hamiltonian $H_{\mathrm{modular}}=-\log\tilde{Ϛ}_\Psi$.

### 2. The entropy is the area, and the coefficient is fixed

The entropy is $S=\pi A/2$ in the Planck ratios; for Schwarzschild $A=16\pi M^{2}$ and $S=8\pi^{2}M^{2}$, and for Kerr–Newman $A=4\pi(r_+^{2}+a^{2})$. Why area and not volume, in five steps: a state function must be determined by the state, and the no-hair theorem fixes the state to $(M,J,Ϙ)$, of which the area $A(M,J,Ϙ)$ is a function while the interior has no such determination; the first law's geometric conjugate to $\kappa$ is $\delta A$, since the pairing is $(\kappa/8\pi)dA$; dimensions leave no other choice, the only dimensionless combination linear in the horizon's own geometry being the area itself, $A$; the Euclidean section localises the entropy at the horizon, the Euclidean time circle shrinking to a point on a codimension-two locus; and the area is the monotone quantity, since the classical area theorem makes $A$ non-decreasing and the generalised second law requires $S_{BH}$ to be the one that never decreases. The area law is thus forced by the thermodynamics, not fitted to it, and a volume law fails at the first step. The coefficient is fixed too: with $T=\kappa/4\pi^{2}$ and $S=\pi A/2$, $T\,dS=(\kappa/4\pi^{2})(\pi\,dA/2)=(\kappa/8\pi)dA$, exactly the geometric area term of Bardeen–Carter–Hawking; conversely the first law determines $S$ up to an additive constant, and the constant is fixed. And the entropy here is not a state count: it is obtained from the first law and the Euclidean action, not by counting microstates, and it must not be conflated with the informational sector's von Neumann functional $S(\tilde{Ϛ}_\Psi)=-2\mathrm{Sc}(\tilde{Ϛ}_\Psi\log\tilde{Ϛ}_\Psi)$.

### 3. The boundary datum: rate and measure

A static observer near a non-extremal Killing horizon is related to the horizon's generator by a boost whose rapidity diverges: with $\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}})=e^{\theta_{\mathrm{rap}}/2}\tilde\Pi_{\mathrm{id},++}+e^{-\tilde\Xi/2}\tilde\Pi_{\mathrm{id},--}$, the component along $\tilde\Pi_{\mathrm{id},--}$ vanishes and the one along $\tilde\Pi_{\mathrm{id},++}$ diverges, so the rotor has no limit — but the renormalised rotor does, $e^{-\tilde\Xi/2}\tilde U_{\Psi,\mathrm b}\to\tilde\Pi_{\mathrm{id},++}$ as $\tilde\Xi\to\infty$, a Hermitian idempotent on the zero-divisor cone. So the horizon is the boundary of the polar chart and not a value of the word: no finite Lorentz transformation is null, and the limit is an N-null element. The datum has two pieces: the rate, which is the surface gravity — the rapidity grows along the orbit at the proper rate $a$, its redshifted value at the horizon is $\kappa$, and the imaginary-time period is $\beta=2\pi/\kappa$ — and the measure, which is the area $A$ of the cross-section, the transverse measure of the codimension-two locus where the time circle shrinks. Hence $T=1/(2\pi\beta)=\kappa/4\pi^{2}$ and $S=\pi A/2$, with the coefficient fixed by the Euclidean action and not by the collapse; and the collapse explains why the entropy is an area, being codimension two, but not why the coefficient is $\pi/2$ — the number $1/4$ of the reduced set, times the $2\pi$ that the corpus's area unit carries. The boundary: the horizon is not an element of $\mathbb B$ — the algebra contains the boost at every finite rapidity and the null idempotent as a boundary value, but not the horizon's metric, its area or its entropy.

### 4. The first law, term by term, and the Smarr relation by scaling

The first law is $dM=(\kappa/8\pi)dA+\Omega\,dJ+\Xi\,dϘ$, equivalently $dM=T\,dS+\Omega\,dJ+\Xi\,dϘ$, and on the Kerr–Newman family with $\kappa=(r_+-r_-)/(2(r_+^{2}+a^{2}))$ it is equivalent to three derivative identities, $\partial A/\partial M=8\pi/\kappa$, $\partial A/\partial J=-8\pi\Omega/\kappa$ and $\partial A/\partial Ϙ=-8\pi\Xi/\kappa$, all verified symbolically on the general family and separately on Schwarzschild, Reissner–Nordström and Kerr. A numerical spot check at $M=1$, $J=0.5$, $Ϙ=0.3$, where $M^{2}-a^{2}-Ϙ^{2}=0.66>0$ and the horizon exists:

| Quantity | Value |
| --- | --- |
| $A$ | $44.4197\ldots$ |
| $\kappa$ | $0.229830\ldots$ |
| $\Omega$ | $0.141450\ldots$ |
| $\Xi$ | $0.153819\ldots$ |
| $T=\kappa/4\pi^{2}$ | $0.00582166\ldots$ |
| $S=\pi A/2$ | $69.7743\ldots$ |

At that point the three central-difference combinations $(\kappa/8\pi)\partial A/\partial M-1$, $(\kappa/8\pi)\partial A/\partial J+\Omega$ and $(\kappa/8\pi)\partial A/\partial Ϙ+\Xi$ vanish to the accuracy of the differences. The Smarr relation $M=2TS+2\Omega J+\Xi Ϙ=\kappa A/(4\pi)+2\Omega J+\Xi Ϙ$ is not an independent law but the Euler relation for a weighted-homogeneous mass: under $g_{\imath\jmath}\to\digamma_{\mathrm{cfm}}^{2}g_{\imath\jmath}$ the family maps $(M,J,Ϙ)\to(\digamma_{\mathrm{cfm}}M,\digamma_{\mathrm{cfm}}^{2}J,\digamma_{\mathrm{cfm}}Ϙ)$, with $r_+\to\digamma_{\mathrm{cfm}}r_+$, $A\to\digamma_{\mathrm{cfm}}^{2}A$, $S\to\digamma_{\mathrm{cfm}}^{2}S$, $\kappa\to\kappa/\digamma_{\mathrm{cfm}}$, $T\to T/\digamma_{\mathrm{cfm}}$, $\Omega\to\Omega/\digamma_{\mathrm{cfm}}$ and $\Xi\to\Xi$, each verified symbolically. Differentiating $M(\digamma_{\mathrm{cfm}}^{2}S,\digamma_{\mathrm{cfm}}^{2}J,\digamma_{\mathrm{cfm}}Ϙ)=\digamma_{\mathrm{cfm}}M(S,J,Ϙ)$ at unit scale gives $2S\,\partial M/\partial S+2J\,\partial M/\partial J+Ϙ\,\partial M/\partial Ϙ=M$, and the first law supplies $T=\partial M/\partial S$, $\Omega=\partial M/\partial J$, $\Xi=\partial M/\partial Ϙ$.

### 5. What the parent's temperature closes, and what is not claimed

The Smarr relation is where the parent's temperature is used a second time and where the area law is recovered rather than assumed: for Schwarzschild the parent gives $T=1/(16\pi^{2}M)$, Smarr gives $S=M/(2T)=8\pi^{2}M^{2}=\pi A/2$ independently of the Euclidean computation, and equivalently integrating $dS=dM/T$ gives $S=8\pi^{2}M^{2}$ plus a constant that Smarr fixes to zero. What is not claimed: no microscopic counting — $S=\pi A/2$ is thermodynamic and geometric here, the framework supplies no microstate count and no horizon Hilbert space; and the framework houses the effect rather than producing it, carrying the four-vector charges whose horizon values enter the first law.

## What the Article Does Not Claim

It does not derive the Hawking temperature: it takes the parent's result as input. It does not count microstates: no horizon Hilbert space exists in the framework. It does not identify the Bekenstein–Hawking entropy with the informational sector's von Neumann functional. It does not claim the entropy coefficient comes from the algebra: the algebra's collapse explains the area, not the coefficient, which is fixed by the Euclidean action. It does not claim the horizon is an element of the algebra: it is a boundary value. It does not claim the Smarr relation is an independent law: it is an Euler relation. It does not claim the four laws are new physics.

## Five-Sentence Summary

1. The four laws of black hole mechanics are ordinary thermodynamics applied to a Killing horizon under the dictionary $\kappa\leftrightarrow T=\kappa/4\pi^{2}$ and $A\leftrightarrow S=\pi A/2$.
2. The entropy is the area, forced by the state-function, conjugate, dimensional, Euclidean and monotonicity arguments, and its coefficient is fixed by the first law.
3. The horizon's boundary datum has a rate, the surface gravity with $\beta=2\pi/\kappa$, and a measure, the codimension-two area.
4. The first law holds term by term on Kerr–Newman, including at $M=1$, $J=0.5$, $Ϙ=0.3$, and the Smarr relation follows from the family's scaling with weights two, two and one.
5. Schwarzschild then recovers $S=\pi A/2$ from Smarr alone, and no microstate count is claimed anywhere.

## One-Sentence Version

The four laws of black hole mechanics are ordinary thermodynamics on the horizon, consistent under $T=\kappa/4\pi^{2}$ and $S=\pi A/2$, with the area forced and the coefficient fixed, and with no microstate count behind the entropy.

## What This Simplification Omits

- The full unit conventions; the beyond-asymptotically-flat discussion; the detailed sign-convention argument; the summary and further reading.

Kept: the claim; the symbol list; the dictionary and the imported temperature with both formulas; the five reasons for area and the coefficient argument; the boundary-datum collapse with its rotor formulas; the first law, the three derivative identities, the spot-check table and its vanishing combinations; the Smarr scaling with all weights; the Schwarzschild recovery; every non-claim.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. Here the declared axis is the axis of the horizon's normal, which is null, and the projection read is the side of the horizon. The two future rays along that axis are the N-null elements $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r})$, with vanishing natural norm; the Killing field that generates the horizon is null on it and its spatial part is the declared axis, so the future null normal is one of the two rays, and the side of the horizon is the choice of ray. The identity is derived in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names_simplified.html).

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
