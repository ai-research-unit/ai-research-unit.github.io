# __Instantons and Solitons in Biquaternionic Form__

----> <a href="../articles_physics_simplified/instantons-and-solitons-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

**Symbol convention.** $q_{\mathrm{top}}$ is the topological (instanton) charge density or integrated charge; the gauge charge in the connection coupling is $q$ with $\kappa=2\pi q$. Neither is the elementary electromagnetic charge $e$ with $e^{2}=\alpha_u=1/861.023$.

## Introduction

**This article is the strong sector's account of the general theory of topological charge.** It states the density and its primitivity, the self-duality condition and the Bogomolny bound, and it then does the part that no sector-free statement can do: it sets the objects in the framework's compact factor, exhibits the solution, and answers what the framework's own invariants supply for them and what they do not. The general statements are proved here rather than cited elsewhere, so the article can be read on its own; the sector's content is the non-perturbative configurations of the strong connection theory.

The companion article *Non-Abelian Connections in Biquaternionic Form* closes with an open question: whether the biquaternion framework supplies a preferred connection with finite action and nonzero topological charge, and whether the zero-divisor structure of $\mathbb{B}_{\Phi}$ plays any role in it. This article takes that question up. Its subject is **localised finite-energy solutions** of the framework's field equations, and it treats the two families that the phrase covers separately, because they differ in three things at once — the sign of the star, boundary conditions, and what makes them stable.

- **Instantons** are **Euclidean** objects. They are defined on the Euclidean continuation of spacetime, they are classified by an integer topological charge, and the classical route to them is the **self-duality** condition $F=\star F$, which replaces the second-order equation of motion by a first-order equation. The word "instanton" is not a synonym for "localised solution of the Lorentzian theory"; an instanton is not a configuration that propagates in time.
- **Solitons** are **Lorentzian** objects. They are static, finite-energy, localised field configurations of the Lorentzian theory. Calling one *stable* is a claim that requires an argument — a conserved topological sector or a Bogomolny bound — and this article gives the argument or records its absence; it does not call a configuration stable for being stationary.

The distinction is not a matter of taste. In the Lorentzian case the Hodge star on two-forms satisfies $\star^2=-1$, so $F=\star F$ forces $F=0$ on real fields: there are no nonzero real self-dual two-forms, and therefore no instantons, in the Lorentzian theory. In the Euclidean case the star satisfies $\star^2=+1$, the six-dimensional space of two-forms splits into a self-dual and an anti-self-dual three-dimensional half, and the instanton exists. The framework's own $i r'_t$ convention makes the point concrete: the factor $i$ in the time coordinate *is* the Lorentzian structure, and the Wick rotation of the companion article — the identification of $\mathbb{B}_{\Phi}$ with the real-quaternion subspace $\mathbb{B}_{H}$ by relabelling $i r'_t$ as a real coordinate — is exactly the passage from the Lorentzian star to the Euclidean one.

The article is organised around four questions, and it keeps the affirmative answers and the gaps apart.

- **The density and its primitivity.** The topological charge is the integral of a density. Section *The Topological Charge and Its Density* writes the density for the abelian and non-abelian cases; Section *The Density Is a Total Derivative* shows that it is a total derivative, which is what makes the charge topological rather than dynamical, and verifies the identity explicitly.
- **What self-duality buys.** Section *Self-Duality in the Euclidean Case* states $F=\star F$, shows that it turns the Bianchi identity into the equation of motion, and derives the Bogomolny bound $S\ge 8\pi^2|Ϙ|/g^2$ that makes the self-dual configurations the minimisers of the action in each topological sector.
- **Do the framework's invariants supply the density?** Section *Do the Framework's Invariants Supply the Density?* checks this against $I_1$ and $I_2$, the two invariants of the field-strength article. The answer is yes in the abelian case — the imaginary part of the biquaternion norm *is* the Pontryagin density — and no in the non-abelian case, where the density needs a matrix trace that the framework's rank-two biquaternion norm does not supply. The second is stated as a gap.
- **The concrete solution and the soliton gap.** Section *The BPST Instanton and Its Equation of Motion* exhibits the standard $SU(2)$ instanton inside the framework's $\mathrm{SU}(2)=\mathrm{span}_{\mathbb R}\{\vec e_x,\vec e_y,\vec e_z\}$ and checks by substitution that it solves the equation of motion. Section *Solitons: What Stability Requires* shows that the framework's only topological charge has no finite-energy configuration to occupy it, so the framework has no soliton of its own; the reasons are stated rather than smoothed over.

## Two Sign Patterns, Two Kinds of Localised Solution

The framework's differential operators are Lorentzian. With the material coordinates $(i r'_t,r_x,r_y,r_z)$,

$$
\tilde\nabla_\Phi=e_t\,\partial/\partial R_t+\vec e_x\,\partial/\partial R_x+\vec e_y\,\partial/\partial R_y+\vec e_z\,\partial/\partial R_z,
\qquad
\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Delta_\Phi - \partial^2/\partial {r^{\prime}_t}^2,
$$

where $\partial/\partial R_t=\partial/\partial(i r'_t)$, so that $\partial^2/\partial R_t^2=-\partial^2/\partial {r'_{t}}^2$. The operator $\Box_\Phi$ is hyperbolic, its characteristic cone is the zero-divisor cone of $\mathbb{B}_{\Phi}$, and the Lorentzian field equations of the framework live here. This is the setting for **solitons**.

The **Wick rotation** is the substitution $r'_t\mapsto-i\tau$, under which the material coordinate $\tilde R_\Phi=i r'_t\,e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$ becomes the real-quaternion element

$$
\tilde{R}_{\Phi,\mathbb H}=\tau\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z\in\mathbb{B}_{H},
$$

and the gradient is unchanged, because the rotation acts on the coordinate and not on the operator. With $x_4=\tau$ the coordinate $Q_t=i q'_t$ becomes $Q_t=\tau$, and the four terms of

$$
\tilde\nabla_\Phi=e_t\,\partial/\partial x_4+\vec e_x\,\partial/\partial x_1+\vec e_y\,\partial/\partial x_2+\vec e_z\,\partial/\partial x_3
$$

