# __The Dirac Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-dirac-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Substituting the complete polar word $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ into the biquaternionic Dirac pair reads the algebra's objects off the word's factors: the momentum is the gradient of the angle, the velocity is the boost, the mass is not a number in the word but the four-vector factor the boost supplies ($\tilde\Xi_{0,L}=-\mathcal B_\Psi\tilde\Xi_{0,R}$ with $\mathcal B_\Psi=\tilde U_{\Psi,\mathrm b}^{-2}$), the mass shell is the statement that the boost is a boost, and the word fails exactly on the zero divisors — which are the one-sided fields.

**Symbols:** $\varrho>0$ the scale with $\rho_{\mathrm{num}}=\varrho^2$; $-\pi/2<\theta_{\mathrm{pha}}\le\pi/2$ the word's angle; $\theta_{\mathrm{rap}}\ge0$ the boost rapidity with $\tilde U_{\Psi,\mathrm b}=\exp(i\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b})$; $\theta_{\mathrm{rot}}\in[0,2\pi]$ the rotor angle with $\tilde u_{\mathrm r}=\exp(\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r})$; $N$ the determinant; $\tilde V_\Phi$ the four-velocity; $\tilde P_\Phi$ the four-momentum; $\gamma=\cosh\theta_{\mathrm{rap}}$; $\tilde J_\Phi$ the current; $\tilde S_\Psi$ the spin; $\vec u_s$ the unit spin direction.

## The Load-Bearing Ideas

### 1. The word is a bijection on the N-Regular set, and it is not a split

