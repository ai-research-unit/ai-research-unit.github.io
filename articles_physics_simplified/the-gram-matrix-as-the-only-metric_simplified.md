# __The Gram Matrix as the Only Metric (simplified)__

----> <a href="../articles_physics/the-gram-matrix-as-the-only-metric.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A curved metric enters the framework through exactly one equation, $g_{\imath\jmath}(x)=\langle\tilde E_{\Phi,\imath}(x),\tilde E_{\Phi,\jmath}(x)\rangle_{\natural}$ — the Gram matrix of four frame fields under the algebra's own bilinear form — and everything the framework says about that metric follows from it plus Sylvester's law of inertia: it is a congruence that preserves the algebra's inertia $(3,1)$, it admits every Lorentzian metric, and it selects none.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ the biquaternion algebra with basis $e_t=1,\vec e_x,\vec e_y,\vec e_z$ ($\vec e_{\imath}^{2}=-e_t$), $\mathbb B_\Phi$ the material (anti-Hermitian) sector; $\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{\natural})$ the bilinear form (polar form of the biquaternion norm), $\mathrm{Sc}$ the scalar part, $\tilde Q^{\natural}$ the conjugate; $\tilde R_\Phi$ four-position, $x$ a point, $dx_{\imath}$ coordinate differentials, $\tilde E_{\Phi,\imath}$ the frame fields, $E$ the $4\times4$ matrix of their components in the basis $(ie_t,\vec e_x,\vec e_y,\vec e_z)$; $g_{\imath\jmath}$ the metric coefficients, $\digamma_{\mathrm{met}}=\mathrm{diag}(-1,+1,+1,+1)$ the algebra's form in that basis, $ds^{2}$ the interval; $\tilde U$ a unit-norm rotor, $\rho$ a real scale, $e_{a\imath}$ a $g$-orthonormal frame; $Q_{\imath}$ the four coefficients with $Q_t=iq'_t$.

## The Load-Bearing Ideas

### 1. The equation is a congruence, not a construction

A frame carries coordinate differentials into the algebra, $d\tilde R_\Phi=\sum_{\imath}\tilde E_{\Phi,\imath}(x)\,\mathrm{d}x_{\imath}$ with $\tilde E_{\Phi,\imath}\in\mathbb B_\Phi$, and the interval is the norm of the displacement, $ds^{2}=\langle d\tilde R_\Phi\rangle_{\natural}$, whose polar form is the bilinear form; substituting gives $g_{\imath\jmath}=\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}$. Three properties are then automatic: the metric is symmetric, since $\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}=\langle\tilde Q_2,\tilde Q_1\rangle_{\natural}$ because $\mathrm{Sc}(AB^{\natural})=\mathrm{Sc}(BA^{\natural})$; the metric is real, since the form is real on $\mathbb B_\Phi$; and the metric is a pullback, the form of $\mathbb B_\Phi$ pulled back along the linear map $E(x):\mathbb R^{4}\to\mathbb B_\Phi$ — nothing else is used, not the quaternion multiplication, not the complex structure, only the form. In components the equation is $g=E^{\mathsf T}\digamma_{\mathrm{met}}E$, a congruence, and a congruence preserves what it is given rather than making it.

### 2. Sixteen functions, ten components, six rotor parameters

Four fields with four real coefficients each give sixteen functions, while the metric has ten components at a point; the reconciliation is the standard one of tetrad gravity: $\tilde E_{\Phi,\imath}\mapsto\tilde U\tilde E_{\Phi,\imath}\tilde U^{*}$ leaves $g_{\imath\jmath}$ unchanged point by point because rotor conjugation preserves the form, so the algebra supplies a copy of $SL(2,\mathbb C)$ at each point acting in the vector representation, and $16-6=10$. The map from sixteen frame functions to ten metric components is therefore a submersion, with six-dimensional fibres being the local Lorentz freedom. This is a count, not a derivation: it says the frame carries exactly the information a metric carries plus a redundancy the metric cannot see; it does not say the frame is determined. The unit-norm condition is not a convention: scaling the rotor by a real $\rho$ multiplies the form by $\rho^{4}$, since two conjugate factors carry two powers each; over five hundred random material pairs a unit-norm rotor preserved the form to $2.2\times10^{-15}$ and the ratio divided by $\rho^{4}$ was $1$ to twelve digits for every $\rho$ tried.

### 3. Sylvester preserves an inertia, it does not create one

Writing $\digamma_{\mathrm{met}}=\mathrm{diag}(-1,+1,+1,+1)$, nondegeneracy is the linear independence of the legs, $\det g=(\det E)^{2}\det\digamma_{\mathrm{met}}$, so $g$ is nondegenerate exactly when $E$ is invertible; and by Sylvester's law two matrices related by a congruence with an invertible $E$ have the same inertia, so every nondegenerate Gram matrix has inertia $(3,1)$. The direction matters: Sylvester's law does not make the metric Lorentzian — it says the Lorentzian character, once present in the form, is preserved by every change of basis. Two corollaries: no metric of another signature is available by this route, so a Riemannian $(4,0)$ or split $(2,2)$ metric is excluded not by a defect in the frames but by the form's inertia; and the metric's N-null cone is the zero-divisor cone — a vector is null exactly when its biquaternion norm vanishes, and those are exactly the zero divisors together with the origin.