are each the derivative with respect to the same coordinate under the same name, the list now $(x_4,x_1,x_2,x_3)$ real. What the rotation changes is the sign of the time term alone: $\partial^2/\partial R_t^2=-\partial^2/\partial {r'_t}^2$ on the material sector and $+\partial^2/\partial x_4^2$ on the real slice, so that

$$
\Box_\Phi=\partial^2/\partial x_4^2+\partial^2/\partial x_1^2+\partial^2/\partial x_2^2+\partial^2/\partial x_3^2
$$

on that slice, elliptic where it was hyperbolic. This is the setting for **instantons**. The identification of $\mathbb{B}_{\Phi}$ with $\mathbb{B}_{H}$ under the rotation is the subject of the companion article *Interpretation of the Wick Rotation in the Biquaternion Universe*; here it matters only that the rotation converts the hyperbolic operator into an elliptic one and the Lorentzian complex structure into a positive-definite real one.

The split enters the solution theory through the **Hodge star on two-forms**. On the six-dimensional space of two-forms $\star$ is an involution up to a sign,

$$
\star^2=+1 \ \text{(Euclidean)}, \qquad \star^2=-1 \ \text{(Lorentzian)},
$$

and both signs were recomputed directly from the definition $(\star F)_{\imath\jmath}=\tfrac12\sum_{\rho\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\rho\sigma}$ by applying it twice to each of the six basis two-forms. The consequences are the two facts that organise this article.

- **Euclidean.** Because $\star^2=+1$, the projectors $\tfrac12(1\pm\star)$ split the two-forms into a **self-dual** three-dimensional half and an **anti-self-dual** three-dimensional half, both real. The condition $F=\pm\star F$ is a real, first-order, non-trivial condition. In the component description with $F_{4k}=E_{\imath}$ and $F_{j\imath}=\sum_l\epsilon_{j\imath l}B_l$ it reads simply
$$
\text{self-dual} \iff \vec B=+\vec E,
\qquad
\text{anti-self-dual} \iff \vec B=-\vec E,
$$
which was checked on a generic field (the two conditions are exact identities in the two opposite cases).
- **Lorentzian.** Because $\star^2=-1$, a real two-form obeying $F=\star F$ obeys $F=\star F=\star^2F=-F$, hence $F=0$. There is no nonzero real self-dual two-form, and the self-dual route to instantons is unavailable in the Lorentzian theory. What *is* available in the Lorentzian case is the complex combination $F\pm i\star F$ — the Riemann–Silberstein halves of the field-strength article — but these are two complex halves of one real field, not independent real solutions.

This is the sharp form of the warning that governs the subject: **an instanton is a Euclidean object.** A configuration obeying $F=\star F$ on the Lorentzian slice would be, on real fields, the zero field, and calling a self-dual Euclidean configuration a solution of the Lorentzian equation of motion would be a defect of the sign, not a mild abuse. The framework accommodates both cases — the algebra $\mathbb{B}$ is the same in both, and the field strength keeps its position in the complex vector part $\mathbb{B}_{V}$ — but the metric-dependent star, and with it the meaning of the field equation, is not neutral in the sign of the star.

The two families are contrasted in the following table.

| | Instanton | Soliton |
|---|---|---|
| the cases | Euclidean ($\star^2=+1$) | Lorentzian ($\star^2=-1$) |
| Coordinates | $(x_4,x_1,x_2,x_3)$ real | $(i r'_t,r_x,r_y,r_z)$ |
| Defining equation | first order, $F=\pm\star F$ | second order, equation of motion |
| Boundary data | finite action; connection a map $S^3\to SU(2)$ at infinity | static, finite energy; fields approach vacuum at spatial infinity |
| Charge | Pontryagin number $Ϙ\in\mathbb Z$ | topological sector; e.g. magnetic charge |
| What makes it stable | $Ϙ$ fixed by continuity; Bogomolny bound saturated | a topological sector, or a Bogomolny bound |
| Framework home | the $\mathfrak{su}(2)$ factor inside $\mathbb{B}_{\Phi}$ | the singular static sector only |

## The Topological Charge and Its Density

The charge that classifies an instanton is the integral of a four-form built from the field strength. In the non-abelian case, with $F=d\mathcal{A}+i\kappa\,\mathcal{A}\wedge\mathcal{A}$ the curvature of the parent article and $\mathrm{tr}$ the matrix trace on the group factor,

$$
\boxed{\;Ϙ \;=\; \frac{1}{8\pi^2}\int_{\mathbb R^4}\mathrm{tr}\!\left(F\wedge F\right)
\;=\; \frac{1}{8\pi^2}\int_{\mathbb R^4} d^4r\;\frac{1}{4}\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}\,\mathrm{tr}\!\left(F_{\imath\jmath}F_{\rho\sigma}\right),
\qquad Ϙ\in\mathbb Z\;},
$$

for configurations of finite action. The density is

$$
q_{\mathrm{top}}(x)= \frac{1}{4}\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}\,\mathrm{tr}\!\left(F_{\imath\jmath}F_{\rho\sigma}\right)
= \frac{1}{2}\,\mathrm{tr}\!\left(\sum_{\imath,\jmath}F_{\imath\jmath}\star F_{\imath\jmath}\right),
$$

using the definition of the star. The trace here is the **matrix trace** on the $\mathrm{SU}(2)$ factor, the one the parent article uses for the invariant density $-\tfrac12\mathrm{tr}(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath})$; it is *not* the informational reduction $2\,\mathrm{S}(\tilde Q_1\tilde Q_2)$, which pairs a Hermitian state with a Hermitian observable, not two algebra elements. The integer character of $Ϙ$ is the statement that $\pi_3(SU(2))=\mathbb Z$: a finite-action connection on $\mathbb R^4$ is classified at infinity by a map from the three-sphere to the symmetry group, and the density's integral is the degree of that map. The same invariant is the one the Skyrme model uses: the baryon number of *The Skyrme Model and the Topological Baryon in Biquaternionic Form* is the degree of a map into the unit real quaternions $\mathbb{H}^1_{\mathbb{B}}\cong S^3$, so the instanton winding and the baryon winding are the same $\pi_3$ of the same group, read on two different fields. The density is a total derivative, as the next section shows, so $Ϙ$ is unchanged by any continuous deformation of the connection that keeps the boundary data fixed; this is the content of the next section.

In the abelian case the same object collapses to the framework's second invariant. With the field-strength biquaternion $\tilde{F}=i\vec E-\vec B$ and its components, the density is

$$
\boxed{\;\frac{1}{4}\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}
= \frac{1}{2}\,\sum_{\imath,\jmath}F_{\imath\jmath}\star F_{\imath\jmath}
=
\begin{cases}
2i\,I_2 & \text{(Lorentzian, } i r'_t\text{ convention)},\\[2mm]
2\,I_2 & \text{(Euclidean)},
\end{cases}
\qquad
I_2=\vec E\cdot\vec B\;},
$$

