# __Linearized Gravity in Biquaternionic Form__

----> <a href="../articles_physics_simplified/linearized-gravity-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Linearized gravity is general relativity's weak-field limit. The metric is the flat interval plus a small perturbation,

$$
\sum_{\imath,\jmath}g_{\imath\jmath}\,\mathrm{d}r_{\imath}\,\mathrm{d}r_{\jmath} = -c^2\mathrm{d}r_t^{\prime 2}+\mathrm{d}r_x^2+\mathrm{d}r_y^2+\mathrm{d}r_z^2+\sum_{\imath,\jmath}h_{\imath\jmath}\,\mathrm{d}r_{\imath}\,\mathrm{d}r_{\jmath},\qquad |h_{\imath\jmath}| \ll 1,
$$

and the field equations are expanded to first order in $h$. What results is a linear theory of a symmetric rank-two field $h_{\imath\jmath}$ that has the shape of a connection theory: a redundancy, an invariant field strength (the linearized Riemann tensor), a trace-reversal, a harmonic fixing condition in which the vacuum equations reduce to a wave equation, and two propagating polarizations. It is the gravitational analogue of Maxwell's theory, and it is the setting in which gravitational waves are computed.

The parent article, *Curved Spacetime and the Biquaternion Framework*, established that the biquaternion algebra can **carry** a curved metric by a frame field $\tilde{E}_{\Phi,\imath}(x) \in \mathbb{B}_{\Phi}$ with

$$
g_{\imath\jmath} = \langle \tilde{E}_{\Phi,\imath}, \tilde{E}_{\Phi,\jmath}\rangle_{\natural},
$$

and that the algebra then supplies the pointwise $SL(2,\mathbb{C})$, its vector representation, and its Lie algebra. It established just as firmly that the algebra supplies none of the dynamics: no action, no field equation for $\tilde{E}_{\Phi,\imath}$, and no counterpart of diffeomorphism invariance. Linearized gravity is the smallest setting in which those two statements can be tested against each other, because it linearizes the frame route into a definite kinematic structure and asks how much of the theory that structure actually contains.

The answer developed here is narrower than the title might suggest, and it is worth stating at the outset.

- **Established, and recomputed below.** A metric perturbation $h_{\imath\jmath}$ is carried by a frame perturbation $\delta\tilde{E}_{\Phi,\imath} \in \mathbb{B}_{\Phi}$ through
  $h_{\imath\jmath} = \langle \varepsilon_{\imath}, \delta\tilde{E}_{\Phi,\jmath}\rangle_{\natural} + \langle \delta\tilde{E}_{\Phi,\imath}, \varepsilon_{\jmath}\rangle_{\natural}$,
  and every symmetric $h_{\imath\jmath}$ arises this way. The sixteen frame components split as $16 = 10 + 6$, the six-dimensional kernel being the infinitesimal local Lorentz transformations. The linearized local transformation $\delta\tilde{E}_{\Phi,\imath} \mapsto \delta\tilde{E}_{\Phi,\imath} - \partial/\partial x_{\imath}\,\tilde Q_{\Phi,\mathrm d}$ with $\tilde Q_{\Phi,\mathrm d} \in \mathbb{B}_{\Phi}$ reproduces $h_{\imath\jmath} \mapsto h_{\imath\jmath} - \partial/\partial x_{\imath}\,\zeta_{\jmath} - \partial/\partial x_{\jmath}\,\zeta_{\imath}$. The trace-reversal $\bar{h}_{00}=h_{00}+\tfrac{1}{2}h$, $\bar{h}_{0k}=h_{0k}$ and $\bar{h}_{\imath l}=h_{\imath l}-\tfrac{1}{2}h\,\delta_{\imath l}$ is carried by the frame shift $\bar{\delta\tilde{E}_{\Phi}}_{\imath} = \delta\tilde{E}_{\Phi,\imath} - \tfrac{1}{4}h\,\varepsilon_{\imath}$ with $h = 2\sum_{\jmath}\langle\varepsilon_{\mathrm{du},\jmath}, \delta\tilde{E}_{\Phi,\jmath}\rangle_{\natural}$, and the linearized Riemann tensor is invariant under the local transformation. In harmonic fixing condition the linearized vacuum equation is $\Box_\Phi\bar{h}_{\imath\jmath} = 0$, and a transverse-traceless plane wave satisfies it with nonvanishing Riemann curvature.
- **The structural finding.** The metric perturbation is **not** an element of the material sector $\mathbb{B}_{\Phi}$, and not a single biquaternion at all. The natural single-biquaternion carrier of a symmetric $h_{\imath\jmath}$,
  $\sum_{\imath\jmath} h_{\imath\jmath}\,\varepsilon_{\imath}\varepsilon_{\jmath}^{\natural}$, equals $h\,e_t$, with $h$ the trace of $h_{\imath\jmath}$: it is blind to the scalar-free part of $h$, which is exactly the part that carries the gravitational-wave polarizations. A biquaternion has eight real dimensions and a symmetric rank-two tensor in four dimensions has ten components, so no single biquaternion can be $h_{\imath\jmath}$. The field lives in the frame perturbation — an $\mathbb{B}_{\Phi}$-valued one-form — not in one algebra element.
- **Interpretation and gap, left visible.** The algebra supplies no action and no field equation, so the wave equation is transcribed, not derived; it supplies no representation of diffeomorphism invariance, so the redundancy's *origin* is outside the framework even though its *form* can be written in the framework's notation. The coupling to matter, whose source is the symmetric rank-two energy–momentum tensor, is not derived, and the coupling constant $8\pi G/c^4$ is not fixed by the algebra. These are labelled as gaps in the sections where they arise.

**What this article is and is not.** It is a computation of how the frame route of the parent article linearizes, and a comparison of the result with standard linearized gravity. It is not a derivation of general relativity from the biquaternion algebra, and it does not claim that the algebra predicts the linearized Einstein equation. The linear theory is transcribed into the framework's notation; the framework's contribution is the sector structure of the carrier and the form of the local transformation, both of which are checked, and neither of which is a dynamics.

The body is written in the biquaternion algebra. An action on an element is written as it acts, $\tilde Q\mapsto a\tilde Qb$, and a basis operator appears only where the operator itself is the subject, in *The Fermionic Coupling at First Order*. The gamma matrices appear only in the final section, *The Legacy Pauli Gamma Formulation*, which is a translation table and not a second formulation.

