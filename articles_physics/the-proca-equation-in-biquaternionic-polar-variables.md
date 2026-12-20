# __The Proca Equation in Biquaternionic Polar Variables__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics_simplified/the-proca-equation-in-biquaternionic-polar-variables_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This article writes the Proca field in the polar variables of the material sector. It is the polar companion of *The Free Proca Equation in Biquaternionic Form*, and it depends on three articles: that element form for the equation and the Lorenz condition, *The Dirac Equation in Biquaternionic Polar Variables* for the complete polar decomposition and the logarithmic derivative, and *The Self-Dual and Anti-Self-Dual Split: Spin 1 from the Bivector Plane* for the carrier and its complex structure.

**The substitution is not the Schrödinger substitution.** The polar word of the scalar and spinor equations,

$$
\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r},
$$

carries eight real parameters, and it is a bijection onto the Invertible set. The Proca potential is not a general element: it is an element of the material sector $\mathbb{B}_{\Phi}$, the anti-Hermitian sector, which has four real dimensions. Substituting the eight-parameter word into a four-dimensional carrier cannot be a bijection, and it is not. What survives is a two-branch word with four parameters on each branch, and the content of this article is that word, its two branches, and the equation read through it.

**Three things are established.**

*First, the word is piecewise.* The central angle $\theta_{\mathrm{pha}}$ is not a parameter of the material sector: a real material-sector element has no phase to carry one. The word is the polar decomposition of a real material-sector element, and its two branches are the two signs of the material-sector interval. On the timelike branch the frame is a boost and the sign of the scalar potential is a discrete label; on the spacelike branch the frame is a boost whose axis is locked to the direction of $\vec A$, and the direction replaces the rotor. The two branches are

$$
\tilde A_\Phi=\varepsilon\,i\,\varrho\,\tilde U_{\Psi,\mathrm b}\quad(\langle\tilde A_\Phi\rangle_\natural<0),
\qquad
\tilde A_\Phi=\varrho\,\tilde U_{\Psi,\mathrm b}\,\vec u\quad(\langle\tilde A_\Phi\rangle_\natural>0),
$$

with $\varrho>0$ the modulus of the quaternionic norm, $\varepsilon=\pm1$ the sign of the scalar potential, $\tilde U_{\Psi,\mathrm b}$ the boost, and $\vec u$ a real unit vector. Each branch carries four parameters for four components, so the chart is exact and no condition is lost or added. The lightlike set $\langle\tilde A_\Phi\rangle_\natural=0$ is outside both branches: there the field is a zero divisor of $\mathbb{B}$ and has no polar reading at all.

*Second, the logarithmic derivative has two brackets and not four.* For a timelike field value

$$
\tilde A_\Phi^{-1}\frac{\partial\tilde A_\Phi}{\partial R_{\imath}}
=\frac{\partial\ln \varrho}{\partial R_{\imath}}+\Gamma_{\imath},
\qquad
\Gamma_{\imath}=\tilde U_{\Psi,\mathrm b}^{-1}\frac{\partial\tilde U_{\Psi,\mathrm b}}{\partial R_{\imath}},
$$

and for a spacelike one the same expression with the frame conjugated by $\vec u$ and one term added. The central bracket of the Dirac word is absent identically in both branches, and the scalar bracket is exactly the gradient of $\ln \varrho$. That absence is the polar form of the source article's central statement that the Proca field is real: a real material-sector element has no phase to differentiate.

*Third, the equation separates into a scale equation and a transport equation.* Multiplying the Proca equation by $\tilde A_\Phi^{-1}$ and splitting into scalar and scalar-free parts gives

$$
\bigl(\Box_\Phi-4\pi^{2}\nu_m^2\bigr)\varrho+\varrho\sum_{\imath}\mathrm{Sc}\bigl(\Gamma_{\imath}^2\bigr)=0,
\qquad
\sum_{\imath}\Bigl(\frac{\partial\Gamma_{\imath}}{\partial R_{\imath}}+\Gamma_{\imath}^2-\mathrm{Sc}(\Gamma_{\imath}^2)\Bigr)+2\sum_{\imath}\frac{\partial\ln \varrho}{\partial R_{\imath}}\Gamma_{\imath}=0,
$$

the second in the traceless part. The first is a Klein–Gordon equation for the scale with a source built from the frame's Maurer–Cartan form; the second is the transport of the frame. For a fixed boost axis they reduce to a pair with a conservation-law structure, $\partial_{\imath}(\varrho^2\partial_{\imath}\theta_{\mathrm{rap}})=0$.

**What is not available.** There is no Madelung pair, no guidance equation and no quantum potential, because there is no phase and therefore no phase gradient. The polar form of the material sector is a magnitude–direction decomposition of a real material-sector element, and the Lorenz condition in these variables is one scalar equation, not the continuity equation of a fluid.

The conventions are those of the companion articles. The algebra is $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with $e_t=1$, $\vec e_{\imath}^2=-e_t$ and central scalar imaginary $i$; the sector split is $\mathbb{B}_{\Phi}=\mathrm{span}_\mathbb{R}\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$ (anti-Hermitian) and $\mathbb{B}_{\Psi}=\mathrm{span}_\mathbb{R}\{e_t,i\vec e_x,i\vec e_y,i\vec e_z\}$ (Hermitian); the star conjugation is coefficient conjugation composed with the quaternion conjugation $\natural$, so that ${}^{*}$ is antilinear and $\natural$ is $\mathbb{C}$-linear; the quaternionic norm is $\langle\tilde Q\rangle_\natural=\tilde Q\tilde Q^{\natural}$, a complex scalar that is real on $\mathbb{B}_{\Phi}$; and $\mathrm{Sc}$ is the coefficient of $e_t$. The potential is $\tilde A_\Phi=i\,a'_t\,e_t+\vec A$ with $a'_t$ and $\vec A$ real, so that