### 4. One minus, one substitution

On the four coefficients $Q_{\imath}$ the form is the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$, no direction singled out by a sign; the material reading writes $Q_t=iq'_t$, so $\langle\tilde Q\rangle_{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}=-q'^{2}_t+q_x^{2}+q_y^{2}+q_z^{2}$ because $(iq'_t)^{2}=-q'^{2}_t$. The interval's one minus is the square of the $i$, made once, on the time slot: there is no second metric and no sign convention to choose. In frame language the same object appears as the rigid frame $\tilde E_{\Phi,0}=ie_t$, $\tilde E_{\Phi,k}=\vec e_{\imath}$, whose Gram matrix is $\mathrm{diag}(-1,+1,+1,+1)$ in the coordinates $(r'_t,r_x,r_y,r_z)$ and $\delta_{\imath\jmath}$ in the coordinates $Q_{\imath}$ — one object read in two coordinate systems. The rigid frame is not the algebra basis $e_{\imath}=(e_t,\vec e_x,\vec e_y,\vec e_z)$, because $e_t$ is not in $\mathbb B_\Phi$, so a term-by-term replacement is invalid.

### 5. The converse, and three things the equation cannot do

The converse holds locally for every Lorentzian metric: choose a local $g$-orthonormal frame $e_{a\imath}$ and set $\tilde E_{\Phi,\imath}=\sum_a e_{a\imath}\tilde E_{\Phi,a}$; then $\langle\tilde E_{\Phi,\imath},\tilde E_{\Phi,\jmath}\rangle_{\natural}=\sum_{a,b}e_{a\imath}e_{b\jmath}\delta_{ab}=g_{\imath\jmath}$. The honest reading is that this costs the construction its content: any four-dimensional real vector space with a form of inertia $(3,1)$ satisfies the same theorem, so the algebra contributes one form and nothing distinguishes it; the framework excludes no spacetime, which is the measure of the construction's emptiness, not a strength. Three limits: it is not a field equation — nothing determines $\tilde E_{\Phi,\imath}$, there is no action, no variation, no algebraic condition on the frame, hence no Einstein equation, and every Lorentzian metric satisfies it; it cannot supply a measure — $\det g$ is a number at a point and a number at a point is not an integral, while every trace in a field theory is an integral over the manifold with a metric-dependent density; and it does not make the complex structure local — the frame is a real-linear map at each point and the imaginary direction of $\mathbb B$ remains the coefficient of $e_t$ in a fixed basis.

## What the Article Does Not Claim

It does not claim the equation constructs a metric: it is a congruence, and a congruence preserves an inertia rather than creating one. It does not claim Sylvester's law makes the metric Lorentzian: the character is the algebra's before any frame is chosen. It does not claim the count derives the frame: sixteen functions minus six rotor parameters gives ten components, but the frame is not determined. It does not claim the framework excludes any spacetime: the converse holds locally for every Lorentzian metric. It does not claim a field equation, an action, or an Einstein equation. It does not claim a measure or an integral. It does not claim the complex structure is local. It does not claim a Riemannian or split signature is available.

## Five-Sentence Summary

1. The metric is the Gram matrix of four frame fields under the algebra's bilinear form, and its symmetry, reality and pullback character follow automatically.
2. Sixteen frame functions minus six local rotor parameters leaves the ten metric components, a count and not a derivation.
3. The equation is the congruence $g=E^{\mathsf T}\digamma_{\mathrm{met}}E$, so nondegeneracy is the frame's invertibility and the inertia $(3,1)$ is the algebra's, transported by the frame.
4. The interval's single minus is the square of $i$ made once on the time slot, and the rigid frame is not the algebra basis.
5. The converse holds for every Lorentzian metric, so the equation is kinematics — it admits every spacetime and selects none — and it is neither a field equation nor a measure.

## One-Sentence Version

The framework's only contact with a curved metric is the statement that the metric is the Gram matrix of a frame field under the algebra's form — a congruence preserving the inertia $(3,1)$ — which represents every Lorentzian metric locally and determines none.

## What This Simplification Omits

- The numerical checks' full description; the zero-divisor-cone derivation; the notation table and further reading; the summary's restatement.

Kept: the claim; the symbol list; the equation and its three automatic properties; the count with the $\rho^{4}$ scaling and the $2.2\times10^{-15}$ check; the Sylvester statements and corollaries; the one-minus substitution; the converse; the three limits; every non-claim.