The framework's conventions are used here and are not restated. The material basis $\varepsilon_{\imath}$ of $\mathbb{B}_{\Phi}$, the real coordinates $x_{\imath}=(r'_{t},r_x,r_y,r_z)$ of the material frame and the biquaternionic d'Alembertian $\Box_\Phi$ are those of *Frame and Metric Conventions* and *Operator and Calculus Conventions*, and every pairing written here is the quaternionic form $\langle\cdot,\cdot\rangle_{\natural}$ of *Norm and Pairing Conventions*. The plain form is a different pairing and is not used. There is one metric, the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$ on the four $Q_{\imath}$; the material interval is that form read on $Q_t=i q'_t$, $-{r'_{t}}^2+r_x^2+r_y^2+r_z^2$, and its one minus is the square of the $i$. The one symbol this article fixes for itself is the dual material basis $\varepsilon_{\mathrm{du},k}$, fixed by $\langle\varepsilon_{\mathrm{du},k},\varepsilon_\rho\rangle_{\natural}=\delta_{k\rho}$; it carries the trace and the surjectivity of the frame map below.

One derived form is needed repeatedly, and it is recorded once. The framework's imaginary time is $Q_t=i q'_t$, so $\partial/\partial R_t=-i\,\partial/\partial x_0$ and the biquaternionic d'Alembertian is the tensorial wave operator,

$$
\Box_\Phi = -\frac{\partial^2}{\partial {r'_t}^2}+\frac{\partial^2}{\partial r_x^2}+\frac{\partial^2}{\partial r_y^2}+\frac{\partial^2}{\partial r_z^2} .
$$

A product $\nu_{\Phi,k}x_{\imath}$ below is the invariant contraction $-\nu_t^{\prime}x_0+\nu_{\Phi x}r_x+\nu_{\Phi y}r_y+\nu_{\Phi z}r_z$, not a sum of like components; its one minus is the square of the $i$ in $Q_t=i q'_t$.

## Linearized Gravity in Standard Form

This section fixes the target. It is the standard linear theory, written in the coordinate convention named above, and every formula displayed here was checked by direct computation. Nothing in the section is biquaternionic; it is the theory that the next sections try to write in the framework's notation.

### The Redundancy

The linearized metric is the flat interval plus $h_{\imath\jmath}$. A coordinate transformation $x_{\imath} \mapsto x_{\imath} + \zeta_{\imath}$, with $\zeta_{\imath}$ small, changes the perturbation by

$$
h_{\imath\jmath} \;\longmapsto\; h_{\imath\jmath} - \partial/\partial x_{\imath}\,\zeta_{\jmath} - \partial/\partial x_{\jmath}\,\zeta_{\imath}.
$$

This is the **linearized local transformation**, and it is a diffeomorphism: it relabels the same physical spacetime. Two perturbations related this way describe the same geometry, so only invariant combinations of $h_{\imath\jmath}$ are physical.

### Curvature

At linear order the Christoffel symbols are

$$
\begin{aligned}
\Gamma_{0\imath\jmath} &= -\tfrac{1}{2}\left(\partial/\partial x_{\imath} h_{\jmath 0} + \partial/\partial x_{\jmath} h_{\imath 0} - \partial/\partial x_0 h_{\imath\jmath}\right),\\[2pt]
\Gamma_{k\imath\jmath} &= +\tfrac{1}{2}\left(\partial/\partial x_{\imath} h_{\jmath \imath} + \partial/\partial x_{\jmath} h_{\imath \imath} - \partial/\partial r_{\imath} h_{\imath\jmath}\right),
\end{aligned}
$$

where the first slot is the connection's upper slot, written low in the all-low labelling of this article; the two lines are the one contraction, with the minus of the interval on the time row. The Riemann tensor is

$$
\mathrm{Riem}_{\imath\jmath\rho\sigma} = \tfrac{1}{2}\left(\partial^2/\partial x_{\jmath}\partial x_\rho h_{\imath\sigma} + \partial^2/\partial x_{\imath}\partial x_\sigma h_{\jmath\rho} - \partial^2/\partial x_{\imath}\partial x_\rho h_{\jmath\sigma} - \partial^2/\partial x_{\jmath}\partial x_\sigma h_{\imath\rho}\right).
$$

Contraction, with the sign convention used here, gives the linearized Ricci tensor,

$$
\begin{aligned}
\mathrm{Ric}_{\imath\jmath} &= \tfrac{1}{2}\Bigl(\partial/\partial x_{\imath}\,D_{\jmath}
+\partial/\partial x_{\jmath}\,D_{\imath}
-\Box_\Phi h_{\imath\jmath}-\partial^2/\partial x_{\imath}\partial x_{\jmath} h\Bigr),
\qquad D_{\jmath} = -\partial/\partial x_0 h_{0\jmath}+\sum_{\imath\in\{x,y,z\}}\partial/\partial r_{\imath} h_{k\jmath},\quad h = -h_{00}+h_{11}+h_{22}+h_{33},
\end{aligned}
$$

and the Ricci scalar is

$$
\mathrm{Ric} = -\mathrm{Ric}_{00}+\mathrm{Ric}_{11}+\mathrm{Ric}_{22}+\mathrm{Ric}_{33}
= \partial^2/\partial x_0^2\,h_{00}-\sum_{\imath\in\{x,y,z\}}\left(\partial^2/\partial x_0\partial r_{\imath}\,h_{k 0}+\partial^2/\partial r_{\imath}\partial x_0\,h_{0k}\right)+\sum_{\imath,l}\partial^2/\partial r_{\imath}\partial x_l\,h_{l\imath}-\Box_\Phi h .
$$

The Riemann tensor is invariant, and therefore so are $\mathrm{Ric}_{\imath\jmath}$ and $\mathrm{Ric}$: they are constructed from the metric perturbation in a way that the relabelling leaves invariant.

### The Trace-Reversal and the Field Equation

The **trace-reversed** perturbation is

$$
\bar{h}_{00} = h_{00} + \tfrac{1}{2}h, \qquad \bar{h}_{0k} = h_{0k}, \qquad \bar{h}_{\imath l} = h_{\imath l} - \tfrac{1}{2}h\,\delta_{\imath l}, \qquad \bar{h} = -\bar{h}_{00}+\bar{h}_{11}+\bar{h}_{22}+\bar{h}_{33} = -h,
$$

so that the map is its own inverse, $\bar{\bar h}_{\imath\jmath} = h_{\imath\jmath}$, and only the trace changes sign: $h_{00} = \bar{h}_{00} - \tfrac{1}{2}\bar{h}$, $h_{0k}=\bar{h}_{0k}$ and $h_{\imath l} = \bar{h}_{\imath l} - \tfrac{1}{2}\bar{h}\,\delta_{\imath l}$. In terms of $\bar{h}_{\imath\jmath}$ the linearized Einstein tensor takes the compact form

$$
\begin{aligned}
G_{00} = \mathrm{Ric}_{00} + \tfrac{1}{2}\mathrm{Ric} = \tfrac{1}{2}\Bigl(&\partial/\partial x_0\,\bar{D}_0+\partial/\partial x_0\,\bar{D}_0-\Box_\Phi\bar{h}_{00}+\bar{S}\Bigr),\\[2pt]
G_{0k} = \mathrm{Ric}_{0k} = \tfrac{1}{2}\Bigl(&\partial/\partial x_0\,\bar{D}_{\imath}+\partial/\partial r_{\imath}\,\bar{D}_0-\Box_\Phi\bar{h}_{0k}\Bigr),\\[2pt]
G_{\imath l} = \mathrm{Ric}_{\imath l} - \tfrac{1}{2}\delta_{\imath l}\mathrm{Ric} = \tfrac{1}{2}\Bigl(&\partial/\partial r_{\imath}\,\bar{D}_l+\partial/\partial x_l\,\bar{D}_{\imath}-\Box_\Phi\bar{h}_{\imath l}-\delta_{\imath l}\bar{S}\Bigr).
\end{aligned}
$$

with $\bar{D}_{\jmath} = -\partial/\partial x_0\bar{h}_{0\jmath}+\sum_{\imath\in\{x,y,z\}}\partial/\partial r_{\imath}\bar{h}_{k\jmath}$ and $\bar{S} = \partial^2/\partial x_0^2\bar{h}_{00}-\sum_{\imath\in\{x,y,z\}}(\partial^2/\partial x_0\partial r_{\imath}\bar{h}_{k 0}+\partial^2/\partial r_{\imath}\partial x_0\bar{h}_{0k})+\sum_{\imath,l}\partial^2/\partial r_{\imath}\partial r_l\bar{h}_{l\imath}$; the minus on the time row of each contraction is the one minus of the interval.

The **harmonic fixing condition** is the condition

$$
-\partial/\partial x_0\bar{h}_{0\jmath}+\partial/\partial r_x\bar{h}_{1\jmath}+\partial/\partial r_y\bar{h}_{2\jmath}+\partial/\partial r_z\bar{h}_{3\jmath} = 0,
$$

which is four conditions on the ten components of $\bar{h}_{\imath\jmath}$ and can always be imposed. In it $G_{\imath\jmath} = -\tfrac{1}{2}\Box_\Phi\bar{h}_{\imath\jmath}$, and the linearized Einstein equation $G_{\imath\jmath} = \tfrac{8\pi G}{c^4}T_{\imath\jmath}$ becomes

$$
\Box_\Phi\bar{h}_{\imath\jmath} = -\frac{16\pi G}{c^4}\,T_{\imath\jmath}.
$$

In vacuum, $T_{\imath\jmath} = 0$ and the equation reduces to the wave equation

$$
\Box_\Phi\bar{h}_{\imath\jmath} = 0 .
$$

The harmonic condition is preserved by the residual local transformations with $\Box_\Phi\zeta_{\jmath} = 0$, exactly as the Lorenz condition is preserved by phase functions with $\Box_\Phi\Gamma = 0$. That gives the count: ten components of $h_{\imath\jmath}$, four removed by the harmonic condition, four more by the residual transformations, and two polarizations left. The analogy with electromagnetism is close — $\bar{h}_{\imath\jmath}$ is the potential, $\mathrm{Riem}_{\imath\jmath\rho\sigma}$ the field strength, and the harmonic condition the Lorenz fixing condition — and it is made precise in *The Field Equation and the Trace-Reversal Step*.

### The Plane Wave

A plane-wave solution of the vacuum equation is

$$
h_{\imath\jmath} = A_{\imath\jmath}\cos(2\pi\nu_{\Phi,k}x_{\imath}), \qquad -4\pi^{2}\nu_t^{\prime\,2}+4\pi^{2}\nu_{\Phi x}^2+4\pi^{2}\nu_{\Phi y}^2+4\pi^{2}\nu_{\Phi z}^2 = 0,
$$

with a constant symmetric amplitude $A_{\imath\jmath}$. The harmonic condition and the residual redundancy can be used to put it in **transverse-traceless** form, in which $-2\pi\nu_t^{\prime}A_{0\jmath}+k_1A_{1\jmath}+k_2A_{2\jmath}+k_3A_{3\jmath} = 0$ and $-A_{00}+A_{11}+A_{22}+A_{33} = 0$. For propagation in the $+z$ direction, $2\pi\nu_{\Phi,\imath} = (\omega/c)(1,0,0,1)$ in the coordinates $x_{\imath} = (r'_{t}, r_x, r_y, r_z)$, so that the phase is $\omega(r_z/c - r'_t)$, and the two independent amplitudes are the **plus** polarization, $A_{11} = -A_{22} \ne 0$, and the **cross** polarization, $A_{12} = A_{21} \ne 0$, all other components zero. For such a wave $\mathrm{Ric}_{\imath\jmath} = 0$, while $\mathrm{Riem}_{\imath\jmath\rho\sigma} \ne 0$: the curvature is nonzero even though the Ricci tensor vanishes, which is what distinguishes a gravitational wave from an artifact of the representative. The two polarizations are the physical, propagating degrees of freedom of the linear theory.

This is the theory that the framework's frame route will now be asked to contain.

## The Frame Route: Where the Perturbation Lives

The parent article's frame route writes the metric as $g_{\imath\jmath} = \langle \tilde{E}_{\Phi,\imath}, \tilde{E}_{\Phi,\jmath}\rangle_{\natural}$ with $\tilde{E}_{\Phi,\imath} \in \mathbb{B}_{\Phi}$. Linearize it around the flat basis $\varepsilon_{\imath}$:

$$
\tilde{E}_{\Phi,\imath} = \varepsilon_{\imath} + \delta\tilde{E}_{\Phi,\imath}, \qquad \delta\tilde{E}_{\Phi,\imath} \in \mathbb{B}_{\Phi} .
$$

The perturbation $\delta\tilde{E}_{\Phi,\imath}$ is a frame perturbation: four material-sector biquaternions, one for each coordinate index $\mu$. Expanding the Gram matrix to first order,

$$
g_{\imath\jmath} = \langle \varepsilon_{\imath} + \delta\tilde{E}_{\Phi,\imath},\ \varepsilon_{\jmath} + \delta\tilde{E}_{\Phi,\jmath}\rangle_{\natural}
= \langle \varepsilon_{\imath}, \varepsilon_{\jmath}\rangle_{\natural} + \langle \varepsilon_{\imath}, \delta\tilde{E}_{\Phi,\jmath}\rangle_{\natural} + \langle \delta\tilde{E}_{\Phi,\imath}, \varepsilon_{\jmath}\rangle_{\natural} + O(\delta\tilde{E}_{\Phi}^2),
$$

so the metric perturbation is

$$
\boxed{\;h_{\imath\jmath} = \langle \varepsilon_{\imath}, \delta\tilde{E}_{\Phi,\jmath}\rangle_{\natural} + \langle \delta\tilde{E}_{\Phi,\imath}, \varepsilon_{\jmath}\rangle_{\natural} \;=\; \mathrm{Sc}\!\left(\varepsilon_{\imath}^{\natural}\,\delta\tilde{E}_{\Phi,\jmath}\right) + \mathrm{Sc}\!\left(\delta\tilde{E}_{\Phi,\imath}^{\natural}\,\varepsilon_{\jmath}\right)\;}.
$$

The right-hand side is automatically symmetric in $\mu\jmath$, because the general quaternionic bilinear form $\langle\cdot,\cdot\rangle_{\natural}$ is symmetric. The map is also surjective onto symmetric perturbations: given any symmetric $h_{\imath\jmath}$, the choice

$$
\delta\tilde{E}_{\Phi,\imath} = \tfrac{1}{2}\sum_{\imath} h_{\imath k}\,\varepsilon_{\mathrm{du},k} ,
$$

reproduces it exactly, since $\sum_{\imath}\langle \varepsilon_{\imath}, \tfrac{1}{2}h_{\jmath k}\varepsilon_{\mathrm{du},k}\rangle_{\natural} = \tfrac{1}{2}h_{\jmath\imath}$ and the two terms add to $h_{\imath\jmath}$. Both statements were checked numerically: the symmetry on random perturbations, the surjectivity on random symmetric $h$, and the rank of the map on the sixteen frame directions, which is $10$ with a kernel of dimension $6$.

### The Counting

The frame perturbation has $4 \times 4 = 16$ real components; a symmetric $h_{\imath\jmath}$ has $10$. The difference is accounted for by the **local Lorentz transformations** of the frame. If $\tilde{U} = e_t + \vec G$ is an infinitesimal unit-norm biquaternion, the frame transforms as

$$
\tilde{E}_{\Phi,\imath} \;\longmapsto\; \tilde{U}\tilde{E}_{\Phi,\imath}\tilde{U}^{*}
= \tilde{E}_{\Phi,\imath} + \vec G\tilde{E}_{\Phi,\imath} + \tilde{E}_{\Phi,\imath}\vec G^{*} + O(\vec G^2),
$$

and at linear order, with $\tilde{E}_{\Phi,\imath}$ replaced by $\varepsilon_{\imath}$ in the correction,

$$
\delta\tilde{E}_{\Phi,\imath} \;\longmapsto\; \delta\tilde{E}_{\Phi,\imath} + \vec G\varepsilon_{\imath} + \varepsilon_{\imath}\vec G^{*} .
$$

The unit-norm condition $\tilde{U}\tilde{U}^{\natural} = e_t$ linearizes to $\vec G + \vec G^{\natural} = 0$, which says that $\vec G$ is a **complex pure vector**, $\vec G \in \mathrm{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z, i\vec e_x, i\vec e_y, i\vec e_z\}$. This is the six-dimensional scalar-free subspace that the parent article identifies with the Lorentz Lie algebra $\mathrm{SL}(2,\mathbb{C})_{\mathbb{R}}$, spanned by the rotation generators $J_{\imath} = \vec e_{\imath}$ and the boost generators $B_{\mathrm{boost},k} = i\vec e_{\imath}$. Its elements leave the metric perturbation invariant:

$$
\langle \varepsilon_{\imath}, \vec G\varepsilon_{\jmath} + \varepsilon_{\jmath}\vec G^{*}\rangle_{\natural}
+ \langle \vec G\varepsilon_{\imath} + \varepsilon_{\imath}\vec G^{*}, \varepsilon_{\jmath}\rangle_{\natural} = 0,
$$

because the infinitesimal rotor conjugation preserves the bilinear form. This is the kernel of the map $\delta\tilde{E}_{\Phi,\imath} \mapsto h_{\imath\jmath}$, and it has dimension $6$, so $16 - 6 = 10$, the dimension of the metric. A real $e_t$ component in $\vec G$ — which the unit-norm condition forbids — shifts $h_{\imath\jmath}$ by a multiple of $\langle\varepsilon_{\imath},\varepsilon_{\jmath}\rangle_{\natural}$, a rescaling of the trace and not a Lorentz transformation; the restriction to the complex pure-vector part is what makes the kernel statement exact. Both the vanishing shift and the failure without the restriction were checked.

### An External Variant: Frame Fields That Carry Their Own Connection

An external construction dispenses with the vierbein altogether, and it linearises onto exactly this section's frame perturbation. J. Fredsted (*Spinor fields without Lorentz frames in curved spacetime using complexified quaternions*, arXiv:0811.1357v4 [math-ph], 2009) takes as primitive not a frame field in a fixed background but four $\mathbb{B}_{\Phi}$-valued fields $s_{\imath}$ that play the roles of basis, metric and connection data at once. In this paragraph the bar is the source's quaternion conjugate — the corpus's $\natural$ — not the corpus's complex conjugation, and $\langle\cdot,\cdot\rangle$ is the source's bilinear form. The metric is the polar form $g_{\imath\jmath} = \langle s_{\imath}, s_{\jmath}\rangle$, the local Lorentz freedom is the rotor conjugation $s_{\imath} \mapsto \Lambda s_{\imath}\bar{\Lambda}$ with $\Lambda$ in $Sp(1,\mathbb{C}) \cong SL(2,\mathbb{C})$, and — the part that has no counterpart in this article's frame route — the connection is **not inserted beside the frame but determined by it**, through the algebraic vielbein postulate $D_\rho s_{\jmath} \equiv 0$ with $D_\rho s_{\jmath} = \partial/\partial x_\rho s_{\jmath} + \omega_\rho s_{\jmath} + s_{\jmath}\bar{\omega}_\rho^* - \Gamma_{\imath\jmath\rho}s_{\imath}$. Solving for the coefficients gives

$$
\Gamma_{\imath\jmath\rho} = \left\langle s_{\mathrm{du},\imath},\ \partial/\partial x_\rho s_{\jmath} + \omega_\rho s_{\jmath} + s_{\jmath}\bar{\omega}_\rho^*\right\rangle ,
$$

with $s_{\mathrm{du},\imath}$ the dual basis, $\langle s_{\mathrm{du},\imath}, s_{\jmath}\rangle = \delta_{\imath\jmath}$. That $\Gamma_{\imath\jmath\rho}$ is real-valued and that this $\Gamma$ indeed annihilates $D_\rho s_{\jmath}$ were checked here, on random bases and random connection fields.

The relevance to this article is the linearisation. Expand the basis as $s_{\imath} = \varepsilon_{\imath} + \delta s_{\imath}$ with $\delta s_{\imath} \in \mathbb{B}_{\Phi}$ and the flat $\varepsilon_{\imath}$. Then $\delta s_{\imath}$ **is** this article's frame perturbation $\delta\tilde{E}_{\Phi,\imath}$, and the metric perturbation read off it is this section's own,

$$
h_{\imath\jmath} = \langle \varepsilon_{\imath}, \delta s_{\jmath}\rangle_{\natural} + \langle \delta s_{\imath}, \varepsilon_{\jmath}\rangle_{\natural} ,
$$

with the exact expansion $g_{\imath\jmath} = \langle\varepsilon_{\imath},\varepsilon_{\jmath}\rangle_{\natural} + h_{\imath\jmath} + \langle \delta s_{\imath}, \delta s_{\jmath}\rangle_{\natural}$; both were checked. The local freedom and the counting are the same as above: the rotor conjugation of $s_{\imath}$ reproduces the six-dimensional kernel, $16 - 6 = 10$. So the external construction is not a rival to this section but a completion of it — it linearises to the same $h_{\imath\jmath}$ and the same fixing condition count, and it supplies the connection that this article's frame route, as recorded, leaves as a separate inserted object. Two qualifications keep the comparison honest. The construction is in the source's own algebra conventions and the corpus does not adopt it; and it carries no action for $s_{\imath}$ either, so the boundary at the end of this article — no dynamics is derived for the frame — is unchanged by it.

### The Fermionic Coupling at First Order

The construction above is pure geometry: it linearizes the frame and reads the metric perturbation off it. Where matter attaches to that frame, the parent article's attachment is the one-sided covariant derivative $D_{\imath}\tilde{Ξ} = \partial/\partial x_{\imath}\,\tilde{Ξ} + \vec\Gamma_{\imath}\tilde{Ξ}$ on an element-valued Dirac field, with $\vec\Gamma_{\imath}$ the spin connection. An external source shows that this attachment has two inequivalent forms, and the difference is not a higher-order subtlety here.

For the standard vierbein coupling of a Dirac fermion to gravity, making local the flat equation and varying the local action **do not commute**: the varied equation carries an anticommutator term between the generator basis operator of a coordinate and the Lorentz generator, which the substituted equation does not. The generator basis operator of the coordinate $x_{\imath}$ is the frame basis operator $iL_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\imath)}}$, with $\mathrm{spt}(t)=x$ and $\mathrm{spt}(\varsigma_{\mathrm{spt}})=y$, and $S_{ab}$ is the Lorentz generator those basis operators build, the quarter-commutator displayed in *Matrix Representations Conventions*, §*The Clifford Structure*. The relevant commutator is, with $\varepsilon_{\mathrm{sgn}}=(1,-1,-1,-1)$ the plain weight of the frame,