which was recomputed symbolically from the component matrix of the field-strength article in both cases. Thus in the Maxwell sector the topological density *is* a function of the framework's invariant $I_2$ alone; no new invariant is required. That is the affirmative half of the answer to the parent's question, and it is developed in Section *Do the Framework's Invariants Supply the Density?*. The non-abelian density, by contrast, is not a function of $I_2$; it requires the matrix trace and has no biquaternion-norm expression, which is the gap of that section.

The parity of the density is worth recording. The quantity $\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}\mathrm{tr}(F_{\imath\jmath}F_{\rho\sigma})$ is a pseudoscalar under the Lorentz group, and in the abelian case it is proportional to $I_2=\vec E\cdot\vec B$, which the field-strength article identifies as the pseudoscalar invariant (parity-even $I_1$, parity-odd $I_2$). The topological charge is therefore an integral of a pseudoscalar density; under a parity transformation it changes sign, so it labels an orientation as well as a bundle. This is the standard statement that instantons carry a handedness, and it is the reason the self-dual and anti-self-dual sectors have charges $+1$ and $-1$.

## The Density Is a Total Derivative

The reason the integral $Ϙ$ is topological rather than dynamical is that the density is a total derivative. In the abelian case the identity is elementary. If $F=dA$, then $F\wedge F=d(A\wedge F)$ because $dF=0$, and in components

$$
\sum_{\imath,\jmath}F_{\imath\jmath}\star F_{\imath\jmath}=\langle\tilde\nabla_\Phi,\tilde J_{\Phi,\mathrm{CS}}\rangle_{\natural},
\qquad
J_{\mathrm{CS},\imath}=\sum_{\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}A_{\jmath} F_{\rho\sigma}.
$$

This identity was verified symbolically, not quoted: taking a general smooth $A_{\imath}(x)$ in four flat coordinates, forming $F_{\imath\jmath}=\partial/\partial R_{\imath} A_{\jmath}-\partial/\partial R_{\jmath} A_{\imath}$, and computing both sides, one finds

$$
\langle\tilde\nabla_\Phi,\tilde J_{\Phi,\mathrm{CS}}\rangle_{\natural}=\frac{1}{2}\,\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}=\sum_{\imath,\jmath}F_{\imath\jmath}\star F_{\imath\jmath}
$$

as an identity in the derivatives of $A_{\imath}$, with every second derivative cancelling. The computation was done first in the flat Euclidean coordinates and then in the $i r'_t$ convention, with the same result; the cancellation of the second derivatives is what the two computations establish. The current $J_{\mathrm{CS},\imath}$ is **representative-dependent**: under $A_{\imath}\mapsto A_{\imath}+\partial/\partial R_{\imath}\,\Gamma$ it changes by a term whose divergence vanishes by the antisymmetry of $\epsilon$ and the Bianchi identity $\partial/\partial R_{\imath} F_{\jmath\rho}+\partial/\partial R_{\jmath} F_{\rho\imath}+\partial/\partial R_\rho F_{\imath\jmath}=0$, so the *density* $\sum_{\imath}\partial/\partial R_{\imath} J_{\mathrm{CS},\imath}$ is invariant even though $J_{\mathrm{CS},\imath}$ is not. This is why the density can be an observable and the current cannot.

The non-abelian identity is the same statement one integration by parts further along. With $F=d\mathcal{A}+i\kappa\,\mathcal{A}\wedge\mathcal{A}$,

$$
\mathrm{tr}\!\left(F\wedge F\right)=d\,\Omega_{\mathrm{CS}},
\qquad
\Omega_{\mathrm{CS}}=\mathrm{tr}\!\left(\mathcal{A}\wedge d\mathcal{A}+\tfrac{2}{3}\,i\kappa\,\mathcal{A}\wedge\mathcal{A}\wedge\mathcal{A}\right),
$$

the Chern–Simons three-form, so the topological charge is a surface integral,

$$
Ϙ=\frac{1}{8\pi^2}\oint_{\partial(\mathbb R^4)}\Omega_{\mathrm{CS}},
$$

and the boundary is the three-sphere at infinity. The total-derivative property is what makes the charge topological in the precise sense: a variation $\delta\mathcal{A}$ that is local and single valued, and that vanishes at infinity, changes the integrand of $Ϙ$ by a total derivative and therefore changes $Ϙ$ by nothing. Only the boundary data — the winding of the phase function on $S^3_\infty$ — can change $Ϙ$, and that winding is an integer, the degree of a map $S^3\to SU(2)$. The charge is thus insensitive to the local shape of the configuration, depends on no metric, and cannot be changed by any continuous finite-energy deformation; it is a topological invariant in the strict sense. It is in this way that the density being a total derivative, rather than merely being conserved, is what makes the charge **topological rather than dynamical**: a conserved charge would be the integral of a divergence-free current and would forbid only a continuous loss, whereas a total-derivative density means the charge is fixed by the boundary and is blind to everything else.

Two consequences deserve to be stated because they are the traps of the subject.

- **No abelian instanton on $\mathbb R^4$.** For a smooth abelian field of finite action, $A_{\imath}$ falls off at infinity and $J_{\mathrm{CS},\imath}$ falls off faster, so the surface term at infinity vanishes and $Ϙ=0$ for every such field. Equivalently, the density integrates to zero on $\mathbb R^4$ (or on its one-point compactification $S^4$, where $H^2(S^4;\mathbb Z)=0$). A nonzero abelian charge requires a nontrivial line bundle, which a four-sphere does not admit; it can occur only on a manifold with nonzero second cohomology, such as $\mathbb{CP}^2$, where the field is not a single globally defined connection. On the framework's flat background, therefore, the Maxwell sector has **no instanton**. Instantons are intrinsically non-abelian, and in this framework they live in the $\mathfrak{su}(2)=\mathrm{span}_{\mathbb R}\{\vec e_x,\vec e_y,\vec e_z\}\subset\mathbb{B}_{\Phi}$ factor, not in the $\mathfrak u(1)$ scalar sector.
- **The charge is metric independent.** The density $\mathrm{tr}(F\wedge F)$ is built from the field strength and the totally antisymmetric symbol alone; no metric enters. The action $\int\mathrm{tr}(F\wedge\star F)$, by contrast, uses the star and hence the metric. The charge is therefore the same on any conformally related metric, which is one way to see why the instanton problem is conformally invariant and why the moduli of instantons on $\mathbb R^4$ and on $S^4$ coincide.

## Self-Duality in the Euclidean Case

On the Euclidean slice the self-duality condition is

$$
F_{\imath\jmath}=\pm\,\star F_{\imath\jmath},
\qquad
\star F_{\imath\jmath}=\tfrac12\sum_{\rho\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\rho\sigma},
$$

