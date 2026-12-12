# __Exercise: The Relativistic Doppler Effect__

----> <a href="../articles_physics_simplified/exercise-the-relativistic-doppler-effect_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This is one of the exercises in the relativity series. It is a set of worked problems in the relativistic Doppler effect, using the framework and the notation of the companion articles *Relativistic Mechanics in Biquaternionic Form* and *The Lorentz Transformation as a Biquaternionic Rotation*. Those two articles are the parents of this exercise: they set up the four-vectors of $\mathbb{B}_{\Phi}$ and the boost rotor that acts on them, and what follows applies them to the light of a moving source. Nothing new is introduced, and every result below is obtained from the tools already defined there.

**What is assumed.** The algebra, the sectors and the biquaternion norm are those of *Algebra and Element Conventions* and *Norm and Pairing Conventions*, and none is restated here. The four-wavevector $\tilde P_{\Phi} = i\omega/c\,e_t + 2\pi\vec\nu_\Phi$ from the table of four-vectors in *Four-Vectors and the Interval*. The rotor conjugation $\tilde{Q} \mapsto \tilde U_{\Psi,\mathrm b}\tilde{Q}\tilde U_{\Psi,\mathrm b}^{*}$ by the Lorentz rotor $\tilde U_{\Psi,\mathrm b}$, with $\tilde U_{\Psi,\mathrm b}\tilde U_{\Psi,\mathrm b}^{\natural} = e_t$, and the boost biquaternion
$$
\tilde U_{\Psi,\mathrm b} = \cosh\frac{\theta_{\mathrm{rap}}}{2} + i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u,
\qquad
\tanh\theta_{\mathrm{rap}} = v_b,
\qquad
\cosh\theta_{\mathrm{rap}}=(1-\tanh^{2}\theta_{\mathrm{rap}})^{-1/2},
\qquad
\sinh\theta_{\mathrm{rap}} = \cosh\theta_{\mathrm{rap}}\tanh\theta_{\mathrm{rap}} .
$$
Throughout, $c = 1/\sqrt{\epsilon\mu}$ is the speed of light in the medium; the numerical instance is in vacuum, where $c = 1$.

**What is to be shown.** The problems are: (1) the four-wavevector, its null biquaternion norm, its invariant phase, and an invariant expression for the frequency an observer measures; (2) the boost of the four-wavevector and the general Doppler formula; (3) the longitudinal case; (4) the transverse case — which is in fact *two* inequivalent cases; (5) aberration and the forward cone; (6) a numerical instance and the non-relativistic limit. Each problem is stated and then solved in full; the value of an exercise article is in the solutions.

**Notation for the problem.** A **source** is at rest in the *source frame* and emits monochromatic plane light of angular frequency $\omega_0$ and wavevector $2\pi\vec\nu_{t}^{\prime} = (\omega_0/c)\vec u_{\Phi,0}$. An **observer** is at rest in the *observer frame*, which moves with constant velocity $\vec v_b$ relative to the source frame; $v_b = |\vec v_b|$, $\tanh\theta_{\mathrm{rap}} = v_b$, $\cosh\theta_{\mathrm{rap}}=(1-\tanh^{2}\theta_{\mathrm{rap}})^{-1/2}$. The angle $\theta$ is measured **in the source frame** between $\vec v_b$ and the propagation direction $\vec u_{\Phi,0}$. Quantities with subscript $2$ refer to the observer frame, $\mathcal O_2$. A receding observer has $\theta = 0$; an approaching one has $\theta = \pi$.

## Problem 1: The Four-Wavevector, the Phase, and the Frequency Invariant

**Statement.** (a) Write $\tilde P_{\Phi}$ and show that light has $\langle\tilde P_{\Phi}\rangle_{\natural} = 0$. (b) Define the phase of the plane wave and show that it is invariant under a rotor conjugation. (c) Show that an observer of four-velocity $\tilde{V}_{\Phi}$ measures the frequency
$$
\omega_{\mathrm{obs}} = -\,\mathrm{Sc}\!\left(\tilde P_{\Phi}\tilde{V}_{\Phi}^{\natural}\right),
$$
and check the formula both in the observer's rest frame and in the source frame.

**Solution (a).** The four-wavevector is the element of $\mathbb{B}_{\Phi}$
$$
\tilde P_{\Phi} = \frac{i\omega}{c}\,e_t + 2\pi\vec\nu_\Phi,
\qquad
2\pi\vec\nu_\Phi = 2\pi\nu_{\Phi x}\vec e_x + 2\pi\nu_{\Phi y}\vec e_y + 2\pi\nu_{\Phi z}\vec e_z,
\qquad
2\pi\nu_{\Phi} = |2\pi\vec\nu_\Phi| .
$$
Its biquaternion norm is
$$
\langle\tilde P_{\Phi}\rangle_{\natural} = \tilde P_{\Phi}\tilde P_{\Phi}^{\natural} = \left(\frac{i\omega}{c}\right)^2 + 4\pi^{2}\nu_{\Phi}^{2} = -\frac{\omega^2}{c^2} + 4\pi^{2}\nu_{\Phi}^2 .
$$
For light in a medium of local speed $c = 1/\sqrt{\epsilon\mu}$ the dispersion relation is $2\pi\nu_{\Phi} = \omega/c$, so
$$
\langle\tilde P_{\Phi}\rangle_{\natural} = 0 :
$$
the four-wavevector of light is a **null** element of $\mathbb{B}_{\Phi}$, i.e. a zero divisor of the algebra, exactly as the light cone of Minkowski space is the zero-divisor cone (see *Four-Vectors and the Interval* and the mass-shell relation of *Relativistic Mechanics in Biquaternionic Form*). The contrast with matter is instructive: for a massive particle the norm is $\langle\tilde P_{\Phi}\rangle_{\natural}  = -m^{2}c^{2}$, a fixed negative value, whereas for light it vanishes. The null condition is what makes the Doppler problem a one-parameter problem in each direction: the shift depends only on the direction of $\vec\nu_\Phi$, through the angle $\theta$, and on $\tanh\theta_{\mathrm{rap}}$, not on the magnitude $\nu_{\Phi}$.