$$
\bigl[L_{e_c}R_{\mathrm{axf},\vec e_{\mathrm{spt}(c)}},S_{ab}\bigr]
=\varepsilon_c\delta_{ca}\,L_{e_b}R_{\mathrm{axf},\vec e_{\mathrm{spt}(b)}}
-\varepsilon_c\delta_{cb}\,L_{e_a}R_{\mathrm{axf},\vec e_{\mathrm{spt}(a)}},
$$

which is nonzero whenever $c$ equals exactly one of $a,b$, rather than vanishing (J. Fredsted, arXiv:1906.12200v3 [physics.gen-ph], 2019; recorded, with its world-index repair, in *Curved Spacetime and the Biquaternion Framework*). Both the frame perturbation $\delta\tilde{E}_{\Phi,\imath}$ and the spin connection $\vec\Gamma_{\imath}$ are **first order** in the perturbation of this article, and the discrepancy is linear in the connection, so it is first order as well: it does not disappear as the perturbation is taken small. A linearized system that couples a Dirac field to $h_{\imath\jmath}$ therefore has to say which of the two forms it linearizes, and the corpus's own curved Dirac equation — the one-sided chirality pair displayed in *The Legacy Pauli Gamma Formulation* — is the substituted one.

This is recorded as an external caution and is not resolved here. Nothing constructed in this article changes, because the construction above contains no matter coupling at all; what changes is the interpretation of the article's own gap list, where "a derivation of the coupling to matter" has to be strengthened — the coupling is not merely underived, it is not unique in the standard formulation.