$$
\langle\tilde A_\Phi\rangle_\natural=-(a'_t)^2+\vec A^2 ,
$$

the interval in the corpus's signs. The derivatives are $\partial/\partial R_t=-i\,\partial/\partial r'_t$ on the time slot and $\partial/\partial R_{\imath}=\partial/\partial r_{\imath}$ on the three space slots, so that $\Box_\Phi=\Delta_\Phi-\partial^2/\partial{r'_t}^2$ as in the element form. The mass is the wave number $\nu_m=m$.

## Why the Four-Factor Word Does Not Apply

**A count first.** A general element of $\mathbb{B}$ has eight real components, and the four factors of the Schrödinger word supply exactly eight parameters: the scale, the central angle, the three of the boost (a rapidity and two angles) and the three of the rotor. That is why the Schrödinger word is a bijection. An element of $\mathbb{B}_{\Phi}$ has four real components, and the same eight parameters would be four redundant.

**The redundancy is four real conditions, and they are the easy half.** Anti-Hermiticity is the four conditions $\tilde A_\Phi^{*}=-\tilde A_\Phi$, and imposing them on the eight-parameter word leaves a four-parameter family. But on $\mathbb{B}_\Phi$ the conditions hold identically: every element $\tilde A_\Phi=i\,a'_t\,e_t+\vec A$ with real $a'_t$ and real $\vec A$ satisfies $\tilde A_\Phi^{*}=\overline{\tilde A_\Phi}^{\natural}=(-i\,a'_t+\vec A)^{\natural}=-i\,a'_t-\vec A=-\tilde A_\Phi$. So the type equation is not where the work is. The work is the **polar decomposition of a real material-sector element**, and the branches of the word are the signs of its material-sector interval. Two plausible short arguments reach the branches the hard way and both are worth recording, because each fails for a reason that matters.

**First trap: the norm changes sign under multiplication by $i$.** The quaternion conjugation $\natural$ acts on the quaternion factor and leaves the central $i$ alone, $(i\tilde Q)^{\natural}=i\tilde Q^{\natural}$, so

$$
\langle i\tilde A_\Phi\rangle_\natural=i\tilde A_\Phi\,(i\tilde A_\Phi)^{\natural}=i\tilde A_\Phi\,i\tilde A_\Phi^{\natural}=i^{2}\langle\tilde A_\Phi\rangle_\natural=-\langle\tilde A_\Phi\rangle_\natural .
$$

The norm of $i\tilde A_\Phi$ is the negative of the norm of $\tilde A_\Phi$. On timelike field values, where $\langle\tilde A_\Phi\rangle_\natural=-\varrho^{2}$, the element $i\tilde A_\Phi$ is Hermitian with norm $+\varrho^{2}$; on spacelike ones it is Hermitian with norm $-\varrho^{2}$. Writing $(i\tilde A_\Phi)^{\natural}=-i\tilde A_\Phi^{\natural}$ instead — the natural guess, and the wrong one — reverses the branches.

**Second trap: the rotor is unitary, not anti-Hermitian.** A real unit quaternion satisfies $\tilde u_{\mathrm r}^{*}=\overline{\tilde u_{\mathrm r}}^{\natural}=\tilde u_{\mathrm r}^{\natural}=\tilde u_{\mathrm r}^{-1}$, so it is unitary, neither Hermitian nor anti-Hermitian, and $\tilde u_{\mathrm r}^{*}=-\tilde u_{\mathrm r}$ only for $\tilde u_{\mathrm r}=\pm e_t$ and $\pm\vec u$. With this in hand the counting can be done honestly, and it is worse than awkward: for a generic boost and a generic rotor **no** central angle makes $e^{i\theta}\tilde U\tilde u_{\mathrm r}$ anti-Hermitian. On a sample with rapidity $0.9$ and rotor angle $0.6$ the least residual $\sup\lvert\tilde Q^{*}+\tilde Q\rvert$ over $\theta$ is $0.56$. The only rotor for which a phase works is $\pm e_t$, and then $\theta=\pm\pi/2$ exactly — the endpoints of the Schrödinger word's phase range, not interior points of it. The material sector's word is therefore a chart of its own: the timelike branch sits on the boundary of the Schrödinger phase range, and the spacelike branch is not in that range at all.

**The route that works: polar decomposition in the material sector.** Write $\tilde A_\Phi=i\,a'_t\,e_t+\vec A$ with real $a'_t$ and $\vec A$. The quaternionic norm is the material-sector interval,

$$
\langle\tilde A_\Phi\rangle_\natural=-(a'_t)^{2}+\vec A^{2},
$$

real and indefinite, and it is the only invariant the field carries. The two branches of the word are the two signs of this form, and each branch is the polar decomposition of a real material-sector element of that character.

**Timelike branch.** Let $\langle\tilde A_\Phi\rangle_\natural=-\varrho^{2}$ with $\varrho>0$. Then $i\tilde A_\Phi$ is Hermitian and, by the sign identity above, of norm $+\varrho^{2}$. A Hermitian element $\tilde H_\Psi=h_0+i\vec h$ has $\langle\tilde H_\Psi\rangle_\natural=h_0^{2}-\vec h^{2}$, so a Hermitian element of positive norm has $\lvert h_0\rvert>\lvert\vec h\rvert$, and $\tilde H_\Psi/\sqrt{\langle\tilde H_\Psi\rangle_\natural}$ is Hermitian and unitary — a boost. Hence $i\tilde A_\Phi=\pm \varrho\tilde U_{\Psi,\mathrm b}$, and

$$
\tilde A_\Phi=\mp\,i\,\varrho\,\tilde U_{\Psi,\mathrm b}=\varepsilon\,i\,\varrho\,\tilde U_{\Psi,\mathrm b},
$$

the two signs being one pair written twice. The scalar potential is $a'_t=\varepsilon \varrho\cosh\frac{\theta_{\mathrm{rap}}}{2}$, so $\varepsilon=\mathrm{sign}\,a'_t$; the continuous parameters are $\varrho$, the rapidity and the two angles of $\vec u_{\mathrm b}$, and $\varepsilon$ is a label.

**Spacelike branch.** Let $\langle\tilde A_\Phi\rangle_\natural=+\varrho^{2}$. The first form is excluded by its norm, which is $-\varrho^{2}$ whatever the boost, so the decomposition has to be built from the direction. Write $\tilde A_\Phi=\varrho\tilde U\vec u$ with $\vec u$ a real unit vector. The boost of axis $\vec u$ is built from $e_t$ and $i\vec u$, both of which commute with $\vec u$, so $\tilde U\vec u=\vec u\tilde U$, and

$$
\tilde A_\Phi^{*}=\overline{\tilde A_\Phi}^{\natural}
=\varrho\cosh\frac{\theta_{\mathrm{rap}}}{2}\vec u^{\natural}+i\,\varrho\sinh\frac{\theta_{\mathrm{rap}}}{2}
=-\varrho\cosh\frac{\theta_{\mathrm{rap}}}{2}\vec u+i\,\varrho\sinh\frac{\theta_{\mathrm{rap}}}{2}
=-\tilde A_\Phi ,
$$

so the element is anti-Hermitian with no condition left over. In components,

$$
\tilde A_\Phi=\varrho\Bigl(\cosh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u\vec u\Bigr)
=-i\,\varrho\sinh\frac{\theta_{\mathrm{rap}}}{2}\,e_t+\varrho\cosh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u ,
$$

so $a'_t=-\varrho\sinh\frac{\theta_{\mathrm{rap}}}{2}$ and $\vec A=\varrho\cosh\frac{\theta_{\mathrm{rap}}}{2}\vec u$. The norm is $\varrho^{2}(\cosh^{2}-\sinh^{2})=\varrho^{2}$, and the rapidity is signed on this branch, because $\vec A$ points along $+\vec u$ and the sign of $a'_t$ must be carried by the rapidity.

**The locking is a consequence, not an extra condition.** The axis appears in the boost as $i\vec u$ and in the field as $\vec u$; it is one vector, so the boost axis and the direction of $\vec A$ are one parameter pair and not two. That is the whole content of the locking, and it is why the spacelike branch has four parameters — $\varrho$, one signed rapidity, two angles — and not five. Geometrically the branch is the hyperboloid $\vec A^{2}-(a'_t)^{2}=\varrho^{2}$, which is $\mathbb{R}_{+}\times S^{2}\times\mathbb{R}$ with the coordinates $\varrho$, $\vec u$ and the signed rapidity, and the reconstruction is everywhere smooth because a spacelike material-sector element has $\vec A\neq0$.

**No third branch.** The two branches exhaust the non-null elements by the sign of the norm, and the lightlike set has no branch. A lightlike element is a zero divisor: its norm vanishes, $\varrho=0$, and the scale degenerates. There is no limit of either branch that reaches a lightlike material-sector element with a finite non-zero $\varrho$, and the next section states this as the excluded set.

## The Word for the Material Sector

The result of the two decompositions is the word.

$$
\boxed{\;
\tilde A_\Phi=
\begin{cases}
\varepsilon\,i\,\varrho\,\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}},\vec u_{\mathrm b}), & \langle\tilde A_\Phi\rangle_\natural=-\varrho^2<0,\\[4pt]
\varrho\,\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}},\vec u)\,, & \langle\tilde A_\Phi\rangle_\natural=+\varrho^2>0,
\end{cases}
\qquad
\tilde U_{\Psi,\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}\,e_t+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b}
\;}
$$

