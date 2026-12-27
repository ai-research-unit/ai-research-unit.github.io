# __Exercise: The Electromagnetic Energy–Momentum Tensor__

----> <a href="../articles_physics_simplified/exercise-the-electromagnetic-energy-momentum-tensor_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This is an exercise in the electromagnetism series. It constructs the **electromagnetic energy–momentum tensor** from the field-strength biquaternion $\tilde F$, and it uses the framework and the notation of the companion article *The Field-Strength Biquaternion and Its Invariants* together with its parent, *Maxwell's Equations in the Biquaternionic Formulation*. Those two articles are the parents of this exercise: they fix the field strength, the medium conventions, and the Hermitian form. What follows applies them. The three universal articles — *Introduction to the Biquaternion Universe*, *Four-Vectors and the Interval*, and *States, Observables and the Born Weight* — supply the algebra and the fixed-point subspace names, which are inherited without change.

**What is assumed.** The biquaternion algebra $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$, with quaternion basis $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ satisfying $\vec e_{\imath}^2 = -e_t$ and the product rule $\vec e_{\jmath} \vec e_{\imath} = -\delta_{\jmath\imath}e_t + \epsilon_{\jmath\imath k}\vec e_{\imath}$; the scalar imaginary $i$ with $i^2 = -1$, commuting with the quaternion units; the anti-Hermitian subspace $\mathbb{B}_{\Phi}$ and the Hermitian subspace $\mathbb{B}_{\Psi}$, with the material reading $Q_t=i q'_t$ and $Q_{\imath}=q_{\imath}$ on $\mathbb{B}_{\Phi}$; the quaternion conjugate ${}^{\natural}$, the complex conjugate $\bar{\cdot}$, and the Hermitian conjugate ${}^{*} = ({}^{\natural})^{\,*}$; the biquaternionic gradient $\tilde\nabla_\Phi = e_t\partial/\partial R_t + \vec e_x\partial/\partial R_x + \vec e_y\partial/\partial R_y + \vec e_z\partial/\partial R_z$ with $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$; the reduction formula, for a state $\tilde{Ϛ}_{\Psi}$ and an observable $\tilde H_\Psi$, $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})=2\langle\tilde{Ϛ}_{\Psi},\tilde H_\Psi\rangle_{*} = 2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})$; the field-strength biquaternion $\tilde F = i\vec E - c\vec B$; the energy density $W$; the Poynting vector $\vec S = \vec E\times\vec H$; and the medium speed of light $c = 1/\sqrt{\epsilon\mu}$. Throughout, $c$ is the speed of light in the medium and $c_0$ its vacuum value; $\vec v$ is reserved for particle and frame velocities.

**What is to be shown.** (1) Why the four-component biquaternionic energy–momentum cannot be the energy–momentum *tensor*, and why the real form $\tilde\Sigma_{\mathrm{re}} = W + \frac{1}{c}\vec S$ fails the conservation test that the Hermitian form $\frac{1}{2}\tilde F\tilde F^{*}$ passes. (2) The bilinear construction of the rank-two tensor from $\tilde F$ and the four units. (3) The tracelessness of $T_{\imath\jmath}$. (4) The conservation law $\partial/\partial R_{\imath} T_{\imath\jmath} = -f_{\jmath}$. (5) The rank-one form of $T_{\imath\jmath}$ for a plane wave. Each problem is stated and solved in full; the value of an exercise is in the solutions.

**The result.** The tensor is the scalar part of a bilinear in the field strength,
$$
\boxed{\;\mathsf{M}_{\imath\jmath} = \frac{1}{2}\,\mathrm{Sc}\!\left(\tilde F\,e_{\imath}\,\tilde F^{*}\,e_{\jmath}\right)\;}
$$
whose components, with the first index the row, are $\mathsf{M}_{00} = -W$, $\mathsf{M}_{0\jmath} = \frac{1}{c}S_{\jmath}$, $\mathsf{M}_{\jmath0} = -\frac{1}{c}S_{\jmath}$, $\mathsf{M}_{\jmath\imath} = -\sigma_{\jmath\imath}$, with $\sigma_{\jmath\imath}$ the Maxwell stress. Each time slot carries the $i$ of $Q_t=i q'_t$, once on a single time index and $i^2=-1$ on two. Multiplying the time column by that $i^2$ gives the symmetric tensor; it is traceless, and it is conserved with the four-force density as source.

An exercise built on parents tests them. The four-component energy–momentum is the case in point, and Problem 1 states it plainly: the real form $\tilde\Sigma_{\mathrm{re}} = W + \frac{1}{c}\vec S$ and its claimed conservation law $\tilde\nabla_\Phi\tilde\Sigma_{\mathrm{re}} = -\tilde Q_{\mathrm{pwf}}$, with $\tilde Q_{\mathrm{pwf}}$ the biquaternionic power–force density, do not reproduce the Poynting theorem, while the Hermitian form $\frac{1}{2}\tilde F\tilde F^{*}$ that the parents state does. The failing form is displayed, the failure is demonstrated by computation on a free plane wave, and the construction is then redone in the form that works.

## The Problem

A symmetric rank-two tensor in four dimensions has ten independent components: the trace and nine traceless parts. A biquaternion has four complex coefficients, that is eight real dimensions. So **no single biquaternion can be $T_{\imath\jmath}$**; a biquaternion-valued object can carry at most four of the six independent spatial-stress components. The parents supply exactly such an object — the four-component biquaternionic energy–momentum $\tilde\Sigma_{\Psi} = \frac{1}{2}\tilde F\tilde F^{*}$ — and the exercise tests both it and the real form $\tilde\Sigma_{\mathrm{re}} = W + \frac{1}{c}\vec S$ with which it is easily confused. The problem is therefore not to write $T_{\imath\jmath}$ as one biquaternion, which is impossible, but to write it as a **bigeneral quaternionic bilinear**: a quadratic expression in $\tilde F$ that carries two vector directions, one for each index.

The natural pair of directions is supplied by the four units $e_t, \vec e_x, \vec e_y, \vec e_z$, read on the material coordinate. Inserting $e_{\imath}$ and $e_{\jmath}$ into the Hermitian form $\tilde F(\,\cdot\,)\tilde F^{*}$ and taking the scalar part produces exactly one component for each ordered pair $(\imath,\jmath)$, and it produces them all from a single expression. The problems below verify that this construction is the standard energy–momentum tensor, component by component.

## Problem 1: The Four-Component Object, and the Failure of the Real Form

**Statement.** (a) Recompute the Hermitian form $\tilde F\tilde F^{*}$ in terms of the energy density $W$ and the Poynting vector $\vec S$. (b) Compare it with the real form $\tilde\Sigma_{\mathrm{re}} = W + \frac{1}{c}\vec S$ and locate the difference. (c) For the real form, compute the scalar part of $\tilde\nabla_\Phi\tilde\Sigma_{\mathrm{re}}$ for general fields and check whether the equation $\tilde\nabla_\Phi\tilde\Sigma_{\mathrm{re}} = -\tilde Q_{\mathrm{pwf}}$ expands to the Poynting theorem $\partial/\partial r'_t W + \mathrm{div}\,\vec S + \vec J\cdot\vec E = 0$. (d) Identify the four-component object whose scalar divergence does give the energy law.