## The Graviton Is Not a Material Biquaternion

The perturbation $h_{\imath\jmath}$ is a symmetric rank-two tensor. The parent article records the representation-theoretic bookkeeping: under the Lorentz group such objects sit in $(1,1)\oplus(0,0)$, of dimension $9 + 1 = 10$, while the framework's kinematical fields are four-vectors, $(\tfrac12,\tfrac12)$, of dimension $4$, and lie in $\mathbb{B}_{\Phi}$. The companion article on the material space records in the same way that neither the antisymmetric field strength nor the symmetric energy–momentum tensor is an element of $\mathbb{B}_{\Phi}$. The linearized graviton belongs to the same class of objects, and it is worth making the obstruction concrete for this case rather than inheriting it as a slogan.

**No single biquaternion can carry $h_{\imath\jmath}$.** A biquaternion has four complex coefficients, that is eight real dimensions, while a symmetric rank-two tensor in four dimensions has ten independent components. The deficit of two is intrinsic: whatever identification is attempted, two components of $h$ have nowhere to go.

**The natural single-biquaternion carrier loses exactly the scalar-free part.** Suppose one tries the most obvious packaging, the biquaternion

$$
\tilde H_\Psi = \sum_{\imath,\jmath=0}^{3} h_{\imath\jmath}\,\varepsilon_{\imath}\varepsilon_{\jmath}^{\natural} .
$$

For symmetric $h_{\imath\jmath}$ this element is Hermitian, $\tilde H_\Psi^{*} = \tilde H_\Psi$, and so lies in the informational sector $\mathbb{B}_{\Psi}$ rather than the material sector $\mathbb{B}_{\Phi}$. More importantly, it is not faithful. Computing the products $\varepsilon_{\imath}\varepsilon_{\jmath}^{\natural}$ from the multiplication rules gives

$$
\boxed{\;\tilde H_\Psi = h\,e_t\;},
$$

a real multiple of the identity carrying only the **trace** $h = -h_{00}+h_{11}+h_{22}+h_{33}$, one minus being the square of the $i$ in $Q_t=i q'_t$. The off-diagonal contributions cancel in pairs by the symmetry of $h$, and the spatial-spatial contributions collapse to $\sum_{\imath\in\{x,y,z\}} h_{\imath\imath}$; what survives is the trace and nothing else. The traceless part of $h_{\imath\jmath}$ — nine of the ten components, and all of the transverse-traceless content that carries the two gravitational-wave polarizations — maps to zero. The same collapse occurs for the reverse ordering $\sum h_{\imath\jmath}\varepsilon_{\imath}^{\natural}\varepsilon_{\jmath}$. The computation was performed on randomly generated symmetric perturbations, and the result was checked to be the trace $h=-h_{00}+h_{11}+h_{22}+h_{33}$ in each case; the traceless diagonal case was checked separately and maps to zero.

This is the precise sense in which the graviton is not a material biquaternion, and the obstacle is sharper than the observation that $h$ is not in $\mathbb{B}_{\Phi}$.

- It is not a four-vector, so there is no packaging of it as an element of the material sector: $\mathbb{B}_{\Phi}$ is the four-vector representation $(\tfrac12,\tfrac12)$, of dimension $4$, while $h$ is a symmetric rank-two object, $(1,1)\oplus(0,0)$, of dimension $10$.
- The natural packaging that does land in an algebra sector lands in $\mathbb{B}_{\Psi}$, not $\mathbb{B}_{\Phi}$, and it retains only the trace.
- It is not any single element of $\mathbb{B}$: eight real dimensions cannot hold ten components.

The correct carrier is the frame perturbation. For each coordinate direction $\mu$, $\delta\tilde{E}_{\Phi,\imath}$ is a material-sector biquaternion, i.e. a four-vector; the collection $\{\delta\tilde{E}_{\Phi,\imath}\}$ is an **$\mathbb{B}_{\Phi}$-valued one-form**, sixteen real components modulo the six-dimensional local Lorentz kernel. The potential of the linearized graviton lives in the same sector as the electromagnetic potential, but as a one-form of material four-vectors rather than as one material four-vector. This is the framework's version of the statement that the graviton is a spin-two field while the photon is spin-one: both potentials are valued in $\mathbb{B}_{\Phi}$, and they differ in the index structure carried on top of it.

## Redundancy as the Derivative of a Material Four-Vector

The linearized diffeomorphism of the standard theory has a definite image in the frame perturbation. Let $\tilde Q_{\Phi,\mathrm d} \in \mathbb{B}_{\Phi}$ be a material four-vector and let

$$
\delta\tilde{E}_{\Phi,\imath} \;\longmapsto\; \delta\tilde{E}_{\Phi,\imath} - \partial/\partial x_{\imath}\,\tilde Q_{\Phi,\mathrm d}.
$$

Then the metric perturbation changes by

$$
h_{\imath\jmath} \;\longmapsto\; h_{\imath\jmath} - \partial/\partial x_{\imath}\,\zeta_{\jmath} - \partial/\partial x_{\jmath}\,\zeta_{\imath},
\qquad \zeta_{\jmath} = \langle \tilde Q_{\Phi,\mathrm d}, \varepsilon_{\jmath}\rangle_{\natural} = \mathrm{Sc}\!\left(\tilde Q_{\Phi,\mathrm d}^{\natural}\,\varepsilon_{\jmath}\right),
$$

which is exactly the linearized local transformation of the standard theory. The check is direct: the two terms of $h_{\imath\jmath}$ contribute $-\partial/\partial x_{\imath}\,\langle\tilde Q_{\Phi,\mathrm d},\varepsilon_{\jmath}\rangle_{\natural}$ and $-\partial/\partial x_{\jmath}\,\langle\tilde Q_{\Phi,\mathrm d},\varepsilon_{\imath}\rangle_{\natural}$, and summing gives $-\partial/\partial x_{\imath}\,\zeta_{\jmath} - \partial/\partial x_{\jmath}\,\zeta_{\imath}$. The result was checked with a randomly chosen smooth $\tilde Q_{\Phi,\mathrm d}$ and an independently generated $h$, and the frame-level transformation reproduced the metric-level transformation to machine precision.

**The shape of the transformation is the electromagnetic one.** The connection article, *The Minimal Coupling in Biquaternionic Form*, obtains the electromagnetic local transformation as the localization of a central phase, in the form

$$
\tilde{A}_{\Phi} \;\longmapsto\; \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma,
$$

the biquaternionic gradient of a scalar $\Gamma$. The gravitational transformation above has the same shape: it is the exterior derivative of the parameter, with the central scalar $\Gamma$ replaced by a material four-vector and the biquaternion potential $\tilde{A}_{\Phi}$ replaced by the $\mathbb{B}_{\Phi}$-valued one-form,

$$
\delta\tilde{E}_{\Phi} \;\longmapsto\; \delta\tilde{E}_{\Phi} - d\tilde Q_{\Phi,\mathrm d}, \qquad d\tilde Q_{\Phi,\mathrm d} = \partial/\partial x_{\imath}\,\tilde Q_{\Phi,\mathrm d}\,dx_{\imath},\qquad \delta\tilde{E}_{\Phi} = \delta\tilde{E}_{\Phi,\imath}\,dx_{\imath} .
$$

In both cases the transformation is the derivative of a lower object, and in both cases it generates a redundancy of the potential that leaves the field strength invariant. What changes is the module the parameter is valued in: the central scalars for electromagnetism, the material sector $\mathbb{B}_{\Phi}$ for gravity.

**The origin of the transformation is not the electromagnetic one.** This must be said plainly, because the formal resemblance invites the opposite conclusion. The electromagnetic redundancy is the localization of a symmetry of the algebra's centre — a genuine algebraic structure that the framework supplies. The linearized gravitational redundancy is a **diffeomorphism**, a relabelling of the points of the manifold. The parent article states the gap without qualification: the algebra $\mathbb{B}$ has no representation of $\mathrm{Diff}(M)$ and nothing in it corresponds to a coordinate change on the base. The transformation $\delta\tilde{E}_{\Phi,\imath} \mapsto \delta\tilde{E}_{\Phi,\imath} - \partial/\partial x_{\imath}\,\tilde Q_{\Phi,\mathrm d}$ is written in the framework's notation, and it is the correct image of the linearized diffeomorphism in that notation, but the framework does not generate it. The resemblance to the minimal coupling is a resemblance of form, not a common origin. This is the central qualification of the article, and it is not repaired anywhere below.

There is a second, smaller point carried by the frame language. The local Lorentz transformations of the previous section act on $\delta\tilde{E}_{\Phi,\imath}$ but leave $h_{\imath\jmath}$ unchanged; they are a redundancy of the frame, not of the metric. The diffeomorphism $\delta\tilde{E}_{\Phi,\imath} \mapsto \delta\tilde{E}_{\Phi,\imath} - \partial/\partial x_{\imath}\,\tilde Q_{\Phi,\mathrm d}$ is the transformation that actually moves the metric. In tetrad gravity the two are independent choices of representative, and the framework sees the first as an algebraic symmetry and the second only as a transcription.

## The Invariant Field Strength

The field strength of the linearized graviton is the linearized Riemann tensor, and its defining property is local invariance. Under $h_{\imath\jmath} \mapsto h_{\imath\jmath} - \partial/\partial x_{\imath}\,\zeta_{\jmath} - \partial/\partial x_{\jmath}\,\zeta_{\imath}$ each of the four terms of $\mathrm{Riem}_{\imath\jmath\rho\sigma}$ is replaced by two terms, and the eight resulting third-derivative terms cancel in pairs. For example, the term $-\partial^3/\partial x_{\jmath}\partial x_\rho\partial x_{\imath}\,\zeta_\sigma$ produced by $\partial^2/\partial x_{\jmath}\partial x_\rho h_{\imath\sigma}$ cancels the term $+\partial^3/\partial x_{\imath}\partial x_\rho\partial x_{\jmath}\,\zeta_\sigma$ produced by $-\partial^2/\partial x_{\imath}\partial x_\rho h_{\jmath\sigma}$, because the two differ only by the order of the three derivatives. The other three components of $\zeta$ cancel the same way, and the result is $\delta \mathrm{Riem}_{\imath\jmath\rho\sigma} = 0$. This was also checked numerically on a randomly generated $h$ and a randomly generated smooth $\zeta$, with the four-index tensor agreeing before and after the local transformation to the accuracy of the finite differences.

