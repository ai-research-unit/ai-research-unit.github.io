# __Exercise: Plane-Wave Propagation in a Medium__

----> <a href="../articles_physics_simplified/exercise-plane-wave-propagation-in-a-medium_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This is an exercise in the electromagnetism series. It applies the conventions of *Electromagnetism in Media: The Local Complex Structure at Work*, the article that fixes the medium objects and whose plane-wave section declares that it "fixes the conventions for the later exercise on plane-wave propagation in a medium". The exercise uses the field-strength biquaternion, the source, the medium speed and impedance, and the medium gradient exactly as that article fixes them, with the algebra of the three universal articles and of *Maxwell's Equations in the Biquaternionic Formulation* inherited unchanged. Nothing is renamed and nothing is rederived from the algebra; what is rederived is what the parent asserts about a plane wave.

**What is assumed.** The algebra, the sectors, the conjugations, the gradient and the d'Alembertian are those of *Algebra and Element Conventions*, *Operator and Calculus Conventions* and *Frame and Metric Conventions*, and none is restated here. The field-strength biquaternion $\tilde{F} = i\,\vec E - c\,\vec B = i\,\vec E - Z\,\vec H$ (a pure vector), the four-current $\tilde J_{\Phi} = ic\rho\,e_t + \vec J$, whose scaled source is $Z\,\tilde J_{\Phi} = \frac{i\rho}{\epsilon}e_t + Z\,\vec J$, the Maxwell equation $\tilde\nabla_\Phi\tilde{F} = -Z\,\tilde{J}_{\Phi}$, the potential $\tilde{A}_{\Phi} = i\,a'_te_t + \vec A$, and the medium speed and impedance
$$
c = \frac{1}{\sqrt{\epsilon\mu}}, \qquad Z = \sqrt{\frac{\mu}{\epsilon}}, \qquad c_0 = 1, \qquad n(\omega) = \frac{1}{c(\omega)};
$$
the constitutive relations $\vec D = \epsilon\vec E$ and $\vec B = \mu\vec H$, so that $\vec H = \vec B/\mu$; the Riemann–Silberstein combination $\tilde{F} = i\,\vec N$ with $\vec N = \vec E + ic\vec B$; the energy density $W = \frac{1}{2}(\epsilon\,\vec E^2 + \mu\,\vec H^2)$, the Poynting vector $\vec S = \vec E\times\vec H$, and the halved Hermitian form
$$
\tilde\Sigma_{\Psi} = \frac{1}{2}\tilde{F}\tilde{F}^{*} = \frac{W}{\epsilon}\,e_t + \frac{i}{c\epsilon}\,\vec S;
$$
and the Hermitian form with its scalar-part reading is that of *Norm and Pairing Conventions*, with the star inert on $\mathbb{B}_{\Psi}$ and the unstarred reduction $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi)$ real, and non-negative when $\tilde H_\Psi\ge0$. Throughout, $c$ is the speed of light in the medium and its vacuum value is one; $\vec v$ is reserved for particle and frame velocities.

**What is to be shown.** Five things. (1) The four algebraic plane-wave conditions the parent states, and the dispersion relation $2\pi\nu_{\Phi} = \omega/c$, follow from the single biquaternionic equation $\tilde\nabla_\Phi\tilde{F} = 0$. (2) The amplitude $\tilde{F}_0$ is a null field, hence a zero divisor, and it is annihilated by the (null) four-wavevector biquaternion. (3) The impedance relation and the balance of the two normalised halves of $\tilde{F}_0$. (4) The energy density, the energy flux, their time averages, and the energy–momentum biquaternion of the wave. (5) The dispersive case: phase velocity, group velocity, the spectral complex structure, and the vacuum limit. Each problem is stated and solved in full, and the exercise closes by naming what the parent does not establish.

**The result.** For a source-free monochromatic plane wave
$$
\tilde{F}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,r'_t) = \tilde{F}_0\,\exp(\,i\theta_{\mathrm{pwp}}),
\qquad
\tilde{F}_0 = i\,\vec E_0 - c\,\vec B_0,
$$

with the single phase angle

$$
\theta_{\mathrm{pwp}} := 2\pi\vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)-\omega r'_t/c \;\in\; \mathbb{R},
$$

a real number: $\omega$ is real for a monochromatic wave and $\vec\nu_\Phi$ is real in a non-dissipative medium. The field is then $\tilde{F}=\tilde{F}_0\exp(i\theta_{\mathrm{pwp}})$, an exponent that is $i$ times a real angle wherever the medium is transparent. Every later exponential in this article is written $\exp(i\theta_{\mathrm{pwp}})$ for that same angle.

the equation $\tilde\nabla_\Phi\tilde{F} = 0$ reduces to
$$
2\pi\vec\nu_\Phi\cdot\vec E_0 = 0, \qquad 2\pi\vec\nu_\Phi\cdot\vec H_0 = 0, \qquad 2\pi\vec\nu_\Phi\times\vec E_0 = \omega\mu\,\vec H_0, \qquad 2\pi\vec\nu_\Phi\times\vec H_0 = -\omega\epsilon\,\vec E_0
$$
and, for a nonzero field, these force the dispersion relation
$$
4\pi^{2}\nu_{\Phi}^{2} = \omega^2\epsilon\mu = \frac{\omega^2}{c^2}
$$
and then $\vec H_0 = Z^{-1}\,\vec u_\Phi\times\vec E_0$, with $\vec u_\Phi = 2\pi\vec\nu_\Phi/|2\pi\vec\nu_\Phi|$. The amplitude satisfies $|\vec E_0| = Z|\vec H_0| = c|\vec B_0|$, the two halves $i\vec E_0$ and $-c\vec B_0$ have equal magnitude, and the field-strength amplitude is null,
$$
\langle\tilde{F}_0\rangle_{\natural} = \sum_{\imath\in\{x,y,z\}}(F_{tk})^2 = 0,
$$
so a free plane wave in a medium is $N$-degenerate, a zero divisor of $\mathbb{B}$, exactly as the parent states.

An exercise built on parents tests them. The parent states the conditions above and the nullness without deriving them, so the exercise derives them from $\tilde\nabla_\Phi\tilde{F}=0$ and then checks them on cases the parent did not use: oblique propagation, elliptical polarisation, and media with $\epsilon \neq \mu$. The parent's plane-wave results survive all of them. The exercise also records what the parent leaves open: a restricted real normalisation, an energy expression that is non-dispersive, and a label — "Lorentz invariants" — that the parent's own medium setting does not establish. These are collected in the section *Where the Parent Leaves a Gap*, and none of them is smoothed over.

## The Problem

The parent's plane-wave section fixes the conventions and quotes the consequences. The problem here is to *apply* them: to take the single biquaternionic Maxwell equation with no source, substitute the plane-wave ansatz, and obtain every downstream statement by computation rather than by quotation. The natural objects are the ones the parent fixes — the field-strength biquaternion $\tilde{F}$, the medium speed $c$, the impedance $Z$, the Riemann–Silberstein vector $\vec N$ — and the natural operator is $\tilde\nabla_\Phi$ with its medium entry $\partial/\partial R_t = -i\partial/\partial r'_t$.

The calculation is an eigenvalue problem. A plane wave is an eigenfunction of every $\partial/\partial R_{\imath}$, so $\tilde\nabla_\Phi$ acts on it by left multiplication by a constant biquaternion, and $\tilde\nabla_\Phi\tilde{F} = 0$ becomes a purely algebraic annihilation condition. That condition is what the exercise solves, and the four conditions and the dispersion relation fall out of its scalar and vector parts. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

Two points of discipline are kept in view. First, the field strength is a pure vector with **complex** amplitude components, so every condition must be read as a complex equation and every amplitude relation as a modulus relation; checking only a linearly polarised real wave would test a case narrower than the algebra. Second, the parent is treated as a source of assertions until the computation has been done, and the computation is run on a case other than the one that suggested the statement.

## Problem 1: The Plane-Wave Conditions and the Dispersion Relation