with $\varrho>0$, $\varepsilon=\pm1$, $\theta_{\mathrm{rap}}\ge0$ and $\vec u_{\mathrm{rap}}\in S^2$ on the timelike branch, and $\theta_{\mathrm{rap}}\in\mathbb{R}$ with the axis $\vec u$ locked to the direction of $\vec A$ on the spacelike branch.

In components the two branches read

$$
\text{timelike:}\quad a'_t=\varepsilon\,\varrho\cosh\frac{\theta_{\mathrm{rap}}}{2},\quad \vec A=-\varepsilon\,\varrho\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b};
$$

$$
\text{spacelike:}\quad a'_t=-\varrho\sinh\frac{\theta_{\mathrm{rap}}}{2},\quad \vec A=\varrho\cosh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u,\quad \vec u=\frac{\vec A}{\lvert\vec A\rvert}.
$$

**The count is four on each branch.** The timelike branch has $\varrho$, the two angles of $\vec u_{\mathrm b}$, the rapidity, and the discrete $\varepsilon$: four continuous parameters and one sign, for four components with a fixed sign of the norm. The spacelike branch has $\varrho$, the signed rapidity and the two angles of $\vec u$: four continuous parameters, no sign. The interval is $-\varrho^2$ on the first and $+\varrho^2$ on the second, so the two branches meet only on the light cone, which neither contains.

**Uniqueness.** On the timelike branch $\varrho=\sqrt{-\langle\tilde A_\Phi\rangle_\natural}$ and $\varepsilon=\mathrm{sign}\,a'_t$; the boost is recovered from $\cosh\frac{\theta_{\mathrm{rap}}}{2}=\lvert a'_t\rvert/\varrho$ and $\sinh\frac{\theta_{\mathrm{rap}}}{2}=\lvert\vec A\rvert/\varrho$, and $\vec u_{\mathrm b}=-\varepsilon\vec A/\lvert\vec A\rvert$. The reconstruction fails only at $\vec A=0$, where the axis is undefined: that is the coordinate singularity of the branch, at the pure scalar-potential line, and it is a property of the chart and not of the field. On the spacelike branch $\vec u=\vec A/\lvert\vec A\rvert$ is determined by the field, and so is $\varrho=\sqrt{\langle\tilde A_\Phi\rangle_\natural}$ and $\theta_{\mathrm{rap}}=2\,\mathrm{arsinh}(-a'_t/\varrho)$; the reconstruction is unique with no singularity, because a spacelike material-sector element always has $\vec A\neq0$.

**Compared with the Schrödinger word, two of the four factors are gone.** A real material-sector element has no phase to endow with a parameter, so the central factor has nothing to carry; and the rotor has collapsed, to a sign on the timelike branch and to the direction $\vec u$ on the spacelike one. The word has two brackets, not four, and the missing two are exactly the phase and the rotor angle. The next section proves that in the algebra, and it is the local statement of the difference.

## The Logarithmic Derivative and the Two Brackets

**The timelike branch.** Differentiate $\tilde A_\Phi=\varepsilon i \varrho\tilde U$ and divide by $\tilde A_\Phi$. Since $\tilde A_\Phi^{-1}=(-\varepsilon i/\varrho)\tilde U^{-1}$,

$$
\tilde A_\Phi^{-1}\frac{\partial\tilde A_\Phi}{\partial R_{\imath}}
=-\frac{\varepsilon i}{\varrho}\tilde U^{-1}\,\varepsilon i\Bigl(\frac{\partial \varrho}{\partial R_{\imath}}\tilde U+\varrho\frac{\partial\tilde U}{\partial R_{\imath}}\Bigr)
=\frac{\partial\ln \varrho}{\partial R_{\imath}}+\tilde U^{-1}\frac{\partial\tilde U}{\partial R_{\imath}}.
$$

Write $\Gamma_{\imath}=\tilde U^{-1}\partial_{\imath}\tilde U$ for the frame bracket, with $\partial_{\imath}=\partial/\partial R_{\imath}$. Its decomposition is fixed by the two elementary derivatives of the boost,

$$
\Gamma_{\imath}=\tfrac12\frac{\partial\theta_{\mathrm{rap}}}{\partial R_{\imath}}\,i\vec u_{\mathrm{rap}}
+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\cosh\frac{\theta_{\mathrm{rap}}}{2}\,\frac{\partial\vec u_{\mathrm b}}{\partial R_{\imath}}
+\sinh^2\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b}\frac{\partial\vec u_{\mathrm b}}{\partial R_{\imath}},
$$