The field strength is therefore invariant, exactly as the electromagnetic $F_{\imath\jmath} = \partial/\partial x_{\imath} A_{\jmath} - \partial/\partial x_{\jmath} A_{\imath}$ is. It is also further from the algebra than $h$ is. The Riemann tensor has four indices; in four dimensions it has twenty independent components, and it is not a biquaternion, not a material four-vector, and not a single rank-two algebra element. The framework cannot hold it as a single element.

What the framework can do is hold its **bivector structure index by index**. For each antisymmetric pair $(\imath,\jmath)$ on the base, the second pair $(\rho,\sigma)$ is antisymmetric and can be contracted with the basis to give an element of the Lie subspace,

$$
\tilde C_{\imath\jmath} = \tfrac{1}{2}\sum_{\rho\sigma} \mathrm{Riem}_{\imath\jmath\rho\sigma}\,\varepsilon_\rho^{\natural}\varepsilon_\sigma .
$$

The scalar part of $\varepsilon_\rho^{\natural}\varepsilon_\sigma$ is the symmetric pairing $\langle\varepsilon_\rho,\varepsilon_\sigma\rangle_{\natural}$, the material interval's coefficient, so the antisymmetrized sum has no scalar part: each $\tilde C_{\imath\jmath}$ is a **complex pure vector**, hence an element of the six-dimensional bivector subspace that the parent article identifies with $\mathrm{SL}(2,\mathbb{C})_{\mathbb{R}}$. The gravitational field strength is thus a **Lie-algebra-valued two-form** on the manifold, and every value it takes sits inside $\mathbb{B}$. This is the exact structural analogue of the electromagnetic field strength: the connection article records that the electromagnetic $\tilde{F} = \mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})$ is a single bivector, the curvature of an abelian connection, while the gravitational $\tilde C_{\imath\jmath}$ is a bivector-valued two-form, the curvature of a connection valued in the non-abelian Lorentz Lie algebra. The identification of $\tilde C_{\imath\jmath}$ with the curvature of the torsion-free spin connection is the standard tetrad identification, and the parent article records that metric compatibility and the vanishing of torsion are conditions the algebra does not select. The algebra supplies the home for each bivector value; it does not supply the object, because the object is built from $h$, which is not in the algebra.

The propagating, invariant content of the curvature is its **Weyl part**, the ten-component tensor obtained from $\mathrm{Riem}_{\imath\jmath\rho\sigma}$ by removing the Ricci and scalar traces. In vacuum the two coincide, because the Ricci part vanishes, and the propagating degrees of freedom are in the Weyl tensor. Its encoding in the biquaternion framework — through the self-dual and anti-self-dual bivectors, or through the five complex Newman–Penrose scalars $\tilde{Ξ}_{0}, \dots, \tilde{Ξ}_{4}$ — is a separate problem, and it is not attempted here; it is recorded among the open questions.

## The Field Equation and the Trace-Reversal Step

The field equation is where the framework's d'Alembertian enters directly, and where the trace-reversal has a clean biquaternionic image. Both are worth displaying.

### The Trace-Reversal as a Frame Shift

Let $h = -h_{00}+h_{11}+h_{22}+h_{33}$ be the trace of the metric perturbation. From the frame representation, the trace is itself a biquaternionic pairing,

$$
h = 2\sum_{\jmath}\langle\varepsilon_{\mathrm{du},\jmath}, \delta\tilde{E}_{\Phi,\jmath}\rangle_{\natural} = 2\sum_{\jmath}\mathrm{Sc}\!\left(\varepsilon_{\mathrm{du},\jmath}^{\natural}\,\delta\tilde{E}_{\Phi,\jmath}\right).
$$

Define the **trace-reversed frame perturbation**

$$
\bar{\delta\tilde{E}_{\Phi}}_{\imath} = \delta\tilde{E}_{\Phi,\imath} - \tfrac{1}{4}h\,\varepsilon_{\imath} .
$$

Then the metric perturbation it carries is the trace-reversed one,

$$
\boxed{\;\langle\varepsilon_{\imath}, \bar{\delta\tilde{E}_{\Phi}}_{\jmath}\rangle_{\natural} + \langle\bar{\delta\tilde{E}_{\Phi}}_{\imath}, \varepsilon_{\jmath}\rangle_{\natural}
= h_{\imath\jmath} - \tfrac{1}{2}h\,\langle\varepsilon_{\imath},\varepsilon_{\jmath}\rangle_{\natural} = \bar{h}_{\imath\jmath}\;},
$$

because $\langle\varepsilon_{\imath}, \tfrac{1}{4}h\,\varepsilon_{\jmath}\rangle_{\natural} + \langle\tfrac{1}{4}h\,\varepsilon_{\imath}, \varepsilon_{\jmath}\rangle_{\natural} = \tfrac{1}{2}h\,\langle\varepsilon_{\imath},\varepsilon_{\jmath}\rangle_{\natural}$, which is $+\tfrac{1}{2}h$ when both indices are space indices, $-\tfrac{1}{2}h$ when both are the time index, and zero otherwise, the minus being the square of the $i$ in $\varepsilon_0=ie_t$. The trace-reversal is therefore not an operation that takes the graviton out of the framework: it is a shift of each $\delta\tilde{E}_{\Phi,\imath}$ by a multiple of the corresponding basis vector $\varepsilon_{\imath}$, with the multiple fixed by the biquaternionic trace. The identity was checked on randomly generated $h$ with the two sides agreeing exactly, and it reproduces $\bar{h} = -h$ as it must. The sign is the natural place for an error, so the $\bar{h} = -h$ contraction was checked independently on a random case.

### The Wave Equation

The biquaternionic d'Alembertian $\Box_\Phi$ is a real operator built from the basis $e_t, \vec e_x, \vec e_y, \vec e_z$ and the partial derivatives, so it commutes with the constant basis vectors $\varepsilon_{\imath}$ and acts componentwise on biquaternion-valued fields. Applying it to the trace-reversed frame perturbation and using the frame representation of $\bar{h}_{\imath\jmath}$,

$$
\Box_\Phi\bar{h}_{\imath\jmath} = \langle\varepsilon_{\imath}, \Box_\Phi\bar{\delta\tilde{E}_{\Phi}}_{\jmath}\rangle_{\natural} + \langle\Box_\Phi\bar{\delta\tilde{E}_{\Phi}}_{\imath}, \varepsilon_{\jmath}\rangle_{\natural} .
$$

Consequently $\Box_\Phi\bar{h}_{\imath\jmath} = 0$ holds if and only if $\Box_\Phi\bar{\delta\tilde{E}_{\Phi}}_{\imath}$ lies in the local-Lorentz kernel of the map to $h$: a frame perturbation whose $\Box_\Phi$ is a pure local Lorentz transformation produces no metric perturbation. If the local Lorentz freedom is fixed — for instance by demanding that $\delta\tilde{E}_{\Phi,\imath}$ and $\varepsilon_{\imath}$ be related by coefficients symmetric in their two indices, as in the surjectivity construction above — then the wave equation takes the direct form

$$
\boxed{\;\Box_\Phi\,\bar{\delta\tilde{E}_{\Phi}}_{\imath} = 0\;}.
$$

The slicing condition is linear with constant coefficients, so $\Box_\Phi$ preserves it, and on that slice the map to $h$ is injective.

The same structure appears in the electromagnetic analogue, with the roles assigned carefully. There the potential obeys $\Box_\Phi\tilde{A}_{\Phi} = -\mu\tilde{J}_{\Phi}$, the field strength $\tilde{F} = \mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})$ is invariant, and the Lorenz condition $S = \mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}) = 0$ is preserved exactly by the phase functions with $\Box_\Phi\Gamma = 0$, because $S \mapsto S - \Box_\Phi\Gamma$. The correspondence is then $\tilde{A}_{\Phi} \leftrightarrow \delta\tilde{E}_{\Phi,\imath}$, $\tilde{F} \leftrightarrow \mathrm{Riem}_{\imath\jmath\rho\sigma}$, $S \leftrightarrow$ the harmonic divergence, and $\Gamma \leftrightarrow \zeta$. The local Lorentz freedom is the one piece with no counterpart in the abelian case: it is the kernel of the map from the frame to the metric, a redundancy of the carrier and not of the potential. With a source, the linearized Einstein equation $\Box_\Phi\bar{h}_{\imath\jmath} = -\tfrac{16\pi G}{c^4}T_{\imath\jmath}$ is transcribed componentwise; its right-hand side, the energy–momentum tensor, is the symmetric rank-two object whose biquaternion representation is studied in *Exercise: The Electromagnetic Energy–Momentum Tensor*, where it is built as a bigeneral quaternionic bilinear because no single biquaternion can carry it. The gravitational source belongs to the same class, and the same obstruction applies to it.

**What is not derived.** The operator $\Box_\Phi$ is inherited; the equation $\Box_\Phi\bar{h}_{\imath\jmath} = 0$ is the standard linearized vacuum equation, transcribed. The framework supplies no action whose variation would yield it, and no principle selecting the frame. The parent article's conclusion is unchanged at linear order: the kinematical fibre is present, the dynamics is absent. The wave equation is written correctly in the framework's notation, and that is all that is claimed.

## The Plane Wave and the Two Polarizations

The plane-wave case is the sharpest check that the transcription is faithful, and it is where the invariant and representative-dependent parts separate cleanly. Take a transverse-traceless perturbation propagating in the $z$ direction,

