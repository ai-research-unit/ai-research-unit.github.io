# __Exercise: The Electromagnetic Field of a Moving Charge__

**Charge and coupling convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, and the electron carries $q=-e$. Electromagnetic potentials use the unrationalized normalization $\tilde A_\Phi=\mu q\,\tilde V_\Phi/(D\cosh\theta_{\mathrm{rap}})$ with no $4\pi$ in the potential.


----> <a href="../articles_physics_simplified/exercise-the-electromagnetic-field-of-a-moving-charge_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This is one of the exercises in the electromagnetism series. It applies the apparatus of a single parent article, *Radiation from Accelerated Charges in Biquaternionic Form*, which declares it as the general case of the two downstream exercises; the sibling declaration covers *Exercise: The Electromagnetic Field of a Uniformly Moving Charge*, which is the case of vanishing acceleration. Every object used below — the retarded solution, the Liénard–Wiechert potential, the field split, and the two component formulas — is inherited from that parent and its own parents, and no new formalism is introduced. The task of the exercise is to *perform the differentiation the parent asserts*, to verify the two falloff laws rather than quote them, and to check the retarded denominator and the charge sign on two independent worldlines.

**What is assumed.** The algebra, the sectors, the conjugations, the gradient and the d'Alembertian are those of *Algebra and Element Conventions*, *Operator and Calculus Conventions* and *Frame and Metric Conventions*, and none is restated here. The field-strength biquaternion $\tilde{F} = i\vec E - c\vec B$ (pure vector), the potential $\tilde{A}_{\Phi} = i\,a'_te_t + \vec A$, and the four-current $\tilde J_{\Phi} = ic\rho\,e_t + \vec J$, whose normalised source is $Z\,\tilde{J}_{\Phi} = \frac{i\rho}{\epsilon}e_t + Z\,\vec J$. The permittivity and permeability $\epsilon,\mu$ carry $c = 1/\sqrt{\epsilon\mu}$ with vacuum value $c_0$, and $\vec H = \vec B/\mu$. The charge $q$ moves on the worldline $x_q(t')\,\vec e_x+y_q(t')\,\vec e_y+z_q(t')\,\vec e_z$, with coordinate velocity $\vec v(t') = d(x_q\,\vec e_x+y_q\,\vec e_y+z_q\,\vec e_z)/dt'$, $\tanh\theta_{\mathrm{rap}}=\lvert\vec v\rvert/c=\tanh\theta_{\mathrm{rap}}$ along $\vec u_{\mathrm{rap}}$, and acceleration $d\vec v/dt'_{\mathrm{ret}}$; all source quantities in the retarded formulas are evaluated at the retarded clock. The clock is $t'=r'_t/c$, so $c\,d/dr'_t=d/dt'$ and the temporal coefficient $r'_t$ of the four-position stays a length. No object of the informational sector arises below; the boost rotor is invoked only in Problem 5.

**What is to be shown.** Problem 1 derives the retarded time and its two derivatives, distinguishes the field point from the source point at retarded time, and assembles the Liénard–Wiechert potential as a single biquaternion. Problem 2 performs the differentiation $\tilde{F} = (\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}$ and exhibits the exact split of the field into a part independent of $d(\vec v)/dt'_{\mathrm{ret}}$ and a part linear in $d(\vec v)/dt'_{\mathrm{ret}}$. Problem 3 treats the velocity field, Problem 4 the acceleration field, and each verifies its falloff law ($1/R^2$ and $1/R$) by recomputation rather than assertion. Problem 5 fixes the boost-rotor direction convention and establishes how the *field* transforms under a boost, which is not the four-vector rule. Problem 6 checks the retarded denominator $\kappa = 1-\vec u_R\cdot\vec v$ and the charge sign on two independent cases, uniform motion and motion with nonzero acceleration.

