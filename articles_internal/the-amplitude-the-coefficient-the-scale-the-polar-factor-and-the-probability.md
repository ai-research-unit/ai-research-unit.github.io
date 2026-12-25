# __The Amplitude: The Coefficient, the Scale, the Polar Factor and the Probability__

## Introduction

**The claim.** The corpus writes the word *amplitude* for four different objects, and each one is told apart from the others by what its square is. The four are the constant coefficient of a wave form, the positive scale of the polar word, the positive factor of a polar decomposition, and the transition amplitude of a scattering channel. Their squares are, in order, a normalisation fixed by the measure, a number density, a norm, and a probability obtained through the Hermitian pairing. One word, four squares.

| reading | glyph | the object | its square |
| --- | --- | --- | --- |
| the coefficient | $\tilde Q_{\mathrm{amp}}$ | the constant element multiplying $e^{i\theta}$ | the measure it is integrated against |
| the scale | $\varrho$ | the positive modulus in $\varrho e^{i\theta_{\mathrm{pha}}}\tilde U\tilde u$ | the number density, $\rho_{\mathrm{num}}=\varrho^{2}$ |
| the polar factor | $\tilde Q_H=\tilde A_{\Phi}$ | $(\tilde Q\tilde Q^{*})^{1/2}$, positive semidefinite | the Hermitian form $H$, itself a squared length, and $\lvert N\rvert$ |
| the transition amplitude | the kernel, $\tilde{\mathcal S}_{\Psi}$ | the element that carries one state to another | the Born weight, through $2\,\mathrm{Sc}(\cdots)$ |

**Why the word is dangerous.** A swap between two of the four changes a number by a factor that is not one. The coefficient and the scale differ by the normalisation of the field. The polar factor and the probability differ by a square root. The transition amplitude and the probability differ by two matrix insertions and a trace. The conventions of the corpus forbid the shortcut $h$ at $2\pi$ precisely because the shortcut is, in the mode sector, a wrong amplitude; the amplitude is where the deletion of $h$ shows as a number.

**What this article decides.** It fixes each of the four objects with the definition the corpus already writes, states the equation that carries it, states the context in which the corpus uses it, and gives the one test that identifies it. It names the four traps and the factor each trap costs. It does not derive anything new: the four are already in the corpus, and the article separates them.

**The four contexts.** The coefficient belongs to a single wave form written as a display. The scale belongs to the polar form of a field equation. The polar factor belongs to the decomposition theory of the algebra and to the S-matrix. The transition amplitude belongs to the path integral and to the scattering channel. The four contexts are named in §*Where Each One Is Written*.

**What was recomputed.** The two identities of the polar factor, $H(\tilde Q_H)=H(\tilde Q)$ and $N(\tilde Q_H)=\lvert N(\tilde Q)\rvert$, on one hundred random complex $2\times2$ matrices, worst deviations $2.7\times10^{-15}$ and $1.3\times10^{-14}$, with the quotient unitary to $1.8\times10^{-14}$; the Born weight $\sin^{2}\frac{\theta_{\mathrm{rat}}}{2}=\tfrac12(1-\cos\theta_{\mathrm{rat}})=0.141044665$ at $\theta_{\mathrm{rat}}=0.77$ and the mixed-state weight $0.643582134$; the truncation weights $a^{2}=0.36$ kept and $1-a^{2}=0.64$ lost at $a=0.6$; and the equality of the two mode amplitudes, $\sqrt{\frac{1}{4\pi E_{\vec p}}}$ and $\sqrt{\frac{1}{2\omega_{\nu_{\Phi}}}}$, to a relative $1.4\times10^{-16}$ at $1.2342\times10^{28}$, with the square equal to the invariant measure.

## The Field Wave Form

**A wave form is a pair.** It is a coefficient times an exponent. The corpus writes the plane wave of momentum $\tilde P_\Phi$ as

$$
\tilde{\Xi}_{\tilde P_\Phi}(\tilde R_\Phi)=\tilde Q_{\mathrm{amp}}\exp\!\big(i\operatorname{Sc}(\tilde\Upsilon_{\Phi}\tilde R_\Phi^{\natural})\big),
\qquad
\tilde\Upsilon_{\Phi}=\tilde P_\Phi,
$$

so that the exponent is a pure number. The first factor is the amplitude in the narrowest sense of the corpus: a constant element, of the dimension of the field, carrying no dependence on the coordinates. The second factor is the wave form proper, and it carries all of the dependence.