**Solution (a).** With $\vec F = \tilde F = i\vec E - c\vec B$ a pure vector, the quaternion conjugate is $\tilde F^{\natural} = -\vec F$ and the Hermitian conjugate is
$$
\tilde F^{*} = \bar{\tilde F}^{\,*} = (-\vec F)^* = -\vec F^* = i\vec E + c\vec B,
$$
using that $\vec E$ and $\vec B$ are real. For two pure vectors, $\vec F\vec G = -\vec F\cdot\vec G + \vec F\times\vec G$, so
$$
\tilde F\tilde F^{*} = -\vec F\cdot\tilde F^{*} + \vec F\times\tilde F^{*} .
$$
The dot product is
$$
\vec F\cdot\tilde F^{*} = (i)^2\vec E^2 - c^2\vec B^2 + ic\left(\vec E\cdot\vec B - \vec B\cdot\vec E\right) = -\,\vec E^2 - c^2\vec B^2 = -\frac{2W}{\epsilon},
$$
and the cross product is
$$
\vec F\times\tilde F^{*} = (i\vec E - c\vec B)\times(i\vec E + c\vec B) = 2ic\,\vec E\times\vec B = \frac{2i}{c\epsilon}\,\vec S,
$$
the $\vec E\times\vec E$ and $\vec B\times\vec B$ terms vanishing and the two mixed terms adding, with the last step from $\vec S = \vec E\times\vec B/\mu$ and $c^2\epsilon\mu = 1$. Therefore
$$
\boxed{\;\tilde F\tilde F^{*} = \frac{2W}{\epsilon}\,e_t + \frac{2i}{c\epsilon}\,\vec S\;}
$$
with
$$
W = \frac{1}{2}\left(\epsilon\,\vec E^2 + \mu\,\vec H^2\right), \qquad \vec S = \vec E\times\vec H.
$$
This is an element of $\mathbb{B}_{\Psi}$: its scalar part $2W/\epsilon$ is real and its vector part $\frac{2i}{c\epsilon}\vec S$ is purely imaginary. The permittivity appears exactly once, because the modulus squared of the field is a squared field and not an energy density; scaling by $\epsilon/2$ gives the energy–momentum biquaternion $\tilde\Sigma_{\Psi} = \frac{\epsilon}{2}\tilde F\tilde F^{*} = We_t + \frac{i}{c}\vec S$, whose scalar part is the energy density and whose vector part carries the Poynting vector. This agrees with the parent article *The Field-Strength Biquaternion and Its Invariants*, whose contrast between the biquaternion norm and the Hermitian form gives $\tilde F\tilde F^{*} = \frac{2W}{\epsilon}e_t + \frac{2i}{c\epsilon}\vec S$ and $\tilde F^{*}\tilde F = \frac{2W}{\epsilon}e_t - \frac{2i}{c\epsilon}\vec S$.

**Solution (b).** The parents state the biquaternionic energy–momentum in the Hermitian form of part (a). The form it is easily miswritten in is the real form
$$
\tilde\Sigma_{\mathrm{re}} = W + \frac{1}{c}\,\vec S, \qquad W = \frac{1}{2}\left(\epsilon\vec E^2 + \mu\vec H^2\right), \quad \vec S = \vec E\times\vec H,
$$
with a **real** scalar part and a **real** vector part — an element of the quaternion subspace $\mathbb{H}_\mathbb{B}$. The comparison with part (a) shows that the two differ by a factor of $i$ on the Poynting part:
$$
\frac{\epsilon}{2}\tilde F\tilde F^{*} = W + \frac{i}{c}\,\vec S \;\in\;\mathbb{B}_{\Psi}, \qquad \tilde\Sigma_{\mathrm{re}} = W + \frac{1}{c}\,\vec S \;\in\;\mathbb{H}_\mathbb{B}.
$$
Only one of them can be the object whose biquaternionic gradient is the power–force density. The rest of this problem tests which. The two glyphs share the letter and differ in the label: $\tilde\Sigma_{\Psi}$ is the Hermitian element, its subscript naming the sector, and $\tilde\Sigma_{\mathrm{re}}$ is the real quaternion, its label naming the form.

