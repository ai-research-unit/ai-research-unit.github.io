# __Exercise: Four-Momentum Conservation in a Collision__

----> <a href="../articles_physics_simplified/exercise-four-momentum-conservation-in-a-collision_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

This is one of the exercises in the relativity series. It is a set of worked problems in four-momentum conservation for a collision, using the framework and the notation of the companion article *Relativistic Mechanics in Biquaternionic Form*. That article is the parent of this exercise: it defines the four-velocity, the four-momentum, and the mass-shell relation, and what follows applies them. The frame transformations used below are those of *The Lorentz Transformation as a Biquaternionic Rotation*, and the frame-and-translation structure is that of *The Poincaré Group and the Biquaternion Frame*. Nothing new is introduced; every result below is obtained from the tools already defined in those articles.

**What is assumed.** The algebra, the sectors, the conjugations and the biquaternion norm are those of *Algebra and Element Conventions* and *Norm and Pairing Conventions*, and none is restated here. The invariant pairing on $\mathbb{B}_{\Phi}$,
$$
\langle \tilde Q_1, \tilde Q_2\rangle = \mathrm{Sc}\!\left(\tilde Q_1\tilde Q_2^{\natural}\right),
$$
which is symmetric, real-valued on $\mathbb{B}_{\Phi}$, and reproduces the biquaternion norm on the diagonal. The four-position $\tilde R_\Phi = i r'_t\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$, the four-velocity $\tilde{V}_{\Phi} = \gamma(i\,e_t + \vec v)$ with $\langle\tilde{V}_{\Phi}\rangle_{\natural} = -1$, and the four-momentum
$$
\tilde{P}_{\Phi} = m\tilde{V}_{\Phi} = iE\,e_t + \vec p_\Phi,
\qquad \langle\tilde{P}_{\Phi}\rangle_{\natural} = -m^2,
\qquad E = m\cosh\theta_{\mathrm{rap}},\quad \vec p_\Phi = m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}.
$$
The boost biquaternion $\tilde U_{\Psi,\mathrm b} = \cosh\frac{\theta_{\mathrm{rap}}}{2} + i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u$, a Lorentz rotor, with $\tanh\theta_{\mathrm{rap}} = v_b$ and $\tilde U_{\Psi,\mathrm b}\tilde U_{\Psi,\mathrm b}^{\natural} = e_t$, and the rotor conjugation $\tilde R_\Phi \mapsto \tilde U_{\Psi,\mathrm b}\tilde R_\Phi\tilde U_{\Psi,\mathrm b}^{*}$; the Poincaré pair $(\tilde U_{\Psi,\mathrm b},\tilde{R}_{\Phi,0})$ acting by $\tilde R_\Phi\mapsto\tilde U_{\Psi,\mathrm b}\tilde R_\Phi\tilde U_{\Psi,\mathrm b}^{*}+\tilde{R}_{\Phi,0}$. The plain form is the pairing formula of *Norm and Pairing Conventions*, and it is inherited unchanged.

**What is to be shown.** The problems are: (1) the conservation law as a single biquaternion equation, its equivalence to energy and three-momentum conservation, and its frame covariance; (2) the invariant mass and the Mandelstam invariants of a $2\to2$ collision; (3) the centre-of-momentum frame and the elastic point; (4) the production threshold, in fixed-target and collider form; (5) a numerical instance checked in two frames; (6) the non-relativistic limit. Each problem is stated and then solved in full; the value of an exercise article is in the solutions. The exercise also tests its parents: two gaps found in the course of the work are reported explicitly in the closing section rather than smoothed over.

**Notation for the collision.** Two initial bodies collide and produce $n-2$ final bodies,
$$
1 + 2 \;\longrightarrow\; 3 + 4 + \dots + n,
\qquad
\tilde{P}_{\Phi,1} + \tilde{P}_{\Phi,2} = \tilde{P}_{\Phi,3} + \tilde{P}_{\Phi,4} + \dots + \tilde{P}_{\Phi,n} .
$$
Starred quantities refer to the centre-of-momentum (COM) frame, the inertial frame in which the total three-momentum vanishes. For a $2\to2$ collision we write $p^*$ for the common magnitude of the two initial COM momenta and $k^*$ for the common magnitude of the two final COM momenta, and $\theta^*$ for the COM scattering angle between $\vec p_1^*$ and $\vec p_3^*$. Unstarred quantities refer to the laboratory.

**A word on the parents.** The conservation law used below is not stated in the parent article, which treats a single particle; it is supplied here and applied. Its derivation from the translation invariance of the Poincaré frame is the subject of the planned companion *Noether's Theorem in Biquaternionic Form* and is not attempted here. What is checked here is that the law, once stated, does what a conservation law must do: it splits into the energy and momentum laws in any frame, it is preserved by every change of frame, and it yields the invariants and thresholds that the standard treatment yields.

## Problem 1: The Conservation Law as a Single Biquaternion Equation

**Statement.** (a) State the conservation law for an isolated collision as a single equation in $\mathbb{B}$ and show that it is equivalent to the separate conservation of total energy and total three-momentum. (b) Show that it is a *linear* equation, and that its consequence for the biquaternion norm is strictly weaker than the law itself. (c) Show that it is preserved by every Lorentz rotor and by every translation of the Poincaré frame. (d) Verify (a)–(c) on the two-body example of Problem 5, in the laboratory and in the COM frame.