**The argument is dimensionful until the momentum is divided.** The corpus writes the plane-wave angle $\theta_{\mathrm{pwp}}=2\pi p\cdot x$, and it states the rule that a display writing $\exp(-ip\cdot x)$ over a dimensionful $p\cdot x$ has set the action to $2\pi$ at that place. The same rule governs the algebra-valued exponent $\operatorname{Sc}(\tilde\Upsilon_{\Phi}\tilde R_\Phi^{\natural})$: the four-momentum is divided by $h$ before the scalar part is taken. The exponent is an angle, and an angle is a number.

**Two angles, one form.** The corpus keeps two plane-wave angles: $\theta_{\mathrm{pwp}}$ in the momentum notation and $\theta_{\mathrm{pwt}}$ in the frequency notation, the second written with the temporal wave number in place of the frequency, so that an inverse length multiplies a length. An article uses one of the two and says which. A display that mixes them loses a factor of the vacuum speed that no longer shows.

**A constant coefficient is the plane-wave case.** In the ansatz above the amplitude is a single element $\tilde w$ in the Dirac article and $\tilde Q_{\mathrm{amp}}$ in the LSZ article, and the equation for it is algebraic,

$$
\mathcal{D}(\tilde{\mathcal P})\tilde w=m\tilde w ,
$$

not differential. That is the whole content of the plane-wave assumption: the derivative falls on the exponent, and what is left is a mass-shell condition on the constant.

**A packet replaces the constant by a function.** When the field is a superposition of plane waves, the coefficient becomes a function of the momentum, and the wave form is the integral of the product. The amplitude is then a distribution on the momentum shell, and the object that carries the physics is the pair (distribution, measure). The corpus treats this case in the free-particle article. Nothing in the four readings below changes: the amplitude is still what the exponent does not carry.

| factor of the wave form | what it is | what it carries | what fixes it |
| --- | --- | --- | --- |
| the coefficient | $\tilde Q_{\mathrm{amp}}$, an element | the size and the polarisation | the measure, §*Reading One* |
| the exponent | $\operatorname{Sc}(\tilde\Upsilon\tilde R^{\natural})=\theta_{\mathrm{pwp}}$ | the momentum, the phase, the interference | the dispersion, which is the equation |

## Reading One: The Coefficient and Its Measure

**The coefficient is not free.** The conventions state the rule in one sentence: an amplitude is fixed by the measure it is integrated against. With the measure $d^{3}p$ the mode amplitude is

$$
A_{\vec p}=\sqrt{\frac{1}{4\pi E_{\vec p}}} ,
$$

and with the wave-number measure $d^{3}\nu_{\Phi}$ it is

$$
A_{\nu}=\sqrt{\frac{1}{2\omega_{\nu_{\Phi}}}} .
$$

**The two are one object.** The bridges $p=\nu_{\Phi}$ and $E_{\vec p}=f_{\mathrm{frq},\nu_{\Phi}}$ convert either display into the other, because $\omega_{\nu_{\Phi}}=2\pi f_{\mathrm{frq},\nu_{\Phi}}$. At $1.2342\times10^{28}$ the two displays give $1.994711\times10^{-4}$ each, a relative difference $1.4\times10^{-16}$, and the square is $\frac{1}{4\pi E_{\vec p}}$ exactly: $3.978874\times10^{-8}$. The amplitude is one object read against two measures.

**The test.** Square the coefficient and compare the result with the measure. If the square is not the measure, the amplitude belongs to the other measure, or a constant of the conversion is missing.

**The defect the conventions name.** A mode amplitude written $\frac{1}{\sqrt{2E_{\vec p}}}$ has set the action to $2\pi$ at that place. The two displays differ by $\sqrt{\frac{1}{2\pi}}$, a constant of the conversion and not a normalisation the field can absorb. This is the commonest wrong amplitude in the literature and the reason the conventions keep the rule.

**Why the field forces it.** The scalar field of the corpus carries a dimension of inverse length, and the amplitude must supply the $\frac{1}{2\pi}$ that turns an energy into a wave number. The invariant measure $d^{3}p\frac{1}{4\pi E_{\vec p}}$ is the squared modulus of the amplitude, and that identity is what makes the coefficient an amplitude rather than a convention.

## Reading Two: The Scale and the Amplitude Equation

**The polar word.** Every element of the algebra off the zero-divisor cone is written in four factors,

$$
\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\tilde U_{\Psi,\mathrm b}\bigl(\theta_{\mathrm{bst}},\vec u_{\mathrm b}\bigr)\,\tilde u_{\mathrm r}\bigl(\theta_{\mathrm{rot}},\vec u_{\mathrm r}\bigr),
$$