in which the first term is a Hermitian vector, the second is a Hermitian vector because $i$ times a real vector is Hermitian, and the third is a real vector because $\vec u_{\mathrm b}\partial_{\imath}\vec u_{\mathrm b}$ has no scalar part. So the frame bracket carries two types and no more, and its scalar part vanishes identically.

**The spacelike branch.** Differentiate $\tilde A_\Phi=\varrho\tilde U\vec u$ and divide by it. Since $\tilde A_\Phi^{-1}=(1/\varrho)\vec u^{-1}\tilde U^{-1}=-(1/\varrho)\vec u\tilde U^{-1}$,

$$
\tilde A_\Phi^{-1}\frac{\partial\tilde A_\Phi}{\partial R_{\imath}}
=\frac{\partial\ln \varrho}{\partial R_{\imath}}
-\vec u\,\Gamma_{\imath}\,\vec u-\vec u\frac{\partial\vec u}{\partial R_{\imath}},
$$

where the conjugation by $\vec u$ acts on the boost generator and returns a boost generator with its axis reflected, and the last term is a real vector because a unit vector field is orthogonal to its own derivative. The two identities are exact and are checked by finite differences on a smooth configuration at the level of $10^{-11}$.

**The bracket table.** The two brackets that the word carries are the scale and the frame; the two that the Dirac word carries in addition are the phase and the rotor angle. In the material sector they are as follows.

| bracket | type | timelike branch | spacelike branch |
| --- | --- | --- | --- |
| scale | real central scalar | $\partial_{\imath}\ln \varrho$ | $\partial_{\imath}\ln \varrho$ |
| phase | central imaginary | $0$ identically | $0$ identically |
| frame, rapidity part | Hermitian vector | $\tfrac12\partial_{\imath}\theta_{\mathrm{rap}}\,i\vec u_{\mathrm{rap}}$ | $-\tfrac12\partial_{\imath}\theta_{\mathrm{rap}}\,i\vec u$ |
| frame, axis part | real vector | $\sinh^2\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}\partial_{\imath}\vec u_{\mathrm b}$ | $-\vec u\partial_{\imath}\vec u$ and the conjugated rapidity term |

**The absence of the central bracket is the whole difference.** In the spinor case the central bracket is the gradient of the angle and it is the guidance equation: $\vec p=\frac{1}{2\pi}\nabla\theta_{\mathrm{pha}}$. In the material sector there is no central bracket at all, so there is no phase gradient, no guidance, and no Madelung pair. What replaces it is a direction $\vec u$ carried by the frame, and the transport of that direction is a real-vector bracket, which the spinor's rotor also has. The material sector keeps the scale, the boost and the rotor's rôle, and it loses the phase. That is the polar form of "the Proca field is real".

## The Proca Equation in Polar Variables

**The operator split.** The Proca equation of the element form is

$$
\tilde\nabla_\Phi\tilde F=4\pi^{2}\nu_m^2\tilde A_\Phi,
\qquad
\tilde F=\mathrm{Vect}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\bigr),
$$

and on the Lorenz surface it is the componentwise Klein–Gordon equation $\Box_\Phi\tilde A_\Phi=4\pi^{2}\nu_m^2\tilde A_\Phi$. Substituting the timelike word and using the product rule,

$$
\Box_\Phi\tilde A_\Phi=\varepsilon i\Bigl[(\Box_\Phi \varrho)\tilde U+2\sum_{\imath}\frac{\partial \varrho}{\partial R_{\imath}}\frac{\partial\tilde U}{\partial R_{\imath}}+\varrho\,\Box_\Phi\tilde U\Bigr],
$$

and multiplying on the left by $\tilde A_\Phi^{-1}$ gives the exact identity

$$
\tilde A_\Phi^{-1}\bigl(\Box_\Phi-4\pi^{2}\nu_m^2\bigr)\tilde A_\Phi
=\frac{\Box_\Phi \varrho}{\varrho}+2\sum_{\imath}\frac{\partial\ln \varrho}{\partial R_{\imath}}\Gamma_{\imath}
+\tilde U^{-1}\Box_\Phi\tilde U-4\pi^{2}\nu_m^2 .
$$

The last term before the mass is a Maurer–Cartan identity, $\tilde U^{-1}\Box_\Phi\tilde U=\sum_{\imath}\bigl(\partial_{\imath}\Gamma_{\imath}+\Gamma_{\imath}^2\bigr)$, which is the statement that the frame's curvature is the derivative of its connection plus its square.

**The two equations.** Taking the scalar part, and using $\mathrm{Sc}\,\Gamma_{\imath}=0$ so that the cross term drops,

$$
\boxed{\;\bigl(\Box_\Phi-4\pi^{2}\nu_m^2\bigr)\varrho+\varrho\sum_{\imath}\mathrm{Sc}\bigl(\Gamma_{\imath}^2\bigr)=0\;}
$$

and taking the traceless part,

$$
\boxed{\;\sum_{\imath}\Bigl(\frac{\partial\Gamma_{\imath}}{\partial R_{\imath}}+\Gamma_{\imath}^2-\mathrm{Sc}\bigl(\Gamma_{\imath}^2\bigr)\Bigr)+2\sum_{\imath}\frac{\partial\ln \varrho}{\partial R_{\imath}}\Gamma_{\imath}=0\;}
$$

where the second display is an equation in the scalar-free part of $\mathbb{B}$, that is, a Hermitian-vector equation with three real components, and the first is one real equation. Four real equations in all, for four parameters: the count is exact, and that is the sense in which the polar form of the material sector is a chart and not a reduction.