**Statement.** (a) With the ansatz $\tilde{F} = \tilde{F}_0\,\exp(i\theta_{\mathrm{pwp}})$ and $\tilde{F}_0$ a pure vector, show that the gradient acts by left multiplication by a constant biquaternion, and identify it. (b) Show that $\tilde\nabla_\Phi\tilde{F} = 0$ is equivalent to the four conditions of the parent and to the dispersion relation $2\pi\nu_{\Phi} = \omega/c$. (c) Derive the impedance relation and the amplitude relations $|\vec E_0| = Z|\vec H_0| = c|\vec B_0|$.

**Solution (a).** The partial derivatives act on the exponential by
$$
\partial/\partial R_t\,\exp(\,i\theta_{\mathrm{pwp}}) = -\frac{\omega}{c}\,\exp(\,i\theta_{\mathrm{pwp}}),
\qquad
\partial/\partial R_j\,\exp(\,i\theta_{\mathrm{pwp}}) = 2\pi i\nu_{j}\,\exp(\,i\theta_{\mathrm{pwp}}),
$$
using $\partial/\partial R_t = -i\partial/\partial r'_t$ and $\partial/\partial r'_t \to -i\omega/c$. Hence
$$
\tilde\nabla_\Phi\tilde{F} = \left(-\frac{\omega}{c}\,e_t + 2\pi i\vec\nu_\Phi\right)\tilde{F}_0\,\exp(\,i\theta_{\mathrm{pwp}}),
\qquad
2\pi\vec\nu_\Phi = 2\pi\nu_{\Phi x}\vec e_x + 2\pi\nu_{\Phi y}\vec e_y + 2\pi\nu_{\Phi z}\vec e_z .
$$
The bracket is $i\tilde P_{\Phi}$, where
$$
\tilde P_{\Phi} = \frac{i\omega}{c}\,e_t + 2\pi\vec\nu_\Phi
$$
is exactly the **four-wavevector** of the material space, whose scalar part $i\omega/c$ is purely imaginary and whose vector part $\vec\nu_\Phi$ is real, so that $\tilde P_{\Phi} \in \mathbb{B}_{\Phi}$. The operator eigenvalue identity is therefore
$$
\tilde\nabla_\Phi \;\longrightarrow\; i\tilde P_{\Phi} = -\frac{\omega}{c}\,e_t + 2\pi i\vec\nu_\Phi,
$$
and since $i$ is central and invertible, the source-free equation $\tilde\nabla_\Phi\tilde{F} = 0$ is equivalent to the algebraic condition
$$
\boxed{\;\tilde P_{\Phi}\,\tilde{F}_0 = 0\;}.
$$

**Solution (b).** Write $\tilde{F}_0 = F_{tx}\vec e_x + F_{ty}\vec e_y + F_{tz}\vec e_z$. Because $\tilde P_{\Phi}$ has a scalar part and $\tilde{F}_0$ is a pure vector, the product separates by parts. For a scalar $\kappa$ and a vector $\vec q$, $\kappa\tilde{F}_0 = \kappa F_{tk}\vec e_{\imath}$ distributes over components, while the vector part of $\tilde P_{\Phi}$ multiplies by the quaternion rule $\vec\nu_\Phi\tilde{F}_0 = -\vec\nu_\Phi\cdot\tilde{F}_0 + \vec\nu_\Phi\times\tilde{F}_0$. Thus
$$
\tilde P_{\Phi}\tilde{F}_0 = \frac{i\omega}{c}\,\tilde{F}_0 - 2\pi\vec\nu_\Phi\cdot\tilde{F}_0 + 2\pi\vec\nu_\Phi\times\tilde{F}_0 .
$$
Its scalar part and its vector part must vanish separately:
$$
2\pi\vec\nu_\Phi\cdot\tilde{F}_0 = 0,
\qquad
2\pi\vec\nu_\Phi\times\tilde{F}_0 = -\frac{i\omega}{c}\,\tilde{F}_0 .
$$

Now substitute $\tilde{F}_0 = i\,\vec E_0 - c\,\vec B_0$ into the vector equation. The left side is $i\,2\pi\vec\nu_\Phi\times\vec E_0 - c\,2\pi\vec\nu_\Phi\times\vec B_0$, and the right side is $\frac{\omega}{c}\vec E_0 + i\omega\vec B_0$. The medium constants are real, so separating the real and imaginary parts gives the two relations
$$
2\pi\vec\nu_\Phi\times\vec E_0 = \omega\vec B_0,
\qquad
2\pi\vec\nu_\Phi\times\vec B_0 = -\frac{\omega}{c^2}\,\vec E_0 .
$$
Writing $\vec B_0 = \mu\vec H_0$ and using $c^2\mu = 1/\epsilon$ in the second, they become
$$
2\pi\vec\nu_\Phi\times\vec E_0 = \omega\mu\,\vec H_0,
\qquad
2\pi\vec\nu_\Phi\times\vec H_0 = -\omega\epsilon\,\vec E_0,
$$
which are the parent's two curl conditions. Dotting the first with $\vec\nu_\Phi$ kills the left side and gives $\omega\mu\,\vec\nu_\Phi\cdot\vec H_0 = 0$, so $\vec\nu_\Phi\cdot\vec H_0 = 0$; dotting the second gives $\vec\nu_\Phi\cdot\vec E_0 = 0$. The transversality conditions of the parent's list are therefore consequences of the curl relations, not independent inputs, and the scalar equation $\vec\nu_\Phi\cdot\tilde{F}_0 = 0$ is then automatic.

Finally, take $\vec\nu_\Phi\times(\vec\nu_\Phi\times\vec E_0)$. Expanding the double cross product, and using $\vec\nu_\Phi\cdot\vec E_0 = 0$, gives $-\nu_{\Phi}^2\,\vec E_0$; substituting the first curl relation and then the second gives $2\pi\vec\nu_\Phi\times(\omega\mu\vec H_0) = \omega\mu(2\pi\vec\nu_\Phi\times\vec H_0) = -\omega^2\epsilon\mu\,\vec E_0$. Equating the two expressions,
$$
-4\pi^{2}\nu_{\Phi}^2\vec E_0 = -\omega^2\epsilon\mu\,\vec E_0
\quad\Longrightarrow\quad
\boxed{\;4\pi^{2}\nu_{\Phi}^2 = \omega^2\epsilon\mu = \frac{\omega^2}{c^2}, \qquad 2\pi\nu_{\Phi} = \frac{\omega}{c} = n(\omega)\,\omega\;}
$$
for a nonzero field. This is the medium dispersion relation, and it is a consequence of the annihilation condition, not an extra assumption.

**Solution (c).** From $2\pi\vec\nu_\Phi\times\vec E_0 = \omega\mu\vec H_0$ and $\vec\nu_\Phi = \nu_{\Phi}\vec u_\Phi$ with $2\pi\nu_{\Phi} = \omega/c$,
$$
\vec H_0 = \frac{1}{\omega\mu}\,2\pi\vec\nu_\Phi\times\vec E_0 = \frac{2\pi\nu_{\Phi}}{\omega\mu}\,\vec u_\Phi\times\vec E_0 = \frac{1}{Z}\,\vec u_\Phi\times\vec E_0,
$$
since $\frac{2\pi\nu_{\Phi}}{\omega\mu} = \frac{1}{c\mu} = \frac{1}{Z}$. Because $\vec E_0$ is transverse to the unit vector $\vec u_\Phi$, the cross product has the same modulus: $|\vec u_\Phi\times\vec E_0| = |\vec E_0|$. Hence
$$
|\vec H_0| = \frac{1}{Z}|\vec E_0|,
\qquad
|\vec B_0| = \mu|\vec H_0| = \frac{\mu}{Z}|\vec E_0| = \frac{1}{c}|\vec E_0|,
$$
because $\frac{\mu}{Z} = \frac{\mu}{c\mu} = \frac{1}{c}$. Therefore
$$
|\vec E_0| = Z\,|\vec H_0| = c\,|\vec B_0|,
$$
which is the parent's amplitude statement, now derived. The last relation also shows $\vec E_0\cdot\vec B_0 = 0$: since $\vec B_0 = \mu\vec H_0 = \frac{1}{c}\vec u_\Phi\times\vec E_0$,
$$
\vec E_0\cdot\vec B_0 = \frac{1}{c}\,\vec E_0\cdot(\vec u_\Phi\times\vec E_0) = 0 .
$$
So both classical invariants of the amplitude vanish, $I_1 = \vec E_0^2 - c^2\vec B_0^2 = 0$ and $I_2 = \vec E_0\cdot\vec B_0 = 0$. That is the statement whose algebraic form is the next problem.