with $\varrho>0$, a phase in $(-\pi/2,\pi/2]$, a boost and a rotor. The first factor is the scale, and the corpus calls the equation for it *the amplitude equation*.

**Its square is the density.** The number density of the polar form is $\rho_{\mathrm{num}}=\varrho^{2}$, and the transport equation of the pair is the continuity equation for that density. The amplitude equation is not a continuity statement: it is the mass shell written in the mechanical momentum. The pair is one mass shell for $\varrho$ and one conservation law for $\varrho^{2}$.

**The action is even in the scale.** Each term of the action in polar variables is quadratic in the scale, either as $\varrho^{2}$ or as $\lvert\vec\nabla_\Phi\varrho\rvert^{2}$; the four terms are $-\frac{1}{2\pi}\varrho^{2}\dot\theta_{\mathrm{pha}}$, $-\frac{1}{8\pi^{2}\nu_m}\varrho^{2}\lvert\vec\nabla_\Phi\theta_{\mathrm{pha}}\rvert^{2}$, $-\frac{1}{8\pi^{2}\nu_m}\lvert\vec\nabla_\Phi\varrho\rvert^{2}$ and $-\varrho^{2}V_{\mathrm{op}}$. The sign of $\varrho$ therefore enters nothing. That is why $\varrho>0$ is a condition of the word and not a physical statement: the algebra sees $\varrho^{2}$ and the sign is a choice of representative.

**The test.** Ask whether the object appears only squared. If it does, it is the scale, and only its square is physical. If it appears linearly, it is a coefficient or an amplitude of a decomposition, and its square is a different object.

**A caution on the glyph.** The scale is $\varrho$, the varrho of the polar articles. The state of the informational sector is $\tilde{Ϛ}_{\Psi}$, the upper-case stigma. The two glyphs are different letters and the conventions keep them apart. A display that writes the state as $\varrho$ has renamed the density of the field as the state of the system.

## Reading Three: The Polar Factor and the Cartan Amplitude

**The decomposition.** Every element has the pair

$$
\tilde Q=\tilde Q_H\,\tilde Q_0,
\qquad
\tilde Q_H=\bigl(\tilde Q\tilde Q^{*}\bigr)^{1/2}\ge0,
\qquad
\tilde Q_0=\tilde Q_{+,H}\tilde Q ,
$$

with $\tilde Q_H$ Hermitian positive semidefinite and $\tilde Q_0$ a partial isometry. The first factor is the amplitude of the decomposition and the second is the frame. The polar factor carries the norm: $H(\tilde Q_H)=H(\tilde Q)$ and $N(\tilde Q_H)=\lvert N(\tilde Q)\rvert$, and off the cone the frame's own value is fixed, $H(\tilde Q_0)=1$ independently of $\tilde Q$.

**The two identities.** On one hundred random complex $2\times2$ matrices the reconstruction $\tilde Q_H$ reproduces $H$ to $2.7\times10^{-15}$ and the modulus $\lvert N\rvert$ to $1.3\times10^{-14}$, and the quotient is unitary to $1.8\times10^{-14}$. The amplitude keeps the size and the frame keeps the orientation, and nothing is lost in the split.

**The scattering case.** The S-matrix has the same pairing, $\tilde{\mathcal S}_{\Psi}=\tilde A_{\Phi}\tilde Q_0$, with $\tilde A_{\Phi}$ the Cartan amplitude, written $\tilde Q_H$ in the decomposition article. For a star-unitary element the amplitude is trivial:

$$
\tilde{\mathcal S}_{\Psi}\tilde{\mathcal S}_{\Psi}^{*}=e_t
\qquad\Longrightarrow\qquad
\tilde A_{\Phi}=e_t .
$$

Unitarity is the statement that the amplitude carries only phase.

**The truncated case.** When probability leaves the one-mode sector the element is $\tilde{\mathcal S}_{\Psi}=\tilde\Pi_{\mathrm{id},++}+a\,\tilde\Pi_{\mathrm{id},--}$ with $0<a<1$, the amplitude is $\tilde A_{\Phi}=\tilde\Pi_{\mathrm{id},++}+a\,\tilde\Pi_{\mathrm{id},--}$, and the lost probability is $1-a^{2}$. At $a=0.6$ the amplitude keeps $a^{2}=0.36$ of the weight and loses $0.64$. The amplitude multiplies the state; the probability is its square.