**Solution (a).** The total four-momentum of the initial pair is
$$
\tilde{P}_{\Phi,\mathrm{in}} = \tilde{P}_{\Phi,1} + \tilde{P}_{\Phi,2},
$$
and that of the final system is $\tilde{P}_{\Phi,\mathrm{out}} = \sum_{f\ge3}\tilde{P}_{\Phi,f}$. Each summand lies in $\mathbb{B}_{\Phi}$, and $\mathbb{B}_{\Phi}$ is a real vector space, so both sums lie in $\mathbb{B}_{\Phi}$. The conservation law is the single equation
$$
\boxed{\ \tilde{P}_{\Phi,1} + \tilde{P}_{\Phi,2} = \tilde{P}_{\Phi,3} + \dots + \tilde{P}_{\Phi,n}\ }
\qquad\Longleftrightarrow\qquad
\tilde{P}_{\Phi,\mathrm{in}} - \tilde{P}_{\Phi,\mathrm{out}} = 0 .
$$
Write the difference as $i\delta_0\,e_t + \vec r_{12}$, with $\delta_0$ real and $\vec r_{12} = \sum_{\imath\in\{x,y,z\}} r_{12,k} \vec e_{\imath}$ a real three-vector, by the membership condition of $\mathbb{B}_{\Phi}$ (imaginary scalar, real vector). The scalar and vector parts of $\mathbb{B}_{\Phi}$ are extracted by the real-linear projections $\mathrm{Sc}$ and $\mathrm{Vect}$, so the single biquaternion equation vanishes if and only if its scalar and vector parts vanish separately:
$$
\mathrm{Sc}\!\left(\tilde{P}_{\Phi,\mathrm{in}}-\tilde{P}_{\Phi,\mathrm{out}}\right) = 0
\iff \sum_a E_a = \sum_f E_f,
\qquad
\mathrm{Vect}\!\left(\tilde{P}_{\Phi,\mathrm{in}}-\tilde{P}_{\Phi,\mathrm{out}}\right) = 0
\iff \sum_a \vec p_a = \sum_f \vec p_f .
$$
These are the conservation of total energy and of total three-momentum. In the parameter they are two sums of one angle each,
$$
\sum_a m_a\cosh\theta_{\mathrm{rap},a}=\sum_f m_f\cosh\theta_{\mathrm{rap},f},
\qquad
\sum_a m_a\sinh\theta_{\mathrm{rap},a}\,\vec u_{p,a}=\sum_f m_f\sinh\theta_{\mathrm{rap},f}\,\vec u_{p,f} ,
$$
which is the form in which the additivity is visible: each side is a sum over world lines, the angle enters linearly inside the hyperbolic function, and a single boost of the whole event shifts every $\theta_{\mathrm{rap},a}$ by the same amount, so the sums transform as one four-vector. Written in $\beta$ the same two lines carry a square root per term and the additivity is nowhere in sight. The biquaternion law is therefore not a new law: it is the pair of standard laws written as one $\mathbb{B}_{\Phi}$-valued equation. The reason the compression is possible is structural — energy and three-momentum are the scalar and vector components of one element of the material sector, and the $i r'_t$ convention is what puts them there.

**Remark on counting.** A reader may ask whether a single biquaternion equation can carry four real conditions. It can, because $\mathbb{B}$ is a four-dimensional *complex* algebra while the difference lies in the four-dimensional *real* subspace $\mathbb{B}_{\Phi}$: the equation $\tilde{P}_{\Phi,\mathrm{in}}-\tilde{P}_{\Phi,\mathrm{out}}=0$ is one $\mathbb{B}_{\Phi}$-valued equation, and since $\mathbb{B}_{\Phi}$ has real dimension four ($\mathbb{B}$ itself has complex dimension four, i.e. real dimension eight), it is exactly four real equations. No information is lost, and none is smuggled in.

**Solution (b).** The law is linear in the four-momenta: it equates sums, not products or norms. The biquaternion norm is not additive, and it does not commute with the sum. Applying $\langle\cdot\rangle_{\natural}$ to the law gives only
$$
\langle\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}\rangle_{\natural} = \langle\tilde{P}_{\Phi,3}+\dots+\tilde{P}_{\Phi,n}\rangle_{\natural},
$$
which is the invariance of the total invariant mass (Problem 2). This consequence is strictly weaker than the law: equality of the total norms fixes one number, while four-momentum conservation fixes four. Two final configurations with the same total invariant mass but different total three-momentum can both satisfy the norm condition, and at most one of them conserves four-momentum. (For a $2\to2$ elastic collision at fixed $s$, all COM scattering angles share the same $s$ and the same $t+u$, but only the value of $\theta^*$ determines the split $t,u$; see Problem 2.) The conservation law is thus a linear constraint on $\mathbb{B}_{\Phi}$-valued data, and it must be imposed as such.

**Solution (c).** *Lorentz rotor.* Apply the same rotor conjugation to every four-momentum, with a fixed unit-norm $\tilde U_{\mathrm{lor}}$. The conjugation is real-linear on $\mathbb{B}_{\Phi}$ and distributive over addition, so
$$
\tilde{P}_{\Phi,\mathrm{in},2} - \tilde{P}_{\Phi,\mathrm{out},2}
= \sum_a \tilde U_{\mathrm{lor}}\tilde{P}_{\Phi,a}\tilde U_{\mathrm{lor}}{}^{*} - \sum_f \tilde U_{\mathrm{lor}}\tilde{P}_{\Phi,f}\tilde U_{\mathrm{lor}}{}^{*}
= \tilde U_{\mathrm{lor}}\left(\tilde{P}_{\Phi,\mathrm{in}}-\tilde{P}_{\Phi,\mathrm{out}}\right)\tilde U_{\mathrm{lor}}{}^{*} .
$$
If the difference in the first frame vanishes, the difference in the second frame, $\mathcal O_2$, vanishes: the law holds in every frame related by a Lorentz transformation. This is the frame covariance of the conservation statement, and it is why a conservation law checked only in the frame that suggested it is not checked. The invariant content is carried by the *element* $\tilde{P}_{\Phi,\mathrm{in}}-\tilde{P}_{\Phi,\mathrm{out}}\in\mathbb{B}_{\Phi}$, which transforms as a whole.

*Translation.* A Poincaré translation $(\tilde U_{\mathrm{lor}},\tilde{R}_{\Phi,0})$ acts on the four-position by $\tilde R_\Phi\mapsto\tilde U_{\mathrm{lor}}\tilde R_\Phi\tilde U_{\mathrm{lor}}{}^{*}+\tilde{R}_{\Phi,0}$. The four-momentum of a free body is built from its four-velocity, $d\tilde R_\Phi/d\tau$, which is unchanged by a shift of the origin; the shift also drops out of the interval between any two events. Hence each $\tilde{P}_{\Phi,a}$ is translation-invariant, and so is the conservation law. Equivalently, in the Poincaré frame the four-momenta are the generators $P_{\imath}$ of the translation subgroup, and a translation acts on a plane wave of four-wavevector $\tilde K_{\Phi}=\tilde P_{\Phi}/\ell_p$, with $\ell_p$ the momentum length, by multiplication by a central scalar of unit modulus; this representation is checked in the closing section.

