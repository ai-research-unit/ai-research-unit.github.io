# __Exercise: The Electromagnetic Field of a Uniformly Moving Charge__

**Charge and coupling convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, and the electron carries $q=-e$. Electromagnetic potentials use the unrationalized normalization $\tilde A_\Phi=\mu q\,\tilde V_\Phi/(D\cosh\theta_{\mathrm{rap}})$ with no $4\pi$ in the potential.


----> <a href="../articles_physics_simplified/exercise-the-electromagnetic-field-of-a-uniformly-moving-charge_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This is an exercise in the electromagnetism series. It is the exactly solvable special case of its direct parent, *Exercise: The Electromagnetic Field of a Moving Charge*, which performs the Liénard–Wiechert differentiation for a charge on an arbitrary subluminal worldline and verifies the velocity–acceleration split; that exercise is in turn the downstream case declared by *Radiation from Accelerated Charges in Biquaternionic Form*, the theory article that supplies the retarded solution. The special case treated here is **uniform motion**, $d\vec v/dt'_{\mathrm{ret}} \equiv 0$. Then the acceleration field vanishes identically, the field reduces to the Lorentz-boosted Coulomb field, and — this is the point of singling the case out — the retarded position can be written in **closed form**, so the entire field is available in closed form in terms of the *present* position of the charge. Nothing in the parent is changed; every object used below is inherited from it and from its own parents, and no new formalism is introduced.

**What is assumed.** The algebra, the sectors, the conjugations, the gradient and the d'Alembertian are those of *Algebra and Element Conventions*, *Operator and Calculus Conventions* and *Frame and Metric Conventions*, and none is restated here. The field-strength biquaternion $\tilde{F} = i\vec E - c\vec B$ (pure vector), the potential $\tilde{A}_{\Phi} = i\,a'_te_t + \vec A$, and the source $Z\,\tilde{J}_{\Phi} = \frac{i\rho}{\epsilon}e_t + Z\,\vec J$ (here $\rho$ is the charge density, not a distance). The permittivity and permeability $\epsilon,\mu$ with $c = 1/\sqrt{\epsilon\mu}$, and $\vec H = \vec B/\mu$. No object of the informational sector arises below; the boost rotor is invoked only in Problem 5.

**What is inherited from the parent.** The charge $q$ moves on the worldline $x_q(t')\,\vec e_x+y_q(t')\,\vec e_y+z_q(t')\,\vec e_z$ with coordinate velocity $\vec v(t')$ and $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$. **The parameter of this exercise is the rapidity.** Throughout, $\vec v$ is the *reading* $\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ of the one kinematic angle, so $\operatorname{sech}^{2}\theta_{\mathrm{rap}}=1-\tanh^{2}\theta_{\mathrm{rap}}$, $\cosh\theta_{\mathrm{rap}}=(1-\tanh^{2}\theta_{\mathrm{rap}})^{-1/2}$, and every appearance of $\tanh\theta_{\mathrm{rap}}$ below is shorthand for the hyperbolic tangent of that angle; the case is uniform, so the angle is constant and $\theta_{\mathrm{rap}}$ may be taken out of every derivative. The $\tanh\theta_{\mathrm{rap}}$-written steps are kept because they are the standard derivation and the shortest in print, and the rapidity form of the *result* is stated once, where the closed field is set down and again in the boxed summary. The retarded time is defined implicitly by
$$
t'_{\mathrm{ret}} = t' - \frac{R}{c},
\qquad
R = \left|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z - (x_q\,\vec e_x+y_q\,\vec e_y+z_q\,\vec e_z)(t'_{\mathrm{ret}})\right|,
$$
and writing
$$
\vec R = r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z - (x_q\,\vec e_x+y_q\,\vec e_y+z_q\,\vec e_z)(t'_{\mathrm{ret}}), \qquad R = |\vec R|, \qquad \vec u_R = \frac{\vec R}{R},
\qquad
\kappa = 1 - \vec u_R\cdot\vec v,
\qquad
D = R\kappa,
$$
the Liénard–Wiechert potential is $\tilde{A}_{\Phi} = \frac{\mu q}{D}\tilde{V}_{\Phi}$ with $\tilde{V}_{\Phi} = i\,e_t + \vec v(t'_{\mathrm{ret}})$. The field splits exactly into a velocity part and an acceleration part, and for the velocity part the parent's closed component formula is
$$
\vec E_v = \frac{q}{\epsilon}\,\frac{(\operatorname{sech}^{2}\theta_{\mathrm{rap}})\left(\vec u_R-\vec v\right)}{\kappa^3 R^2},
\qquad
\vec B = \frac{1}{c}\,\vec u_R\times\vec E,
\qquad
\vec E = \vec E_v + \vec E_a,
$$
with $\vec E_a$ linear in $d\vec v/dt'_{\mathrm{ret}}$. The velocity field is of electric type and not null; the acceleration field falls one power of $R$ more slowly, is transverse and null, and is the zero-divisor realization of radiation. All source quantities are evaluated at the retarded time, and the derivative of a source quantity is written $\frac{d}{dt'_{\mathrm{ret}}}$.

**The one convention used here, stated once.** The boost rotor
$$
\tilde U_{\vec v_b} = \cosh\frac{\theta_{\mathrm{rap}}}{2} + i\,\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u,
\qquad
\vec u = \frac{\vec v_b}{v_b},
\qquad
\tanh\theta_{\mathrm{rap}} = v_b,
$$
**carries the laboratory to the frame moving with $+\vec v_b$**: applied to the rest four-velocity it produces velocity $-\vec v_b$, i.e. $\tilde U_{\vec v_b}(i\,e_t)\tilde U_{\vec v_b}^{*}$ has velocity $-\vec v_b$. This is the convention fixed by the boosting and two-body exercises of the relativity series and used by the parent. The field strength is rank two, and under this rotor it transforms by the **similarity** $\tilde{F}_2 = \tilde U^{\natural}_{\vec v_b}\tilde{F}\tilde U_{\vec v_b}$, not by the four-vector rotor conjugation $\tilde U_{\mathrm{lor}}\tilde{F}\tilde U_{\mathrm{lor}}{}^{*}$, where $\tilde U_{\mathrm{lor}}$ is a general Lorentz rotor; that is the parent's Problem 5 and we use its result.

**New notation for this exercise.** Since the uniform case is naturally organized around the charge's *present* position, write the **present separation**
$$
\vec d = r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z - (x_q(t')\,\vec e_x+y_q(t')\,\vec e_y+z_q(t')\,\vec e_z), \qquad d = |\vec d|, \qquad \vec u_d = \frac{\vec d}{d},
$$
with the components parallel and perpendicular to the (constant) velocity, $\vec u_{\mathrm{rap}} = \vec v/v$ the unit vector along it,
$$
d_\parallel = \vec u_{\mathrm{rap}}\cdot\vec d, \qquad \vec d_\perp = \vec d - d_\parallel\,\vec u_{\mathrm{rap}}, \qquad d_\perp^2 = d^2 - d_\parallel^2 .
$$
The arrow on $\vec u_d$ is a unit vector; the symbol $\rho$ is reserved for the charge density, so the present distance is $d$ and never $\rho$.

**What is to be shown.** Problem 1 derives the retarded position in closed form for uniform motion, so that $R$ and $\kappa$ become explicit functions of $\vec d$; this is the step that makes the case solvable and it is done before the field is written. Problem 2 turns the parent's velocity field into the closed-form **Heaviside ellipsoid** field in the present-position variable, and checks the direction and the $1/d^2$ falloff. Problem 3 verifies the non-relativistic limit against Coulomb. Problem 4 verifies the ultrarelativistic limit, where the field flattens into a transverse pancake, and states precisely the sense in which it becomes purely transverse. Problem 5 fixes and uses the boost-rotor convention, and recovers the same field as the boost of the Coulomb field. Problem 6 checks the result on the two independent cases and quantifies the present-position fallacy, and evaluates the field invariants.

**The result.** Writing
$$
D = \sqrt{d_\parallel^2 + (\operatorname{sech}^{2}\theta_{\mathrm{rap}})\,d_\perp^2},
$$
the field of a charge in uniform motion is, in closed form about the **present** position,
$$
\vec E = \frac{q}{\epsilon}\,\frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}\,\vec d}{\left(d_\parallel^2 + (\operatorname{sech}^{2}\theta_{\mathrm{rap}})\,d_\perp^2\right)^{3/2}}
= \frac{q}{\epsilon}\,\frac{(\operatorname{sech}^{2}\theta_{\mathrm{rap}})\,\vec d}{\left(d_\parallel^2 + d_\perp^2/\cosh^{2}\theta_{\mathrm{rap}}\right)^{3/2}},
\qquad
\vec B = \vec v\times\vec E,
$$
with $\cosh\theta_{\mathrm{rap}}=(1-\tanh^{2}\theta_{\mathrm{rap}})^{-1/2}=\cosh\theta_{\mathrm{rap}}$. In the parameter the same field is
$$
\vec E = \frac{q}{\epsilon}\,\frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}\,\vec d}{\left(d_\parallel^2 + d_\perp^2\operatorname{sech}^{2}\theta_{\mathrm{rap}}\right)^{3/2}},
\qquad
\vec B = \tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}\times\vec E ,
$$
since $\operatorname{sech}^{2}\theta_{\mathrm{rap}}=1-\tanh^{2}\theta_{\mathrm{rap}}$ and $\operatorname{sech}^{2}\theta_{\mathrm{rap}}=1-\tanh^{2}\theta_{\mathrm{rap}}$: the whole anisotropy is the one number $\cosh\theta_{\mathrm{rap}}$, the spheroid's axis ratio, and the field is the Coulomb field compressed by $\operatorname{sech}^{2}\theta_{\mathrm{rap}}$ along the motion. The transverse enhancement is $\cosh\theta_{\mathrm{rap}}=(1-\tanh^{2}\theta_{\mathrm{rap}})^{-1/2}$ and the longitudinal suppression is $\operatorname{sech}^{2}\theta_{\mathrm{rap}}=1-\tanh^{2}\theta_{\mathrm{rap}}$, so the two effects are the two readings of one angle and not two independent factors. The electric field is radial *from the present position*, falls as $1/d^2$ at fixed direction, and is anisotropic: enhanced by $\cosh\theta_{\mathrm{rap}}$ in the plane transverse to the motion and suppressed by $\operatorname{sech}^{2}\theta_{\mathrm{rap}}$ along it. Surfaces of constant $D$ — hence of constant scalar potential — are oblate spheroids flattened along the direction of motion, which is the "Heaviside ellipsoid" of the title.