**Solution (b).** Fix the plane-wave convention $\propto \exp(i\theta_{\mathrm{inv}})$ with the invariant angle $\theta_{\mathrm{inv}}=Ξ$ real because it is a frequency times a time minus a wave vector times a position, and with
$$
Ξ = \mathrm{Sc}\!\left(\tilde P_{\Phi}\tilde{R}_\Phi^{\natural}\right)
= \left(\frac{i\omega}{c}\right)(i r'_{t}) + 2\pi\vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)
= 2\pi\vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) - \omega r'_t/c ,
\qquad
\tilde R_\Phi = i r'_{t}\,e_t + (r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z) .
$$
Let $\tilde U$ be any unit-norm biquaternion and let $\tilde P_{\Phi,2} = \tilde U\tilde P_{\Phi}\tilde U^{*}$, $\tilde{R}_{\Phi,2} = \tilde U\tilde R_\Phi\tilde U^{*}$. Then
$$
\tilde P_{\Phi,2}{\tilde{R}_{\Phi,2}^{\natural}}
= \tilde U\tilde P_{\Phi}\tilde U^{*}\;\bigl(\tilde U\tilde R_\Phi\tilde U^{*}\bigr)^{\natural}
= \tilde U\tilde P_{\Phi}\tilde U^{*}\,\bigl(\tilde U^{*}\bigr)^{\natural}\,\tilde{R}_\Phi^{\natural}\,\tilde U^{\natural} .
$$
Since $\tilde U^{*} = \overline{\tilde U^{\natural}}$ and quaternion and complex conjugation commute, $\bigl(\tilde U^{*}\bigr)^{\natural} = \overline{\bigl(\tilde U^{\natural}\bigr)^{*}} = \bar{\tilde U}$; hence the inner pair collapses,
$$
\tilde U^{*}\bigl(\tilde U^{*}\bigr)^{\natural} = \overline{\tilde U^{\natural}}\,\bar{\tilde U} = \overline{\tilde U^{\natural}\tilde U} = \tilde U^{\natural}\tilde U = e_t ,
$$
so $\tilde P_{\Phi,2}{\tilde{R}_{\Phi,2}^{\natural}} = \tilde U(\tilde P_{\Phi}\tilde{R}_\Phi^{\natural})\tilde U^{\natural}$. The scalar projection is cyclic, $\mathrm{Sc}(PAP) = \mathrm{Sc}(AP^2)$, and with $P\bar{P} = e_t$,
$$
\mathrm{Sc}\!\left(\tilde U\,(\tilde P_{\Phi}\tilde{R}_\Phi^{\natural})\,\tilde U^{\natural}\right)
= \mathrm{Sc}\!\left((\tilde P_{\Phi}\tilde{R}_\Phi^{\natural})\,\tilde U^{\natural}\tilde U\right)
= \mathrm{Sc}\!\left(\tilde P_{\Phi}\tilde{R}_\Phi^{\natural}\right) .
$$
Hence $Ξ_2 = Ξ$: the phase is a scalar of the algebra and of the Lorentz group. This is the biquaternion form of the statement that the phase of a plane wave is an invariant, and it is what makes the transformation of the frequency a transformation of the four-wavevector alone.

**Solution (c).** Let the observer carry the timelike four-velocity $\tilde{V}_{\Phi} = \cosh\theta_{\mathrm{rap}}(ic\,e_t + \vec v_{\mathrm{obs},b})$, normalized by $\langle\tilde{V}_{\Phi}\rangle_{\natural} = -c^2$. In the observer's rest frame $\tilde{V}_{\Phi} = ic\,e_t$ and $\tilde{V}_{\Phi}^{\natural} = ic\,e_t$, so
$$
-\,\mathrm{Sc}\!\left(\tilde P_{\Phi}\tilde{V}_{\Phi}^{\natural}\right)
= -\,\mathrm{Sc}\!\left(\left(\frac{i\omega}{c}e_t + 2\pi\vec\nu_\Phi\right)(ic\,e_t)\right)
= -\,\mathrm{Sc}\!\left(-\,\omega\,e_t + ic\,2\pi\vec\nu_\Phi\right)
= \omega ,
$$
which is the frequency that frame assigns to the wave. In the source frame the same observer has four-velocity $\tilde{V}_{\Phi} = \cosh\theta_{\mathrm{rap}}(ic\,e_t + \vec v_b)$ with $\tilde{V}_{\Phi}^{\natural} = \cosh\theta_{\mathrm{rap}}(ic\,e_t - \vec v_b)$, and
$$
\mathrm{Sc}\!\left(\tilde P_{\Phi}\tilde{V}_{\Phi}^{\natural}\right)
= \left(\frac{i\omega_0}{c}\right)(\cosh\theta_{\mathrm{rap}} ic) - 2\pi\vec\nu_{t}^{\prime}\cdot(-\cosh\theta_{\mathrm{rap}}\vec v_b)
= -\cosh\theta_{\mathrm{rap}}\omega_0 + \cosh\theta_{\mathrm{rap}}2\pi\vec\nu_{t}^{\prime}\cdot\vec v_b
= -\cosh\theta_{\mathrm{rap}}\omega_0\left(1 - \tanh\theta_{\mathrm{rap}}\cos\theta\right),
$$
using $2\pi\vec\nu_{t}^{\prime}\cdot\vec v_b = (\omega_0/c)v_b\cos\theta = \omega_0\tanh\theta_{\mathrm{rap}}\cos\theta$. Therefore
$$
\boxed{\;\omega_{\mathrm{obs}} = -\,\mathrm{Sc}\!\left(\tilde P_{\Phi}\tilde{V}_{\Phi}^{\natural}\right)
= \cosh\theta_{\mathrm{rap}}\,\omega_0\left(1 - \tanh\theta_{\mathrm{rap}}\cos\theta\right)\;}
$$
The frequency measured by an observer is thus an invariant contraction of the wave four-vector with the observer's four-velocity. This is the general Doppler formula, obtained without choosing a frame and without composing a boost; Problem 2 obtains the same result from the rotor, and the agreement is a check on the boost-direction convention.

## Problem 2: The Boost of the Four-Wavevector and the General Formula

**Statement.** (a) State the rotor conjugation for a boost and the component action it induces on a general element of $\mathbb{B}_{\Phi}$. (b) Apply it to $\tilde P_{\Phi}$ and derive the frequency and wavevector in the observer frame. (c) Show that the transformed wavevector is again null. (d) Verify the result against the invariant formula of Problem 1.