with $\star^2=+1$. It is a first-order differential equation for the connection, and in the component description it reads $\vec B=\pm\vec E$ (verified exactly on a generic Euclidean field strength, as recorded above). Its value is that it does two things at once: it implies the equation of motion, and it saturates the action bound in a topological sector.

**Self-duality plus Bianchi implies the equation of motion.** The Bianchi identity $dF=0$ is, in components, $\partial/\partial R_{\imath} F_{\jmath\rho}+\partial/\partial R_{\jmath} F_{\rho\imath}+\partial/\partial R_\rho F_{\imath\jmath}=0$, and it is equivalent to the statement that the *dual* is divergence free,

$$
\sum_{\imath}\partial/\partial R_{\imath}\,\star F_{\imath\jmath}=0 .
$$

This was verified symbolically for a general abelian field strength $F=dA$: the divergence of the dual vanishes identically, whereas the divergence of $F$ itself does not. Now if $F=\pm\star F$, then

$$
\sum_{\imath}\partial/\partial R_{\imath} F_{\imath\jmath}=\pm\,\sum_{\imath}\partial/\partial R_{\imath}\,\star F_{\imath\jmath}=0,
$$

so every self-dual finite-action field is automatically a source-free solution of the second-order equation. The non-abelian statement is the same with $\partial/\partial R_{\imath}$ replaced by the covariant derivative $D_{\imath}=\partial/\partial R_{\imath}+i\kappa[\mathcal{A}_{\imath},\;\cdot\;]$: the Bianchi identity is $D_{[\imath}F_{\jmath\rho]}=0$, equivalently $\sum_{\imath} D_{\imath}\star F_{\imath\jmath}=0$, and self-duality turns it into the Yang–Mills equation $\sum_{\imath} D_{\imath} F_{\imath\jmath}=0$. The economy is exact: a second-order equation has been replaced by a first-order one, and every solution of the first-order equation is a solution of the second-order one. The converse is false — not every solution is self-dual — so self-duality selects a distinguished subclass, the one that is also a minimiser, as the next paragraph shows.

**Self-duality saturates the Bogomolny bound.** The pointwise identity $|F\mp\star F|^2=2\,\mathrm{tr}(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath})\mp2\,\mathrm{tr}(\sum_{\imath,\jmath}F_{\imath\jmath}\star F_{\imath\jmath})$ was verified symbolically on a generic Euclidean field strength, both signs; the left side is a sum of squares, so its integral is non-negative, and that integral is the completing-the-square argument. With $\int\mathrm{tr}(\sum_{\imath,\jmath}F_{\imath\jmath}\star F_{\imath\jmath})=16\pi^2|Ϙ|$ and the Euclidean action $S=\frac{1}{2g^2}\int\mathrm{tr}(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath})$ of the non-abelian sector (Hermitian generators, $2\,\mathrm{S}(T_aT_b)=\tfrac12\delta_{ab}$),

$$
\boxed{\;S\;\ge\;\frac{8\pi^2}{g^2}\,|Ϙ|\;},
$$

with equality if and only if $F=\pm\star F$. The bound is the Bogomolny argument transposed from the Lorentzian soliton to the Euclidean instanton: the *same* completing-the-square mechanism that will be described in Section *Solitons: What Stability Requires* is what makes the instanton the minimiser of the action in its topological sector. Two remarks complete the statement. First, the minimising configuration is stable within the sector: any finite-energy variation that keeps the boundary data fixed keeps $Ϙ$, and the bound says the action cannot fall below $\frac{8\pi^2}{g^2}|Ϙ|$, so the self-dual configuration is the bottom of its sector. Second, the bound is a lower bound, not an existence theorem; the existence of the minimiser is the separate content of the explicit solution of the next section.

**What the bound buys.** Three things, and each is a reason the semiclassical expansion is possible at all. Existence can be shown by solving a first-order equation rather than a second-order one, which is what makes the BPST solution findable by hand. Stability in a fixed sector needs no potential, because the bound comes from the topology and the coupling and not from a scalar self-interaction. And the value of the action in a sector is fixed by the charge and the coupling alone, $S_{\text{min}}=8\pi^2|Ϙ|/g^2$, which is the number the weight $e^{-S}$ of the next article's dilute gas puts in its exponent.

## Do the Framework's Invariants Supply the Density?

The field-strength article identifies exactly two independent local, derivative-free invariants of the abelian field, the real and imaginary parts of the biquaternion norm

$$
I_1=\vec E^2-\vec B^2,
\qquad
I_2=\vec E\cdot\vec B,
\qquad
\langle\tilde{F}\rangle_{\natural}=\tilde{F}\tilde{F}^{\natural}=-\left(I_1+2i\,I_2\right),
$$

and shows that any other algebraic invariant is a function of these two. The question raised at the start of this article is whether these invariants suffice to build the topological density, or whether the density lies outside the framework's invariant calculus.

**The abelian case: yes.** Section *The Topological Charge and Its Density* established that

$$
\sum_{\imath,\jmath}F_{\imath\jmath}\star F_{\imath\jmath}=4i\,I_2 \ \ (\text{Lorentzian}),
\qquad
\sum_{\imath,\jmath}F_{\imath\jmath}\star F_{\imath\jmath}=4\,I_2 \ \ (\text{Euclidean}),
$$

both recomputed from the component convention of the field-strength article. So the imaginary part of the biquaternion norm, which is $I_2$, *is* the Pontryagin density up to the stated constant. The framework does not need a new invariant to write the abelian topological charge; it already has the density, and the charge is its integral. This is a genuine affirmative finding: in the Maxwell sector the topological density is not foreign to the framework's invariant theory but is one of its two invariants.

**The non-abelian case: no, and the reason is a rank-two limitation.** The non-abelian density is $\mathrm{tr}(F\wedge F)$, and it needs two things that the abelian density does not: the **wedge** of two algebra-valued two-forms, and the **matrix trace** over the algebra. The wedge is available — the parent packs the components into the single biquaternion $\mathcal{F}=\tfrac12\sum_{\imath,\jmath} F_{\imath\jmath}\bar{e}_{\imath} e_{\jmath}$ — but the trace is not, and the biquaternion norm that produces $I_1$ and $I_2$ is the wrong bilinear for it. The biquaternion norm is a **rank-two bilinear of a single algebra element**: it pairs $\tilde{F}$ with $\tilde{F}^{\natural}$ through the quaternion product and produces one scalar, using its one algebra slot. The non-abelian density pairs *two* algebra-valued objects in a matrix trace, and the biquaternion norm has no second slot in which to do that. The point is not a matter of notation; it is visible in the transformation law. Under a local transformation with $\tilde U\in SU(2)$ the components transform as $F_{\imath\jmath}\mapsto \tilde UF_{\imath\jmath}\tilde U^{-1}$, which does *not* extend to a conjugation of $\mathcal{F}$, because $\tilde U^{-1}$ does not commute with the basis elements $\bar{e}_{\imath} e_{\jmath}$:

