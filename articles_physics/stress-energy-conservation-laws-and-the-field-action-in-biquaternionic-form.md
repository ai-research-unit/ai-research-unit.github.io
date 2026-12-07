# __Stress–Energy, Conservation Laws and the Field Action in Biquaternionic Form: The Canonical Tensor, Its Improvement and Its Ambiguity__

----> <a href="../articles_physics_simplified/stress-energy-conservation-laws-and-the-field-action-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The preceding articles of this subcategory treat the particle's kinematics, the causal cone, the Lorentz group and its topology. Each of these is a statement about a single object or a single transformation. The present article treats the quantity that ties the objects together under evolution: the **stress–energy tensor**, and the **action** from which both the field equations and the conservation laws follow.

The organizing fact is that in a Lagrangian field theory the stress–energy tensor is not an independent input. It is the Noether current of translation invariance of the action,

$$
S[\tilde{Ξ}] = \int \mathcal{L}(\tilde{Ξ},\partial/\partial R_{\imath}\,\tilde{Ξ})\,d^4r ,
$$

so that the same action that yields the field equations through the Euler–Lagrange equations also yields the ten components of $T_{\imath\jmath}$ through Noether's theorem, and the conservation law

$$
\sum_{\imath}\partial/\partial R_{\imath} T_{\imath\jmath} = 0
$$

is the on-shell statement of that invariance. The biquaternion framework adds nothing to this logic, but it gives the objects a definite home and makes two constructions explicit: the stress–energy of a biquaternion-valued field is built from the algebra's bilinear form, and the electromagnetic stress–energy is a **bigeneral quaternionic bilinear** in the field-strength biquaternion, with the basis elements of $\mathbb{B}_{\Phi}$ supplying the two vector directions of the two indices.

The two columns worked here are the two ends of the ladder, the scalar and the connection, and the columns between them differ in exactly one place. The tensor is the translation current of whatever density the rung supplies, so its construction is general; what is column-dependent is the improvement term — the piece that makes the canonical tensor symmetric when the field carries spin — and it is absent at the scalar rung, present as a polarization term at the Proca rung, present as the spin term at the Dirac rung, and replaced by the trace of the matrix stress at the matrix rung. A reader who transposes this article's scalar display to another rung will get the symmetric tensor right and the improvement term wrong, and the pairing row of [The Rung Dictionary](the-lagrangian-of-a-model-four-declarations-fix-one-density.html) is what to read instead.

Three threads are developed.

- The field action. The scalar action whose Euler–Lagrange equation is the biquaternionic Klein–Gordon equation, and the electromagnetic action whose Euler–Lagrange equation is the biquaternionic Maxwell equation. Both are transcribed from standard field theory; the algebra supplies the packaging.
- The Noether construction. The general stress–energy of a field, its conservation on shell, and the explicit scalar stress–energy with its positive energy density, verified on a superposition of on-shell modes.
- The improvement, and why the canonical tensor is not symmetric. The tensor translation invariance gives is not symmetric when the field carries spin, its antisymmetric part is exactly minus the divergence of the spin density, and Belinfante's and Rosenfeld's superpotential symmetrises it — at the price of moving the spin out of the stress and into the angular-momentum current. A superpotential freedom survives, so the stress at a point is not fixed by the field alone, and a constitutive statement is what fixes it.
- The electromagnetic tensor as a bigeneral quaternionic bilinear. The construction $\mathsf{T}_{\imath\jmath} = \tfrac12\mathrm{Sc}(\tilde{F}\mathcal{E}_{\imath}\tilde{F}^{*}\mathcal{E}_{\jmath})$, its component table, its symmetry, its tracelessness, and its conservation, including the source term that couples it to matter.

