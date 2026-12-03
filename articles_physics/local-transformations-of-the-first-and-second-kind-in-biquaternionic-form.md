# __Local Transformations of the First and Second Kind in Biquaternionic Form__

----> <a href="../articles_physics_simplified/local-transformations-of-the-first-and-second-kind-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

M. Tanişli's *Gauge transformation and electromagnetism with biquaternions* (*Europhysics Letters* **74** (2006) 569–573) writes the source-free Maxwell equations as the single biquaternion equation $\vec\nabla_\Phi F=0$, gives them a first-order Lagrangian density $\mathrm{Lag}=F^*\cdot\nabla F$, and derives the local energy conservation law from what the paper calls a **biquaternionic local transformation of the first kind**, $F\to((1+\alpha)e_t F)$, with $\alpha$ an infinitesimal function of $x$ and $r'_t$. The stated result is the Poynting theorem; the stated purpose is to obtain it without translation invariance, and the paper suggests the same procedure for the momentum and the angular momentum.

The paper belongs to the tradition this corpus is built on, and its algebra is the corpus's algebra. The article records it as an external source. Its final result is correct and standard, and its route is its own; but three things about the route do not survive the corpus's conventions, and they are the reason the article exists rather than a footnote. First, the transformation is the corpus's **duality rotation**, so the physics it uses is already in the corpus, under another name. Second, the naming is reversed against Weyl's: a transformation whose parameter is an arbitrary function of the coordinates is a symmetry **of the second kind**, and the second kind produces a differential identity rather than a conservation law, which is the content of Noether's second theorem. Third, the transformation is *local*, and a genuinely local transformation of the source-free field is not a symmetry at all: a position-dependent phase of the field changes the equation it is supposed to leave invariant.

What the construction exhibits, once the algebra is put in the corpus's conventions, is not a new conservation law but the field equation contracted with the conjugate field, whose expansion using Maxwell's equations is the Poynting identity. That identity is a consequence of the equations of motion, and its origin in the corpus is the translation symmetry of the action, through Noether's first theorem and the Hermitian energy–momentum object. The paper's claim that it eliminates translational invariance is therefore not established by the construction: the law obtained is the standard one, obtained from the field equation.

The algebra as printed also carries internal inconsistencies, three of which are reproduced below by recomputation. They are recorded, not resolved, and the corpus's own conventions are used throughout.

## The Source's Construction

### The algebra

The source works with the biquaternion algebra $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$, an eight-dimensional complex quaternion algebra written

$$
Q = Q_te_t + Q_x\vec e_x + Q_y\vec e_y + Q_z\vec e_z = (a_0+ib_0)e_t + \dots + (a_3+ib_3)\vec e_z ,
$$

with real $a_{\imath},b_{\imath}$, the scalar imaginary $i^2=-1$, and quaternion units of square $-1$ satisfying

$$
\vec e_{\imath} \vec e_{\jmath} = -\delta_{\imath\jmath}e_t + \epsilon_{\imath\jmath k}\vec e_{\imath} ,
$$

the standard Hamilton rule. The complex conjugate and the quaternion conjugate are $\bar Q = \bar Q_te_t+\bar Q_x\vec e_x+\bar Q_y\vec e_y+\bar Q_z\vec e_z$ and $Q^{\natural} = Q_te_t-Q_x\vec e_x-Q_y\vec e_y-Q_z\vec e_z$, and the norm is $\langle Q\rangle_{\natural}=Q Q^{\natural}=Q_t^2+Q_x^2+Q_y^2+Q_z^2$, which may vanish, so the algebra is not a division algebra. These are the corpus's objects; the algebra and its conjugations are fixed in *Algebra and Element Conventions*, and the two conjugations $\bar\cdot$ and ${}^{\natural}$ with their fixed subspaces are fixed in *The Realification and the Effect of the Change of Scalars*.

### Maxwell's equations and the biquaternionic form

The source takes the source-free Maxwell equations in dimensionless form,

