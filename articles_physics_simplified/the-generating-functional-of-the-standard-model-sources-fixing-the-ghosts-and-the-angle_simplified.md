# __The Generating Functional of the Standard Model: Sources, Fixing, the Ghosts and the Angle (simplified)__

----> <a href="../articles_physics/the-generating-functional-of-the-standard-model-sources-fixing-the-ghosts-and-the-angle.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Standard Model's generating functional is one integral over four carriers — the twelve gauge fields, the one real scalar, the twenty-four chiral slots and the twelve ghosts — with a source on each; the fixing is where the model makes a choice, the ghosts are what that choice forces, and the angle is a phase per winding sector that no source can probe.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## The Load-Bearing Ideas

### 1. The roster follows the content, not convenience

| source | on | why it is that object |
|---|---|---|
| $J_{A}$ | twelve gauge fields, 48 components | the connection is an algebra element; its source is one too |
| $J_{H}$ | the scalar doublet, four real components | written in $R_\xi$, so the Goldstones are in the integral and must be in the roster; the one-point function probes $v/\sqrt2\neq0$ |
| $J_{\psi},\bar J_{\bar\psi}$ | twenty-four chiral slots | chiral and not vector-like, or the correlators the anomaly is about are lost |
| $J_{c},\bar J_{\bar c}$ | twelve ghosts | one per generator: eight for the colour octet, four for the electroweak factor, twelve in all |

The forty-nine rows are not the roster: four carriers give four sources, and the rows are what their derivatives generate.

Four real scalar components rather than one is a decision about which form of the theory the integral is written in. The unitary-gauge density has one real scalar; the covariant form has the doublet's four — the physical $H$ and the three Goldstones the fixing keeps and the longitudinal vectors absorb only in the unitary limit. A roster with one scalar slot would drop the three fields that carry the $\zeta$-dependence, and with them the Ward identity the rest of the article uses. The gauge fields are counted at four components for the same reason.

The trap to avoid is adding the two numbers: $47+2=49$ rows and four carriers are counts of different things, which is what the census's three confirmations exist to keep apart.

### 2. The fixing is the model's choice

$$
G_{a}=\sum_{\imath}\frac{\partial W_{a,\imath}}{\partial R_{\imath}}-\zeta M_{W}\xi_{a},
\qquad
G_{Z}=\sum_{\imath}\frac{\partial Z_{\imath}}{\partial R_{\imath}}-\zeta M_{Z}\xi_{0}.
$$

Unitary gauge is $\zeta\to\infty$: the Goldstones and ghosts disappear, and the propagator grows like $p^{2}/M^{2}$, so loops stop being renormalisable by power counting. $R_{\xi}$ keeps them, every propagator falls like $1/p^{2}$, and the $\zeta$-pole at $p^{2}=\zeta M^{2}$ is shared by the Goldstone and the ghost — the same $\zeta M^{2}$, because they are the two halves of one Jacobian. At $\zeta=1$ the pole coincides with the physical one and the cancellation is a cancellation of residues.

The two gauges cost different things, and the choice is a choice. Unitary gauge deletes the Goldstone and ghost determinants and pays with a propagator growing like $p^{2}/M^{2}$, so a loop integral stops being renormalisable by power counting. $R_\xi$ keeps every propagator falling like $1/p^{2}$ and moves the price into a shared pole. At $\zeta\to0$ the condition is the Landau-type one and the Goldstones are massless, their poles on top of the transverse ones; at $\zeta\to\infty$ they are frozen at $\zeta M$ and the gauge is the unitary one. And the QCD fixing is independent of the electroweak one, one parameter and no Goldstone because $\mathrm{SU}(3)_{c}$ is unbroken.

### 3. The ghosts are the Jacobian written as a field

The Faddeev–Popov identity inserts unity and leaves $\det(\partial G/\partial\alpha)$; writing it as a Grassmann integral is what puts twelve ghosts in the action. Their number is the group's dimension, their masses are $\zeta$-dependent, and dropping them gives a $\zeta$-dependent answer rather than a gauge-invariant one.