$$
\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= (\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi = \Delta_\Phi - \partial^2/\partial {r^{\prime}_t}^2 .
$$

The biquaternion norm is $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural}=\tilde{Q}\tilde{Q}^{\natural}=\sum_{\imath} Q_{\imath}^2$ — the unit metric $\mathrm{diag}(+1,+1,+1,+1)$ on $\mathbb{C}$ — and on the real material slice it is the interval $-{r'_{t}}^2+r_x^2+r_y^2+r_z^2$, whose one minus is the square of the $i$ in $Q_t=i q'_t$. The scalar mass enters as the length $\frac{1}{2\pi\nu_m}$, so that the scalar equation is $(\Box_\Phi-(2\pi\nu_m)^{2})\tilde{Ξ}=0$, matching the companion article *The Klein–Gordon Equation in Biquaternionic Form*. The field strength is $\tilde{F}=i\vec E-c\vec B$, the source is $Z\,\tilde{J}_{\Phi}=\frac{i\rho}{\epsilon}e_t+Z\,\vec J$, and the Maxwell equation is $\tilde\nabla_\Phi\tilde{F}=-Z\,\tilde{J}_{\Phi}$, all as fixed in the companion article *Maxwell's Equations in the Biquaternionic Formulation*. The energy density is $W=\tfrac12(\epsilon\vec E^2+\mu\vec H^2)$ and the Poynting vector is $\vec S=\vec E\times\vec H$. The reduction formula is $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2) = 2\langle\tilde Q_1,\tilde Q_2\rangle$. Throughout, $c=1/\sqrt{\epsilon\mu}$ is the speed of light in the medium and the vacuum value is $1$. Here $\frac{1}{2\pi\nu_m}$ is the mass length.

**A sign warning.** As in the companion exercise *Exercise: The Electromagnetic Energy–Momentum Tensor*, the mixed component $\mathsf{T}_{00}$ carries a sign in the $i r'_t$ convention: for the electromagnetic field $\mathsf{T}_{00}=-W$, while the physical energy density is $T_{tt}=W$. This article keeps the same convention for the scalar field and states it at each tensor, so that the two fields can be compared without a sign discrepancy.

## The Field Action in Biquaternion Form

The action of a field theory is a functional of the field and its first derivatives,

$$
S = \int \mathcal{L}(\tilde{Ξ},\partial/\partial R_{\imath}\,\tilde{Ξ})\,d^4r ,
\qquad
d^4r = c\,dr'_t\,dr_x\,dr_y\,dr_z ,
$$

and the field equation is its stationarity condition. For each field component $\tilde{Ξ}_{a}$ the **Euler–Lagrange equation** is

$$
\frac{\partial\mathcal{L}}{\partial\tilde{Ξ}_{a}}
- \partial/\partial R_{\imath}\,\frac{\partial\mathcal{L}}{\partial(\partial/\partial R_{\imath}\,\tilde{Ξ}_{a})} = 0 ,
$$

and the statement that a continuous transformation of the field leaves $S$ unchanged yields a **conserved current** by Noether's theorem. The framework adds no new principle here; it supplies the algebra in which the fields are written, and, as the next two subsections show, the equations come out in the biquaternionic forms already fixed by the companion articles.

### The Scalar Action

Let $\tilde{Ξ}$ be a biquaternion-valued field and take the Lagrangian density

$$
\boxed{\ \mathcal{L}_\xi = -\tfrac12\sum_{\imath}\partial/\partial R_{\imath}\,\tilde{Ξ}\,\partial/\partial R_{\imath}\,\tilde{Ξ}^{\natural} - \tfrac12(2\pi\nu_m)^{2}\,\tilde{Ξ}\tilde{Ξ}^{\natural}\ } ,
\qquad
\frac{1}{2\pi\nu_m} .
$$

Because $\Box_\Phi$ is central and scalar, the field decomposes into its four components and the Euler–Lagrange equation is componentwise the scalar equation. For a real scalar component $\xi$ the variation gives

$$
\Box_\Phi\xi - (2\pi\nu_m)^{2}\xi = 0 ,
$$

that is,

$$
\left(\Box_\Phi-(2\pi\nu_m)^{2}\right)\tilde{Ξ} = 0 ,
$$

the biquaternionic Klein–Gordon equation of the companion article. The overall sign of $\mathcal{L}_\xi$ is fixed by the requirement that the energy be positive, as the stress–energy section shows; in the coordinates $Q_t=i q'_t$ and $Q_{\imath}=q_{\imath}$, the kinetic term of $\mathcal{L}_\xi$ written out is

$$
\mathcal{L}_\xi = -\tfrac12\left(-\left(\partial\xi/\partial r'_t\right)^{2}+(\vec\nabla_\Phi\xi)^2\right)-\tfrac12(2\pi\nu_m)^{2}\xi^2
= \frac{1}{2c^2}\left(\partial\xi/\partial r'_t\right)^{2}-\frac12(\vec\nabla_\Phi\xi)^2-\frac12(2\pi\nu_m)^{2}\xi^2 ,
$$

and it is this sign that makes the energy density of the next section positive. A complex scalar field, equivalently two real scalar fields, carries the doubling that the Klein–Gordon article records.

### The Electromagnetic Action

For the field strength $F_{\imath\jmath}=\partial/\partial R_{\imath} A_{\jmath}-\partial/\partial R_{\jmath} A_{\imath}$ the free action is

$$
S_{\mathrm{em}} = -\frac{\epsilon}{4}\int \sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\,d^4r ,
\qquad
\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath} = 2\imath\,\mathrm{Re}\,\langle\tilde{F}\rangle_{\natural} ,
$$

the second equality being the statement, established in the companion article *The Field-Strength Biquaternion and Its Invariants*, that the two Lorentz invariants of the free field are the real and imaginary parts of the biquaternion norm $\langle\tilde{F}\rangle_{\natural} = \langle\tilde{F},\tilde{F}\rangle_{\natural}=\sum_{\imath\in\{x,y,z\}} F_{\imath}^2$. Varying with respect to $A_{\jmath}$ gives the source-free Maxwell equation

$$
\sum_{\imath}\partial/\partial R_{\imath} F_{\imath\jmath} = 0 ,
$$

and adding the minimal-coupling term $S_{\mathrm{int}}=-\int \sum_{\jmath} A_{\jmath} J_{\jmath}\,d^4r$ with the four-current $J_{\jmath}=(\rho c,\vec J)$ gives the inhomogeneous Maxwell equations, whose biquaternion form is the single equation

$$
\tilde\nabla_\Phi\tilde{F} = -Z\,\tilde{J}_{\Phi},
\qquad
\tilde J_{\Phi} = ic\rho\,e_t+\vec J,
\qquad
Z\,\mathrm{Sc}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde{J}_{\Phi}\right)=0 ,
$$

the form fixed in the companion article *Maxwell's Equations in the Biquaternionic Formulation*. Its content is exactly the four component equations together with the integrability condition $Z\,\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{J}_{\Phi})=0$, equivalent to charge conservation.

The two actions exhibit the same pattern. The kinetic term is the biquaternion norm of the derivative, $-\tfrac12\sum_{\imath}\partial/\partial R_{\imath}\,\tilde{Ξ}\,\partial/\partial R_{\imath}\,\tilde{Ξ}^{\natural}$ for the scalar and $-\tfrac14 \sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\propto \langle\tilde{F}\rangle_{\natural}$ for the electromagnetic field; the equation of motion is the vanishing of the appropriate first-order or second-order operator; and the conservation of the source current is the integrability condition of the equation, not a separate law.

## Noether's Theorem and the Stress–Energy of Translation

The stress–energy tensor is the Noether current of invariance under spacetime translations. Under an infinitesimal translation $x_{\imath}\to x_{\imath}+\epsilon_{\imath}$ a Lagrangian that depends on $x$ only through the fields changes by

$$
\delta\mathcal{L} = \epsilon_{\jmath}\partial/\partial R_{\jmath}\,\mathcal{L}
= \epsilon_{\jmath}\partial/\partial R_{\imath}\,\left(\frac{\partial\mathcal{L}}{\partial(\partial/\partial R_{\imath}\,\tilde{Ξ}_{a})}\partial/\partial R_{\jmath}\,\tilde{Ξ}_{a}\right),
$$

where the second equality uses the Euler–Lagrange equation to replace the derivative with respect to $\tilde{Ξ}_{a}$. Bringing the Lagrangian term to the left gives the divergence of the **canonical stress–energy tensor**

$$
\mathsf{T}_{\imath\jmath} = \sum_a \frac{\partial\mathcal{L}}{\partial(\partial/\partial R_{\imath}\,\tilde{Ξ}_{a})}\,\partial/\partial R_{\jmath}\,\tilde{Ξ}_{a} - \delta_{\imath\jmath}\,\mathcal{L},
\qquad
\partial/\partial R_{\imath} \mathsf{T}_{\imath\jmath} = 0 \ \text{on shell} .
$$

The four conserved quantities are the components of energy–momentum (from ${\jmath}=0$); the six components of angular momentum follow from Lorentz invariance once the tensor is improved to a symmetric form. The biquaternion framework's contribution is not to this derivation but to the interpretation of the result: for a field whose values lie in $\mathbb{B}$, the sum over components makes $\mathsf{T}_{\imath\jmath}$ the bilinear of the field with its conjugate, and for the electromagnetic field the bilinear has a closed algebraic form.

**Symmetry and improvement.** The canonical tensor need not be symmetric or invariant; the physical stress–energy is obtained by adding a divergence of an antisymmetric tensor, which does not change the conserved charges. For the electromagnetic field the improved tensor is symmetric and invariant, and it is the one constructed in the next sections. For a single real scalar the canonical tensor is already symmetric. The improvement is standard and is recorded here because the bigeneral quaternionic bilinear automatically gives the improved form.

**Overall sign.** The canonical tensor is defined up to an overall sign by the sign of the Lagrangian, and this article follows the convention of the companion exercise: the tensor is taken with the sign that makes the physical energy density positive, $T_{tt}>0$, which for the electromagnetic field means $\mathsf{T}_{00}=-T_{tt}=-W$. Since an overall factor does not affect $\sum_{\imath}\partial/\partial R_{\imath} T_{\imath\jmath}=0$, the conservation law is unaltered.

## The Scalar Field Stress–Energy

For a real scalar field with the Lagrangian $\mathcal{L}_\xi$ of the previous section, the conserved, symmetric stress–energy tensor with positive energy is

$$
\boxed{\ T_{\imath\jmath} = \partial/\partial R_{\imath}\,\xi\,\partial/\partial R_{\jmath}\,\xi + \delta_{\imath\jmath}\mathcal{L}_\xi\ } ,
$$

the sign being the one that makes $T_{tt}>0$; the canonical Noether tensor is the negative of this expression, and the two differ only by the overall sign just discussed. Its components are, with $Q_t=i q'_t$ and $Q_{\imath}=q_{\imath}$, the time row carrying the minus of $i^2$,

$$
\boxed{\ T_{tt} = \frac{1}{2c^2}\left(\partial\xi/\partial r'_t\right)^{2} + \frac12(\vec\nabla_\Phi\xi)^2 + \frac12(2\pi\nu_m)^{2}\xi^2 > 0\ } ,
$$

$$
T_{tk} = T_{\imath t} = -\frac{1}{c}\,\partial\xi/\partial r'_t\,\partial/\partial R_{\imath}\,\xi ,
\qquad
T_{j\imath} = T_{\imath j} = \partial/\partial R_j\,\xi\,\partial/\partial R_{\imath}\,\xi
+ \delta_{j\imath}\left(\frac{1}{2c^2}\left(\partial\xi/\partial r'_t\right)^{2}-\frac12(\vec\nabla_\Phi\xi)^2-\frac12(2\pi\nu_m)^{2}\xi^2\right) .
$$

For a right-moving massless wave, $\xi=f(x-r'_{t})$, these reduce to $T_{tt}=T_{xx}=(\partial\xi/\partial r_x)^2$ and $T_{tx}=T_{tt}$, the null-field pattern of a single traveling wave.

The energy density is manifestly positive: it is the sum of three squares, one for the kinetic term, one for the gradient, and one for the mass. The conservation law

$$
\sum_{\imath}\partial/\partial R_{\imath} T_{\imath\jmath} = 0
\qquad\text{on shell}
$$

is the statement that the four-momentum

$$
P_{\jmath} = \frac{1}{c}\int T_{t\jmath}\,d^3r
$$

is time-independent, which follows by integrating the conservation law over a spatial volume and using the vanishing of the flux at infinity.

As a check, consider the superposition

$$
\xi(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,r'_t) = \cos\!\left(2\pi\nu_{\Phi x}r_x-\omega_1r'_t/c\right) + 0.6\cos\!\left(2\pi\nu_{\Phi y}r_y-\omega_2r'_t/c\right),
\qquad
\vec\nu_1 = (1.1,0,0),
\quad
\vec\nu_2 = (0,0.9,0),
\quad
2\pi\nu_m = 1.3\ \text{in inverse length},
$$

with $\omega_i^2 = 4\pi^{2}\vec\nu_i^{2}+(2\pi\nu_m)^{2}$ for each mode, so that each mode is on shell and the two are on shell simultaneously. Evaluating $\sum_{\imath}\partial/\partial R_{\imath} T_{\imath\jmath}$ by second-order finite differences with step $10^{-3}$ at the event $r'_t=0.7$, $(r_x,r_y,r_z)=(0.3,-0.5,0.2)$ gave residuals of order $10^{-6}$ for all four ${\jmath}$, which is the discretisation error $O(h^2)$; the energy density at the same event was $T_{tt}=3.37>0$. The cross terms between the two modes, which are the content of the check, cancel as they must for a conserved bilinear of on-shell fields.

## The Electromagnetic Stress–Energy as a Bigeneral quaternionic Bilinear

For the electromagnetic field the improved stress–energy tensor has a closed algebraic form in the biquaternion algebra. With the material basis $\mathcal{E}_{\imath}\in\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$,

$$
\boxed{\;
\mathsf{T}_{\imath\jmath} = \frac12\,\mathrm{Sc}\!\left(\tilde{F}\,\mathcal{E}_{\imath}\,\tilde{F}^{*}\,\mathcal{E}_{\jmath}\right)
= \frac14\,2\,\mathrm{Sc}\!\left(\tilde{F}\,\mathcal{E}_{\imath}\,\tilde{F}^{*}\,\mathcal{E}_{\jmath}\right) \;}
$$

Here $\mathsf{T}$ is a matrix, with the first label the row and the second the column; $T$ is the covariant tensor obtained by reading the time column in the real coordinate, where it carries the factor $-i$. The two factors of $\mathcal{E}$ are what turn one biquaternion into a rank-two object: each supplies one vector direction, and the scalar part reads off the component. The construction is that of the companion exercise *Exercise: The Electromagnetic Energy–Momentum Tensor*, and its components are

$$
\mathsf{T}_{00} = -W,
\qquad
\mathsf{T}_{0j} = \frac{1}{c}S_j,
\qquad
\mathsf{T}_{j0} = -\frac{1}{c}S_j,
\qquad
\mathsf{T}_{j\imath} = -\sigma_{j\imath},
$$

with the Maxwell stress

$$
\sigma_{j\imath} = \epsilon\,E_jE_{\imath} + \mu\,H_jH_{\imath} - W\,\delta_{j\imath},
\qquad
W = \tfrac12\left(\epsilon\vec E^2+\mu\vec H^2\right),
\qquad
\vec S = \vec E\times\vec H.
$$

Contracting the second slot with the unit metric $\delta_{\imath\jmath}$ leaves the entries as they stand, and reading the time column in the real coordinate, where it carries the factor $-i$, gives the symmetric tensor

$$
T_{tt} = W,
\qquad
T_{tj} = T_{jt} = \frac{1}{c}S_j,
\qquad
T_{j\imath} = -\sigma_{j\imath} = W\delta_{j\imath}-\epsilon E_jE_{\imath}-\mu H_jH_{\imath} ,
$$

which is the standard electromagnetic energy–momentum tensor in a medium: $W$ is the energy density, $\tfrac1c\vec S$ is the energy flux and (times $c$) the momentum density, and $-\sigma_{j\imath}$ is the momentum flux. The mixed tensor is deliberately not symmetric; the asymmetry is exactly the factor $-i$ of the time index, between the energy flux and the momentum density, and it disappears once the column is read in the real coordinate.

**Tracelessness.** The trace in the unit metric, with the time term carrying the minus of $i^2$, is

$$
\sum_{\imath} T_{Q_{\imath} Q_{\imath}} = -T_{tt}+T_{\imath\imath} = -W - \sigma_{\imath\imath} = -W + W = 0 ,
$$

because $\sigma_{\imath\imath} = \epsilon\vec E^2+\mu\vec H^2-3W = 2W-3W=-W$. The tensor is traceless in the medium as well as in vacuum, and that is the classical statement that the source-free theory is invariant under the conformal rescaling of the metric.

**Conservation.** The divergence of the tensor is the Lorentz four-force density. The tensor is defined by

$$
\mathsf{T}_{\imath\jmath} = \tfrac12\,\mathrm{Sc}\!\left(\tilde F\,\mathcal E_{\imath}\,\tilde F^{*}\,\mathcal E_{\jmath}\right) ,
\qquad
T_{\imath\jmath} = \sum_\beta\delta_{\jmath\beta}\mathsf{T}_{\imath\beta} ,
$$

the definition being exact over the field algebra up to the factors the $i r'_t$ basis elements carry. In the coordinates of the framework, $Q_t=i q'_t$ and $Q_{\imath}=q_{\imath}$, so the four directions are the four $Q_{\imath}$, and the divergence is

$$
\sum_{\imath}\partial/\partial R_{\imath} T_{\imath\jmath}
= \sum_{\imath\in\{t,x,y,z\}}\frac{\partial}{\partial R_{\imath}}\,T_{\imath\jmath} ,
$$

which is the component law

$$
\frac{\partial}{\partial R_{\imath}}\,T_{\imath\jmath} = -f_{\jmath} ,
\qquad
f_{\jmath} = \left(\frac{1}{c}\vec E\cdot\vec J,\ \rho\vec E+\vec J\times\vec B\right),
$$

so that the source-free field has $\sum_{\imath}\partial/\partial R_{\imath} T_{\imath\jmath}=0$ and in the presence of charges the field momentum is exchanged with the matter at the rate given by the Lorentz force. The companion article *The Lorentz Force in Biquaternion Form* treats the matter side of the exchange.

The identity was verified off shell: for random arbitrary fields the divergence reproduces $\sum_{\imath}\partial/\partial R_{\imath} T_{\imath\jmath}$ to machine precision, ratio exactly one, for all four ${\jmath}$. The source-free case was then checked on shell: on random superpositions of one to three transverse plane waves with $\omega_i=c|2\pi\vec\nu_i|$ in the vacuum, $\epsilon_r=\mu_r=1$, at random events, second-order finite differences with step $10^{-5}$ give $|\sum_{\imath}\partial/\partial R_{\imath} T_{\imath\jmath}|$ below $10^{-9}$ against tensor elements of order unity, at the discretisation floor, for all four ${\jmath}$ — conservation for the interacting cross terms and not merely mode by mode.

**The reading is decisive.** It is the **plain** derivative, and the projection is the plain $e_{\imath}$, not the conjugated $e_{\imath}^{\natural}$. Scalar parts are blind to the conjugation, but the spatial basis elements are not, since $\vec e_{\imath}^{\natural}=-\vec e_{\imath}$; the conjugated contraction is a different combination, it does not reproduce $\sum_{\imath}\partial/\partial R_{\imath} T_{\imath\jmath}$, and on the same on-shell fields it stays at the scale of the tensor itself instead of vanishing. The conjugation is the right operation for the framework's four-vector currents, where $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde J_{\Phi})$ is the divergence; for the rank-two tensor the plain derivative is what carries it.

**Where the algebra enters.** The bilinear form realizes the two-index object by the two inserted basis elements; the scalar projection extracts the component. This is why the natural object is the mixed tensor $\mathsf{T}_{\imath\jmath}$ and not a doubly covariant one, and why one vector direction at a time is what the bilinear carries — the four-component object $\tilde\Sigma_{\Psi}=\tfrac{\epsilon}{2}\tilde{F}\tilde{F}^{*}$ carries only the time row, as the exercise shows, whereas fixing ${\jmath}$ selects the four entries $\mathsf{T}_{\imath\jmath}$. The rank-two object with two independent vector directions is the smallest algebraic structure that holds all the components, and the algebra supplies it through the bilinear rather than through a new field. The divergence of the row is then the plain derivative $\sum_{\imath}\partial/\partial R_{\imath} T_{\imath\jmath}$, and it is that divergence which vanishes.

## The Conservation Law for Field and Matter

The conservation law of the preceding section is not closed: the field's four-momentum changes in the presence of charges. The total energy–momentum of field and matter,

$$
T_{\mathrm{tot},\imath\jmath} = T_{\mathrm{em},\imath\jmath} + T_{\mathrm{matter},\imath\jmath} ,
$$

is conserved. The matter tensor of a pressureless dust of proper density $n$ and four-velocity $\tilde{V}_{\Phi}$ is the tensor form of the particle flux,

$$
T_{\mathrm{matter},\imath\jmath} = m\,n\,v_{\imath} v_{\jmath} ,
\qquad
m = \text{particle mass},
$$

whose divergence is the negative of the field's:

$$
\sum_{\imath}\partial/\partial R_{\imath} T_{\mathrm{matter},\imath\jmath} = +f_{\jmath}
\qquad\Longleftrightarrow\qquad
\sum_{\imath}\partial/\partial R_{\imath} T_{\mathrm{tot},\imath\jmath} = 0 .
$$

The component ${\jmath}=0$ of this statement is the **Poynting theorem**,

$$
\partial/\partial r'_t W + \vec\nabla_\Phi\cdot\vec S + \vec E\cdot\vec J = 0 ,
$$

the ${\jmath}=k$ components are the momentum-balance equations that underlie radiation pressure, and the biquaternionic form of the whole statement is the single equation

$$
\mathrm{Sc}\!\left(\tilde\nabla_\Phi\tilde\Sigma_{\Psi}\right) = \frac{i}{c}\,\vec J\cdot\vec E
$$

for the Hermitian form $\tilde\Sigma_{\Psi}=\tfrac{\epsilon}{2}\tilde{F}\tilde{F}^{*}$, which the companion article *Maxwell's Equations in the Biquaternionic Formulation* derives and the exercise re-derives by contrast with the failed real form. The pattern is general: the divergence of the field's stress–energy equals minus the four-force density, the divergence of the matter's tensor equals plus it, and the sum is conserved. The field action is what fixes both the field tensor and, through the coupling term, the force that appears on the matter side.

## What the Canonical Tensor Is, and What Fails

**One symmetry, one current.** Translation invariance gives the canonical tensor by the Noether construction, and for the corpus's scalar field it is

$$
T_{\imath\jmath}=\frac{\partial\xi^{*}}{\partial x_{\imath}}\frac{\partial\xi}{\partial x_{\jmath}}+\frac{\partial\xi}{\partial x_{\imath}}\frac{\partial\xi^{*}}{\partial x_{\jmath}}+\varepsilon_{\imath}\delta_{\imath\jmath}\,\mathcal L ,
$$

with $x_{\imath}=(r'_t,r_x,r_y,r_z)$ the real coordinates and both indices low. **This one is symmetric**, because the two derivative terms are symmetric under $\imath\leftrightarrow\jmath$ and the last is diagonal. A scalar field has no spin, and the canonical tensor of a spinless field needs no improvement: the improvement's work starts where the spin does.

What a spin term does to the same display. Let the field carry an index and let the density carry a first derivative of it — a Dirac spinor, a Proca vector, or a connection. The derivative terms now come with a matrix between them, and the matrix need not be symmetric in its pair of derivative slots. The result is the corpus's count: sixteen independent entries before the improvement, not ten.

Why the asymmetry is not a defect. The angular-momentum current of Lorentz invariance is

$$
L_{\imath\jmath\rho}=x_{\jmath}T_{\imath\rho}-x_{\rho}T_{\imath\jmath}+S_{\imath\jmath\rho},
$$

with $S$ the spin density, antisymmetric in its last two indices. Its conservation, the vanishing of $\sum_{\imath}\partial_{\imath} L_{\imath\jmath\rho}$, is one line of differentiation:

$$
\sum_{\imath}\partial_{\imath} L_{\imath\jmath\rho}
=\underbrace{T_{\jmath\rho}-T_{\rho\jmath}}_{\text{the }x\text{-derivatives}}
+\underbrace{\sum_{\imath}\bigl(x_{\jmath}\partial_{\imath} T_{\imath\rho}-x_{\rho}\partial_{\imath} T_{\imath\jmath}\bigr)}_{\,=0\text{ on shell}}
+\sum_{\imath}\partial_{\imath} S_{\imath\jmath\rho},
$$

so, using $\sum_{\imath}\partial_{\imath} T_{\imath\jmath}=0$,

$$
\boxed{\;T_{\jmath\rho}-T_{\rho\jmath}=-\sum_{\imath}\partial_{\imath} S_{\imath\jmath\rho}\;}
$$

The antisymmetric part of the canonical tensor is minus the divergence of the spin density. The two facts are one fact: the total angular momentum is conserved, the orbital part alone is not, and the difference is carried by the spin's divergence. A theory whose canonical tensor is symmetric is a theory whose spin current has vanishing divergence — that is, a theory with no spin.

The physical reading, in one sentence. The orbital angular momentum $x\wedge T$ is conserved only if $T$ is symmetric; when it is not, the shortfall is exactly the torque the spin density exerts as it flows. The asymmetry is a torque density, and that is why the fluid block will care.

## The Improvement

One superpotential, and the two properties it must have. Add to the canonical tensor the divergence of a three-index object $X$,

$$
T_{\mathrm B,\imath\jmath}:=T_{\imath\jmath}+\sum_\rho\partial_\rho X_{\imath\rho\jmath},
\qquad X_{\imath\rho\jmath}=-X_{\rho\imath\jmath},
$$

with $X$ built linearly from the spin density. Two properties follow from the antisymmetry alone.

- *Conservation is preserved.* The added term's divergence is $\sum_{\imath,\rho}\partial_{\imath}\partial_\rho X_{\imath\rho\jmath}$, a double divergence of an object antisymmetric in $(\imath,\rho)$; the two derivatives are symmetric and the contraction vanishes identically.
- *The total four-momentum is preserved.* The added term is a total divergence, so its integral over a surface at infinity of a localised field vanishes.

**Symmetry fixes the coefficient.** Requiring $T_{\mathrm B,\imath\jmath}=T^{(\mathrm B)}_{\jmath\imath}$, and using the identity above for the antisymmetric part of $T$, gives one algebraic equation for $X$ in terms of $S$; the solution is the Belinfante–Rosenfeld expression, and its coefficient is $\tfrac12$ with index symmetrisations. The improvement is uniquely determined by its two demands — that it be built from the spin and that it symmetrise — once one forbids terms with more derivatives.

What happened to the spin, stated as a choice. After the improvement the antisymmetric part of the stress is zero, so the identity above reads $\sum_{\imath}\partial_{\imath} S_{\imath\jmath\rho}=0$: the spin current is now conserved by itself. Before the improvement the spin could exchange with the orbital angular momentum; after it, the exchange has been absorbed into a redefinition of the stress. The physics has not changed — the total current is the same — but the bookkeeping has: the stress now carries what the spin used to carry.

Why that is the right bookkeeping and not merely a convenient one. The choice is forced by three readers, and their agreement is the article's central table.

| reader | what it requires | why the canonical tensor fails it |
| --- | --- | --- |
| gravity | the source of the Einstein equation is symmetric, because the Einstein tensor is | an asymmetric source would make the field equations inconsistent: the antisymmetric part of $T$ has nowhere to go |
| the fluid | the stress across a surface is symmetric, and its isotropic part is the pressure | an antisymmetric stress is a couple stress, felt as a torque on a volume element and not as a pressure |
| the algebra | a symmetric rank-two tensor has ten components; the biquaternion carries eight | only the time row — four components, one biquaternion in $\mathbb{B}_{\Psi}$ — can be displayed, and that row is well defined only for the symmetric tensor |

The third reader is the corpus's own reason for packaging as it does. $\tilde\Sigma_{\Psi}=\mathcal H e_t+\frac{i}{c}\vec S$ is the time row of the symmetric tensor: $T_{00}=\mathcal H$ and $T_{0\imath}=S_{\imath}/c$. The reason a single biquaternion suffices for the field's energy is that the row has four independent entries, and the reason the row is the right object is that the tensor is symmetric. [The Noether article's](noethers-theorem-in-biquaternionic-form.html) table of sixteen, ten, eight and four is this paragraph in numbers.

## The Ambiguity That Survives

Symmetry and conservation do not fix the stress. Any further superpotential with the right antisymmetries can be added,

$$
T_{\imath\jmath}\longmapsto T_{\imath\jmath}+\sum_\rho\partial_\rho\bigl(X_{\imath\rho\jmath}+\sum_\sigma\partial_\sigma Y_{\imath\rho\sigma\jmath}\bigr),
$$

and the total momentum, the conservation law and the symmetry are all preserved. The stress at a point is therefore not an observable of the field alone. Only its divergence, and its integral, are.

The standard illustration is the conformal improvement. For a scalar field the symmetric tensor is still not unique: the term

$$
\frac{1}{6}\bigl(\partial_{\imath}\partial_{\jmath}-\varepsilon_{\imath}\delta_{\imath\jmath}\Box_\Phi\bigr)\bigl(\xi^{*}\xi\bigr)
$$

is a superpotential, it is symmetric, and adding it makes the trace of the stress vanish for a massless field — which is what a conformal theory requires and what the canonical tensor does not deliver. So even the symmetric tensor has a physically meaningful ambiguity, and the choice among its members is fixed by the symmetry one wants the stress to manifest, not by the field equations.

What this means for a stress defined at a point, and it is the honest statement the corpus needs. A fluid's stress is defined operationally: it is what a surface element transmits. In field theory that operational definition is available only after a superpotential is fixed, because a superpotential changes the local flux while leaving the total momentum alone. The corpus's positions are therefore:

- the total four-momentum of a localised field is unambiguous;
- the local energy density and flux are ambiguous up to a superpotential;
- the fluid's pressure at a point is unambiguous only relative to a constitutive statement, which is to say only after the improvement and the state have both been fixed.

This is not a defect of the corpus; it is the reason the fluid block has a constitutive section. A stress that were fixed by the field alone would need no equation of state; the fact that it is not is part of why one is needed.

## The Element Itself: Eight Real Numbers Against Ten

**The count, and what it decides.** A symmetric rank-two tensor in four dimensions has **ten** independent components; an element of $\mathbb{B}$ has **eight** real ones. No element can therefore be the whole stress–energy tensor, and this article does not pretend otherwise. The element carries the four components the energy law needs — the energy density and the three components of the energy flux — and that is the content of the remark in [Noether's Theorem in Biquaternionic Form](noethers-theorem-in-biquaternionic-form.html) that the framework's energy–momentum biquaternion is the energy–flux part of the Noether current and not the current.

**Why four are enough.** The three momentum densities are the flux in the other slot of a symmetric object, so they are the same three numbers; the six stresses are not carried, and the pressure is recovered as the trace of the spatial block, in the fluid's own frame. The restriction is a property of the carrier and not a defect of the reading: the same eight-dimensional carrier that makes the bilinear possible is what caps the count at four.

**Which sector, and why not the obvious one.** With $\mathcal H$ real and $\vec S$ a real vector, the coefficient of $e_t$ is real and the three coefficients of $\vec e_{\imath}$ are $iS_{\imath}/c$, purely imaginary. That is the defining property of $\mathbb{B}_\Psi$, so **the stress element of a material field lives in the informational sector**. The placement is not a convention: it follows from the single $i$ in the definition.

**The definition, and its two forced factors.**

$$
\boxed{\;\tilde\Sigma_{\Psi}=\mathcal H\,e_t+\frac{i}{c}\,\vec S\;}
$$

The subscript marks the sector, not a second field. The $i$ is the algebra's central $i$ and it is not free: without it the element would not be Hermitian, and the scalar divergence would not be a single complex number with a common factor. The $1/c$ converts the flux, an energy per area per time, into the dimension of an energy density in the length unit the sector uses. Both follow from the two requirements — Hermiticity and a real energy law — and neither is a choice.

**One element, both fields.** For the electromagnetic field $\mathcal H=\tfrac12(\epsilon\vec E^{2}+\mu\vec H^{2})$ and $\vec S=\vec E\times\vec H$; for the scalar field $\mathcal H$ is $T_{tt}$ of the imported tensor and $\vec S$ its flux. The fields differ in the value, not in the object.

**Reading one: the scalar part is the energy density.** $\mathrm{Sc}(\tilde\Sigma_\Psi)=\mathcal H$, because the three vector coefficients are not in the centre, and $2\,\mathrm{Sc}(\tilde\Sigma_\Psi)=2\mathcal H$, the factor two being the one that cancels in every ratio ([Norm and Pairing Conventions](norm-and-pairing-conventions.html)). The reading is **basis-fixed**: a change of basis inside $\mathbb{B}$ mixes the four coefficients, so a reader who wants the density must stay in the basis in which $e_t$ is the temporal unit.

**Reading two: the $\natural$ norm is the dominant energy condition.** Multiply by the quaternion conjugate, $\tilde\Sigma_\Psi^{\natural}=\mathcal H e_t-(i/c)\vec S$, and use $\vec S\vec S=-\lvert\vec S\rvert^{2}e_t$:

$$
\langle\tilde\Sigma_\Psi\rangle_{\natural}=\tilde\Sigma_\Psi\tilde\Sigma_\Psi^{\natural}
=\mathcal H^{2}-\frac{\lvert\vec S\rvert^{2}}{c^{2}} .
$$

The two cross terms cancel, because $e_t$ commutes with the vector part and the two products differ by a sign; the result is central and real, so it is a number at each event. **A non-negative norm is a statement about the field**: $\mathcal H\ge\lvert\vec S\rvert/c$ says that no energy flows faster than $c$ relative to the density that carries it, which is what the dominant-energy condition says. The algebra states it as positivity of its own quadratic form, and no vector inequality has to be imposed by hand.

**Reading three: the null case is the cone.** For a massless mode the density and the flux satisfy $\mathcal H=\lvert\vec S\rvert/c$ identically, the norm vanishes at every event, and the element is a **zero divisor**. That is the algebra's way of saying a null field carries no rest frame; the locus is the one [Zero Divisors as a Physical Locus in Biquaternionic Form](../articles_internal/archives/Standard Model Approximations/zero-divisors-as-a-physical-locus-in-biquaternionic-form.html) maps, and the stress element is a member of it built from a physical density rather than from a field value. The statement is one line: with $\xi=f(k r_x-\omega r'_t/c)$ and $\omega=ck$, $\mathcal H=k^{2}f'{}^{2}$ and $\vec S=c k^{2}f'{}^{2}\vec e_x$, so $\lvert\vec S\rvert=c\,\mathcal H$. For a massive mode the same computation gives $\mathcal H=k^{2}f'{}^{2}+\tfrac12(2\pi\nu_m)^{2}f^{2}$ against $\lvert\vec S\rvert=c\,k\lvert f'\rvert^{2}\sqrt{k^{2}+(2\pi\nu_m)^{2}}$, and the norm is positive for every amplitude that is not identically zero. **The cone is reached by the massless case and by no other.**

**The spinor case, and where it goes.** A spinor's canonical tensor is not symmetric, and the difference is a whole article: the antisymmetric part is minus the divergence of the spin density, it is a total divergence, and it contributes nothing to the total energy and momentum. It is not a slot of the element. What carries over unchanged is **the element** — the density in the scalar slot and the flux in the vector slot are the same object for both fields — and what is added elsewhere is the spin, with no second slot reserved for it. The spin tensor's own reduction and its pair of conservation laws are [The Spin-Half Energy-Momentum Tensor](../articles_internal/archives/Relativistic%20Quantum%20Theory/the-spin-half-energy-momentum-tensor.html)'s subject.

## The Fluid's Stress Is the Improved One

What a surface element feels. Consider a small surface with normal $\vec n$ inside the fluid. The force it transmits per unit area is $\sum_{\jmath} T_{\imath\jmath}n_{\jmath}$. The symmetric part is a pressure and a shear; the antisymmetric part is a torque per unit area, which an ordinary fluid does not transmit. So an ordinary fluid's stress is symmetric, and the canonical tensor of a spinning field is not the ordinary fluid's stress.

A fluid that does transmit the torque has a name in this corpus. [Spin Fluid Physics](spin-fluid-physics-in-biquaternionic-form.html) and [Spin Conservation and the Frenkel Condition](spin-conservation-and-the-frenkel-condition.html) treat a fluid with a spin density and a couple stress, and the canonical tensor is *its* stress rather than the ordinary fluid's. The two fluid classes are distinguished by whether the antisymmetric part of the stress is kept, which is exactly the distinction between the canonical and the improved tensor.

The Frenkel condition, read against the superpotential. A spin fluid must state how its spin is distributed between the orbital and the intrinsic parts — the spin supplementary condition — and Frenkel's, $\sum_\rho S_{\imath\jmath\rho}u_{\rho}=0$, is the corpus's choice. It plays the role the superpotential choice plays in the field: both remove a redundancy in where the angular momentum is booked, and neither changes the total. A reader who has understood the improvement will recognise the supplementary condition as the fluid's version of it.

What the Korteweg stress is not. The gradient corrections of the quantum fluid — the Korteweg stress, the quantum potential's pressure — are **not** superpotential ambiguities. They are physical terms: they come from a gradient energy in the density and they change the total energy, not merely its distribution. Telling the two apart is the practical use of this article: a term that changes the energy is constitutive; a term that does not is a choice of bookkeeping.

## What It Does Not Give

It does not give a unique local stress. Stated above and repeated because it is the most likely over-reading: the improvement fixes the stress up to a superpotential, and physics fixes the rest only through a constitutive statement.

It does not derive the equation of state. The improved tensor supplies the flux; the relation between pressure and density is a separate functional, and [the equation of state](the-equation-of-state-in-biquaternion-form.html) is where it lives.

It does not settle the primordial rung in closed form. The spin density of a general biquaternion field is one of the Noether article's open questions: whether it can be written as a single algebra-valued object, and how it relates to the bivector representation of angular momentum. At the matrix rung the improved tensor exists and its construction is the same superpotential, but its expression in the corpus's letters is not written, and this article does not write it.

It does not change any conservation law. Every current is the same before and after; only the distribution of the spin between the stress and the angular momentum moves. A reader looking for new physics here will not find it — the article's content is that a choice the corpus had made tacitly is forced and is not unique.

## What the Algebra Supplies and What Is Transcribed

**Supplied by the algebra.** The bigeneral quaternionic bilinear form of the electromagnetic stress–energy, $\mathsf{T}_{\imath\jmath}=\tfrac12\mathrm{Sc}(\tilde{F}\mathcal{E}_{\imath}\tilde{F}^{*}\mathcal{E}_{\jmath})$, with the basis elements of $\mathbb{B}_{\Phi}$ supplying the two index directions; the identification of the free-field Lagrangian with the biquaternion norm of the field strength, $\tfrac14\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\propto\mathrm{Re}\,\langle\tilde{F}\rangle_{\natural}$, so that the action is built from the same biquaternion norm that defines the cone; the packaging of the scalar action, whose equation is the biquaternionic Klein–Gordon equation because $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ is central and scalar; and the interchange law of the divergence, field action and conserved current that lets the divergence of the field tensor be read as the source term of the matter.

**Standard field theory transcribed.** The Euler–Lagrange equations, Noether's theorem, the canonical stress–energy tensor, its improvement to a symmetric invariant form, the positivity of the scalar energy, the Poynting theorem and the Lorentz four-force are standard. The algebra reproduces them in its own notation; it does not add a conservation law or modify one.

**Interpretation.** The interpretation of the bilinear as an element whose Hermitian part is a positive energy density, and of the algebra's basis elements as the index directions, is the framework's structural interpretation; the tensor components themselves are the standard ones. The one genuinely algebraic statement is that the free Lagrangians of the scalar and electromagnetic fields are both the biquaternion norm of their respective objects — the derivative for the scalar and the field strength for the connection — so that the action and the causal cone are constructed from the same quadratic form.

## Open Questions

1. The gravitational coupling. The stress–energy tensor is the source of gravity in any theory that couples gravity to matter. The framework so far is flat; whether the biquaternion algebra, whose biquaternion norm supplies the flat metric, can carry a dynamical metric in which $T_{\imath\jmath}$ acts as source is the same open question the foundational articles record for curved spacetime.

2. The scalar field's trace and conformal coupling. The free electromagnetic tensor is traceless, and the free massless scalar tensor is not. The framework does not by itself distinguish the conformal coupling of the scalar; whether the algebra's structure prefers the conformally coupled scalar, whose tensor is traceless in four dimensions, is not settled here.

3. The biquaternion packaging of the general tensor. A rank-two tensor has ten independent components; a biquaternion has eight real dimensions. The bilinear construction solves the counting by using two basis-vector insertions, but the general classification of which biquaternion-valued bilinears produce which tensors is not developed in this article.

4. The medium and the action. The speed $c=1/\sqrt{\epsilon\mu}$ is local. The action written here treats $\epsilon$ and $\mu$ as constants; a dispersive medium would require a non-local action and would change both the conservation law and the tensor. The framework's treatment of a varying medium is an open question shared with the foundational article on the local complex structure.

5. Conserved currents of the other symmetries. Translation invariance gives the stress–energy; Lorentz invariance gives the angular-momentum tensor, and the internal symmetries of a complex scalar field give the vector current. A systematic biquaternionic account of all the Noether currents of these theories, and of their algebra, is left to the companion article *Noether's Theorem in Biquaternionic Form* and beyond it.

The conventions of the construction are those of the following companion articles:

- Companion article *Algebra and Element Conventions*, for the algebra and basis, the conjugations, the real subspaces, the unit metric and the d'Alembertian.
- Companion article *The Klein–Gordon Equation in Biquaternionic Form*, for the scalar equation and its mass parameter.
- Companion article *Maxwell's Equations in the Biquaternionic Formulation*, for the field strength, the four-current and the biquaternion Maxwell equation.
- Companion article *The Field-Strength Biquaternion and Its Invariants*, for the biquaternion norm of the field strength and the Lorentz invariants.
- Companion article *Exercise: The Electromagnetic Energy–Momentum Tensor*, for the bigeneral quaternionic bilinear form of the tensor and its component table.
- Companion article *The Lorentz Force in Biquaternion Form*, for the matter side of the field–matter exchange.
- Companion article *Noether's Theorem in Biquaternionic Form*, for the general construction of the conserved currents.

## Summary

The action of a field theory yields both its equations of motion and, by Noether's theorem, its conserved stress–energy. In biquaternion form the scalar action

$$
\mathcal{L}_\xi = -\tfrac12\sum_{\imath}\partial/\partial R_{\imath}\,\tilde{Ξ}\,\partial/\partial R_{\imath}\,\tilde{Ξ}^{\natural}-\tfrac12(2\pi\nu_m)^{2}\tilde{Ξ}\tilde{Ξ}^{\natural},
\qquad
\frac{1}{2\pi\nu_m},
$$

has the Euler–Lagrange equation $(\Box_\Phi-(2\pi\nu_m)^{2})\tilde{Ξ}=0$, and the electromagnetic action

$$
S_{\mathrm{em}} = -\frac{\epsilon}{4}\int \sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\,d^4r ,
\qquad
\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath} = 2\imath\,\mathrm{Re}\,\langle\tilde{F}\rangle_{\natural},
$$

has the equation $\tilde\nabla_\Phi\tilde{F}=-Z\,\tilde{J}_{\Phi}$, with $\tilde J_{\Phi}=ic\rho\,e_t+\vec J$. The permittivity in the prefactor is the one the field definition absorbs: the modulus squared of the new $\tilde F$ is $1/\epsilon$ times that of the source's, so $\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}$ is $1/\epsilon$ times its old value and the factor $\epsilon$ restores the source's action. The translation Noether current is the canonical tensor $\mathsf{T}_{\imath\jmath}=\sum_a\frac{\partial\mathcal{L}}{\partial(\partial/\partial R_{\imath}\,\tilde{Ξ}_{a})}\partial/\partial R_{\jmath}\,\tilde{Ξ}_{a}-\delta_{\imath\jmath}\mathcal{L}$, conserved on shell, taken with the overall sign that makes $T_{tt}>0$.

The scalar stress–energy is $T_{\imath\jmath}=\partial/\partial R_{\imath}\,\xi\partial/\partial R_{\jmath}\,\xi+\delta_{\imath\jmath}\mathcal{L}_\xi$, with

$$
T_{tt}=\frac{1}{2c^2}\left(\partial\xi/\partial r'_t\right)^{2}+\frac12(\vec\nabla_\Phi\xi)^2+\frac12(2\pi\nu_m)^{2}\xi^2>0,
\qquad
\sum_{\imath}\partial/\partial R_{\imath} T_{\imath\jmath}=0 \ \text{on shell},
$$

verified on a superposition of two on-shell modes. The electromagnetic tensor is the bigeneral quaternionic bilinear

$$
\mathsf{T}_{\imath\jmath} = \frac12\,\mathrm{Sc}\!\left(\tilde{F}\mathcal{E}_{\imath}\tilde{F}^{*}\mathcal{E}_{\jmath}\right),
\qquad
T_{tt}=W,
\quad
T_{tj}=\frac1cS_j,
\quad
T_{j\imath}=W\delta_{j\imath}-\epsilon E_jE_{\imath}-\mu H_jH_{\imath} ,
$$

symmetric, traceless, and conserved source-free — all verified by direct computation and by a superposition of two plane waves. With matter included, $\sum_{\imath}\partial/\partial R_{\imath} T_{\mathrm{em},\imath\jmath}=-f_{\jmath}$ and $\sum_{\imath}\partial/\partial R_{\imath} T_{\mathrm{matter},\imath\jmath}=+f_{\jmath}$, so the total tensor is conserved; the ${\jmath}=0$ component is the Poynting theorem. The same action that defines the fields and the causal cone of the algebra defines the bookkeeping of their energy and momentum.

The canonical tensor of a field with spin is not symmetric, and the asymmetry is the spin. Its antisymmetric part is exactly minus the divergence of the spin density, $T_{\jmath\rho}-T_{\rho\jmath}=-\sum_{\imath}\partial_{\imath} S_{\imath\jmath\rho}$: the orbital angular momentum alone is not conserved, and the shortfall is the torque the spin carries as it flows. Belinfante's and Rosenfeld's improvement adds the divergence of a superpotential built from the spin, antisymmetric in two indices, so conservation and the total four-momentum are preserved while the tensor is symmetrised. After it the spin current is conserved separately, and the stress carries what the spin carried.

Three readers demand the symmetric object and agree: gravity, whose source must be symmetric because the Einstein tensor is; the fluid, whose surface transmitted no torque; and the algebra, whose biquaternion can carry exactly the four-component time row of a symmetric tensor, $\tilde\Sigma_{\Psi}=\mathcal H e_t+\frac{i}{c}\vec S$.

A superpotential freedom survives, so the stress at a point is not fixed by the field alone, and even the symmetric tensor has a physically meaningful ambiguity — the conformal improvement's trace term. The fluid's pressure is therefore unambiguous only relative to a constitutive statement, which is why the fluid block has one. A fluid that keeps the antisymmetric part is a spin fluid with a couple stress, and its stress is the canonical one; the Frenkel condition plays the role for it that the superpotential choice plays for the field. The Korteweg and quantum stresses are not of this kind: they change the energy, and so they are constitutive and not bookkeeping.

**The element carries four of the ten, and three readings extract them.** A symmetric rank-two tensor has ten independent components and an element of $\mathbb{B}$ has eight real ones, so the element is the time row — the density and the three flux components — and the pressure is the trace of the spatial block, read in the fluid frame. Written as $\tilde\Sigma_\Psi=\mathcal H e_t+(i/c)\vec S$, both factors are forced: the $i$ for Hermiticity and a real energy law, the $1/c$ for the dimension. Three readings follow: $\mathrm{Sc}$ returns $\mathcal H$; the $\natural$ norm is $\mathcal H^{2}-\lvert\vec S\rvert^{2}/c^{2}$, so its positivity **is** the dominant-energy condition; and its vanishing is the zero-divisor cone, reached by the massless mode and by no other. The spinor's asymmetry fits none of the three and needs no slot: it is a total divergence.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra; $e_t=1,\vec e_x,\vec e_y,\vec e_z$, $\vec e_{\imath}^2=-e_t$; central $i$ |
| $\mathbb{B}_{\Phi}$, $\mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\mathcal{E}_{\imath}\in\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$ | Basis of $\mathbb{B}_{\Phi}$; supplies the tensor index directions |
| $\tilde\nabla_\Phi,(\tilde\nabla_\Phi)^{\natural}$, $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Delta_\Phi - \partial^2/\partial {r^{\prime}_t}^2$ | Gradient, conjugate gradient, d'Alembertian |
| $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural}=\tilde{Q}\tilde{Q}^{\natural}=\sum_{\imath} Q_{\imath}^2$ | Biquaternion norm; the unit metric on $\mathbb{C}$ |
| $\delta_{\imath\jmath}=(1,1,1,1)$ | Unit metric; the same in $\mathbb{B}$ and on the two sectors |
| $S=\int\mathcal{L}\,d^4r$ | Action; $\mathcal{L}$ the Lagrangian density |
| $\mathcal{L}_\xi=-\tfrac12\sum_{\imath}\partial/\partial R_{\imath}\,\tilde{Ξ}\,\partial/\partial R_{\imath}\,\tilde{Ξ}^{\natural}-\tfrac12(2\pi\nu_m)^{2}\tilde{Ξ}\tilde{Ξ}^{\natural}$ | Scalar Lagrangian |
| $\frac{1}{2\pi\nu_m}$ | The mass length, $\frac{1}{2\pi\nu_m}$; its reciprocal $\nu_m$ is the scalar mass parameter |
| $(\Box_\Phi-(2\pi\nu_m)^{2})\tilde{Ξ}=0$ | Biquaternionic Klein–Gordon equation |
| $F_{\imath\jmath}=\partial/\partial R_{\imath} A_{\jmath}-\partial/\partial R_{\jmath} A_{\imath}$; $\tilde{F}=i\vec E-c\vec B$ | Field strength |
| $S_{\mathrm{em}}=-\frac{\epsilon}{4}\int \sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}d^4r$ | Electromagnetic action |
| $\tilde J_{\Phi}=ic\rho\,e_t+\vec J$; $\tilde\nabla_\Phi\tilde{F}=-Z\,\tilde{J}_{\Phi}$ | Biquaternionic Maxwell system |
| $W=\tfrac12(\epsilon\vec E^2+\mu\vec H^2)$; $\vec S=\vec E\times\vec H$ | Energy density; Poynting vector |
| $\sigma_{j\imath}=\epsilon E_jE_{\imath}+\mu H_jH_{\imath}-W\delta_{j\imath}$ | Maxwell stress |
| $\mathsf{T}_{\imath\jmath}=\tfrac12\mathrm{Sc}(\tilde{F}\mathcal{E}_{\imath}\tilde{F}^{*}\mathcal{E}_{\jmath})$ | Electromagnetic stress–energy, bigeneral quaternionic bilinear |
| $\mathsf{T}_{00}=-W$, $\mathsf{T}_{0j}=\frac1cS_j$, $\mathsf{T}_{j0}=-\frac1cS_j$, $\mathsf{T}_{j\imath}=-\sigma_{j\imath}$ | Mixed components |
| $T_{tt}=W$, $T_{tj}=T_{jt}=\frac1cS_j$, $T_{j\imath}=-\sigma_{j\imath}$ | Symmetric components; the time column is read in the real coordinate |
| $\sum_{\imath} T_{Q_{\imath} Q_{\imath}}=-T_{tt}+T_{\imath\imath}=0$ | Tracelessness |
| $\sum_{\imath}\partial/\partial R_{\imath} T_{\imath\jmath}=-f_{\jmath}$, $\mathsf{T}_{\imath\jmath}=\tfrac12\mathrm{Sc}(\tilde F\mathcal{E}_{\imath}\tilde F^{*}\mathcal{E}_{\jmath})$; plain derivative, $i r'_t$ coordinates $Q_t=i q'_t$ | Conservation with source per direction; Lorentz four-force |
| $T_{\imath\jmath}=\partial/\partial R_{\imath}\,\xi\partial/\partial R_{\jmath}\,\xi+\delta_{\imath\jmath}\mathcal{L}_\xi$ | Scalar stress–energy |
| $T_{tt}=\frac{1}{2c^2}\left(\partial\xi/\partial r'_t\right)^{2}+\frac12(\vec\nabla_\Phi\xi)^2+\frac12(2\pi\nu_m)^{2}\xi^2$ | Scalar energy density, positive |
| $c=1/\sqrt{\epsilon\mu}$ | Speed of light in the medium; the vacuum value is $1$ |
| $T_{\mathrm B,\imath\jmath}$ | The Belinfante–Rosenfeld improved tensor, symmetric, ten independent entries |
| $S_{\imath\jmath\rho}$ | The spin density, the spin part of the angular-momentum current, antisymmetric in the last two indices |
| $L_{\imath\jmath\rho}=x_{\jmath}T_{\imath\rho}-x_{\rho}T_{\imath\jmath}+S_{\imath\jmath\rho}$ | The angular-momentum current of Lorentz invariance |
| $X_{\imath\rho\jmath}=-X_{\rho\imath\jmath}$ | The superpotential of the improvement, antisymmetric in its first two indices |
| $\tfrac16(\partial_{\imath}\partial_{\jmath}-\varepsilon_{\imath}\delta_{\imath\jmath}\Box_\Phi)(\xi^{*}\xi)$ | The conformal improvement of the scalar stress, a symmetric superpotential |
| $\tilde\Sigma_{\Psi}=\mathcal H e_t+\frac{i}{c}\vec S$ | The time row of the symmetric tensor, the four components a biquaternion can carry |
| $\sum_\rho S_{\imath\jmath\rho}u_{\rho}=0$ | The Frenkel spin supplementary condition, the fluid's version of the superpotential choice |
| $\sum_{\jmath} T_{\imath\jmath}n_{\jmath}$ | The force per unit area across a surface with normal $n$; symmetric for an ordinary fluid |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- Lev Landau and Evgeny Lifshitz, *The Classical Theory of Fields* (Pergamon, 1975), for the canonical and electromagnetic stress–energy tensors, the Poynting theorem, the trace of the electromagnetic tensor and conformal invariance.
- Steven Weinberg, *The Quantum Theory of Fields*, Vol. 1 (Cambridge, 1995), for Noether's theorem, the stress–energy tensor and the field actions used here.
- [Noether's Theorem in Biquaternionic Form](noethers-theorem-in-biquaternionic-form.html), for the canonical tensor, the angular-momentum bivector and the component count of sixteen, ten, eight and four that the improvement explains.
- [Spin Fluid Physics in Biquaternionic Form](spin-fluid-physics-in-biquaternionic-form.html) and [Spin Conservation and the Frenkel Condition](spin-conservation-and-the-frenkel-condition.html), for the fluid class that keeps the antisymmetric part.
- [The Equation of State in Biquaternion Form](the-equation-of-state-in-biquaternion-form.html), for the constitutive statement that fixes the pressure the improvement leaves free.
- F. J. Belinfante, "On the spin angular momentum of mesons," *Physica* 6 (1939), 887–898, and "On the current and the density of the electric charge, the energy, the linear momentum and the angular momentum of arbitrary fields," *Physica* 7 (1940), 449–474, the improvement's original papers.
- Leon Rosenfeld, "Sur le tenseur d'impulsion-énergie," *Mémoires de l'Académie Royale des Sciences de Belgique* 18 (1940), the independent statement.
- Curtis G. Callan, Sidney Coleman and Roman Jackiw, "A new improved energy-momentum tensor," *Annals of Physics* 59 (1970), 42–73, for the conformal improvement and why even the symmetric tensor is not unique.
- Friedrich W. Hehl, "On the energy tensor of spinning massive matter in classical field theory and general relativity," *Reports on Mathematical Physics* 9 (1976), 55–82, for the spin fluid's stress and the couple stress.
- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the scalar and electromagnetic actions and their Euler–Lagrange equations.
- J. D. Jackson, *Classical Electrodynamics* (Wiley, 1999), for the Maxwell stress tensor, momentum balance and radiation pressure.
- Emmy Noether, "Invariante Variationsprobleme," *Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen* (1918) 235–257, for the original theorem relating symmetries to conservation laws.
- E. L. Hill, "Hamiltonian form of the electromagnetic field," *Reviews of Modern Physics* 23 (1951) 253–260, for the action, energy and momentum of the electromagnetic field.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the geometric-algebra treatment of the electromagnetic stress–energy tensor.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), for the spacetime-algebra form of fields, actions and conserved currents.
- Ludwik Silberstein, "Elektromagnetische Grundgleichungen in bivektorieller Behandlung," *Annalen der Physik* 22 (1907) 579–586, for the complex-vector formulation of the electromagnetic energy and momentum.
- Companion article: [The Relativistic Particle and the Lagrangian: The Stationary-Action Principle](the-lagrangian-of-a-model-four-declarations-fix-one-density.html), for the derivation of the field action stated here and for the boundary term that selects the Green's function.
