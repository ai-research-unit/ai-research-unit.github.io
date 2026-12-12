# __Curved-Spacetime KMS and Modular Flow (simplified)__

----> <a href="../articles_physics/curved-spacetime-kms-and-modular-flow.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** On a Killing horizon the KMS condition carries one number for the flow and a function of position for the observers, related by the redshift factor — $\beta(x)=\beta_H\ell(x)$, with $\beta_H=2\pi/\kappa_\omega=2\pi/\kappa$ the flow's inverse temperature and $\ell(x)$ the lapse — and this covariant bookkeeping is all the article adds: the geometry is imported, the intrinsic imaginary time is the corpus's one substantive contribution, and the local temperature diverges at the horizon rather than staying finite.

**Symbols:** $\beta$ the inverse temperature, a time ($\beta=1/(2\pi T)$, with $\beta$ the imaginary-time circumference in the length coordinate), $\beta_H$ the flow's value on the horizon, $\beta(x)$ the observer's local value; $\ell(x)=d\tau_{\mathrm{proper}}/dr'_t$ the lapse, $\tau_{\mathrm{proper}}$ proper time, $r'_t=t$ the Killing time coordinate; $\kappa$ the surface gravity in the acceleration normalisation, $\kappa_\omega=\kappa$ in the frequency normalisation; $s$ the modular parameter, $H_{\mathrm{modular}}=-\log\mathcal M_{\mathrm{mod}}$ the modular Hamiltonian, $\mathcal M_{\mathrm{mod}}$ the modular operator, $\mathrm{Sc}$ the scalar part, $Z$ the partition function, $\omega_\beta$ the thermal state; $F_{AB}$ a thermal correlation function, $\alpha_{t'}$ the time-translation automorphism group; $T$ temperature, $T_H$ the horizon temperature, $T(x)$ the local one; $r_s=2GM$ the horizon radius, $M$ mass, $G$ Newton's constant; $\delta_{\imath\jmath}$ the flat array; $\mathbb B_\Phi$ the material sector, $\mathbb B_\Psi$ the informational sector.

Throughout, the boost factor $\tilde U_{\Psi,\mathrm b}$ is the rotor of the rapidity $\theta_{\mathrm{rap}}$, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$, with $\vec u_{\mathrm{rap}}$ its direction.

## The Load-Bearing Ideas

### 1. Two widths, and why there are two

The KMS condition says thermal correlation functions extend analytically to a strip whose width is the inverse temperature: with $F_{AB}(t')=\omega_\beta(A\alpha_{t'}(B))$, $F_{AB}$ is analytic in $0<\mathrm{Im}\,t'<\beta$ and $F_{AB}(t'+i\beta)=F_{BA}(-t')$, where the corpus's $\beta=1/(2\pi T)$ is a time and $\beta$ the imaginary-time circumference, a length. The width belongs to the flow that generates the time translations and the temperature belongs to the observer who measures it, and on a horizon these are not the same object: the flow's width is set by the horizon's Killing field and normalised once; the observer's is measured in proper time, and the ratio of proper time to Killing time is the lapse, so the observer's local temperature is the flow's divided by the lapse, $\beta(x)=\beta_H\ell(x)$. The two displays are one statement, and it is Tolman's law.

### 2. The lapse is a scalar, not a metric coefficient

The lapse is a scalar function of the event and never appears here as a metric coefficient: $\ell(x)=d\tau_{\mathrm{proper}}/dr'_t$ with $\ell\to0$ at the horizon and $\ell\to1$ at infinity. The corpus writes its metric as $\delta_{\imath\jmath}$ with every coefficient $+1$, and a horizon is not a coefficient of that metric — it is a surface on which the imported geometry's lapse vanishes, so every display in the article is a relation among scalars. Why the lapse and not the light speed: in a medium the local complex structure supplies the scale $c$ and Tolman's law ties the temperature to it, but on a horizon the light speed is the vacuum's and constant, and the scale that varies is the lapse.

### 3. The modular flow: parameter, generator, period

The modular parameter and the Killing time differ by a constant, and the constant is the flow's inverse temperature: the Bisognano–Wichmann theorem, as the corpus states it, gives $2\pi s=\kappa_\omega r'_t$, equivalently $s=r'_t/\beta_H$ — and it is the boost by rapidity $\theta_{\mathrm{rap}}=2\pi s$, so the modular parameter *is* a rapidity of the boost flow, with $\beta_H$ the inverse temperature and not a velocity — with $\beta_H=2\pi/\kappa_\omega=2\pi/\kappa$ — so one unit of the modular parameter is one turn of the thermal circle. The generator is Hermitian and informational: $H_{\mathrm{modular}}=-\log\mathcal M_{\mathrm{mod}}$ lies in $\mathbb B_\Psi$, because $\mathcal M_{\mathrm{mod}}$ is positive, and the state is $\omega_\beta(\cdot)=2\mathrm{Sc}(e^{-\beta_HH_{\mathrm{modular}}}\cdot)/Z$ with $Z=2\mathrm{Sc}\,e^{-\beta_HH_{\mathrm{modular}}}$ — the statement that the KMS condition and the Gibbs form are the same condition under $\beta\mapsto\beta_H$. Two sectors, one generator: the flow's generator is Hermitian and therefore informational, while the imaginary-time direction in which the strip extends is the material sector's own. The periodic identification is $r'_t\sim r'_t+i\beta_H$ with $\beta_H=1/(2\pi T_H)$, so the covariant bookkeeping costs exactly one thing: the number that was constant in flat space is evaluated at the horizon's temperature.

### 4. The horizon limit, and the numbers

With $\beta(x)=\beta_H\ell(x)$ and $\ell\to0$, $\lim_{x\to\mathrm{horizon}}\beta(x)=0$ and $\lim_{x\to\mathrm{horizon}}T(x)=\infty$; the divergence is real and is the statement that no static observer sits on a horizon, the required acceleration growing without bound and the Unruh temperature of that acceleration with it, while what stays finite is the flow's $\beta_H$. Checked on the Schwarzschild lapse with radii in $r_s$, $\ell(r)=\sqrt{1-r_s/r}$:

| $r/r_s$ | $\ell(r)$ | $\beta(r)/\beta_H$ | $T(r)/T_H$ |
| --- | --- | --- | --- |
| $1.05$ | $0.218\,217\,89$ | $0.218\,217\,89$ | $4.582\,575\,69$ |
| $1.10$ | $0.301\,511\,34$ | $0.301\,511\,34$ | $3.316\,624\,79$ |
| $2.00$ | $0.707\,106\,78$ | $0.707\,106\,78$ | $1.414\,213\,56$ |
| $10.00$ | $0.948\,683\,30$ | $0.948\,683\,30$ | $1.054\,092\,55$ |

The third column is the second by construction and the fourth is its reciprocal; the check that matters is that the product $\beta(r)T(r)$ equals $\beta_HT_H$ at every radius, which it does to every digit printed. The Euclidean reading, quoted rather than re-derived: $8\pi GM=2\pi/\kappa=2\pi/\kappa_\omega=\beta_H=4\pi r_s$, so the regularity of the Euclidean section and the KMS periodicity of the horizon flow are the same statement.

### 5. What the corpus supplies, what it imports, and where it stops

Supplied, four spellings: the width is a function, written with the flat symbol but bearing an argument; the lapse is a scalar and not a coefficient, so every relation is among scalars; the generator is Hermitian and informational while the strip's imaginary direction is the material sector's; and the modular parameter is a Killing time divided by a width, $s=r'_t/\beta_H$, a ratio of two lengths. Imported: the geometry — the metric, the surface gravity, the horizon and the collapse are general relativity's, and the algebra carries only the local tangent structure at each point. Not imported: the thermal statement, since the material sector's imaginary time is intrinsic and the KMS continuation is not an analytic trick performed on a real time; that is the corpus's one substantive contribution here, and it is inherited. Nothing in the algebra selects a surface gravity, a lapse profile or a horizon: those are data of the imported geometry. And the bookkeeping needs a Killing flow, so it works on a horizon and on a wedge and not on a general region, since $\beta(x)$ is defined by comparing proper time with the parameter of a one-parameter symmetry group; inside the horizon no static observer exists and the lapse becomes imaginary, which is why the horizon temperature is a property of the flow and not of a place. Three quantities agree: $\kappa r_s=(1/4GM)r_s=\frac12$, $\kappa_\omega r_s=(1/2r_s)r_s=\frac12$, and $\beta_H=4\pi r_s$, matching the Euclidean period $8\pi GM=8\pi\cdot\frac12=4\pi$ to every digit.

## What the Article Does Not Claim

It does not claim the framework derives the metric, the horizon or the surface gravity. It does not claim the local temperature is finite at the horizon: it is not, and the divergence is physical. It does not claim the modular flow of an arbitrary region is a boost: a Killing flow is needed. It does not claim $\beta(x)$ is universal: it is $\beta_H$ times the imported lapse. It does not claim new physics: the separation is didactic, and nothing new is predicted. It does not claim the algebra fixes $\kappa_\omega$. It does not claim the lapse is a metric coefficient.

## Five-Sentence Summary

1. The KMS width belongs to the flow and the temperature to the observer, and on a horizon they differ by the lapse, $\beta(x)=\beta_H\ell(x)$.
2. The lapse is a scalar that vanishes at the horizon and tends to one at infinity, not a coefficient of the corpus's flat array.
3. The modular parameter is the Killing time in units of the flow's width, $s=r'_t/\beta_H$ with $\beta_H=2\pi/\kappa_\omega=2\pi/\kappa$, and the generator is Hermitian in the informational sector.
4. At the horizon $\beta(x)\to0$ and $T(x)\to\infty$, as the printed Schwarzschild table shows, while $\beta(r)T(r)=\beta_HT_H$ throughout and the Euclidean period agrees with $\beta_H$.
5. The corpus supplies the spellings and its intrinsic imaginary time, imports the geometry, and derives no surface gravity.

## One-Sentence Version

The covariant KMS bookkeeping on a horizon is one number for the flow and the same number times the lapse for each observer, with the geometry imported and the local temperature diverging where the lapse vanishes.

## What This Simplification Omits

- The Bisognano–Wichmann, Unruh and Hawking derivations it cites; the discussion of crossing the horizon; the notation summary and further reading.

Kept: the claim; the symbol list; the two widths and Tolman's law; the lapse's status and the light-speed contrast; the modular parameter, generator, Gibbs form and periodicity; the horizon limit, the full table and the Euclidean identity; supplies, imports and the wedge restriction; the three agreeing quantities; every non-claim.