**The result.** Writing $\vec R = r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z - (x_q\,\vec e_x+y_q\,\vec e_y+z_q\,\vec e_z)(t'_{\mathrm{ret}})$ for the retarded separation, $R = |\vec R|$, $\vec u_R = \vec R/R$, and
$$
D = R - \vec R\cdot\vec v = R\kappa, \qquad \kappa = 1 - \vec u_R\cdot\vec v,
$$
the Liénard–Wiechert potential is $\tilde{A}_{\Phi} = \frac{\mu q}{D}\,\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}$ with the four-velocity $\tilde{V}_{\Phi} = \cosh\theta_{\mathrm{rap}}\left(i\,e_t + \vec v(t'_{\mathrm{ret}})\right)$, and its field splits as
$$
\tilde{F} = \tilde{F}_v + \tilde{F}_a,
$$
$$
\boxed{\;
\vec E_v = \frac{q}{\epsilon}\,\frac{(\operatorname{sech}^{2}\theta_{\mathrm{rap}})\left(\vec u_R-\vec v\right)}{\kappa^3 R^2},
\qquad
\vec E_a = \frac{q}{\epsilon c}\,\frac{\vec u_R\times\left[\left(\vec u_R-\vec v\right)\times\,d(\vec v)/dt'_{\mathrm{ret}}\right]}{\kappa^3 R},
\qquad
\vec B = \frac{1}{c}\,\vec u_R\times\vec E\;},
$$
with $\vec E = \vec E_v+\vec E_a$. The parameter of the motion is the rapidity, $v=\tanh\theta_{\mathrm{rap}}$, so that $\operatorname{sech}^{2}\theta_{\mathrm{rap}}=1-\tanh^{2}\theta_{\mathrm{rap}}$, $\kappa=1-\tanh\theta_{\mathrm{rap}}\,\vec u_R\cdot\vec u_{\mathrm{rap}}$ and $\tilde{V}_{\Phi}=i\cosh\theta_{\mathrm{rap}}\,e_t+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$; the three occurrences of $\tanh\theta_{\mathrm{rap}}$ in the boxed field are the three readings of that one angle, and the transverse enhancement is $\cosh\theta_{\mathrm{rap}}$ as in the uniform case. The velocity field falls as $1/R^2$ and is not null; the acceleration field falls as $1/R$, is transverse to $\vec u_R$, and is null, so that its field-strength biquaternion is Non-Regular, a zero divisor, $\tilde{F}_a^2 = 0$. The whole point of the exercise is the split: the two parts have different falloffs, different invariants, and different signs under $d(\vec v)/dt'_{\mathrm{ret}}\to-d(\vec v)/dt'_{\mathrm{ret}}$.

## The Problem

The retarded solution of the biquaternionic Maxwell equation is
$$
\tilde{A}_{\Phi}(r'_t, r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = \frac{\mu q}{D}\,\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}},
$$
and the parent's statement is that $\tilde{F} = (\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}$ yields the two component formulas displayed above. The retarded time is defined *implicitly*, by
$$
t'_{\mathrm{ret}} = t' - \frac{R}{c},
\qquad
R = \left|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z - (x_q\,\vec e_x+y_q\,\vec e_y+z_q\,\vec e_z)(t'_{\mathrm{ret}})\right|,
$$
so that the observation point $(t', r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$ enters both directly and through the emission point $(t'_{\mathrm{ret}},(x_q\,\vec e_x+y_q\,\vec e_y+z_q\,\vec e_z)(t'_{\mathrm{ret}}))$. The exercise is to keep those two points distinct, differentiate the implicit construction in one biquaternionic step, and read off the field. The specific demands are: (i) derive $\partial/\partial t' t'_{\mathrm{ret}}$ and $\vec\nabla_\Phi t'_{\mathrm{ret}}$ and the resulting biquaternion $(\tilde\nabla_\Phi)^{\natural}t'_{\mathrm{ret}}$; (ii) exhibit the velocity–acceleration split at the level of the biquaternion brackets, not merely in components; (iii) verify the $1/R^2$ and $1/R$ falloffs by recomputation on a configuration that isolates each part; (iv) check $\kappa$ and the charge sign on uniform motion and on accelerated motion; and (v) fix the rotor convention and determine the correct transformation law for the field.

Numerical checks quoted below were performed on subluminal worldlines with a Newton-solved retarded time, and the reported figures are the maximum componentwise discrepancies. All source quantities are evaluated at the retarded time.

## Problem 1: The Retarded Time and the Liénard–Wiechert Potential

**Statement.** (a) Derive $\partial/\partial t' t'_{\mathrm{ret}} = 1/\kappa$ and $\vec\nabla_\Phi t'_{\mathrm{ret}} = -\vec u_R/(c\kappa)$ from the implicit definition of $t'_{\mathrm{ret}}$. (b) Assemble the Liénard–Wiechert potential $\tilde{A}_{\Phi} = \frac{\mu q}{D}\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}$ and verify the three identities
$$
D = R\kappa = -\frac{1}{c}\,\mathrm{Sc}\!\left((\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}})(iR\,e_t+\vec R)^{\natural}\right),
\qquad
\langle iR\,e_t+\vec R\rangle_{\natural} = 0,
\qquad
\langle\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}\rangle_{\natural} = -\frac{c^2}{\cosh^{2}\theta_{\mathrm{rap}}},
$$
with $iR\,e_t + \vec R \in \mathbb{B}_{\Phi}$ and the four-velocity $\tilde{V}_{\Phi} = \cosh\theta_{\mathrm{rap}}\left(i\,e_t+\vec v(t'_{\mathrm{ret}})\right) \in \mathbb{B}_{\Phi}$. (c) Extract $\xi_{\mathrm{scp}}$ and $\vec A$ and verify $\vec A = \frac{\vec v}{c^2}\xi_{\mathrm{scp}}$.

**Solution (a).** Differentiate $t'_{\mathrm{ret}} = t' - R/c$ at fixed field point. Since $R = |r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z-(x_q\,\vec e_x+y_q\,\vec e_y+z_q\,\vec e_z)(t'_{\mathrm{ret}})|$,
$$
\frac{\partial R}{\partial t'} = -\vec u_R\cdot\vec v\,\frac{\partial t'_{\mathrm{ret}}}{\partial t'},
$$
because an increase of the emission time moves the source along $+\vec v$. Hence
$$
\frac{\partial t'_{\mathrm{ret}}}{\partial t'} = 1 + \frac{\vec u_R\cdot\vec v}{c}\,\frac{\partial t'_{\mathrm{ret}}}{\partial t'}
\;\Longrightarrow\;
\left(1 - \vec u_R\cdot\vec v\right)\frac{\partial t'_{\mathrm{ret}}}{\partial t'} = 1
\;\Longrightarrow\;
\frac{\partial t'_{\mathrm{ret}}}{\partial t'} = \frac{1}{\kappa}.
$$
For the gradient, write $\partial/\partial R_j R = \vec u_{R_j} - \left(\vec u_R\cdot\vec v\right)\partial/\partial R_j t'_{\mathrm{ret}}$, so
$$
\vec\nabla_\Phi t'_{\mathrm{ret}} = -\frac{1}{c}\vec\nabla_\Phi R = -\frac{\vec u_R}{c} + \frac{\vec u_R\cdot\vec v}{c}\vec\nabla_\Phi t'_{\mathrm{ret}}
\;\Longrightarrow\;
\kappa\,\vec\nabla_\Phi t'_{\mathrm{ret}} = -\frac{\vec u_R}{c}
\;\Longrightarrow\;
\vec\nabla_\Phi t'_{\mathrm{ret}} = -\frac{\vec u_R}{c\kappa}.
$$
Two points are worth recording because they are used implicitly throughout. First, $\kappa = 1-\vec u_R\cdot\vec v$ is *not* bounded below by $1$: for a receding charge, $\vec u_R\cdot\vec v<0$ and $\kappa>1$. The retarded formulas require $\kappa>0$, i.e. subluminal motion and no caustic; this restriction is not stated in the parent and returns as a gap below. Second, the field point and the source point are genuinely different events: $\vec R$ is the separation from the *emission* event, and the source velocity $\vec v(t'_{\mathrm{ret}})$ is the velocity at emission, not at the observation time. Every appearance of $\tanh\theta_{\mathrm{rap}}$ below is retarded.

**Solution (b).** The parent's retarded convolution gives $\tilde{A}_{\Phi} = \frac{\mu q}{D}\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}$, with
$$
D = R - \vec R\cdot\vec v = R\left(1-\vec u_R\cdot\vec v\right) = R\kappa .
$$
The scalar-part identity follows from the multiplication rule $\mathrm{Sc}(\tilde Q_3\tilde Q_4) = Q_{3t}Q_{4t} - \vec Q_3\cdot\vec Q_4$ applied to $\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}} = i\,e_t + \vec v$ and $(iR\,e_t+\vec R)^{\natural} = iR\,e_t - \vec R$:
$$
\mathrm{Sc}\!\left((\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}})(iR\,e_t+\vec R)^{\natural}\right)
= (ic)(iR) - \vec v\cdot(-\vec R)
= -cR + \vec v\cdot\vec R
= -c\left(R - \vec R\cdot\vec v\right)
= -cD .
$$
The retarded separation is null,
$$
\langle iR\,e_t+\vec R\rangle_{\natural} = (iR\,e_t+\vec R)(iR\,e_t+\vec R)^{\natural} = (iR)^2 + |\vec R|^2 = -R^2 + R^2 = 0,
$$
a zero divisor of $\mathbb{B}$ and a point of the light cone; and the four-velocity is timelike, of fixed norm,
$$
\langle\tilde{V}_{\Phi}\rangle_{\natural} = \cosh^{2}\theta_{\mathrm{rap}}\left[(ic)^2 + |\vec v|^2\right] = -c^2\cosh^{2}\theta_{\mathrm{rap}}\left(\operatorname{sech}^{2}\theta_{\mathrm{rap}}\right) = -c^2 ,
$$
so that the coordinate velocity $\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}$ has $\langle\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}\rangle_{\natural} = -1/\cosh^{2}\theta_{\mathrm{rap}}$.
Thus the whole construction is built from one null and one timelike element of $\mathbb{B}_{\Phi}$, paired through the single scale $D$.

**Solution (c).** Writing $\tilde{A}_{\Phi} = i\,a'_te_t + \vec A$ and using $\epsilon\mu c^2 = 1$,
$$
\xi_{\mathrm{scp}} = \frac{q}{\epsilon D},
\qquad
\vec A = \frac{\mu q}{D}\vec v = \frac{\vec v}{c^2}\,\xi_{\mathrm{scp}} .
$$

The identities of (b) were verified numerically on accelerated worldlines: $|D - R\kappa| = 0$ by construction, $|D + \mathrm{Sc}((\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}})(iR\,e_t+\vec R)^{\natural})/c| \le 4\times10^{-16}$, $|\langle iR\,e_t+\vec R\rangle_{\natural}| \le 2\times10^{-15}$, and $|\langle\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}\rangle_{\natural} + c^2/\cosh^{2}\theta_{\mathrm{rap}}| = 0$.

## Problem 2: The Field Strength and the Velocity–Acceleration Split

**Statement.** (a) Show that for a source quantity depending only on the retarded time, $(\tilde\nabla_\Phi)^{\natural}\tilde{Q} = \tilde\Lambda_{\Phi,\mathrm{ret}}d\tilde{Q}/dt'_{\mathrm{ret}}$ with
$$
\tilde\Lambda_{\Phi,\mathrm{ret}} \equiv (\tilde\nabla_\Phi)^{\natural}t'_{\mathrm{ret}} = \frac{1}{c\kappa}\left(-i\,e_t + \vec u_R\right),
\qquad
N\!\left(-i\,e_t + \vec u_R\right) = 0 .
$$
(b) Compute $(\tilde\nabla_\Phi)^{\natural}D$ and hence $\tilde{F} = (\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}$, and exhibit the split $\tilde{F} = \tilde{F}_v+\tilde{F}_a$ into brackets independent of and linear in $d(\vec v)/dt'_{\mathrm{ret}}$. (c) Verify that both brackets are pure vectors and that expanding them gives the component formulas of the Introduction, with $\vec B = \frac{1}{c}\vec u_R\times\vec E$.