**Solution (d).** Take two equal masses $m_1 = m_2 = m$, in the units of the check, and a projectile of total energy $E_1 = 3m$ striking the target at rest, with the collision elastic. The laboratory four-momenta are
$$
\tilde{P}_{\Phi,1} = i\,3m\,e_t + \sqrt{8}\,m\,\vec e_z,
\qquad
\tilde{P}_{\Phi,2} = i\,m\,e_t ,
$$
so $\tilde{P}_{\Phi,\mathrm{in}} = i\,4m\,e_t + \sqrt{8}\,m\,\vec e_z$ and $s := -\langle\tilde{P}_{\Phi,\mathrm{in}}\rangle_{\natural} = (4m)^2 - 8m^2 = 8m^2$. Problem 3 gives the COM data: $W = \sqrt{s} = 2\sqrt{2}\,m$, $E^* = W/2 = \sqrt{2}\,m$, $p^* = m$, and the COM velocity $V = p^*/E^* = 1/\sqrt{2}$, $\gamma = \sqrt{2}$. For the COM scattering angle $\theta^* = 90^\circ$ the final COM momenta are $\vec p_3^* = m\,\vec e_x$, $\vec p_4^* = -m\,\vec e_x$, and boosting to the laboratory gives
$$
\tilde{P}_{\Phi,3} = i\,2m\,e_t + m\,\vec e_x + \sqrt{2}\,m\,\vec e_z,
\qquad
\tilde{P}_{\Phi,4} = i\,2m\,e_t - m\,\vec e_x + \sqrt{2}\,m\,\vec e_z .
$$
Then, in the laboratory,
$$
\mathrm{Sc}\!\left(\tilde{P}_{\Phi,3}+\tilde{P}_{\Phi,4}\right) = i\,4m = \mathrm{Sc}\!\left(\tilde{P}_{\Phi,\mathrm{in}}\right),
\qquad
\mathrm{Vect}\!\left(\tilde{P}_{\Phi,3}+\tilde{P}_{\Phi,4}\right) = \sqrt{8}\,m\,\vec e_z = \mathrm{Vect}\!\left(\tilde{P}_{\Phi,\mathrm{in}}\right),
$$
so the single equation holds and, by Solution (a), so do the energy and momentum laws. The residual $\tilde{P}_{\Phi,\mathrm{in}}-\tilde{P}_{\Phi,\mathrm{out}}$ vanishes identically here; in Problem 5 the same collision is checked numerically, with the second frame (the COM frame) added explicitly, so that the law is confirmed on the case that did not suggest it.

**A trap in the parent's four-force.** The parent defines the four-force by the *proper*-time derivative, $\tilde{\mathcal F}_{\Phi,\mathrm{frc}} = d\tilde{P}_{\Phi}/d\tau$. Since $d\tau_a = dr'_t/\gamma_a$, the sum of two of the parent's four-forces is $\tilde{\mathcal F}_{\mathrm{frc},1}+\tilde{\mathcal F}_{\mathrm{frc},2} = \gamma_d\tilde{P}_{\Phi,1}/dr'_t + \gamma_2\,d\tilde{P}_{\Phi,2}/dr'_t$, which equals $d(\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2})/dr'_t$ only when $\gamma_1 = \gamma_2$. The conservation law is the vanishing of the *coordinate*-time derivative of the *total* four-momentum, and the parent's symbol $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}$ cannot be carried over to a multi-body system without the $\gamma$ factors. This is a real gap in the parent for the present purpose, and it is recorded as such in the closing section.

## Problem 2: The Invariant Mass and the Mandelstam Invariants

**Statement.** For a $2\to2$ collision $1+2\to3+4$, define
$$
s := -\langle\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}\rangle_{\natural},
\qquad
t := -\langle\tilde{P}_{\Phi,1}-\tilde{P}_{\Phi,3}\rangle_{\natural},
\qquad
u := -\langle\tilde{P}_{\Phi,1}-\tilde{P}_{\Phi,4}\rangle_{\natural}.
$$
(a) Express $s$ in components and identify it with the square of the COM energy. (b) Express $s,t,u$ through the invariant pairing. (c) Prove $s+t+u = (m_1^2+m_2^2+m_3^2+m_4^2)$ using the conservation law. (d) Evaluate for elastic scattering and check the sum rule numerically. (e) Explain why $t$ and $u$ do not define real masses.

**Solution (a).** Since $\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2} = i(E_1+E_2)\,e_t + (\vec p_1+\vec p_2)$,
$$
\langle\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}\rangle_{\natural}
= -(E_1+E_2)^2 + (\vec p_1+\vec p_2)^2,
$$
so
$$
s = (E_1+E_2)^2 - (\vec p_1+\vec p_2)^2 .
$$
This is the standard invariant $s$. In the COM frame $\vec p_1+\vec p_2 = 0$, so $s = W^2$ with $W := E_1^*+E_2^*$ the total COM energy; and $s$ is invariant, so $W = \sqrt{s}$ in every frame. The total invariant mass is $M_{\mathrm{tot}} = W = \sqrt{s}$, and the parent's definition $\langle\tilde{P}_{\Phi}\rangle_{\natural} = -M^2$ is recovered with $M = M_{\mathrm{tot}}$ whenever $\tilde{P}_{\Phi}$ is future-directed timelike, which the sum of two future-directed timelike four-momenta always is.

**Solution (b).** Expanding the norm of a difference,
$$
\langle\tilde Q_1-\tilde Q_2\rangle_{\natural} = \langle\tilde Q_1\rangle_{\natural} + \langle\tilde Q_2\rangle_{\natural} - 2\langle\tilde Q_1,\tilde Q_2\rangle,
$$
and using $\langle\tilde{P}_{\Phi,i}\rangle_{\natural} = -m_i^2$,
$$
s = (m_1^2+m_2^2) - 2\langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,2}\rangle,
\qquad
t = (m_1^2+m_3^2) + 2\langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,3}\rangle,
\qquad
u = (m_1^2+m_4^2) + 2\langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,4}\rangle .
$$
In components, using $\langle\tilde{P}_{\Phi,A},\tilde{P}_{\Phi,B}\rangle = -E_AE_B + \vec p_A\cdot\vec p_B$,
$$
s = (m_1^2+m_2^2) + 2E_1E_2 - 2\,\vec p_1\cdot\vec p_2,
$$
and analogously for $t$ (with $2E_1E_3 - 2\vec p_1\cdot\vec p_3$ added to $(m_1^2+m_3^2)$) and for $u$.