The boost factor is not a phase: $(i\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b})^2=+\frac{\theta_{\mathrm{rap}}^2}{4}e_t$ is positive, so the series sums to $\tilde U_{\Psi,\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ — real scalar part at least one, growing instead of turning. The rotor is the opposite case: no $i$ stands in front, $\vec u_{\mathrm r}^2=-e_t$ makes the argument square negative, and $\tilde u_{\mathrm r}=\cos\frac{\theta_{\mathrm{rot}}}{2}e_t+\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$.

The word has eight real parameters against the element's eight real components and on its domain is a bijection: it drops no datum. The domain is the article's first qualification: the complete polar decomposition exists if and only if $N(\tilde\Xi)\neq0$, that is if and only if $\tilde\Xi$ is N-Regular, and it fails on every N-Null element — there is no third case and no extension of the word to $N=0$, so every statement is a statement about the Regular field.

The word is not a split of the field but a re-coordinatisation of the element, every factor read from the element with the product equal to the element.

### 2. The logarithmic derivative separates into four brackets of four types

$\frac{\partial\tilde\Xi}{\partial R_{\imath}}=\tilde\Xi[\frac12\frac{\partial\ln\rho_{\mathrm{num}}}{\partial R_{\imath}}+i\frac{\partial\theta_{\mathrm{pha}}}{\partial R_{\imath}}+\tilde u_{\mathrm r}^{-1}(\tilde U_{\Psi,\mathrm b}^{-1}\frac{\partial\tilde U_{\Psi,\mathrm b}}{\partial R_{\imath}})\tilde u_{\mathrm r}+\tilde u_{\mathrm r}^{-1}\frac{\partial\tilde u_{\mathrm r}}{\partial R_{\imath}}]$, with no remainder.

The terms have four different types: $\frac12\partial_{\imath}\ln\varrho^2$ a real central scalar, zero when the density is constant; $i\partial_{\imath}\theta_{\mathrm{pha}}$ central imaginary, zero when the angle is constant; the boost term Hermitian, zero when the boost is constant; the rotor term a real vector part, zero when the rotor is constant.

In the fluid reading each bracket is one transport law: the scale bracket the continuity equation for $\rho_{\mathrm{num}}$, the phase bracket the guidance equation with $\vec p=\frac{1}{2\pi}\nabla\theta_{\mathrm{pha}}$. The scale enters only through $\ln\rho_{\mathrm{num}}$, so a field of uniform density carries no scale term at all: the scale is a multiplier, not a source. A plane wave is the case in which the last three vanish, so the derivative is the phase term alone and the equation becomes algebraic.

### 3. The phase gradient is the momentum, the boost is the velocity

Since $\partial/\partial R_t=-i\partial/\partial r_t^{\prime}$ and $\partial/\partial R_{\imath}=\partial/\partial r_{\imath}$, $\tilde\nabla_\Phi\theta_{\mathrm{pha}}=-i\frac{\partial\theta_{\mathrm{pha}}}{\partial r_t^{\prime}}e_t+\vec\nabla_\Phi\theta_{\mathrm{pha}}=iE e_t+\vec p=\tilde\Upsilon_\Phi$, with $\vec p=\frac{1}{2\pi}\nabla\theta_{\mathrm{pha}}$ and $E=-\frac{1}{2\pi}\,\partial\theta_{\mathrm{pha}}/\partial r_t^{\prime}$. The reading is exact for a plane wave, where the angle is linear and the gradient is the wavevector; for a general field it is the eikonal reading, defining the momentum at each event.

The boost is the velocity: $\tilde V_\Phi=i\tilde U_{\Psi,\mathrm b}^{-2}=\gamma(ie_t+\vec v)$, $\tilde P_\Phi=im\tilde U_{\Psi,\mathrm b}^{-2}$, $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, $\gamma=\cosh\theta_{\mathrm{rap}}$, with $\theta_{\mathrm{rap}}$ for the element's own boost, since squaring the boost gives $\cosh\theta_{\mathrm{rap}}e_t+i\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm b}$ and its inverse flips the sign of the vector part.

The inverse square is not decoration: the velocity of this field is bilinear in the field, so the frame appears twice — once in the boost the word deposits, once again when the four-vector is formed. And $\langle\tilde V_\Phi\rangle_\natural=i^2\tilde U_{\Psi,\mathrm b}^{-2}\tilde U_{\Psi,\mathrm b}^2=-1$, so the four-velocity is a unit timelike element for every field, not only for a plane wave.

### 4. The mass term is an operator, not a number — and the shell is unitarity

Substituting $\tilde\Upsilon_\Phi=i\nu_m\tilde U_{\Psi,\mathrm b}^{-2}$ into the first line of the momentum-space system gives $\tilde\Xi_{0,L}=-\mathcal B_\Psi\tilde\Xi_{0,R}$ with $\mathcal B_\Psi=\tilde U_{\Psi,\mathrm b}^{-2}$, and the second line is then satisfied identically because $2\pi i\tilde\Upsilon_\Phi^{\natural}\tilde\Xi_{0,L}=i\,2\pi i\nu_m\tilde U_{\Psi,\mathrm b}^2(-\mathcal B_\Psi\tilde\Xi_{0,R})=2\pi\nu_m\tilde\Xi_{0,R}$, the natural conjugation leaving the central $i$ alone.

The relation between the two parts carries no $\nu_m$: the scalar cancels against the momentum it multiplies, and what is left is the frame factor. The scale is not lost with it — it sits in the momentum, $\tilde\Upsilon_\Phi=i\nu_m\mathcal B_\Psi$, and $\mathcal B_\Psi$ has unit natural norm, so $\nu_m$ is exactly the norm of $\tilde\Upsilon_\Phi$ and nothing besides. Nothing here denies that the standard theory has a scalar coupling the two chiral parts; what the chart adds is where the scalar goes in the frame. At rest the factor is the identity and the relation reduces to $\tilde\Xi_{0,L}=-\tilde\Xi_{0,R}$ — the whole structure is then the sign and the whole motion is the frame. It is the four-vector factor and not the frame because the mass needs $\tilde U_{\Psi,\mathrm b}^{-2}$, the square of the boost.

The mass shell is not an independent equation: if $\tilde\Upsilon_\Phi=i\nu_m\tilde M$ with $N(\tilde M)=1$ then $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_m^2$, and conversely every $\tilde\Upsilon_\Phi$ with that property is of that form. The proposition is a restatement and not a result — its hypothesis defines $\tilde\Upsilon_\Phi$ as $i\nu_m$ times an invertible element, so the two halves are one half — but its geometric content is textbook: the normalized four-momentum is a point of the unit hyperboloid, that hyperboloid is the Lorentz orbit of the time axis, and in the spinor language the orbit is the space of boosts. That is why the plane-wave system closes: the relation that looks like a fourth equation is the statement that the boost in the word is a boost.

What the general field leaves open: the four brackets are fixed in a plane wave and free in a general field, and substituting the word produces a coupled system for them with no canonical rule fixing one from another; a second-order equation in one central function closes, while this one is first order in an element, and the separation into four brackets is the closest the algebra comes to a closed system.

### 5. The current is the density times the velocity, the spin the density times the rotor

$\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi=i\gamma\rho_{\mathrm{num}}e_t+\rho_{\mathrm{num}}\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ — the display contains four of the eight parameters, the density multiplying and the boost supplying rapidity and direction, with the angle and the rotor absent.

The obvious bilinear is not the current: $i\tilde\Xi\tilde\Xi^{*}=i\rho_{\mathrm{num}}(\cosh\theta_{\mathrm{rap}}e_t+i\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rap}})=\rho_{\mathrm{num}}(i\cosh\theta_{\mathrm{rap}}e_t-\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rap}})$, whose temporal slot agrees in sign and whose spatial part is opposite — it is the current of the mirror image of the motion, up to the factor of the speed. The reason is one line: the star conjugation fixes the boost and inverts the rotor, so the bilinear carries the velocity twice and the spin not at all. The natural conjugation of the bilinear is the current itself: $\tilde J_\Phi=i(\tilde\Xi\tilde\Xi^{*})^{\natural}=i\bar{\tilde\Xi}\,\tilde\Xi^{\natural}$ on the N-regular set (the identity of The Current Algebra), because $\natural$ keeps the temporal slot and reverses the spatial part. The object is the algebra's; conservation is settled on the plane-wave sectors and open on the cone, the divergence test failing on the lightlike solution of the minimal-coupling article.

