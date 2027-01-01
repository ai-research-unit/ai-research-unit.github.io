# __The Nodal Set and Quantized Circulation (simplified)__

----> <a href="../articles_physics/the-nodal-set-and-quantized-circulation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The scalar flow is irrotational everywhere except on the set where the field vanishes, and around that set the circulation is an integer multiple of $1/\nu_m$ — the first statement being the closure of the velocity one-form and the second Stokes' theorem around a loop that links a nodal line.

**Symbols:** $S_{\tilde\Xi}$ the action with $\theta_{\mathrm{pha}}=2\pi S_{\tilde\Xi}$ the phase; $\lVert\tilde\Xi\rVert$ the amplitude; $\tilde V_\Phi=\tilde\nabla_\Phi S_{\tilde\Xi}/m$ the velocity with $v_{\Phi,\imath}=\frac{1}{m}\partial S_{\tilde\Xi}/\partial R_{\imath}$; $\omega_{\imath\jmath}$ the vorticity; $\kappa$ the circulation; $\kappa_1=1/\nu_m$ the quantum of circulation; $n\in\mathbb{Z}$ the winding number; $\rho_{\mathrm{num}}$ the density; $\digamma_{\mathrm{qnt}}=-\frac{1}{8\pi^2\nu_m}\frac{\Box_\Phi\lVert\tilde\Xi\rVert}{\lVert\tilde\Xi\rVert}$; $w_{\mathrm{qnt}}=\rho_{\mathrm{num}}\digamma_{\mathrm{qnt}}$; $f(r)$ the core amplitude.

## The Load-Bearing Ideas

### 1. The closure, and its one exception

The velocity one-form is closed wherever the action is twice differentiable: $\omega_{\imath\jmath}=\partial_{\imath} v_{\Phi,\jmath}-\partial_{\jmath} v_{\Phi,\imath}=0$, a statement about mixed partial derivatives that needs nothing from the field equation. It needs only that the action exist, and the action exists wherever the amplitude is non-zero, since $\tilde\Xi=\lVert\tilde\Xi\rVert e^{i2\pi S_{\tilde\Xi}}e_t$ implies $S_{\tilde\Xi}=\frac{1}{2\pi}\arctan(\text{imaginary part}/\text{real part})$ up to an additive constant made local by the multivaluedness. Where the amplitude vanishes the ratio is undefined, the action does not exist, and the closure has nothing to say — so the irrotationality is exact on the complement of the nodal set and vacuous on it, and that is why the circulation can be non-zero: a loop linking a node cannot be contracted to a point without crossing it.

### 2. The nodal set has codimension two

The norm is $\langle\tilde\Xi\rangle_\natural=\lVert\tilde\Xi\rVert^2e^{2i\theta_{\mathrm{pha}}}$, which vanishes exactly where the amplitude does, so the nodal set is the zero set of the amplitude, reached where the field sits at the cone's apex. The codimension is two: one complex value means two real conditions, so the nodal set is a curve in three dimensions and a two-surface in four, and a loop that links the curve cannot shrink away. For a field of general value the cone is reached away from the apex, but for the central scalar the two conditions coincide.

### 3. The circulation is the winding times $1/\nu_m$

The phase is single valued only up to the winding number: going once around the loop the field returns to its value, so $\theta_{\mathrm{pha}}$ returns with $+2\pi n$, $n\in\mathbb{Z}$, the degree of the map from the link (a circle) into the phase circle (also a circle), a homotopy invariant that cannot change under a deformation never vanishing on the link. Then $\kappa=\oint\tilde V_\Phi\cdot d\vec l=\frac{1}{m}\oint\nabla S_{\tilde\Xi}\cdot d\vec l=\frac{1}{2\pi\nu_m}\oint\nabla\theta_{\mathrm{pha}}\cdot d\vec l=\frac{cn}{\nu_m}$, using $\vec\nabla_\Phi S_{\tilde\Xi}=\frac{1}{2\pi}\nabla\theta_{\mathrm{pha}}$ and then the winding; the quantum of circulation is $\kappa_1=1/\nu_m$, the second form using $\nu_m=m$. The result is exact, independent of the loop's shape and radius and of the amplitude profile: only the map's degree enters.