**Solution (c).** Add the three invariants. The mass terms sum to $(3m_1^2+m_2^2+m_3^2+m_4^2)$. The pairing terms, including the minus sign in $s$ and the plus signs in $t$ and $u$, are
$$
2\left(-\langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,2}\rangle + \langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,3}\rangle + \langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,4}\rangle\right).
$$
The conservation law gives $\tilde{P}_{\Phi,2} = \tilde{P}_{\Phi,3}+\tilde{P}_{\Phi,4}-\tilde{P}_{\Phi,1}$, hence by bilinearity
$$
\langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,2}\rangle
= \langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,3}\rangle + \langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,4}\rangle - \langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,1}\rangle
= \langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,3}\rangle + \langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,4}\rangle + m_1^2,
$$
because $\langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,1}\rangle = \langle\tilde{P}_{\Phi,1}\rangle_{\natural} = -m_1^2$. The bracket in the pairing terms is therefore $-m_1^2$, so the pairing contributes $-2m_1^2$ and the total is
$$
\boxed{\ s + t + u = \left(m_1^2+m_2^2+m_3^2+m_4^2\right)\ }
$$
The sum rule is exact and rests only on the mass-shell relation and the linearity of the conservation law. It fails if the conservation law is weakened to equality of norms.

**Solution (d).** For elastic scattering $1+2\to1+2$ one has $m_3 = m_1$, $m_4 = m_2$, hence $k^* = p^*$, $E_3^* = E_1^* =: E_1^*$, and the COM final momenta are back to back. Then
$$
t = m_1^2 + m_1^2 + 2\left(-E_1^{*2} + p^{*2}\cos\theta^*\right)
= 2m_1^2 - 2E_1^{*2} + 2p^{*2}\cos\theta^* ,
$$
and with $E_1^{*2} = m_1^2 + p^{*2}$ this collapses to
$$
\boxed{\ t = -2p^{*2}\left(1-\cos\theta^*\right)\ }
$$
for $m_1 = m_3$, irrespective of $m_2 = m_4$. If in addition $m_1 = m_2 = m$, then $E_1^* = E_2^* = \sqrt{s}/2$ and the crossed invariant is $u = -2p^{*2}(1+\cos\theta^*)$; the sum rule becomes
$$
s + t + u = 4m^2 = 4E^{*2} - 4p^{*2},
$$
which is $E^{*2} - p^{*2} = m^2$ rearranged. For the example of Problem 1(d), $s = 8m^2$, $p^* = m$, and $\theta^* = 90^\circ$ give $t = u = -2m^2$, so $s+t+u = 4m^2$, in agreement with the four equal masses $m$.

**Solution (e).** The definition $\langle\tilde{P}_{\Phi}\rangle_{\natural} = -M^2$ with real $M\ge0$ presupposes that $\tilde{P}_{\Phi}$ is timelike (or null, for $M=0$). The total four-momentum of a physical initial state is future-directed timelike, so $s>0$ and $M_{\mathrm{tot}}$ is real. The crossed invariants $t$ and $u$, by contrast, are norms of *differences* of four-momenta and carry no such guarantee: for a $2\to2$ collision they can be negative, as they are in the example above ($t=u=-2m^2$). A negative $t$ or $u$ corresponds to a spacelike momentum transfer, and there is no real "mass" attached to it; the invariant is $t$ itself. The physically meaningful statements are $t\le0$ for elastic scattering with $m_1=m_3$ (from the boxed formula, since $1-\cos\theta^*\ge0$), and the sum rule of part (c). The parent's invariant-mass construction, stated for the total of a physical pair, does not extend to these crossed channels, and the exercise uses the biquaternion norm directly.

## Problem 3: The Centre-of-Momentum Frame of a Collision

**Statement.** (a) Construct the boost biquaternion that carries the laboratory to the COM frame and verify that it rotates the total four-momentum to a pure imaginary scalar. (b) Derive the COM energies and the initial and final momentum magnitudes for a general $2\to2$ collision. (c) Give the relation between the laboratory velocity of the COM frame and the total four-momentum. (d) Record the elastic case.

**Solution (a).** Let $\tilde{P}_{\Phi} = \tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}$ be the total four-momentum, with $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural} = -W^2$, where $W=\sqrt{s}>0$. The parent's relation between a four-velocity and its frame rotor, $\tilde U_{\Psi,\mathrm b} = \sqrt{-i\tilde{V}_{\Phi}^{\natural}}$, applied to the total treated as a single body of mass $M_{\mathrm{tot}} = W$, gives the rotor
$$
\boxed{\ \tilde U_{\mathrm{CM}} = \sqrt{-\frac{i}{W}\,\tilde{P}_{\Phi}^{\natural}}\ }
= \cosh\frac{\theta_{\mathrm{rap}}}{2} + i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_V,
\qquad
\tilde U_{\mathrm{CM}}\tilde U^{\natural}_{\mathrm{CM}} = e_t,
$$
where $\theta_{\mathrm{rap}}$ is the rapidity of the COM frame in the laboratory, $\tanh\theta_{\mathrm{rap}} = V$. This is the biquaternion form of the standard construction, and it is a Hermitian element of $\mathbb{B}_{\Psi}$. A direct substitution shows that
$$
\tilde U_{\mathrm{CM}}\,\tilde{P}_{\Phi}\,\tilde U_{\mathrm{CM}}^{*}
= i\,M_{\mathrm{tot}}\,e_t = iW\,e_t ,
$$
which is the statement that $\tilde{P}_{\Phi}$ has been rotated until its vector part vanishes, i.e. that the frame is the COM frame. The rotor that carries the COM frame's data back to the laboratory is the quaternion conjugate,
$$
\tilde{P}_{\Phi,a} = \tilde U^{\natural}_{\mathrm{CM}}\,\tilde{P}_{\Phi,a}^{*}\,\overline{\tilde U_{\mathrm{CM}}} ,
$$
because $\tilde U^{\natural}_{\mathrm{CM}}$ is the boost of the same rapidity in the opposite direction.