## The Problem

The parent gives the velocity field in terms of the retarded separation $\vec R$ and the retarded denominator $\kappa$. For a charge in uniform motion that description is not the most economical one: the retarded time equation can be solved exactly, so $\vec R$, $R$ and $\kappa$ can all be eliminated in favour of the present separation $\vec d = r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z-(x_q(t')\,\vec e_x+y_q(t')\,\vec e_y+z_q(t')\,\vec e_z)$, which is the quantity a laboratory observer actually measures. The exercise is to carry out that elimination and then to *verify* the closed form rather than assert it. The specific demands are:

1. derive the retarded position $(x_q\,\vec e_x+y_q\,\vec e_y+z_q\,\vec e_z)(t'_{\mathrm{ret}}) = x_q(t')\,\vec e_x+y_q(t')\,\vec e_y+z_q(t')\,\vec e_z - \vec v R$ in closed form, including the quadratic that fixes $R$ and the choice of its root (the two traps being that the retarded position is **not** the present position, and that for uniform motion it nevertheless has a closed form);
2. substitute into the parent's velocity field to obtain the Heaviside ellipsoid field, and check the direction of $\vec E$ and the $1/d^2$ falloff;
3. verify the non-relativistic limit (Coulomb) and the ultrarelativistic limit (transverse pancake) — two cases chosen because the second does not follow from the first;
4. fix the boost-rotor convention and confirm the closed form as the boosted Coulomb field;
5. quantify the present-position fallacy and evaluate the field invariants.

The numerical checks quoted below were performed under `/home/hp/.venvs/verify/bin/python` on constant-velocity worldlines, with the retarded time obtained independently by Newton iteration on $t'_{\mathrm{ret}} = t' - R/c$ (the iteration uses $\partial t'_{\mathrm{ret}}/\partial t' = 1/\kappa$, so it agrees with the closed form only if the closed form is right). All reported discrepancies are componentwise maxima at $\epsilon=1$, in units of the Coulomb field of the charge at the same separation, unless stated otherwise.

## Problem 1: The Retarded Position in Closed Form

**Statement.** For a charge in uniform motion, (a) integrate the worldline to show that the retarded position satisfies $(x_q\,\vec e_x+y_q\,\vec e_y+z_q\,\vec e_z)(t'_{\mathrm{ret}}) = x_q(t')\,\vec e_x+y_q(t')\,\vec e_y+z_q(t')\,\vec e_z - \vec v(r'_t-t'_{\mathrm{ret}})$, and hence, with $R = c(r'_t-t'_{\mathrm{ret}})$, the **retarded-separation identity**
$$
\vec R = \vec d + \vec v R,
\qquad
\vec d = r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z - (x_q(t')\,\vec e_x+y_q(t')\,\vec e_y+z_q(t')\,\vec e_z).
$$
(b) Square it to obtain the quadratic $(\operatorname{sech}^{2}\theta_{\mathrm{rap}})R^2 - 2\tanh\theta_{\mathrm{rap}} d_\parallel R - d^2 = 0$ and show that its physical root is
$$
\boxed{\;
R = \frac{\tanh\theta_{\mathrm{rap}} d_\parallel + \sqrt{\tanh^{2}\theta_{\mathrm{rap}} d_\parallel^2 + (\operatorname{sech}^{2}\theta_{\mathrm{rap}})d^2}}{\operatorname{sech}^{2}\theta_{\mathrm{rap}}}\;},
$$
the other root being non-positive. (c) Deduce $D = R\kappa = \sqrt{d_\parallel^2 + (\operatorname{sech}^{2}\theta_{\mathrm{rap}})d_\perp^2}$ together with the **present-position identities**
$$
\vec u_R - \vec v = \frac{\vec d}{R},
\qquad
\vec u_R\cdot\vec d = D .
$$
(d) Quantify how far the retarded position is from the present position.

**Solution (a).** For constant $\vec v$ the worldline is $(x_q\,\vec e_x+y_q\,\vec e_y+z_q\,\vec e_z)(t'_{\mathrm{ret}}) = x_q(t')\,\vec e_x+y_q(t')\,\vec e_y+z_q(t')\,\vec e_z - \vec v(r'_t-t'_{\mathrm{ret}})$: between emission and observation the charge has travelled for a time $r'_t-t'_{\mathrm{ret}}$ at the constant velocity $\vec v$. The retarded-time definition gives $r'_t-t'_{\mathrm{ret}} = R/c$, so $(x_q\,\vec e_x+y_q\,\vec e_y+z_q\,\vec e_z)(t'_{\mathrm{ret}}) = x_q(t')\,\vec e_x+y_q(t')\,\vec e_y+z_q(t')\,\vec e_z - \vec v R$, and therefore
$$
\vec R = r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z - (x_q\,\vec e_x+y_q\,\vec e_y+z_q\,\vec e_z)(t'_{\mathrm{ret}}) = r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z - (x_q(t')\,\vec e_x+y_q(t')\,\vec e_y+z_q(t')\,\vec e_z) + \vec v R = \vec d + \vec v R .
$$
Two remarks belong here. First, the retarded position is **not** the present position: the two differ by $\vec v R$, and Problem 1(d) shows that this offset is not small. Second, the identity $\vec R = \vec d+\vec v R$ is exact rather than a first-order approximation — that exactness is precisely what makes uniform motion solvable.

**Solution (b).** Squaring the identity,
$$
R^2 = |\vec d+\vec v R|^2 = d^2 + 2R\,\vec d\cdot\vec v + \tanh^{2}\theta_{\mathrm{rap}} R^2
= d^2 + 2\tanh\theta_{\mathrm{rap}} d_\parallel R + \tanh^{2}\theta_{\mathrm{rap}} R^2,
$$
which rearranges to
$$
(\operatorname{sech}^{2}\theta_{\mathrm{rap}})R^2 - 2\tanh\theta_{\mathrm{rap}} d_\parallel R - d^2 = 0 .
$$
The quadratic formula gives
$$
R = \frac{\tanh\theta_{\mathrm{rap}} d_\parallel \pm \sqrt{\tanh^{2}\theta_{\mathrm{rap}} d_\parallel^2 + (\operatorname{sech}^{2}\theta_{\mathrm{rap}})d^2}}{\operatorname{sech}^{2}\theta_{\mathrm{rap}}}.
$$
Since $\sqrt{\tanh^{2}\theta_{\mathrm{rap}} d_\parallel^2 + (\operatorname{sech}^{2}\theta_{\mathrm{rap}})d^2} \ge \tanh\theta_{\mathrm{rap}}|d_\parallel| \ge \tanh\theta_{\mathrm{rap}} d_\parallel$, the branch with the minus sign gives $R\le 0$, which is not a distance; the physical root is the branch with the plus sign. Thus for $\tanh\theta_{\mathrm{rap}}<1$ there is exactly one positive root, i.e. exactly one past emission event for a uniform worldline — the parent's uniqueness statement, here made explicit. The sign of $d_\parallel$ shows that $R$ can be smaller or larger than $d$: when the charge is approaching the field point ($d_\parallel>0$) it has moved closer since emitting, so the emission event is farther, $R>d$; when it is receding ($d_\parallel<0$) the emission event is nearer, $R<d$.

**Solution (c).** From $D = R - \vec R\cdot\vec v$ and the identity,
$$
D = R - \vec d\cdot\vec v - \tanh^{2}\theta_{\mathrm{rap}} R = R(\operatorname{sech}^{2}\theta_{\mathrm{rap}}) - \tanh\theta_{\mathrm{rap}} d_\parallel .
$$
Substituting the root and simplifying,
$$
D = \sqrt{\tanh^{2}\theta_{\mathrm{rap}} d_\parallel^2 + (\operatorname{sech}^{2}\theta_{\mathrm{rap}})d^2}
= \sqrt{d_\parallel^2 + (\operatorname{sech}^{2}\theta_{\mathrm{rap}})d_\perp^2},
$$
where $d^2 = d_\parallel^2+d_\perp^2$ was used in the last step. Equivalently $D = \sqrt{d_\parallel^2 + d_\perp^2/\cosh^{2}\theta_{\mathrm{rap}}}$. For the first present-position identity, divide the retarded-separation identity by $R$:
$$
\vec u_R - \vec v = \frac{\vec R - R\vec v}{R} = \frac{\vec d}{R}.
$$
This is the key to the whole exercise: the retarded combination $\vec u_R-\vec v$ that appears in the parent's velocity field is **parallel to the present separation**. For the second, $\vec u_R\cdot\vec d = (\vec d/R+\vec v)\cdot\vec d = d^2/R + \tanh\theta_{\mathrm{rap}} d_\parallel$, which equals $D$ by the quadratic.

**Solution (d).** The charge has moved a distance
$$
\left|x_q(t')\,\vec e_x+y_q(t')\,\vec e_y+z_q(t')\,\vec e_z - (x_q\,\vec e_x+y_q\,\vec e_y+z_q\,\vec e_z)(t'_{\mathrm{ret}})\right| = \tanh\theta_{\mathrm{rap}} R
$$
along $\vec u_{\mathrm{rap}}$ since emission. This is not a small correction at relativistic speeds. For the representative case $\vec v = 0.9\,(1,1,1)/\sqrt{3}$, $x_q(t')\,\vec e_x+y_q(t')\,\vec e_y+z_q(t')\,\vec e_z = \vec v r'_t$ and observation at $r'_{t} = 3$, $(r_x,r_y,r_z)=(2,-1.3,0.7)$ (in the units of the check), the closed form gives
$$
R = 2.362563, \qquad \kappa = 0.910632, \qquad D = 2.151426, \qquad d = 3.0175, \qquad \tanh\theta_{\mathrm{rap}} R = 2.1263 :
$$
the emission event is $2.13$ away from the present position while the field point is $3.02$ away, so the offset is about $70\%$ of $d$.

## Problem 2: The Field in Closed Form — the Heaviside Ellipsoid

**Statement.** (a) Substitute the present-position identities of Problem 1 into the parent's velocity field to obtain
$$
\vec E = \frac{q}{\epsilon}\,\frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}\,\vec d}{D^3},
\qquad
\vec B = \vec v\times\vec E,
$$
and note that $\vec E\parallel\vec d$. (b) Show that the field falls as $1/d^2$ at fixed direction and identify the Heaviside ellipsoid. (c) Confirm that the acceleration field vanishes identically and that the field is of electric type, not null.

**Solution (a).** Insert $\vec u_R-\vec v = \vec d/R$ and $\kappa R = D$ into $\vec E_v$:
$$
\vec E_v = \frac{q}{\epsilon}\,\frac{(\operatorname{sech}^{2}\theta_{\mathrm{rap}})}{\kappa^3 R^2}\,\frac{\vec d}{R}
= \frac{q}{\epsilon}\,\frac{(\operatorname{sech}^{2}\theta_{\mathrm{rap}})\,\vec d}{\kappa^3 R^3}
= \frac{q}{\epsilon}\,\frac{(\operatorname{sech}^{2}\theta_{\mathrm{rap}})\,\vec d}{D^3},
$$
so $\vec E$ is **parallel to the present separation** $\vec d$: the field points radially away from the charge's *present* position even though it propagated from the retarded one. For the magnetic field, write $\vec u_R = \vec d/R + \vec v$; then
$$
\vec u_R\times\vec E = \frac{\vec d}{R}\times\vec E + \vec v\times\vec E = \vec v\times\vec E,
$$
because $\vec E\parallel\vec d$, and hence $\vec B = \frac{1}{c}\vec u_R\times\vec E = \frac{1}{c}\vec v\times\vec E = \vec v\times\vec E$. It follows that $\vec B\perp\vec E$ for every configuration.

**Solution (b).** At a fixed direction $\vec u_d$ one has $D = d\sqrt{\cos^2\theta + \sin^2\theta/\cosh^{2}\theta_{\mathrm{rap}}}$, where $\theta$ is the angle between $\vec d$ and $\vec v$, so $D\propto d$ and
$$
|\vec E| = \frac{q}{\epsilon}\,\frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}}{d^2\left(\cos^2\theta + \sin^2\theta/\cosh^{2}\theta_{\mathrm{rap}}\right)^{3/2}} \propto \frac{1}{d^2}.
$$
The falloff is therefore inverse-square about the present position, with no residual $\kappa$-dependence once the direction is held fixed. The surfaces of constant scalar potential, $\xi_{\mathrm{scp}} = \frac{q}{\epsilon D} = \text{const}$, are
$$
d_\parallel^2 + \frac{d_\perp^2}{\cosh^{2}\theta_{\mathrm{rap}}} = D_0^2 ,
$$
ellipsoids of revolution about the velocity axis, with $D_0$ the constant value of $D$ on the surface: semiaxis $D_0$ along the motion and $\cosh\theta_{\mathrm{rap}} D_0$ transverse to it, flattened along the direction of motion, the **Heaviside ellipsoid**. The same flattening is visible in the field: it is enhanced in the transverse plane and suppressed along the motion, as Problem 4 makes quantitative.