**Solution (a).** The boost with velocity $\vec v_b$ is generated by the Hermitian unit-norm biquaternion of the Introduction, $\tilde U_{\Psi,\mathrm b}^{*} = \tilde U_{\Psi,\mathrm b}$, so the rotor conjugation is $\tilde Q_2 = \tilde U_{\Psi,\mathrm b}\tilde Q_1\tilde U_{\Psi,\mathrm b}^{*} = \tilde U_{\Psi,\mathrm b}\tilde Q_1\tilde U_{\Psi,\mathrm b}$. Write a general element of $\mathbb{B}_{\Phi}$ as $\tilde Q_1 = ia\,e_t + \vec A$ with $a$ real and $\vec A$ real, and split
$$
A_\parallel = \vec u\cdot\vec A,
\qquad
\vec A_\parallel = A_\parallel\vec u,
\qquad
\vec A_\perp = \vec A - \vec A_\parallel .
$$
Then
$$
a_2 = \cosh\theta_{\mathrm{rap}}\left(a - \tanh\theta_{\mathrm{rap}} A_\parallel\right),
\qquad
A_{2,\parallel} = \cosh\theta_{\mathrm{rap}}\left(A_\parallel - \tanh\theta_{\mathrm{rap}} a\right),
\qquad
\vec A_{2,\perp} = \vec A_\perp .
$$
Equivalently, in vector form,
$$
a_2 = \cosh\theta_{\mathrm{rap}}\left(a - \frac{\vec v_b\cdot\vec A}{c}\right),
\qquad
\vec A_2 = \vec A + \frac{\cosh\theta_{\mathrm{rap}}-1}{v_b^2}\left(\vec v_b\cdot\vec A\right)\vec v_b - \cosh\theta_{\mathrm{rap}}\frac{a}{c}\,\vec v_b .
$$
For the four-potential ($a = a'_t = \xi_{\mathrm{scp}}/c$, $\vec A$ the vector potential) these are precisely the component formulas that the parent *The Lorentz Transformation as a Biquaternionic Rotation* verifies against the rotor conjugation. The same rotor acts on every element of $\mathbb{B}_{\Phi}$ — the parent states this for the four-position, four-velocity, four-momentum, four-force, four-potential, and four-current — so the component action holds for any four-vector, and in particular for the four-wavevector.

The scalar component is easily checked directly. Because $\mathrm{Sc}$ is cyclic,
$$
\mathrm{Sc}(\tilde Q_2) = \mathrm{Sc}\!\left(\tilde U_{\Psi,\mathrm b}\tilde Q_1\tilde U_{\Psi,\mathrm b}\right) = \mathrm{Sc}\!\left(\tilde Q_1\tilde U_{\Psi,\mathrm b}^2\right),
$$
and $\tilde U_{\Psi,\mathrm b}^2 = \cosh\theta_{\mathrm{rap}} + i\sinh\theta_{\mathrm{rap}}\,\vec u = \cosh\theta_{\mathrm{rap}} + i\cosh\theta_{\mathrm{rap}}\tanh\theta_{\mathrm{rap}}\vec u$. Hence
$$
\mathrm{Sc}\!\left((ia + \vec A)(\cosh\theta_{\mathrm{rap}} + i\cosh\theta_{\mathrm{rap}}\tanh\theta_{\mathrm{rap}}\vec u)\right)
= i\cosh\theta_{\mathrm{rap}} a + i\cosh\theta_{\mathrm{rap}}\tanh\theta_{\mathrm{rap}}\,\mathrm{Sc}\!\left(\vec A\vec u\right)
= i\cosh\theta_{\mathrm{rap}} a - i\cosh\theta_{\mathrm{rap}}\tanh\theta_{\mathrm{rap}} A_\parallel
= i\cosh\theta_{\mathrm{rap}}\left(a - \tanh\theta_{\mathrm{rap}} A_\parallel\right),
$$
since the scalar part of $\vec A\vec u$ is $-\vec A\cdot\vec u = -A_\parallel$. This is the first of the component equations; the remaining two are obtained from the same multiplication and reproduce the standard Lorentz boost.

**Solution (b).** Apply the component action with $a = \omega_0/c$ and $\vec A = 2\pi\vec\nu_{t}^{\prime} = (\omega_0/c)\vec u_{\Phi,0}$. With $A_\parallel = (\omega_0/c)\cos\theta$,
$$
\frac{\omega_2}{c} = \cosh\theta_{\mathrm{rap}}\left(\frac{\omega_0}{c} - \tanh\theta_{\mathrm{rap}}\frac{\omega_0}{c}\cos\theta\right)
\quad\Longrightarrow\quad
\boxed{\;\omega_2 = \cosh\theta_{\mathrm{rap}}\,\omega_0\left(1 - \tanh\theta_{\mathrm{rap}}\cos\theta\right)\;}
$$
and
$$
\nu_{\Phi,2\parallel} = \cosh\theta_{\mathrm{rap}}\left(\frac{\omega_0}{c}\cos\theta - \tanh\theta_{\mathrm{rap}}\frac{\omega_0}{c}\right)
= \frac{\omega_0}{c}\,\cosh\theta_{\mathrm{rap}}\left(\cos\theta - \tanh\theta_{\mathrm{rap}}\right),
\qquad
\vec\nu_{\Phi,2\perp} = \frac{\omega_0}{c}\,\vec u_{\Phi,0\perp} .
$$
In the longitudinal case $\theta = 0$ or $\pi$ the transverse part vanishes; in general a ray that is transverse in one frame acquires a longitudinal component in the other, which is the aberration of Problem 5.

**Solution (c).** The biquaternion norm is preserved because $\tilde U_{\Psi,\mathrm b}\tilde U_{\Psi,\mathrm b}^{\natural} = e_t$:
$$
\langle\tilde P_{\Phi,2}\rangle_{\natural} = \tilde U_{\Psi,\mathrm b}\tilde P_{\Phi}\tilde U_{\Psi,\mathrm b}^{*}\overline{\tilde U_{\Psi,\mathrm b}\tilde P_{\Phi}\tilde U_{\Psi,\mathrm b}^{*}}
= \tilde P_{\Phi}\tilde P_{\Phi}^{\natural} = 0 .
$$
One may also check it in components, using $\cosh^{2}\theta_{\mathrm{rap}}(\cos\theta-\tanh\theta_{\mathrm{rap}})^2 + \sin^2\theta = \cosh^{2}\theta_{\mathrm{rap}}(1-\tanh\theta_{\mathrm{rap}}\cos\theta)^2$, which follows from $\operatorname{sech}^{2}\theta_{\mathrm{rap}} = \cosh\theta_{\mathrm{rap}}^{-2}$. Hence $2\pi\nu_{\Phi,2} = \omega_2/c$: the observer sees a light wave propagating with the same local speed $c$, as required.

**Solution (d).** The observer's four-velocity in the source frame is $\tilde{V}_{\Phi} = \cosh\theta_{\mathrm{rap}}(ic\,e_t + \vec v_b)$, and Problem 1 gives
$$
-\,\mathrm{Sc}\!\left(\tilde P_{\Phi}\tilde{V}_{\Phi}^{\natural}\right)
= \cosh\theta_{\mathrm{rap}}\,\omega_0\left(1 - \tanh\theta_{\mathrm{rap}}\cos\theta\right) = \omega_2 ,
$$
in agreement with (b).

> **Remark on the boost-direction convention.** The rotor with vector part $+\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u$ carries the frame in which the four-vector components are given *to the frame moving with velocity $+\vec v_b$* relative to it. This is fixed by the parent's verification against the four-potential components, and it is the convention used throughout. Reversing it — using the inverse rotor $\tilde U_{\Psi,\mathrm b}^{\natural} = \cosh\frac{\theta_{\mathrm{rap}}}{2} - i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u$ in place of $\tilde U_{\Psi,\mathrm b}$ — interchanges emission and reception: it flips the sign of the Doppler term, giving $\omega_2 = \cosh\theta_{\mathrm{rap}}\omega_0(1+\tanh\theta_{\mathrm{rap}}\cos\theta)$ in place of $\omega_2 = \cosh\theta_{\mathrm{rap}}\omega_0(1-\tanh\theta_{\mathrm{rap}}\cos\theta)$, so that a receding observer ($\theta = 0$) is blueshifted rather than redshifted. Reversing the rotor therefore turns every receding observer into an approaching one. A sibling exercise in this series has found a parent article applying a boost rotor in the inverse direction in exactly this way; the present exercise pins the direction down before using it.

## Problem 3: Longitudinal Doppler — The Two Factors

**Statement.** (a) Derive the observed frequency for $\theta = 0$ and $\theta = \pi$. (b) Show that the two factors are reciprocals. (c) Express the result as a redshift.

**Solution (a).** For $\theta = 0$ (the observer recedes along the propagation direction),
$$
\omega_2 = \cosh\theta_{\mathrm{rap}}\omega_0(1-\tanh\theta_{\mathrm{rap}}) = \omega_0\sqrt{\frac{1-\tanh\theta_{\mathrm{rap}}}{1+\tanh\theta_{\mathrm{rap}}}} ,
$$
using $\cosh\theta_{\mathrm{rap}}(1-\tanh\theta_{\mathrm{rap}}) = \frac{1-\tanh\theta_{\mathrm{rap}}}{1/\cosh\theta_{\mathrm{rap}}} = \sqrt{(1-\tanh\theta_{\mathrm{rap}})/(1+\tanh\theta_{\mathrm{rap}})}$. For $\theta = \pi$ (the observer approaches),
$$
\omega_2 = \cosh\theta_{\mathrm{rap}}\omega_0(1+\tanh\theta_{\mathrm{rap}}) = \omega_0\sqrt{\frac{1+\tanh\theta_{\mathrm{rap}}}{1-\tanh\theta_{\mathrm{rap}}}} .
$$

The two factors are one exponential each. Since $\cosh\theta_{\mathrm{rap}}(1-\tanh\theta_{\mathrm{rap}})=\cosh\theta_{\mathrm{rap}}(1-\tanh\theta_{\mathrm{rap}})=e^{-\theta_{\mathrm{rap}}}$ and $\cosh\theta_{\mathrm{rap}}(1+\tanh\theta_{\mathrm{rap}})=e^{+\theta_{\mathrm{rap}}}$, the longitudinal Doppler factor is
$$
\frac{\omega_2}{\omega_0}=e^{\mp\theta_{\mathrm{rap}}},
\qquad
1+z=e^{+\theta_{\mathrm{rap}}},
\qquad
\theta_{\mathrm{rap}}=\ln(1+z),
$$
the sign being the sign of the line-of-sight component. The square root of Problem 3 is the square root of $e^{2\theta_{\mathrm{rap}}}$, and the reciprocal pair of Solution (b) is the pair $e^{-\theta}$ and $e^{+\theta}$; the rapidity is the additive coordinate of the shift, so two successive longitudinal shifts add their $\theta$'s and multiply their frequencies.

**Solution (b).** The product is
$$
\omega_2(\theta=0)\;\omega_2(\theta=\pi) = \cosh^{2}\theta_{\mathrm{rap}}\omega_0^2(1-\tanh\theta_{\mathrm{rap}})(1+\tanh\theta_{\mathrm{rap}}) = \cosh^{2}\theta_{\mathrm{rap}}\omega_0^2\left(\operatorname{sech}^{2}\theta_{\mathrm{rap}}\right) = \omega_0^2 .
$$
This is required by symmetry: the configuration with velocity $-\vec v_b$ is the same physical situation with emission and reception interchanged, or equivalently it is the $\theta\to\pi$ configuration of the original, so the two factors must be inverse.

**Solution (c).** Since $\lambda = 2\pi\,c/\omega$, the observed wavelength for a receding observer is
$$
\lambda_2 = \lambda_0\sqrt{\frac{1+\tanh\theta_{\mathrm{rap}}}{1-\tanh\theta_{\mathrm{rap}}}} ,
$$
and the redshift $z := (\lambda_2-\lambda_0)/\lambda_0$ is
$$
\boxed{\;1 + z = \sqrt{\frac{1+\tanh\theta_{\mathrm{rap}}}{1-\tanh\theta_{\mathrm{rap}}}}\;}
\qquad
\tanh\theta_{\mathrm{rap}} = \frac{(1+z)^2 - 1}{(1+z)^2 + 1} .
$$
There is no transverse term here: the longitudinal result is exact at every $\tanh\theta_{\mathrm{rap}}$ and involves only the line-of-sight component of the relative velocity. In the parameter the result is one line, $1+z=e^{\theta_{\mathrm{rap}}}$, and it is exact for the same reason: $\cosh\theta+\sinh\theta=e^{\theta}$ carries no approximation.

> **Remark (the same factor as an eigenvector transport factor).** The factor $\sqrt{(1-\tanh\theta_{\mathrm{rap}})/(1+\tanh\theta_{\mathrm{rap}})}$ of part (a) occurs a second time, in a different problem, in the mathematics literature on fields of Lorentz transformations. There an eigenvector of the transformation field at a point is followed from one observer to another, and the eigenvector seen by the observer of four-velocity $\tilde{V}_{\Phi}$ is multiplied by a factor built from the two observers and the field. In the case where the field is null and the relative velocity $\vec w$ points along the propagation direction, the factor reduces to
> $$
> s_{u_2} = \sqrt{\frac{1-w_r}{1+w_r}}\,s_u , \qquad w_r = \vec w\cdot\vec u_r ,
> $$
> which is the receding longitudinal factor of part (a) with $w_r$ in place of $\tanh\theta_{\mathrm{rap}}$, obtained with no wave packet and no frequency. The source in question reads this factor as analogous to Berry's phase; the analogy is recorded and bounded in *The Berry Phase and Geometric Phases in Biquaternionic Form*, where the transport factor — real, and a function of the two observers and the field alone — is kept apart from the Berry phase, which is complex and history-dependent. Nothing in parts (a)–(c) above depends on this: they are the boost of the four-wavevector, and no eigenvector enters.

## Problem 4: Transverse Doppler — Two Distinct Effects

**Statement.** (a) Case A: the observer's velocity is perpendicular to the ray *in the source frame*, $\theta = \pi/2$. Show that $\omega_2 = \cosh\theta_{\mathrm{rap}}\omega_0$. (b) Case B: the source's velocity is perpendicular to the line of sight *in the observer frame*, $\theta_2 = \pi/2$. Show that this corresponds to $\cos\theta = \tanh\theta_{\mathrm{rap}}$ in the source frame, and that $\omega_2 = \omega_0/\cosh\theta_{\mathrm{rap}}$. (c) Show that the two results differ by $\cosh^{2}\theta_{\mathrm{rap}}$ and explain why there is no contradiction.

**Solution (a).** With $\cos\theta = 0$, the general formula gives
$$
\omega_{2,A} = \cosh\theta_{\mathrm{rap}}\,\omega_0 .
$$
The observer's motion is transverse in the source frame, yet the received light is **blueshifted** by the Lorentz factor. The reason is aberration: a ray transverse in the source frame arrives from a direction tilted toward the observer's motion, so the observer is moving toward the source along the line of sight. Explicitly, the transformed wavevector has $k_{2,\parallel} = -\,(\omega_0/c)\cosh\theta_{\mathrm{rap}}\tanh\theta_{\mathrm{rap}}$, so in the observer frame $\cos\theta_2 = k_{2,\parallel}/k_2 = -\tanh\theta_{\mathrm{rap}} < 0$ (Problem 5).

**Solution (b).** From the transformed wavevector,
$$
\cos\theta_2 = \frac{k_{2,\parallel}}{k_2} = \frac{\cosh\theta_{\mathrm{rap}}(\omega_0/c)(\cos\theta-\tanh\theta_{\mathrm{rap}})}{\cosh\theta_{\mathrm{rap}}(\omega_0/c)(1-\tanh\theta_{\mathrm{rap}}\cos\theta)} = \frac{\cos\theta-\tanh\theta_{\mathrm{rap}}}{1-\tanh\theta_{\mathrm{rap}}\cos\theta} ,
$$
which is the aberration formula of Problem 5. The condition $\cos\theta_2 = 0$ is therefore $\cos\theta = \tanh\theta_{\mathrm{rap}}$, i.e. the source-frame ray is emitted into the forward cone at angle $\arccos\tanh\theta_{\mathrm{rap}}$ from the observer's velocity. Then
$$
\omega_{2,B} = \cosh\theta_{\mathrm{rap}}\,\omega_0\left(1 - \tanh\theta_{\mathrm{rap}}\cdot\tanh\theta_{\mathrm{rap}}\right) = \cosh\theta_{\mathrm{rap}}\,\omega_0\left(\operatorname{sech}^{2}\theta_{\mathrm{rap}}\right) = \frac{\omega_0}{\cosh\theta_{\mathrm{rap}}} .
$$
The received light is **redshifted** by the Lorentz factor $\cosh\theta_{\mathrm{rap}}$. This is the classic transverse Doppler effect: a source moving transversely, as seen by the observer, has its radiation time-dilated, and the transverse frequency is reduced by exactly the time-dilation factor.

**Solution (c).** The two transverse shifts are
$$
\boxed{\;\omega_{2,A} = \cosh\theta_{\mathrm{rap}}\omega_0 ,
\qquad
\omega_{2,B} = \frac{\omega_0}{\cosh\theta_{\mathrm{rap}}}\;}
\qquad
\frac{\omega_{2,A}}{\omega_{2,B}} = \cosh^{2}\theta_{\mathrm{rap}} .
$$
There is no contradiction because the word "transverse" refers to two different conditions in two different frames. In case A the relative velocity is perpendicular to the ray **in the source frame**; aberration then makes the source appear ahead along the line of sight, and the observer is moving toward it, so the frequency rises. In case B the transversality is imposed **in the observer frame**, so the observer sees no component of the source's velocity along the line of sight, and the only surviving effect is the time dilation of the source, which lowers the frequency by exactly $1/\cosh\theta_{\mathrm{rap}}$; the condition $\theta_2 = \pi/2$ corresponds by aberration to emission at $\theta = \arccos\tanh\theta_{\mathrm{rap}}$ in the source frame. The two cases coincide only in the limit $\tanh\theta_{\mathrm{rap}}\to0$, where both reduce to $\omega_0(1 + O(\tanh^{2}\theta_{\mathrm{rap}}))$ with opposite signs of the $O(\tanh^{2}\theta_{\mathrm{rap}})$ term. In particular:
$$
\omega_{2,A} = \omega_0\left(1 + \tfrac12\tanh^{2}\theta_{\mathrm{rap}} + O(\tanh^{4}\theta_{\mathrm{rap}})\right),
\qquad
\omega_{2,B} = \omega_0\left(1 - \tfrac12\tanh^{2}\theta_{\mathrm{rap}} + O(\tanh^{4}\theta_{\mathrm{rap}})\right).
$$
The phrase "the transverse Doppler effect" without a stated frame is therefore ambiguous; this exercise reports both cases rather than choosing one. The second-order term $\pm\tfrac12\tanh^{2}\theta_{\mathrm{rap}}$ is the effect measured in the Ives–Stilwell experiment (Problem 6), which realises case B.

## Problem 5: Aberration and the Forward Cone

**Statement.** (a) Derive the aberration formulas
$$
\cos\theta_2 = \frac{\cos\theta-\tanh\theta_{\mathrm{rap}}}{1-\tanh\theta_{\mathrm{rap}}\cos\theta},
\qquad
\sin\theta_2 = \frac{\sin\theta}{\cosh\theta_{\mathrm{rap}}\left(1-\tanh\theta_{\mathrm{rap}}\cos\theta\right)} .
$$
(b) Show that the source-frame hemisphere $\theta \ge \pi/2$ — the one containing the direction opposite the observer's velocity, which is the source's direction of motion in the observer frame — maps into an observer-frame cone of half-angle $\arccos\tanh\theta_{\mathrm{rap}}$ about that forward direction. (c) Evaluate the half-angle for $\tanh\theta_{\mathrm{rap}} = 0.5, 0.9, 0.99$ and compare with $1/\cosh\theta_{\mathrm{rap}}$.

**Solution (a).** The two formulas are the ratios $k_{2,\parallel}/k_2$ and $k_{2,\perp}/k_2$ computed in Problem 2(b). The second follows from $k_{2,\perp} = k_\perp$ and $k_2 = \omega_2/c = (\omega_0/c)\cosh\theta_{\mathrm{rap}}(1-\tanh\theta_{\mathrm{rap}}\cos\theta)$. As a check, $\cos^2\theta_2 + \sin^2\theta_2 = 1$ for every $\theta$, which is just the identity used in Problem 2(c).

**Solution (b).** At $\theta = \pi/2$, $\cos\theta_2 = -\tanh\theta_{\mathrm{rap}}$. The source's direction of motion as seen in the observer frame is $-\vec u$, so the angle of the received ray from the forward direction is $\pi - \theta_2$, with
$$
\cos(\pi-\theta_2) = \tanh\theta_{\mathrm{rap}} ,
\qquad
\pi - \theta_2 = \arccos\tanh\theta_{\mathrm{rap}} .
$$
Since the emission is isotropic in the source frame, the hemisphere $\theta\ge\pi/2$ — half the emitted light, and the half that contains the forward direction $-\vec u$ — arrives within the cone of half-angle $\arccos\tanh\theta_{\mathrm{rap}}$ about that forward direction. This is the relativistic beaming (headlight) effect. For $\tanh\theta_{\mathrm{rap}}\to1$, $\arccos\tanh\theta_{\mathrm{rap}}\approx\sqrt{2(1-\tanh\theta_{\mathrm{rap}})}\approx1/\cosh\theta_{\mathrm{rap}}$, the familiar forward cone of half-angle $1/\cosh\theta_{\mathrm{rap}}$.

**Solution (c).** The half-angles are $60.00^\circ$ ($\tanh\theta_{\mathrm{rap}}=0.5$), $25.84^\circ$ ($\tanh\theta_{\mathrm{rap}}=0.9$), and $8.11^\circ$ ($\tanh\theta_{\mathrm{rap}}=0.99$); the corresponding values of $1/\cosh\theta_{\mathrm{rap}}$ are $49.62^\circ$, $24.97^\circ$, and $8.08^\circ$. The approximation $\arccos\tanh\theta_{\mathrm{rap}}\approx1/\cosh\theta_{\mathrm{rap}}$ is poor at $\tanh\theta_{\mathrm{rap}}=0.5$ but already accurate to a few per cent at $\tanh\theta_{\mathrm{rap}}=0.9$, and to a fraction of a per cent at $\tanh\theta_{\mathrm{rap}}=0.99$, as it must be since the two agree to leading order in $1/\cosh\theta_{\mathrm{rap}}$. The forward cone is the same cone that sets the beaming of synchrotron radiation and the angular concentration of radiated energy by a fast charge.

## Problem 6: Numerical Instance and the Non-Relativistic Limit

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Statement.** (a) For a spectral line of rest wavelength $\lambda_0 = 1.61991\times10^{28}$ (H$\alpha$) and $\tanh\theta_{\mathrm{rap}} = 0.10$, tabulate the observed wavelength in the four configurations of Problems 3 and 4. (b) For $\tanh\theta_{\mathrm{rap}} = 0.05$, give the Ives–Stilwell fractional shift and compare $1-1/\cosh\theta_{\mathrm{rap}}$ with $\tanh^{2}\theta_{\mathrm{rap}}/2$. (c) Expand the general formula for $\tanh\theta_{\mathrm{rap}}\ll1$ and identify the classical and the second-order terms.

**Solution (a).** With ${\jmath}_t = 1/\lambda_0 = 6.17319\times10^{-29}$ and $\tanh\theta_{\mathrm{rap}} = 0.10$ (so $\cosh\theta_{\mathrm{rap}} = 1.0050378$), $\lambda_2 = \lambda_0\,\jmath_t/\jmath_2$:

| Configuration | ${\jmath}_2/\jmath_t$ | $\lambda_2$ | Shift |
|---|---|---|---|
| Receding, $\theta = 0$ | $0.9045340337$ | $1.79087\times10^{28}$ | $+\,1.70967\times10^{27}$ |
| Approaching, $\theta = \pi$ | $1.1055415968$ | $1.46526\times10^{28}$ | $-\,1.54646\times10^{27}$ |
| Transverse A, $\theta = \pi/2$ (source frame) | $1.0050378153$ | $1.61179\times10^{28}$ | $-\,8.11988\times10^{25}$ |
| Transverse B, $\theta_2 = \pi/2$ (observer frame) | $0.9949874371$ | $1.62807\times10^{28}$ | $+\,8.16079\times10^{25}$ |

The two transverse frequency ratios differ by $\cosh^{2}\theta_{\mathrm{rap}} = 1.0101$: their ratio is $\cosh^{2}\theta_{\mathrm{rap}}$, so the two frequency shifts have opposite signs and unequal magnitudes. The longitudinal entries are the two reciprocal shifts of Problem 3. As a stronger instance, at $\tanh\theta_{\mathrm{rap}} = 0.5$ the receding wavelength is $2.80576\times10^{28}$ and the approaching one is $9.35253\times10^{27}$.

**Solution (b).** For a circular source observed from the centre of its orbit — the Ives–Stilwell geometry — the emission is perpendicular to the line of sight in the observer frame at every instant, so case B applies and
$$
\frac{\jmath_2}{\jmath_0} = \frac{1}{\cosh\theta_{\mathrm{rap}}} = 1/\cosh\theta_{\mathrm{rap}} .
$$
At $\tanh\theta_{\mathrm{rap}} = 0.05$, $1 - 1/\cosh\theta_{\mathrm{rap}} = 1.250782\times10^{-3}$, against the leading approximation $\tanh^{2}\theta_{\mathrm{rap}}/2 = 1.250000\times10^{-3}$: the exact transverse shift is $0.063\%$ larger than the leading term, the correction being the $\tanh^{4}\theta_{\mathrm{rap}}/8$ term of the expansion. In the Ives–Stilwell experiment the shift is measured as a displacement of spectral lines, and this is the "second-order Doppler shift".

**Solution (c).** Expand
$$
\omega_2 = \omega_0\,\cosh\theta_{\mathrm{rap}}\left(1-\tanh\theta_{\mathrm{rap}}\cos\theta\right)
= \omega_0\left(1 + \tfrac12\tanh^{2}\theta_{\mathrm{rap}} + \tfrac38\tanh^{4}\theta_{\mathrm{rap}} + \cdots\right)\left(1-\tanh\theta_{\mathrm{rap}}\cos\theta\right),
$$
so
$$
\boxed{\;\omega_2 = \omega_0\left(1 - \tanh\theta_{\mathrm{rap}}\cos\theta + \tfrac12\tanh^{2}\theta_{\mathrm{rap}} - \tfrac12\tanh^{3}\theta_{\mathrm{rap}}\cos\theta + O(\tanh^{4}\theta_{\mathrm{rap}})\right)\;}
$$
The first-order term $-\tanh\theta_{\mathrm{rap}}\cos\theta$ is the classical Doppler shift. The leading transverse effect is $O(\tanh^{2}\theta_{\mathrm{rap}})$ and is absent from the classical (first-order) formula; its sign depends on which transverse case is meant, $+\tfrac12\tanh^{2}\theta_{\mathrm{rap}}$ for case A and $-\tfrac12\tanh^{2}\theta_{\mathrm{rap}}$ for case B. At $\tanh\theta_{\mathrm{rap}} = 0.10$ the case-A shift is $\cosh\theta_{\mathrm{rap}} - 1 = 0.0050378$, against $\tfrac12\tanh^{2}\theta_{\mathrm{rap}} = 0.0050000$, an error of $0.76\%$ in the leading approximation. The limit requires $\tanh\theta_{\mathrm{rap}}\ll1$; for the relativistic sources for which beaming and aberration matter, the expansion is useless and the exact factors of Problems 3 and 4 must be used.

## Further Problems

The following are left to the reader; none is fully worked out above, and the last four are applications that the parents do not treat.

1. **The invariant formula for arbitrary direction.** Verify $\omega_{\mathrm{obs}} = -\mathrm{Sc}(\tilde P_{\Phi}\tilde{V}_{\Phi}^{\natural})$ directly for $\theta$ chosen so that $\cos\theta = \tanh\theta_{\mathrm{rap}}$, and show that it reproduces $\omega_0/\cosh\theta_{\mathrm{rap}}$. Then verify it is invariant under a second boost applied to both $\tilde P_{\Phi}$ and $\tilde{V}_{\Phi}$.

2. **Closest approach and the retarded time.** A source moves uniformly with velocity $v\vec u_x$ past an observer at the origin, at impact parameter $b$. The light received at the moment the source is at the point of closest approach was emitted earlier, from a retarded position; the light emitted from the point of closest approach is received later. Show that the two reception conventions give the two transverse results: the light received when the source is at the point of closest approach is *blueshifted* by $\omega_2 = \cosh\theta_{\mathrm{rap}}\omega_0$ (case A), while the light showing the source at its apparent closest position is *redshifted* by $\omega_2 = \omega_0/\cosh\theta_{\mathrm{rap}}$ (case B). This is the retarded-time resolution of the apparent paradox of Problem 4(c), and it is the reason the Ives–Stilwell source is placed on a circle rather than in linear motion.

3. **Dispersion.** In a medium with frequency-dependent $c(\omega) = 1/\sqrt{\epsilon(\omega)\mu(\omega)}$, the null condition $\langle\tilde P_{\Phi}\rangle_{\natural} = 0$ uses the phase speed at the received frequency, and the boost of Problem 2 changes the frequency. Does the transformation remain internally consistent when the medium is dispersive, and does it matter whether the medium is at rest in the source frame or in the observer frame? The parents take the complex structure to be local but do not combine it with a moving dispersive medium; this is open here.

4. **Apparent superluminal motion.** Show that a source moving at small angle $\Theta$ to the line of sight — $\Theta$ the angle between the source velocity and the direction from the source to the observer, the same line-of-sight angle as in further problem 5 — has apparent transverse speed
$$
v_{\mathrm{app}} = \frac{\tanh\theta_{\mathrm{rap}}\sin\Theta}{1-\tanh\theta_{\mathrm{rap}}\cos\Theta} ,
$$
and find the angle that maximises it. (For $\tanh\theta_{\mathrm{rap}} = 0.99$ and $\Theta = 0.1$ this gives $v_{\mathrm{app}} = 6.61$.)

5. **The CMB dipole.** An observer moving with velocity $\vec v_b$ through an isotropic blackbody of temperature $T$ sees, in the direction making angle $\Theta$ with $\vec v_b$ (the angle to the line of sight, not to the propagation direction), a blackbody of temperature $T_2 = T\,/\left[\cosh\theta_{\mathrm{rap}}(1-\tanh\theta_{\mathrm{rap}}\cos\Theta)\right]$. Expand for small $\tanh\theta_{\mathrm{rap}}$ and identify the dipole and quadrupole terms. Why is the observed CMB dipole usually attributed to the observer's motion rather than to a property of the source? (Note that at $\Theta = \pi/2$ this is the case-B redshift $T_2 = T/\cosh\theta_{\mathrm{rap}}$; the apparently conflicting statement that a ray perpendicular to the motion in the *source* frame is blueshifted refers to the source-frame propagation angle, which aberration relates to $\Theta$.)

6. **Relativistic redshift inversion.** For a purely receding source, invert $1+z = \sqrt{(1+\tanh\theta_{\mathrm{rap}})/(1-\tanh\theta_{\mathrm{rap}})}$ to obtain $\tanh\theta_{\mathrm{rap}}$ as a function of $z$, and check that for small $z$ one recovers the classical $\tanh\theta_{\mathrm{rap}}\simeq z$.

## Summary

1. **Four-wavevector.** $\tilde P_{\Phi} = i\omega/c\,e_t + 2\pi\vec\nu_\Phi$ is an element of $\mathbb{B}_{\Phi}$ with $\langle\tilde P_{\Phi}\rangle_{\natural} = -\omega^{2} + 4\pi^{2}\nu_{\Phi}^2$; for light $2\pi\nu_{\Phi} = \omega/c$ and $\langle\tilde P_{\Phi}\rangle_{\natural} = 0$, so light is a null element (zero divisor) of the algebra. The phase $Ξ = \mathrm{Sc}(\tilde P_{\Phi}\tilde{R}_\Phi^{\natural}) = 2\pi\vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)-\omega r'_t/c$ is invariant under rotor conjugation.