## Problem 2: The Null Amplitude and the Wave Biquaternion

**Statement.** (a) Show that the field-strength amplitude is null, $\langle\tilde{F}_0\rangle_{\natural} = 0$, hence that $\tilde{F}_0$ is $N$-degenerate, a zero divisor of $\mathbb{B}$. (b) Show that $\tilde P_{\Phi}$ is itself null and that it annihilates $\tilde{F}_0$ from the left. (c) Show by contrast that a standing wave in the same medium is not null, so that nullness is a property of the single running plane wave rather than of the Maxwell field in general.

**Solution (a).** Factor out the electric half. From $\vec H_0 = Z^{-1}\vec u_\Phi\times\vec E_0$ and $c\mu = Z$,
$$
-c\,\vec B_0 = -c\mu\,\vec H_0 = -Z\,\vec H_0 = -\,\vec u_\Phi\times\vec E_0 ,
$$
so the magnetic half is the transverse rotation of the electric one. Therefore
$$
\tilde{F}_0 = i\,\vec E_0 - \vec u_\Phi\times\vec E_0 = i\left(\vec E_0 + i\,\vec u_\Phi\times\vec E_0\right) = i\,\vec N_0,
\qquad
\vec N_0 = \vec E_0 + i\,\vec u_\Phi\times\vec E_0 ,
$$
which is the parent's form of the amplitude. For a pure-vector biquaternion the biquaternion norm is the general plain bilinear form $\langle\tilde{F}_0\rangle_{\natural} = \tilde{F}_0\tilde{F}^{\natural}_0 = \sum_{\imath\in\{x,y,z\}} F_{tk}^2$, and $\langle i\vec N_0\rangle_{\natural} = i^2\,\vec N_0\cdot\vec N_0 = -\,\vec N_0\cdot\vec N_0$. Expand the complex dot product:
$$
\vec N_0\cdot\vec N_0 = \vec E_0^2 - (\vec u_\Phi\times\vec E_0)^2 + 2i\,\vec E_0\cdot(\vec u_\Phi\times\vec E_0).
$$
The last term vanishes identically, and the first two cancel because for an invertible element $\vec u_\Phi$ and a transverse $\vec E_0$,
$$
(\vec u_\Phi\times\vec E_0)^2 = (\vec u_\Phi\cdot\vec u_\Phi)\,\vec E_0^2 - (\vec u_\Phi\cdot\vec E_0)^2 = \vec E_0^2,
$$
using the complex-bilinear identity $(\vec a\times\vec b)\cdot(\vec a\times\vec c) = (\vec a\cdot\vec a)(\vec b\cdot\vec c) - (\vec a\cdot\vec c)(\vec a\cdot\vec b)$ with $\vec a = \vec u_\Phi$, $\vec b = \vec c = \vec E_0$, and $\vec u_\Phi\cdot\vec u_\Phi = 1$, $\vec u_\Phi\cdot\vec E_0 = 0$. Hence
$$
\boxed{\;\langle\tilde{F}_0\rangle_{\natural} = -\,\vec N_0\cdot\vec N_0 = 0\;}.
$$
Since $\tilde{F}_0$ is a pure vector, $\tilde{F}_0^2 = -\vec F_0\cdot\vec F_0 = -\langle\tilde{F}_0\rangle_{\natural} = 0$: the amplitude is **nilpotent**, and a nonzero nilpotent element of $\mathbb{B}$ is a zero divisor. This is the algebra of a nonzero null field, and it holds for every polarisation, linear or elliptical, because the argument used only $\vec u_\Phi\cdot\vec E_0 = 0$.

**Solution (b).** The four-wavevector is null as well. Its biquaternion norm is
$$
\langle\tilde P_{\Phi}\rangle_{\natural} = \left(\frac{i\omega}{c}\right)^2 + 4\pi^{2}\nu_{\Phi}^{2} = -\frac{\omega^2}{c^2} + 4\pi^{2}\nu_{\Phi}^2 = 0
$$
by the dispersion relation of Problem 1. So $\tilde P_{\Phi}$ is a nonzero null element, hence a zero divisor, and Problem 1 established that
$$
\tilde P_{\Phi}\tilde{F}_0 = 0 .
$$
The statement has a clean interpretation: the field-strength amplitude is annihilated by the four-wavevector of the wave. Both objects lie on the zero-divisor cone, and their product vanishes. This is the algebraic content of the parent's sentence that a free plane wave is a zero divisor, made explicit: neither the nullness of $\tilde P_{\Phi}$ nor the nullness of $\tilde{F}_0$ alone is the whole statement — it is the annihilation $\tilde P_{\Phi}\tilde{F}_0 = 0$ of one null element by another. Since $\tilde P_{\Phi} \in \mathbb{B}_{\Phi}$ and $\tilde{F}_0$ is a pure vector with one Hermitian and one anti-Hermitian half, the product mixes the sectors; its two parts vanishing separately is exactly the transversality condition and the two curl relations.