**Solution (c).** Since $d\vec v/dt'_{\mathrm{ret}} = 0$ identically, the parent's acceleration field $\vec E_a$, which is linear in $d\vec v/dt'_{\mathrm{ret}}$, vanishes at every event; the uniform field is entirely the velocity field. With $\vec B = \vec v\times\vec E$ one has $\vec E\perp\vec B$ and, using $\vec u_R\cdot\vec E = \frac{q}{\epsilon}\frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}}{D^2}$ (from Problem 1(c) and the parent),
$$
I_1 = \vec E^2 - c^2\vec B^2 = \left(\vec u_R\cdot\vec E\right)^2
= \left(\frac{q}{\epsilon}\,\frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}}{D^2}\right)^{\!2} > 0,
\qquad
I_2 = \vec E\cdot\vec B = 0 .
$$
The field is of electric type with a nonzero longitudinal component and is **not** null: $\langle\tilde{F}\rangle_{\natural} = -I_1 \ne 0$ and $\tilde{F}^2 \ne 0$. It is therefore not a radiation field — consistent with $d\vec v/dt'_{\mathrm{ret}}=0$ — and this is the qualitative difference from the parent's acceleration field, which is a zero divisor.

**Evidence.** On the same set of constant-velocity worldlines, the present-position closed form and the parent's retarded formula $\vec E_v$ agreed componentwise to better than $10^{-15}$ (quoted discrepancies ranged from $7\times10^{-21}$ to $2.2\times10^{-16}$); $|\vec E\times\vec d|$ and $|\vec B - \vec v\times\vec E/c^2|$ never exceeded $2\times10^{-17}$; and $d^2|\vec E|$ at fixed direction was constant to eight significant figures under $d\mapsto 2d,4d,8d$. The invariance of $d^2|\vec E|$ at fixed direction is the numerical form of the $1/d^2$ law.

## Problem 3: The Non-Relativistic Limit Must Reduce to Coulomb