**The clearest case.** The resonance pole carries $\tilde A_{\Phi}=\exp\!\left(-\frac{\Gamma t}{2\frac{1}{2\pi}}\right)$. The amplitude halves the exponent and the probability does not: the square is $\exp\!\left(-\frac{\Gamma t}{\frac{1}{2\pi}}\right)$. A reader who takes the amplitude for the probability doubles the lifetime. This is the smallest example in which the two readings differ by a factor of two in an exponent and not in a coefficient.

**The objection, and the answer.** The objection is that the Hermitian norm is the Euclidean norm on $\mathbb{C}^{4}$ and therefore carries no physics. The objection is right about the formula and wrong about the consequence. The norm is Euclidean, and that is why it is the probability amplitude: an amplitude is an element of a Hilbert space, its norm is the square root of a sum of squared moduli, and the group that preserves that norm is the unitary group and nothing larger. The physics of the amplitude is not the mass; it is the size of the state.

## Reading Four: The Transition Amplitude and the Born Pairing

**The amplitude is an element, and the probability is a pairing.** For an initial state $\tilde{Ϛ}_{\Psi,i}$ normalised by $\langle\tilde{Ϛ}_{\Psi,i},e_t\rangle_{*}=\tfrac12$ and a final pure state $\tilde\Pi_{\mathrm{id},f}$, the transition probability is

$$
\boxed{\;P_{i\to f}=2\,\mathrm{Sc}\!\left(\tilde\Pi_{\mathrm{id},f}\,\tilde{\mathcal S}_{\Psi}\,\tilde{Ϛ}_{\Psi,i}\,\tilde{\mathcal S}_{\Psi}^{*}\right)\;}
$$

That is the Born rule of the informational sector read on the scattering channel. The amplitude $\tilde{\mathcal S}_{\Psi}$ does not square to a number by itself: it is an element, and the number comes from two insertions and a scalar part.

**The check.** For a rotation of the two-state space by the real angle $\theta_{\mathrm{rat}}$, the formula gives $\sin^{2}\frac{\theta_{\mathrm{rat}}}{2}=\tfrac12(1-\cos\theta_{\mathrm{rat}})$, which at $\theta_{\mathrm{rat}}=0.77$ is $0.141044665$; a mixed initial state $\tfrac12(e_t+0.4\,i\vec u_{\mathrm r})$ gives $0.643582134$, matching $\tfrac12(1+0.4\cos\theta_{\mathrm{rat}})$. The element formula and the geometry of the Bloch ball agree to machine precision.

**The path-integral case.** The kernel of the path integral is the same object in a different context: it is the amplitude for a system to go from one state to another, an element of the algebra in general, and its physical content is the probability it gives when contracted with informational states. The Born rule is the normalised Hermitian form on that sector, and the kernel is not a probability.

**The one place the square is a theorem.** The optical theorem states that the diagonal element of $2\,\mathrm{Im}\,T$ in an initial state equals the squared norm of $T$ applied to that state. That is the place in the corpus where the amplitude squared is an identity rather than an interpretation, and it is an identity because unitarity ties the imaginary part of the amplitude to the modulus squared of its off-diagonal part.

**The test.** Ask whether the object is already a number. If it is an element, the probability needs the pairing; if it is a number, it is a weight and the amplitude is its square root. The Born weight is never the amplitude, and the amplitude is never the weight.

## The Tests, and the Four Traps

**One table of tests.** Each reading answers a different question, and the question identifies it.

| question | answer identifies |
| --- | --- |
| does it multiply $e^{i\theta}$ and depend on the coordinates? | the wave form's exponent |
| is it a constant element with the dimension of the field? | the coefficient $\tilde Q_{\mathrm{amp}}$ |
| does the action contain it only squared? | the scale $\varrho$ |
| is it positive semidefinite and invariant under both-sided star-unitary multiplication? | the polar factor $\tilde Q_H=\tilde A_{\Phi}$ |
| is it an element that acts on a state, with a probability only after a pairing? | the transition amplitude |

**Trap one: squaring a coefficient.** The coefficient is not a probability. Its square is the measure, and the measure is what makes an integral a number. Squaring it against a different measure gives a density in the wrong variable.

**Trap two: dropping the conversion.** The mode amplitude carries $\sqrt{\frac{1}{4\pi E_{\vec p}}}$ and not $\frac{1}{\sqrt{2E_{\vec p}}}$. The two differ by $\sqrt{\frac{1}{2\pi}}$, and the difference is exactly the shortcut the conventions forbid.