$$
\mathcal{F}\;\longmapsto\;\mathcal{F}_2=\tfrac12\sum_{\imath\jmath}\left(\tilde UF_{\imath\jmath}\tilde U^{-1}\right)\bar{e}_{\imath} e_{\jmath}
\;\neq\;\tilde U\,\mathcal{F}\,\tilde U^{-1}.
$$

Consequently the biquaternion norm of the representative is not invariant. This was checked numerically on a random $\mathrm{SU}(2)$-valued two-form and a random $SU(2)$ element: $\langle \mathcal{F}\rangle_{\natural}$ changed from $17.1838$ to $17.3970$ in the sample (an exact symbolic evaluation on a rational configuration gave the same non-invariance, with the transformed value a nontrivial trigonometric expression), while the matrix-trace density $\mathrm{tr}(\sum_{\imath,\jmath}F_{\imath\jmath}\star F_{\imath\jmath})$ was invariant to machine precision, $-24.6702$ before and after. The invariant content of the non-abelian representative is therefore the matrix trace, exactly as the parent article says for $-\tfrac12\mathrm{tr}(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath})$, and the biquaternion norm does not supply it.

This is the point at which the framework's established **rank-two limitation** meets the topological density. The series has already recorded, in the electromagnetic energy–momentum tensor, that a single biquaternion cannot carry a rank-two tensor — the object whose components are $T_{\imath\jmath}$ needs a bilinear of two field strengths, $\tfrac12\mathrm{S}(\tilde{F}\mathcal{E}_{\imath}\tilde{F}^{*}\mathcal{E}_{\jmath})$, and the algebra supplies that pairing only through an explicit second field-strength factor. The same limitation appears here in the algebra direction: the topological density needs a bilinear carrying a second algebra index that the biquaternion norm does not have. A biquaternion's quadratic invariant is rank-two and single-slot; the non-abelian topological density is rank-two in spacetime and traced over a *second* algebra factor. **The framework's invariants supply the abelian topological density and do not supply the non-abelian one.** This is left as a gap rather than closed by forcing a construction: the density can be written in components, with the matrix trace, and the total-derivative identity of the previous section holds for it, but it is not an object of the biquaternion-norm invariant calculus, and no biquaternion-norm expression for it was found.

A final remark on the primitive. The abelian primitive $J_{\mathrm{CS},\imath}=\sum_{\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}A_{\jmath} F_{\rho\sigma}$ is a four-component object, so the framework's four-vector sector has the room to carry it, and its divergence is the invariant density. But $J_{\mathrm{CS},\imath}$ is representative-dependent, so it is not one of the framework's invariants; the invariant content is $I_2$ and not the current. The primitive is therefore a computational device in the framework, not one of its invariants, and the non-abelian Chern–Simons form $\Omega_{\mathrm{CS}}$, being covariant rather than invariant, is further from the invariant calculus still. The gap is not that the framework cannot write the density; it is that the framework's *invariant* apparatus does not produce it in the non-abelian case, and that the primitive is not an invariant in either case.

## The BPST Instanton and Its Equation of Motion

The existence half of the self-duality story is an explicit solution. The standard one is the Belavin–Polyakov–Schwartz–Tyupkin instanton, and it sits inside the non-abelian factor of the framework.

Work on the Euclidean slice with the $\mathrm{SU}(2)$ basis $T_a=\tfrac12 \vec e_a$, $a=1,2,3$, so that

$$
[T_a,T_b]=\epsilon_{abc}T_c,
\qquad
2\,\mathrm{S}(T_aT_b)=-\tfrac12\delta_{ab},
$$

the second following from $\vec e_a=-i\sigma_a$ and $\mathrm{tr}(\sigma_a\sigma_b)=2\delta_{ab}$. Write the connection and curvature as

$$
\mathcal{A}_{\imath}=\sum_a\mathcal{A}_{\imath a} T_a,
\qquad
\tilde{\mathcal{F}}=\tilde\nabla_\Phi\mathcal{A}+\tfrac12[\mathcal{A},\mathcal{A}].
$$

The instanton is

$$
\boxed{\;\mathcal{A}_{\imath a}(x)=2\sum_{\jmath}\varsigma_{\mathrm{thf},\imath\jmath a}\,\frac{x_{\jmath}}{r^2+\rho^2},
\qquad
r^2=x_4^2+x_1^2+x_2^2+x_3^2\;},
$$

where $\varsigma_{\mathrm{thf},\imath\jmath a}$ are the self-dual 't Hooft symbols ($\varsigma_{\mathrm{thf},jka}=\epsilon_{ajk}$ for spatial indices, $\varsigma_{\mathrm{thf},4ka}=\delta_{ak}$, $\varsigma_{\mathrm{thf},k4a}=-\delta_{ak}$), $\rho>0$ is the instanton radius, and $x_4=\tau$ is the Euclidean time. Replacing $\varsigma_{\mathrm{thf}}$ by the anti-self-dual symbols $\bar{\varsigma_{\mathrm{thf}}}$ ($\bar{\varsigma}_{\mathrm{thf},jka}=\epsilon_{ajk}$, $\bar{\varsigma}_{\mathrm{thf},4ka}=-\delta_{ak}$, $\bar{\varsigma_{\mathrm{thf}}}_{k 4a}=\delta_{ak}$) gives the anti-instanton.

The configuration was checked by substitution, not quoted. At a generic point $x=(0.4,-1.2,0.7,1.5)$ with $\rho=0.6$, the curvature was formed by central finite differences and contracted with the epsilon symbol. The results are:

- with $\varsigma_{\mathrm{thf}}$, $F_{\imath\jmath}=+\star F_{\imath\jmath}$ for every pair, with residual $\max|F-\star F|\approx 2\times10^{-11}$;
- with $\bar{\varsigma_{\mathrm{thf}}}$, $F_{\imath\jmath}=-\star F_{\imath\jmath}$, with residual $\max|F+\star F|\approx 2\times10^{-11}$;
- in both cases the equation of motion $\tilde D\tilde F=\tilde\nabla_\Phi\tilde F+[\mathcal{A},\tilde F]=0$ holds to the accuracy of the finite differences, $\max|\tilde D\tilde F|\approx 5\times10^{-7}$ at step $10^{-5}$.