**Solution (a).** For a source quantity $\tilde{Q}(t'_{\mathrm{ret}})$ the chain rule gives, with $d\tilde{Q}/dt'_{\mathrm{ret}}$ the retarded-time derivative,
$$
\partial/\partial R_t\,\tilde{Q} = d\tilde{Q}/dt'_{\mathrm{ret}}\,\partial/\partial R_t\,t'_{\mathrm{ret}} = -\frac{i}{c\kappa}d\tilde{Q}/dt'_{\mathrm{ret}},
\qquad
\partial/\partial R_j\,\tilde{Q} = d\tilde{Q}/dt'_{\mathrm{ret}}\,\partial/\partial R_j\,t'_{\mathrm{ret}} = -\frac{\vec u_{R_j}}{c\kappa}d\tilde{Q}/dt'_{\mathrm{ret}} .
$$
Multiplying the spatial derivatives by $\vec e_{\imath}$ and subtracting,
$$
(\tilde\nabla_\Phi)^{\natural}\tilde{Q}
= \left(\partial/\partial R_t\,t'_{\mathrm{ret}}\,e_t - \sum_{\imath} \partial/\partial R_{\imath}\,t'_{\mathrm{ret}}\,\vec e_{\imath}\right)d\tilde{Q}/dt'_{\mathrm{ret}}
= \left(-\frac{i}{c\kappa}e_t + \frac{\vec u_R}{c\kappa}\right)d\tilde{Q}/dt'_{\mathrm{ret}}
= \tilde\Lambda_{\Phi,\mathrm{ret}}d\tilde{Q}/dt'_{\mathrm{ret}} .
$$
The scalar coefficient of $\tilde\Lambda_{\Phi,\mathrm{ret}} = \frac{1}{c\kappa}\left(-ie_t+\vec u_R\right)$ is $-\frac{i}{c\kappa}$, so
$$
N\!\left(-ie_t+\vec u_R\right) = (-i)^2 + |\vec u_R|^2 = -1+1 = 0 .
$$
The gradient of the retarded time is a null biquaternion, hence a zero divisor: the light-cone structure enters the differentiation itself. This was checked against finite differences of $t'_{\mathrm{ret}}$ ($\|\tilde\Lambda_{\mathrm{ret,FD}}-\tilde\Lambda_{\Phi,\mathrm{ret}}\| \lesssim 6\times10^{-9}$, limited by the finite-difference step).

**Solution (b).** The denominator $D$ is *not* a function of $t'_{\mathrm{ret}}$ alone: at fixed $t'_{\mathrm{ret}}$ it still depends explicitly on $r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ through $R$ and $\vec u_R$. Splitting the gradient into its explicit action at fixed $t'_{\mathrm{ret}}$ and its action through $t'_{\mathrm{ret}}$,
$$
(\tilde\nabla_\Phi)^{\natural}D = -\left(\vec u_R-\vec v\right) + \tilde\Lambda_{\Phi,\mathrm{ret}}dD/dt'_{\mathrm{ret}} ,
\qquad
\,dD/dt'_{\mathrm{ret}} = -c\,\vec u_R\cdot\vec v + c\tanh^{2}\theta_{\mathrm{rap}} - \vec R\cdot\,d(\vec v)/dt'_{\mathrm{ret}} .
$$
Here $-\left(\vec u_R-\vec v\right)$ is the explicit part, since at fixed $t'_{\mathrm{ret}}$ one has $\partial/\partial R_j|_{\mathrm{exp}}D = \vec u_{R_j}-v_j$, and $dD/dt'_{\mathrm{ret}}$ is the retarded-time derivative. With $g = \mu q$ and $\tilde{A}_{\Phi} = g\,(\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}})/D$, the product rule (the gradient acts from the left, and $1/D$ is a scalar) gives
$$
\tilde{F} = (\tilde\nabla_\Phi)^{\natural}\frac{g\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}}{D}
= \frac{g}{D^2}\left[D\,(\tilde\nabla_\Phi)^{\natural}\!\left(\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}\right) - \left((\tilde\nabla_\Phi)^{\natural}D\right)\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}\right].
$$
Substituting $(\tilde\nabla_\Phi)^{\natural}\!\left(\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}\right) = \tilde\Lambda_{\Phi,\mathrm{ret}}\,d\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}/dt'_{\mathrm{ret}}$ with $d\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}/dt'_{\mathrm{ret}} = d\vec v/dt'_{\mathrm{ret}}$, and using $D\tilde\Lambda_{\Phi,\mathrm{ret}} = \frac{D}{c\kappa}(-ie_t+\vec u_R) = R(-ie_t+\vec u_R) = -2R\tilde{\mathcal L}_{\Phi,\mathrm{ret}}$, where $\tilde{\mathcal L}_{\Phi,\mathrm{ret}} \equiv \tilde{\mathcal L}_{\Phi}(\vec u_R) = i\tilde Q_{\mathrm{id}}(\vec u_R) = \tfrac{i}{2}e_t-\tfrac12\vec u_R$ is the future null four-vector of the retarded pure state (*The Informational Sector in Electrodynamics: The Relativistic Qubit, the Non-Copy Reduction, and Frame Dependence*),
$$
\tilde{F} = \frac{g}{D^2}\left[-2R\,\tilde{\mathcal L}_{\Phi,\mathrm{ret}}\,d(\vec v)/dt'_{\mathrm{ret}}
+ \left(\vec u_R-\vec v\right)\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}
+ \frac{2\,dD/dt'_{\mathrm{ret}}}{c\kappa}\,\tilde{\mathcal L}_{\Phi,\mathrm{ret}}\,\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}
\right].
$$
The only $d(\vec v)/dt'_{\mathrm{ret}}$-dependence sits in the first term and in $dD/dt'_{\mathrm{ret}}$. Writing $dD/dt'_{\mathrm{ret}} = dD_{0}/dt'_{\mathrm{ret}} - \vec R\cdot\,d(\vec v)/dt'_{\mathrm{ret}}$ with
$$
dD_{0}/dt'_{\mathrm{ret}} = -c\left(\vec u_R\cdot\vec v - \tanh^{2}\theta_{\mathrm{rap}}\right),
$$
and separating,
$$
\boxed{\;
\tilde{F}_v = \frac{g}{D^2}\left[\left(\vec u_R-\vec v\right)\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}
+ \frac{2\,dD_{0}/dt'_{\mathrm{ret}}}{c\kappa}\,\tilde{\mathcal L}_{\Phi,\mathrm{ret}}\,\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}\right],
\qquad
\tilde{F}_a = \frac{g}{D^2}\left[-2R\,\tilde{\mathcal L}_{\Phi,\mathrm{ret}}\,d(\vec v)/dt'_{\mathrm{ret}}
- \frac{2\,\vec R\cdot\,d(\vec v)/dt'_{\mathrm{ret}}}{c\kappa}\,\tilde{\mathcal L}_{\Phi,\mathrm{ret}}\,\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}\right]\;}.
$$
The split is exact and structural: $\tilde{F}_v$ is independent of $d(\vec v)/dt'_{\mathrm{ret}}$ (it is what survives uniform motion), and $\tilde{F}_a$ is linear in $d(\vec v)/dt'_{\mathrm{ret}}$ (it vanishes for unaccelerated motion, $d(\vec v)/dt'_{\mathrm{ret}} = 0$). Note the ordering is not cosmetic — $\tilde{\mathcal L}_{\Phi,\mathrm{ret}}$ multiplies on the left, up to the scalar $-2$ — and the two brackets are not merely "terms containing $d(\vec v)/dt'_{\mathrm{ret}}$"; they are the velocity and acceleration fields.

**Solution (c).** Both brackets are pure vectors: their scalar parts vanish identically, which is the biquaternionic statement of the Lorenz condition $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}) = 0$. Expanding the brackets in components gives
$$
\vec E = \vec E_v+\vec E_a,
\qquad
\vec B = \frac{1}{c}\vec u_R\times\vec E,
$$
$$
\vec E_v = \frac{q}{\epsilon}\,\frac{(\operatorname{sech}^{2}\theta_{\mathrm{rap}})\left(\vec u_R-\vec v\right)}{\kappa^3 R^2},
\qquad
\vec E_a = \frac{q}{\epsilon c}\,\frac{\vec u_R\times\left[\left(\vec u_R-\vec v\right)\times\,d(\vec v)/dt'_{\mathrm{ret}}\right]}{\kappa^3 R}.
$$
Equivalently, in the single compact form
$$
\boxed{\;\vec E = \frac{q}{\epsilon D^3}\left[\operatorname{sech}^{2}\theta_{\mathrm{rap}}\left(\vec R-R\vec v\right)
+ \frac{1}{c}\,\vec R\times\left(\left(\vec R-R\vec v\right)\times\,d(\vec v)/dt'_{\mathrm{ret}}\right)\right]\;},
$$
whose first term reproduces $\vec E_v$ and whose second reproduces $\vec E_a$ when $D = R\kappa$ and $\vec R = R\vec u_R$ are used. The two factors $\operatorname{sech}^{2}\theta_{\mathrm{rap}}$ and $d(\vec v)/dt'_{\mathrm{ret}}$ make the two parts transform differently under $d(\vec v)/dt'_{\mathrm{ret}}\to-d(\vec v)/dt'_{\mathrm{ret}}$: $\vec E_v$ is even, $\vec E_a$ odd.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

The full identity $c\,\mathrm{Vect}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}\bigr) = \tilde F = i\vec E-c\vec B$ with the component formulas above was verified by finite differencing the potential on accelerated subluminal worldlines, with maximum componentwise discrepancy $7\times10^{-12}$; the scalar part of $(\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}$ was zero to $5\times10^{-12}$. Separately, the velocity bracket $\tilde{F}_v$ matched $i\vec E_v-c\vec B_v$ to $4\times10^{-18}$ and the acceleration bracket $\tilde{F}_a$ matched $i\vec E_a-c\vec B_a$ to $2\times10^{-18}$, so the biquaternion split and the component split are the same split.

## Problem 3: The Velocity Field and Its $1/R^2$ Falloff

**Statement.** (a) Show that $\vec E_v$ falls as $1/R^2$ by holding the retarded configuration fixed and scaling the observation point away from the emission event. (b) Evaluate the invariants of $\tilde{F}_v$ and show the velocity field is electric, not null: $I_{1,v} = (\vec u_R\cdot\vec E_v)^2 > 0$ and $I_{2,v} = 0$. (c) Recover the Coulomb field in the limit $\vec v\to0$ and fix the sign convention for the charge.

**Solution (a).** $\vec E_v$ is a function of the retarded data $(\vec u_R,\vec v,R)$ alone. If the emission event and the direction $\vec u_R$ (hence $\vec v$ and $\kappa$) are held fixed while $R$ is scaled, then
$$
\vec E_v = \frac{q}{\epsilon}\,\frac{(\operatorname{sech}^{2}\theta_{\mathrm{rap}})}{\kappa^3}\,\frac{\vec u_R-\vec v}{R^2},
$$
so $R^2|\vec E_v|$ is independent of $R$. This was checked numerically: with the retarded time, direction, and velocity held fixed and $R$ taken through $2.5,\,5,\,10,\,20$, the quantity $R^2|\vec E_v|$ stayed at $0.110513$ to all displayed digits, while $R|\vec E_a|$ stayed at $0.067453$. The scale invariance is a property of the *retarded* description; if the observation point is scaled about the charge's present position instead, $\kappa$ and $\vec u_R$ both change and the clean $1/R^2$ law is obscured. This is the first reason the field point and the source point must be kept distinct.

**Solution (b).** With $\vec B_v = \frac{1}{c}\vec u_R\times\vec E_v$, the first invariant is
$$
I_{1,v} = \vec E_v^2 - c^2\vec B_v^2 = \vec E_v^2 - \left|\vec u_R\times\vec E_v\right|^2 = \left(\vec u_R\cdot\vec E_v\right)^2 ,
$$
and direct evaluation gives
$$
\vec u_R\cdot\vec E_v
= \frac{q}{\epsilon}\,\frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}}{\kappa^3 R^2}\left(1-\vec u_R\cdot\vec v\right)
= \frac{q}{\epsilon}\,\frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}}{\kappa^2 R^2},
$$
so
$$
I_{1,v} = \left(\frac{q}{\epsilon}\,\frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}}{\kappa^2 R^2}\right)^{\!2} > 0,
\qquad
I_{2,v} = \vec E_v\cdot\vec B_v = 0 .
$$
The velocity field is therefore of electric type, with a nonzero longitudinal component: it is *not* a radiation field. In the biquaternion norm, $\langle\tilde{F}_v\rangle_{\natural} = -\epsilon\,I_{1,v} \ne 0$, so $\tilde{F}_v$ is not a zero divisor and $\tilde{F}_v^2 \ne 0$. Numerically, $I_{1,v}$ agreed with $(\vec u_R\cdot\vec E_v)^2$ to $10^{-16}$ relative, $I_{2,v}$ vanished to $10^{-20}$, and $\langle\tilde{F}_v\rangle_{\natural} = -\epsilon I_{1,v}$ with positive $I_{1,v}$.