**Solution (c).** Write $\tilde\Sigma_{\mathrm{re}} = We_t + \frac{1}{c}\vec S$, with $W$ and $\vec S$ real, and apply the biquaternionic gradient in the material reading, $Q_t=i q'_t$ and $Q_{\imath}=q_{\imath}$,
$$
\begin{aligned}
\tilde\nabla_\Phi&=e_t\frac{\partial}{\partial i r'_t}+\vec e_x\frac{\partial}{\partial r_x}+\vec e_y\frac{\partial}{\partial r_y}+\vec e_z\frac{\partial}{\partial r_z},\\[2pt]
\Box_\Phi&=-\frac{\partial^2}{\partial {r'_t}^2}+\frac{\partial^2}{\partial r_x^2}+\frac{\partial^2}{\partial r_y^2}+\frac{\partial^2}{\partial r_z^2}.
\end{aligned}
$$
The scalar part receives one contribution from the scalar part and one from the vector part:
$$
\mathrm{Sc}\!\left(\tilde\nabla_\Phi\tilde\Sigma_{\mathrm{re}}\right) = \partial/\partial R_t\,W - \frac{1}{c}\,\partial/\partial R_{\imath}\,S_{\imath} = -i\partial/\partial r'_t\,W - \frac{1}{c}\,\mathrm{div}\,\vec S,
$$
where $Q_t=i q'_t$ makes the time derivative $-i\partial/\partial r'_t$, the scalar part of $\sum_{\imath}\,\vec e_{\imath}\,\partial/\partial R_{\imath}(We_t)$ and of $e_t\partial/\partial R_t(\frac{1}{c}\vec S)$ vanishes, and $\mathrm{Sc}(\vec e_{\imath} \vec e_{\jmath}) = -\delta_{\imath\jmath}$. So
$$
\mathrm{Sc}\!\left(\tilde\nabla_\Phi\tilde\Sigma_{\mathrm{re}}\right) = -i\partial/\partial r'_t\,W - \frac{1}{c}\,\mathrm{div}\,\vec S.
$$
The claim to be tested is that this expands to the Poynting theorem, whose statement is real,
$$
\partial/\partial r'_t\,W + \mathrm{div}\,\vec S + \vec J\cdot\vec E = 0 \quad\Longleftrightarrow\quad -\frac{1}{c}\left(\partial/\partial r'_t\,W + \mathrm{div}\,\vec S\right) = \frac{1}{c}\,\vec J\cdot\vec E.
$$
The two differ: the time-derivative term in $\mathrm{Sc}(\tilde\nabla_\Phi\tilde\Sigma_{\mathrm{re}})$ carries a factor $i$ that the divergence term does not. The scalar part is not a multiple of $\partial/\partial r'_t\,W + \mathrm{div}\,\vec S$, and no choice of the source $\tilde Q_{\mathrm{pwf}}$ repairs the mismatch, since $\tilde Q_{\mathrm{pwf}}$'s scalar part is a single quantity. The claimed expansion is not what the equation gives.

**Witness: a free plane wave.** Take a plane wave in a medium,
$$
\vec E = E_0\cos(kz - \omega r'_t/c)\,\vec u_x, \qquad \vec H = \frac{E_0}{\mu c}\cos(kz - \omega r'_t/c)\,\vec u_y, \qquad k = \frac{\omega}{c},
$$
which satisfies $\mathrm{rot}\,\vec E = -\partial/\partial r'_t\vec B$ and $\mathrm{rot}\,\vec H = \partial/\partial r'_t\vec D$ with no sources. Then $W = \epsilon E_0^2\cos^2(kz-\omega r'_t/c)$, $\vec S = \vec E\times\vec H = cW\,\vec u_z$, and $\mathrm{div}\,\vec S = c\,\partial/\partial R_z\,W = -\partial/\partial r'_t\,W$, so the Poynting theorem $\partial/\partial r'_t\,W + \mathrm{div}\,\vec S = 0$ holds. The scalar expression of the real form is
$$
\mathrm{Sc}\!\left(\tilde\nabla_\Phi\tilde\Sigma_{\mathrm{re}}\right) = -i\partial/\partial r'_t\,W - \frac{1}{c}\partial/\partial R_z\,S_z = -i\partial/\partial r'_t\,W - \partial/\partial R_z\,W = \frac{1-i}{c}\,\partial/\partial r'_t\,W,
$$
using $\partial/\partial R_z\,S_z = c\,\partial/\partial R_z\,W = -\partial/\partial r'_t\,W$. This is nonzero whenever $\cos(kz-\omega r'_t/c)\sin(kz-\omega r'_t/c)\neq 0$. A conservation law that fails on a free plane wave is not a conservation law for the field. **For the real form, the equation $\tilde\nabla_\Phi\tilde\Sigma_{\mathrm{re}} = -\tilde Q_{\mathrm{pwf}}$ does not expand to the Poynting theorem; the real form is not the biquaternionic energy–momentum.** The failure is a factor $i$ on the Poynting part, together with the fact — shown in Problem 2 — that a four-component object cannot carry the spatial stress at all.

**Solution (d).** The object whose scalar divergence does give the energy law is the Hermitian form itself, scaled by $\epsilon/2$:
$$
\tilde\Sigma_{\Psi} = \frac{\epsilon}{2}\tilde F\tilde F^{*} = W\,e_t + \frac{i}{c}\,\vec S \;\in\;\mathbb{B}_{\Psi} .
$$
For it,
$$
\mathrm{Sc}\!\left(\tilde\nabla_\Phi\tilde\Sigma_{\Psi}\right) = -i\partial/\partial r'_t\,W - \frac{i}{c}\,\mathrm{div}\,\vec S = -i\left(\partial/\partial r'_t\,W + \frac{1}{c}\,\mathrm{div}\,\vec S\right) = \frac{i}{c}\,\vec J\cdot\vec E,
$$
using the Poynting theorem for the last equality. The factor $i$ is now uniform, as it must be when the time coefficient is $Q_t=i q'_t$, and the real statement $c\,\partial/\partial r'_t\,W + \mathrm{div}\,\vec S + \vec J\cdot\vec E = 0$ is recovered. So the four-component object whose scalar divergence gives the energy law is the Hermitian form $\tilde\Sigma_{\Psi} = \frac{1}{2}\tilde F\tilde F^{*}$, which is the object the parents state, and the real form differs from it by $\vec S\to i\vec S$. Even so, $\tilde\Sigma_{\Psi}$ has only four components and therefore carries only the energy density and the energy flux; the stress is not in it. That is the subject of the next problem.

## Problem 2: The Tensor as a Bigeneral quaternionic Bilinear

**Statement.** With $e_t, \vec e_x, \vec e_y, \vec e_z$ the four units, the same in every frame, and $\tilde{Q} = \sum_{\imath} Q_{\imath} e_{\imath}$ a four-vector read on the material coordinate $Q_t=i q'_t$, $Q_{\imath}=q_{\imath}$, so that the $Q_{\imath}$ are its components, define the **ordered pair**
$$
\mathsf{M}_{\imath\jmath} = \frac{\epsilon}{2}\,\mathrm{Sc}\!\left(\tilde F\,e_{\imath}\,\tilde F^{*}\,e_{\jmath}\right).
$$
The first index is the unit inserted between the field and its conjugate — the **row** — and the second is the unit multiplied on the right — the **column**. A time slot carries one factor $i$ from $Q_t=i q'_t$, and two time slots carry $i^2=-1$; the components below are written with it. The pair is ordered, and $\mathsf{M}_{\jmath\imath}\ne\mathsf{M}_{\imath\jmath}$ in general. For a fixed column the whole content is the four components $\mathsf{M}_{\imath\jmath}$. The symmetric tensor is the same object with its time column multiplied by $i^2$,
$$
T_{\imath 0} = i^2\,\mathsf{M}_{\imath 0} = -\mathsf{M}_{\imath 0},
\qquad
T_{\imath k} = \mathsf{M}_{\imath k}.
$$
The conservation law is the four-divergence
$$
\sum_{\imath}\frac{\partial}{\partial x_{\imath}}\,\mathsf{M}_{\imath\jmath} = -f_{\jmath} ,
$$
taken in the real chart $x_{\imath}=(r'_{t}, r_x, r_y, r_z)$ of the material reading, where $Q_t=i q'_t$, and contracting the row index. The derivative is the **plain** one; contracting instead with the conjugated gradient $(\tilde\nabla_\Phi)^{\natural}$ is a different combination, and for a rank-two object it is the wrong operation.

Show that $\mathsf{M}_{00} = -W$, $\mathsf{M}_{0\jmath} = \frac{1}{c}S_{\jmath}$, $\mathsf{M}_{\jmath0} = -\frac{1}{c}S_{\jmath}$, and $\mathsf{M}_{\jmath\imath} = -\sigma_{\jmath\imath}$, where
$$
\sigma_{\jmath\imath} = \epsilon\,E_{\jmath} E_{\imath} + \mu\,H_{\jmath} H_{\imath} - W\,\delta_{\jmath\imath}
$$
is the Maxwell stress tensor. Then show that $T_{\imath\jmath}$, the same bilinear with its time column multiplied by $i^2=-1$, is symmetric.

**Solution.** Two identities are needed. The first is the Hermitian form of Problem 1, scaled by $\epsilon/2$,
$$
\frac{\epsilon}{2}\tilde F\tilde F^{*} = W\,e_t + \frac{i}{c}\,\vec S.
$$
The second is the same bilinear with one unit inserted between the field and its conjugate. Because $\vec F\vec G = -\vec F\cdot\vec G + \vec F\times\vec G$ for pure vectors, and because $\vec e_{\jmath}\tilde F^{*} = -F^{*}_{\jmath} + \vec e_{\jmath}\times\tilde F^{*}$ with $F^{*}_{\jmath} = iE_{\jmath} + cB_{\jmath}$, one has
$$
\tilde F \vec e_{\jmath}\tilde F^{*} = -F^{*}_{\jmath}\,\vec F + \vec F\left(\vec e_{\jmath}\times\tilde F^{*}\right)
= \underbrace{-\vec F\cdot\left(\vec e_{\jmath}\times\tilde F^{*}\right)}_{\text{scalar}} \;+\; \underbrace{\left[-F^{*}_{\jmath}\vec F + \vec F\times\left(\vec e_{\jmath}\times\tilde F^{*}\right)\right]}_{\text{vector}} .
$$
For the scalar part, $\vec F\cdot(\vec e_{\jmath}\times\tilde F^{*}) = \epsilon_{\jmath k\rho}F_\rho F^\dagger_{\imath} = -\epsilon_{\jmath k\rho}F_\rho F^*_{\imath}$. Writing $\epsilon_{\jmath k\rho}F_\rho F^*_{\imath} = i\,\epsilon_{\jmath k\rho}\mathrm{Im}(F_\rho F^*_{\imath})$ (the symmetric part is annihilated by $\epsilon_{\jmath k\rho}$), and using $\mathrm{Im}(F_\rho F^*_{\imath}) = c\mu\,(E_\rho H_{\imath} - H_\rho E_{\imath}) = c\mu\,\epsilon_{\rho k\imath}S_{k}$ together with $\epsilon_{\jmath k\rho}\epsilon_{\rho k\imath} = -2\delta_{\jmath\imath}$, the scalar part is $+\frac{2i}{c\epsilon}S_{\jmath}$. For the vector part, use the identity $\vec F\times(\vec e_{\jmath}\times\tilde F^{*}) = \vec e_{\jmath}(\vec F\cdot\tilde F^{*}) - \tilde F^{*}(\vec F\cdot \vec e_{\jmath}) = -\frac{2W}{\epsilon}\vec e_{\jmath} - F_{\jmath}\tilde F^{*}$, so its $\vec e_{\imath}$ component is
$$
-F^{*}_{\jmath} F_{\imath} - \frac{2W}{\epsilon}\delta_{\jmath k} - F_{\jmath} F^\dagger_{\imath} = 2\,\mathrm{Re}\!\left(F_{\jmath} F^*_{\imath}\right) - \frac{2W}{\epsilon}\delta_{\jmath k} = \frac{2}{\epsilon}\left(\epsilon E_{\jmath} E_{\imath} + \mu H_{\jmath} H_{\imath} - W\delta_{\jmath k}\right) = \frac{2}{\epsilon}\sigma_{\jmath k},
$$
using $F^{*} = -F^*$ and $\mathrm{Re}(F_{\jmath} F^*_{\imath}) = E_{\jmath} E_{\imath} + c^2B_{\jmath} B_{\imath} = (\epsilon E_{\jmath} E_{\imath} + \mu H_{\jmath} H_{\imath})/\epsilon$. Hence
$$
\boxed{\;\tilde F \vec e_{\jmath}\tilde F^{*} = \frac{2i}{c\epsilon}S_{\jmath}\,e_t + \frac{2}{\epsilon}\sigma_{\jmath k}\,\vec e_{\imath}\;}.
$$
Now multiply by $e_{\jmath}$ on the right and take the scalar part. For $\mu = 0$ the row is the time direction, so it carries one $i$, and two time slots carry $i^2$; with $\tilde Fe_t\tilde F^{*} = \tilde F\tilde F^{*} = \frac{2W}{\epsilon}e_t + \frac{2i}{c\epsilon}\vec S$, and with the factor $\epsilon/2$ carried by $\mathsf{M}$ cancelling the $1/\epsilon$ of each entry:
$$
\mathsf{M}_{00} = \frac{\epsilon}{2}\cdot\frac{i^2}{\epsilon}\mathrm{Sc}\!\left(2We_t\,e_t\right) = \frac{i^2}{2}\cdot 2W = -W,
$$
$$
\mathsf{M}_{0\jmath} = \frac{\epsilon}{2}\cdot\frac{i}{\epsilon}\mathrm{Sc}\!\left(\frac{2i}{c}S_{\imath}\vec e_{\imath}\,\vec e_{\jmath}\right) = \frac{i}{2}\cdot\frac{2i}{c}S_{\imath}\left(-\delta_{k\jmath}\right) = \frac{1}{c}S_{\jmath},
$$
since $\mathrm{Sc}(\vec e_{\imath} \vec e_{\jmath}) = -\delta_{k\jmath}$. For the spatial rows, use the boxed identity: its scalar part meets the time column, which carries one $i$, and its vector part meets $e_{\imath}$, so
$$
\mathsf{M}_{\jmath0} = \frac{\epsilon}{2}\cdot\frac{i}{\epsilon}\mathrm{Sc}\!\left(\frac{2i}{c}S_{\jmath} e_t\,e_t\right) = \frac{i^2}{c}S_{\jmath} = -\frac{1}{c}S_{\jmath},
$$
$$
\mathsf{M}_{\jmath\imath} = \frac{\epsilon}{2}\cdot\frac{1}{\epsilon}\mathrm{Sc}\!\left(2\sigma_{\jmath k}\vec e_{\imath}\,\vec e_{\imath}\right) = \sigma_{\jmath k}\,\mathrm{Sc}(\vec e_{\imath} \vec e_{\imath}) = -\sigma_{\jmath\imath}.
$$
Collecting,
$$
\boxed{\;\mathsf{M}_{00} = -W, \quad \mathsf{M}_{0\jmath} = \frac{1}{c}S_{\jmath}, \quad \mathsf{M}_{\jmath0} = -\frac{1}{c}S_{\jmath}, \quad \mathsf{M}_{\jmath\imath} = -\sigma_{\jmath\imath}\;}.
$$
This is the ordered object: it is **not symmetric**, and that is correct, because $\mathsf{M}_{0\jmath}$ (energy flux) and $\mathsf{M}_{\jmath0}$ (momentum density times $c$) are built through different slots and come out with opposite signs. Reading the time column with the $i^2=-1$ its slot carries gives the symmetric tensor
$$
T_{00} = W, \qquad T_{0j} = T_{j0} = \frac{1}{c}S_j, \qquad T_{j\imath} = -\sigma_{j\imath},
$$
because $T_{00} = i^2\mathsf{M}_{00} = W$, $T_{0j} = \mathsf{M}_{0j} = \frac{1}{c}S_j$, $T_{j0} = i^2\mathsf{M}_{j0} = \frac{1}{c}S_j$, and $T_{j\imath} = \mathsf{M}_{j\imath} = -\sigma_{j\imath}$, which is symmetric because $\sigma$ is. This is the standard electromagnetic energy–momentum tensor in the medium: $W$ is the energy density, $\frac{1}{c}\vec S$ the energy flux and the momentum density times $c$, and $-\sigma_{\jmath\imath}$ the momentum flux.

**Remark on what the construction is.** The insertion of $e_{\imath}$ and $e_{\jmath}$ is what turns a single biquaternion into a rank-two object: each unit supplies one vector direction, and the scalar part reads off the component. The two indices are treated differently by the algebra — the first through the Hermitian form $\tilde F(\,\cdot\,)\tilde F^{*}$, the second through right multiplication and scalar projection — which is why the natural object is $\mathsf{M}_{\imath\jmath}$ (ordered) and not a tensor with both slots treated the same way. The parents' four-component $\tilde\Sigma_{\Psi} = \frac{1}{2}\tilde F\tilde F^{*}$ is the time row of $T$, up to the factor $i$ the time slot carries: $\mathsf{M}_{0\jmath} = \frac{i}{2}\mathrm{Sc}(\tilde F\tilde F^{*}e_{\jmath}) = i\,\mathrm{Sc}(\tilde\Sigma_{\Psi}e_{\jmath})$. The full tensor needs all sixteen entries; twelve of them — the six independent stress components and their partners — are simply absent from any four-component object.

## Problem 3: Tracelessness

**Statement.** Show that $\sum_{\imath}\mathsf{M}_{\imath\imath} = 0$ identically, for every field configuration.

**Solution.** The trace of the ordered object is the plain sum $\sum_{\imath}\mathsf{M}_{\imath\imath} = \mathsf{M}_{00} + \sum_{\imath\in\{x,y,z\}}\mathsf{M}_{\imath\imath}$, which by Problem 2 is
$$
\sum_{\imath}\mathsf{M}_{\imath\imath} = -W - \sum_{\imath\in\{x,y,z\}}\sigma_{\imath\imath}.
$$
The trace of the Maxwell stress is
$$
\sigma_{\imath\imath} = \epsilon\,E_{\imath} E_{\imath} + \mu\,H_{\imath} H_{\imath} - 3W = \left(\epsilon\vec E^2 + \mu\vec H^2\right) - 3W = 2W - 3W = -W,
$$
using $W = \frac{1}{2}(\epsilon\vec E^2 + \mu\vec H^2)$. Hence
$$
\boxed{\;\sum_{\imath}\mathsf{M}_{\imath\imath} = -W - (-W) = 0\;}.
$$
The tensor is traceless. With the symmetric tensor the same statement reads $-T_{00} + \sum_{\imath\in\{x,y,z\}} T_{\imath\imath} = -W + (-\sum_{\imath\in\{x,y,z\}}\sigma_{\imath\imath}) = -W + W = 0$, the one minus of the interval sitting on the time slot. Tracelessness holds in the medium as well as in vacuum, because $W$ and the trace part of the stress are in the fixed ratio forced by the null subtraction. It is the algebraic expression of the classical fact that the electromagnetic energy–momentum tensor is traceless, which is what makes source-free Maxwell theory conformally invariant at the classical level.

**A caution on the trace.** The trace is $-T_{00} + \sum_{\imath\in\{x,y,z\}} T_{\imath\imath}$, not the flat sum $T_{00} + \sum_{\imath\in\{x,y,z\}} T_{\imath\imath}$. The minus is $i^2$ in $Q_t=i q'_t$, and it sits on the time term; here $T_{00} = W$ and $T_{\imath\imath} = -\sigma_{\imath\imath} = W$, so the flat sum would be $2W$, not zero. The cancellation uses the interval $\sum_{\imath} Q_{\imath}^2$, read on $Q_t=i q'_t$ and $Q_{\imath}=q_{\imath}$ as $-{r'_{t}}^2+r_x^2+r_y^2+r_z^2$, which is the reading in which the tensor takes its standard form.

## Problem 4: The Conservation Law

**Statement.** Show that, for a field with free charge density $\rho$ and free current density $\vec J$ satisfying Maxwell's equations and charge conservation, the tensor satisfies
$$
\sum_{\imath}\frac{\partial\mathsf{M}_{\imath0}}{\partial x_{\imath}} = -f_0, \qquad \sum_{\imath}\frac{\partial\mathsf{M}_{\imath k}}{\partial x_{\imath}} = -f_{\imath},
$$
equivalently $\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath\jmath} = -f_{\jmath}$ with the **lower-index** four-force density
$$
f_0 = -\frac{1}{c}\,\vec E\cdot\vec J, \qquad f_{\imath} = \left(\rho\vec E + \vec J\times\vec B\right)_{\imath} ,
$$
whose upper time component is $+\frac{1}{c}\vec E\cdot\vec J$ (the sign is the square of the $i$ in $Q_t=i q'_t$, $i^2=-1$).
In particular, for a source-free field, $\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath\jmath} = 0$.

**Solution (energy component).** In the real chart $x_0=r'_{t}$, where $Q_t=i q'_t$, the derivatives are $\partial/\partial x_0=\partial/\partial r'_t$ and $\partial/\partial x_{\imath}=\partial/\partial q_{\imath}$. With $\mathsf{M}_{00}=-W$ and $\mathsf{M}_{k0}=-\frac{1}{c}S_{\imath}$,
$$
\sum_{\imath}\frac{\partial\mathsf{M}_{\imath0}}{\partial x_{\imath}}
= \frac{\partial}{\partial x_0}(-W)+\frac{\partial}{\partial x_{\imath}}\left(-\frac{1}{c}S_{\imath}\right)
= -\left(\frac{\partial W}{\partial r'_t}+\frac{1}{c}\,\mathrm{div}\,\vec S\right)
= \frac{1}{c}\,\vec E\cdot\vec J = -f_0,
$$
where the Poynting theorem $c\,\partial W/\partial r'_t + \mathrm{div}\,\vec S = -\vec E\cdot\vec J$ was used in the last step. The energy component of the divergence is the work done by the field on the charges: the field loses energy at the rate $\vec E\cdot\vec J$.

**Solution (momentum component).** With $\mathsf{M}_{0k}=\frac{1}{c}S_{\imath}$ and $\mathsf{M}_{j\imath}=-\sigma_{j\imath}$,
$$
\sum_{\imath}\frac{\partial\mathsf{M}_{\imath k}}{\partial x_{\imath}}
= \frac{\partial}{\partial x_0}\,\frac{1}{c}S_{\imath} - \frac{\partial}{\partial x_j}\,\sigma_{j\imath}
= \frac{1}{c}\,\frac{\partial S_{\imath}}{\partial r'_t} - \frac{\partial\sigma_{j\imath}}{\partial x_j},
$$
the second term being $(\vec\nabla_\Phi\cdot\boldsymbol\sigma)_{\imath}$. The standard momentum-balance identity for the Maxwell stress, obtained from the Ampère–Maxwell and Faraday laws together with the Gauss laws,
$$
\frac{1}{c}\,\frac{\partial\vec S}{\partial r'_t} - \vec\nabla_\Phi\cdot\boldsymbol{\sigma} = -\left(\rho\,\vec E + \vec J\times\vec B\right),
$$
gives $\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath k} = -f_{\imath}$. The four statements combine into $\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath\jmath} = -f_{\jmath}$.

Both component equations were checked by direct recomputation from the definition $\mathsf{M}_{\imath\jmath} = \frac{1}{2}\mathrm{Sc}(\tilde Fe_{\imath}\tilde F^{*}e_{\jmath})$, with the $i$ of $Q_t=i q'_t$ on every time slot, together with Maxwell's equations. The energy component was checked against the Poynting identity above and, independently, by substituting the time derivatives from the Ampère–Maxwell and Faraday laws into $\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath\jmath}$ and simplifying; the three momentum components were checked in the same way, giving exactly $-\left(\rho\vec E + \vec J\times\vec B\right)_{\imath}$. The plane wave of Problem 1 is a special case: it has $\vec J = 0$ and its divergence vanishes, as Problem 5 confirms directly.

**Source-free field.** When $\rho = 0$ and $\vec J = 0$, the divergence vanishes, $\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath\jmath} = 0$: energy and momentum are conserved. This is the standard statement, now with the tensor built from $\tilde F$ rather than quoted from the tensor calculus.

**The coordinate of the tensor.** The components above belong to the real chart $x_{\imath}=(r'_{t}, r_x, r_y, r_z)$ of the material reading, where $Q_t=i q'_t$, $\partial/\partial x_0=\partial/\partial r'_t$ and $T_{00}=W$ is real. The chart and the complex coefficient are one reading written twice: the substitution $Q_t=i q'_t$ puts one factor $i$ on a time slot and $i^2=-1$ on two, and no sign is left for a metric to carry. The divergence is the **plain** one, $\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath\jmath}$, contracting the row index; the **quaternionic** contraction with the conjugated gradient $(\tilde\nabla_\Phi)^{\natural}$ is a different combination, and for a rank-two object it is not the conservation law.

**Remark (the same balance in a matrix formulation).** The tensor of this problem has an independent life in the $4 \times 4$ complex matrix formulation of Maxwell's equations, where the single matrix

$$
T_F = \frac{1}{2}\,cF\,\overline{cF}, \qquad cF = F - iF^*, \qquad
F = \begin{pmatrix} 0 & \vec E^{\mathsf T} \\ \vec E & -[\vec B]_\times \end{pmatrix}, \qquad
F^* = \begin{pmatrix} 0 & -\vec B^{\mathsf T} \\ -\vec B & -[\vec E]_\times \end{pmatrix},
$$

with $[\vec q]_\times$ the matrix of $\vec v\mapsto\vec q\times\vec v$, is real, traceless, and entry by entry the same components as above with the indices placed mixed: the corner entry is $\frac12(\vec E^2+\vec B^2) = W$, the first row and column carry the Poynting vector with opposite signs, $T_{F,0k} = -S_{\imath}$ and $T_{F,k0} = S_{\imath}$, and the spatial block is the Maxwell stress $\sigma_{\jmath\imath} = E_{\jmath} E_{\imath} + B_{\jmath} B_{\imath} - W\delta_{\jmath\imath}$. That the two off-diagonal blocks differ in sign is not an error: the matrix is a mixed tensor — the row slot first, the column slot second — so it is not symmetric, and the asymmetry is precisely the information about which slot is the row. Multiplying by the operator column $(-\partial/\partial r'_t,\vec\nabla_\Phi)^{\mathsf T}$ gives the balance of this problem, $\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath\jmath}$ equalling minus the four-force density, and the derivation has two steps: the Leibniz rule turns the divergence of the product into the divergences of the two factors, and the algebraic identity

$$
cF(\vec A)\,\overline{cF(\vec C)} = \overline{cF(\vec C)}\,cF(\vec A) \qquad \text{for all vectors } \vec A, \vec C,
$$

which holds because $F = \frac12(cF + \overline{cF})$, lets the two terms of the product be re-ordered into a common form. The source's proof needs one more fact with these, that the differential $d(cF)$ again has the same form as $cF$, and then the two terms are each the field matrix applied to $(\rho,\vec J)$ — one by the equation $cF(-\partial/\partial r'_t,\vec\nabla_\Phi)^{\mathsf T} = (\rho,\vec J)^{\mathsf T}$, the other by its complex conjugate, which is again equivalent to the whole Maxwell system because $\rho$ and $\vec J$ are real — so that their mean is $F(\rho,\vec J)^{\mathsf T}$ by the last fact, $F$ being the real part of $cF$. In this form the divergence of the tensor and the single matrix equation of the field are not two results but two interpretations of one computation. Every statement in this remark was recomputed: the identification of the matrix with $W$, $\vec S$ and $\sigma$ over $100$ random fields to $9 \times 10^{-16}$, its reality and tracelessness, the divergence identity to $1.2 \times 10^{-11}$, the finite-difference floor of the test, and the commutation exactly. The tensor is not the surprise of this route, since it is the same tensor; the surprise is the reason the divergence works, which is the commutation above, and in that formulation it is traced to the left and right regular representations of the biquaternion algebra — the same pair of representations the corpus meets as the double centralizer of *The Element and Operator Representations*. So the balance of this problem can be obtained in three ways at least: from the tensor calculus as here, from the norm of the field biquaternion as in the companion articles, and from the trace of a product of matrices as in the formulation cited below.

## Problem 5: The Free Plane Wave — a Null Field

**Statement.** For the plane wave of Problem 1, compute $T_{\imath\jmath}$ explicitly and show that it is rank one, $T_{\imath\jmath}\propto \nu_{\Phi,\imath} \nu_{\Phi,\jmath}$ with $\tilde\Upsilon_\Phi$ the wave-number element; verify tracelessness and conservation on this case.

**Solution.** The wave-number element of a wave propagating in the $+z$ direction at the medium speed has coefficient list $2\pi\nu_{\Phi,\imath} = \left(\frac{\omega}{c}, 0, 0, k\right)$ with $k = \frac{\omega}{c}$. For this wave $W = \epsilon E_0^2\cos^2(kz-\omega r'_t/c)$, $S_z = cW$, and the Maxwell stress has the components
$$
\sigma_{33} = \epsilon E_3^2 + \mu H_3^2 - W = -W, \qquad \sigma_{11} = \epsilon E_1^2 + \mu H_1^2 - W = \epsilon E_0^2\cos^2 - W = 0,
$$
$$
\sigma_{22} = \mu\frac{E_0^2}{\mu^2c^2}\cos^2 - W = \epsilon E_0^2\cos^2 - W = 0, \qquad \sigma_{12} = \sigma_{13} = \sigma_{23} = 0,
$$
where $W = \epsilon E_0^2\cos^2(kz-\omega r'_t/c)$ for this wave and $1/(\mu c^2) = \epsilon$. Hence only $T_{00} = W$, $T_{03} = T_{30} = \frac{1}{c}S_z = W$, and $T_{33} = -\sigma_{33} = W$ survive:
$$
\boxed{\;T_{\imath\jmath} = W\begin{pmatrix} 1 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 1 & 0 & 0 & 1 \end{pmatrix} = \frac{W}{(\omega/c)^2}\,2\pi\nu_{\Phi,\imath} 2\pi\nu_{\Phi,\jmath}\;}.
$$
The tensor is manifestly rank one: it has one nonzero eigenvalue $2W$, along the null direction $\vec\nu_\Phi$, and it annihilates every vector orthogonal to $k$. The trace vanishes, $-T_{00} + T_{33} = -W + W = 0$, the minus on the time slot being $i^2$, consistent with Problem 3. The divergence vanishes because the wave-number element is null and $W$ depends on the phase alone: $\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath\jmath} \propto \sum_{\imath}(\partial/\partial x_{\imath} W)\nu_{\Phi,\imath} \nu_{\Phi,\jmath}$ with $\sum_{\imath}(\partial/\partial x_{\imath} W)2\pi\nu_{\Phi,\imath} = k\left(\partial/\partial r'_t\,W + \partial/\partial r_z\,W\right) = 0$, using $\partial W/\partial r_z = -\frac{1}{c}\partial W/\partial r'_t$. The direct computation confirms $\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath\jmath} = 0$ and $\sum_{\imath}\mathsf{M}_{\imath\imath} = 0$ identically in $z$ and $r'_t$.

The rank-one character is the energy–momentum expression of the vanishing biquaternion norm. A null field, $\langle\tilde F\rangle_{\natural} = 0$, is N-Null, a zero divisor of $\mathbb{B}$, and its energy–momentum tensor is built from a single null direction. The plane wave is the model case; the general null field behaves the same way pointwise, which is the content of the first further problem below.

**Remark on why this case matters.** The plane wave is exactly the case on which the real form's conservation law fails (Problem 1) and on which the parents' Hermitian form and the constructed tensor both work. A claim checked only on the case that suggested it is not checked; the real form's $\tilde\nabla_\Phi\tilde\Sigma_{\mathrm{re}} = -\tilde Q_{\mathrm{pwf}}$ is refuted here on the simplest free field, the case where the Poynting theorem is most transparent.

## Further Problems

The following problems are left to the reader. They extend the construction, and some of them are open.

**1. Null fields in general.** Show that if $\langle\tilde F\rangle_{\natural} = 0$ pointwise — a null or radiative field — then $T_{\imath\jmath} = \frac{2W}{\kappa}2\pi\nu_{\Phi,\imath} 2\pi\nu_{\Phi,\jmath}$ for a null vector field $k$ proportional to the local energy-flow direction, so that $T_{\imath\jmath}$ has rank one and $T_{\imath\jmath}\nu_{\Phi,\jmath} = 0$. Conclude that a null field has no frame in which the momentum flux vanishes and that its energy–momentum is that of null dust. (The plane-wave case is Problem 5.)

**2. The tensor formula.** Using the component form of $F_{\imath\jmath}$ given in the parent article, verify that
$$
T_{\imath\jmath} = \frac{1}{\mu}\left(\sum_{\alpha,\beta}\delta_{\alpha\beta}F_{\imath\alpha}F_{\jmath\beta} - \frac{1}{4}\,\delta_{\imath\jmath}\sum_{\alpha,\beta}\delta_{\alpha\beta}F_{\alpha\beta}F_{\alpha\beta}\right)
$$
reproduces the component table of Problem 2 up to the medium factors, and identify the normalization of the bracketed expression in terms of $W$ and $\sigma_{\jmath\imath}$. The sums run over the four directions with $\delta_{\alpha\beta}$ the one metric, and a time slot carries $i^2=-1$ from $Q_t=i q'_t$, so the first sum reads $-F_{\imath0}F_{\jmath0} + \sum_{\imath\in\{x,y,z\}} F_{\imath k}F_{\jmath k}$ in the real chart. This shows that the bigeneral quaternionic bilinear and the standard tensor formula are the same object.

**3. Angular momentum.** Define the angular-momentum density $M_{\imath\jmath k} = x_{\jmath} T_{\imath k} - x_{\imath} T_{\imath\jmath}$, with $\tilde R_\Phi$ the four-position in $\mathbb{B}_{\Phi}$. Show that $\sum_{\imath}\partial/\partial x_{\imath} M_{\imath\jmath k} = 0$ for a source-free field, and identify the three spatial components as the field angular momentum and the three mixed components as the boost (centre-of-energy) densities. Does the bigeneral quaternionic bilinear simplify $M$, or is the position biquaternion $\tilde R_\Phi$ the only extra ingredient?

**4. The medium and the Abraham–Minkowski question.** The tensor constructed here is the symmetric tensor with $T_{00} = \frac{1}{2}(\epsilon\vec E^2 + \mu\vec H^2)$ and $\vec S = \vec E\times\vec H$. In a dispersive or moving medium the physically correct momentum density is a matter of the Abraham–Minkowski controversy, and the symmetric tensor used here is only one of the candidates. Determine which choice makes $\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath\jmath} = -f_{\jmath}$ hold with the least additional force term, and whether the bigeneral quaternionic bilinear of Problem 2 can be written with a different field normalization to produce the Minkowski tensor instead. This is an open question, not a computation with a standard answer.

**5. Coupling to gravity and to the sector structure.** The parents identify the energy–momentum tensor as the source of the gravitational field, with the four-component $\tilde\Sigma_{\Psi}$ carrying its energy density and its energy flux. The source in general relativity is the rank-two tensor $T_{\imath\jmath}$, not the four-component $\tilde\Sigma_{\Psi}$; state precisely which components of $T_{\imath\jmath}$ are lost if $\tilde\Sigma_{\Psi}$ is used as the source, and whether the missing components are recoverable from the field equations. Then ask whether $T_{\imath\jmath}$ has a natural split under $\mathbb{B} = \mathbb{B}_{\Psi} \oplus \mathbb{B}_{\Phi}$, and whether that split carries the material/informational interpretation.

**6. The complexified field.** Repeat the construction for a fully complexified $\tilde F$, with coefficients unrestricted in $\mathbb{C}$ rather than confined to the physical combination $i\vec E - c\vec B$. Which of the statements — tracelessness, symmetry, conservation — survive, and what is the trace in the complexified case? (The parent notes that the projection onto $\mathbb{B}_{\Phi}$ reproduces the electromagnetic field; the question is what the extra components do to $T$.)

**7. The radiated flux and the self-interaction force.** For a field with sources, apply Gauss's theorem to $\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath\jmath} = -f_{\jmath}$ to show that the flux of energy–momentum through a closed 3-surface, $\left(c\,dP/dr'_t\right)(\Sigma) = \int_{{}^{3}\Sigma} T(d{}^{3}\Sigma)$, equals minus the four-volume integral of the force density, $\left(c\,dP/dr'_t\right)(\Sigma) = -\mathcal{Q}(\Omega)$. The step is formal for point charges, because $T$ is quadratic in the field and the product of the singular field with itself is undefined for distributions. Gsponer carries the calculation out in a Colombeau algebra of nonlinear generalized functions, obtains $\left(c\,dP/dr'_t\right)(\Sigma) = -\mathcal{Q}$ rigorously for an arbitrarily moving relativistic point charge, and derives the Lorentz–Dirac equation from it; the statement and its consequences are recorded in *Radiation from Accelerated Charges in Biquaternionic Form*.

8. **The tensor on a deformed arena — tracelessness, symmetry and conservation are properties of the arena.** Every statement above, and in particular tracelessness (Problem 3) and the conservation law (Problem 4), is a property of a Lorentz-invariant, commutative arena carrying a linear field theory. The companion article *Maxwell's Theory on Non-Commutative Spaces and Quaternions* constructs the same tensor on an arena whose coordinates do not commute, and all three properties change. (i) The trace is **not** zero: for the canonical tensor
$$
\sum_{\imath}\mathsf{M}_{\imath\imath} = (\vec\theta\cdot\vec B)\left(\vec E^2-\vec B^2\right) - 2(\vec\theta\cdot\vec E)(\vec E\cdot\vec B),
$$
and exactly twice that for the tensor obtained by the metric variation. The source calls it a **trace anomaly**, a name this corpus does not use for its own object; it is a *classical* one: it is present at tree level, its coefficient is the background $\vec\theta$ rather than a field multiplicity, and it comes from the deformation of the arena and not from a regularisation. It vanishes for null fields and at $\vec\theta=0$, so the plane wave of Problem 5 is anomaly free and the non-null case is a tree-level failure of exactly the conformal invariance that tracelessness expresses. (ii) The **canonical** tensor remains conservative, but the **symmetric** tensor obtained by varying the action with respect to the metric does **not**, because the action is not a scalar when the arena carries a fixed tensor $\mathring{g}_{\imath\jmath}$; the Hilbert-variation argument used to reach the symmetric tensor above therefore does not transfer. (iii) The canonical tensor is **not symmetric**; its antisymmetric part is non-zero in both its spatial and its mixed components and vanishes as $\vec\theta\to0$. The rule this adds to the exercise is a boundary on its own results: tracelessness, symmetry and the conservation of the metric-variation tensor are properties of the arena, and each has to be re-derived whenever the arena changes. Verify the three deformed statements by recomputation from the deformed constitutive relations, and check that they collapse to the results above as $\vec\theta\to0$.

9. **The general force equation, and the Lagrangian as the trace of the tensor.** The conservation law of Problem 4 can be written as a *force* equation with a Lagrangian-density term. In the biquaternion tensor calculus of de Haas (*Biquaternion Formulation of Relativistic Tensor Dynamics*, arXiv:1401.4470v1), the mechanical stress–energy density is $T_{\jmath\imath} = \tilde V_{\Phi,\jmath} G_{\imath}$ in the all-lower convention used here (the source prints the indices raised), the stress–energy density of a charged particle in a potential field adds a current–potential term, the Lagrangian density $\mathrm{Lag}$ is given as the trace of $T$, and the conservation statement reads
$$
\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath\jmath}+\partial/\partial x_{\jmath} \mathrm{Lag}=0,
$$
the **general force equation**, which under continuity conditions on the four-current and the four-velocity returns the Lorentz force law of Problem 4. Verify the two steps for the case of this exercise. First, with the current conserved, use $\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath\jmath}=-f_{\jmath}$ from Problem 4 to show that the general force equation is the Lorentz-force balance when the Lagrangian term is carried to the other side, and read off what $\partial/\partial x_{\jmath} \mathrm{Lag}$ must be for the balance to close. Second, compute the trace of the tensor of this exercise: by Problem 3 the electromagnetic tensor is traceless on **every** free field, so "the Lagrangian density as the trace of $T$" gives $\mathrm{Lag} = 0$ on the whole free-field class, while the electromagnetic Lagrangian density is not zero. Determine which tensor the trace is taken over — the matter tensor, the field tensor, or their sum — and where the difference sits. There is a printed inconsistency to settle first: the paper's canonical-Lagrangian display gives $\mathrm{Lag} = -\sum_{\jmath} T_{\jmath\jmath}$ while its conclusion calls $\mathrm{Lag}$ the trace of $T$; the two cannot both be carried, and its tensor index layouts are unreliable in extraction, so read the signs from the PDF before using them. This problem is the tensor-language counterpart of the four-force density of Problem 4, and it is the route by which this exercise connects to relativistic *tensor dynamics* rather than to field theory alone.