2. **Frequency invariant.** An observer of four-velocity $\tilde{V}_{\Phi}$ measures $\omega_{\mathrm{obs}} = -\mathrm{Sc}(\tilde P_{\Phi}\tilde{V}_{\Phi}^{\natural})$; in the source frame this is $\cosh\theta_{\mathrm{rap}}\omega_0(1-\tanh\theta_{\mathrm{rap}}\cos\theta)$.

3. **General Doppler formula.** Under the boost rotor $\tilde U_{\Psi,\mathrm b} = \cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u$, with $\tanh\theta_{\mathrm{rap}} = v_b$, the four-wavevector transforms by $\tilde P_{\Phi,2} = \tilde U_{\Psi,\mathrm b}\tilde P_{\Phi}\tilde U_{\Psi,\mathrm b}^{*}$ and $\omega_2 = \cosh\theta_{\mathrm{rap}}\omega_0(1-\tanh\theta_{\mathrm{rap}}\cos\theta)$, where $\theta$ is the source-frame angle between $\vec v_b$ and the propagation direction. The transformed wavevector is again null.

4. **Longitudinal.** $\omega_2 = \omega_0\sqrt{(1-\tanh\theta_{\mathrm{rap}})/(1+\tanh\theta_{\mathrm{rap}})}$ receding and $\omega_0\sqrt{(1+\tanh\theta_{\mathrm{rap}})/(1-\tanh\theta_{\mathrm{rap}})}$ approaching; the two factors are reciprocals, and $1+z = \sqrt{(1+\tanh\theta_{\mathrm{rap}})/(1-\tanh\theta_{\mathrm{rap}})}$.