**Statement.** Take $\tanh\theta_{\mathrm{rap}}\to0$ at fixed present separation $\vec d$ and show that the closed form reduces to the Coulomb field $\vec E = \frac{q}{\epsilon}\vec u_d/d^2$, that the magnetic field vanishes linearly in $\tanh\theta_{\mathrm{rap}}$, and that the leading correction is of order $\tanh^{2}\theta_{\mathrm{rap}}$. Confirm that the retarded and present positions coincide in this limit.

**Solution.** As $\tanh\theta_{\mathrm{rap}}\to0$ one has $D = \sqrt{d_\parallel^2+(\operatorname{sech}^{2}\theta_{\mathrm{rap}})d_\perp^2}\to d$ and $\operatorname{sech}^{2}\theta_{\mathrm{rap}}\to1$, so
$$
\vec E \to \frac{q}{\epsilon}\,\frac{\vec d}{d^3} = \frac{q}{\epsilon}\,\frac{\vec u_d}{d^2},
\qquad
\vec B = \vec v\times\vec E \to 0 .
$$
This is Coulomb's law, radial from the charge, and the magnetic field vanishes as $\tanh\theta_{\mathrm{rap}}$. The retarded position converges to the present one as well: from the quadratic, as $\tanh\theta_{\mathrm{rap}}\to0$ the negative root tends to $-d$ and the physical root to $+d$, so $R\to d$; equivalently $\vec u_R = \vec d/R+\vec v\to\vec u_d$, and the offset $\tanh\theta_{\mathrm{rap}} R$ vanishes. The distinction between the two positions is a relativistic effect of order $\tanh\theta_{\mathrm{rap}}$.

For the correction, write $\theta$ for the angle between $\vec d$ and $\vec v$, so that $D = d\sqrt{\operatorname{sech}^{2}\theta_{\mathrm{rap}}\sin^2\theta}$. Then
$$
\frac{|\vec E|}{E_C} = \frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}}{\left(\operatorname{sech}^{2}\theta_{\mathrm{rap}}\sin^2\theta\right)^{3/2}}
= 1 + \tanh^{2}\theta_{\mathrm{rap}}\left(\tfrac{3}{2}\sin^2\theta - 1\right) + O(\tanh^{4}\theta_{\mathrm{rap}}),
$$
where $E_C = \frac{q}{\epsilon d^2}$ is the Coulomb field at the same distance. There is **no term linear in $\tanh\theta_{\mathrm{rap}}$**: the field depends on the velocity only through $\tanh^{2}\theta_{\mathrm{rap}}$ and the fixed direction $\vec u_{\mathrm{rap}}$. The leading correction is $O(\tanh^{2}\theta_{\mathrm{rap}})$, is anisotropic, and sits entirely in the magnitude — the direction is already the radial direction at every $\tanh\theta_{\mathrm{rap}}$. It is a suppression of relative size $\tanh^{2}\theta_{\mathrm{rap}}$ along the motion ($\theta=0$) and an enhancement of relative size $\tfrac12\tanh^{2}\theta_{\mathrm{rap}}$ in the transverse plane ($\theta=\pi/2$), the first glimpse of the flattening that dominates at the other end of the range.

**Evidence.** The maximum relative deviation from Coulomb over the sphere was computed exactly, and at $\tanh\theta_{\mathrm{rap}} = 0.1,\,0.01,\,0.001$ it equalled $\tanh^{2}\theta_{\mathrm{rap}}$ to six decimals, attained at $\theta=0$; the transverse value was $1+\tfrac12\tanh^{2}\theta_{\mathrm{rap}}+O(\tanh^{4}\theta_{\mathrm{rap}})$ (e.g. $1.005038$ at $\tanh\theta_{\mathrm{rap}}=0.1$). The direction test $|\vec E\times\vec d| = 0$ held for every $\tanh\theta_{\mathrm{rap}}$, not only in the limit, and the retarded offset $\tanh\theta_{\mathrm{rap}} R$ vanished as $\tanh\theta_{\mathrm{rap}}\to0$. This limit is the familiar static anchor and therefore the check a reader reaches for first; by itself it could not distinguish the closed form from any other expression with the same static limit, which is why Problem 4 and Problem 5 are checked as well.

## Problem 4: The Ultrarelativistic Limit — the Transverse Pancake

**Statement.** (a) With $\theta$ the angle between $\vec d$ and $\vec v$, write the field magnitude as
$$
|\vec E| = \frac{q}{\epsilon d^2}\,\frac{1}{\cosh^{2}\theta_{\mathrm{rap}}\left(\operatorname{sech}^{2}\theta_{\mathrm{rap}}\sin^2\theta\right)^{3/2}},
$$
and show that it is peaked at $\theta=\pi/2$, enhanced by $\cosh\theta_{\mathrm{rap}}$ over the Coulomb field at the same distance, suppressed by $\operatorname{sech}^{2}\theta_{\mathrm{rap}}$ at $\theta=0$, and of angular width of order $1/\cosh\theta_{\mathrm{rap}}$. (b) Determine in exactly what sense the field becomes purely transverse. (c) Show that the $1/d^2$ law and the radial direction survive the limit.

**Solution (a).** With $d_\parallel = d\cos\theta$ and $d_\perp = d\sin\theta$,
$$
D = d\sqrt{\cos^2\theta + \frac{\sin^2\theta}{\cosh^{2}\theta_{\mathrm{rap}}}} = d\sqrt{\operatorname{sech}^{2}\theta_{\mathrm{rap}}\sin^2\theta},
$$
so
$$
\frac{|\vec E|}{E_C} = \frac{1}{\cosh^{2}\theta_{\mathrm{rap}}\left(\operatorname{sech}^{2}\theta_{\mathrm{rap}}\sin^2\theta\right)^{3/2}},
\qquad
E_C = \frac{q}{\epsilon d^2}.
$$
At $\theta=\pi/2$ the factor is $1/(\cosh^{2}\theta_{\mathrm{rap}}(\operatorname{sech}^{2}\theta_{\mathrm{rap}})^{3/2}) = 1/(\cosh^{2}\theta_{\mathrm{rap}}\cosh\theta_{\mathrm{rap}}^{-3}) = \cosh\theta_{\mathrm{rap}}$: the transverse field is larger than the Coulomb field at the same distance by $\cosh\theta_{\mathrm{rap}}$. At $\theta=0$ it is $\operatorname{sech}^{2}\theta_{\mathrm{rap}}$. The profile is monotone in $\theta\in[0,\pi/2]$ and symmetric about the transverse plane. Expanding near $\theta=\pi/2$, with $\delta = \pi/2-\theta$,
$$
\frac{|\vec E|}{E_C} \approx \frac{1}{\cosh^{2}\theta_{\mathrm{rap}}\left(\delta^2+\cosh\theta_{\mathrm{rap}}^{-2}\right)^{3/2}},
$$
so the half-maximum condition gives $\delta_{1/2}^2 = (2^{2/3}-1)/\cosh^{2}\theta_{\mathrm{rap}}$, i.e.
$$
\delta_{1/2} = \frac{\sqrt{2^{2/3}-1}}{\cosh\theta_{\mathrm{rap}}} \approx \frac{0.766}{\cosh\theta_{\mathrm{rap}}}.
$$
The field is therefore concentrated into a **pancake** of angular half-width $\sim 1/\cosh\theta_{\mathrm{rap}}$ about the plane perpendicular to the motion, while the peak is enhanced by $\cosh\theta_{\mathrm{rap}}$.

**Solution (b).** Since $\vec E\parallel\vec d$ for every $\tanh\theta_{\mathrm{rap}}$, at a *fixed direction* $\theta$ the longitudinal fraction of the field is $\cos\theta$ and the transverse fraction is $\sin\theta$, both independent of $\cosh\theta_{\mathrm{rap}}$. So it is **not** true that $\vec E$ is transverse at every fixed direction: on the axis it is purely longitudinal, and at $45^\circ$ its two components are equal, however large $\cosh\theta_{\mathrm{rap}}$ is. The correct statements are the following two, and they are exact.