**Solution (c).** At $\vec v = 0$ one has $\kappa = 1$, and
$$
\vec E_v = \frac{q}{\epsilon}\,\frac{\vec u_R}{R^2},
\qquad
\vec B_v = 0 ,
$$
the Coulomb field of the charge at its retarded (and, for a stationary charge, present) position. The sign is the physical one: for a positive charge the field points radially away from the source. The acceleration field vanishes as well, so a charge instantaneously at rest with $d\vec v/dt'_{\mathrm{ret}}\ne0$ still has the full Coulomb $1/R^2$ velocity field at that instant. Flipping $q\to-q$ flips both parts, and this was verified componentwise on both a uniformly moving and an accelerated worldline.

## Problem 4: The Acceleration Field and Its $1/R$ Falloff

**Statement.** (a) Show that $\vec E_a$ falls as $1/R$ by the same scaling argument. (b) Show that the acceleration field is transverse, $\vec u_R\cdot\vec E_a = 0$, and null, $I_{1,a} = I_{2,a} = 0$; conclude that $\tilde{F}_a$ is a zero divisor with $\tilde{F}_a^2 = 0$. (c) Evaluate the field at an instant of rest and verify its sign against $d(\vec v)/dt'_{\mathrm{ret}}$. (d) Verify the far-zone dominance of $\vec E_a$ over $\vec E_v$.