**Solution (c).** Superpose two counter-propagating waves of the same frequency in the same medium, choosing a linear polarisation:
$$
\vec E = E_0\cos(2\pi\nu_{\Phi} z-\omega r'_t/c)\,\vec u_x + E_0\cos(2\pi\nu_{\Phi} z+\omega r'_t/c)\,\vec u_x = 2E_0\cos 2\pi\nu_{\Phi} z\cos(\omega r'_t/c)\,\vec u_x .
$$
For the wave travelling in $-\vec u_z$ the magnetic field is $\vec H = Z^{-1}(-\vec u_z)\times\vec E$, so the two magnetic contributions subtract in the sum, giving
$$
\vec H = \frac{E_0}{Z}\left[\cos(2\pi\nu_{\Phi} z-\omega r'_t/c) - \cos(2\pi\nu_{\Phi} z+\omega r'_t/c)\right]\vec u_y = \frac{2E_0}{Z}\sin 2\pi\nu_{\Phi} z\sin(\omega r'_t/c)\,\vec u_y .
$$
Then $\vec E\cdot\vec H = 0$, but
$$
\vec E^2 - c^2\vec B^2 = 4E_0^2\left(\cos^2 2\pi\nu_{\Phi} z\cos^2\omega r'_t/c - \sin^2 2\pi\nu_{\Phi} z\sin^2\omega r'_t/c\right),
$$
using $c^2\mu^2/Z^2 = c^2\epsilon\mu = 1$. This is not identically zero: at $2\pi\nu_{\Phi} z = \pi/4$, $\omega r'_t/c = 0$ it equals $2E_0^2$, while at $2\pi\nu_{\Phi} z = \pi/4$, $\omega r'_t/c = \pi/2$ it equals $-2E_0^2$. So $I_1 \neq 0$ and $\langle\tilde{F}\rangle_{\natural} \neq 0$ for the standing wave: it is not null and not a zero divisor. The nullness of Problem 2(a) is therefore specific to the single running plane wave, which is the case the parent treats. The standing wave, by contrast, is a superposition of two waves each of which is null, and it is the interference of their two null directions that removes the nullness — a reminder that the states classified by the invariants are fields, not modes.

## Problem 3: Energy, Flux, and the Energy–Momentum Biquaternion

**Statement.** (a) For the running wave, compute the instantaneous energy density $W$ and Poynting vector $\vec S$ and show $\vec S = cW\vec u_\Phi$. (b) Compute the time averages $\langle W\rangle$ and $\langle\vec S\rangle$ and verify $|\langle\vec S\rangle| = c\langle W\rangle$. (c) Compute the energy–momentum biquaternion $\tilde\Sigma_{\Psi} = \frac{1}{2}\tilde{F}\tilde{F}^{*}$ for the wave, and show that it is conserved, $\tilde\nabla_\Phi\tilde\Sigma_{\Psi} = 0$, and that it is itself null.

**Solution (a).** In terms of the real instantaneous fields,
$$
W = \frac{1}{2}\left(\epsilon\,\vec E^2 + \mu\,\vec H^2\right),
\qquad
\vec S = \vec E\times\vec H.
$$
Because $\vec H = Z^{-1}\vec u_\Phi\times\vec E$ holds instantaneously for a single running wave (the relation is linear with the real coefficient $Z^{-1}$ and the phase factors cancel), the field vectors are mutually orthogonal in the sense of real 3-vectors: $\vec H\perp\vec E$, $\vec H\perp\vec u_\Phi$, and
$$
|\vec H| = \frac{1}{Z}|\vec E|,
\qquad
|\vec B| = \frac{1}{c}|\vec E| .
$$
Hence $\mu\vec H^2 = \frac{\mu}{Z^2}\vec E^2 = \epsilon\vec E^2$, so $W = \epsilon\vec E^2$, and
$$
\vec S = \vec E\times\vec H = \vec E\times\left(\frac{1}{Z}\vec u_\Phi\times\vec E\right)
= \frac{1}{Z}\left[\vec u_\Phi\,\vec E^2 - \vec E(\vec E\cdot\vec u_\Phi)\right]
= \frac{\vec E^2}{Z}\,\vec u_\Phi = \frac{W}{\epsilon Z}\,\vec u_\Phi = cW\,\vec u_\Phi,
$$
using $\epsilon Z = \epsilon\sqrt{\mu/\epsilon} = \sqrt{\epsilon\mu} = 1/c$. So the energy flows along the wavevector with speed $c$, and $|\vec S| = cW$ at every instant.

**Solution (b).** With the complex amplitudes of the parent's convention, $\vec E(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,r'_t) = \mathrm{Re}[\vec E_0 \exp(i\theta_{\mathrm{pwp}})]$, the time averages over a period are
$$
\langle W\rangle = \frac{1}{4}\left(\epsilon\,|\vec E_0|^2 + \mu\,|\vec H_0|^2\right),
\qquad
\langle\vec S\rangle = \frac{1}{2}\,\mathrm{Re}\!\left(\vec E_0\times\vec H_0^*\right).
$$
The first follows from $\langle\vec E^2\rangle = \frac{1}{2}|\vec E_0|^2$ and the analogous magnetic average. For the second, substitute $\vec H_0 = Z^{-1}\vec u_\Phi\times\vec E_0$:
$$
\vec E_0\times\vec H_0^* = \frac{1}{Z}\,\vec E_0\times\left(\vec u_\Phi\times\vec E_0^*\right)
= \frac{1}{Z}\left[\vec u_\Phi\,(\vec E_0\cdot\vec E_0^*) - \vec E_0^*(\vec E_0\cdot\vec u_\Phi)\right]
= \frac{|\vec E_0|^2}{Z}\,\vec u_\Phi,
$$
which is already real, so $\langle\vec S\rangle = \frac{|\vec E_0|^2}{2Z}\vec u_\Phi$. Meanwhile
$$
\langle W\rangle = \frac{1}{4}\left(\epsilon|\vec E_0|^2 + \mu\frac{|\vec E_0|^2}{Z^2}\right)
= \frac{|\vec E_0|^2}{4}\left(\epsilon + \frac{\mu}{Z^2}\right)
= \frac{|\vec E_0|^2}{4}\,(2\epsilon) = \frac{\epsilon|\vec E_0|^2}{2},
$$
because $\frac{\mu}{Z^2} = \epsilon$. Therefore $c\langle W\rangle = \frac{c\epsilon|\vec E_0|^2}{2} = \frac{|\vec E_0|^2}{2Z} = |\langle\vec S\rangle|$, since $c\epsilon = 1/Z$. This verifies the parent's relation $|\langle\vec S\rangle| = c\langle W\rangle$.

**Solution (c).** The energy–momentum biquaternion is the halved Hermitian form. Substituting $\vec S = cW\vec u_\Phi$ into the general identity $\tilde{F}\tilde{F}^{*} = \frac{2W}{\epsilon}e_t + \frac{2i}{c\epsilon}\vec S$ gives
$$
\boxed{\;\tilde\Sigma_{\Psi} = \frac{1}{2}\tilde{F}\tilde{F}^{*} = \frac{W}{\epsilon}\left(e_t + i\vec u_\Phi\right)\;}.
$$
This is an element of $\mathbb{B}_{\Psi}$, as every Hermitian form is: its scalar part $W/\epsilon$ is real and its vector part $iW\vec u_\Phi/\epsilon$ is purely imaginary. The permittivity appears once because the field is not normalised by it, the modulus squared $\|\tilde F\|^2$ being a squared field and not an energy density. To compute $\tilde\nabla_\Phi\tilde\Sigma_{\Psi}$, write $\theta_{\mathrm{pha}} = 2\pi\vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) - \omega r'_t/c$ and $W = W(\theta_{\mathrm{pha}})$, the general form, which reduces to $W = W_0\cos^2\theta_{\mathrm{pha}}$ for an in-phase, linearly polarised wave. For a scalar, the gradient acts as $\tilde\nabla_\Phi W = W_{\mathrm{pha},\theta}\,\tilde P_{\Phi}$, with $W_{\mathrm{pha},\theta} = \partial/\partial\theta_{\mathrm{pha}}\,W$ and $\tilde P_{\Phi} = \frac{i\omega}{c}e_t + 2\pi\vec\nu_\Phi$ the four-wavevector: in the in-phase case, expanding $W = \frac{W_0}{2}(1 + \cos 2\theta_{\mathrm{pha}})$, the exponentials $\exp(\pm 2i\theta_{\mathrm{pha}})$ are eigenfunctions with eigenvalues $\pm 2i\tilde P_{\Phi}$, and their combination reproduces $W_{\mathrm{pha},\theta}\tilde P_{\Phi}$. Since $e_t + i\vec u_\Phi$ is constant,
$$
\tilde\nabla_\Phi\tilde\Sigma_{\Psi} = \left(\tilde\nabla_\Phi W\right)\left(e_t + i\vec u_\Phi\right)
= W_{\mathrm{pha},\theta}\,\tilde P_{\Phi}\left(e_t + i\vec u_\Phi\right).
$$
Evaluating the product with $\vec\nu_\Phi = \nu_{\Phi}\vec u_\Phi$, $2\pi\nu_{\Phi} = \omega/c$, and $\vec u_\Phi^2 = -e_t$:
$$
\tilde P_{\Phi}\left(e_t + i\vec u_\Phi\right)
= \left(\frac{i\omega}{c}e_t + 2\pi\vec\nu_\Phi\right)\left(e_t + i\vec u_\Phi\right)
= \frac{i\omega}{c}e_t - \frac{\omega}{c}\vec u_\Phi + 2\pi\vec\nu_\Phi + i\,2\pi\vec\nu_\Phi\vec u_\Phi
= i\left(\frac{\omega}{c} - 2\pi\nu_{\Phi}\right)e_t + \left(2\pi\vec\nu_\Phi - \frac{\omega}{c}\vec u_\Phi\right) = 0,
$$
using $\vec\nu_\Phi\vec u_\Phi = -\nu_{\Phi} e_t$. So $\tilde\nabla_\Phi\tilde\Sigma_{\Psi} = 0$: the energy–momentum biquaternion of a free plane wave is conserved, which is the source-free case of the parent's law $\tilde\nabla_\Phi\tilde\Sigma_{\Psi} = -\tilde{\mathcal F}$ with $\tilde{\mathcal F} = 0$.

Finally, the biquaternion norm of $\tilde\Sigma_{\Psi}$ is
$$
\langle\tilde\Sigma_{\Psi}\rangle_{\natural} = \frac{W^2}{\epsilon^2}\left(1 + (i\vec u_\Phi)^2\right) = \frac{W^2}{\epsilon^2}\left(1 - \vec u_\Phi\cdot\vec u_\Phi\right) = \frac{W^2}{\epsilon^2}\left(1 - 1\right) = 0 .
$$
So the energy–momentum biquaternion of the wave is itself a **zero divisor**, on the null cone of $\mathbb{B}_{\Psi}$. The wave is null in the field strength and null in its energy–momentum simultaneously, and this is a consequence of the single null direction $\vec u_\Phi$ that the plane wave carries.