5. **Transverse — two cases.** $\theta = \pi/2$ in the source frame gives $\omega_2 = \cosh\theta_{\mathrm{rap}}\omega_0$ (blueshift); $\theta_2 = \pi/2$ in the observer frame, corresponding to $\cos\theta = \tanh\theta_{\mathrm{rap}}$, gives $\omega_2 = \omega_0/\cosh\theta_{\mathrm{rap}}$ (redshift). The two differ by $\cosh^{2}\theta_{\mathrm{rap}}$; only case B is the usual time-dilated transverse shift of the Ives–Stilwell type.

6. **Aberration and beaming.** $\cos\theta_2 = (\cos\theta-\tanh\theta_{\mathrm{rap}})/(1-\tanh\theta_{\mathrm{rap}}\cos\theta)$; the source-frame hemisphere $\theta\ge\pi/2$ arrives in a forward cone of half-angle $\arccos\tanh\theta_{\mathrm{rap}} \approx 1/\cosh\theta_{\mathrm{rap}}$.

7. **Numbers.** For H$\alpha$, $\lambda_0 = 1.61991\times10^{28}$, $\tanh\theta_{\mathrm{rap}} = 0.10$: receding $1.79087\times10^{28}$, approaching $1.46526\times10^{28}$, transverse A $1.61179\times10^{28}$, transverse B $1.62807\times10^{28}$. The non-relativistic expansion is $\omega_2 = \omega_0(1-\tanh\theta_{\mathrm{rap}}\cos\theta+\tfrac12\tanh^{2}\theta_{\mathrm{rap}}+O(\tanh^{3}\theta_{\mathrm{rap}}))$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian subspace (material sector): imaginary scalar, real vector |
| $\mathbb{B}_{\Psi}$ | Hermitian subspace (informational sector) |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Scalar imaginary, $i^2 = -1$ |
| $\mathrm{Sc}$ | Scalar projection of a biquaternion |
| $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural}$ | Biquaternion norm |
| $c$ | Speed of light in the medium; the vacuum value is $1$ |
| $\tilde R_\Phi = i r'_t\,e_t + r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z$ | Four-position |
| $\tilde P_{\Phi} = i\omega/c\,e_t + 2\pi\vec\nu_\Phi$ | Four-wavevector, $\langle\tilde P_{\Phi}\rangle_{\natural} = 0$ for light |
| $\tilde{V}_{\Phi} = \cosh\theta_{\mathrm{rap}}(ic\,e_t + \vec v_b)$ | Observer four-velocity, $\langle\tilde{V}_{\Phi}\rangle_{\natural} = -c^2$ |
| $\tilde U_{\Psi,\mathrm b} = \cosh\frac{\theta_{\mathrm{rap}}}{2} + i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u$ | Boost biquaternion (Hermitian, unit norm) |
| $\theta_{\mathrm{rap}}$ | Rapidity, $\tanh\theta_{\mathrm{rap}} = v_b$ |
| $v_b=\tanh\theta_{\mathrm{rap}}$, $\cosh\theta_{\mathrm{rap}}=(1-\tanh^{2}\theta_{\mathrm{rap}})^{-1/2}$ | Dimensionless speed and Lorentz factor, read from the rapidity |
| $\vec v_b$ | Observer-frame velocity relative to the source frame |
| $\vec u_{\Phi,0}$ | Source-frame propagation direction |
| $\theta$ | Source-frame angle between $\vec v_b$ and $\vec u_{\Phi,0}$ |
| $\theta_2$ | Observer-frame angle between $\vec v_b$ and $\vec u_{\Phi,2}$ |
| $\omega_0$, $\omega_2$ | Source-frame and observer-frame angular frequency |
| $z = (\lambda_2-\lambda_0)/\lambda_0$ | Redshift |