- In the **transverse plane** $d_\parallel=0$, one has $\vec E\parallel\vec d_\perp\perp\vec v$ and $\vec B = \vec v\times\vec E$ perpendicular to both, so both fields are purely transverse there, with
$$
|\vec E| = \frac{\cosh\theta_{\mathrm{rap}}\,q}{\epsilon\,d_\perp^2}.
$$
- At a fixed **impact parameter** $b = d_\perp$, the field is concentrated in $|d_\parallel|\lesssim b/\cosh\theta_{\mathrm{rap}}$. The transverse peak at $d_\parallel = 0$ is $\cosh\theta_{\mathrm{rap}} q/(\epsilon b^2)$, while the longitudinal component has a $\cosh\theta_{\mathrm{rap}}$-independent maximum. From
$$
E_\parallel = \frac{q}{\epsilon}\,\frac{(\operatorname{sech}^{2}\theta_{\mathrm{rap}})\,d_\parallel}{\left(d_\parallel^2+b^2/\cosh^{2}\theta_{\mathrm{rap}}\right)^{3/2}},
$$
the maximum of $|E_\parallel|$ occurs at $|d_\parallel| = b/(\sqrt{2}\cosh\theta_{\mathrm{rap}})$ and equals
$$
\max_{d_\parallel}|E_\parallel| = \frac{q}{\epsilon b^2}\,\frac{1}{\sqrt{2}\,(3/2)^{3/2}}
= \frac{0.3849\,q}{\epsilon b^2}.
$$
Hence
$$
\frac{\max_{d_\parallel}|E_\parallel|}{|E_\perp(d_\parallel=0)|} = \frac{0.3849}{\cosh\theta_{\mathrm{rap}}} \to 0 .
$$
In this precise sense — the pancake at fixed impact parameter — the ultrarelativistic field becomes **purely transverse**: the longitudinal component is a factor $1/\cosh\theta_{\mathrm{rap}}$ down, and the field in the transverse plane is exactly perpendicular to the motion. The weaker interpretation ("$\vec E$ is transverse at every point") is false at every finite $\cosh\theta_{\mathrm{rap}}$ and is not what the limit delivers; we record the caveat rather than smooth it over.

**Solution (c).** At fixed $\theta$ the magnitude is $E_C/(\cosh^{2}\theta_{\mathrm{rap}}(\operatorname{sech}^{2}\theta_{\mathrm{rap}}\sin^2\theta)^{3/2}) \propto 1/d^2$: the inverse-square law about the present position is untouched by the limit, which only moves magnitude from the axis into the transverse plane. Because $\vec E\parallel\vec d$ for every $\tanh\theta_{\mathrm{rap}}$, the field remains radial from the present position; in the transverse plane that radial direction is itself perpendicular to $\vec v$.

**Evidence.** For $\tanh\theta_{\mathrm{rap}} = 0.9,\,0.99,\,0.999,\,0.9999$ (i.e. $\cosh\theta_{\mathrm{rap}} = 2.294$ through $70.712$), the transverse field in the plane $d_\parallel=0$ equalled $\cosh\theta_{\mathrm{rap}}$ times the Coulomb field and the axial field $\operatorname{sech}^{2}\theta_{\mathrm{rap}}$ times it, to the displayed digits; the ratio $E_\parallel/E_\perp$ at $45^\circ$ was $1.000000$ for every $\cosh\theta_{\mathrm{rap}}$; the half-width from the exact profile matched $0.766/\cosh\theta_{\mathrm{rap}}$; and at fixed $b=1$ the ratio $\max|E_\parallel|/E_\perp$ was $1.68\times10^{-1},\,5.43\times10^{-2},\,1.72\times10^{-2},\,5.44\times10^{-3}$ as $\cosh\theta_{\mathrm{rap}}$ grew, i.e. proportional to $1/\cosh\theta_{\mathrm{rap}}$ with the analytic coefficient $0.385$, while $\max|E_\parallel| = 0.030629 = 0.3849/(4\pi)$ was $\cosh\theta_{\mathrm{rap}}$-independent. The $1/d^2$ falloff at fixed direction was verified separately by scaling $d$ by $2,4,8$.

## Problem 5: The Boost Rotor and the Field as a Boosted Coulomb Field

**Statement.** (a) State the rotor-direction convention and verify it on the rest four-velocity. (b) Give the correct transformation law of the field strength under a boost and use it to recover the closed form of Problem 2 as the boost of the Coulomb field, identifying the rest-frame separation. (c) State the sense in which the result is exactly, not merely asymptotically, the boosted Coulomb field.

**Solution (a).** We use the convention of the Introduction and of the parent: the rotor
$$
\tilde U_{\vec v_b} = \cosh\frac{\theta_{\mathrm{rap}}}{2} + i\,\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u,
\qquad
\tanh\theta_{\mathrm{rap}} = v_b,
$$
**carries the laboratory to the frame moving with $+\vec v_b$**. On the rest four-velocity $\tilde{V}_{\Phi,0} = i\,e_t$, using $\tilde U_{\vec v_b}^{*} = \tilde U_{\vec v_b}$ (a pure boost is Hermitian),
$$
\tilde U_{\vec v_b}\,\tilde{V}_{\Phi,0}\,\tilde U_{\vec v_b}^{*}
= ic\,\tilde U_{\vec v_b}^2
= ic\left(\cosh\theta_{\mathrm{rap}} + i\sinh\theta_{\mathrm{rap}}\,\vec u\right)
= ic\cosh\theta_{\mathrm{rap}} - c\sinh\theta_{\mathrm{rap}}\,\vec u,
$$
whose velocity is $-c\tanh\theta_{\mathrm{rap}}\,\vec u = -\vec v_b$. So the rotor built with $+\vec v_b$ carries the lab to the frame moving with $+\vec v_b$; a particle at rest in the lab appears in that frame to move with $-\vec v_b$.

**Solution (b).** The field strength is a rank-two object, not a four-vector, so the rotor conjugation $\tilde{Q}\mapsto\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}$ that acts on $\mathbb{B}_{\Phi}$ does **not** apply. As established by the parent's Problem 5, a pure boost acts on the field by the **similarity**
$$
\tilde{F}_2 = \tilde U^{\natural}_{\vec v_b}\,\tilde{F}\,\tilde U_{\vec v_b}
= \tilde U_{\vec v_b}^{-1}\tilde{F}\,\tilde U_{\vec v_b}
\qquad(\text{laboratory}\to\text{moving frame}),
$$
and inversely
$$
\tilde{F} = \tilde U_{\vec v_b}\,\tilde{F}_2\,\tilde U^{\natural}_{\vec v_b}
\qquad(\text{moving frame}\to\text{laboratory}),
$$
because $\tilde U^{\natural}_{\vec v_b} = \tilde U_{\vec v_b}^{-1}$ for a unit-norm rotor.

Now let the charge move with velocity $\vec v = \vec v_b$ in the lab, and let $\vec d$ be the lab separation from its present position. In the rest frame $\mathcal O_2$, where the charge is permanently at rest at the origin, the field is the static Coulomb field. The lab separation transforms to the rest-frame separation
$$
\vec d_2 = \cosh\theta_{\mathrm{rap}}\,d_\parallel\,\vec u_{\mathrm{rap}} + \vec d_\perp,
\qquad
d_2 = \sqrt{\cosh^{2}\theta_{\mathrm{rap}}d_\parallel^2+d_\perp^2} = \cosh\theta_{\mathrm{rap}} D :
$$
the parallel component is stretched by $\cosh\theta_{\mathrm{rap}}$, which is length contraction read in the inverse direction — the rest-frame sphere of radius $d_2$ appears in the lab as the Heaviside ellipsoid of Problem 2. The rest-frame field is
$$
\vec E_2 = \frac{q}{\epsilon}\,\frac{\vec d_2}{d_2^3},
\qquad
\vec B_2 = 0,
\qquad
\tilde{F}_2 = i\vec E_2 .
$$
Transforming back to the lab, $\vec E_\parallel = \vec E_{2,\parallel}$ and $\vec E_\perp = \cosh\theta_{\mathrm{rap}}\vec E_{2,\perp}$ (since $\vec B_2=0$), so
$$
\vec E = \frac{q}{\epsilon}\,\frac{\cosh\theta_{\mathrm{rap}}\,\vec d}{d_2^3}
= \frac{q}{\epsilon}\,\frac{\cosh\theta_{\mathrm{rap}}\,\vec d}{\cosh^{3}\theta_{\mathrm{rap}} D^3}
= \frac{q}{\epsilon}\,\frac{(\operatorname{sech}^{2}\theta_{\mathrm{rap}})\,\vec d}{D^3},
$$
which is exactly the closed form of Problem 2. The magnetic field carried back by the boost is $\vec B = \vec v\times\vec E$.

**Solution (c).** Because the charge's rest frame is inertial for *all* time when the motion is strictly uniform, the rest-frame field is the static Coulomb field at every event, with no acceleration correction; the boost is therefore exact, not a near-zone or low-velocity approximation. This is why the uniform case is the solvable one: the general Liénard–Wiechert field of an accelerated charge is not a boost of any static field, but here the boost is global and the whole field follows from it.