$$
h_{11} = -h_{22} = A\cos\!\left(\omega\left(\tfrac{z}{c} - r'_t\right)\right), \qquad h_{0\imath}=0, \qquad h_{3\imath}=0,
$$

with the other components zero. The wave vector is null, $-\nu_t^{\prime\,2}+\nu_{\Phi x}^2+\nu_{\Phi y}^2+\nu_{\Phi z}^2 = 0$, and the amplitude is transverse, $-2\pi\nu_t^{\prime}A_{0\jmath}+k_1A_{1\jmath}+k_2A_{2\jmath}+k_3A_{3\jmath} = 0$, and traceless, $-A_{00}+A_{11}+A_{22}+A_{33} = 0$. A direct computation gives

$$
\mathrm{Ric}_{\imath\jmath} = 0, \qquad \mathrm{Riem}_{\imath\jmath\rho\sigma} \ne 0,
$$

with, for example, $\mathrm{Riem}_{0101} = -\mathrm{Riem}_{0202} \ne 0$ while $\mathrm{Riem}_{0303} = 0$. The curvature is nonzero, so the wave is not pure gradient; the Ricci tensor vanishes, so it solves the vacuum equation. This was checked numerically for both a plus-polarization amplitude ($A_{11} = -A_{22}$) and the corresponding cross-polarization amplitude ($A_{12} = A_{21}$), with the same qualitative result in each case: the Ricci tensor vanishes and the Riemann tensor does not.

The two independent amplitudes are the two polarizations of the linear theory. A displacement of the frame along its own basis, $\delta\tilde{E}_{\Phi,\imath} \mapsto \delta\tilde{E}_{\Phi,\imath} + c\,\varepsilon_{\imath}$, shifts $h_{\imath\jmath}$ by $2c\,\langle\varepsilon_{\imath},\varepsilon_{\jmath}\rangle_{\natural}$ and by nothing else; the part of $h$ along $\langle\varepsilon_{\imath},\varepsilon_{\jmath}\rangle_{\natural}$ is thus exactly the part the frame carries along $\varepsilon_{\imath}$. A transverse-traceless wave has $h = 0$, so it has no such part at all, and its content sits entirely in the components of $\delta\tilde{E}_{\Phi,\imath}$ orthogonal to $\varepsilon_{\imath}$ in this sense. By the result of *The Graviton Is Not a Material Biquaternion*, the trace is the only thing the natural single-biquaternion packaging can see — that packaging is $\tilde H_\Psi = h\,e_t$, which vanishes identically for this wave. So the two propagating degrees of freedom of the graviton are precisely what a single biquaternion cannot represent. This is the clearest statement of the article's structural finding: the framework carries the graviton as a frame perturbation, and the algebra element into which one might try to compress it retains only the trace, which a gravitational wave does not have.

The detailed phenomenology of these waves — their generation, their interaction with matter, and the observational constraints on their polarizations — is not developed here. The linearized kinematics and the structure are the subject of this article; the wave theory is a separate development.

## What the Algebra Supplies and What It Does Not

The boundary can be drawn as a list, in the manner of the parent article.

**Supplied by the algebra, and recomputed here.** The material basis $\varepsilon_{\imath}$ together with the quaternion form $\langle\varepsilon_{\imath},\varepsilon_{\jmath}\rangle_{\natural}$; the representation of a metric perturbation by a frame perturbation $\delta\tilde{E}_{\Phi,\imath} \in \mathbb{B}_{\Phi}$ through $h_{\imath\jmath} = \langle\varepsilon_{\imath}, \delta\tilde{E}_{\Phi,\jmath}\rangle_{\natural} + \langle\delta\tilde{E}_{\Phi,\imath}, \varepsilon_{\jmath}\rangle_{\natural}$, with every symmetric $h$ realized; the decomposition $16 = 10 + 6$ with the six-dimensional local Lorentz kernel, and the exact invariance of $h$ under the kernel; the local transformation $\delta\tilde{E}_{\Phi,\imath} \mapsto \delta\tilde{E}_{\Phi,\imath} - \partial/\partial x_{\imath}\,\tilde Q_{\Phi,\mathrm d}$ with $\tilde Q_{\Phi,\mathrm d} \in \mathbb{B}_{\Phi}$, reproducing $h_{\imath\jmath} \mapsto h_{\imath\jmath} - \partial/\partial x_{\imath}\,\zeta_{\jmath} - \partial/\partial x_{\jmath}\,\zeta_{\imath}$; the trace-reversal as the frame shift $\bar{\delta\tilde{E}_{\Phi}}_{\imath} = \delta\tilde{E}_{\Phi,\imath} - \tfrac{1}{4}h\,\varepsilon_{\imath}$ with $h = 2\sum_{\jmath}\langle\varepsilon_{\mathrm{du},\jmath},\delta\tilde{E}_{\Phi,\jmath}\rangle_{\natural}$; the invariance of the linearized Riemann tensor under the local transformation; the bivector-valued two-form packaging of the curvature; and the reduction of the vacuum equation to $\Box_\Phi\bar{h}_{\imath\jmath} = 0$, hence to $\Box_\Phi\bar{\delta\tilde{E}_{\Phi}}_{\imath} = 0$ once the local Lorentz freedom is fixed.

**Interpretation, not derivation.** Reading $\delta\tilde{E}_{\Phi,\imath}$ as a tetrad and $h_{\imath\jmath}$ as the metric it carries is a geometric interpretation of the algebraic construction, exactly as in the parent article. The algebra is consistent with the interpretation, and the computations above make the consistency precise, but the algebra does not force the bundle-theoretic or geometric picture.

**Not supplied, and left as gaps.** An action principle and a field equation for the frame, and hence any derivation of the linearized Einstein equation. A representation of diffeomorphism invariance, which is the origin of the gravitational redundancy written above. A selection principle for the connection, and with it the identification of the bivector-valued curvature $\tilde C_{\imath\jmath}$ as the curvature of any particular connection. (The external variant above fixes the coefficients $\Gamma_{\imath\jmath\rho}$ from the basis once its $\omega_{\imath}$ is given, which is a partial determination; it leaves $\omega_{\imath}$ itself free, so this gap stands as stated.) A derivation of the coupling to matter, and of the constant $8\pi G/c^4$. A single-biquaternion or material-sector representative of the graviton; the natural one collapses to the trace. And, as always in this framework, empirical content: nothing here predicts a deviation from standard linearized gravity.

## Open Questions

1. **A biquaternion action whose linearization is linearized gravity.** Is there an action functional of $\tilde{E}_{\Phi,\imath}$ and $\vec\Gamma_{\imath}$, built from the algebra's own operations, whose linearized variation gives the linearized Einstein equation? The parent article states that none is known; the question is whether the linearized problem is any easier, and in particular whether the trace-reversal identity of this article points toward a natural quadratic action.

2. **The non-abelian curvature and the connection article's gap.** The linearized gravitational field strength is an $\mathrm{SL}(2,\mathbb{C})_{\mathbb{R}}$-Lie-algebra-valued two-form. The connection article records that the framework supplies non-commutativity but not a compactness or reality condition selecting an algebra. Does the local Lorentz algebra, which is non-compact and selected by the metric, meet that gap, or is it a different structure that the electromagnetic case cannot use?

3. **A biquaternionic harmonic condition.** The harmonic condition $-\partial/\partial x_0\bar{h}_{0\jmath}+\partial/\partial r_x\bar{h}_{1\jmath}+\partial/\partial r_y\bar{h}_{2\jmath}+\partial/\partial r_z\bar{h}_{3\jmath} = 0$ is four conditions on the frame. Is there a distinguished biquaternionic differential operator — a divergence on $\mathbb{B}_{\Phi}$-valued one-forms — that produces it naturally, in the way that $S = \mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}) = 0$ produces the Lorenz condition for the electromagnetic potential?

4. **The Weyl tensor in the algebra.** The propagating content of linearized gravity is the Weyl tensor, and its natural biquaternionic encoding is through the self-dual and anti-self-dual bivectors. [The Newman–Penrose Formalism in Biquaternionic Form](the-newman-penrose-formalism-in-biquaternionic-form.html) writes the five scalars as the components of the self-dual Weyl spinor $\tilde{Ξ}_{ABCD}\in\mathrm{sym}^4 S$ and shows that the two-sector split cannot organise them; what the algebra still does not do is produce the Weyl tensor from a frame.

5. **The relation to the parent's local-scale route.** The parent article shows that the local scale factor $c = 1/\sqrt{\epsilon\mu}$, read as a metric, is a class in which Ricci-flatness forces flatness, so it carries no gravitational waves. Does linearizing that route reproduce the statement that its linearized Riemann tensor vanishes identically, and does the frame route's nonvanishing Riemann tensor make the two routes inequivalent already at linear order?

6. **The informational sector.** The natural Hermitian packaging of the metric perturbation is its trace, an element of $\mathbb{B}_{\Psi}$. Is that a coincidence of the packaging, or does the two-sector structure constrain which perturbations are representable? The trace is not propagating in vacuum, which makes the coincidence worth understanding rather than dismissing.

7. **Empirical content.** As everywhere in the framework, the open question is whether any of this yields a prediction distinguishing it from standard linearized gravity. The transcription developed here does not.

## The Legacy Pauli Gamma Formulation

The Pauli and gamma formulation is legacy: the reasons are explained in the article *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*. The generators carry no frame label: $\gamma_{\imath}$ is one set of matrices, and the frame is named on the coordinate.

The gammas are a frame of $\mathrm{Cl}_{1,3}(\mathbb{C})=M_4(\mathbb{C})$, not a different algebra. They are the frame basis operators of the body. Here $L_a$ and $R_b$ are the left and right multiplications, $L_a\tilde{Ξ}=a\tilde{Ξ}$ and $R_b\tilde{Ξ}=\tilde{Ξ} b$, and $c(M)$ is the coefficient matrix of $M$ in the basis of the sixteen products. Every $i$ below is the central scalar, with $i^2=-1$, so each basis operator carries one factor of $i$ and each product of two basis operators carries $i^2=-1$.

$$
\gamma_0=iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x},\quad
\gamma_1=iL_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y},\quad
\gamma_2=iL_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y},\quad
\gamma_3=iL_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y}.
$$

The same in the axis-free display:

$$
\gamma_0=iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_x},\quad
\gamma_1=iL_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y},\quad
\gamma_2=iL_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_y},\quad
\gamma_3=iL_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_y}.
$$