**Solution (b).** In the COM frame the vector part of $\tilde{P}_{\Phi}$ vanishes, so $\vec p_1^* + \vec p_2^* = 0$ and $E_1^* + E_2^* = W$. The mass-shell relations $E_a^{*2} = m_a^2 + p^{*2}$ (both particles share the magnitude $p^*$ because their momenta are opposite) give, by the same elimination as for the two-body decay,
$$
E_1^* = \frac{s + m_1^2 - m_2^2}{2\sqrt{s}},
\qquad
E_2^* = \frac{s + m_2^2 - m_1^2}{2\sqrt{s}},
$$
and, factoring the difference of the squares of the masses,
$$
p^{*2} = \frac{\left[s-(m_1+m_2)^2\right]\left[s-(m_1-m_2)^2\right]}{4s}.
$$
The COM energy satisfies $W\ge (m_1+m_2)$ with equality if and only if the two bodies are at relative rest, so the radicand is non-negative for every physical collision, and $p^*=0$ at the two-body threshold $W = (m_1+m_2)$. For the final pair the identical formulas hold with $m_3,m_4$ and the magnitude $k^*$:
$$
E_3^* = \frac{s + m_3^2 - m_4^2}{2\sqrt{s}},
\qquad
q^{*2} = \frac{\left[s-(m_3+m_4)^2\right]\left[s-(m_3-m_4)^2\right]}{4s}.
$$
The final momenta are opposite, $\vec p_3^* = -\vec p_4^*$, of common magnitude $k^*$, and their common direction relative to $\vec p_1^*$ is the COM scattering angle $\theta^*$. There is no constraint on $\theta^*$ from four-momentum conservation alone: conservation fixes the magnitudes and the back-to-back configuration but leaves one angle free, which is why the scattering angle must be supplied by the dynamics (or measured).

**Solution (c).** The laboratory energy and momentum of the COM frame are the total ones, $E=E_1+E_2$ and $\vec P=\vec p_1+\vec p_2$, and the COM frame moves in the laboratory with velocity
$$
\vec V = \frac{\vec P}{E},
\qquad
\gamma = \frac{1}{\sqrt{1-V^2}} = \cosh\theta_{\mathrm{rap}} = \frac{E}{W},
$$
the second equality because $E = \gamma(W + \vec V\cdot 0)$ when the total momentum vanishes in the COM frame. The laboratory energy of a body with COM energy $E_a^*$ and COM momentum $\vec p_a^*$ is therefore
$$
E_a = \gamma\left(E_a^* + \vec V\cdot\vec p_a^*\right),
$$
the standard transformation. The construction of $\tilde U_{\mathrm{CM}}$ is undefined when $\tilde{P}_{\Phi}$ is null, $W=0$; that degenerate case (massless collinear momenta) is the collision analogue of the parent's open question on null totals and is not treated here.

**Solution (d).** In the elastic case $m_3=m_1$, $m_4=m_2$, the two formulas for the momentum magnitude agree, $k^*=p^*$, as they must, and $E_3^*=E_1^*$, $E_4^*=E_2^*$: four-momentum conservation in the COM frame is then the statement that the two bodies scatter, back to back, preserving each energy and the common momentum magnitude. The only free parameter is $\theta^*$, and the crossed invariant is the boxed formula of Problem 2(d).

## Problem 4: The Production Threshold

**Statement.** (a) Derive the general threshold condition for $1+2\to3+\dots+n$. (b) For a fixed target (body 2 at rest) derive $s$ and the threshold projectile energy, and evaluate it for $p+p\to p+p+\pi_{0}$. (c) Compare with the symmetric-collider threshold and explain the advantage quantitatively.

**Solution (a).** The final system has total invariant mass $M_{\mathrm{out}} = \sum_{f\ge3}m_f$ when it is produced at rest in its own COM frame, which is the configuration of least total energy. Since $W=\sqrt{s}$ is the total COM energy and is invariant, production is possible exactly when
$$
\sqrt{s} \;\ge\; \left(\sum_{f\ge3} m_f\right) .
$$
At equality the final particles emerge with no relative kinetic energy. This is the biquaternion form of the standard threshold: it is a statement about $\langle\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}\rangle_{\natural}$, computed from the initial data, against a rest-energy sum. Because $s$ is a Lorentz invariant, the condition is frame-independent, as a threshold must be.

**Solution (b).** Let body 2 be at rest in the laboratory, so $\tilde{P}_{\Phi,2} = i\,m_2\,e_t$ and $\vec p_2=0$. Then
$$
s = (m_1^2+m_2^2) + 2E_1m_2 ,
$$
which follows from $s = (m_1^2+m_2^2) - 2\langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,2}\rangle$ with $\langle\tilde{P}_{\Phi,1},\tilde{P}_{\Phi,2}\rangle = -E_1m_2$. Setting $s = \left(\sum_{f\ge3}m_f\right)^2$ and solving for the projectile total energy,
$$
E_{1,\mathrm{thr}} = \frac{\left(\sum_{f\ge3}m_f\right)^2 - m_1^2 - m_2^2}{2m_2},
\qquad
T_{\mathrm{kin},1,\mathrm{thr}} = E_{1,\mathrm{thr}} - m_1 .
$$
For $p+p\to p+p+\pi_{0}$, with $m_p = 3.0659\times10^{-20}$ and $m_\pi = 4.4108\times10^{-21}$, the final mass sum is $2m_p+m_\pi = 6.5730\times10^{-20}$, so
$$
E_{1,\mathrm{thr}} = 3.9797\times10^{-20},
\qquad
T_{\mathrm{kin},1,\mathrm{thr}} = 9.1383\times10^{-21}.
$$
A projectile kinetic energy of $6.5353\times10^{-21}$ is below threshold ($\sqrt{s} = 6.4503\times10^{-20}$ $< \left(\sum_f m_f\right) = 6.5728\times10^{-20}$), and one of $9.8029\times10^{-21}$ is above it ($\sqrt{s} = 6.6039\times10^{-20}$); the threshold lies at the computed $9.1383\times10^{-21}$, as a direct evaluation of $s(T_{\mathrm{kin},1})$ confirms.

**Solution (c).** In a symmetric collider the two initial bodies have equal and opposite momenta, so the laboratory *is* the COM frame and $s = (2E)^2 = 4E^2$, $E$ being the total energy of each beam. The threshold is therefore
$$
E_{\mathrm{beam},\mathrm{thr}} = \tfrac{1}{2}\left(\sum_{f\ge3}m_f\right),
\qquad
T_{\mathrm{kin},\mathrm{beam},\mathrm{thr}} = \tfrac{1}{2}\left(\sum_{f\ge3}m_f\right) - m_1 .
$$
For $p+p\to p+p+\pi_{0}$ this is $E_{\mathrm{beam},\mathrm{thr}} = 3.2866\times10^{-20}$ and $T_{\mathrm{kin},\mathrm{beam},\mathrm{thr}} = 2.2053\times10^{-21}$. The collider threshold is lower by the factor
$$
\boxed{\;\frac{K_{1,\mathrm{thr}}}{K_{\mathrm{beam},\mathrm{thr}}} = \frac{279.663}{67.489} = 4.14\;},
$$
for this reaction. The origin of the factor is visible in the fixed-target expression: $s = (m_1^2+m_2^2) + 2E_1m_2$ grows only linearly with $E_1$ when one body is at rest, whereas in a collider $s=4E^2$ grows quadratically. A fixed-target beam must supply most of its energy to the centre-of-mass motion, which the conservation law leaves kinematically present; only the invariant $s$ is available for production.

