# __Interpretation of the Wick Rotation in the Biquaternion Universe (simplified)__

----> <a href="../articles_physics/interpretation-of-the-wick-rotation-in-the-biquaternion-universe.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Wick rotation $r'_{t}\mapsto-i\tau$ is not a trick but a change of real slice: it sends the imaginary time coefficient $ir'_{t}$ of a material-sector element to the real $c\tau$ while leaving $r_{x},r_{y},r_{z}$ untouched, so it carries a point of $\mathbb{B}_{\Phi}$ (the material sector) to a point of $\mathbb{B}_{H}$ (the quaternion subspace) — a change of reality condition on one and the same complexified field, with the rotation $W$ a square root of the time reflection $T$ that separates the two conditions.

## The Load-Bearing Ideas

### 1. Three subspaces, three inertias

All three are real four-dimensional subspaces of one algebra, and each carries its own quadratic form $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}$: the quaternion subspace $\mathbb{B}_{H}$ with $\tilde Q=q_{t}e_{t}+q_{x}\vec e_{x}+q_{y}\vec e_{y}+q_{z}\vec e_{z}$, all four coefficients real and form $q_{t}^{2}+q_{x}^{2}+q_{y}^{2}+q_{z}^{2}$, inertia $(4,0)$ — a subalgebra isomorphic to $\mathbb{H}$, a division algebra with no zero divisors; the material sector $\mathbb{B}_{\Phi}$ with $\tilde R_{\Phi}=ir'_{t}e_{t}+r_{x}\vec e_{x}+r_{y}\vec e_{y}+r_{z}\vec e_{z}$, first coefficient imaginary and the rest real, form $-c^{2}(r'_{t})^{2}+r_{x}^{2}+r_{y}^{2}+r_{z}^{2}$, inertia $(3,1)$ — not a subalgebra, containing a three-dimensional cone of zero divisors; and the informational sector $\mathbb{B}_{\Psi}$ with $\tilde H_{\Psi}=h_{t}e_{t}+ih'_{x}\vec e_{x}+ih'_{y}\vec e_{y}+ih'_{z}\vec e_{z}$, first coefficient real and the rest imaginary, form $h_{t}^{2}-(h'_{x})^{2}-(h'_{y})^{2}-(h'_{z})^{2}$, inertia $(1,3)$, the mirror image of the material signs.

### 2. What the standard rotation does, and what is *not* being claimed

Under $r'_{t}\mapsto-i\tau$ with $\tau\in\mathbb{R}$, the first coefficient goes $ir'_{t}\mapsto ic(-i\tau)=c\tau$ while the spatial coefficients are unchanged, so the rotated point is $\tilde Q_{\mathbb{H}}=c\tau e_{t}+r_{x}\vec e_{x}+r_{y}\vec e_{y}+r_{z}\vec e_{z}$ with all four coefficients real, the quaternion-subspace parameters $q_{t}=c\tau$, $q_{x}=r_{x}$, $q_{y}=r_{y}$, $q_{z}=r_{z}$. On the coefficient tuple this is the linear map