**Evidence.** (i) Rotor direction: the conjugated rest four-velocity had velocity exactly $-\vec v_b$ for the three boosts above. (ii) Transformation law: the similarity matched the standard component formulas to $6.7\times10^{-16}$ over sixty random boosts; the conjugation did not. (iii) Boosted Coulomb: starting from $\tilde{F}_2 = i\vec E_2$ with the rest-frame Coulomb field, the lab field $\tilde{F} = \tilde U_{\vec v_b}\tilde{F}_2\tilde U^{\natural}_{\vec v_b}$ matched the closed form of Problem 2 to $2.1\times10^{-17}$ over twenty random configurations. Using the opposite boost sign, or the wrong transformation law, did not match.

## Problem 6: Independent Checks, the Present-Position Fallacy, and the Invariants

**Statement.** (a) Verify the closed form on two independent cases. (b) Quantify the present-position fallacy by comparing the true field with the Coulomb field of the present position and with the Coulomb field of the retarded position. (c) Evaluate the invariants $I_1, I_2$, the biquaternion norm, and $\tilde{F}^2$, and state what they imply about radiation.

**Solution (a).** The two cases of Problems 3 and 4 are logically independent. The non-relativistic limit returns Coulomb with an $O(\tanh^{2}\theta_{\mathrm{rap}})$ anisotropic correction and is insensitive to the $\cosh\theta_{\mathrm{rap}}$-dependent factor that dominates at high speed; the ultrarelativistic transverse-plane value $|\vec E| = \cosh\theta_{\mathrm{rap}} q/(\epsilon d_\perp^2)$ is not accessible from the static theory by any limit and does not follow from Problem 3. Both are reproduced by the closed form exactly, and a third independent check — the rotor boost of Problem 5, which uses the biquaternion algebra rather than the Liénard–Wiechert formula — agrees as well. None of the checks is the configuration that suggested the formula: the closed form was obtained by eliminating $\vec R$ from the parent's formula, a route that could have produced the wrong present-position dependence while still passing the Coulomb limit.

**Solution (b).** The true electric field points along $\vec d$, so it is tempting to write it as the Coulomb field of the present position. It is not: with $\theta$ the angle between $\vec d$ and $\vec v$,
$$
\vec E = \Lambda(\theta)\,\vec E_{C,\text{present}},
\qquad
\vec E_{C,\text{present}} = \frac{q}{\epsilon}\,\frac{\vec d}{d^3},
\qquad
\Lambda(\theta) = \frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}}{\left(\operatorname{sech}^{2}\theta_{\mathrm{rap}}\sin^2\theta\right)^{3/2}} = \frac{(\operatorname{sech}^{2}\theta_{\mathrm{rap}})\,d^3}{D^3}.
$$
The scalar factor $\Lambda$ runs from $\operatorname{sech}^{2}\theta_{\mathrm{rap}}$ along the motion to $\cosh\theta_{\mathrm{rap}}$ in the transverse plane, so the present-position Coulomb formula fails by an anisotropic factor that is not a small correction at relativistic speeds. Nor is the retarded-position Coulomb formula correct: $\vec E_{\mathrm{ret},C} = \frac{q}{\epsilon}\vec u_R/R^2$ points along $\vec u_R$, not along $\vec d$, and its magnitude differs as well. The correct statement is the exact one of Problem 2: the field is radial *from the present position* with the Heaviside magnitude; neither the retarded nor the present position alone determines it.

**Solution (c).** With $\vec B = \vec v\times\vec E$ one has $\vec E\perp\vec B$ and
$$
I_1 = \vec E^2 - c^2\vec B^2 = \left(\vec u_R\cdot\vec E\right)^2
= \left(\frac{q}{\epsilon}\,\frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}}{D^2}\right)^{\!2} > 0,
\qquad
I_2 = \vec E\cdot\vec B = 0 .
$$
In the biquaternion normalization, with $\tilde{F} = i\vec E-c\vec B$,
$$
\boxed{\;
\langle\tilde{F}\rangle_{\natural} = -\tilde{F}^{2} = -\left(I_1 + 2ic\,I_2\right) = -I_1 < 0,
\qquad
\tilde{F}^2 = I_1 + 2ic\,I_2 = I_1 > 0\;}.
$$
The field is of electric type, is **not** null, and is not a zero divisor: $\langle\tilde{F}\rangle_{\natural}\neq0$ and $\tilde{F}^2\neq0$. It therefore carries no radiation, in agreement with $d\vec v/dt'_{\mathrm{ret}}=0$; the contrast with the parent's acceleration field, whose $\tilde{F}_a$ *is* a zero divisor, is exact.

**Evidence.** (a) The three checks just listed gave $2.1\times10^{-17}$ (rotor boost), the exact $\tanh^{2}\theta_{\mathrm{rap}}$ law of Problem 3, and the exact $\cosh\theta_{\mathrm{rap}}$ and $\operatorname{sech}^{2}\theta_{\mathrm{rap}}$ laws of Problem 4. (b) The ratio $|\vec E|/|\vec E_{C,\text{present}}| = \Lambda(\theta)$ was computed at $\tanh\theta_{\mathrm{rap}}=0.5,0.9,0.99$: at $\tanh\theta_{\mathrm{rap}}=0.9$ it was $0.190$ along the motion, $0.267$ at $30^\circ$, $0.773$ at $60^\circ$, and $2.294=\cosh\theta_{\mathrm{rap}}$ transverse; at $\tanh\theta_{\mathrm{rap}}=0.99$ it was $0.0199$, $0.0303$, $0.1459$, and $7.089$. (c) Over thirty random uniform worldlines, $|I_1-(\vec u_R\cdot\vec E)^2| \le 1.7\times10^{-18}$, $|I_2|\le 4.1\times10^{-20}$, and $|\langle\tilde{F}\rangle_{\natural}+I_1| \le 8.7\times10^{-19}$; $\tilde{F}^2$ was nonzero (of order $10^{-3}$ in the sample), so the field is not a zero divisor.

## What the Uniform Case Adds, and What It Leaves Open

**What it adds.** The uniform case turns the parent's implicit retarded construction into explicit algebra. The retarded position is available in closed form, and the identity $\vec u_R-\vec v = \vec d/R$ shows *why* the parent's velocity field can be written about the present position at all: the retarded combination that appears in the numerator is always parallel to the present separation, while the denominator collapses to $D=\sqrt{d_\parallel^2+d_\perp^2/\cosh^{2}\theta_{\mathrm{rap}}}$. The resulting closed form is exactly the boost of the Coulomb field, so the parent's remark that the uniformly moving field is "equivalently ... obtained by applying the boost rotor" is confirmed as an exact statement, with the similarity law doing the work. The two limits are then checked independently, and the ultrarelativistic pancake is made quantitative.

**What it leaves open, recorded rather than closed.**

1. **"Purely transverse" is a statement about the pancake, not about every direction.** The exact content is: in the transverse plane the field is exactly perpendicular to $\vec v$, and at fixed impact parameter the longitudinal component is a factor $0.385/\cosh\theta_{\mathrm{rap}}$ below the transverse peak. At a fixed direction the longitudinal fraction is $\cos\theta$, independent of $\cosh\theta_{\mathrm{rap}}$, so the naive interpretation is false at every finite $\cosh\theta_{\mathrm{rap}}$. This is a clarification, not a defect, but it is the step most easily smoothed over.
2. **Strictly uniform motion only.** The exact reduction to the boosted Coulomb field requires $d\vec v/dt'_{\mathrm{ret}}\equiv0$, so that the charge's rest frame is inertial for all time. A charge that is only *instantaneously* unaccelerated at the emission event still carries the parent's acceleration field $\vec E_a$ at that event; the uniform-motion result is the limit in which that field is absent everywhere, and we did not attempt to bound the "almost uniform" correction.
3. **The $\tanh\theta_{\mathrm{rap}}\to1$ behaviour of the closed-form retarded position.** The coefficient of $R^2$ in the quadratic degenerates as $\tanh\theta_{\mathrm{rap}}\to1$: for a field point ahead of the charge along the motion ($d_\parallel>0$) the closed form gives $R\sim2d_\parallel\cosh^{2}\theta_{\mathrm{rap}}\to\infty$, while for one behind it ($d_\parallel<0$) $R\to(d_\parallel^2+d_\perp^2)/(2|d_\parallel|)$, finitely (checked numerically at $\tanh\theta_{\mathrm{rap}}$ up to $0.99999$). The present-position field is finite throughout, so the limit $\tanh\theta_{\mathrm{rap}}\to1$ does not commute with reading $R$ off the quadratic. We did not pursue the caustic $\kappa\to0$ or superluminal worldlines; that remains the parent's gap 3.
4. **The similarity law is used, not derived.** We inherited $\tilde{F}_2 = \tilde U^{\natural}_{\vec v_b}\tilde{F}\tilde U_{\vec v_b}$ from the parent and verified it numerically against the standard boost, but did not derive it from the biquaternion representation of the rank-two field. That derivation remains the parent's Further Problem 3.
5. **The overall normalization of $\tilde{F} = (\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}$.** The Maxwell article records a normalization caveat for this identification; we used the parent's fixed normalization and did not re-examine it.