**Why the scalar-free equation subtracts a trace.** The Maurer–Cartan term $\sum_{\imath}(\partial_{\imath}\Gamma_{\imath}+\Gamma_{\imath}^2)$ is not scalar-free: its scalar part is $\sum_{\imath}\mathrm{Sc}(\Gamma_{\imath}^2)$, and that piece is already the source of the first equation. Splitting the identity into scalar and scalar-free parts therefore requires the subtraction, and the second display without it would carry a scalar component that duplicates the first. The cross term needs no correction, because $\mathrm{Sc}(\Gamma_{\imath})=0$ identically. The two displays together are the identity, and neither alone is.

**The subtraction is empty on a fixed axis.** For $\Gamma_{\imath}=\tfrac12\partial_{\imath}\theta_{\mathrm{rap}}\,i\vec u_{\mathrm{rap}}$ the square is $\Gamma_{\imath}^2=\tfrac14(\partial_{\imath}\theta_{\mathrm{rap}})^{2}(i\vec u_{\mathrm{rap}})^{2}=\tfrac14(\partial_{\imath}\theta_{\mathrm{rap}})^{2}$, a central element, so $\mathrm{Sc}(\Gamma_{\imath}^2)=\Gamma_{\imath}^2$ and the subtraction removes nothing. That is why the fixed-axis reduction below is unaffected, and why a form derived only on a fixed axis cannot reveal the missing term.

**The first equation is a Klein–Gordon equation with a source.** The source is $\sum_{\imath}\mathrm{Sc}(\Gamma_{\imath}^2)$, the trace of the square of the frame's Maurer–Cartan form. It vanishes when the frame is constant, and it is positive for a pure rapidity gradient, because $\Gamma_{\imath}=\tfrac12\partial_{\imath}\theta_{\mathrm{rap}}\,i\vec u_{\mathrm{rap}}$ gives $\Gamma_{\imath}^2=\tfrac14(\partial_{\imath}\theta_{\mathrm{rap}})^2(i\vec u_{\mathrm{rap}})^2=\tfrac14(\partial_{\imath}\theta_{\mathrm{rap}})^2$ using $(i\vec u_{\mathrm{rap}})^2=+e_t$. So

$$
\bigl(\Box_\Phi-4\pi^{2}\nu_m^2\bigr)\varrho+\tfrac14\,\varrho\sum_{\imath}\Bigl(\frac{\partial\theta_{\mathrm{rap}}}{\partial R_{\imath}}\Bigr)^2=0
\qquad\text{(axis fixed)} .
$$

This is the closest analogue in this sector to the quantum potential of the scalar case: a term quadratic in the gradient of an angular parameter, added to the mass equation of the modulus. It is not the same object, because there is no phase and the term is built from the rapidity, not from the phase.

**The second equation is a transport law with a conservation form.** With the axis fixed, the frame bracket is $\Gamma_{\imath}=\tfrac12\partial_{\imath}\theta_{\mathrm{rap}}\,i\vec u_{\mathrm{rap}}$ and $\Gamma_{\imath}^2$ is central, so the traceless part of the second display reduces to

$$
\tfrac12 i\vec u_{\mathrm{rap}}\Bigl(\Box_\Phi\theta_{\mathrm{rap}}+2\sum_{\imath}\frac{\partial\ln \varrho}{\partial R_{\imath}}\frac{\partial\theta_{\mathrm{rap}}}{\partial R_{\imath}}\Bigr)=0
\qquad\Longleftrightarrow\qquad
\sum_{\imath}\frac{\partial}{\partial R_{\imath}}\Bigl(\varrho^2\frac{\partial\theta_{\mathrm{rap}}}{\partial R_{\imath}}\Bigr)=0 .
$$

The rapidity flows with density $\varrho^2$, and the conservation is exact. This is the polar form of the statement that the boost is the velocity: in the spinor case the velocity is the boost, $\tilde V_\Phi=ic\tilde U^{-2}$, and its transport is the third bracket; here the same object appears as a conserved flux with the modulus as its density. The identity is verified on a smooth configuration at the level of $10^{-9}$.

**The spacelike branch.** The same three steps apply with $\tilde A_\Phi=\varrho\tilde U\vec u$, and they are longer because the direction $\vec u$ is differentiated as well as the frame. The result has the same shape: one real equation for $\varrho$ with a source quadratic in the frame's connection, and one equation in the traceless part — three real equations — for the frame and the direction together. This article does not display the second in full; it states the structure and records the explicit form as an open item, because the branch is the one where the direction and the boost axis are locked and the two cannot be varied independently.

## The Lorenz Condition in Polar Variables

**The condition is one scalar equation.** On the timelike branch the scalar part of the conjugate gradient is

$$
S=\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\bigr)=\frac{\partial a'_t}{\partial r'_t}+\vec\nabla_\Phi\cdot\vec A ,
$$

and substituting the word gives, with $\mathrm{ch}=\cosh\frac{\theta_{\mathrm{rap}}}{2}$ and $\mathrm{sh}=\sinh\frac{\theta_{\mathrm{rap}}}{2}$,