## Problem 5: A Numerical Instance

**Statement.** Take two equal masses $m_1=m_2=m$ and an elastic collision with projectile total energy $E_1=3\,m$ on a stationary target. (a) Compute $s$, $W$, $E_1^*$, $p^*$, $V$, and $\gamma$. (b) For $\theta^*=90^\circ$ compute the two final laboratory four-momenta, energies, and angles. (c) Verify four-momentum conservation in both frames and the sum rule. (d) Compare the laboratory opening angle with the non-relativistic value.

**Solution (a).** With $\vec p_1$ along $\vec e_z$,
$$
\tilde{P}_{\Phi,1} = i\,3m\,e_t + \sqrt{8}\,m\,\vec e_z,
\qquad
\tilde{P}_{\Phi,2} = i\,m\,e_t,
\qquad
\tilde{P}_{\Phi} = i\,4m\,e_t + \sqrt{8}\,m\,\vec e_z .
$$
Hence
$$
s = 16m^2 - 8m^2 = 8m^2,
\qquad
W = \sqrt{s} = 2\sqrt{2}\,m = 2.828427\,m,
$$
$$
E_1^* = E_2^* = \frac{W}{2} = \sqrt{2}\,m = 1.414214\,m,
\qquad
p^* = \sqrt{E_1^{*2}-m^2} = m,
$$
$$
V = \frac{p^*}{E_1^*} = \frac{1}{\sqrt{2}} = 0.707107,
\qquad
\gamma = \frac{1}{\sqrt{1-V^2}} = \sqrt{2} = 1.414214 .
$$
The COM momentum is exactly $m$ in these units because $E_1^{*2} = 2m^2$ and $m_1^2 = m^2$; the numbers are chosen so that the arithmetic is exact.

**Solution (b).** Take the COM scattering in the $\vec e_x$–$\vec e_z$ plane with $\theta^*=90^\circ$, so
$$
\tilde{P}_{\Phi,3}^* = i\sqrt{2}\,m\,e_t + m\,\vec e_x,
\qquad
\tilde{P}_{\Phi,4}^* = i\sqrt{2}\,m\,e_t - m\,\vec e_x .
$$
The COM→labor boost is the rotation generated by $\tilde U^{\natural}_{\mathrm{CM}} = \cosh\frac{\theta_{\mathrm{rap}}}{2} - i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_V$ with $\vec u_V = \vec e_z$, which acts by the component formula of Problem 3(c) with $E_1^* = E_2^* = \sqrt{2}m$, $p^* = m$, $V = 1/\sqrt{2}$, $\gamma = \sqrt{2}$. A particle whose COM momentum is transverse to $\vec V$ acquires the laboratory momentum $\gamma p^* = \sqrt{2}\,m$ along $\vec V$ and energy $\gamma E^* = 2m$; a particle with a longitudinal COM component gains or loses according to the sign. Thus
$$
\tilde{P}_{\Phi,3} = i\,2m\,e_t + m\,\vec e_x + \sqrt{2}\,m\,\vec e_z,
\qquad
\tilde{P}_{\Phi,4} = i\,2m\,e_t - m\,\vec e_x + \sqrt{2}\,m\,\vec e_z .
$$
The laboratory energies are $E_3 = E_4 = 2m$, and the laboratory angles measured from $\vec V$ are
$$
\tan\theta_3 = \frac{p_{3\perp}}{p_{3\parallel}} = \frac{1}{\sqrt{2}},
\qquad
\tan\theta_4 = \frac{1}{\sqrt{2}},
\qquad
\theta_3 = \theta_4 = 35.2644^\circ,
$$
so the opening angle between the two final particles is $\Theta = 70.5288^\circ$.

**Solution (c).** Adding the two final four-momenta,
$$
\tilde{P}_{\Phi,3} + \tilde{P}_{\Phi,4} = i\,4m\,e_t + \sqrt{8}\,m\,\vec e_z = \tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2},
$$
so the conservation law holds exactly in the laboratory; the energy sum is $2m+2m = 4m$, and the three-momentum is $(\sqrt{2}+\sqrt{2})m\,\vec e_z = \sqrt{8}\,m\,\vec e_z$. In the COM frame it holds by construction, $\tilde{P}_{\Phi,1}^*+\tilde{P}_{\Phi,2}^* = \tilde{P}_{\Phi,3}^*+\tilde{P}_{\Phi,4}^* = i\,2\sqrt{2}\,m\,e_t$; the second frame is the one that did not suggest the law, and the check there is the independent one. The invariants are
$$
s = 8m^2,
\qquad
t = -2p^{*2}(1-\cos 90^\circ) = -2m^2,
\qquad
u = -2p^{*2}(1+\cos 90^\circ) = -2m^2,
$$
so
$$
\boxed{\;s + t + u = 8m^2 - 2m^2 - 2m^2 = 4m^2 = \left(m_1^2+m_2^2+m_3^2+m_4^2\right)\;},
$$
as the sum rule requires.

**Solution (d).** In the non-relativistic limit $E_1\to m$ and $V\to0$, so $\gamma\to1$ and the two final particles emerge at $90^\circ$ to one another. Here $\gamma=\sqrt{2}=1.414$, appreciably above $1$, and the opening angle is $70.53^\circ$, well below $90^\circ$: the relativistic contraction of the opening angle is already large at a projectile kinetic energy of $T_{\mathrm{kin},1} = E_1 - m = 2m$, which is twice the rest energy. Problem 6 quantifies the limit.

## Problem 6: The Non-Relativistic Limit

**Statement.** Expand the results above for $\vec v\ll1$ and recover (a) the separate Galilean conservation laws, (b) the fixed-target threshold as a rest-energy balance, and (c) the $90^\circ$ opening angle for equal-mass elastic scattering. Quantify why the example of Problem 5 is far from the limit.