## Further Reading

- Albert Einstein, "Zur Elektrodynamik bewegter Körper," *Annalen der Physik* **17** (1905) 891–921, for the original derivation of the Doppler effect and the aberration of light.
- H. E. Ives and G. R. Stilwell, "An experimental study of the rate of a moving atomic clock," *Journal of the Optical Society of America* **28** (1938) 215–226, for the measurement of the transverse second-order shift.
- Christian Møller, *The Theory of Relativity* (Oxford, 1972), for the standard derivation of the Doppler effect and aberration from the Lorentz transformation.
- Lev Landau and Evgeny Lifshitz, *The Classical Theory of Fields* (Pergamon, 1975), for the four-vector derivation of the Doppler effect and the beaming of radiation.
- J. D. Jackson, *Classical Electrodynamics* (Wiley, 1999), for the Doppler effect, aberration, and relativistic beaming in electromagnetic problems.
- Hermann Bondi, *Relativity and Common Sense* (Doubleday, 1964), for the $k$-calculus derivation of the longitudinal Doppler factor.
- D. H. Gottlieb, "Eigenbundles, Quaternions, and Berry's Phase," arXiv:math/0304281 [math.AT] (2003), for the eigenvector transport factor of a field of Lorentz transformations, which in the null case is the same expression as the longitudinal factor of Problem 3.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), and Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the spacetime-algebra treatment of the wave four-vector and the Lorentz rotor.
- The companion articles of this series: [Relativistic Mechanics in Biquaternionic Form](relativistic-mechanics-in-biquaternionic-form.html), [The Lorentz Transformation as a Biquaternionic Rotation](the-lorentz-transformation-as-a-biquaternionic-rotation.html), and [Four-Vectors and the Interval](four-vectors-and-the-interval.html).