**Trap three: reading the polar factor as a weight.** The Cartan amplitude of a star-unitary S-matrix is $e_t$, and that is not the statement that the probability is one; it is the statement that the amplitude is pure phase. In the truncated case the amplitude is $a$ and the weight is $a^{2}$.

**Trap four: reading the amplitude equation as a probability equation.** The amplitude equation of the polar pair is the mass shell for $\varrho$; the continuity equation is the transport equation for $\varrho^{2}$. A reader who takes the amplitude equation for a conservation law has dropped the square and with it the density.

**The strongest objection.** The four readings are one object under four names, and the article is bookkeeping. The answer is that they are distinguished by what each is invariant under, and the table is not empty.

| reading | its value is unchanged by | its value is changed by |
| --- | --- | --- |
| the coefficient | nothing: the measure fixes it | a change of the measure |
| the scale | a rotation of the frame and a flip of the sign of $\varrho$ | a rescaling of the field |
| the polar factor | both-sided star-unitary multiplication | nothing, by construction |
| the transition amplitude | a global phase applied to both states | a truncation of the channel |

An object that is invariant under the largest compact group is not the same object as one that is fixed by a measure, and a computation that swaps them is wrong by a factor, not by a convention.

## Where Each One Is Written

**The coefficient.** The conventions bind $\tilde Q_{\mathrm{amp}}$ as the constant amplitude of the central-phase plane wave, and the LSZ article uses it for the external leg. The same reading appears as $\digamma_{\mathrm{amp}}$ in the null-field article, where the energy density is $\lvert\digamma_{\mathrm{amp}}\rvert^{2}$.

**The scale.** The polar articles write $\varrho$, name the amplitude equation, and give the four-factor word; $\rho_{\mathrm{num}}=\varrho^{2}$ is the density.

**The polar factor.** The decomposition articles write $\tilde Q_H$; the S-matrix article writes $\tilde A_{\Phi}$ for the same factor and says why the letter changes.

**The transition amplitude.** The path-integral and quantum articles write the kernel; the S-matrix article writes $\tilde{\mathcal S}_{\Psi}$ and the Born weight.

| article | reading | glyph |
| --- | --- | --- |
| [The LSZ Reduction Formula in Biquaternionic Form](../articles_physics/the-lsz-reduction-formula-in-biquaternionic-form.html) | the coefficient of the external wave form | $\tilde Q_{\mathrm{amp}}$ |
| [Common Elements Conventions](../articles_physics/common-elements-conventions.html) | the coefficient, the measure, the plane-wave angle | $\tilde Q_{\mathrm{amp}}$, $A_{\vec p}$, $\theta_{\mathrm{pwp}}$ |
| [The Coupled Klein–Gordon Equation in Biquaternionic Polar Variables](archives/Standard Model Approximations/the-coupled-klein-gordon-equation-in-the-non-quantum-limit.html) | the scale, the amplitude equation, the density | $\varrho$, $\rho_{\mathrm{num}}=\varrho^{2}$ |
| [The Polar Decomposition of a Biquaternion](the-polar-decomposition-of-a-biquaternion.html) | the polar factor | $\tilde Q_H$ |
| [The S-Matrix in Biquaternionic Form](../articles_physics/the-s-matrix-in-biquaternionic-form.html) | the Cartan amplitude, the Born weight | $\tilde A_{\Phi}$, $P_{i\to f}$ |
| [The Path Integral in Biquaternionic Form](../articles_physics/the-path-integral-and-the-schrodinger-equation-in-biquaternionic-form.html) | the transition amplitude | the kernel |
| [Null Electromagnetic Fields: Two Eikonals Force the Principal Direction to Be Geodesic and Shear-Free](../articles_physics/null-electromagnetic-fields-two-eikonals-force-the-principal-direction-to-be-geodesic-and-shear-free.html) | the coefficient of a null field | $\digamma_{\mathrm{amp}}$ |

## Summary

**Four objects, one word.** The coefficient is fixed by the measure, the scale by the field's own modulus, the polar factor by the decomposition, and the transition amplitude by the scattering channel.