## Checks

1. **The retarded separation.** $\vec R=\vec d+\vec v R$ with $\vec d$ the present separation, exactly, because the charge has travelled $\vec v R$ since emission.
2. **The quadratic.** $R^2=|\vec d+\vec v R|^2=d^2+2\tanh\theta_{\mathrm{rap}} d_\parallel R+\tanh^{2}\theta_{\mathrm{rap}}R^2$ rearranges to $(\operatorname{sech}^{2}\theta_{\mathrm{rap}})R^2-2\tanh\theta_{\mathrm{rap}} d_\parallel R-d^2=0$.
3. **The root.** $R=(\tanh\theta_{\mathrm{rap}} d_\parallel\pm\sqrt{\tanh^{2}\theta_{\mathrm{rap}}d_\parallel^2+(\operatorname{sech}^{2}\theta_{\mathrm{rap}})d^2})/(\operatorname{sech}^{2}\theta_{\mathrm{rap}})$, and since $\sqrt{\tanh^{2}\theta_{\mathrm{rap}}d_\parallel^2+(\operatorname{sech}^{2}\theta_{\mathrm{rap}})d^2}\ge\tanh\theta_{\mathrm{rap}}|d_\parallel|\ge\tanh\theta_{\mathrm{rap}} d_\parallel$ the minus branch is non-positive.
4. **The denominator.** $D=R(\operatorname{sech}^{2}\theta_{\mathrm{rap}})-\tanh\theta_{\mathrm{rap}} d_\parallel=\sqrt{\tanh^{2}\theta_{\mathrm{rap}}d_\parallel^2+(\operatorname{sech}^{2}\theta_{\mathrm{rap}})d^2}=\sqrt{d_\parallel^2+(\operatorname{sech}^{2}\theta_{\mathrm{rap}})d_\perp^2}=\sqrt{d_\parallel^2+d_\perp^2/\cosh^{2}\theta_{\mathrm{rap}}}$.
5. **The present-direction identities.** $\vec u_R-\vec v=(\vec R-R\vec v)/R=\vec d/R$, and $\vec u_R\cdot\vec d=d^2/R+\tanh\theta_{\mathrm{rap}} d_\parallel=D$ by the quadratic.
6. **The closed field.** $\vec E_v=(q/\epsilon)(\operatorname{sech}^{2}\theta_{\mathrm{rap}})\vec d/(\kappa^3R^3)=q(\operatorname{sech}^{2}\theta_{\mathrm{rap}})\vec d/(\epsilon D^3)$, parallel to $\vec d$; then $\vec u_R\times\vec E=\vec d\times\vec E/R+\vec v\times\vec E=\vec v\times\vec E$, so $\vec B=\vec u_R\times\vec E/c=\vec v\times\vec E/c^2$.
7. **The Heaviside ellipsoid.** $\vec u_R\cdot\vec E=q(\operatorname{sech}^{2}\theta_{\mathrm{rap}})/(\epsilon D^2)$, and $D=d\sqrt{\cos^2\theta+\sin^2\theta/\cosh^{2}\theta_{\mathrm{rap}}}$ makes $|\vec E|=(q/\epsilon)(\operatorname{sech}^{2}\theta_{\mathrm{rap}})/(d^2(\cos^2\theta+\sin^2\theta/\cosh^{2}\theta_{\mathrm{rap}})^{3/2})$; the constant-$D$ surfaces $d_\parallel^2+d_\perp^2/\cosh^{2}\theta_{\mathrm{rap}}=D_0^2$ have semiaxes $D_0$ and $\cosh\theta_{\mathrm{rap}} D_0$.
8. **The electric type.** $I_1=\vec E^2-c^2\vec B^2=(\vec u_R\cdot\vec E)^2>0$ and $I_2=\vec E\cdot\vec B=0$, so $\langle\tilde F\rangle_{\natural}=-I_1\neq0$ and $\tilde F^2\neq0$: not a radiation field.
9. **The Coulomb limit.** $\tanh\theta_{\mathrm{rap}}\to0$ gives $D\to d$, $\vec E\to(q/\epsilon)\vec u_d/d^2$, $\vec B\to0$, and $R\to d$ with the offset $\tanh\theta_{\mathrm{rap}} R\to0$.
10. **The correction.** $|E|/E_C=(\operatorname{sech}^{2}\theta_{\mathrm{rap}})/(\operatorname{sech}^{2}\theta_{\mathrm{rap}}\sin^2\theta)^{3/2}=1+\tanh^{2}\theta_{\mathrm{rap}}(\tfrac32\sin^2\theta-1)+O(\tanh^{4}\theta_{\mathrm{rap}})$: no linear term, suppression $\tanh^{2}\theta_{\mathrm{rap}}$ at $\theta=0$ and enhancement $\tfrac12\tanh^{2}\theta_{\mathrm{rap}}$ at $\theta=\pi/2$ (e.g. $1.005038$ at $\tanh\theta_{\mathrm{rap}}=0.1$).
11. **The transverse enhancement.** At $\theta=\pi/2$ the factor is $1/(\cosh^{2}\theta_{\mathrm{rap}}(\operatorname{sech}^{2}\theta_{\mathrm{rap}})^{3/2})=1/(\cosh^{2}\theta_{\mathrm{rap}}\cosh\theta_{\mathrm{rap}}^{-3})=\cosh\theta_{\mathrm{rap}}$; at $\theta=0$ it is $\operatorname{sech}^{2}\theta_{\mathrm{rap}}$.
12. **The pancake width.** The half-maximum condition gives $\delta_{1/2}^2=(2^{2/3}-1)/\cosh^{2}\theta_{\mathrm{rap}}$, that is $\delta_{1/2}\approx0.766/\cosh\theta_{\mathrm{rap}}$.
13. **The longitudinal maximum.** $|E_\parallel|$ peaks at $|d_\parallel|=b/(\sqrt2\cosh\theta_{\mathrm{rap}})$ with $\max|E_\parallel|=(q/\epsilon b^2)/(\sqrt2(3/2)^{3/2})=0.3849\,q/(\epsilon b^2)$, a factor $0.3849/\cosh\theta_{\mathrm{rap}}$ below the transverse peak.
14. **The representative case.** $\vec v=0.9(1,1,1)/\sqrt3$, $r'_t=3$, $(r_x,r_y,r_z)=(2,-1.3,0.7)$: $d=3.0175$, $R=2.362563$, $\kappa=0.910632$, $D=R\kappa=2.151426$, and $\tanh\theta_{\mathrm{rap}} R=0.9\cdot2.362563=2.1263$, some $70\%$ of $d$.

## Summary

The field of a charge in uniform motion is the exactly solvable case of the parent's Liénard–Wiechert problem, and the reason it is solvable is that the retarded position is available in closed form. With $R = c(t'-t'_{\mathrm{ret}})$ and the present separation $\vec d = r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z-(x_q(t')\,\vec e_x+y_q(t')\,\vec e_y+z_q(t')\,\vec e_z)$, the identity $\vec R = \vec d+\vec v R$ gives the quadratic $(\operatorname{sech}^{2}\theta_{\mathrm{rap}})R^2-2\tanh\theta_{\mathrm{rap}} d_\parallel R-d^2=0$, whose physical root is the plus branch; from it follow
$$
D = R\kappa = \sqrt{d_\parallel^2+(\operatorname{sech}^{2}\theta_{\mathrm{rap}})d_\perp^2}
\qquad\text{and}\qquad
\vec u_R-\vec v = \frac{\vec d}{R},
\qquad
\vec u_R\cdot\vec d = D .
$$
The second of these is the key: the retarded combination in the numerator of the parent's velocity field is **parallel to the present separation**, so the field can be written entirely in terms of $\vec d$. Substituting into the parent's $\vec E_v$ gives the Heaviside ellipsoid field
$$
\boxed{\;
\vec E = \frac{q}{\epsilon}\,\frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}\,\vec d}{\left(d_\parallel^2+d_\perp^2/\cosh^{2}\theta_{\mathrm{rap}}\right)^{3/2}},
\qquad
\vec B = \vec v\times\vec E\;},
$$
which is radial from the *present* position, falls as $1/d^2$ at fixed direction, and is flattened along the motion. The acceleration field vanishes identically, so the field is of electric type and not null: $I_1 = \left(\frac{q}{\epsilon}\frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}}{D^2}\right)^2>0$, $I_2=0$, $\langle\tilde{F}\rangle_{\natural}=-\epsilon I_1\neq0$, $\tilde{F}^2=\epsilon I_1\neq0$; it is never a zero divisor and never radiation.