A single product is a pure tensor; the products form the seven-dimensional cone $\operatorname{rank}c(M)\le1$, and a general element is a sum of at most four, with $\ell(M)=\operatorname{rank}c(M)$.

The time basis operator simplifies at once, because $L_{\mathrm{pau},e_t}$ is the identity: $\gamma_0=iR_{\mathrm{pau},\vec e_x}$. The fifth gamma is not a fifth frame vector but their product,

$$
\gamma_5:=i\gamma_0\gamma_1\gamma_2\gamma_3=-iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z}=-iR_{\mathrm{pau},\vec e_z}.
$$

In the axis-free display:

$$
\gamma_5:=i\gamma_0\gamma_1\gamma_2\gamma_3=-iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z}=-iR_{\mathrm{axf},\vec e_z}.
$$

The four basis operators in the product carry $i^4=1$, so the single $i$ of the definition survives; the basis operator that results is $-iR_{\mathrm{pau},\vec e_z}$, the chirality basis operator.

$\gamma_5$ is the reference-frame basis operator of the chirality operator. The central grading $\chi=i\tilde{Ζ}_{\mathrm{ad}}$, with $\tilde{Ζ}_{\mathrm{ad}}$ the central root of $-e_t$, is the difference of the two central idempotents of the complexified algebra, so $\chi^2=e_t$. It is a different object, represented by $\gamma_5$ on the Dirac module.

The dictionary is complex-linear; over $\mathbb{R}$ the products span $\mathrm{Cl}_{1,3}(\mathbb{R})\cong M_2(\mathbb{H})$, and the real left–right products $L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},\vec e_{\mathrm{spt}(\imath)}}$, without the central $i$, span $\mathrm{Cl}_{3,1}(\mathbb{R})\cong M_4(\mathbb{R})$.

**The identities the body and the companions cite.** In the $\gamma$ reading, with $\epsilon_{0123}=+1$ and in the frame of this section — not the body's full metric —

$$
\{\gamma_{\imath},\gamma_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}I_4,\qquad
(\gamma_{\imath})^2=-I_4,\qquad
\gamma_5^2=I_4,\qquad
\{\gamma_{\imath},\gamma_5\}=0,
$$

$$
[\gamma_{\imath},\gamma_{\jmath}]=2\gamma_{\imath}\gamma_{\jmath}\quad(\imath\ne\jmath),\qquad
S_{cd}=\tfrac14[\gamma_c,\gamma_d],\qquad
[\gamma_a,S_{cd}]=\varepsilon_a\delta_{ac}\gamma_d-\varepsilon_a\delta_{ad}\gamma_c,
$$

$$
\mathrm{tr}(\gamma_{\imath}\gamma_{\jmath})=4\varepsilon_{\imath}\delta_{\imath\jmath},\qquad
\mathrm{tr}(\gamma_5\gamma_{\imath}\gamma_{\jmath}\gamma_\rho\gamma_\sigma)=-4i\,\epsilon_{\imath\jmath\rho\sigma},
$$

$$
\mathrm{tr}(\gamma_{\imath}\gamma_{\jmath}\gamma_\rho\gamma_\sigma)
=4\bigl(\varepsilon_{\imath}\delta_{\imath\jmath}\varepsilon_\rho\delta_{\rho\sigma}-\varepsilon_{\imath}\delta_{\imath\rho}\varepsilon_{\jmath}\delta_{\jmath\sigma}+\varepsilon_{\imath}\delta_{\imath\sigma}\varepsilon_{\jmath}\delta_{\jmath\rho}\bigr).
$$

The sign change is the one convention change in the translation: the time basis operator has $\gamma_0^2=+I_4$, while the material time basis vector has $\langle\varepsilon_0,\varepsilon_0\rangle_{\natural}=-1$.

The contraction sums depend only on the squares of the basis operators, not on the representation, and they are fixed once the weight sits on the summed index:

$$
\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_{\imath}=4I_4,\qquad
\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\alpha\gamma_{\imath}=-2\gamma_\alpha,
$$

$$
\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\alpha\gamma_\beta\gamma_{\imath}=4\varepsilon_\alpha\delta_{\alpha\beta}I_4,\qquad
\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\gamma\gamma_\beta\gamma_\alpha\gamma_{\imath}=2\gamma_\gamma\gamma_\beta\gamma_\alpha.
$$

For a product of $n$ distinct generators they are one rule, $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath} A\gamma_{\imath}=-(-1)^{n+1}(4-2n)A$. With every index low only the first keeps a closed form, $\sum_{\imath}\gamma_{\imath}\gamma_{\imath}=-2I_4$; the rest are index-dependent and are computed, not transcribed: $\sum_{\imath}\gamma_{\imath}\gamma_0\gamma_{\imath}=+4\gamma_0$ and $\sum_{\imath}\gamma_{\imath}\gamma_{\imath}\gamma_{\imath}=0$ for $k=1,2,3$.

**The two Dirac equations.** Two equations carry the name in this corpus: the one-sided chirality pair and Kravchenko's two-sided equation. They share the $\gamma$ frame and are related by the dictionary, but they are not the same equation and must not be read as one. The one-sided pair, which is the flat form of the equation meant in the body above, is

$$
\tilde\nabla_\Phi\tilde{Ξ}_{R}=2\pi\nu_m\tilde{Ξ}_{L},\qquad
(\tilde\nabla_\Phi)^{\natural}\tilde{Ξ}_{L}=2\pi\nu_m\tilde{Ξ}_{R},
$$

with both gradients acting from the left and the mass term pairing the two chiral halves off-diagonally. Kravchenko's two-sided equation, for a biquaternion field $F$ (in the source's Gaussian units), is