The count is $8+4=12$ on $\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)$ and not on the broken group: the fixing is imposed before the breaking, which is why the electroweak part contributes four pairs and not the two that $\mathrm{SU}(3)_{c}\times\mathrm{U}(1)_{\mathrm{em}}$ would give. A ghost count taken after the breaking would be ten, and the two eaten Goldstones would be missing from exactly the place their cancellation is needed.

### 4. The angle is a phase, and here it cannot be rotated away

$$
\theta_{\mathrm{QCD}}=\theta n,\qquad n=\frac{g_{s}^{2}}{32\pi^{2}}\int F\tilde F\in\mathbb Z .
$$

Periodic in $\theta$ with period $2\pi$, $CP$-odd, with a susceptibility $\chi_{t}=\partial^{2}E/\partial\theta^{2}$. Above $M_{\mathrm{VR}}$ the analogous angle is removed by a chiral rotation of the sixteen; here the rotation that would remove it is the axial $\mathrm{U}(1)_{A}$ and it is anomalous, so the angle moves together with the measure. The failure of the removal *is* the axial anomaly, read as a statement about a parameter.

It is also the only entry in the nineteen whose value is fixed by a measurement of $CP$ violation rather than by a cross section, and the only one whose smallness the theory does not explain. That is a statement about the list: the nineteen are not nineteen of a kind.

### 5. The angle's arithmetic

$F\tilde F=\partial_{\imath} K_{\imath}$ is a total derivative, so the operator adds no local dynamics and its integral is a surface term. Large gauge invariance forces the integral to be $32\pi^{2}n/g_{s}^{2}$ with $n\in\mathbb Z$, so $\theta$ is literally an angle with period $2\pi$.

The axial rotation is anomalous and moves $\theta$ while rotating the mass matrix, so the invariant is $\bar\theta=\theta+\arg\det M_{q}$, and quoting $\theta$ alone quotes half of one number. Above $M_{\mathrm{VR}}$ the same rotation is a symmetry and the primordial angle is removed outright; below, it moves into the mass matrix and back.

Three checks: $\theta$ is periodic, $\theta$ does not run (a dimensionless coefficient of a dimension-four total derivative), and $\theta\to-\theta$ under $CP$ so its observable is an electric dipole moment.

The density is a divergence of a Chern–Simons current, $F\tilde F=\partial_{\imath}K_{\imath}$ with $K_{\imath}=2\sum_{\jmath,\rho,\sigma}\sum_a\epsilon_{\imath\jmath\rho\sigma}(A_{a,\jmath}\partial_{\rho}A_{a,\sigma}+\tfrac23g_{s}\sum_{b,c}f_{abc}A_{a,\jmath}A_{b,\rho}A_{c,\sigma})$, so the operator adds no local dynamics and its integral is a surface term. That is why the parameter is topological and why the vacuum splits into sectors instead of acquiring a term.

### 6. The chiral measure and the four conditions

The measure's phase changes under a chiral rotation by the index of the Dirac operator, and the change is the triangle coefficient. Four conditions — $\sum Y=0$, $\sum Y^{3}=0$, $\sum YT_{3}^{2}=0$, the triplet sum — make the phase cancel between the twelve species, verified generation by generation and **transcribed, not derived**, because the framework has no chiral group of its own.

The reason they are four and not six is worth keeping: the coefficients are $\mathrm{Tr}_R[T_{a}\{T_{b},T_{c}\}]$ for every triple the theory gauges, and for this spectrum the independent ones are $\sum Y$, $\sum Y^{3}$, $\sum YT_{3}^{2}$ and the triplet sum. The corpus's anomaly article verifies those four; a list of six would be a list of one condition written twice.

### 7. The expansion point is not a gauge choice

$v/\sqrt2=5.69\times10^{-18}$ per component is the minimum of the potential, and every gauge copy of it is also a minimum; the fixing then picks one copy. One parameter gives three masses: $M_{W}=gv/2$, $M_{Z}=\sqrt{g^{2}+g'^{2}}\,v/2$, $m_{f}=y_{f}v/\sqrt2$ — which is why the phase has nineteen parameters and not twenty-two.

## What to Remember

Four carriers, four sources, twelve ghosts forced by the fixing, one angle that is a phase per winding and anomalous here, four transcribed conditions, and an expansion point that belongs to the potential and not to the gauge.