The residual in the self-duality check is at the level of the arithmetic, and the residual in the equation-of-motion check is the expected finite-difference error; the solution is genuine. The equation-of-motion check is a guard against sign and factor slips in the transcription; the structural reason it must hold is the previous section's argument — self-duality plus the Bianchi identity — which is the real content.

The charge, the action and the moduli are those of the standard solution. The self-dual configuration has $|Ϙ|=1$ (the sign is the orientation of the self-dual half and depends on the sign convention for the generators and for $\epsilon$: with Hermitian generators and $Ϙ=(1/8\pi^2)\int\mathrm{tr}(F\wedge F)$, the self-dual representative has $Ϙ=+1$), and by the saturated bound its action is

$$
\boxed{\;S=\frac{8\pi^2}{g^2}\;},
$$

with $g$ the connection coupling. The radius $\rho$ does not appear in the action; it is a modulus, and its constancy is the conformal invariance of the Euclidean theory noted earlier. The moduli of a single instanton are the five translation and dilatation parameters $(x_0,\rho)$ together with the three global $SU(2)$ orientations, and it is this eight-dimensional family that the framework's instanton sector carries.

**Remark (the same operator in the instanton problem).** The single instanton is one member of a family whose general construction is a substitution, not a superposition: the **Jackiw–Nohl–Rebbi–'t Hooft ansatz** writes the potential as a derivative of one scalar function, and the self-duality condition becomes a single nonlinear equation for that function. In the quaternionic form given by Gürsey and Tze and reported by Kravchenko, Kravchenko and Williams, the condition becomes

$$
\partial/\partial r'_t\,g+D_3g+| g|^2 = 0
$$

for a quaternion-valued $g$, with $D_3 = \vec e_x\partial/\partial R_x+\vec e_y\partial/\partial R_y+\vec e_z\partial/\partial R_z$ the three-dimensional Cauchy–Riemann operator of *Quaternion Regular Functions*. The equation is a time-dependent companion of the Riccati PDE of *Integrable Systems*, and it is quoted from that source rather than derived here; what is structural is that the operator is the same and that the solutions of the ansatz are generated from the kernel of the Fueter-type operator $\partial/\partial r'_t+D_3$. The instanton problem is thus one of the places where the quaternion function theory of the mathematics Part enters the physics Part directly, rather than through a reformulation of an already-written equation.

One convention point belongs here because it is an effect of the sign and not a detail. The parent article's curvature carries an explicit factor $i$ in the commutator term, $F_{\imath\jmath}=\partial/\partial R_{\imath}\,\mathcal{A}_{\jmath}-\partial/\partial R_{\jmath}\,\mathcal{A}_{\imath}+i\kappa[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]$, tied to the $i r'_t$ structure of the Lorentzian convention. On the Euclidean slice the curvature is written without it, as above, with the $i$ either dropped or absorbed into Hermitian generators and a real coupling. Keeping the Lorentzian factor literally, on anti-Hermitian $\mathcal{A}_{\imath}$ and with $\kappa=1$, the BPST configuration is *not* self-dual: the same numerical check gives $\max|F-\star F|\approx 0.54$ and $\max|F+\star F|\approx 0.60$. The Euclidean continuation of the framework's non-abelian curvature is therefore fixed only up to the placement of the factor $i$, and the placement that carries the instanton is the one without it in the commutator. This is the same split that governs the whole article, appearing once more at the level of the equations: the factor $i$ is a Lorentzian structure, and the Euclidean solution does not carry it. The exact form of the continuation — whether the factor migrates into the generators or into the coupling — is a convention question that this article leaves visible rather than resolves.

The biquaternion packaging of the solution is the parent's, $\mathcal{F}=\tfrac12\sum_{\imath,\jmath} F_{\imath\jmath}\bar{e}_{\imath} e_{\jmath}$. The representative is a single biquaternion; the instanton therefore has a biquaternionic form, and the self-duality condition can be read as a condition on it. But, as the previous section showed, the *invariant* content of $\mathcal{F}$ is its matrix trace, not its biquaternion norm: the representative is the framework's object, and the topological density is not the framework's invariant. The instanton is thus expressible in the framework, while its charge is computed by the one bilinear the framework's invariant calculus does not supply.

## Solitons: What Stability Requires

A **soliton** is a static, finite-energy, localised solution of the Lorentzian field equations that is *stable*: a solution that a small perturbation cannot disperse. The last clause is the substance. A static solution of the Lorentzian equations can always be perturbed in the direction of a modulus or of a decaying mode, and a localised configuration with no conserved obstruction generally radiates away. Stability must therefore be *argued*, and in field theory there are two standard arguments; this section states both, shows what each requires, and records which of them the framework can supply.

**Topological sector.** A charge $Ϙ$ is topological when it is conserved by continuity: it takes discrete values, it cannot change under any continuous finite-energy deformation, and a configuration with $Ϙ\neq0$ therefore cannot relax to the vacuum (which has $Ϙ=0$). The mechanism is present in settings the framework touches. The magnetic flux,

$$
Ϙ_m\;\propto\;\oint_{S^2}\vec B\cdot d\vec A,
$$

is an integer because it is the degree of a map $S^2\to S^2$ (or $S^2\to \mathrm{U}(1)$), so $\pi_2(S^2)=\mathbb Z$; a configuration with $Ϙ_m=1$ cannot be deformed into one with $Ϙ_m=0$, and in that sense it is topologically obstructed from decaying. A kink in one spatial dimension has the same structure, with $Ϙ=\xi(+\infty)-\xi(-\infty)$ fixed by the boundary values. A topological sector alone, however, only forbids decay to the vacuum; it does not by itself give *finite energy*, and a charge-carrying configuration can still have infinite energy because of a singular core. This is exactly the situation of the framework's singular point configuration, and it is the reason the second argument matters.

**Bogomolny bound.** A bound $E\ge|Ϙ|$ with equality for a first-order equation both proves stability — the configuration is at the bottom of its sector — and identifies the first-order equation that the minimiser satisfies. The mechanism is the same completing of the square used for the instanton, transposed to the energy. The cleanest illustration is the one-dimensional kink of the $\xi^4$ model,

$$
E=\int dx\left[\tfrac12(\partial/\partial R_x\,\xi)^2+\tfrac{\digamma_{\mathrm{qt}}}{4}(\xi^2-v^2)^2\right],
\qquad
W(\xi)=\sqrt{\tfrac{\digamma_{\mathrm{qt}}}{2}}\left(v^2\xi-\tfrac13\xi^3\right),
$$

for which

$$
\tfrac12\left(\partial/\partial R_x\,\xi\mp\sqrt{\tfrac{\digamma_{\mathrm{qt}}}{2}}(v^2-\xi^2)\right)^2
=\tfrac12(\partial/\partial R_x\,\xi)^2+\tfrac{\digamma_{\mathrm{qt}}}{4}(\xi^2-v^2)^2\mp\partial/\partial R_x W ,
$$