The object integrated is the mechanical momentum over the mass, and the physical three-velocity is a different integral: $\tilde V_\Phi=\tilde P_\Phi/m$ is the flow variable of the word, while $\vec v=\vec p/(m\gamma)$. Checked numerically on a vortex profile with $\theta_{\mathrm{pha}}=n\arctan(r_y/r_x)$ and an amplitude vanishing on the axis, $f(r)=Ar e^{-r^2/2\sigma^2}$: at radii $R=0.3$, $0.8$, $2.0$ the winding $1$ gives $6.283\,185\,307$ at every radius, winding $2$ gives $12.566\,370\,614$ and winding $-1$ gives $-6.283\,185\,307$, each agreeing with $2\pi n$ to the last bit, the residual at most $4\times10^{-16}$ and pure roundoff. The sign of the charge is the orientation of the loop and nothing else: reversing the loop reverses $\kappa$ and leaves $|n|$ unchanged.

### 4. The current and the quantum energy are regular at the node

The velocity diverges at the node and the current does not, because the density vanishes faster: with a winding $n$ the phase gradient is $n\vec u_{\mathrm{azi}}/r$, so $|\vec v|=\frac{|n|}{2\pi mr}$ diverges as $r\to0$, while with a linear core $f(r)=Ar$ the density is $\rho_{\mathrm{num}}=A^2r^2$ and $|\vec J_\Phi|=\rho_{\mathrm{num}}|\vec v|=\frac{A^2h|n|}{2\pi m}r\to0$. The product is regular at the node and vanishes there, and this is not a coincidence of the linear profile: any core amplitude vanishing faster than $r^{1/2}$ gives a vanishing current, and a linear core is the generic behaviour. The node is a stagnation point of the current and not a singularity of it: a reader who computes $|\vec v|$ and finds $1/r$ has found the gradient of the phase and not an observable.

The quantum potential diverges while the quantum energy stays finite and negative: for the linear core with no axial dependence the box is the transverse Laplacian, $\Box_\Phi\lVert\tilde\Xi\rVert=\frac{1}{r}\frac{\partial}{\partial r}(r\frac{\partial f}{\partial r})=\frac{A}{r}$, so $\Box_\Phi\lVert\tilde\Xi\rVert/\lVert\tilde\Xi\rVert=1/r^2$ and $\digamma_{\mathrm{qnt}}=-\frac{1}{8\pi^2\nu_m}\frac{1}{r^2}$, diverging as $-1/r^2$. The quantum energy density is the density times the potential, $w_{\mathrm{qnt}}=\rho_{\mathrm{num}}\digamma_{\mathrm{qnt}}=-\frac{1}{8\pi^2\nu_m}(A^2r^2)\frac{1}{r^2}=-\frac{A^2}{8\pi^2m}$, a constant; checked on a grid from $r=0.05$ to $r=0.5$ with $A=1.3$, $\digamma_{\mathrm{qnt}}r^2$ came out as $-0.500\,000\,000$ at three radii and $w_{\mathrm{qnt}}$ as $-0.845\,000\,000$ against $-A^2/2=-0.845$ exactly. A negative quantum energy density is not a negative energy: the total quantum energy of a state is the integral of a positive quantity.

### 5. The vortex ansatz leaves the profile to the field equation

With $\tilde\Xi=f(r)e^{in\omicron_{\mathrm{ang}}}e^{-ik_tr_t^{\prime}}e_t$, $f$ real and positive away from the axis, the transport equation is satisfied identically, because the phase depends only on the angle and the density only on the radius. The amplitude equation becomes one ordinary differential equation, $4\pi^2\nu_t^2-\frac{n^2}{r^2}=4\pi^2\nu_m^2-\frac{\Box_\Phi f}{f}$, that is $\frac{1}{r}\frac{\partial}{\partial r}(r\frac{\partial f}{\partial r})=(4\pi^2\nu_m^2-4\pi^2\nu_t^2)f+\frac{n^2}{r^2}f$. The winding enters in exactly one place, the centrifugal term $+n^2f/r^2$: repulsive for every $n\neq0$, it forces $f$ to vanish at the axis, and the power of the vanishing is fixed by the indicial behaviour; the equation fixes the behaviour near the axis and the decay at infinity and leaves the constant $A$ undetermined. So the winding is compatible with the field equation's structure while the profile is not determined by it.