The spin is carried by the rotor: $\tilde S_\Psi=\rho_{\mathrm{num}}\frac{1}{4\pi}i\vec u_s$ with $\vec u_s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$ and $\vec u_s^2=-e_t$, a real unit vector because the rotor is real and unitary. The axis is not a new choice: $\vec e_z$ is the frame's third direction, already declared as the direction the value test uses, so the spin costs no declaration the equation did not already make. The spin is a direction and not a plane: the element is a multiple of one real unit vector, and the plane is what the algebra supplies once the vector is named, the same plane for every field.

| observable | reads | does not read |
|---|---|---|
| $\tilde J_\Phi$ | $\rho_{\mathrm{num}}$, $\theta_{\mathrm{rap}}$, $\vec u_{\mathrm{rap}}$ | $\theta_{\mathrm{pha}}$, $\theta_{\mathrm{rot}}$, $\vec u_{\mathrm r}$ |
| $\tilde S_\Psi$ | $\rho_{\mathrm{num}}$, $\theta_{\mathrm{rot}}$, $\vec u_{\mathrm r}$ | $\theta_{\mathrm{pha}}$, $\theta_{\mathrm{rap}}$, $\vec u_{\mathrm{rap}}$ |
| $\langle\tilde\Xi\rangle_\natural$ | $\rho_{\mathrm{num}}$, $2\theta_{\mathrm{pha}}$ | the two frames |

The angle lives in exactly one place, the argument of the quaternionic norm; nothing in the current and nothing in the spin reads it, which is why the angle can be moved between factors of the word without consequence.

### 6. Where the word ends: the cone, and what the failure does not mean

The word exists where $\langle\tilde\Xi\rangle_\natural\neq0$ and nowhere else; the condition is one complex equation on eight real components, so its zero set has real dimension six. On that set every factor fails together: $\rho_{\mathrm{num}}=0$ so there is no scale; the boost and rotor are read by dividing by $\rho_{\mathrm{num}}$, so there is neither; and the angle is the argument of zero, so there is no angle — the failure is not one parameter running out but all of them at once.

Two physical families lie there: a part of definite value, since $\tilde X\vec e_z=\pm i\tilde X$ is a zero divisor with $N=0$ at every amplitude and every event; and a one-sided plane wave, since $\tilde\Upsilon_\Phi\tilde\Xi_0=0$ with $\tilde\Upsilon_\Phi$ null makes $\tilde\Xi_0$ a zero divisor. This is not the nodal set: for a central field the two sets coincide, but here they separate.

What the failure does not mean: the field is not zero, since $N=0$ says nothing about the density and the Hermitian norm $\mathrm{Sc}(\tilde\Xi\tilde\Xi^{*})$ is positive and of order one — what vanishes is the quaternionic norm and with it the scale; masslessness does not put the field on the cone, since the pieces are one-sided but their sum generally is invertible, with the cross term carrying the mass; and the equation does not stop — what fails is the parametrisation, not the physics, and the pair, the current and the spin need no word.

What survives on the cone: every element factors as $\tilde\Xi=\tilde\Xi_H\tilde\Xi_0$ with $\tilde\Xi_H$ Hermitian positive semidefinite and $\tilde\Xi_0$ a partial isometry — unitary off the cone, not unitary on it — so the two-factor decomposition is available always and the four-factor word only on the units. Boundary values exist: a family with $\varrho=Re^{-\Xi_{\mathrm{wfn}}/2}$ and $\theta_{\mathrm{rap}}=\Xi_{\mathrm{wfn}}$ has a nonzero limit as $\Xi_{\mathrm{wfn}}\to\infty$, the collapsing scale and diverging boost cancelling, so the cone is reachable and the degenerate case is a boundary of the same theory — but the generator has no limit and the limit is path-dependent, so the boundary value is not a chart.