as was verified symbolically by expanding both sides. Integrating,

$$
E\;\ge\;\left|W(v)-W(-v)\right|=\frac{2\sqrt{2\digamma_{\mathrm{qt}}}}{3}\,v^3,
$$

with equality if and only if $\partial/\partial R_x\,\xi=\pm\sqrt{\digamma_{\mathrm{qt}}/2}(v^2-\xi^2)$: the bound is saturated by the kink, whose stability is therefore proved, and not merely conjectured, within the model. The point of the example is that the bound needs two ingredients — a **potential** with degenerate minima and a **first-order equation** that the configuration satisfies — and the energy functional must contain the potential in the combination that completes the square.

**The framework's situation.** The framework's Lorentzian field content is the abelian Maxwell field, the non-abelian connection, and the free scalar field of the Klein–Gordon article. The Maxwell and non-abelian sectors are connections alone; their static finite-energy content is exhausted by the Coulomb field and its singular point limit, and neither has a potential in which a Bogomolny square could be completed. The scalar sector is a *free* massive field, with no self-interaction; a free field has no degenerate vacua and no kink, and it provides no potential of the $\xi^4$ type. Consequently:

- **The framework has a topological charge but no finite-energy configuration carrying it.** The abelian topological charge $Ϙ_m$ is genuinely topological, but its only representative is a singular point configuration with divergent energy, and no smooth finite-energy representative with $Ϙ_m\neq0$ was exhibited in the framework.
- **The framework has no Bogomolny bound for a soliton**, because there is no energy functional containing a potential to complete the square. There is therefore no configuration that this article can call a stable soliton, and it calls none. The absence is the answer to the corresponding half of the parent's question.

This is a gap in the framework's field content, not a defect in its algebra. The algebra $\mathbb{B}$ and its subspaces are capable of carrying a scalar, a connection and a potential; what is missing is a potential in the theory as developed. Whether a scalar potential can be built inside the framework — and whether the resulting finite-energy topological configuration is a soliton in the strong sense above — is left open. What can be said without forcing it is that the instanton and the soliton are not two cases of one construction: the instanton comes from a *first-order* Euclidean condition whose power is that it replaces the equation of motion, while the soliton would come from a *second-order* Lorentzian bound whose power is that it replaces the energy by a boundary term. The framework supplies the first and does not supply the second.

## Summary

This article has treated the localised finite-energy solutions of the biquaternion framework in the two settings in which they occur, and has kept the settings apart.

- **Instantons are Euclidean.** The Hodge star on two-forms has $\star^2=+1$ in the Euclidean case and $\star^2=-1$ in the Lorentzian one; consequently $F=\star F$ has nonzero real solutions only in the Euclidean case, and a real self-dual Lorentzian field is the zero field. The framework's Wick rotation, the identification $\mathbb{B}_{\Phi}\leftrightarrow\mathbb{B}_{H}$, is the passage between the two stars, and the explicit factor $i$ of the $i r'_t$ convention is the Lorentzian structure that the Euclidean solution does not carry.
- **The topological charge is an integral of a total derivative.** The density is $q_{\mathrm{top}}=\tfrac14\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}\mathrm{tr}(F_{\imath\jmath}F_{\rho\sigma})=\tfrac12\mathrm{tr}(\sum_{\imath,\jmath}F_{\imath\jmath}\star F_{\imath\jmath})$, and in the abelian case it equals $\langle\tilde\nabla_\Phi,\tilde J_{\Phi,\mathrm{CS}}\rangle_{\natural}$ with $J_{\mathrm{CS},\imath}=\sum_{\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}A_{\jmath} F_{\rho\sigma}$; this was verified symbolically, in both the flat Euclidean and the $i r'_t$ conventions, with the second derivatives cancelling. In the non-abelian case $F\wedge F=d\Omega_{\mathrm{CS}}$. The primitive is what makes the charge topological: it is fixed by the boundary winding and is insensitive to the local shape.
- **The framework's invariants supply the abelian density.** $\sum_{\imath,\jmath}F_{\imath\jmath}\star F_{\imath\jmath}=4iI_2$ (Lorentzian) and $=4I_2$ (Euclidean) were recomputed; the imaginary part of the biquaternion norm, $I_2=\vec E\cdot\vec B$, *is* the abelian topological density. In the non-abelian case the density needs the matrix trace, and the rank-two, single-slot biquaternion norm of the biquaternion representative is not invariant under $F_{\imath\jmath}\mapsto \tilde UF_{\imath\jmath}\tilde U^{-1}$; this was checked numerically. That the framework's invariant apparatus does not produce the non-abelian topological density is recorded as a gap.
- **There is no abelian instanton.** For finite-action abelian fields on $\mathbb R^4$ the charge is a vanishing surface term; instantons are intrinsically non-abelian, and in this framework they live in the $\mathfrak{su}(2)$ factor inside $\mathbb{B}_{\Phi}$.
- **An explicit solution exists and was checked.** The $SU(2)$ BPST instanton in the framework's $\mathrm{SU}(2)$ satisfies $F=\pm\star F$ (residual at the arithmetic level) and $D_{\imath} F_{\imath\jmath}=0$ (to finite-difference accuracy). It saturates the Bogomolny bound $S\ge 8\pi^2|Ϙ|/g^2$ that self-duality establishes, and its charge is $|Ϙ|=1$.
- **There is no soliton.** A soliton's stability requires a topological sector with a finite-energy representative, or a Bogomolny bound; the framework has the topological charge $Ϙ_m$ but only a singular, infinite-energy configuration to carry it, and its free scalar sector provides no potential in which a Bogomolny square can be completed. The absence is stated as a gap, and no configuration is called stable.
- **What is left open.** The exact placement of the factor $i$ in the Euclidean continuation of the framework's non-abelian curvature; whether a scalar potential can be constructed inside the framework so that a finite-energy topological configuration exists; and whether the zero-divisor structure of $\mathbb{B}_{\Phi}$, which the parent flagged, plays any role in the instanton sector. A fourth item is the axial anomaly: the topological density derived here is the object that appears in it, and the chiral-fermion article names this article as its natural home, but the anomaly itself — its coefficient, its relation to the $\theta$-angle — is a separate subject and is not treated here. None of the items was needed for the results above, and none is closed here.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb R}\mathbb{H}$ | The biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$, $\vec e_x \vec e_y=\vec e_z$ |
| $i$ | Scalar imaginary, $i^2=-1$, central |
| $\mathbb{B}_{\Phi}$ | Material sector, anti-Hermitian, one negative direction |
| $\mathbb{B}_{\Psi}$ | Informational sector, Hermitian, one positive direction |
| $\mathbb{B}_{H}$ | Real-quaternion subspace, the Euclidean slice |
| $\mathbb{B}_{C}$ | Complex scalar subspace, $\mathrm{span}_{\mathbb R}\{e_t,ie_t\}$ |
| $\tilde\nabla_\Phi,(\tilde\nabla_\Phi)^{\natural}$ | Biquaternionic gradient and its quaternion conjugate; one operator in both charts, the rotation moving $Q_t$ alone |
| $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ | The d'Alembertian; hyperbolic on $Q_t=i q'_t$, elliptic on $Q_t=\tau$ |
| $\star$ | Hodge star on two-forms; $\star^2=+1$ Euclidean, $-1$ Lorentzian |
| $\tilde{F}=i\vec E-\vec B$ | Abelian field-strength biquaternion |
| $F_{\imath\jmath}$ | Field-strength components (abelian in the Maxwell sections, non-abelian in the connection section) |
| $I_1=\vec E^2-\vec B^2,\ I_2=\vec E\cdot\vec B$ | The two field-strength invariants |
| $\langle\tilde{F}\rangle_{\natural}=\tilde{F}\tilde{F}^{\natural}=-(I_1+2iI_2)$ | The biquaternion norm |
| $\mathcal{A}_{\imath}=\sum_a\mathcal{A}_{\imath a}\vec e_a$ | Non-abelian connection, $\mathfrak{su}(2)=\operatorname{span}_{\mathbb R}\{\vec e_x,\vec e_y,\vec e_z\}$ |
| $\mathcal{F}=\tfrac12\sum_{\imath,\jmath} F_{\imath\jmath}\bar{e}_{\imath} e_{\jmath}$ | Biquaternion representative of the non-abelian curvature |
| $T_a=\tfrac12 \vec e_a$ | $\mathfrak{su}(2)$ generators, $[T_a,T_b]=\sum_c\epsilon_{abc}T_c$ |
| $D_{\imath}$ | Covariant derivative |
| $\mathrm{tr}$ | Matrix trace on the group factor |
| $\mathrm{S}$ | Scalar part of an element; the reading of a biquaternion product |
| $q_{\mathrm{top}}=\tfrac14\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}\mathrm{tr}(F_{\imath\jmath}F_{\rho\sigma})$ | Topological density |
| $J_{\mathrm{CS},\imath}=\sum_{\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}A_{\jmath} F_{\rho\sigma}$ | Abelian Chern–Simons current |
| $\Omega_{\mathrm{CS}}$ | Chern–Simons three-form, $d\Omega_{\mathrm{CS}}=\mathrm{tr}(F\wedge F)$ |
| $Ϙ$ | Topological (instanton) charge, $Ϙ\in\mathbb Z$ |
| $Ϙ_m\propto\oint_{S^2}\vec B\cdot d\vec A$ | Magnetic (topological) charge |
| $\epsilon_{\imath\jmath\rho\sigma}$ | Totally antisymmetric symbol, $\epsilon_{0123}=+1$ |
| $g,\ \kappa=2\pi q$ | Connection coupling and the parent's coupling convention |
| $\rho$ | Instanton radius (a modulus) |
| $a$ | Adjoint index of $\mathrm{SU}(2)$, written low; every contraction over it is an explicit sum |