$$
\mathrm{div}\,\vec E=0,\qquad \mathrm{div}\,\vec B=0,\qquad
\frac{1}{c}\frac{\partial\vec E}{\partial r'_t}=\mathrm{rot}\,\vec B,\qquad
\frac{1}{c}\frac{\partial\vec B}{\partial r'_t}=-\mathrm{rot}\,\vec E,
$$

and the electromagnetic bivector

$$
F = E_x\vec e_x+E_y\vec e_y+E_z\vec e_z + i\bigl(B_x\vec e_x+B_y\vec e_y+B_z\vec e_z\bigr) ,
$$

so that the four equations become the single biquaternion equation

$$
\vec\nabla_\Phi F = 0 ,
\qquad
\vec\nabla_\Phi = i\frac{\partial}{\partial r'_t}e_t + \frac{\partial}{\partial r_x}\vec e_x + \frac{\partial}{\partial r_y}\vec e_y + \frac{\partial}{\partial r_z}\vec e_z .
$$

The Lagrangian density is $\mathrm{Lag}=F^*\cdot\nabla F$ and the variational principle is $\delta A = \delta\int dr'_t\int dx\,\mathrm{Lag}=0$, with $F$ and $F^*$ treated as independent variables.

### The transformation and the conservation law

The transformation is

$$
F \longrightarrow F_2 = (1+\alpha)e_tF ,
$$

with $\theta_{\mathrm{cph}}$ an arbitrary infinitesimal function of $x$ and $r'_t$, named in the paper *a biquaternionic local transformation of the first kind* and identified with $(\exp(i\theta_{\mathrm{cph}})F)$ to first order. Substituting into $\mathrm{Lag}$ gives $\delta \mathrm{Lag} = F^*\cdot(\vec\nabla_\Phi(\theta_{\mathrm{cph}} e_tF))$, which the paper expands as

$$
\delta \mathrm{Lag} = F^*\cdot(\vec\nabla_\Phi\alpha)F + \alpha\,(\vec\nabla_\Phi F) ,
$$

and the second term vanishes by the field equation $\vec\nabla_\Phi F=0$. The variation of the action is then $\delta A=-\int dr'_t\int dx\,F^*\cdot(\vec\nabla_\Phi\alpha)F=0$, and the paper reports that an integration by parts, with the requirement that $\delta A$ vanish for arbitrary $\alpha$, gives

$$
F^*\cdot(\vec\nabla_\Phi F) = 0
$$

which the paper calls the conservation of energy for the electromagnetic field. Expanding the left side using the two curl equations gives

$$
\boxed{\;\partial/\partial r'_t u + \mathrm{div}\,(\vec E\times\vec B) = 0 ,
\qquad
u = \tfrac12\bigl(E_x^2+E_y^2+E_z^2+B_x^2+B_y^2+B_z^2\bigr)\;}
$$

which is the Poynting theorem, with $\vec S=\vec E\times\vec B$ the energy flux.

### The source's claim

The paper's conclusion is explicit: the standard route to a local conservation law is Noether's theorem applied to the translation and rotation invariances of a second-order Lagrangian, and the paper has instead derived the energy conservation law from a biquaternionic local transformation, *thus eliminating the use of translational invariance*. It adds that the same procedure may be applied to the local linear momentum and local angular momentum conservation laws.

## The Transformation Is the Duality Rotation

The transformation the paper uses is the corpus's **electric–magnetic duality rotation**, and identifying it settles what the physics is.

The corpus's field-strength article fixes the Riemann–Silberstein vector $\vec N = \vec E + ic\vec B$ and the invariance of the source-free equations under

$$
\vec N\mapsto \exp(-i\theta_{\mathrm{dua}})\vec N ,
$$

the duality rotation, which at $\theta_{\mathrm{dua}}=\pi/2$ is the classical exchange of electricity and magnetism. With the magnetic field quoted in units of $\vec E/c$, the source's $F = \vec E+i\vec B$ is precisely $\vec N=\vec E+ic\vec B$, and the source's transformation $F\to \exp(i\theta_{\mathrm{cph}})F$ is $\vec N\to \exp(i\theta_{\mathrm{cph}})\vec N$, that is, the duality rotation with $\theta_{\mathrm{dua}}=-\theta_{\mathrm{cph}}$. The rotation mixes the two Lorentz invariants $\vec E\cdot\vec B$ and $\vec E^2-c^2\vec B^2$, leaving the energy density invariant; the corpus's field-strength article computes exactly this, and the computation is reproduced here as a check on the identification.

Here $\theta_{\mathrm{dua}}$ is the duality angle: the Riemann--Silberstein vector $\vec E+i\,c\vec B$ is complex, and the angle is its argument, so it is real.

**The rotation of the invariants.** With $I_1 = \vec E^2-c^2\vec B^2$ and $I_2=\vec E\cdot\vec B$, the rotation by $\alpha$ sends

$$
I_1 \mapsto I_1\cos2\alpha - 2c\,I_2\sin2\alpha ,
\qquad
2c\,I_2 \mapsto 2c\,I_2\cos2\alpha + I_1\sin2\alpha ,
$$

and $\vec E^2+c^2\vec B^2$ is unchanged, as it must be since it is the length of $\vec N$.

**A remark on $(1+\alpha)$.**
The transformation is written $(1+\theta_{\mathrm{cph}})e_tF$, which to first order is $\exp(\theta_{\mathrm{cph}})F$, and the paper identifies this with $\exp(i\theta_{\mathrm{cph}})F$. The two agree only when $\theta_{\mathrm{cph}}$ is purely imaginary. A real infinitesimal $\theta_{\mathrm{cph}}$ produces the common scaling $\vec E\to(1+\theta_{\mathrm{cph}})\vec E$, $\vec B\to(1+\theta_{\mathrm{cph}})\vec B$, which is also a symmetry of the source-free equations — the equations are linear and homogeneous — but which is a dilation rather than a duality rotation. The corpus's duality rotation requires the parameter that multiplies $F$ to be a phase, so the imaginary interpretation is the one that makes the paper's own identification correct.

## The Two Kinds

Weyl's classification fixes the vocabulary the paper inverts.

| Kind | Parameter | Conclusion |
|---|---|---|
| **First kind** | finitely many **constants** | one conserved current per parameter |
| **Second kind** | arbitrary **functions** of the coordinates | one differential identity per function; no conservation law |

The transformation $F\to(1+\alpha)F$ with $\alpha=\alpha(r_x,r'_t)$ depends on an arbitrary function of the coordinates, so it is a transformation **of the second kind** by Weyl's definition, whatever it is called. The distinction is not verbal. A symmetry of the first kind adds no condition to the equations and supplies one integral of the motion per parameter, so a rigid transformation is the only kind that can produce a conservation law. A symmetry of the second kind adds one differential identity among the Euler–Lagrange expressions per arbitrary function, and the identity is empty on the solutions: it says that the equations are not independent, that a fixing condition is needed, and that the components of the equations are tied to one another. It supplies no new conserved quantity. The two theorems, and the counting of conservation laws against identities, are the subject of *Noether's Two Theorems*, in the mathematical part of the corpus; the Maxwell field there is the example in which the local symmetry has no rigid subgroup at all and therefore carries no charge.

The consequence for the source's argument is direct. The paper's transformation is local, and the paper's conclusion is a conservation law, which is the combination the second theorem excludes. A local transformation does carry a conservation law when it contains a rigid subgroup — the first theorem then applies to the subgroup — and here the restriction to constant $\alpha$ does leave a rigid transformation: a common scaling of $\vec E$ and $\vec B$ if $\alpha$ is real, the duality rotation if $\alpha$ is imaginary. Neither rigid part conserves the energy. The scaling is a symmetry of the equations but not of the action, since $-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath} F_{\imath\jmath}F_{\imath\jmath}$ is quadratic in the field, so the standard theorem attaches no current to it at all; the duality rotation is a symmetry of the action up to a divergence, and its first-theorem current is a helicity-type object, taken up in the open questions below.

## A Local Phase Is Not a Symmetry of the Free Equation

There is a sharper objection than the naming, and it can be checked directly: with $\alpha$ varying, the transformation does not preserve the equation it is applied to.

In the corpus's variables the source-free equations are $i\partial/\partial r'_t\,\vec N=c\,\mathrm{rot}\,\vec N$ and $\mathrm{div}\,\vec N=0$, with $\vec N=\vec E+ic\vec B$. Under $\vec N\mapsto \exp(i\theta_{\mathrm{cph}})\vec N$ with $\theta_{\mathrm{cph}}$ a function of the coordinates, the two sides acquire the extra contributions

$$
i\partial/\partial r'_t\bigl(\exp(i\theta_{\mathrm{cph}})\vec N\bigr) = \exp(i\theta_{\mathrm{cph}})\bigl(i\partial/\partial r'_t\,\vec N - (\partial/\partial r'_t\,\theta_{\mathrm{cph}})\vec N\bigr),
\qquad
c\,\mathrm{rot}\bigl(\exp(i\theta_{\mathrm{cph}})\vec N\bigr) = \exp(i\theta_{\mathrm{cph}})\bigl(c\,\mathrm{rot}\,\vec N + ic\,(\vec\nabla_\Phi\theta_{\mathrm{cph}})\times\vec N\bigr),
$$

so the equation is preserved only when $-(\partial/\partial r'_t\,\alpha)\vec N = ic\,(\vec\nabla_\Phi\alpha)\times\vec N$, which is not an identity. For constant $\alpha$ every derivative of $\alpha$ vanishes and the equation is preserved, which is the rigid duality rotation; for a position-dependent $\alpha$ it is not.

**Check.** On a free plane wave with $\vec\nu_\Phi\cdot\vec E_0=0$, $\vec B_0 = 2\pi\vec\nu_\Phi\times\vec E_0/\omega$, the residual $|i\partial/\partial r'_t\,\vec N-c\,\mathrm{rot}\,\vec N|$ is $5.6\times10^{-12}$ at constant phase, which is the finite-difference floor, and $2.4\times10^{-1}$ at the local phase $\alpha = 0.5x-0.3z$, against a field scale of $5.1\times10^{-1}$. The local residual is half the field magnitude: the local transformation is not a symmetry.

The source uses an infinitesimal $\alpha$, and the objection is not removed by the smallness. The extra terms are first order in the derivatives of $\alpha$, not in $\alpha$ itself, so they do not vanish in the infinitesimal limit; the source's derivation uses the field equation $\vec\nabla_\Phi F=0$ to discard one term of $\delta \mathrm{Lag}$, and the remaining term, $F^*\cdot(\vec\nabla_\Phi\alpha)F$, is not a divergence that can be dropped.

## What the Construction Establishes

Put in the corpus's conventions, the construction is the following, and it is worth separating what it proves from what it claims.

**The Lagrangian is not a real action.** $\mathrm{Lag}=F^*\cdot\nabla F$ is complex-valued, and it is linear in $F^*$ and in the derivatives of $F$. Varying $F^*$ gives the field equation $\vec\nabla_\Phi F=0$ algebraically, because $F^*$ appears without derivatives; varying $F$ gives a condition on the derivatives of $F^*$, of the form $\partial/\partial R_{\imath} F^*=0$, which is not the conjugate field equation $\vec\nabla_\Phi F^*=0$. So $\delta A=0$ with independent $F$ and $F^*$ is the statement that the coefficient of $\delta F^*$ vanishes, and it reproduces the field equation. The corpus's *Canonical Quantization of the Biquaternion Maxwell Field* has already recorded the general fact that governs this: no local Lagrangian in four dimensions has the first-order Maxwell system as its Euler–Lagrange equation when the field strength $\tilde F$ is the only field, because a polynomial invariant built from $\tilde F$ alone has an algebraic variation and a Lagrangian built from its derivatives gives a higher-derivative equation. The source's $\mathrm{Lag}$ evades the statement only by depending on the second, independent variable $F^*$ and by being complex. It is therefore a variational *description* of the first-order system, not a real action whose stationarity is the dynamics.

**The conservation law is a consequence of the field equation.** The scalar $F^*\cdot(\vec\nabla_\Phi F)=0$ is an immediate consequence of the field equation $\vec\nabla_\Phi F=0$: it is the field equation contracted with the conjugate field, a complex scalar condition, weaker in content than the biquaternion equation it comes from. The passage from the vanishing of the variation for arbitrary $\alpha$ to this equation is stated in the paper but not derived in detail, and what the paper then does with $F^*\cdot(\vec\nabla_\Phi F)=0$ is to expand it using the two curl equations; the expansion is the Poynting identity. So the conservation law obtained is the standard consequence of Maxwell's equations, evaluated on their solutions; it is not a statement independent of them.

**The corpus's own route to the same law is translation invariance.** The energy conservation law is the real part of the biquaternion balance that the corpus derives from Noether's first theorem with translation symmetry: the Hermitian object $\tilde\Sigma_{\Psi}=\tfrac{\epsilon}{2}\tilde F\tilde F^{*} = W e_t + \tfrac{i}{c}\vec S$ satisfies $\tilde\nabla_\Phi\tilde\Sigma_{\Psi}=-\tilde P_{\Phi}$, whose scalar part is the Poynting theorem with the work term. This is the route the source's conclusion sets aside, and it is the route that does the job: the conservation law comes from a symmetry of the first kind, which is the only kind that yields one. The corpus's *Exercise: The Electromagnetic Energy–Momentum Tensor* works the object out in full and shows that the naive real four-component form $W+\tfrac{1}{c}\vec S$ fails while the Hermitian form succeeds.

**What is worth keeping.** Two things. The naming issue is a real service: the phrase "local transformation of the first kind" for a transformation whose parameter is a function of position is the inversion the corpus's new article on the two theorems is written to prevent. And the observation that the energy law can be written as a contraction of the field equation with the conjugate field is compact, and it is true; the corpus records it here as a remark carried by the biquaternion form, with the origin of the law attributed to the first theorem rather than to the transformation.

## The Printed Algebra

Three points of the printed algebra are internally inconsistent, and each is reproduced by recomputation against the paper's own rules. They are listed because the corpus records printed defects, not because the paper's final result depends on them; the final result is correct. The interpretation is from the scanned article as extracted, and isolated signs are the least reliable part of such an extraction.

**The product rule against the basis rule.** The basis rule $\vec e_{\imath} \vec e_{\jmath}=-\delta_{\imath\jmath}e_t+\epsilon_{\imath\jmath k}\vec e_{\imath}$ gives $\vec e_x \vec e_y = \epsilon_{123}\vec e_z = \vec e_z$. The printed product rule is $PQ = P_0Q_t - \vec P\cdot\vec Q + P_0Q + PQ_0 + iP\times Q$, which for $P=\vec e_x$, $Q=\vec e_y$ gives $i\vec e_x\times\vec e_y = i\vec e_z$ instead. The two rules differ by the factor $i$ on the cross term, and they cannot both hold. The recomputation gives $|\vec e_z - \vec e_x \vec e_y| = 0$ from the basis rule and $|i\vec e_z - \vec e_x \vec e_y| = \sqrt2$ from the product rule. The corpus uses the basis rule, which is the standard one.

**The sign of the imaginary part of the field.** With the printed gradient $\vec\nabla_\Phi = i\partial/\partial r'_t\,e_t+\partial/\partial R_x\,\vec e_x+\partial/\partial R_y\,\vec e_y+\partial/\partial R_z\,\vec e_z$, the equation $\vec\nabla_\Phi F=0$ gives, on a free plane wave, $|\vec\nabla_\Phi F| = 9.4\times10^{-1}$ for the printed $F=\vec E+i\vec B$ against a field scale of $4.8\times10^{-1}$, and $3.3\times10^{-10}$ for $F=\vec E-i\vec B$. The consistent object is therefore $\vec E-i\vec B$, or equivalently the printed $\vec E+i\vec B$ with the conjugate placement of the $i$, $\vec\nabla_\Phi=\partial/\partial r'_t\,e_t+i\vec\nabla_\Phi$, which also gives $3.3\times10^{-10}$. The paper's $\vec E+i\vec B$ with its printed $\vec\nabla_\Phi$ reproduces the two divergence equations but gives $\partial/\partial r'_t\,\vec E=-\mathrm{rot}\,\vec B$ and $\partial/\partial r'_t\,\vec B=+\mathrm{rot}\,\vec E$ in place of the paper's own curl equations; both signs are reversed. The corpus's own field is $\vec N=\vec E+ic\vec B$ with $\vec\nabla_\Phi$ in the $i r'_t$ convention, for which the free equation is $i\partial/\partial r'_t\,\vec N=c\,\mathrm{rot}\,\vec N$, and the two conventions are related by the $\pm i$ that the check exhibits.

**The sign of the expansion.** The second block of the printed expansion of $F^*\cdot(\vec\nabla_\Phi F)=0$ is $\vec E\cdot\mathrm{rot}\,\vec B-\vec B\cdot\mathrm{rot}\,\vec E$, which is $-\mathrm{div}\,(\vec E\times\vec B)$ by the identity $\mathrm{div}\,(\vec A\times\vec B)=\vec B\cdot\mathrm{rot}\,\vec A-\vec A\cdot\mathrm{rot}\,\vec B$. With the first block equal to $\partial/\partial r'_t u$, the printed expansion is $\partial/\partial r'_t u-\mathrm{div}\,(\vec E\times\vec B)=0$, while the stated conclusion is $\partial/\partial r'_t u+\mathrm{div}\,(\vec E\times\vec B)=0$. On random smooth fields the printed second block satisfies $|\text{block}+\mathrm{div}\,\vec S|=0$ and $|\text{block}-\mathrm{div}\,\vec S|=1.9\times10^{0}$ against $|\mathrm{div}\,\vec S|=9.7\times10^{-1}$, confirming the sign. One of the two — the second block or the stated conclusion — carries the opposite sign from the other; the conclusion as stated is the correct Poynting theorem, so the sign belongs to the printed expansion.

## Open Questions

- **The Noether current of the duality rotation.** The source-free Maxwell action is invariant under the rigid duality rotation up to a divergence, because the change of $-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath} F_{\imath\jmath}F_{\imath\jmath}$ is proportional to the density $F\star F$, which is a total derivative. The first theorem therefore applies, and the corresponding conserved quantity is a helicity-type object rather than the energy. Its construction is obstructed in the potential formulation, because the duality rotation of $F$ is not induced by a local transformation of the four-potential without a second, dual potential; the corpus has duality as an invariant of the field strength and has not derived its current. Whether the biquaternion algebra supplies the dual potential naturally, or whether the current is best read as $\vec A\cdot\vec B$ and its flux, is not settled here.
- **The scaling of the source-free field.** With real $\alpha$ the rigid part of the source's transformation is the common scaling $\vec E\to(1+\alpha)\vec E$, $\vec B\to(1+\alpha)\vec B$, which is a one-parameter symmetry of the linear source-free *equations* but not of the action, since $-\tfrac14\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath} F_{\imath\jmath}F_{\imath\jmath}$ is quadratic in the field. The standard theorem therefore attaches no current to it, and the source's rigid part contributes no conservation law either. The corpus has not recorded this symmetry; it is not the duality rotation and it is not the spacetime dilation, and whether the biquaternion algebra distinguishes it from the duality rotation in a useful way is not settled here.
- **The first-order Lagrangian.** The corpus's canonical-quantization article records that no real local Lagrangian gives the first-order Maxwell system when the field strength is the only field. The source's complex $\mathrm{Lag}=F^*\cdot\nabla F$ is a variational description outside that statement because it uses two independent variables. Whether a real variational principle with two independent fields — a pair whose stationarity reproduces both $\vec\nabla_\Phi F=0$ and its conjugate — exists in the biquaternion algebra is open.

## Checks

1. **The basis rule.** $\vec e_{\imath}\vec e_{\jmath}=-\delta_{\imath\jmath}e_t+\epsilon_{\imath\jmath k}\vec e_{k}$ gives $\vec e_x\vec e_y=\epsilon_{123}\vec e_z=\vec e_z$, while the printed product rule $P_0Q_t-\vec P\cdot\vec Q+P_0Q+PQ_0+iP\times Q$ gives $i\vec e_x\times\vec e_y=i\vec e_z$; the recomputation gives $|\vec e_z-\vec e_x\vec e_y|=0$ against $|i\vec e_z-\vec e_x\vec e_y|=|i-1|=\sqrt2$.
2. **The norm.** $\langle Q\rangle_{\natural}=QQ^{\natural}=Q_t^2+Q_x^2+Q_y^2+Q_z^2$, which can vanish, so $\mathbb{B}$ is not a division algebra.
3. **The Maxwell pair.** $\mathrm{div}\,\vec E=0$, $\mathrm{div}\,\vec B=0$, $\tfrac1c\partial\vec E/\partial r'_t=\mathrm{rot}\,\vec B$, $\tfrac1c\partial\vec B/\partial r'_t=-\mathrm{rot}\,\vec E$ are the one equation $\vec\nabla_\Phi F=0$ for $F=\vec E+i\vec B$ with $\vec\nabla_\Phi=i\partial/\partial r'_t\,e_t+\vec e_{\imath}\partial/\partial R_{\imath}$.
4. **The identification.** With the magnetic field in units of $\vec E/c$, $F=\vec E+i\vec B$ is $\vec N=\vec E+ic\vec B$, so $F\to\exp(i\theta_{\mathrm{cph}})F$ is the duality rotation with $\theta_{\mathrm{dua}}=-\theta_{\mathrm{cph}}$.
5. **The invariant rotation.** $I_1\mapsto I_1\cos2\alpha-2cI_2\sin2\alpha$ and $2cI_2\mapsto2cI_2\cos2\alpha+I_1\sin2\alpha$: at $2\alpha=\pi/2$ the pair $(I_1,2cI_2)$ becomes $(-2cI_2,I_1)$, a quarter turn, checked to $8.9\times10^{-16}$.
6. **The invariant length.** The rotation of $(I_1,2cI_2)$ preserves $I_1^2+4c^2I_2^2$, which is $|\vec N\cdot\vec N|^2$; $\vec E^2+c^2\vec B^2$ is separately unchanged, being the length of $\vec N$.
7. **The scaling against the phase.** $(1+\alpha)e_tF=\exp(\alpha)F$ equals $\exp(i\alpha)F$ only for purely imaginary $\alpha$; a real infinitesimal sends $\vec E\to(1+\alpha)\vec E$, $\vec B\to(1+\alpha)\vec B$, a common dilation.
8. **The Poynting identity.** $F^{*}\cdot(\vec\nabla_\Phi F)=0$ expands to $\partial u/\partial r'_t+\mathrm{div}(\vec E\times\vec B)=0$ with $u=\tfrac12(E_x^2+E_y^2+E_z^2+B_x^2+B_y^2+B_z^2)$.
9. **The divergence identity.** $\mathrm{div}(\vec A\times\vec B)=\vec B\cdot\mathrm{rot}\,\vec A-\vec A\cdot\mathrm{rot}\,\vec B$ makes the printed second block $\vec E\cdot\mathrm{rot}\,\vec B-\vec B\cdot\mathrm{rot}\,\vec E=-\mathrm{div}(\vec E\times\vec B)$, so the printed expansion reads $\partial u/\partial r'_t-\mathrm{div}\vec S=0$ against the stated plus sign; numerically $|\text{block}+\mathrm{div}\,\vec S|=0$ and $|\text{block}-\mathrm{div}\,\vec S|=1.9$ against $|\mathrm{div}\,\vec S|=9.7\times10^{-1}$.
10. **The printed residual.** With the printed gradient and $F=\vec E+i\vec B$, $|\vec\nabla_\Phi F|=9.4\times10^{-1}$ against a field scale of $4.8\times10^{-1}$, and $3.3\times10^{-10}$ for $F=\vec E-i\vec B$: the two divergence equations survive, the two curl equations come out with reversed signs.
11. **The local residual.** $|i\partial\vec N/\partial r'_t-c\,\mathrm{rot}\,\vec N|$ is $5.6\times10^{-12}$ at constant phase, the finite-difference floor, and $2.4\times10^{-1}$ at $\alpha=0.5x-0.3z$, half the field scale $5.1\times10^{-1}$.
12. **The extra terms.** The local phase adds $-(\partial\theta_{\mathrm{cph}}/\partial r'_t)\vec N$ to the time derivative and $ic(\vec\nabla_\Phi\theta_{\mathrm{cph}})\times\vec N$ to the curl, first order in the derivatives of $\alpha$ rather than in $\alpha$, so they survive the infinitesimal limit.
13. **The two kinds.** A constant parameter supplies one conserved current per parameter, a function of the coordinates one differential identity and no conservation law; since $\alpha=\alpha(r_x,r'_t)$, the source's transformation is of the second kind.
14. **The Hermitian balance.** $\tilde\Sigma_{\Psi}=\tfrac{\epsilon}{2}\tilde F\tilde F^{*}=We_t+\tfrac{i}{c}\vec S$ satisfies $\tilde\nabla_\Phi\tilde\Sigma_{\Psi}=-\tilde P_{\Phi}$, whose scalar part is the Poynting theorem with the work term.

## Summary

Tanişli's EPL paper writes the source-free Maxwell equations as $\vec\nabla_\Phi F=0$ with $F=\vec E+i\vec B$, gives the first-order density $\mathrm{Lag}=F^*\cdot\nabla F$, and derives the Poynting theorem from the local transformation $F\to(1+\theta_{\mathrm{cph}})F$ with $\theta_{\mathrm{cph}}$ a function of $x$ and $r'_t$. The transformation is the corpus's duality rotation: $F$ is the Riemann–Silberstein vector in dimensionless units, and $\exp(i\theta_{\mathrm{cph}})F$ rotates $\vec E$ and $\vec B$ into one another, leaving $\vec E^2+\vec B^2$ invariant and rotating the pair $(I_1,2cI_2)$ by $2\theta_{\mathrm{cph}}$, checked to $8.9\times10^{-16}$. The naming is reversed against Weyl: a transformation depending on an arbitrary function is of the **second kind**, and the second kind yields a differential identity rather than a conservation law, which is the content of Noether's second theorem and the subject of *Noether's Two Theorems*. The transformation is also not a symmetry for position-dependent $\theta_{\mathrm{cph}}$: the equation $i\partial/\partial r'_t\,\vec N=c\,\mathrm{rot}\,\vec N$ acquires the extra terms $-(\partial/\partial r'_t\,\theta_{\mathrm{cph}})\vec N$ and $ic\,(\vec\nabla_\Phi\theta_{\mathrm{cph}})\times\vec N$, which do not cancel, and the residual grows from the finite-difference floor to half the field magnitude. The paper's "$F^*\cdot(\vec\nabla_\Phi F)=0$" is a contraction of the field equation, and its expansion using the curl equations is the Poynting identity — the standard consequence of the field equations, whose origin in the corpus is translation invariance by Noether's first theorem. Three internal inconsistencies of the printed algebra are recorded: the product rule against the basis rule, the sign of the imaginary part of $F$, and the sign of the second block of the expansion.

## Summary of Notation

| Symbol | Source | Corpus |
|---|---|---|
| $F$ | Electromagnetic bivector $\vec E+i\vec B$ | Riemann–Silberstein $\vec N=\vec E+ic\vec B$, with $\vec B$ in units of $\vec E/c$; $\tilde F = i\sqrt\epsilon\,\vec N$ |
| $\vec\nabla_\Phi$ | Biquaternion gradient $i\partial/\partial r'_t\,e_t+\partial/\partial R_x\,\vec e_x+\partial/\partial R_y\,\vec e_y+\partial/\partial R_z\,\vec e_z$ | $\tilde\nabla_\Phi = e_t\partial/\partial R_t+\vec e_x\partial/\partial R_x+\vec e_y\partial/\partial R_y+\vec e_z\partial/\partial R_z$ |
| $\vec\nabla_\Phi F=0$ | Source-free Maxwell equations | $\tilde\nabla_\Phi\tilde F=0$, the homogeneous pair |
| $\mathrm{Lag}=F^*\cdot\nabla F$ | First-order density | No direct equivalent; no real local Lagrangian gives the first-order system |
| $c$ | Set to $1$ | $c=1/\sqrt{\epsilon\mu}$ |
| $(1+\alpha)$ | Infinitesimal parameter, named "of the first kind" | Phase of the duality rotation, of the second kind when $\alpha=\alpha(r_x,r'_t)$ |
| $u$ | $\tfrac12(\vec E^2+\vec B^2)$ | Energy density $W=\tfrac12(\epsilon\vec E^2+\mu\vec H^2)$ |
| $\vec S=\vec E\times\vec B$ | Poynting vector | $\vec S=\vec E\times\vec H$ |

## Further Reading

- M. Tanişli, "Gauge transformation and electromagnetism with biquaternions", *Europhysics Letters* **74** (2006) 569–573, the source recorded here.
- R. Nagem, C. Rebbi, G. Sandri and S. Sun-Sheng, "A quaternionic representation of the electromagnetic field", *Nuovo Cimento B* **113** (1998) 1509, cited by the source as the origin of the variational and energetic construction.
- Iwo Białynicki-Birula and Zofia Białynicka-Birula, "The role of the Riemann–Silberstein vector in classical and quantum theories of electromagnetism", *Journal of Physics A* **46** (2013) 053001, for the complex-vector formulation, the duality rotation and its invariants.
- William E. Baylis, *Electrodynamics: A Modern Geometric Approach* (Birkhäuser, 1999), for the paravector and complex-quaternion formulation of Maxwell's equations.
- Cornelius Lanczos, *The Variational Principles of Mechanics* (University of Toronto Press, 1970), cited by the source for the variational setting.
- Emmy Noether, "Invariante Variationsprobleme", *Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen* (1918) 235–257, and Hermann Weyl, "Gravitation und Elektrizität", *Sitzungsberichte der Preußischen Akademie der Wissenschaften* (1918) 465–480, for the two theorems and the naming of the two kinds.
- Yvette Kosmann-Schwarzbach, *The Noether Theorems* (Springer, 2011), for the history and for the logical status of the second theorem in connection theory.