### 6. Why the charge is the algebra's

The winding is a class of the field's map into the algebra's group of invertibles, not a property of a phase function: on the complement of the nodal set the field is invertible, so it takes values in that group. A shift of the action constant on the loop changes nothing and a shift not constant is a different winding, so the phase is a coordinate and the class is the object: the wrong reading treats $\theta_{\mathrm{pha}}(r_0)=0$ and $\theta_{\mathrm{pha}}(r_0)=2\pi$ as different states, while the right reading lets only statements about the field's values count, so the winding is the degree and the integer is the charge. Under a local transformation $\tilde\Xi\mapsto\tilde\Xi e^{i\theta_{\mathrm{cph}}}e_t$ with a single-valued unit central element the winding is unchanged; the node is where the redundant coordinate has no value, not where the field has no value — so it is a defect of the description and a feature of the state at once.

For a field of general value the node can sit on the cone away from the apex: $\tilde Q=\frac12(e_t+i\vec e_x)$ has $\langle\tilde Q\rangle_\natural=\frac14+(i/2)^2=\frac14-\frac14=0$ while $\tilde Q\neq0$ — a zero divisor, not the zero element, for which the polar decomposition does not exist. This is why the node is a property of the algebra and not of a probability density.

### 7. What is established, interpreted, and not claimed

Established: the closure on the complement of the nodal set, the codimension two, the circulation $cn/\nu_m$ with its independence, and the regularity of the current and the energy. Interpretation: that $1/\nu_m$ should be read as a superfluid's quantum of circulation — the formula and the algebra are the same, but the corpus's field is not a superfluid. Not claimed: that the corpus's field is a superfluid order parameter, that a vortex solution exists for any particular mass, or that the quantisation is observable; the claim is the conditional one — if a field has a winding, its circulation is quantised. Nor does the article claim a dynamics: it is kinematical, and the existence and stability of a nodal solution are separate questions.

**The reading.** The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The circulation theorem belongs to the element and its phase winding, not to a probability. See [The Relativistic Quantum Space as a Fluid](../articles_physics/the-relativistic-quantum-space-as-a-fluid.html), §*The Probability Fluid and the Pilot Wave*.

## Five-Sentence Summary

1. The velocity one-form is closed wherever the action is twice differentiable, which is wherever the amplitude is non-zero.
2. The nodal set is the zero set of the amplitude and has codimension two, so a loop can link it and cannot shrink away.
3. The phase's winding around such a loop is an integer, and the circulation is that integer times $1/\nu_m$, independent of loop shape, radius and profile.
4. The current and the quantum energy density are regular at the node, the velocity's divergence and the potential's $-1/r^2$ being cancelled by the vanishing density.
5. The winding enters the field equation only as a centrifugal term, and the charge is a class of the field's map into the group of invertibles, not a property of a phase function.

## One-Sentence Version

The scalar flow is irrotational off the nodal set, and around a nodal line the circulation is $h n/m$ for an integer $n$, the degree of the field's phase map.

## What This Simplification Omits

- The open questions, the summary, the notation table, the further reading, and the detailed indicial and asymptotic analysis of the radial equation.

Kept: the claim; the symbol list; the closure with the arctan reconstruction and the vacuity argument; the norm, the codimension and the general-field contrast; the winding, the four-step circulation chain, $\kappa_1$, and the exactness claim; the momentum-versus-three-velocity remark; the vortex check with all radii and residues, $4\times10^{-16}$; the sign/orientation statement; the $1/r$ velocity and vanishing current with the $r^{1/2}$ threshold and the stagnation reading; the $-1/r^2$ potential, the constant energy density with $A=1.3$, $-0.500\,000\,000$, $-0.845\,000\,000$ and $-A^2/2$; the negative-density sign remark; the vortex ansatz with both equations and the centrifugal term; the class-of-map argument, the two readings, local invariance, and the node-as-coordinate remark; the zero-divisor example with its computation; and the full established/interpretation/not-claimed ledger including the kinematical limit.