## Further Reading

- [Non-Abelian Connections in Biquaternionic Form](non-abelian-connections-in-biquaternionic-form.html) — the connection, curvature, local transformation and invariant density used throughout the non-abelian sections.
- [The Covariant Derivative and Connection in Biquaternionic Form](the-covariant-derivative-and-connection-in-biquaternionic-form.html) — the covariant derivative $D_{\imath}$ and the connection.
- [The Field-Strength Biquaternion and Its Invariants](the-field-strength-biquaternion-and-its-invariants.html) — the abelian field strength, the invariants $I_1,I_2$ and the biquaternion norm $\langle\tilde{F}\rangle_{\natural}$.
- [The Skyrme Model and the Topological Baryon in Biquaternionic Form](the-skyrme-model-and-the-topological-baryon-in-biquaternionic-form.html) — the same $\pi_3$ read as the baryon winding on the unit real quaternions $\mathbb{H}^1_{\mathbb{B}}\cong S^3$.
- [Interpretation of the Wick Rotation in the Biquaternion Universe](interpretation-of-the-wick-rotation-in-the-biquaternion-universe.html) — the identification $\mathbb{B}_{\Phi}\leftrightarrow\mathbb{B}_{H}$ and the Euclidean slice.
- [The Euclidean Topology of the Biquaternion Algebra](../articles_maths/the-euclidean-topology-of-the-biquaternion-algebra.html), [The Biquaternion Group of Invertibles as a Topological Group](../articles_maths/the-biquaternion-group-of-invertibles-as-a-topological-group.html) and [The Topology of the Zero-Divisor Cone](../articles_maths/the-topology-of-the-zero-divisor-cone.html) — the contractibility of $\mathbb{B}$, the group of invertibles and the N-null cone.
- [Maxwell's Equations in the Biquaternionic Formulation](maxwells-equations-in-the-biquaternionic-formulation.html) — the field equation and the Riemann–Silberstein structure of the abelian sector.
- [The Minimal coupling in Biquaternionic Form](the-minimal-coupling-in-biquaternionic-form.html) — the central $\mathrm{U}(1)$ and the local structure.
- [Exercise: The Electromagnetic Energy–Momentum Tensor](exercise-the-electromagnetic-energy-momentum-tensor.html) — the rank-two limitation of a single biquaternion.
- [Four-Vectors and the Interval](four-vectors-and-the-interval.html) — the sector in which the $\mathrm{SU}(2)$ factor and the Lorentzian star live.
- [States, Observables and the Born Weight](states-observables-and-the-born-weight.html) — the complementary sector.
- [Curved Spacetime and the Biquaternion Framework](curved-spacetime-and-the-biquaternion-framework.html) — the gravitational background that the topological charge is independent of.

The three papers the subject rests on.

- A. A. Belavin, A. M. Polyakov, A. S. Schwarz and Yu. S. Tyupkin, "Pseudoparticle Solutions of the Yang–Mills Equations," *Physics Letters B* **59** (1975) 85–87, the BPST instanton.
- E. B. Bogomolny, "Stability of Classical Solutions," *Soviet Journal of Nuclear Physics* **24** (1976) 449, the bound.
- S. Coleman, *Aspects of Symmetry*, Chapter 7, for the topological charge and its consequences.