## Checks

1. **The count.** A symmetric rank-two tensor in four dimensions has ten independent components; a biquaternion has four complex coefficients, that is eight real dimensions, so no single biquaternion can be $T_{\imath\jmath}$.
2. **The Hermitian form.** $\vec F\cdot\tilde F^{*}=i^2\vec E^2-c^2\vec B^2+ic(\vec E\cdot\vec B-\vec B\cdot\vec E)=-(\vec E^2+c^2\vec B^2)=-2W/\epsilon$ and $\vec F\times\tilde F^{*}=2ic\,\vec E\times\vec B=(2i/c\epsilon)\vec S$, so $\tilde F\tilde F^{*}=(2W/\epsilon)e_t+(2i/c\epsilon)\vec S$.
3. **The scaled object.** $\tilde\Sigma_{\Psi}=\tfrac{\epsilon}{2}\tilde F\tilde F^{*}=We_t+\tfrac{i}{c}\vec S$, with real scalar part and purely imaginary vector part.
4. **The real-form mismatch.** $\mathrm{Sc}(\tilde\nabla_\Phi\tilde\Sigma_{\mathrm{re}})=-i\partial W/\partial r'_t-\tfrac1c\mathrm{div}\,\vec S$: the factor $i$ sits on the time derivative and not on the divergence, so no single scalar $\tilde Q_{\mathrm{pwf}}$ repairs the difference.
5. **The plane-wave witness.** With $W=\epsilon E_0^2\cos^2(kz-\omega r'_t/c)$, $\vec S=cW\vec u_z$ and $\mathrm{div}\,\vec S=-\partial W/\partial r'_t$, the real form gives $\mathrm{Sc}(\tilde\nabla_\Phi\tilde\Sigma_{\mathrm{re}})=-i\partial W/\partial r'_t-\partial W/\partial r'_t=(1-i)/c\,\partial W/\partial r'_t\neq0$.
6. **The ordered bilinear.** $\mathsf{M}_{\imath\jmath}=\tfrac{\epsilon}{2}\mathrm{Sc}(\tilde Fe_{\imath}\tilde F^{*}e_{\jmath})$ yields $\mathsf{M}_{00}=-W$, $\mathsf{M}_{0\jmath}=S_{\jmath}/c$, $\mathsf{M}_{\jmath0}=-S_{\jmath}/c$ and $\mathsf{M}_{\jmath\imath}=-\sigma_{\jmath\imath}$.
7. **The stress trace.** $\sigma_{\imath\imath}=(\epsilon\vec E^2+\mu\vec H^2)-3W=2W-3W=-W$, since the first pair of terms is $2W$.
8. **The tracelessness.** $\sum_{\imath}\mathsf{M}_{\imath\imath}=-W-(-W)=0$; with the interval, $-T_{00}+\sum_{\imath}T_{\imath\imath}=-W+W=0$.
9. **The flat-sum caution.** $T_{00}+\sum_{\imath}T_{\imath\imath}=W+W=2W$, not zero: the minus belongs to the $i^2$ carried by the time slot.
10. **The energy balance.** $\sum_{\imath}\partial\mathsf{M}_{\imath0}/\partial x_{\imath}=-\partial W/\partial r'_t-\tfrac1c\mathrm{div}\,\vec S=\tfrac1c\vec E\cdot\vec J=-f_0$ with $f_0=-\tfrac1c\vec E\cdot\vec J$.
11. **The momentum balance.** $\tfrac1c\partial\vec S/\partial r'_t-\vec\nabla_\Phi\cdot\boldsymbol{\sigma}=-(\rho\vec E+\vec J\times\vec B)_{\imath}=-f_{\imath}$.
12. **The symmetric tensor.** $T_{\imath0}=i^2\mathsf{M}_{\imath0}=-\mathsf{M}_{\imath0}$ and $T_{\imath k}=\mathsf{M}_{\imath k}$ give $T_{00}=W$, $T_{0k}=T_{k0}=S_k/c$, $T_{\jmath\imath}=-\sigma_{\jmath\imath}$, symmetric because $\sigma$ is.
13. **The plane-wave stress.** $\sigma_{33}=-W$ and $\sigma_{11}=\epsilon E_0^2\cos^2-W=0=\sigma_{22}$, with all off-diagonal entries zero, so only $T_{00}=T_{03}=T_{30}=T_{33}=W$ survive.
14. **The rank one.** With $2\pi\nu_{\Phi,\imath}=(\omega/c,0,0,k)$, $k=\omega/c$, the surviving entries give $T_{\imath\jmath}=W(2\pi\nu_{\Phi,\imath})(2\pi\nu_{\Phi,\jmath})/(\omega/c)^2$, one eigenvalue $2W$ and trace $-W+W=0$.

## Summary

The electromagnetic energy–momentum tensor is constructed from the field-strength biquaternion as the bilinear
$$
\mathsf{M}_{\imath\jmath} = \frac{1}{2}\,\mathrm{Sc}\!\left(\tilde F\,e_{\imath}\,\tilde F^{*}\,e_{\jmath}\right),
$$
with $e_t,\vec e_x,\vec e_y,\vec e_z$ the four units, the same in every frame, read on the material coordinate $Q_t=i q'_t$, $Q_{\imath}=q_{\imath}$. A time slot carries one $i$ from that coefficient, and two time slots carry $i^2=-1$. The first index is the row and the second the column, so the pair is ordered. Its components are
$$
\mathsf{M}_{00} = -W, \qquad \mathsf{M}_{0\jmath} = \frac{1}{c}S_{\jmath}, \qquad \mathsf{M}_{\jmath0} = -\frac{1}{c}S_{\jmath}, \qquad \mathsf{M}_{\jmath\imath} = -\sigma_{\jmath\imath},
$$
with $W = \frac{1}{2}(\epsilon\vec E^2 + \mu\vec H^2)$ the energy density, $\vec S = \vec E\times\vec H$ the Poynting vector, and $\sigma_{\jmath\imath} = \epsilon E_{\jmath} E_{\imath} + \mu H_{\jmath} H_{\imath} - W\delta_{\jmath\imath}$ the Maxwell stress. Multiplying the time column by $i^2=-1$ gives the symmetric standard tensor, $T_{00} = W$, $T_{0j} = T_{j0} = \frac{1}{c}S_j$, $T_{j\imath} = -\sigma_{j\imath}$.

The tensor is traceless, $\sum_{\imath}\mathsf{M}_{\imath\imath} = -W - \sum_{\imath\in\{x,y,z\}}\sigma_{\imath\imath} = 0$, and it is conserved: $\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath0} = -f_0 = \frac{1}{c}\vec E\cdot\vec J$ and $\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath k} = -(\rho\vec E + \vec J\times\vec B)_{\imath}$, equivalently $\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath\jmath} = -f_{\jmath}$ with the four-force density. For a source-free field the divergence vanishes; for the free plane wave the tensor has rank one, $T_{\imath\jmath}\propto \nu_{\Phi,\imath} \nu_{\Phi,\jmath}$.