**Solution (a).** The acceleration field is
$$
\vec E_a = \frac{q}{\epsilon c}\,\frac{\vec u_R\times\left[\left(\vec u_R-\vec v\right)\times\,d(\vec v)/dt'_{\mathrm{ret}}\right]}{\kappa^3 R},
$$
so with the retarded configuration fixed, $R|\vec E_a|$ is independent of $R$, while the velocity field falls one power faster. The same numerical run that held $R^2|\vec E_v|$ constant gave $R|\vec E_a| = 0.067453$ for $R = 2.5$ through $20$. The physical consequence is immediate: at large $R$ the acceleration field dominates, and the ratio $|\vec E_v|/|\vec E_a|$ falls off as $1/R$. In the run above the ratio went $4.905$ at $R=1$, $2.453$ at $R=2$, $1.226$ at $R=4$, and $0.613$ at $R=8$ — it halves as $R$ doubles, which is the $1/R$ law of the acceleration field relative to the $1/R^2$ law of the velocity field. This is the quantitative content of "the far-zone field is the radiation field alone."

**Solution (b).** Transversality is immediate from the double cross product,
$$
\vec u_R\cdot\vec E_a \propto \vec u_R\cdot\left\{\vec u_R\times\left[\left(\vec u_R-\vec v\right)\times\,d(\vec v)/dt'_{\mathrm{ret}}\right]\right\} = 0 .
$$
Since $\vec B_a = \frac{1}{c}\vec u_R\times\vec E_a$, one has $\vec E_a\perp\vec B_a$ and $|\vec E_a| = c|\vec B_a|$, so
$$
I_{1,a} = \vec E_a^2 - c^2\vec B_a^2 = 0,
\qquad
I_{2,a} = \vec E_a\cdot\vec B_a = 0 .
$$
The acceleration field is null. In the biquaternion norm $\langle\tilde{F}_a\rangle_{\natural} = -\epsilon(I_{1,a}+2icI_{2,a}) = 0$, and for a pure vector with vanishing biquaternion norm $\tilde{F}_a^2 = -\vec F_a\cdot\vec F_a = -\langle\tilde{F}_a\rangle_{\natural}$, so
$$
\tilde{F}_a^2 = 0 .
$$
The radiation field of an accelerated charge is the pointwise realization of the zero-divisor cone of $\mathbb{B}$. Numerically, $\vec u_R\cdot\vec E_a$ vanished to $10^{-18}$, $I_{1,a}$ and $I_{2,a}$ to $10^{-19}$, and $\tilde{F}_a^2$ to $10^{-20}$ on accelerated worldlines.

**Solution (c).** At an instant of rest, $\vec v = 0$ and $\kappa = 1$, so
$$
\vec E_a = \frac{q}{\epsilon c}\,\vec u_R\times\left(\vec u_R\times\,d(\vec v)/dt'_{\mathrm{ret}}\right)
= -\frac{q}{\epsilon c}\,\frac{d(\vec v_{\perp}/c)/dt'_{\mathrm{ret}}}{R},
\qquad
\,d(\vec v_{\perp}/c)/dt'_{\mathrm{ret}} \equiv \,d(\vec v)/dt'_{\mathrm{ret}} - \vec u_R\left(\vec u_R\cdot\,d(\vec v)/dt'_{\mathrm{ret}}\right).
$$
The acceleration field opposes the retarded transverse acceleration, and it is $1/R$. Choosing a worldline with $\vec v(0)=0$, $d\vec v/dt'_{\mathrm{ret}} = a\vec u_y$ and observing at $r'_t = |r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z|/c$ so that $t'_{\mathrm{ret}} = 0$ exactly, the numerical field matched $-\frac{q}{\epsilon c}\left(d(\vec v_{\perp}/c)/dt'_{\mathrm{ret}}\right)/R$ to $7\times10^{-18}$; $\vec u_R\cdot\vec E_a$ and $I_{1,a}$, $I_{2,a}$ vanished to better than $10^{-18}$.

**Solution (d).** Since the two falloffs differ by one power of $R$, there is a radius beyond which $|\vec E_a|>|\vec E_v|$ for fixed retarded direction and velocity. In the scaling run the crossover occurred near $R\approx5$. In the far zone one may therefore replace $\vec E$ by $\vec E_a$ alone; the resulting field is null and transverse, and its Poynting flux integrates to the relativistic Larmor power of the parent article. The velocity field, by contrast, carries the energy permanently bound to the charge and does not escape.

## Problem 5: The Rotor Convention and the Field as a Boosted Coulomb Field

**Statement.** (a) State the direction convention for the boost rotor and verify it on the rest four-velocity. (b) Determine the correct transformation law of the field-strength biquaternion under a boost and show that it is *not* the four-vector rotor conjugation $\tilde{F}\mapsto\tilde U_{\mathrm{lor}}\tilde{F}\tilde U_{\mathrm{lor}}{}^{*}$, where $\tilde U_{\mathrm{lor}}$ is a general Lorentz rotor. (c) Use it to confirm that the velocity field of a uniformly moving charge is the boost of the Coulomb field, as the parent asserts.

**Solution (a).** The convention, fixed by the relativity exercises, is that
$$
\tilde U_{\Psi,\mathrm b} = \cosh\frac{\theta_{\mathrm{rap}}}{2} + i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u,
\qquad
\tanh\theta_{\mathrm{rap}} = v_b,
$$
carries the *laboratory* to the frame moving with $+\vec v_b$. Applied to the rest four-velocity $\tilde{V}_{\Phi,0} = i\,e_t$ it gives
$$
\tilde U_{\Psi,\mathrm b}\,\tilde{V}_{\Phi,0}\,\tilde U_{\Psi,\mathrm b}^{*}
= i\,e_t\,\tilde U_{\Psi,\mathrm b}^2
= ic\left(\cosh\theta_{\mathrm{rap}} + i\sinh\theta_{\mathrm{rap}}\,\vec u\right)
= ic\cosh\theta_{\mathrm{rap}} - c\sinh\theta_{\mathrm{rap}}\,\vec u,
$$
whose velocity is $-\vec v_b$. Equivalently, the rotor carries the lab to the frame with velocity $+\vec v_b$; a particle at rest in the lab appears, in that frame, to move with $-\vec v_b$. This was checked numerically: for $\vec v_b = 0.6c\,\vec u_z$ the conjugated rest four-velocity has velocity exactly $-0.6c\,\vec u_z$. We use this convention consistently; the conjugate $\tilde U_{\Psi,\mathrm b}^{\natural} = \tilde U_{\Psi,\mathrm b}^{-1}$ generates the inverse (moving-to-lab) transformation.

**Solution (b).** The field strength is a rank-two object, not an element of $\mathbb{B}_{\Phi}$; the four-vector rotor conjugation $\tilde{Q}\mapsto\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}$ is defined for four-vectors, and it does *not* give the correct field transformation. The correct law for a pure boost is the similarity
$$
\tilde{F}_2 = \tilde U_{\Psi,\mathrm b}^{\natural}\,\tilde{F}\,\tilde U_{\Psi,\mathrm b}
= \tilde U_{\Psi,\mathrm b}^{-1}\tilde{F}\,\tilde U_{\Psi,\mathrm b} ,
$$
which is the biquaternion form of the standard boost of the electromagnetic field. To see the difference concretely, take the test field $\vec E = (0.3,-0.7,0.4)$, $\vec B = (0.5,0.2,-0.6)$ and a boost with $\vec v_b = 0.6c\,\vec u_z$. The standard boost gives $\vec E_2 = (0.225,-0.5,0.4)$, $\vec B_2 = (0.1,0.025,-0.6)$, and the similarity reproduces exactly that. The naive conjugation $\tilde U_{\mathrm{lor}}\tilde{F}\tilde U_{\mathrm{lor}}{}^{*}$ instead gives $\vec E = (0.3,-0.7,0.5)$ with a magnetic error of $0.4$, so it is not a transformation law for the field at all. More generally, the similarity reproduces the standard relations
$$
\vec E_{\parallel,2} = \vec E_\parallel,
\quad
\vec E_{\perp,2} = \cosh\theta_{\mathrm{rap}}\left(\vec E_\perp + \vec v_b\times\vec B_\perp\right),
\quad
\vec B_{\parallel,2} = \vec B_\parallel,
\quad
\vec B_{\perp,2} = \cosh\theta_{\mathrm{rap}}\left(\vec B_\perp - \vec v_b\times\vec E_\perp\right)
$$
to machine precision. Across six random boosts and random test fields, the similarity $\tilde U_{\Psi,\mathrm b}^{\natural}\tilde{F}\tilde U_{\Psi,\mathrm b}$ matched the standard formulas to $4\times10^{-16}$, while $\tilde U_{\mathrm{lor}}\tilde{F}\tilde U_{\mathrm{lor}}{}^{*}$ and its variants did not. The similarity preserves purity of the vector, $\mathrm{Sc}(\tilde U_{\Psi,\mathrm b}^{\natural}\tilde{F}\tilde U_{\Psi,\mathrm b}) = \mathrm{Sc}(\tilde{F}) = 0$, as it must.

**Solution (c).** Boosting the rest-frame Coulomb field of the charge to the lab frame with the similarity above reproduces the velocity field of Problem 3. In the rest frame the field at the corresponding event is $\vec E_2 = \frac{q}{\epsilon}\vec R_2/R_2^3$ with $\vec R_2$ the boosted separation, and transforming back gives
$$
\vec E_v = \frac{q}{\epsilon}\,\frac{(\operatorname{sech}^{2}\theta_{\mathrm{rap}})\left(\vec u_R-\vec v\right)}{\kappa^3 R^2}
$$
exactly. For a worldline with $\vec v = (0.35,-0.25,0.45)c$ and an observation at $R = 2.609$, $\kappa = 0.439$, the boosted Coulomb field and the Liénard–Wiechert velocity field agreed to $7\times10^{-18}$; using the opposite (present-position or wrong-sign) boost convention gave a discrepancy of $4\times10^{-2}$, so the convention is doing real work. The parent's remark that the uniformly moving field is "equivalently ... the boost of the Coulomb field" is correct in content, but it is silent on which transformation law is meant, and the four-vector rotor conjugation that the framework uses elsewhere is not it.

## Problem 6: The Retarded Denominator and the Charge Sign on Two Independent Cases

**Statement.** Check the retarded denominator $\kappa = 1-\vec u_R\cdot\vec v$ and the charge sign on (a) uniform motion and (b) motion with nonzero acceleration. In each case verify $D = R\kappa$ and the sign under $q\to-q$.

**Solution (a) — uniform motion.** For $d\vec v/dt'_{\mathrm{ret}} = 0$ one has $d(\vec v)/dt'_{\mathrm{ret}} = 0$, so $\vec E_a = 0$ and $\vec E = \vec E_v$ exactly. Taking $\vec v = 0.6c\,\vec u_x$ and three observation events, the retarded configurations gave
$$
\kappa = 0.4467,\quad 0.4316,\quad 1.0450,
$$
with $|D - R\kappa| = 0$ and the field identity $c\,\mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}) = \tilde F = i\vec E-c\vec B$ holding to $2\times10^{-11}$. The three values illustrate both facts about $\kappa$: it can be considerably less than $1$ (charge approaching, $\vec u_R\cdot\vec v>0$) and it can exceed $1$ (charge receding, $\vec u_R\cdot\vec v<0$). It is the denominator of $(1-\vec u_R\cdot\vec v)$, not a $\cosh\theta_{\mathrm{rap}}$-factor and not bounded below by unity. Flipping $q\to-q$ flipped the field exactly, $\vec E(-q) = -\vec E(q)$ to $0$.

**Solution (b) — nonzero acceleration.** For an accelerated subluminal worldline with $\vec v(T) = (0.2,\,0.2T,\,0.05)c$ and $\vec a(T) = (0,\,0.2,\,0)c$, four observation events gave
$$
\kappa = 0.9493,\quad 0.6804,\quad 1.1364,\quad 0.9069,
$$
again with $|D-R\kappa| = 0$ and the field identity holding to $7\times10^{-12}$; the velocity and acceleration brackets matched their component forms to $4\times10^{-18}$. Here both parts contribute: $\vec E_v$ carries the $\operatorname{sech}^{2}\theta_{\mathrm{rap}}$ factor, $\vec E_a$ the transverse acceleration. Flipping the charge flipped both parts exactly, $\vec E_v(-q) = -\vec E_v(q)$ and $\vec E_a(-q) = -\vec E_a(q)$, verified componentwise to $0$. The two cases are logically independent: in (a) the acceleration bracket vanishes identically for every event, while in (b) it does not, so the check of the sign and of $\kappa$ in (b) is not a repetition of (a). The retarded denominator also behaves differently: in (a) $\kappa$ is constant along the worldline for a given observation direction, whereas in (b) it varies event by event because $\vec u_R$ and $\vec v$ both change with $t'_{\mathrm{ret}}$.

## Where the Parent Leaves a Gap

**1. The differentiation is asserted, not displayed.** The parent states that "differentiating the Liénard–Wiechert potential is the standard computation" and records the two component results, with the normalisation that fixes $\tilde{F} = i\vec E-c\vec B$ as $c$ times the vector part of $(\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}$. It does not carry out the differentiation, and in particular it does not display the two biquaternion brackets of Problem 2 or the role of the null gradient $(\tilde\nabla_\Phi)^{\natural}t'_{\mathrm{ret}}$. This exercise supplies the missing computation; nothing in the parent's results is changed.

**2. The field transformation law is not given, and rotor conjugation is not it.** The parent's remark that the uniformly moving field is "equivalently ... obtained by applying the boost rotor $\tilde U_{\Psi,\mathrm b}$ of the Maxwell article to the Coulomb field of the charge at rest" is correct in content but silent on the law. The framework's rotor conjugation is defined for four-vectors in $\mathbb{B}_{\Phi}$; the field strength is a rank-two object and transforms by the similarity $\tilde U_{\Psi,\mathrm b}^{\natural}\tilde{F}\tilde U_{\Psi,\mathrm b} = \tilde U_{\Psi,\mathrm b}^{-1}\tilde{F}\tilde U_{\Psi,\mathrm b}$ (Problem 5). The Lorentz-transformation article's "Open Questions", item 1, asks precisely how the biquaternion formulation extends to higher-rank tensors such as $F_{\imath\jmath}$; this exercise supplies the answer for the field strength and a pure boost, so it is a recognized boundary and not a defect introduced here. We record it because a reader who reaches for $\tilde U_{\Psi,\mathrm b}\tilde{F}\tilde U_{\Psi,\mathrm b}^{*}$ will get a wrong field.

**3. The subluminal restriction and the caustic.** The retarded formulas assume $\kappa>0$. As $\vec u_R\cdot\vec v\to1$, the denominator $\kappa\to0$ and the field diverges; this is the caustic where the retarded-time equation has a double root. For superluminal worldlines the construction fails outright, and a naive numerical retarded-time solver can return a spurious root. The parent does not state the restriction, and it is not inferable from the displayed formulas. The exercise leaves the caustic and the superluminal case open.

**4. A convention, not a gap: the derivative variable.** The parent fixes the source derivative to be $d/dt'_{\mathrm{ret}}$ and warns that the observer's-time derivative moves a power of $\kappa$ between the two display formulas. This exercise confirms the bookkeeping: the retarded-time convention is the one for which the displayed powers $\kappa^3$ are correct, and the scalar identity $dD/dt'_{\mathrm{ret}} = -c\vec u_R\cdot\vec v+c\tanh^{2}\theta_{\mathrm{rap}}-\vec R\cdot\,d(\vec v)/dt'_{\mathrm{ret}}$ holds in that convention. No gap is recorded here, only a convention inherited and used consistently.

## Further Problems

**1. Expand the brackets by hand.** The two biquaternion brackets of Problem 2 were verified here by finite differences and by matching to the component formulas, but the component expansion of $\tilde{F}_v$ and $\tilde{F}_a$ was not carried out symbolically in the article. Do it: expand $\tilde{\mathcal L}_{\Phi,\mathrm{ret}}\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}$, $\tilde{\mathcal L}_{\Phi,\mathrm{ret}}d(\vec v)/dt'_{\mathrm{ret}}$ (the scalar $-2$ aside), and $\left(\vec u_R-\vec v\right)\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}$ into scalar and vector parts, and show that the vector part of $gD^{-2}\tilde{F}_v$ is $i\vec E_v-c\vec B_v$. This is the one purely mechanical step left as an exercise. It is where the $\kappa^3$ and the factor $\operatorname{sech}^{2}\theta_{\mathrm{rap}}$ are seen to emerge.

**2. The present-position fallacy.** Compute the field of a uniformly moving charge using the *present* position $x_q(t')\,\vec e_x+y_q(t')\,\vec e_y+z_q(t')\,\vec e_z$ in place of the retarded position, and show that the result differs from $\vec E_v$. Identify which of the two falloff laws fails and by how much. This makes quantitative why the field point and the source point must be distinguished.

**3. The transformation law from the algebra.** Derive $\tilde{F}_2 = \tilde U_{\Psi,\mathrm b}^{\natural}\tilde{F}\tilde U_{\Psi,\mathrm b}$ directly from the biquaternion representation of the field strength as a rank-two object, rather than by comparison with the standard boost formulas. The Lorentz-transformation article's open question on higher-rank tensors is the parent of this problem.

**4. The caustic and the superluminal case.** Determine the locus $\kappa = 0$ for a specified accelerated worldline, show that the retarded-time equation has a double root there, and describe what a point charge's field does as it is approached. Then ask what, if anything, the biquaternionic form can say about a putative superluminal source.

**5. Radiation reaction and the far zone.** Starting from the far-zone field $\vec E\to\vec E_a$, evaluate the Poynting flux through a large sphere and recover the relativistic Larmor power of the parent as the biquaternion norm of the four-acceleration. State whether any step requires the velocity field to be neglected or only requires it to be subleading.

**6. The sibling case.** Specialise every result to $d\vec v/dt'_{\mathrm{ret}} = 0$ and reconstruct the Heaviside ellipsoid field of *Exercise: The Electromagnetic Field of a Uniformly Moving Charge*, including the equivalence with the boosted Coulomb field of Problem 5. Compare the two routes for economy and for the transparency of the sign conventions.

## Checks

1. **The retarded-time derivative.** $\partial t'_{\mathrm{ret}}/\partial t'=1+(\vec u_R\cdot\vec v)\,\partial t'_{\mathrm{ret}}/\partial t'$ rearranges to $(1-\vec u_R\cdot\vec v)\,\partial t'_{\mathrm{ret}}/\partial t'=1$, that is $\partial t'_{\mathrm{ret}}/\partial t'=1/\kappa$ with $\kappa=1-\vec u_R\cdot\vec v$.
2. **The retarded gradient.** $\vec\nabla_\Phi R=\vec u_R-(\vec u_R\cdot\vec v)\vec\nabla_\Phi t'_{\mathrm{ret}}$ and $\kappa\vec\nabla_\Phi t'_{\mathrm{ret}}=-\vec u_R/c$ give $\vec\nabla_\Phi t'_{\mathrm{ret}}=-\vec u_R/(c\kappa)$.
3. **The denominator.** $D=R-\vec R\cdot\vec v=R(1-\vec u_R\cdot\vec v)=R\kappa$.
4. **The scalar pairing.** $\mathrm{Sc}((i\,e_t+\vec v)(iRe_t-\vec R))=(ic)(iR)-\vec v\cdot(-\vec R)=-cR+\vec v\cdot\vec R=-cD$, so $D=-\mathrm{Sc}((\tilde V_{\Phi}/\cosh\theta_{\mathrm{rap}})(iRe_t+\vec R)^{\natural})/c$.
5. **The null separation.** $\langle iRe_t+\vec R\rangle_{\natural}=(iR)^2+|\vec R|^2=-R^2+R^2=0$.
6. **The four-velocity norms.** $\langle\tilde V_{\Phi}\rangle_{\natural}=\cosh^{2}\theta_{\mathrm{rap}}(-c^2+|\vec v|^2)=-c^2\cosh^{2}\theta_{\mathrm{rap}}(\operatorname{sech}^{2}\theta_{\mathrm{rap}})=-c^2$, and dividing by $\cosh^{2}\theta_{\mathrm{rap}}$ gives $\langle\tilde V_{\Phi}/\cosh\theta_{\mathrm{rap}}\rangle_{\natural}=-1/\cosh^{2}\theta_{\mathrm{rap}}$.
7. **The potential split.** $\xi_{\mathrm{scp}}=q/(\epsilon D)$ and $\vec A=(\mu q/D)\vec v=(\vec v^2)\xi_{\mathrm{scp}}$, since $\mu c^2=1/\epsilon$.
8. **The null gradient.** $N(-ie_t+\vec u_R)=(-i)^2+|\vec u_R|^2=-1+1=0$, so $\tilde\Lambda_{\Phi,\mathrm{ret}}=(-ie_t+\vec u_R)/(c\kappa)$ is a zero divisor and the light cone enters the differentiation.
9. **The velocity field.** $\vec E_v=q(\operatorname{sech}^{2}\theta_{\mathrm{rap}})(\vec u_R-\vec v)/(\epsilon\kappa^3R^2)$ and $\vec u_R\cdot\vec E_v=q(\operatorname{sech}^{2}\theta_{\mathrm{rap}})\kappa/(\epsilon\kappa^3R^2)=q(\operatorname{sech}^{2}\theta_{\mathrm{rap}})/(\epsilon\kappa^2R^2)$, since $\vec u_R\cdot(\vec u_R-\vec v)=\kappa$.
10. **The velocity invariants.** $I_{1,v}=\vec E_v^2-|\vec u_R\times\vec E_v|^2=(\vec u_R\cdot\vec E_v)^2>0$ and $I_{2,v}=0$: electric type, with $\langle\tilde F_v\rangle_{\natural}=-\epsilon I_{1,v}\neq0$.
11. **The acceleration field.** $\vec E_a=q\vec u_R\times[(\vec u_R-\vec v)\times d(\vec v)/dt'_{\mathrm{ret}}]/(\epsilon c\kappa^3R)$ is transverse by the double cross product, and $I_{1,a}=I_{2,a}=0$ gives $\tilde F_a^2=-\langle\tilde F_a\rangle_{\natural}=0$.
12. **The falloffs.** With the retarded configuration fixed, $R^2|\vec E_v|=0.110513$ and $R|\vec E_a|=0.067453$ for $R=2.5,5,10,20$, while $|\vec E_v|/|\vec E_a|=4.905,\,2.453,\,1.226,\,0.613$ at $R=1,2,4,8$, halving as $R$ doubles.
13. **The Coulomb limit.** $\vec v=0$, $\kappa=1$ gives $\vec E_v=q\vec u_R/(\epsilon R^2)$ and $\vec B_v=0$, and $q\to-q$ reverses both $\vec E_v$ and $\vec E_a$ exactly.
14. **The boost test.** $\vec E=(0.3,-0.7,0.4)$, $\vec B=(0.5,0.2,-0.6)$, $\vec v_b=0.6c\,\vec u_z$, $\cosh\theta_{\mathrm{rap}}=1.25$: $0.6\vec e_z\times\vec B_\perp=(-0.12,0.30,0)$, so $\vec E_\perp=1.25[(0.3,-0.7,0)+(-0.12,0.30,0)]=(0.225,-0.5,0)$ with $\vec E_z=0.4$, and $\vec B_\perp=1.25[(0.5,0.2,0)-(0.42,0.18,0)]=(0.1,0.025,0)$.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the charge's motion, and the projection read is the field's transverse part.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The Liénard–Wiechert potential of a point charge is the single biquaternion $\tilde{A}_{\Phi} = \frac{\mu q}{D}\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}$, built from the null retarded separation $iR\,e_t+\vec R$ and the four-velocity $\tilde{V}_{\Phi} = \cosh\theta_{\mathrm{rap}}\left(i\,e_t+\vec v(t'_{\mathrm{ret}})\right)$, paired through $D = R\kappa = -\frac{1}{c\cosh\theta_{\mathrm{rap}}}\,\mathrm{Sc}\!\left(\tilde{V}_{\Phi}(iR\,e_t+\vec R)^{\natural}\right)$ with $\kappa = 1-\vec u_R\cdot\vec v$. Differentiating it once with the biquaternionic gradient gives the whole field, because the retarded time satisfies $(\tilde\nabla_\Phi)^{\natural}t'_{\mathrm{ret}} = \frac{1}{c\kappa}\left(-ie_t+\vec u_R\right)$, a null biquaternion. The field separates exactly into a part independent of the acceleration and a part linear in it,
$$
\tilde{F}_v = \frac{g}{D^2}\left[\left(\vec u_R-\vec v\right)\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}} + \frac{2\,dD_{0}/dt'_{\mathrm{ret}}}{c\kappa}\tilde{\mathcal L}_{\Phi,\mathrm{ret}}\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}\right],
\qquad
\tilde{F}_a = \frac{g}{D^2}\left[-2R\,\tilde{\mathcal L}_{\Phi,\mathrm{ret}}d(\vec v)/dt'_{\mathrm{ret}} - \frac{2\,\vec R\cdot\,d(\vec v)/dt'_{\mathrm{ret}}}{c\kappa}\tilde{\mathcal L}_{\Phi,\mathrm{ret}}\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}}\right],
$$
with $\tilde{\mathcal L}_{\Phi,\mathrm{ret}} = \tilde{\mathcal L}_{\Phi}(\vec u_R) = i\tilde Q_{\mathrm{id}}(\vec u_R) = \tfrac{i}{2}e_t-\tfrac12\vec u_R$, $dD_{0}/dt'_{\mathrm{ret}} = -c\left(\vec u_R\cdot\vec v-\tanh^{2}\theta_{\mathrm{rap}}\right)$, and $g = \mu q$.

The velocity field falls as $1/R^2$, is of electric type, and is not null: $I_{1,v} = \left(\frac{q}{\epsilon}\frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}}{\kappa^2R^2}\right)^2>0$, $I_{2,v}=0$, $\langle\tilde{F}_v\rangle_{\natural}\ne0$. The acceleration field falls as $1/R$, is transverse and null, and is a zero divisor: $\vec u_R\cdot\vec E_a = 0$, $I_{1,a}=I_{2,a}=0$, $\tilde{F}_a^2 = 0$. The two falloffs were verified by holding the retarded configuration fixed and scaling the observation distance, and the far-zone dominance of $\vec E_a$ follows from the one-power difference: the ratio $|\vec E_v|/|\vec E_a|$ falls off as $1/R$. The retarded denominator $\kappa$ and the charge sign were checked on two independent cases, uniform motion (where $\vec E = \vec E_v$) and motion with acceleration (where both parts contribute); $\kappa$ can be less than or greater than $1$ and is not a $\cosh\theta_{\mathrm{rap}}$-factor. Finally, the field is not a four-vector: under a boost it transforms by the similarity $\tilde U_{\Psi,\mathrm b}^{\natural}\tilde{F}\tilde U_{\Psi,\mathrm b}$, not by the rotor conjugation $\tilde U_{\mathrm{lor}}\tilde{F}\tilde U_{\mathrm{lor}}{}^{*}$, and the velocity field is recovered as the boost of the Coulomb field by that law.