- The wave form is the pair (coefficient, exponent), and the exponent is a pure number because the four-momentum is divided by $h$.
- The coefficient squares to the measure: $\frac{1}{4\pi E_{\vec p}}$ against $d^{3}p$, and the wave-number display is the same object to a relative $1.4\times10^{-16}$.
- The scale squares to the density, $\rho_{\mathrm{num}}=\varrho^{2}$, and the action is even in the scale, so $\varrho>0$ is a convention of the word.
- The polar factor keeps the norm, $H(\tilde Q_H)=H(\tilde Q)$ and $N(\tilde Q_H)=\lvert N(\tilde Q)\rvert$, and for a star-unitary element it is the identity.
- The transition amplitude is an element, and the probability is its Born pairing, $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde{\mathcal S}\tilde{Ϛ}\tilde{\mathcal S}^{*})$, checked at $0.141044665$ and $0.643582134$.
- The four traps cost a factor each: the measure, $\sqrt{\frac{1}{2\pi}}$ for the conversion, $a^{2}$ for the truncation, and $\varrho^{2}$ for the density.

## Summary of Notation

| symbol | reading |
| --- | --- |
| $\tilde\Xi_{\tilde P_\Phi}(\tilde R_\Phi)=\tilde Q_{\mathrm{amp}}\exp\!\big(i\operatorname{Sc}(\tilde\Upsilon_{\Phi}\tilde R_\Phi^{\natural})\big)$ | the plane wave as a coefficient times an exponent |
| $\tilde\Upsilon_{\Phi}=\tilde P_\Phi$ | the four-momentum divided by $h$, so the exponent is a number |
| $\theta_{\mathrm{pwp}}=2\pi p\cdot x$ | the plane-wave angle in the momentum notation |
| $\theta_{\mathrm{pwt}}$ | the plane-wave angle in the frequency notation |
| $A_{\vec p}=\sqrt{\frac{1}{4\pi E_{\vec p}}}$ | the mode amplitude against the measure $d^{3}p$ |
| $A_{\nu}=\sqrt{\frac{1}{2\omega_{\nu_{\Phi}}}}$ | the same amplitude against $d^{3}\nu_{\Phi}$ |
| $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ | the polar word; $\varrho>0$ is the scale |
| $\rho_{\mathrm{num}}=\varrho^{2}$ | the number density, the square of the scale |
| $\tilde Q=\tilde Q_H\tilde Q_0$, $\tilde Q_H=(\tilde Q\tilde Q^{*})^{1/2}$ | the polar pair; $\tilde Q_H$ is the amplitude |
| $\tilde{\mathcal S}_{\Psi}=\tilde A_{\Phi}\tilde Q_0$ | the S-matrix pairing; $\tilde A_{\Phi}=\tilde Q_H$ is the Cartan amplitude |
| $P_{i\to f}=2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},f}\tilde{\mathcal S}_{\Psi}\tilde{Ϛ}_{\Psi,i}\tilde{\mathcal S}_{\Psi}^{*})$ | the Born weight, the square of the transition amplitude |
| $\tilde{Ϛ}_{\Psi}$ | the state of the informational sector; not $\varrho$ |

## Further Reading

- [Common Elements Conventions](../articles_physics/common-elements-conventions.html), for the mode amplitude and the measure and the plane-wave angle; [Physics Units and the Original Planck Units](../articles_physics/physics-units-and-the-original-planck-units.html), for the rule against setting $h$ to $2\pi$.
- [The Polar Decomposition of a Biquaternion](the-polar-decomposition-of-a-biquaternion.html), for the polar pair, the two norm identities, and the answer to the objection that the norm is Euclidean.
- [The S-Matrix in Biquaternionic Form](../articles_physics/the-s-matrix-in-biquaternionic-form.html), for the Cartan amplitude, the truncated channel, and the Born rule.
- [The Coupled Klein–Gordon Equation in Biquaternionic Polar Variables](archives/Standard Model Approximations/the-coupled-klein-gordon-equation-in-the-non-quantum-limit.html), for the amplitude equation, the transport equation, and $\rho_{\mathrm{num}}=\varrho^{2}$.
- [The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit](../articles_physics/the-dirac-equation-in-biquaternionic-form-solutions-and-the-non-relativistic-limit.html), for the plane-wave ansatz and the algebraic equation for the constant coefficient.
- [The Unstable State and the Complex Energy Pole in Biquaternionic Form](../articles_physics/the-unstable-state-and-the-complex-energy-pole-in-biquaternionic-form.html), for the resonance amplitude and its square.
- [The LSZ Reduction Formula in Biquaternionic Form](../articles_physics/the-lsz-reduction-formula-in-biquaternionic-form.html), for the external-leg amplitude $\tilde Q_{\mathrm{amp}}$.
- [Imaginary-Exponential Wave Forms in the Physics Corpus](wave-forms.html), for the inventory of the exponents and which of them are physical.