$$
S=\varepsilon\Bigl[\mathrm{ch}\,\frac{\partial \varrho}{\partial r'_t}-\mathrm{sh}\,\vec u_{\mathrm b}\cdot\nabla \varrho
+\tfrac12 r\,\mathrm{sh}\,\frac{\partial\theta_{\mathrm{rap}}}{\partial r'_t}-\tfrac12 r\,\mathrm{ch}\,\vec u_{\mathrm{rap}}\cdot\nabla\theta_{\mathrm{rap}}-r\,\mathrm{sh}\,\vec\nabla_\Phi\cdot\vec u_{\mathrm{rap}}\Bigr]=0 .
$$

The display is the divergence of the material-sector element written in the word's variables, and nothing more: the first two terms are $\partial_{r'_t}(\varepsilon r\,\mathrm{ch})$ and the last three are $-\vec\nabla_\Phi\cdot(\varepsilon r\,\mathrm{sh}\vec u_{\mathrm b})$. It is one equation on four parameters, and on shell it removes one of them, leaving the three polarizations of the source article's count.

**What it is.** The divergence of the four-potential is a continuity equation outright, because on the timelike branch the four-potential is the current: with $\varrho=\sqrt{-\langle\tilde A_\Phi\rangle_\natural}$ and $u_{\imath}=A_{\imath}/\varrho$ one has $A_{\imath}=\varrho u_{\imath}$ and $S=\sum_{\imath}\partial_{\imath}(ru_{\imath})$, so the Lorenz condition is the conservation of the field's own current in the flow's own density. That reading is *The Spin-One Fluid*'s, and it is exact.

**What it is not.** It is not the first member of a *pair*. In the scalar Madelung case the phase equation is the continuity equation for $\rho_{\mathrm{num}}=\varrho^2$ and the modulus equation is the Hamilton–Jacobi equation with the quantum potential, and the pair closes because the field is one complex function. Here the field is a real material-sector element: its modulus and its direction are not a complex function, the divergence stands alone, and there is no second conserved density to pair it with — the modulus equation carries the rapidity's gradient as a source and not a potential's gradient as a guidance term. The polar form makes that explicit rather than assuming it.

**Why the condition is implied and not imposed.** The element form proves that the divergence of the Proca equation forces $S=0$, and the proof does not use the polar variables. The polar display is therefore a reading of an equation that is already there, and the count is consistent: four parameters, four field equations, one of which is the Lorenz condition and three of which are dynamical.

## Plane Waves and the Branch as a Region

**A plane wave is a constant frame.** Take $\tilde A_\Phi=\tilde A_0\cos\theta_{\mathrm{pwp}}$ with $\tilde A_0$ a constant timelike element and $\theta_{\mathrm{pwp}}=2\pi\nu'_t r'_t-2\pi\vec\nu_\Phi\cdot\vec r$. The word of the field is then

$$
\varrho=\lvert\cos\theta_{\mathrm{pwp}}\rvert\,\sqrt{-\langle\tilde A_0\rangle_\natural},
\qquad
\tilde U_{\Psi,\mathrm b}\ \text{constant},
\qquad
\varepsilon=\mathrm{sign}\cos\theta_{\mathrm{pwp}} ,
$$

so the boost is fixed by the amplitude and the whole spacetime dependence sits in the scale. The frame bracket vanishes and the scale equation reduces to $(\Box_\Phi-4\pi^{2}\nu_m^2)\varrho=0$, which the cosine satisfies on each side of a node with the dispersion relation $\nu_t^{\prime\,2}=\nu_{\Phi}^{2}+\nu_m^{2}$. The sign $\varepsilon$ flips at every node, and it must: the material-sector element reverses through zero, and the reversal is a change of branch label and not a change of direction.

**The branch is a property of the point.** For a solution, the sign of $\langle\tilde A_\Phi\rangle_\natural$ varies in spacetime, because the field's local value varies. A timelike plane wave crosses the light cone on its nodal surfaces; a field with a spacelike component crosses it on the surfaces where the local material-sector element becomes null. The word is therefore piecewise in spacetime as well as in parameter space, and the two piecewiseness are the same fact read twice. The set where the chart fails is the set where the local material-sector element is lightlike, and for a plane wave that set is the nodal surfaces.

**This is not the nodal set of the scalar case, and it is larger.** In the scalar case the chart fails where the complex number vanishes, $\varrho=0$, and that is a codimension-two set in spacetime. Here the chart fails on the whole light cone of field values, which for a generic solution is a family of three-dimensional surfaces, and $\varrho=0$ is only its corner. The material sector's polar chart is therefore more fragile than the spinor's, and the fragility is the reality of the field again: a real material-sector element has a causal character, and the character can change.

## What the Polar Form Adds and What It Does Not

**Adds.**

- A word for the material sector with the exact count: four parameters for four components on each branch, so no condition, no multiplier and no constraint analysis.
- The two brackets that survive, and the proof that the central bracket is absent identically. The absence is the polar form of the reality of the field.
- The separation of the Proca equation into a scale equation with a source quadratic in the frame's connection and a transport equation for the frame, with the fixed-axis reduction to $\partial_{\imath}(\varrho^2\partial_{\imath}\theta_{\mathrm{rap}})=0$.
- The polar reading of the Lorenz condition as one divergence, which on the timelike branch is the continuity equation of the current $A_{\imath}=ru_{\imath}$, and the reason there is no Madelung pair to go with it.
- The statement that the branch is a spacetime region for a solution, with the lightlike set of field values as the boundary of the chart.

**Does not add.**

- No new solution. The solutions are the element form's, and the plane-wave reading is a re-reading of the source's modes.
- No new prediction and no new degree of freedom. The count of three polarizations is the source's.
- No closure problem: unlike the constrained systems, the count here is exact.
- No simplification of the field equation. The Proca equation is second order in both branches, and the polar form replaces four linear equations by one real equation and one Hermitian-vector equation of three real components, both of them nonlinear in the word's parameters.

**The distinction that matters.** The spinor polar form is a chart on an eight-parameter group of invertibles, and its four brackets are four transport laws. The material polar form is a chart on a four-parameter set, and its two brackets are one transport law and one scale. The difference in the number of brackets is the difference between a complex field and a real one, and it is not a convention.

## The Coupled Word

**The obstruction was the carrier, not the chart.** §*Why the Four-Factor Word Does Not Apply* shows that the free material field's chart has two factors and cannot have four: a central phase factor maps $\mathbb{B}_\Phi$ off itself, and a real field's frame has only a boost in it, so the rotor has nothing to rotate. Both obstructions are statements about the *real* carrier. On the complex carrier both are gone, and the four-factor word applies,

$$
\tilde A=\varrho\,e^{i\theta_{\mathrm{pha}}}\,
\tilde U_{\Psi,\mathrm b}\bigl(\theta_{\mathrm{rap}},\vec u_{\mathrm b}\bigr)\,
\tilde u_{\mathrm r}\bigl(\theta_{\mathrm{rot}},\vec u_{\mathrm r}\bigr),
$$

eight real components and eight parameters, with the norm $\langle\tilde A\rangle_\natural=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ exactly for every value of the other six angles. **The Invertible set is $\varrho>0$ and nothing else**, and the two branches collapse: the free chart's split is the sign of a real norm, and a complex norm has no sign. The zero-divisor cone, which the free chart reached along a lightlike material-sector element, is now only the origin of the chart.

**The phase is the argument of the norm, and that is why the charge exists.** For a real field the norm is real and its argument is a sign, the free chart's $\varepsilon$; for a complex field the argument is $2\theta_{\mathrm{pha}}$, a continuous coordinate. The free field's discrete sign and the coupled field's continuous phase are the same slot of the same word, and the charge is what the slot becomes when it can move.

**The covariant logarithmic derivative, and which brackets the connection reaches.** Differentiating the word and dividing by it,

$$
\tilde A^{-1}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde A
=\frac{\partial_{\imath}\varrho}{\varrho}
+i\frac{\partial_{\imath}\theta_{\mathrm{pha}}}{\partial R_{\imath}}
+\tilde u^{-1}\Gamma_{\imath}\tilde u+\rho_{\imath}
+2\pi i\,qA_{\imath},
\qquad
\Gamma_{\imath}=\tilde U^{-1}\partial_{\imath}\tilde U,\quad
\rho_{\imath}=\tilde u^{-1}\partial_{\imath}\tilde u .
$$

The four terms before the connection have four different algebraic types — a real central scalar, a central imaginary number, a Hermitian vector conjugated by the rotor, a real vector part — and they are the four brackets. The connection's term is separable: it is one central scalar per component, added after the differentiation, with no factor of $\tilde A$ attached to it. That separability is exact and follows from $\tilde A_\Phi$ having central coefficients; it fails as soon as the connection's coefficients are elements.

The type statement then locates the coupling. The temporal slot is $2\pi iqA_t=-2\pi qa'_t$ for a material connection $A_t=ia'_t$, a *real* central number; the spatial slots are $2\pi iqA_{\imath}$, central imaginary numbers. So the connection merges with the scale bracket and the phase bracket and with nothing else: it cannot produce a Hermitian vector, so it cannot reach the boost, and it cannot produce a real vector part, so it cannot reach the rotor. **The two brackets the free chart has are exactly the two the connection reaches**, which is the polar form of the statement that the coupling is a shift of the four-momentum and nothing more at this order.

The reading, slot by slot:

$$
\frac{1}{2\pi}\kappa_t=E+qa'_t,
\qquad
\frac{1}{2\pi}\vec\kappa=\vec p-q\vec A,
\qquad
E=-\frac{1}{2\pi}\frac{\partial\theta_{\mathrm{pha}}}{\partial r'_t},\quad
\vec p=\frac{1}{2\pi}\nabla\theta_{\mathrm{pha}} .
$$

The scalar and vector potentials are the two slots of one element, so the two classical substitutions are one substitution, and **no relative sign between them can be chosen**. That is the element form's §*The Coupling Prescription* read in the chart.

**The local transformation is a phase translation, exactly.** A constant central unit $\digamma_{\mathrm{cph}}$ passes to the left through the whole word and multiplies the leftmost factor, which is the phase factor, so

$$
\digamma_{\mathrm{cph}}\tilde A=\varrho\,e^{i(\theta_{\mathrm{pha}}+\theta_{\mathrm{cph}})}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r},
$$

the phase translated and the other seven parameters fixed, exact to $10^{-16}$. For a pure connection $A_{\imath}=\partial_{\imath}\Lambda$ the added term is a derivative of $2\pi q\Lambda$, so the whole effect is a reparameterisation of one coordinate. The one caveat is the chart's: for a finite shift the translated angle may leave the normal-form interval, and the excess is absorbed by the other factors, so the field is closed under the symmetry and the chart is not.

**The equation in the chart, and the constraint.** The second-order operator becomes the first-order brackets contracted with the units as the field's own frame sees them, $\tilde A^{-1}e_{\imath}^{\natural}\tilde A$ — a contraction with a *field-dependent* frame, which is the chart's real content: the equation is the free one written in the field's frame, with the connection shifted. The trace is the constraint, one complex equation among the four — two real ones among the eight:

$$
\mathrm{Sc}\bigl((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A\bigr)=\frac{2\pi iq}{4\pi^{2}\nu_m^{2}}\,\mathrm{Sc}\bigl(\tilde F_\Phi\tilde F\bigr),
$$

the covariant Lorenz condition, built from the scale and phase brackets and the connection's temporal slot, with the frame's brackets absent from it — because the trace of the *operator* is blind to the frame. What the trace is not blind to is the curvature multiplied by the field strength: the constraint is inhomogeneous, with $2\pi iq\,\mathrm{Sc}(\tilde F_\Phi\tilde F)/4\pi^{2}\nu_m^{2}$ on the right, and the chart's scale and phase brackets are exactly the slots that carry the connection into it.

The mass term's frame factor is where the chart is sharper than anything in the element form: with the rotor trivial the invariant length is $\varrho^{2}$ to $10^{-14}$ for every rapidity, and with the rotor engaged and collinear with the boost the ratio $\mathrm{Sc}(\tilde A^{*}\tilde A^{\natural})/\varrho^{2}$ is independent of the rapidity — $0.7648$ at rapidities $0$, $2$ and $5$ alike for $\theta_{\mathrm{rot}}=0.7$ — while with the two axes perpendicular the same angle gives $0.7648$, $0.7010$ and $0.4401$ at rapidities $0$, $1$ and $2$. **The mass term is the one object in the action that sees the frame's non-Lorentz part, and it sees it only through the angle between the rotor's axis and the boost's.** The coupling does not change that sentence, because the connection cannot reach either angle.

**The honest ledger for the coupled chart.** It shows the count and the phase as one coordinate, the connection's location as two central slots with the temporal one real and the spatial ones imaginary, the local transformation as one coordinate's translation, and the mass term's dependence on the frame's non-Lorentz part. It hides the constraint structure — the field is second order and no momentum vanishes identically — the field strength, whose bilinear dependence on the connection the chart makes longer and not clearer, and the current. So the chart is *sharper about the coupling* and the element form is *sharper about the algebra*, and the coupled band needs both: §*Why the Four-Factor Word Does Not Apply* is a statement about the free carrier, and the four-factor word's home is here.

## Open Questions

1. **The spacelike transport equation.** The explicit form of the traceless equation on the locked branch is not displayed here. It matters because the branch is the one where the field is a spacelike material-sector element and the boost axis and the direction coincide; whether the transport preserves the locking, or whether the locking is compatible only with a subclass of solutions, is not settled.
2. **The crossing set.** The chart fails where the local material-sector element is lightlike. What is the correct continuation across it, and does the continuation preserve the Lorentz condition? The analogous question for the scalar case is answered by the phase's winding; here there is no phase to wind. §*The Coupled Word* answers both halves: on the complex carrier the lightlike failure is only the origin of the chart, and the phase is available.
3. **The spacelike branch's fluid reading.** The timelike branch's flow, its Euler equation and its equation of state are *The Spin-One Fluid*. A spacelike four-potential has no timelike direction to normalise into a velocity, so no fluid reading of the second branch is offered there; whether one exists at all, for instance as a flow of a surface rather than of a medium, is open.

4. **The operator setting.** This article treats the equation with a constant mass and uses the componentwise Klein–Gordon reduction, which is the operator statement. Whether the polar chart survives quantization, and how it composes with the polarization projector of the canonical quantization article, is not attempted.

## Summary

The Proca potential is an element of the material sector, and the material sector's polar word is piecewise. On timelike field values $\tilde A_\Phi=\varepsilon i\varrho\tilde U_{\Psi,\mathrm b}$ with four parameters and a sign; on spacelike ones $\tilde A_\Phi=\varrho\tilde U_{\Psi,\mathrm b}\vec u$ with four parameters, the boost axis locked to $\vec u$; on lightlike values there is no word. The branches are the two signs of the interval of the real material-sector element, obtained by polar decomposition and not by restricting the eight-parameter Schrödinger word: no central angle makes that word anti-Hermitian except for the rotor $\pm e_t$, at the excluded endpoint of the phase range.

The logarithmic derivative is $\tilde A_\Phi^{-1}\partial_{\imath}\tilde A_\Phi=\partial_{\imath}\ln \varrho+\Gamma_{\imath}$ with $\Gamma_{\imath}=\tilde U^{-1}\partial_{\imath}\tilde U$, and the central bracket vanishes identically. The Proca equation separates into

$$
\bigl(\Box_\Phi-4\pi^{2}\nu_m^2\bigr)\varrho+\varrho\sum_{\imath}\mathrm{Sc}\bigl(\Gamma_{\imath}^2\bigr)=0,
\qquad
\sum_{\imath}\Bigl(\partial_{\imath}\Gamma_{\imath}+\Gamma_{\imath}^2-\mathrm{Sc}(\Gamma_{\imath}^2)\Bigr)+2\sum_{\imath}\partial_{\imath}\ln \varrho\,\Gamma_{\imath}=0
$$

with the second in the traceless part; for a fixed axis they reduce to a massive scale equation with a rapidity-gradient source and to $\partial_{\imath}(\varrho^2\partial_{\imath}\theta_{\mathrm{rap}})=0$. The Lorenz condition is one divergence — the continuity equation of the current $A_{\imath}=ru_{\imath}$ — and there is no Madelung pair because there is no phase. For a solution the branch is a spacetime region, bounded by the set where the local material-sector element is lightlike.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t=1,\ \vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Central scalar imaginary |
| $\mathbb{B}_\Phi$, $\mathbb{B}_\Psi$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| ${}^{*}$, ${}^{\natural}$, $\mathrm{Sc}$ | Hermitian conjugation, quaternion conjugation, scalar part |
| $\langle\tilde Q\rangle_\natural=\tilde Q\tilde Q^{\natural}$ | Quaternionic norm; real on $\mathbb{B}_\Phi$ |
| $\tilde A_\Phi=i\,a'_t\,e_t+\vec A$ | Four-potential; $\langle\tilde A_\Phi\rangle_\natural=-(a'_t)^2+\vec A^2$ |
| $\tilde F=\mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ | Field-strength biquaternion |
| $\Box_\Phi=\Delta_\Phi-\partial^2/\partial{r'_t}^2$ | d'Alembertian of the corpus |
| $\partial/\partial R_t=-i\,\partial/\partial r'_t$ | The time-slot derivative |
| $\tilde U_{\Psi,\mathrm b}$ | Boost, $\cosh\frac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ |
| $\theta_{\mathrm{rap}}$, $\vec u_{\mathrm{rap}}$ | Rapidity and boost axis |
| $\vec u$ | Real unit vector, the direction of $\vec A$ on the spacelike branch |
| $\varepsilon=\pm1$ | Sign of $a'_t$ on the timelike branch |
| $\Gamma_{\imath}=\tilde U^{-1}\partial_{\imath}\tilde U$ | Frame bracket, the Maurer–Cartan form |
| $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ | Lorenz scalar |
| $\nu_m=m$ | Mass wave number |

## Further Reading

- [The Free Proca Equation in Biquaternionic Form](the-free-proca-equation-in-biquaternionic-form.html), for the equation, the implied Lorenz condition, and the three polarizations.
- [The Self-Dual and Anti-Self-Dual Split: Spin 1 from the Bivector Plane](the-self-dual-and-anti-self-dual-split-spin-1-from-the-bivector-plane.html), for the carrier of the integer-spin representations and its complex structure.
- [The Dirac Equation in Biquaternionic Polar Variables](the-dirac-equation-in-biquaternionic-polar-variables.html), for the word, the four brackets and the logarithmic derivative.
- [The Klein–Gordon Equation in Biquaternionic Polar Variables](the-klein-gordon-equation-in-biquaternionic-polar-variables.html), for the scalar case and the Madelung pair that this sector does not have.
- *Canonical Quantization of the Biquaternion Proca Field*, for the constraint structure and the polarization projector.
- [The Lagrangian and the Proca Equation in Polar Variables](the-lagrangian-and-the-proca-equation-in-polar-variables.html), for the action in these variables.
- [The Coupled Proca Equation in Biquaternionic Form](the-coupled-proca-equation-in-biquaternionic-form.html), for the carrier that makes the four-factor word available, and for the element form of every statement in §*The Coupled Word*.
- [The Third Polarization and the Self-Dual Split of the Massive Field Strength](the-third-polarization-and-the-self-dual-split-of-the-massive-field-strength.html), for the third state and its place in the split.
- Alexandre Proca, "Sur la théorie ondulatoire des électrons positifs et négatifs", *Journal de Physique et le Radium* **7** (1936) 347–353, for the original massive vector equation.
- Erwin Madelung, "Quantentheorie in hydrodynamischer Form", *Zeitschrift für Physik* **40** (1927) 322–326, for the scalar pair that has no analogue here.
- Takehiko Takabayasi, "Relativistic hydrodynamics of the Dirac matter", *Progress of Theoretical Physics Supplement* **4** (1957) 1–80, for the spin-half fluid whose brackets the material sector truncates.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the biquaternion realization of the even Clifford algebra and its conjugations.
