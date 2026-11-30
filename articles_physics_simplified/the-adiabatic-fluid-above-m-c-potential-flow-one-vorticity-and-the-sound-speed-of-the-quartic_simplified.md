# __The Adiabatic Fluid Above $M_{\mathrm{VR}}$: Potential Flow, One Vorticity and the Sound Speed of the Quartic (simplified)__

----> <a href="../articles_physics/the-adiabatic-fluid-above-m-c-potential-flow-one-vorticity-and-the-sound-speed-of-the-quartic.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The corner converts the velocity into a gradient on the base — so the phase's flow is irrotational with quantised circulation, the quartic's sound speed grows with the amplitude, and the material derivative, which the parent could not write, exists only for the phase and not for the frame.

$$
\vec v=\frac{\partial S}{m},\qquad \nabla\times\vec v=0,\qquad \oint_{\mathcal{C}}\vec v\!\cdot\!d\vec l=\frac{2\pi n}{m},\qquad c_s^2=V''(A)=\bigl(\mu_{\Xi}+4\mu_s\bigr)+6\Lambda_4A^2
$$

The first two are the corner's gift and the third is the trap it springs: the trade is a substitution of one object for another, since a gradient on the base is a scalar's phase gradient and not the frame's derivative — so what the corner supplies is a worldline for the condensate's phase, which is the free theory's, and not for the fifteen.

| | the parent | the corner |
|---|---|---|
| the velocity | internal, $\mathfrak{u}(4)$-valued, twelve physical directions | a gradient on the base, one direction per label |
| the material derivative | does not exist — there is no trajectory | exists for the phase, not for the frame |
| the condensate's vorticity | not derived from the velocity | zero, identically |
| the connection's vorticity | dynamical, sourced, transported | unchanged |
| the continuity equation | covariant, on shell | the transport equation, exact |
| sound speeds at the vacuum | two, from the Hessian | two, growing with the amplitude |

A fluid with a zero vorticity and a dynamical vorticity sounds contradictory and is not: the zero is the condensate's and the dynamics is the connection's, and the parent's rung mark is precisely that these are two objects and not one.

## The Load-Bearing Ideas

### 1. The velocity becomes a gradient

$$
\Omega_{\imath}=U_{\mathrm{frm}}^{\dagger}D_{\imath}U_{\mathrm{frm}}\quad\longrightarrow\quad \Omega_{\imath}\ \text{replaced by}\ i\,\partial_{\imath}S\,\mathbb{1}\ \text{on the trace direction},
$$