## Problem 4: Dispersion and the Spectral Complex Structure

**Statement.** (a) For a homogeneous medium with frequency-dependent $\epsilon(\omega),\mu(\omega)$, identify the eigenvalue of $\partial/\partial R_t$ at frequency $\omega$ and state the sense in which the complex structure is spectral. (b) Derive the phase velocity and the group velocity from $2\pi\nu_{\Phi} = n(\omega)\omega$, and verify the group velocity on a two-frequency superposition. (c) Take the vacuum limit and check that every relation of Problems 1–3 reduces correctly.

**Solution (a).** The gradient's temporal component acts on a monochromatic wave as
$$
\partial/\partial R_t = -\frac{i}{c(\omega)}\,\partial/\partial r'_t \;\longrightarrow\; -\frac{i}{c(\omega)}\,(-i\omega) = -\frac{\omega}{c(\omega)},
$$
a **real** eigenvalue, so that the operator eigenvalue is $-\frac{\omega}{c(\omega)}e_t + i\vec\nu_\Phi$. The imaginary time axis $i r'_t = i\,c(\omega)\,r'_t$ is scaled by $c(\omega)$, which is different at each frequency; the algebra $\mathbb{B}$ and the scalar $i$ are fixed, and only the embedding of physical time into the imaginary direction changes. This is the precise sense in which the local complex structure is spectral as well as spatial, and it is why the dispersion relation must be imposed frequency by frequency.