## Situation in Case of a Chosen Axis

**This section is conditional.** The direction is the article's own: it is named above, supplied by nothing in the algebra, and this section reads that same direction and introduces no second axis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the equation is printed; the mass is the off-diagonal entry.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field for a chosen axis](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

## The Probability Fluid and the Pilot Wave

The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The conserved current gives the single pair $(\rho_{P},\vec j)$ with $\rho_{P}=\lvert\rho_{\mathrm{chg}}\rvert=\gamma\rho_{\mathrm{num}}=\langle\tilde\Xi\rangle_{*}$ and the guidance $\vec v=\vec j/\rho_{P}$; its flow line is the beable, and the non-closure of the four brackets belongs to the spin-half fluid. Continuity carries $\rho_{P}$ along the flow; the frequency statement is the empirical bridge; no slicing enters, the four-velocity being the boost; the spin direction is the rotor's and the reading chooses no axis; the reading is exact off the cone.

**Two scope notes.** The conserved current is the algebra's own element, $\tilde J_\Phi=i(\tilde\Xi\tilde\Xi^{*})^{\natural}$, the natural conjugate of the mirror bilinear; conservation is settled on the plane-wave sectors and open on the cone: the minimal-coupling article's test fails on its lightlike solution, the Hermitian current of The Current Algebra is conserved on the one-sided massless solution and its two-part form on the pair — itself the element $i[(\tilde\Xi_R\tilde\Xi_R^{*})^{\natural}+\tilde\Xi_L\tilde\Xi_L^{*}]$ — and $\tilde J_\Phi$ of the sum is not. And the spin-half fluid's non-closure and three transport choices belong to the spin-half fluid, not to the pair.

## Five-Sentence Summary

1. The complete polar word is a bijection from eight parameters on the N-Regular set, and it is a re-coordinatisation of one element rather than a split of it.
2. Its logarithmic derivative separates into four brackets of four types — scale, phase, boost, rotor — which in the fluid reading are four transport laws.
3. The phase gradient is the four-momentum and the boost is the four-velocity, unit timelike for every field because the inverse square is the frame factor appearing twice.
4. The mass term is the operator $\tilde\Xi_{0,L}=-\mathcal B_\Psi\tilde\Xi_{0,R}$ carrying no $\nu_m$, and the mass shell is the statement that the boost is a boost, a restatement with textbook geometric content that closes the plane-wave system.
5. The current reads the density and the boost, the spin reads the density and the rotor, neither reads the angle, and the word fails on the zero divisors, which are the one-sided fields rather than the zeros of the density.

## One-Sentence Version

In polar variables the Dirac pair reads the four-momentum off the angle, the four-velocity off the boost, the mass off a frame factor rather than a number, and the current and spin off disjoint triples of the eight parameters, with the whole parametrisation failing only on the zero divisors that the one-sided fields occupy.

## What This Simplification Omits

- The norms section, the derivation details of the word's existence, the non-relativistic limit section, the comparison of what the polar word adds, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the boost expansion and its positivity; the rotor expansion; the eight-parameter bijection; the N-Regular iff condition with its no-third-case statement; the two disciplines; the four-bracket logarithmic derivative with each type and its constancy condition; the fluid transport reading; the scale-as-multiplier remark; the plane-wave reduction; the momentum identification with $\vec p$ and $E$; the eikonal qualification; the velocity and momentum formulas with $\vec v$, $\gamma$ and the inverse-square reason; the unit timelike norm $-1$; the mass relation and its cancellation; $\nu_m$ as the norm of $\tilde\Upsilon_\Phi$; the standard-reading remark; the rest-frame sign; the squared-boost reason; the shell proposition with both directions and the objection's admission; the hyperboloid reading; the closure of the plane-wave system; the open general field; the current's four parameters; the bilinear's temporal/spatial comparison with its one-line reason and the odd-element conclusion; the spin formulas with the already-declared axis and the direction-not-plane remark; the three-row observable table; the angle's single location; the cone's real dimension six; the simultaneous factor failure; both physical families; the nodal-set contrast; the three things the failure does not mean; the two-factor decomposition; and the boundary-value result with its path dependence.