$$
W=\mathrm{diag}(-i,1,1,1),\qquad W(ir'_{t},r_{x},r_{y},r_{z})=(c\tau,r_{x},r_{y},r_{z}),
$$

$\mathbb{C}$-linear and bijective but not a ring map, and not an isometry: the time–time component changes sign and the inertia goes from $(3,1)$ to $(4,0)$.

Two operations carry the name and must be kept apart. The substitution $r'_{t}\mapsto-i\tau$ is a rotation of the contour: it takes the material coordinate off the real axis, and at real $\tau$ the source point has time coefficient $c\tau$, real, so the source is not a point of $\mathbb{B}_{\Phi}$ at all — this is the device of the calculation. The relabelling $ir'_{t}\mapsto c\tau$ is the map $W$, a bijection of $\mathbb{B}_{\Phi}$ onto $\mathbb{B}_{H}$, with $\tau=r'_{t}$ — this is the change of reality condition, and it is the one the article reads. The article does not claim a map of algebras from $\mathbb{B}_{\Phi}$ to $\mathbb{B}_{H}$; no such map exists.

### 3. Two reality conditions, one reflection, one square root

Each subspace is the fixed space of a conjugate-linear involution of $\mathbb{B}$: $\mathbb{B}_{H}=\{\tilde Q:\bar{\tilde Q}=\tilde Q\}$ and $\mathbb{B}_{\Phi}=\{\tilde Q:\tilde Q^{\flat}=\tilde Q\}$. Both involutions are exact and $W$ carries each fixed space onto the other. With $T=\mathrm{diag}(-1,1,1,1)$ the time reflection,

$$
\flat=\bar{\cdot}\circ T,\qquad W^{2}=T,\qquad\text{hence}\qquad \flat=\bar{\cdot}\circ W^{2}.
$$

So the Wick rotation is a square root of the reflection that separates the two reality conditions: the passage from one condition to the other is one reflection and one complex conjugation, and the rotation is half of that passage.

The two conditions are not of the same kind. $\mathbb{B}_{H}$ is a real form of $\mathbb{B}$ *as an algebra*: it is closed under multiplication, and $\mathbb{B}_{H}\otimes_{\mathbb{R}}\mathbb{C}=\mathbb{B}$. $\mathbb{B}_{\Phi}$ is a real form of the underlying vector space only, not closed under multiplication — $ie_{t}$ and $\vec e_{x}$ commute and their product $i\vec e_{x}$ lies outside $\mathbb{B}_{\Phi}$. That asymmetry is why no ring map carries one onto the other: $\mathbb{B}\cong M_{2}(\mathbb{C})$ is simple of real dimension eight, $\mathbb{H}$ has real dimension four.

### 4. Why the change works: the compact slice

The Lorentzian path integral $Z=\int\mathcal{D}\xi\exp(i\theta_{\mathrm{act}})$ has an oscillating, not absolutely convergent integrand; after the rotation $Z_{E}=\int\mathcal{D}\xi\exp(-S_{E}[\xi]\,2\pi/h)$ has a decaying one. The wave operator $-\partial^{2}/\partial {r'_{t}}^{2}+\Delta_{\Phi}$ becomes the Euclidean Laplacian, and in the biquaternion reading the Lorentzian field on $\mathbb{B}_{\Phi}$ is continued to a field on $\mathbb{B}_{H}$ by $ir'_{t}\mapsto c\tau$, with the d'Alembertian

$$
\Box_{\Phi}=\Delta_{\Phi}-\frac{\partial^{2}}{\partial {r'_{t}}^{2}}\qquad\longrightarrow\qquad \Box_{\Phi}=\frac{1}{c^{2}}\frac{\partial^{2}}{\partial\tau^{2}}+\Delta_{\Phi}.
$$

The first five rows of the table are five names for one fact:

| Property | $\mathbb{B}_{H}$ | $\mathbb{B}_{\Phi}$ |
|---|---|---|
| Inertia of the quadratic form | $(4,0)$ positive-definite | $(3,1)$ indefinite |
| d'Alembertian | $\partial^{2}/\partial\tau^{2}c^{-2}+\Delta_{\Phi}$ (elliptic) | $-\partial^{2}/\partial {r'_{t}}^{2}+\Delta_{\Phi}$ (hyperbolic) |
| Zero divisors | none | light cone |
| Division algebra | yes | no |
| Symmetry group | $SO(4)$, compact | $SO(3,1)$, non-compact |
| Analytic theory | Fueter quaternionic analysis | Lorentzian Clifford analysis |

The rows are not independent: a finite-dimensional real algebra with a positive-definite norm has no zero divisors, hence is a division algebra; its gradient is elliptic; its group of linear isometries is compact. Each right-hand row is the indefiniteness of the material form read once more. The last row is the one exception, a statement about the literature rather than the algebra. The elliptic Laplacian brings a well-behaved fundamental solution, a Cauchy integral formula, a maximum principle and a mean-value property — properties of elliptic, not hyperbolic, operators — which is why the continued problem is easier. And the change can be produced by a medium: when $\epsilon\mu<0$ the scale $c^{2}=1/(\epsilon\mu)$ is negative, the interval takes inertia $(4,0)$, and the imaginary time direction becomes real.

### 5. Why the change sometimes fails, and which applications resist

The same passage removes structure: the light cone, the causal ordering of events, and the specific oscillation $\exp(i\theta_{\mathrm{act}})$ with $\theta_{\mathrm{act}}:=2\pi\mathrm{Re}\,S/h$ are not preserved, because there are no zero divisors on $\mathbb{B}_{H}$. The accompanying weight is $\kappa_{\mathrm{act}}:=-2\pi\mathrm{Im}\,S/h$, zero for a real action and positive for a decaying amplitude; a complex action carries both factors, a real action the angle alone.

Because the two slices carry different reality conditions on one complexified quantity, a quantity must be *continued*, not carried over, and the continuation exists exactly when the deformation of the coefficient crosses no singularity — no pole and no branch cut in the strip it sweeps. This is the reason the Wick rotation sometimes fails, and the failure is a statement about analyticity, not about the difficulty of the calculation: a free field is continued exactly, and interacting theories fail where the deformation meets the singularities of the continued Green function.

The classification follows. Applications insensitive to the Lorentzian structure transfer harmlessly: the Euclidean path integral as a generating functional; finite-temperature field theory in its equilibrium aspects (Matsubara formalism, thermal partition function); lattice connection theory in static and equilibrium computations; the quantum-field-theory/statistical-mechanics correspondence as an identity of partition functions; stochastic quantization as a stochastic process on the Euclidean sector. Applications sensitive to it transfer problematically: real-time dynamics (transport coefficients, relaxation, response functions); massless-particle physics, where the light cone is essential; non-equilibrium systems; the sign problem in finite-density QCD, where the complex phase cannot be projected out; quantum gravity, where the Euclidean action is unbounded below; and any process in which causal ordering matters. The split is not exact — some applications lie between — but the pattern is: whenever a problem is genuinely about correlations and equilibrium the passage is harmless, and whenever it is genuinely about causality and dynamics the passage destroys what the problem was about.

The map is exact on the time axis, turning oscillation into a real exponential, but on the spatial axes it multiplies the coefficient by $-i$ and so is not the identity there; a rotor such as $\cos\tfrac{\theta_{\mathrm{axr}}}{2}e_{t}+\sin\tfrac{\theta_{\mathrm{axr}}}{2}\vec u_{\mathrm r}$ has a real scalar coefficient and is sent to an imaginary one. Products are not carried over, and the cause is not non-commutativity but that $W$ is not a ring map — witness $ie_{t}$ and $\vec e_{x}$, which commute and multiply to $i\vec e_{x}$, sent by $W$ to $\vec e_{x}$, not to $W(ie_{t})W(\vec e_{x})=e_{t}\vec e_{x}$. Continuing a *parameter* inside an analytic expression is a different matter: by the identity theorem it is multiplicative, so the continued polar word $e^{i\tilde\Xi\vec u_{\mathrm b}/2}e^{\theta_{\mathrm{axr}}\vec u_{\mathrm r}/2}$ at $\tilde\Xi\mapsto i\tilde\Xi$ is the word of the continued factors, the boost becoming a real rotor because $\cosh$ and $\sinh$ of an imaginary rapidity are $\cos$ and $-\sin$, with $\tilde u_{\mathrm r}$ untouched.

### 6. The strongest objection, and the honest status

On the harmless list the rotated computation often has a rival that never leaves $\mathbb{B}_{\Phi}$: the Matsubara formalism is reached with the Hermitian form carrying the positivity, the thermal circle being the compactified material direction. Where that route exists the change of slice is convenient, not necessary — which supports the reading rather than weakening it: a quantity analytic across the deformation can be evaluated on either slice, and the material slice is one of them. What the rival rules out is the claim that thermal results are *evidence for* the rotation; they are evidence that the continuation is *available*.

## What the Article Does Not Claim

- It does not claim a map of algebras $\mathbb{B}_{\Phi}\to\mathbb{B}_{H}$: $W$ is $\mathbb{C}$-linear, bijective and not a ring map.
- It does not present the reading as an established result or as a prediction of new physics: it is a structural interpretation consistent with known behaviour.
- It does not claim the classification of applications is exact: some cases lie between the two lists.
- It does not claim thermal or lattice results are evidence for the rotation, only that the continuation is available.

## Five-Sentence Summary

1. The standard Wick rotation sends the imaginary time coefficient $ir'_{t}$ to the real $c\tau$ and leaves the spatial coefficients alone, so it maps a point of the material sector to a point of the quaternion subspace.
2. That map $W=\mathrm{diag}(-i,1,1,1)$ is the change of reality condition, distinct from the contour rotation $r'_{t}\mapsto-i\tau$ used in the calculation.
3. The two subspaces are the fixed spaces of $\bar{\cdot}$ and $\flat$, with $\flat=\bar{\cdot}\circ T$ and $W^{2}=T$, so the rotation is a square root of the time reflection.
4. The change works because $\mathbb{B}_{H}$ is the compact, definite, divisor-free, elliptic slice with a compact symmetry group, and it fails exactly where the continuation of the quantity meets a pole or branch cut.
5. Hence problems about correlations and equilibrium transfer harmlessly while problems about causality and dynamics resist.

## One-Sentence Version

The Wick rotation is best read as swapping the reality condition of the material sector for that of the quaternion subspace on one complexified field — $W^{2}=T$, so the rotation is half of the passage from $\flat$ to $\bar{\cdot}$ — which explains both why the rotated problem is easier and why it fails when the deformation meets a singularity.

## What This Simplification Omits

- The introduction's framing of the trick, the survey of differential operators on the three subspaces, the full list-by-list discussion of transferring and resisting applications, the closing status section's itemized accounting, the summary, the summary of notation, and the further reading.

Kept: the three subspaces with their coefficient forms and inertias $(4,0)$, $(3,1)$, $(1,3)$; the rotation with $W$ and the distinction from the contour rotation; both involutions, the identity $\flat=\bar{\cdot}\circ W^{2}$ and the algebra-versus-vector-space asymmetry with the $ie_{t}\vec e_{x}=i\vec e_{x}$ witness; the two path integrals, the d'Alembertian in both readings, the six-row comparison table and its non-independence; the medium case $\epsilon\mu<0$; the angle and weight, the analyticity criterion, both application lists, the rotor and product remarks, the parameter-continuation distinction; and the Matsubara rival.