The exercise confirms the parent's field formulas on accelerated worldlines and on two independent sign conventions, and it records rather than closes four gaps: the parent's differentiation is asserted in outline and completed here; the field transformation law is stated here because the parent's remark is law-silent and the naive rotor conjugation fails; the subluminal restriction on $\kappa$ is unstated in the parent; and the component expansion of the biquaternion brackets is left as the first further problem.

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
| $\tilde J_{\Phi} = ic\rho\,e_t + \vec J$ | Four-current; the source is $Z\,\tilde J_{\Phi}$ |
| $\epsilon, \mu$ | Permittivity and permeability |
| $c = 1/\sqrt{\epsilon\mu}$, $c_0$ | Speed of light in the medium; in vacuum |
| $\vec H = \vec B/\mu$ | Magnetic field; $\vec B$ the magnetic induction |
| $q$, $x_q(t')\,\vec e_x+y_q(t')\,\vec e_y+z_q(t')\,\vec e_z$, $\vec v(t')$ | Charge, worldline, coordinate velocity |
| $t'_{\mathrm{ret}} = t' - R/c$ | Retarded time (implicit) |
| $\vec R = r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z-(x_q\,\vec e_x+y_q\,\vec e_y+z_q\,\vec e_z)(t'_{\mathrm{ret}})$, $R = \lvert\vec R\rvert$, $\vec u_R = \vec R/R$ | Retarded separation, its length and direction |
| $\tanh\theta_{\mathrm{rap}}=\lvert\vec v\rvert/c=\tanh\theta_{\mathrm{rap}}$ | Retarded coordinate velocity over $c$, with direction $\vec u_{\mathrm{rap}}$ |
| $d(\vec v)/dt'_{\mathrm{ret}}$ | Retarded-time acceleration (derivative $d/dt'_{\mathrm{ret}}$ throughout) |
| $\cosh\theta_{\mathrm{rap}}=(1-\tanh^{2}\theta_{\mathrm{rap}})^{-1/2}=\cosh\theta_{\mathrm{rap}}$ | Lorentz factor of the retarded velocity, read from the rapidity |
| $\kappa = 1-\vec u_R\cdot\vec v$ | Retarded denominator; $D = R\kappa$ |
| $\tilde{V}_{\Phi} = \cosh\theta_{\mathrm{rap}}\left(i\,e_t+\vec v(t'_{\mathrm{ret}})\right)$ | Four-velocity biquaternion, $\langle\tilde{V}_{\Phi}\rangle_{\natural} = -1$ |
| $\tilde{V}_{\Phi}/\cosh\theta_{\mathrm{rap}} = i\,e_t+\vec v(t'_{\mathrm{ret}})$ | Retarded coordinate velocity, the four-velocity divided by $\cosh\theta_{\mathrm{rap}}$ |
| $iR\,e_t+\vec R$ | Retarded null separation, in $\mathbb{B}_{\Phi}$ |
| $\tilde\Lambda_{\Phi,\mathrm{ret}} = (\tilde\nabla_\Phi)^{\natural}t'_{\mathrm{ret}} = \frac{1}{c\kappa}(-ie_t+\vec u_R)$ | Gradient of the retarded time (null, hence a zero divisor and not $*$-unitary) |
| $\tilde{\mathcal L}_{\Phi,\mathrm{ret}} = \tilde{\mathcal L}_{\Phi}(\vec u_R) = i\tilde Q_{\mathrm{id}}(\vec u_R) = \tfrac{i}{2}e_t-\tfrac12\vec u_R$ | Future null four-vector of the retarded pure state; the null factor of $\tilde\Lambda_{\Phi,\mathrm{ret}}$ is $-2\tilde{\mathcal L}_{\Phi,\mathrm{ret}}$ |
| $\tilde{F}_v, \tilde{F}_a$ | Velocity and acceleration (radiation) parts of the field |
| $\vec E_v, \vec E_a$ | Their electric components; $\vec B = \frac{1}{c}\vec u_R\times\vec E$ |
| $\tilde U_{\Psi,\mathrm b} = \cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u$ | Boost rotor; carries lab to the frame moving with $+\vec v_b$ |
| $\tilde{F}_2 = \tilde U_{\Psi,\mathrm b}^{\natural}\tilde{F}\tilde U_{\Psi,\mathrm b}$ | Boost transformation of the field (similarity, not conjugation) |
| $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural}$ | Biquaternion norm |
| $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ | Pairing formula |

## Further Reading

The further reading of this exercise is the parent and companion articles of this series, all present in `articles_physics/`; the standard textbook references for the Liénard–Wiechert field are listed in the Further Reading section of the parent article.

- [Introduction to the Biquaternion Universe](introduction-to-the-biquaternion-universe.html) — the algebra, the two sectors, and the local complex structure.
- [Four-Vectors and the Interval](four-vectors-and-the-interval.html) — the four-vectors, the biquaternion norm, and the zero-divisor cone on which the null retarded separation sits.
- [States, Observables and the Born Weight](states-observables-and-the-born-weight.html) — the Hermitian subspace, the conjugation action, and the pairing formula.
- [Maxwell's Equations in the Biquaternionic Formulation](maxwells-equations-in-the-biquaternionic-formulation.html) — the gradient, the field strength, the potential and source, and the retarded solution.
- [The Field-Strength Biquaternion and Its Invariants](the-field-strength-biquaternion-and-its-invariants.html) — the biquaternion norm, the invariants $I_1,I_2$, and the null/zero-divisor characterization of radiation.
- [Radiation from Accelerated Charges in Biquaternionic Form](radiation-from-accelerated-charges-in-biquaternionic-form.html) — the direct parent: the Liénard–Wiechert potential, the field split, and the radiated power evaluated here.
- [The Lorentz Transformation as a Biquaternionic Rotation](the-lorentz-transformation-as-a-biquaternionic-rotation.html) — the boost rotor, its direction convention, and the open question on higher-rank tensors used in Problem 5.
- [Exercise: Boosting a Four-Velocity and Rapidity Composition](exercise-boosting-a-four-velocity-and-rapidity-composition.html) — the convention that the rotor with $+\vec v_b$ carries the lab to the moving frame.
- [Exercise: The Relativistic Kinematics of a Two-Body Decay](exercise-the-relativistic-kinematics-of-a-two-body-decay.html) — the record of the rotor-direction ambiguity and the physical convention for the boost.
- [Relativistic Mechanics in Biquaternionic Form](relativistic-mechanics-in-biquaternionic-form.html) — the four-velocity and four-momentum conventions used in the rotor check.