**Solution (b).** With $n(\omega) = 1/c(\omega)$ and $2\pi\nu_{\Phi} = n(\omega)\omega$, the phase velocity is
$$
v_p = \frac{\omega}{2\pi\nu_{\Phi}} = \frac{1}{n(\omega)} = c(\omega),
$$
and the group velocity is
$$
\boxed{\;v_g = \frac{d\omega}{dk} = \left(\frac{dk}{d\omega}\right)^{-1}
= \frac{1}{n(\omega) + \omega\,\dfrac{dn}{d\omega}}\;}.
$$
The distinction is not bookkeeping: a single monochromatic wave has no envelope and travels at $v_p$, while a narrow superposition travels at $v_g$. For two frequencies $\omega \pm \delta\omega$ with wave numbers $\nu_{\Phi} \pm \delta \nu_{\Phi}$, the sum of the two real waves factors as
$$
\cos\big((\nu_{\Phi}+\delta \nu_{\Phi})r_z - (\omega+\delta\omega)r'_t/c\big) + \cos\big((\nu_{\Phi}-\delta \nu_{\Phi})r_z - (\omega-\delta\omega)r'_t/c\big)
= 2\cos(\delta \nu_{\Phi}\,r_z - \delta\omega\,r'_t/c)\cos(\nu_{\Phi} z-\omega r'_t/c),
$$
an envelope $\cos(\delta \nu_{\Phi}\,r_z-\delta\omega\,r'_t/c)$ modulating the carrier. The envelope's speed is $\delta\omega/\delta \nu_{\Phi}$, which tends to $v_g = d\omega/dk_\Phi$ as $\delta\omega\to0$. This shows that in a dispersive medium the physically transported energy moves at the group velocity, while the phase of the carrier moves at the phase velocity — a distinction the single-frequency statements of Problems 1–3 cannot display.

**Solution (c).** In vacuum $\epsilon = \mu = 1$, so $c = 1$, $Z = 1$, $n = 1$, and $dn/d\omega = 0$. Then the dispersion relation becomes $4\pi^{2}\nu_{\Phi}^2 = \omega^2$, the impedance relation becomes $\vec H_0 = Z_0^{-1}\vec u_\Phi\times\vec E_0$, the amplitude relation becomes $|\vec E_0| = Z_0|\vec H_0| = |\vec B_0|$, the nullness $\langle\tilde{F}_0\rangle_{\natural} = 0$ is unchanged, $v_p = v_g = 1$, and the gradient's temporal eigenvalue becomes $-\omega$. Every relation reduces to the vacuum statement of the parent articles by the substitution $c\to 1$, $Z\to Z_0$, as it must.

## Problem 5: The Monochromatic and Stationary Field

**Statement.** (a) With the harmonic time dependence $\tilde F = \tilde F_0(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\exp(-i\theta_{\mathrm{pwt}})$ and wave number $2\pi\nu_{\Phi} = \omega/c$, derive the equation satisfied by the complex amplitude and its radiating solution. (b) Take the time-independent limit, recover the Poisson equation and the Newton-potential solution, and exhibit the scalar and vector potentials of the stationary field.

Throughout, $\theta_{\mathrm{pwt}}:=\omega r'_t/c$ is the plane-wave time angle: $\omega$ is real for a monochromatic wave, so the factor $\exp(-i\theta_{\mathrm{pwt}})$ is a phase of modulus one and it is the time part of the plane-wave angle of the full wave form.

**Solution (a).** In the corpus's three-vector form the field satisfies $\partial/\partial R_t\tilde F+\mathrm{rot}\,\tilde F=-\vec j$, with $\vec j = Z\,\vec J_{\mathrm{e}} - i\,\vec J_{\mathrm{m}}$ and $\partial/\partial R_t=-i\partial/\partial r'_t$, where $\vec J_{\mathrm{e}}$ is the electric current density and $\vec J_{\mathrm{m}}$ the magnetic one; in vacuum the impedance $Z$ is one, so the two terms are one current and add. For the harmonic dependence $\partial/\partial R_t=-2\pi\nu_{\Phi}$, so

$$
\mathrm{rot}\,\tilde F - 2\pi\nu_{\Phi}\,\tilde F = -\vec j,
\qquad 2\pi\nu_{\Phi} = \frac{\omega}{c}.
$$

Applying the rotor and using $\mathrm{rot}\,\mathrm{rot} = \mathrm{grad}\,\mathrm{div} - \Delta_\Phi$ turns this into the Helmholtz equation for the amplitude,

$$
\Delta_\Phi\tilde F + 4\pi^{2}\nu_{\Phi}^2\tilde F = \vec{\mathcal S},
\qquad
\vec{\mathcal S} = 2\pi\nu_{\Phi}\,\vec j + \mathrm{rot}\,\vec j + \mathrm{grad}\,R_0,
\qquad
R_0 = i\rho/\epsilon,
$$

with $\rho$ fixed by charge conservation. Its radiating solution is

$$
4\pi\tilde F(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) = -\int \frac{\exp(ikR)}{R}\,\vec{\mathcal S}(\vec y)\,d^3 y,
\qquad R = \|r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z-\vec y\|,
$$

unique in the class of solutions satisfying the Sommerfeld radiation condition. The medium enters only through $2\pi\nu_{\Phi} = \omega/c$: the single constant $c$ replaces the pair $(\epsilon,\mu)$, exactly as in the parent's plane-wave dispersion.

**Solution (b).** For a time-independent field the equation becomes the static pair $\mathrm{rot}\,\tilde F = -\vec j$, $\mathrm{div}\,\tilde F = R_0$, hence the Poisson equation

$$
\boxed{\;\Delta_\Phi\tilde F = \mathrm{rot}\,\vec j + \mathrm{grad}\,R_0\;},
$$

whose solution decaying at infinity is $\tilde F = -(4\pi R)^{-1} * (\mathrm{rot}\,\vec j + \mathrm{grad}\,R_0)$. With $\tilde F = c(\mathrm{grad}\,Ξ - \mathrm{rot}\,\tilde{Ξ})$ and $\mathrm{div}\,\tilde{Ξ} = 0$, the two potentials solve $\Delta_\PhiΞ = R_0/c$ and $\Delta_\Phi\tilde{Ξ} = -\vec j/c$, so each is a Newton potential of its source. The energy density is $\tfrac{\epsilon}{2}\|\tilde F\|^2 = \tfrac{1}{2}(\epsilon\vec E^2 + \mu\vec H^2)$, and the Poynting vector is $\tfrac{c\epsilon}{2}\,i\,\tilde F\times\tilde F^*$. This is the frequency-domain and static counterpart of Problems 1–3: the same complex vector carries the electric and magnetic halves, and the two limits make the "single constant $c$" reading of the medium concrete.

## Where the Parent Leaves a Gap

An exercise that only confirms its parent has not tested it. The computations above confirm the parent's plane-wave *results* — the four conditions, the dispersion relation, the impedance and amplitude relations, the nullness, and the time-averaged energy relation all survived recomputation on oblique, elliptical, and $\epsilon\neq\mu$ cases. What the exercise does *not* find is equally worth recording: the parent's plane-wave section is correct where it is defined, and the gaps are gaps of coverage and of labelling, not false statements. They are stated here rather than smoothed over.

**1. The conditions are asserted, not derived.** The parent writes that for a source-free plane wave "$\tilde\nabla_\Phi\tilde{F} = 0$ is equivalent to the four algebraic conditions", and then lists them. The exercise has derived them (Problem 1), and the derivation shows that the four conditions are not four independent inputs: the scalar part of $\tilde P_{\Phi}\tilde{F}_0 = 0$ and the vector part give two equations, from which the two curl relations follow, and the two transversality conditions then follow from the curl relations. The parent's phrasing suggests four parallel conditions; the algebra gives two, with the others as consequences. This is a difference of presentation, not of content, but it matters for a reader who wants to know what is assumed and what is derived.

**2. The speed must be real, and the absorbing case is outside the framework as written.** Every result above uses the speed $c(\omega) = 1/\sqrt{\epsilon(\omega)\mu(\omega)}$ as a real number, which holds in a transparent frequency window. Near a resonance $\epsilon$ and $\mu$ become complex and with them the speed; the magnetic half $-c\vec B$ then stops being a purely real vector, the electric and magnetic halves of $\tilde{F}$ are no longer purely imaginary and purely real, the split into $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ fails, and $\tilde{F}$ becomes fully complex. The parent states this boundary and declines to pursue the absorbing case; the exercise does not close it either. The consequence for this exercise is explicit: the nullness $\langle\tilde{F}_0\rangle_{\natural} = 0$ of Problem 2, and with it the zero-divisor interpretation of a plane wave, are established for the *real* normalisation only. Whether they survive for a complex speed, and which real slice is physical, are not determined here.

**3. The energy density is the non-dispersive one.** The parent's $W = \frac{1}{2}(\epsilon\vec E^2 + \mu\vec H^2)$ is the non-dispersive expression, and the parent notes that the standard dispersive energy density is the Brillouin form $W = \frac{1}{2}\big(\frac{d(\omega\epsilon)}{d\omega}\vec E^2 + \frac{d(\omega\mu)}{d\omega}\vec H^2\big)$. Problems 3 and 4 therefore prove the conservation law $\tilde\nabla_\Phi\tilde\Sigma_{\Psi} = 0$ and the relation $|\langle\vec S\rangle| = c\langle W\rangle$ for the non-dispersive case, and the group-velocity statement of Problem 4(b) is a statement about the envelope of a superposition rather than about a modification of $\tilde\Sigma_{\Psi}$. How the Brillouin density sits with $\tilde\Sigma_{\Psi}$, and whether the dispersive correction also modifies the power–force density $\tilde{\mathcal F}$, are not worked out in the parent and are not worked out here.

**4. The label "Lorentz invariant" is inherited from the vacuum parent and is not established for the medium.** The parent's notation table lists $I_1 = \vec E^2 - c^2\vec B^2$ and $I_2 = \vec E\cdot\vec B$ as "Lorentz invariants of the field". In a medium with $c \neq 1$ the medium singles out a rest frame, and the physical Lorentz group has invariant speed one, so the vacuum transformation law that establishes the invariance of these quantities does not carry over as a symmetry claim. The parent's body is careful here — it speaks of the wave cone and the zero-divisor cone and does not assert a medium Lorentz group — so the table's label is broader than the body supports. For the running plane wave the tension is harmless because both invariants vanish, $I_1 = I_2 = 0$, and the nullness is a direct computation (Problem 2); but the label should not be read as an established invariance for a general field in a medium. This is recorded as a gap and a doubt, not as a refutation.

The gap that the exercise most wants to flag is the first: a reader of the parent cannot tell which of its plane-wave statements are inputs and which are consequences without doing the derivation that Problem 1 supplies. That is the work this exercise was written to do.

## Further Problems

**1. Oblique incidence and Snell's law.** Use the parent's interface conditions — continuity of the tangential components of $\vec E$ and $\vec H$ and of the normal components of $\vec D$ and $\vec B$ — to derive Snell's law $n_1\sin\theta_1 = n_2\sin\theta_2$ and, at normal incidence, the Fresnel coefficients $r = (Z_2-Z_1)/(Z_2+Z_1)$, $r'_t = 2Z_2/(Z_1+Z_2)$ with $R+T=1$. Show where in the derivation the discontinuity of the local speed $c$ and of the impedance $Z$ enters, since $\tilde{F}$ is not itself continuous across the interface.

**2. Evanescent waves.** In total internal reflection the transmitted wavevector has a component normal to the interface that is imaginary, so $\vec\nu_\Phi$ is no longer real. Repeat Problem 1 with one component of $\vec\nu_\Phi$ imaginary, and determine which of the parent's statements — transversality, the curl relations, the dispersion relation, the nullness $\langle\tilde{F}_0\rangle_{\natural} = 0$ — survive. The decay of the amplitude in the transverse direction is not radiative transport, and the energy relation of Problem 3 is expected to change; state precisely how.

**3. The absorbing case.** Let $\epsilon$ and $\mu$ be complex. Show explicitly that the electric and magnetic halves of $\tilde{F}$ leave $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ respectively, identify the obstacle to defining a real field strength, and determine what the framework's complexified extension requires to fix a physical real slice. This is the parent's declared boundary; it is not a computation with a settled answer in the framework as written.

**4. The Brillouin energy and the conservation law.** Replace the non-dispersive $W$ by the Brillouin expression and determine whether the biquaternionic energy–momentum and the source-free law $\tilde\nabla_\Phi\tilde\Sigma_{\Psi} = 0$ still hold for a monochromatic wave in a dispersive medium, and what additional term the dispersive correction forces. This is the natural continuation of gap 3.

**5. The normalisation question.** The parent uses the absolute normalisation $\tilde{F} = i\vec E - c\vec B$, in which both halves are field strengths. Repeat the plane-wave construction with the optics normalisation, in which the electric half is weighted by the square root of the permittivity $\epsilon$ and the magnetic half by the square root of the permeability $\mu$, and determine which statements — the nullness, the equal-magnitude balance of the halves, the energy–momentum identity — are normalisation-independent and which are not.

**6. A wave packet and the group velocity.** Construct a normalised Gaussian superposition of plane waves around $\omega_0$ in a medium with a prescribed $n(\omega)$, compute the envelope motion to first order in the bandwidth, and check that it travels at $v_g$. Then ask whether the spectral family of embeddings $r'_t \mapsto i\,c(\omega)\,r'_t$ has any content beyond the bookkeeping of a family of distinct monochromatic problems.

**7. The chiral medium and the two wavenumbers.** Replace the constitutive relations of Problem 1 by the Drude–Born–Fedorov form $\vec D=\epsilon(\vec E+\beta\,\mathrm{rot}\,\vec E)$, $\vec B=\mu(\vec H+\beta\,\mathrm{rot}\,\vec H)$ of the parent's section *A Chiral Medium*. Show that a circularly polarized plane wave with $\vec u\times\vec E_0=-is\,\vec E_0$, $s=\pm1$, satisfies the two curl equations for the single wavenumber $\nu_{\Phi}^{s}=\nu_{\Phi}/(1-s \nu_{\Phi}\beta)$, so that the two handednesses carry the two refractive indices $n_s=1/(1-s\beta\omega/c)$, that is $2\pi\nu_{\Phi}^{s}=n_s\,\omega/c$, with $s=+1$ the branch $\nu_{\Phi}^-$ and $s=-1$ the branch $\nu_{\Phi}^+$ of *Maxwell’s Equations in Chiral Media*; the medium is then circularly birefringent; check that at $\beta=0$ the two branches collapse to Problem 1. Then diagonalize the system by setting $Ξ=\vec E+iZ\vec H$ and $\tilde{Ξ}=\vec E-iZ\vec H$: show that $Ξ=-i\tilde F$ and $\tilde{Ξ}=i\tilde F^{*}$ are the field strength and its complex conjugate up to one constant, that they solve $(D_3-2\pi\nu_{\Phi}^-)Ξ=0$ and $(D_3+2\pi\nu_{\Phi}^+)\tilde{Ξ}=0$ with $\nu_{\Phi}^+=\nu_{\Phi}/(1+\nu_{\Phi}\beta)$, $\nu_{\Phi}^-=\nu_{\Phi}/(1-\nu_{\Phi}\beta)$, and that each is divergence-free and an eigenvector of the curl. Finally determine which of the plane-wave conclusions of Problems 1–3 survive the change of constitutive relations: the transversality conditions are unchanged, the nullness $\langle\tilde F_0\rangle_{\natural}=0$ survives for each circular polarization, and the impedance relation $\vec H_0=Z^{-1}\vec u_\Phi\times\vec E_0$ is replaced by a handedness-dependent one.

## Checks

1. **The gradient eigenvalue.** $\partial/\partial R_t\exp(i\theta_{\mathrm{pwp}})=-(\omega/c)\exp(i\theta_{\mathrm{pwp}})$ and $\partial/\partial R_j\exp(i\theta_{\mathrm{pwp}})=2\pi i\nu_{j}\exp(i\theta_{\mathrm{pwp}})$, so $\tilde\nabla_\Phi\to i\tilde P_{\Phi}=-(\omega/c)e_t+2\pi i\vec\nu_\Phi$.
2. **The two curls.** Substituting $\tilde F_0=i\vec E_0-c\vec B_0$ into $2\pi\vec\nu_\Phi\times\tilde F_0=-(i\omega/c)\tilde F_0$ separates into $2\pi\vec\nu_\Phi\times\vec E_0=\omega\vec B_0$ and $2\pi\vec\nu_\Phi\times\vec B_0=-(\omega/c^2)\vec E_0$, i.e. $2\pi\vec\nu_\Phi\times\vec E_0=\omega\mu\vec H_0$, $2\pi\vec\nu_\Phi\times\vec H_0=-\omega\epsilon\vec E_0$.
3. **Transversality.** Dotting the two curls with $\vec\nu_\Phi$ kills the left sides, so $\vec\nu_\Phi\cdot\vec H_0=0$ and $\vec\nu_\Phi\cdot\vec E_0=0$; the scalar equation $2\pi\vec\nu_\Phi\cdot\tilde F_0=0$ is then automatic.
4. **The dispersion.** $\vec\nu_\Phi\times(\vec\nu_\Phi\times\vec E_0)=-\nu_{\Phi}^2\vec E_0$ on the left and $-\omega^2\epsilon\mu\vec E_0$ on the right give $4\pi^{2}\nu_{\Phi}^2=\omega^2\epsilon\mu=\omega^{2}$.
5. **The impedance.** $2\pi\nu_{\Phi}/(\omega\mu)=1/(c\mu)=1/Z$, so $\vec H_0=(2\pi\nu_{\Phi}/\omega\mu)\vec u_\Phi\times\vec E_0=Z^{-1}\vec u_\Phi\times\vec E_0$.
6. **The amplitudes.** $|\vec u_\Phi\times\vec E_0|=|\vec E_0|$ gives $|\vec H_0|=|\vec E_0|/Z$, and $\mu/Z=\mu/(c\mu)=1/c$ gives $|\vec B_0|=|\vec E_0|/c$; hence $|\vec E_0|=Z|\vec H_0|=c|\vec B_0|$.
7. **The nullness.** With $\tilde F_0=i(\vec E_0+i\vec u_\Phi\times\vec E_0)$ and $(\vec u_\Phi\times\vec E_0)^2=\vec u_\Phi^2\vec E_0^2-(\vec u_\Phi\cdot\vec E_0)^2=\vec E_0^2$, the expansion $\vec N_0\cdot\vec N_0=\vec E_0^2-(\vec u_\Phi\times\vec E_0)^2+2i\,\vec E_0\cdot(\vec u_\Phi\times\vec E_0)$ is $\vec E_0^2-\vec E_0^2+0=0$, so $\langle\tilde F_0\rangle_{\natural}=-\vec N_0\cdot\vec N_0=0$.
8. **The nilpotency.** For a pure vector $\tilde F_0^2=-\vec F_0\cdot\vec F_0=-\langle\tilde F_0\rangle_{\natural}=0$, so a running plane wave is a zero divisor.
9. **The time averages.** $\mu/Z^2=\epsilon$ makes $\langle W\rangle=\tfrac14(2\epsilon)|\vec E_0|^2=\tfrac{\epsilon}{2}|\vec E_0|^2$ and $\langle\vec S\rangle=|\vec E_0|^2\vec u_\Phi/(2Z)$, so $c\langle W\rangle=(c\epsilon/2)|\vec E_0|^2=|\vec E_0|^2/(2Z)=|\langle\vec S\rangle|$.
10. **The energy–momentum biquaternion.** $\tilde F\tilde F^{*}=(2W/\epsilon)e_t+(2i/c\epsilon)\vec S$ with $\vec S=cW\vec u_\Phi$ gives $\tilde\Sigma_{\Psi}=\tfrac12\tilde F\tilde F^{*}=(W/\epsilon)(e_t+i\vec u_\Phi)$.
11. **Its conservation.** $\tilde P_{\Phi}(e_t+i\vec u_\Phi)=\tfrac{i\omega}{c}e_t-\tfrac{\omega}{c}\vec u_\Phi+2\pi\vec\nu_\Phi+i\,2\pi\vec\nu_\Phi\vec u_\Phi$, and $\vec\nu_\Phi\vec u_\Phi=-\nu_{\Phi}e_t$ turns it into $i(\omega/c-2\pi\nu_{\Phi})e_t+2\pi(\vec\nu_\Phi-\nu_{\Phi}\vec u_\Phi)=0$ because $2\pi\nu_{\Phi}=\omega/c$ and $\vec\nu_\Phi=\nu_{\Phi}\vec u_\Phi$.
12. **Its nullness.** $\langle\tilde\Sigma_{\Psi}\rangle_{\natural}=(W^2/\epsilon^2)(1+(i\vec u_\Phi)^2)=(W^2/\epsilon^2)(1-\vec u_\Phi\cdot\vec u_\Phi)=(W^2/\epsilon^2)(1-1)=0$.
13. **The standing wave.** $\vec E^2-c^2\vec B^2=4E_0^2(\cos^2\kappa z\cos^2\omega r'_t/c-\sin^2\kappa z\sin^2\omega r'_t/c)$ equals $+2E_0^2$ at $\kappa z=\pi/4$, $\omega r'_t/c=0$ and $-2E_0^2$ at $\kappa z=\pi/4$, $\omega r'_t/c=\pi/2$, so it is not identically zero and the standing wave is not null.
14. **The dispersive velocities.** $v_p=\omega/(2\pi\nu_{\Phi})=1/n$ and $v_g=(dk/d\omega)^{-1}=1/(n+\omega\,dn/d\omega)$; in vacuum $n=1$ and $dn/d\omega=0$, so $v_p=v_g=1$.

## Summary

For a source-free monochromatic plane wave $\tilde{F} = \tilde{F}_0\,\exp(i\theta_{\mathrm{pwp}})$ in a homogeneous medium, the biquaternionic Maxwell equation reduces to the algebraic annihilation $\tilde P_{\Phi}\tilde{F}_0 = 0$, where $\tilde P_{\Phi} = \frac{i\omega}{c}e_t + 2\pi\vec\nu_\Phi \in \mathbb{B}_{\Phi}$ is the four-wavevector. Its scalar and vector parts give the two curl conditions
$$
2\pi\vec\nu_\Phi\times\vec E_0 = \omega\mu\,\vec H_0,
\qquad
2\pi\vec\nu_\Phi\times\vec H_0 = -\omega\epsilon\,\vec E_0,
$$
from which the transversality conditions $\vec\nu_\Phi\cdot\vec E_0 = \vec\nu_\Phi\cdot\vec H_0 = 0$ and the dispersion relation $2\pi\nu_{\Phi} = \omega/c$ follow. The impedance relation $\vec H_0 = Z^{-1}\vec u_\Phi\times\vec E_0$ gives $|\vec E_0| = Z|\vec H_0| = c|\vec B_0|$, the two halves $i\vec E_0$ and $-c\vec B_0$ have equal magnitude, and the amplitude is the null combination $\tilde{F}_0 = i(\vec E_0 + i\vec u_\Phi\times\vec E_0)$.

The amplitude is a zero divisor: $\langle\tilde{F}_0\rangle_{\natural} = -\,\vec N_0\cdot\vec N_0 = 0$ and $\tilde{F}_0^2 = 0$, and the null four-wavevector annihilates it, $\tilde P_{\Phi}\tilde{F}_0 = 0$, with $\langle\tilde P_{\Phi}\rangle_{\natural} = 0$. A standing wave in the same medium is not null, so the nullness is specific to the single running plane wave. The energy density and flux satisfy $\vec S = cW\vec u_\Phi$ and, on time average, $|\langle\vec S\rangle| = c\langle W\rangle$; the energy–momentum biquaternion is $\tilde\Sigma_{\Psi} = (W/\epsilon)(e_t + i\vec u_\Phi)$, it is conserved, $\tilde\nabla_\Phi\tilde\Sigma_{\Psi} = 0$, and it is itself null, $\langle\tilde\Sigma_{\Psi}\rangle_{\natural} = 0$. In a dispersive medium the temporal eigenvalue of the gradient is $-\omega/c(\omega)$, the phase velocity is $c(\omega)$, the group velocity is $1/(n + \omega\,dn/d\omega)$, and the vacuum limit $c\to 1$, $Z\to Z_0$, $n\to1$ recovers every statement. Problem 5 extends the same complex vector to harmonic and static fields: the complex amplitude obeys a Helmholtz equation with the radiating kernel $\exp(ik_\Phi R)/R$, its static limit is the Poisson equation solved by Newton potentials, and throughout the medium enters only through $2\pi\nu_{\Phi} = \omega/c$ — the "single constant $c$" interpretation made concrete.

The exercise confirms the parent's plane-wave results on cases the parent did not use, and it reports the parent's gaps rather than closing them: the conditions are derived here but asserted there; the absorbing case lies outside the real normalisation; the energy density used is non-dispersive; and the "Lorentz invariant" label of the notation table is inherited from the vacuum setting and is not established for a medium.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$, $\vec e_j \vec e_{\imath} = -\delta_{j\imath}e_t + \epsilon_{j\imath m}\vec e_m$ |
| $i$ | Scalar imaginary, $i^2 = -1$ |
| $\mathbb{B}_{\Phi}, \mathbb{B}_{\Psi}$ | Anti-Hermitian (material) and Hermitian (informational) subspaces |
| $\mathbb{B}_{H}, \mathbb{B}_{C}$ | Real-quaternion subspace, scalar subspace |
| $\tilde\nabla_\Phi, (\tilde\nabla_\Phi)^{\natural}, \Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ | Biquaternionic gradient, its quaternion conjugate, d'Alembertian |
| $\partial/\partial R_t = -i\partial/\partial r'_t$ | Temporal component of the gradient (medium) |
| $\tilde{F} = i\,\vec E - c\,\vec B = i\,\vec E - Z\,\vec H$ | Field-strength biquaternion (pure vector) |
| $\tilde{F}_0$ | Plane-wave amplitude of the field strength |
| $\vec E_0, \vec H_0, \vec B_0 = \mu\vec H_0$ | Complex amplitudes; $\vec B_0$ the magnetic induction amplitude |
| $\epsilon, \mu$ | Permittivity and permeability of the medium |
| $c = 1/\sqrt{\epsilon\mu}$ | Speed of light in the medium; the vacuum value is one |
| $Z = \sqrt{\mu/\epsilon}$ | Wave impedance of the medium; $1$ in vacuum |
| $n(\omega) = 1/c(\omega)$ | Refractive index |
| $\vec\nu_\Phi, \omega, \vec u_\Phi = \vec\nu_\Phi/\lvert\vec\nu_\Phi\rvert$ | Wavevector, angular frequency, unit wavevector |
| $\tilde P_{\Phi} = \frac{i\omega}{c}e_t + 2\pi\vec\nu_\Phi$ | Four-wavevector biquaternion, in $\mathbb{B}_{\Phi}$ |
| $\tilde{A}_{\Phi} = i\,a'_te_t + \vec A$ | Potential biquaternion |
| $\vec j = Z\,\vec J_{\mathrm{e}} - i\,\vec J_{\mathrm{m}}$ | Complex current of the field equation; both terms one current |
| $2\pi\nu_{\Phi} = \omega/c=n(\omega)\omega$ | Wave number in the medium |
| $\nu_{\Phi,\pm}=\nu_{\Phi}/(1\pm \nu_{\Phi}\beta)$ | The two chiral wave numbers; $\nu_{\Phi}^{s}$ with $s=\mp1$ |
| $Ξ, \tilde{Ξ}$ | Scalar and vector potentials of the stationary field |
| $\tilde J_{\Phi} = ic\rho\,e_t + \vec J$ | Four-current; the source is $Z\,\tilde J_{\Phi} = i\rho/\epsilon + Z\vec J$ |
| $\vec N = \vec E + ic\vec B$, $\tilde{F} = i\,\vec N$ | Riemann–Silberstein vector and the field strength |
| $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural}$ | Biquaternion norm (complex scalar) |
| $I_1 = \vec E^2 - c^2\vec B^2$, $I_2 = \vec E\cdot\vec B$ | Field invariants (see gap 4 on the medium setting) |
| $W = \frac{1}{2}(\epsilon\vec E^2 + \mu\vec H^2)$ | Electromagnetic energy density |
| $\vec S = \vec E\times\vec H$ | Poynting vector |
| $\tilde\Sigma_{\Psi} = \frac{1}{2}\tilde{F}\tilde{F}^{*} = \frac{W}{\epsilon}\,e_t + \frac{i}{c\epsilon}\vec S$ | Energy–momentum biquaternion, in $\mathbb{B}_{\Psi}$ |
| $v_p = \omega/\nu_{\Phi} = c(\omega)$, $v_g = 1/(n + \omega\,dn/d\omega)$ | Phase and group velocities |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

The further reading of this exercise is the parent and companion articles of this series, all present in `articles_physics/`; the standard textbook references for media, dispersion, and the Fresnel coefficients are listed in the Further Reading sections of those articles.

- [Introduction to the Biquaternion Universe](introduction-to-the-biquaternion-universe.html) — the algebra, the two sectors, and the local complex structure.
- [Four-Vectors and the Interval](four-vectors-and-the-interval.html) — the four-vectors, including the four-wavevector, and the light cone as the zero-divisor cone.
- [States, Observables and the Born Weight](states-observables-and-the-born-weight.html) — the Hermitian subspace, the conjugation action, and the pairing formula.
- [Maxwell's Equations in the Biquaternionic Formulation](maxwells-equations-in-the-biquaternionic-formulation.html) — the field strength, the source, the gradient, the structure, and the energy–momentum biquaternion.
- [The Field-Strength Biquaternion and Its Invariants](the-field-strength-biquaternion-and-its-invariants.html) — the biquaternion norm, the Riemann–Silberstein vector, and the invariant classification of the field.
- [Electromagnetism in Media: The Local Complex Structure at Work](electromagnetism-in-media-the-local-complex-structure-at-work.html) — the direct parent: the medium parameters, dispersion, interfaces, and the plane-wave conventions applied here.
- [Exercise: The Electromagnetic Energy–Momentum Tensor](exercise-the-electromagnetic-energy-momentum-tensor.html) — the rank-two energy–momentum tensor built from $\tilde{F}$, whose four-component biquaternionic counterpart appears in Problem 3.