**Solution (a).** For $\vec v_a\ll1$, $\gamma_a = 1 + \frac{1}{2}v_a^{2} + O(v^{4})$, and the four-momentum is
$$
\tilde{P}_{\Phi,a} = i\left(m_a + \frac{1}{2}m_av_a^2\right)e_t + m_a\vec v_a + O(v^{3}).
$$
The scalar part is $i$ times (rest energy + kinetic energy), and the vector part is the Newtonian momentum. Four-momentum conservation therefore splits into the separate conservation of total rest-plus-kinetic energy and of total Newtonian momentum. Because the rest masses are separately conserved in a non-relativistic collision, this is the Newtonian conservation of kinetic energy and momentum. The single biquaternion equation reproduces both, with the $i r'_t$ convention packing them into one element of $\mathbb{B}_{\Phi}$.

**Solution (b).** In the fixed-target expression $s = (m_1^2+m_2^2) + 2E_1m_2$, writing $E_1 = m_1+T_{\mathrm{kin},1}$ gives $s = (m_1+m_2)^2 + 2T_{\mathrm{kin},1}m_2$. At the production threshold $s = (M_{\mathrm{out}})^2$, so
$$
T_{\mathrm{kin},1,\mathrm{thr}} = \frac{M_{\mathrm{out}}^2 - (m_1+m_2)^2}{2m_2},
$$
which for $M_{\mathrm{out}} = m_1+m_2+\delta m$ becomes $T_{\mathrm{kin},1,\mathrm{thr}}\approx \frac{(m_1+m_2)\delta m}{m_2}$: the projectile must supply the mass excess, diluted by the recoil of the heavy target. For $p+p\to p+p+\pi_{0}$ this gives $T_{\mathrm{kin},1,\mathrm{thr}}\approx\frac{2m_p\,m_\pi}{m_p} = 2m_\pi = 8.8226\times10^{-21}$, within $3.5\%$ of the exact $9.1383\times10^{-21}$, the correction being the target's recoil kinetic energy, which the approximation neglects by setting $M_{\mathrm{out}}\approx m_1+m_2$ before expanding.

**Solution (c).** For elastic equal-mass scattering, expand the laboratory angle relations of Problem 3(c). With $V\ll1$, $\gamma\to1$, and the COM relations $p^* = mV + O(V^3)$,
$$
\boxed{\;\tan\theta_3 = \frac{\sin\theta^*}{\cosh\theta_{\mathrm{rap}}(1+\cos\theta^{*})} \to \tan\frac{\theta^*}{2},
\qquad
\tan\theta_4 = \frac{\sin\theta^*}{\cosh\theta_{\mathrm{rap}}(1-\cos\theta^{*})} \to \cot\frac{\theta^*}{2}\;},
$$
so $\theta_3+\theta_4\to\theta^*/2+(\pi-\theta^*)/2 = \pi/2$. The two final particles emerge at right angles in the laboratory, the standard Newtonian result for equal masses; the relativistic opening angle is always less than $\pi/2$, the deficit growing with $\gamma$. Problem 5 makes this concrete: at $T_{\mathrm{kin},1} = 2m$ the opening angle is $70.53^\circ$, $19.5^\circ$ below the Newtonian value, so the non-relativistic limit is nowhere near valid at twice the rest energy. For $T_{\mathrm{kin},1}\ll m$ the expansion is accurate, with relative corrections of order $V^2\sim T_{\mathrm{kin},1}/(m)$.

## Where the Parents Fall Short

Two gaps were found while applying the parents. They are reported here, with the evidence, rather than absorbed into the prose.

**Gap 1: the parent states no conservation law and no multi-body four-force.** *Relativistic Mechanics in Biquaternionic Form* defines the four-momentum and the mass-shell relation for a single particle, and it states the conservation of the four-*current*, $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{J}_{\Phi})=0$. It does not state the conservation of the total four-momentum of a system, and it defines the four-force by the proper-time derivative $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=d\tilde{P}_{\Phi}/d\tau$, which cannot be summed across bodies without the factors $\gamma_a$ (Problem 1). The conservation law is therefore supplied by this exercise, not inherited. No derivation from the translation invariance of the Poincaré frame is attempted here: that belongs to the planned companion *Noether's Theorem in Biquaternionic Form*, and its absence is a scope boundary, not an error.

**Gap 2: the parent's invariant-mass construction covers only the timelike total.** The parent (and the two-body companion) define the invariant mass by $\langle\tilde{P}_{\Phi}\rangle_{\natural} = -M^2$ with real $M\ge0$. Applied to the total four-momentum of a physical pair this is well founded, because the sum of future-directed timelike four-momenta is future-directed timelike. It does not extend to the crossed invariants $t$ and $u$ of a $2\to2$ collision, which are norms of differences and are spacelike (negative $t,u$ at $90^\circ$ in Problem 5). The exercise therefore uses the biquaternion norm directly and does not extract a real mass from $t$ or $u$; the parent's mass construction is silent on these.

**Inherited, and not re-reported.** The direction convention of the star-to-laboratory boost rotor in *The Lorentz Transformation as a Biquaternionic Rotation* (and in the two-body companion) is a known ambiguity: the rotor built with $+\vec u_V$ carries the laboratory to the COM frame, so the COM-to-laboratory rotation is generated by the quaternion conjugate. This exercise adopts that physical convention and states it explicitly (Problem 3); it was already recorded by the exercise on the two-body decay and is not claimed here as a new finding.

## Summary

We have worked four-momentum conservation for a collision as an application of the parent article's four-momentum and mass-shell relation, with the frame tools of the Lorentz and Poincaré companions.

1. **The law.** An isolated collision satisfies the single $\mathbb{B}_{\Phi}$-valued equation $\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2} = \sum_f\tilde{P}_{\Phi,f}$, which is exactly the separate conservation of total energy and total three-momentum, because the scalar and vector parts are real-linear projections. The law is linear, is preserved by every Lorentz rotor, and is invariant under translations. Its norm consequence, the invariance of $s$, is strictly weaker than the law itself.

2. **Invariants.** With $s = -\langle\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}\rangle_{\natural}$ and $t = -\langle\tilde{P}_{\Phi,1}-\tilde{P}_{\Phi,3}\rangle_{\natural}$, $u = -\langle\tilde{P}_{\Phi,1}-\tilde{P}_{\Phi,4}\rangle_{\natural}$, the sum rule $s+t+u = (m_1^2+m_2^2+m_3^2+m_4^2)$ holds exactly; for elastic scattering with $m_1=m_3$ it gives $t = -2p^{*2}(1-\cos\theta^*)$. The crossed invariants $t,u$ can be spacelike and define no real mass.