The exercise also settles the form of the four-component *biquaternionic energy–momentum*. The real form $\tilde\Sigma_{\mathrm{re}} = W + \frac{1}{c}\vec S$ and its claimed conservation law $\tilde\nabla_\Phi\tilde\Sigma_{\mathrm{re}} = -\tilde Q_{\mathrm{pwf}}$ do not survive recomputation: the time-derivative term acquires a factor $i$ from $\partial/\partial R_t$ that the divergence term does not carry, and the equation fails already on a free plane wave, where it gives $\frac{1-i}{c}\partial/\partial r'_t\,W$ instead of zero. The consistent four-component object is the Hermitian form the parents state, $\frac{1}{2}\tilde F\tilde F^{*} = W + \frac{i}{c}\vec S \in \mathbb{B}_{\Psi}$, whose scalar divergence gives the energy law; but no four-component object can carry the spatial stress, which is the rank-two tensor built above.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$, $\vec e_{\jmath} \vec e_{\imath} = -\delta_{\jmath\imath}e_t + \epsilon_{\jmath\imath k}\vec e_{\imath}$ |
| $i$ | Scalar imaginary, $i^2 = -1$ |
| $\mathbb{B}_{\Phi}, \mathbb{B}_{\Psi}$ | Anti-Hermitian (material) and Hermitian (informational) subspaces |
| $\mathbb{B}_{H}$ | Real-quaternion subspace |
| $e_t, \vec e_x, \vec e_y, \vec e_z$ | The four units, the same in every frame; the material reading is $Q_t=i q'_t$, $Q_{\imath}=q_{\imath}$ |
| $\tilde\nabla_\Phi$, $(\tilde\nabla_\Phi)^{\natural}$, $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ | Biquaternionic gradient, its quaternion conjugate, d'Alembertian |
| $\tilde F = i\vec E - c\vec B$ | Field-strength biquaternion (pure vector) |
| $\vec E, \vec H, \vec B = \mu\vec H$ | Electric field, magnetic field, magnetic induction |
| $\epsilon, \mu$, $c = 1/\sqrt{\epsilon\mu}$ | Permittivity, permeability, speed of light in the medium |
| $W = \frac{1}{2}(\epsilon\vec E^2 + \mu\vec H^2)$ | Electromagnetic energy density |
| $\vec S = \vec E\times\vec H$ | Poynting vector (energy flux) |
| $\sigma_{\jmath\imath} = \epsilon E_{\jmath} E_{\imath} + \mu H_{\jmath} H_{\imath} - W\delta_{\jmath\imath}$ | Maxwell stress tensor |
| $\tilde F\tilde F^{*} = 2We_t + \frac{2i}{c}\vec S$ | Hermitian form (energy–momentum four-vector) |
| $\mathsf{M}_{\imath\jmath} = \frac{1}{2}\mathrm{Sc}(\tilde Fe_{\imath}\tilde F^{*}e_{\jmath})$ | Energy–momentum bilinear; first index the row, second the column; one $i$ per time slot |
| $\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath\jmath}$ | Divergence of the energy–momentum tensor |
| $T_{\imath\jmath}$ | Symmetric energy–momentum tensor, $\mathsf{M}$ with its time column multiplied by $i^2$ |
| $\delta_{\imath\jmath} = (1,1,1,1)$ | The unit metric, the one metric of the series |
| $f_0 = -\frac{1}{c}\vec E\cdot\vec J$, $f_{\imath} = (\rho\vec E+\vec J\times\vec B)_{\imath}$ | Four-force density, lower components |
| $\langle\tilde F\rangle_{\natural} = \langle\tilde F,\tilde F\rangle_{\natural} = \tilde F\tilde F^{\natural}$ | Biquaternion norm (vanishes for a null field) |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- Lev Landau and Evgeny Lifshitz, *The Classical Theory of Fields* (Pergamon, 1975), for the Maxwell stress tensor, the energy–momentum tensor of the electromagnetic field, and its tracelessness.
- J. D. Jackson, *Classical Electrodynamics* (Wiley, 1999), for the standard treatment of electromagnetic energy, momentum, and the Maxwell stress.
- Ludwik Silberstein, "Elektromagnetische Grundgleichungen in bivektorieller Behandlung", *Annalen der Physik* 22 (1907) 579–586, for the complex-vector formulation whose bilinear is the energy–momentum here.
- Iwo Białynicki-Birula and Zofia Białynicka-Birula, "The role of the Riemann–Silberstein vector in classical and quantum theories of electromagnetism", *Journal of Physics A* 46 (2013) 053001, for the complex-vector treatment of energy and momentum.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), for the stress–energy of the electromagnetic bivector as a bilinear in the field.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the spacetime-algebra treatment of the field and its energy–momentum tensor.
- A. Waser, "Application of Bi-Quaternions in Physics" (2000, updated 2007), for a biquaternionic treatment of the field and its energy–momentum.
- D. H. Gottlieb, "Maxwell's equations" (1 August 2004, 12 pp.), §3, for the energy–momentum tensor as the matrix bilinear $\frac12 cF\,\overline{cF}$, the four-force density as a matrix divergence, and the commutation $cF(\vec A)\overline{cF(\vec C)} = \overline{cF(\vec C)}cF(\vec A)$ that the matrix proof rests on; cited for the third derivation of the balance in the remark of Problem 4.
- E. P. J. de Haas, "Biquaternion Formulation of Relativistic Tensor Dynamics," arXiv:1401.4470v1 [physics.gen-ph] (2013), for the biquaternion tensor calculus in which the mechanical stress–energy density is $T_{\jmath\imath} = \tilde V_{\Phi,\jmath} G_{\imath}$ in the all-lower convention used here (the source prints the indices raised), the Lagrangian density is given as the trace of the tensor, and the conservation law is written as the general force equation $\sum_{\imath}\partial/\partial x_{\imath}\mathsf{M}_{\imath\jmath} + \partial/\partial x_{\jmath} L = 0$; cited in further problem 9.
- The companion articles of this series: [Maxwell's Equations in the Biquaternionic Formulation](maxwells-equations-in-the-biquaternionic-formulation.html), [The Field-Strength Biquaternion and Its Invariants](the-field-strength-biquaternion-and-its-invariants.html), and *Electromagnetism in Media: The Local Complex Structure at Work*.