The non-relativistic limit returns Coulomb with an anisotropic $O(\tanh^{2}\theta_{\mathrm{rap}})$ correction — no linear term — and the retarded position converges to the present one; the ultrarelativistic limit concentrates the field into a transverse pancake of angular half-width $\approx0.766/\cosh\theta_{\mathrm{rap}}$, with transverse enhancement $\cosh\theta_{\mathrm{rap}}$, axial suppression $\operatorname{sech}^{2}\theta_{\mathrm{rap}}$, and a longitudinal component at fixed impact parameter that is a factor $0.385/\cosh\theta_{\mathrm{rap}}$ below the transverse peak, so the field becomes purely transverse in that precise (pancake) sense while remaining radial from the present position. A third, algebraically independent check boosts the rest-frame Coulomb field with the rotor $\tilde U_{\vec v_b}$ and recovers the same closed form to $2.1\times10^{-17}$. The convention used throughout is that the rotor built with $+\vec v_b$ carries the laboratory to the frame moving with $+\vec v_b$, and that the field transforms by the similarity $\tilde{F}_2 = \tilde U^{\natural}_{\vec v_b}\tilde{F}\tilde U_{\vec v_b}$, not by four-vector rotor conjugation.

Two things are recorded rather than closed. The first is a clarification: "purely transverse in the ultrarelativistic limit" is exact for the transverse plane and at fixed impact parameter, but false at every finite $\cosh\theta_{\mathrm{rap}}$ if read as a statement about every fixed direction, where the longitudinal fraction is $\cosh\theta_{\mathrm{rap}}$-independent. The second is that the exact reduction to the boosted Coulomb field assumes strictly uniform motion; a charge only instantaneously unaccelerated still carries an acceleration field at the emission event.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$, $\vec e_{\imath} \vec e_{\jmath} = -\delta_{\imath\jmath}e_t + \epsilon_{\imath\jmath k}\vec e_{\imath}$ |
| $i$ | Scalar imaginary, $i^2 = -1$ |
| $\mathbb{B}_{\Phi}, \mathbb{B}_{\Psi}$ | Anti-Hermitian (material) and Hermitian (informational) subspaces |
| $\mathbb{B}_{H}, \mathbb{B}_{C}$ | Real-quaternion subspace, scalar subspace |
| $\tilde\nabla_\Phi, (\tilde\nabla_\Phi)^{\natural}, \Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ | Biquaternionic gradient, its quaternion conjugate, d'Alembertian |
| $\partial/\partial R_t = -i\,\partial/\partial r'_t$ | Temporal component of the gradient |
| $\tilde{F} = i\vec E - c\vec B$ | Field-strength biquaternion (pure vector) |
| $\tilde{A}_{\Phi} = i\,a'_te_t + \vec A$ | Potential biquaternion |
| $\tilde J_{\Phi} = ic\rho\,e_t + \vec J$ | Four-current; the source is $Z\,\tilde J_{\Phi}$, with $\rho$ the charge density |
| $\epsilon, \mu$, $c = 1/\sqrt{\epsilon\mu}$ | Permittivity, permeability, speed of light in the medium |
| $\vec H = \vec B/\mu$ | Magnetic field; $\vec B$ the magnetic induction |
| $q$, $x_q(t')\,\vec e_x+y_q(t')\,\vec e_y+z_q(t')\,\vec e_z$, $\vec v(t')$ | Charge, worldline, coordinate velocity |
| $t'_{\mathrm{ret}} = t' - R/c$ | Retarded time (defined implicitly) |
| $\vec R = r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z-(x_q\,\vec e_x+y_q\,\vec e_y+z_q\,\vec e_z)(t'_{\mathrm{ret}})$, $R = \lvert\vec R\rvert$, $\vec u_R = \vec R/R$ | Retarded separation, its length and direction |
| $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ | Coordinate velocity over $c$ (constant in this exercise) |
| $\kappa = 1-\vec u_R\cdot\vec v$, $D = R\kappa$ | Retarded denominator (inherited) |
| $\vec d = r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z-(x_q(t')\,\vec e_x+y_q(t')\,\vec e_y+z_q(t')\,\vec e_z)$, $d = \lvert\vec d\rvert$, $\vec u_d = \vec d/d$ | Present separation from the charge's present position |
| $\vec u_{\mathrm{rap}} = \vec v/v$, $d_\parallel = \vec u_{\mathrm{rap}}\cdot\vec d$, $\vec d_\perp = \vec d-d_\parallel\vec u_{\mathrm{rap}}$, $d_\perp^2 = d^2-d_\parallel^2$ | Unit vector along the motion; components parallel and perpendicular to it |
| $D = \sqrt{d_\parallel^2+(\operatorname{sech}^{2}\theta_{\mathrm{rap}})d_\perp^2} = \sqrt{d_\parallel^2+d_\perp^2/\cosh^{2}\theta_{\mathrm{rap}}}$ | Retarded denominator in closed form |
| $\cosh\theta_{\mathrm{rap}}=(1-\tanh^{2}\theta_{\mathrm{rap}})^{-1/2}=\cosh\theta_{\mathrm{rap}}$ | Lorentz factor of the (constant) velocity, read from the rapidity |
| $\vec u_R-\vec v = \vec d/R$, $\vec u_R\cdot\vec d = D$ | Present-position identities of Problem 1 |
| $\vec E, \vec B$ | Electric field and magnetic induction; $\vec B = \vec v\times\vec E/c^2$ |
| $I_1 = \vec E^2-c^2\vec B^2$, $I_2 = \vec E\cdot\vec B$ | Field invariants |
| $\tilde U_{\vec v_b} = \cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u$, $\tanh\theta_{\mathrm{rap}} = v_b$ | Boost rotor; carries the lab to the frame moving with $+\vec v_b$ |
| $\tilde{F}_2 = \tilde U^{\natural}_{\vec v_b}\tilde{F}\tilde U_{\vec v_b}$ | Boost of the field (similarity, not rotor conjugation) |
| $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural}$ | Biquaternion norm |
| $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ | Scalar-part reading of the plain form (recorded, not used) |

## Further Reading

The further reading of this exercise is the parent and companion articles of this series, all present in `articles_physics/`; the standard textbook references for the Liénard–Wiechert field and its uniform-motion specialization are listed in the Further Reading sections of the parent and the theory article.

- [Introduction to the Biquaternion Universe](introduction-to-the-biquaternion-universe.html) — the algebra, the two sectors, and the local complex structure.
- [Four-Vectors and the Interval](four-vectors-and-the-interval.html) — the four-vectors, the biquaternion norm, and the zero-divisor cone on which the retarded separation sits.
- [States, Observables and the Born Weight](states-observables-and-the-born-weight.html) — the Hermitian sector, the conjugation action, and the pairing formula.
- [Maxwell's Equations in the Biquaternionic Formulation](maxwells-equations-in-the-biquaternionic-formulation.html) — the gradient, the field strength, the potential and source, and the retarded solution.
- [The Field-Strength Biquaternion and Its Invariants](the-field-strength-biquaternion-and-its-invariants.html) — the invariants $I_1,I_2$ and the null/zero-divisor characterization of radiation used in Problem 6.
- [Radiation from Accelerated Charges in Biquaternionic Form](radiation-from-accelerated-charges-in-biquaternionic-form.html) — the theory article: the retarded solution and the Liénard–Wiechert potential.
- [Exercise: The Electromagnetic Field of a Moving Charge](exercise-the-electromagnetic-field-of-a-moving-charge.html) — the direct parent: the general velocity field specialized here, and the similarity transformation law of the field.
- [The Lorentz Transformation as a Biquaternionic Rotation](the-lorentz-transformation-as-a-biquaternionic-rotation.html) — the boost rotor, its direction convention, and the open question on higher-rank tensors.
- [Exercise: Boosting a Four-Velocity and Rapidity Composition](exercise-boosting-a-four-velocity-and-rapidity-composition.html) — the convention that the rotor with $+\vec v_b$ carries the laboratory to the moving frame.
- [Relativistic Mechanics in Biquaternionic Form](relativistic-mechanics-in-biquaternionic-form.html) — the four-velocity conventions used in the rotor check.