3. **COM frame.** The rotor $\tilde U_{\mathrm{CM}} = \sqrt{-\frac{i}{W}\tilde{P}_{\Phi}^{\natural}}$ carries the laboratory to the centre-of-momentum frame, rotating $\tilde{P}_{\Phi}$ to $iW\,e_t$; the conjugate rotor carries the data back. The COM energies and momentum magnitudes are $E_a^* = (s+m_a^2-m_b^2)/(2\sqrt{s})$ and $p^{*2} = [s-(m_1+m_2)^2][s-(m_1-m_2)^2]/(4s)$, and conservation leaves the COM scattering angle free.

4. **Threshold.** Production requires $\sqrt{s}\ge\left(\sum_f m_f\right)$. For a fixed target $s = (m_1^2+m_2^2)+2E_1m_2$, giving $T_{\mathrm{kin},1,\mathrm{thr}} = 9.1383\times10^{-21}$ for $p+p\to p+p+\pi_{0}$; a symmetric collider has $s=4E^2$ and needs only $2.2053\times10^{-21}$ per beam, the ratio $4.14$ reflecting the linear versus quadratic growth of $s$.

5. **Numbers.** For equal masses with $E_1=3m$ and $\theta^*=90^\circ$: $s=8m^2$, $W=2\sqrt{2}m$, $E^*=\sqrt{2}m$, $p^*=m$, $V=1/\sqrt{2}$, $\gamma=\sqrt{2}$; the laboratory four-momenta are $i\,2m\,e_t \pm m\,\vec e_x + \sqrt{2}\,m\,\vec e_z$, the laboratory angles are $35.2644^\circ$ each, the opening angle is $70.5288^\circ$, and $s+t+u=4m^2$.

6. **Limits.** The non-relativistic limit recovers Galilean energy and momentum conservation, the right-angle emergence for equal-mass elastic scattering, and the mass-excess threshold formula $T_{\mathrm{kin},1,\mathrm{thr}}\approx\frac{(m_1+m_2)\delta m}{m_2}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$, $\vec e_x\vec e_y=\vec e_z$ |
| $i$ | Scalar imaginary, $i^2=-1$ |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian subspace (material sector): imaginary scalar, real vector |
| $\mathbb{B}_{\Psi}$ | Hermitian subspace (informational sector): real scalar, imaginary vector |
| $\mathbb{B}_{H}$ | Real-quaternion subspace |
| $\mathbb{B}_{C} = \mathrm{span}_{\mathbb{R}}\{e_t,ie_t\}$ | Complex scalar subspace (centre of the algebra) |
| $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural}$ | Biquaternion norm |
| $\langle\tilde Q_1,\tilde Q_2\rangle = \mathrm{Sc}(\tilde Q_1\tilde Q_2^{\natural})$ | Invariant pairing on $\mathbb{B}_{\Phi}$ |
| $\tilde{P}_{\Phi,a} = m_a\tilde{V}_{\Phi,a} = iE_a\,e_t+\vec p_a$ | Four-momentum, $\langle\tilde{P}_{\Phi,a}\rangle_{\natural}=-m_a^2$ |
| $\tilde{V}_{\Phi,a} = \gamma_a(i\,e_t+\vec v_a)$ | Four-velocity, $\langle\tilde{V}_{\Phi,a}\rangle_{\natural}=-1$ |
| $\tilde{P}_{\Phi} = \tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}$ | Total four-momentum |
| $\tilde U_{\Psi,\mathrm b} = \cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u$ | Boost biquaternion, $\tilde U_{\Psi,\mathrm b}\tilde U_{\Psi,\mathrm b}^{\natural}=e_t$ |
| $(\tilde U_{\mathrm{lor}},\tilde{R}_{\Phi,0})$ | Poincaré transformation, $\tilde R_\Phi\mapsto\tilde U_{\mathrm{lor}}\tilde R_\Phi\tilde U_{\mathrm{lor}}{}^{*}+\tilde{R}_{\Phi,0}$ |
| $\tilde U_{\mathrm{CM}} = \sqrt{-\frac{i}{W}\tilde{P}_{\Phi}^{\natural}}$ | Boost biquaternion, laboratory to COM frame |
| $\tilde U^{\natural}_{\mathrm{CM}}$ | Quaternion conjugate, COM frame to laboratory |
| $s,t,u$ | Mandelstam invariants, $s=-\langle\tilde{P}_{\Phi,1}+\tilde{P}_{\Phi,2}\rangle_{\natural}$, etc. |
| $W = \sqrt{s} = E_1^*+E_2^*$ | Total COM energy |
| $M_{\mathrm{tot}} = W$ | Total invariant mass of the initial pair |
| $p^*,k^*$ | Initial and final common COM momentum magnitudes |
| $E_a^*, \vec p_a^*$ | COM energies and momenta |
| $\theta^*$ | COM scattering angle |
| $\vec V = \vec P/E$, $\gamma = E/W$ | Laboratory velocity and Lorentz factor of the COM frame |
| $\Theta$ | Laboratory opening angle |
| $T_{\mathrm{kin},1} = E_1 - m_1$ | Projectile kinetic energy |
| $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ | Plain trace reading on the informational sector |

## Further Reading

- Lev Landau and Evgeny Lifshitz, *The Classical Theory of Fields* (Pergamon, 1975), for the standard relativistic collision kinematics, thresholds, and Mandelstam invariants.
- J. D. Jackson, *Classical Electrodynamics* (Wiley, 1999), for fixed-target and collider kinematics and the transformation of four-momenta.
- Particle Data Group, *Review of Particle Physics*, for the particle masses and threshold energies used in Problem 4.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), for the original spacetime-algebra formulation of relativistic conservation laws.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the geometric-algebra treatment of rotors and relativistic kinematics.
- Companion articles of this series: [Relativistic Mechanics in Biquaternionic Form](relativistic-mechanics-in-biquaternionic-form.html); [The Lorentz Transformation as a Biquaternionic Rotation](the-lorentz-transformation-as-a-biquaternionic-rotation.html); [The Poincaré Group and the Biquaternion Frame](the-poincare-group-and-the-biquaternion-frame.html); [The Relativistic Two-Body Problem in Biquaternionic Form](the-relativistic-two-body-problem-in-biquaternionic-form.html); [Four-Vectors and the Interval](four-vectors-and-the-interval.html); [States, Observables and the Born Weight](states-observables-and-the-born-weight.html); The Free Klein–Gordon Equation in Biquaternionic Form.