$$
\bigl(i\partial/\partial r'_t+D_3\bigr)F-2\pi\nu_m\,i\,\overline{F}\,\vec e_{z}=0,
\qquad
D_3=\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\frac{\partial}{\partial R_{\imath}},
$$

with the spatial gradient acting from the left, the mass from the right through $\vec e_z$, and the mass term carrying the algebra's complex conjugation $\overline{\cdot}$. The first acts on a pair of chirality halves with a scalar mass; the second acts on one biquaternion with a directed, antilinear mass. They share the frame, not the operator. Here $\frac{1}{2\pi\nu_m}$ is the mass length.

**The display.** Every array printed in this section is given twice: in the Peirce display first, labelled $\mathrm{pau}$, whose arrays are the ones the literature prints, and in the axis-free display after it, labelled $\mathrm{axf}$, which is the display of the body and of the corpus. The two are carried into one another by $L_{\mathrm{axf},e_{\imath}}=C_{\Pi}L_{\mathrm{pau},e_{\imath}}C_{\Pi}^{-1}$, and a conjugation by $C_{\Pi}$ changes no product, no anticommutator, no trace and no determinant, so every identity of the section holds in both. An array is a statement about one display; a basis operator named in the running text keeps the Peirce label, and its axis-free array is the conjugate. The label names the array and not the operator.

## Summary

Linearized gravity in biquaternionic form is the linearization of the parent article's frame route. The metric perturbation is carried by a frame perturbation $\delta\tilde{E}_{\Phi,\imath} \in \mathbb{B}_{\Phi}$ through $h_{\imath\jmath} = \langle\varepsilon_{\imath},\delta\tilde{E}_{\Phi,\jmath}\rangle_{\natural} + \langle\delta\tilde{E}_{\Phi,\imath},\varepsilon_{\jmath}\rangle_{\natural}$, and every symmetric perturbation arises this way. The sixteen frame components split as $16 = 10 + 6$, the kernel being the infinitesimal local Lorentz transformations, which leave the metric perturbation exactly invariant.

The graviton is not a material biquaternion. It is not an element of $\mathbb{B}_{\Phi}$, it is not a single element of $\mathbb{B}$ — eight real dimensions cannot hold ten components — and the natural single-biquaternion packaging $\sum h_{\imath\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}^{\natural}$ collapses to the trace $h\,e_t$, losing the scalar-free part that carries the two polarizations. The carrier is the frame perturbation, an $\mathbb{B}_{\Phi}$-valued one-form: the graviton's potential lives in the same sector as the electromagnetic potential, but as a one-form of material four-vectors rather than as one material four-vector.

The redundancy is written as $\delta\tilde{E}_{\Phi,\imath} \mapsto \delta\tilde{E}_{\Phi,\imath} - \partial/\partial x_{\imath}\,\tilde Q_{\Phi,\mathrm d}$ with $\tilde Q_{\Phi,\mathrm d} \in \mathbb{B}_{\Phi}$, which reproduces $h_{\imath\jmath} \mapsto h_{\imath\jmath} - \partial/\partial x_{\imath}\,\zeta_{\jmath} - \partial/\partial x_{\jmath}\,\zeta_{\imath}$. Its shape is the electromagnetic one — the exterior derivative of a parameter — with a material four-vector replacing the central scalar; but its origin is a diffeomorphism, for which the algebra has no representation. The shape is transcribed; the origin is not supplied.

The field strength is the linearized Riemann tensor, invariant under the transformation above, and further from the algebra than $h$: a rank-four tensor with twenty components, held by the framework only as a bivector-valued two-form whose values lie in the Lorentz Lie algebra. The trace-reversal has a clean biquaternionic image, the frame shift $\bar{\delta\tilde{E}_{\Phi}}_{\imath} = \delta\tilde{E}_{\Phi,\imath} - \tfrac14 h\,\varepsilon_{\imath}$ with $h = 2\sum_{\jmath}\langle\varepsilon_{\mathrm{du},\jmath},\delta\tilde{E}_{\Phi,\jmath}\rangle_{\natural}$. In harmonic fixing condition, with the local Lorentz freedom fixed, the vacuum equation is $\Box_\Phi\bar{\delta\tilde{E}_{\Phi}}_{\imath} = 0$, and a transverse-traceless plane wave satisfies it with nonvanishing curvature — the standard two-polarization result, carried by the traceless part that a single biquaternion cannot hold.

What the algebra supplies is the kinematic fibre of linearized gravity and the form of its structure. What it does not supply is the dynamics: no action, no derived field equation, no diffeomorphism invariance, no coupling to matter, no empirical content. The title names a form, and that is what has been written.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Scalar imaginary, $i^2 = -1$ |
| $\mathbb{B}_{\Phi}, \mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\mathbb{B}_{H}$ | Real-quaternion subspace |
| $\varepsilon_{\imath} = (ie_t, \vec e_x, \vec e_y, \vec e_z)$ | Material basis of $\mathbb{B}_{\Phi}$ |
| $\langle\varepsilon_{\imath},\varepsilon_{\jmath}\rangle_{\natural}$ | The quaternion form on the material basis: $+1$ on the three space rows and $-1$ on the time row, the minus being the square of the $i$ in $\varepsilon_0=ie_t$ |
| $\tilde Q^{\natural}$, $\bar{\tilde Q}$, $\tilde Q^{*}$ | Quaternion conjugation, complex conjugation, and Hermitian conjugation $\tilde Q^{*}=\overline{\tilde Q^{\natural}}$ |
| $\varepsilon_{\mathrm{du},\jmath}$ | Dual material basis, $\langle\varepsilon_{\mathrm{du},k},\varepsilon_\rho\rangle_{\natural}=\delta_{k\rho}$ |
| $\varepsilon_{\mathrm{sgn}}=(1,-1,-1,-1)$ | The plain weight of the frame, $\mathrm{Sc}(e_{\imath} e_{\jmath})=\varepsilon_{\imath}\delta_{\imath\jmath}$; used in *The Fermionic Coupling at First Order* and *The Legacy Pauli Gamma Formulation* |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural} = \mathrm{Sc}(\tilde{Q}_1^{\natural}\tilde{Q}_2)$ | General quaternionic bilinear form on $\mathbb{B}_{\Phi}$, the interval |
| $x_{\imath} = (r'_{t},r_x,r_y,r_z)$, $\partial/\partial x_{\imath}$ | Real coordinates and their derivatives; the framework's imaginary time is $i x_0$ |
| $\partial/\partial R_t = -i\partial/\partial x_0$ | Relation of the framework's imaginary time derivative to $\partial/\partial x_0$ |
| $\tilde\nabla_\Phi, (\tilde\nabla_\Phi)^{\natural}, \Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural} = \sum_{\imath}\partial^2/\partial R_{\imath}^2$ | Biquaternionic gradient, conjugate, d'Alembertian |
| $\sum_{\imath,\jmath}g_{\imath\jmath}\,\mathrm{d}r_{\imath}\,\mathrm{d}r_{\jmath} = -c^2\mathrm{d}r_t^{\prime 2}+\mathrm{d}\vec r^2+\sum_{\imath,\jmath}h_{\imath\jmath}\,\mathrm{d}r_{\imath}\,\mathrm{d}r_{\jmath}$ | Linearized metric: the flat interval plus the perturbation $h_{\imath\jmath}$ |
| $\tilde{E}_{\Phi,\imath} = \varepsilon_{\imath} + \delta\tilde{E}_{\Phi,\imath}$ | Frame field and frame perturbation, $\delta\tilde{E}_{\Phi,\imath} \in \mathbb{B}_{\Phi}$ |
| $h_{\imath\jmath} = \langle\varepsilon_{\imath},\delta\tilde{E}_{\Phi,\jmath}\rangle_{\natural} + \langle\delta\tilde{E}_{\Phi,\imath},\varepsilon_{\jmath}\rangle_{\natural}$ | Metric perturbation carried by the frame perturbation |
| $h = -h_{00}+h_{11}+h_{22}+h_{33} = 2\sum_{\jmath}\langle\varepsilon_{\mathrm{du},\jmath},\delta\tilde{E}_{\Phi,\jmath}\rangle_{\natural}$ | Trace of the metric perturbation |
| $\bar{h}_{00}=h_{00}+\tfrac12h$, $\bar{h}_{\imath l}=h_{\imath l}-\tfrac12h\,\delta_{\imath l}$, $\bar{h} = -h$ | Trace-reversed perturbation; here the overbar marks trace reversal, not complex conjugation |
| $\bar{\delta\tilde{E}_{\Phi}}_{\imath} = \delta\tilde{E}_{\Phi,\imath} - \tfrac14 h\,\varepsilon_{\imath}$ | Trace-reversed frame perturbation |
| $\vec G \in \mathrm{span}_{\mathbb{R}}\{\vec e_{\imath}, i\vec e_{\imath}\}$ | Infinitesimal local Lorentz generator (complex pure vector) |
| $iL_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\imath)}}$ | The generator basis operator of the coordinate $x_{\imath}$, in the axis-free display of *Matrix Representations Conventions*; it is a basis operator, that is, an operator |
| $\tilde Q_{\Phi,\mathrm d} \in \mathbb{B}_{\Phi}$ | Connection four-vector, $\delta\tilde{E}_{\Phi,\imath} \mapsto \delta\tilde{E}_{\Phi,\imath} - \partial/\partial x_{\imath}\,\tilde Q_{\Phi,\mathrm d}$ |
| $h_{\imath\jmath} \mapsto h_{\imath\jmath} - \partial/\partial x_{\imath}\,\zeta_{\jmath} - \partial/\partial x_{\jmath}\,\zeta_{\imath}$, $\zeta_{\jmath} = \langle\tilde Q_{\Phi,\mathrm d},\varepsilon_{\jmath}\rangle_{\natural}$ | Linearized local transformation |
| $\mathrm{Riem}_{\imath\jmath\rho\sigma}$ | Linearized Riemann tensor (invariant field strength) |
| $\mathrm{Ric}_{\imath\jmath}$, $G_{\imath\jmath}$ | Linearized Ricci tensor and Einstein tensor |
| $\tilde C_{\imath\jmath} = \tfrac12\sum_{\rho\sigma}\mathrm{Riem}_{\imath\jmath\rho\sigma}\varepsilon_\rho^{\natural}\varepsilon_\sigma$ | Curvature as a bivector-valued two-form |
| $-\partial/\partial x_0\bar{h}_{0\jmath}+\partial/\partial r_x\bar{h}_{1\jmath}+\partial/\partial r_y\bar{h}_{2\jmath}+\partial/\partial r_z\bar{h}_{3\jmath} = 0$ | Harmonic fixing condition |
| $\Box_\Phi\bar{h}_{\imath\jmath} = -\tfrac{16\pi G}{c^4}T_{\imath\jmath}$ | Linearized Einstein equation |
| $A_{\imath\jmath}$, plus/cross | Plane-wave amplitude; the two polarizations |
| $2\,\mathrm{Sc}(\tilde{H}_{\Psi,1}\tilde{H}_{\Psi,2}^{*})$ | Trace reading of the Hermitian form on the informational sector |

## Further Reading

- [The AXF Matrices: Axis-Free, Integer Entries](the-axf-matrices-axis-free-integer-entries.html#why-the-pauli-and-the-gamma-displays-are-refused), for the reasons the AXF matrices replace the Pauli and gamma matrices.
- Companion articles: [Curved Spacetime and the Biquaternion Framework](curved-spacetime-and-the-biquaternion-framework.html); [The Minimal Coupling in Biquaternionic Form](the-minimal-coupling-in-biquaternionic-form.html); [Maxwell's Equations in the Biquaternionic Formulation](maxwells-equations-in-the-biquaternionic-formulation.html); [The Field-Strength Biquaternion and Its Invariants](the-field-strength-biquaternion-and-its-invariants.html); [Exercise: The Electromagnetic Energy–Momentum Tensor](exercise-the-electromagnetic-energy-momentum-tensor.html); [Four-Vectors and the Interval](four-vectors-and-the-interval.html); [States, Observables and the Born Weight](states-observables-and-the-born-weight.html); [The Lorentz Group in Biquaternionic Form: Structure and Representations](the-lorentz-group-in-biquaternionic-form-structure-and-representations.html); [Canonical Quantization of the Biquaternion Dirac Field](the-spin-statistics-theorem-in-biquaternionic-form.html).
- Charles W. Misner, Kip S. Thorne, and John A. Wheeler, *Gravitation* (Freeman, 1973), for the linearized theory, the transverse-traceless fixing condition, and the two polarizations of a gravitational wave.
- Robert M. Wald, *General Relativity* (Chicago, 1984), for the linearized Einstein equation, the trace-reversal, and the harmonic fixing condition.
- Sean M. Carroll, *Spacetime and Geometry: An Introduction to General Relativity* (Cambridge, 2019), for a compact treatment of linearized gravity and its structure.
- Roger Penrose and Wolfgang Rindler, *Spinors and Space-Time*, Vol. 1 (Cambridge, 1984), for the spin-coefficient and bivector formulation of the curvature on which the Weyl-tensor encoding rests.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the gauge-theoretic treatment of gravity in the same rotor language used here.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), for the original spacetime-algebra formulation of the tetrad and the curvature bivector.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the identification of the biquaternion algebra with the even part of $\mathrm{Cl}_{1,3}$ and the bivector structure of two-forms.
- V. V. Kravchenko, *Applied Quaternionic Analysis*, Research and Exposition in Mathematics 28 (Heldermann, 2003), for the two-sided quaternionic Dirac equation distinguished in *The Legacy Pauli Gamma Formulation*.
- J. Fredsted, "Obtaining consistent Lorentz gauging for a gravitationally coupled fermion," arXiv:1906.12200v3 [physics.gen-ph] (2019), for the external caution recorded in *The Fermionic Coupling at First Order*: that the standard vierbein coupling of a Dirac fermion to gravity is not unique — the varied and substituted equations differ by a term linear in the spin connection — so the ambiguity is first order in the frame perturbation and a linearized fermion–gravity system must state which form it uses. Cited as an external claim; the construction is recorded in *Curved Spacetime and the Biquaternion Framework*.
- J. Fredsted, "Spinor fields without Lorentz frames in curved spacetime using complexified quaternions," arXiv:0811.1357v4 [math-ph] (2009), for the external variant recorded in *An External Variant: Frame Fields That Carry Their Own Connection*: $\mathbb{B}_{\Phi}$-valued frame fields $s_{\imath}$ in place of a vierbein, with the connection derived from the algebraic vielbein postulate $D_\rho s_{\jmath} = 0$ rather than inserted. Cited as an external construction in its own conventions, not adopted here.