with $\Omega$ (the frame's $\mathfrak{u}(4)$-valued velocity) giving way to $\partial_{\imath}S$ (a covector on the base), because on $\Xi=c\,e^{iS}\mathbb{1}$ the frame is the phase's and the polar velocity is the phase's gradient. The substitution is exact on that direction and approximate on the general matrix, and it changes the object's type: $\Omega$ lives on the fibre, $\partial S$ on the base.

### 2. Potential flow, and the circulation that is quantised

$$
\vec v=\frac{\partial S}{m}\quad\Longrightarrow\quad \nabla\times\vec v=\frac{1}{m}\nabla\times\nabla S=0
$$

for every single-valued $S$, so the corner's condensate is potential flow with no local rotation and no vortex line. The global statement is not zero and is the interesting one: around a non-contractible loop the phase can return to itself up to $2\pi n$, so $\oint\vec v\!\cdot\!d\vec l=2\pi n/m$ with $n$ an integer — the circulation is quantised, and here it is derived from the phase's single-valuedness rather than assumed.

Two statements must not be run together: the condensate's vorticity vanishes and the fluid's does not, since the fifteen connections keep $\mathbb{F}_{a,\imath\jmath}$ and its equation is untouched — so the corner's fluid is potential in one object and rotational in the other, and the two objects are the parent's two. And quantised circulation does not quantise the vorticity: the $2\pi n$ is a property of a gradient, the connection's vorticity is the gradient of nothing and its flux through a surface is not quantised in this chart.

### 3. The material derivative, and why it belongs to the phase

$$
\frac{d}{ds}\equiv\partial_{\imath}S\,\partial^{\imath},\qquad \frac{d\vec v}{ds}=\bigl(\partial_{\imath}S\,\partial^{\imath}\bigr)\partial_{\jmath}S=\tfrac12\partial_{\jmath}\bigl((\partial S)^2\bigr),
$$

so the acceleration is the gradient of the eikonal function's square, which is the gradient of the effective mass, and the corner's Euler equation is

$$
\frac{d\vec v}{ds}=-\nabla m_{\mathrm{eff}}(A),\qquad m^2_{\mathrm{eff}}(A)=\frac{V'(A)}{A},
$$

a force law in the ordinary sense: a material derivative on the left, the gradient of a potential on the right. The display is true and it is not the fluid's: the $d/ds$ is built from $\partial S$, so the trajectory it differentiates along is the condensate's, while the fifteen connections have no $d/ds$ at all, because their velocity $\Omega$ is the gradient of nothing. So *Euler equation* is the right name for the display and the wrong name for the object: it is the guidance equation of one scalar's phase, whose geometric-optics limit this is — the corner does not pay the parent's debt, it restates in the language of rays a force law the corpus already had. The cost is that the parent's exact chart has no $d/ds$ because it has no trajectory, and the corner has both because it has assumed a phase; a reader who wants an exact Euler equation and an exact material derivative is asking for a trajectory in a chart that has none.

### 4. The sound speed of the quartic

$$
p_k=\frac{\partial V}{\partial\rho_k},\qquad c_s^2\Big|_{\text{label }k}=\tfrac12\frac{\partial^2V}{\partial\rho_k^2},
$$

so in the eigenvalue chart the sound speed is half the Hessian's eigenvalue — the $\tfrac12$ is the label equation's — and the corner's contribution is that it is evaluated at an amplitude and not at the vacuum. In the canonically normalised trace amplitude the two coincide, and

$$
V(c)=\tfrac12\bigl(\mu_{\Xi}+4\mu_s\bigr)c^2+\tfrac12\Lambda_4c^4,\qquad c_s^2(c)=\bigl(\mu_{\Xi}+4\mu_s\bigr)+6\Lambda_4c^2 .
$$

The quartic's contribution is $6\Lambda_4c^2$ and the six is a count of contractions rather than a convention: a reader who reports $2\Lambda_4c^2$ has differentiated $\tfrac12\Lambda_4c^4$ twice as if it were quadratic, and one who reports $3\Lambda_4c^2$ has used $\tfrac14\Lambda_4c^4$.

Three properties, each a statement about the phase: the speed never vanishes for $\mu_{\Xi}>0$ and $\Lambda_4>0$, so the corner has no soft point on the trace direction, a vanishing sound speed being a phase transition whose symmetric-phase location is $\mu_{\Xi}=0$; the speed grows with the square of the amplitude, so the fluid is stiffer where the field is larger, the opposite of a gas, whose speed falls with density — the signature of a quartic, where the medium is its own pressure; and at the vacuum the quartic contributes nothing, so the corner's speed reduces to the tree-level one at zero amplitude. And there are two speeds and not four: above $M_{\mathrm{VR}}$ the labels are degenerate at the vacuum, so the trace direction and the fifteen traceless directions are the two eigenspaces, and the corner does not change that count, only evaluates the curvature away from the origin.

### 5. The continuity, and the exchange that is still there

$$
\partial\!\cdot\!\bigl(A^2\partial S\bigr)=0\qquad\Longleftrightarrow\qquad \partial\!\cdot\!\bigl(\rho\,\vec v\bigr)=0,\qquad \rho=A^2,
$$

which is the continuity equation of a compressible, source-free flow — compressible because the density is the amplitude squared and varies along the ray, source-free because the corner's continuity is an ordinary conservation law.

| current | ordinary conservation? | why |
|---|---|---|
| the condensate's, $\rho\vec v$ | yes | it is a gradient's flux |
| the fifteen, $j_{a,\imath}$ | no | the exchange $-g_4f_{abc}A_bj_c$ |

That is a reversal with respect to the parent, whose continuity is covariant and whose ordinary version fails; the corner's fluid has two currents, one conserved ordinarily and one not, and neither statement is approximate. And the baroclinic torque vanishes, in one line: the potential is a function of the labels only, so $\nabla p$ is parallel to $\nabla\rho$ label by label and the flow cannot generate vorticity from a pressure gradient — which says nothing about the connections' vorticity, sourced by the current rather than by a pressure gradient.

## Five-Sentence Summary

1. On the trace direction the polar velocity is replaced by the phase's gradient, changing the object's type from a fibre-valued frame derivative to a covector on the base.
2. The flow is therefore irrotational with quantised circulation $2\pi n/m$, while the fifteen connections keep their dynamical vorticity untouched.
3. A material derivative exists for the phase and gives $d\vec v/ds=-\nabla m_{\mathrm{eff}}$, a guidance equation rather than the fluid's Euler equation.
4. The quartic's sound speed is $(\mu_{\Xi}+4\mu_s)+6\Lambda_4c^2$, never vanishing for positive constants, growing with the amplitude, and reducing to the tree value at zero amplitude.
5. The condensate's continuity is an ordinary conservation law while the fifteen currents still fail ordinarily, and the baroclinic torque vanishes.

## One-Sentence Version

The corner makes the condensate's velocity a gradient with quantised circulation and its sound speed $(\mu_{\Xi}+4\mu_s)+6\Lambda_4c^2$, gives the phase a material derivative the frame never had, and leaves the fifteen connections' vorticity and failing continuity exactly as they were.

## What This Simplification Omits

- The checks list, the summary, the notation table and further reading; the position paragraph; the "empty half" objection is folded into the guidance-equation paragraph.

Kept: the four-part box; the six-row comparison table; the condensate-versus-connection reconciliation; the substitution and the change of type; the irrotationality and $2\pi n/m$; both must-not-run-together warnings; the material-derivative display and the force law; the Euler-name and unpaid-debt statements; the half-Hessian and $V''$ forms; $6\Lambda_4c^2$ with both wrong readings; the three properties with $\mu_{\Xi}=0$; the two-not-four count; the continuity identity; the two-current table; and the baroclinic remark.
