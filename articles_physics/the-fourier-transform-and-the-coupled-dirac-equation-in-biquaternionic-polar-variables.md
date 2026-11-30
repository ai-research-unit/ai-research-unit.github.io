# __The Fourier Transform and the Coupled Dirac Equation in Biquaternionic Polar Variables__

----> <a href="../articles_physics_simplified/the-fourier-transform-and-the-coupled-dirac-equation-in-biquaternionic-polar-variables_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

In momentum space the coupled Dirac equation separates into two things: what every wave number does on its own, and what the connection does to the set of wave numbers. *The Coupled Dirac Equation in Biquaternionic Polar Variables* writes the same equation in the complete polar decomposition $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ and reads the momentum, the velocity and the spin transport in a background. This article transforms that equation and asks which of its terms are diagonal in the mode label.

The kinetic term and the mass term are both diagonal in momentum, in every setting. The kinetic term is diagonal because a derivative is a multiplier at each wave number, and that is a property of the derivative and not of the coefficients. The mass term is diagonal in momentum and off-diagonal in the part label, because it is a constant central coefficient multiplying one part into the other. **The coupling is the only source of mode mixing**, and it mixes exactly when $\tilde A_\Phi$ depends on position.

The second half of the finding is about redundancy. A local transformation with a linear phase moves the support of a mode and leaves its count alone; anything else re-superposes the modes. Redundancy is therefore the only rearrangement of the mixing that leaves the equation fixed, and it removes the mixing exactly when the connection is a pure gradient. The parent's two settings are the two cases of that one distinction: a connection that is a gradient and a connection that carries a curvature.

The polar reading is a per-mode reading, and that is a statement about the word. A mode has one wave number, so its word has four constants and no momentum dependence. A superposition has no single word. This is why the coupling's mixing is invisible to any one word: what mixes is the sum, and the word describes one term of the sum.

The companion classifies the order of the operator the transform produces. *The Fourier Transform and the Coupled Dirac Equation in Biquaternionic Form* shows that the coupling is a multiplier exactly when the connection is constant, a first-order operator for a linear connection, and a convolution otherwise. This article counts what the same operator does to the mode basis. Neither article's answer depends on the other's.

The denial and the inheritance. The transform carries $\mathbb{B}$-valued functions to $\mathbb{B}$-valued functions; it does not carry a material-sector field to an informational-sector field. The connection is the parent's anti-Hermitian $\tilde A_\Phi$, and the coupling element $\frac{2\pi i\,ϙ}{h}\tilde A_\Phi$ is that same element multiplied by the central $i$. **There is no new prediction and no new solution**: the equation, the word, the transformation law and the constant-potential solutions are the parents'.

## Conventions

The algebra, the products, the two forms, the invertibles and the sectors are those of *Algebra and Element Conventions*, *Product and Form Conventions*, *Norm and Pairing Conventions*, *Physics Units and Common Elements Conventions*. The word and its four brackets are the polar parent's, and the transform is the one of *Derivatives, Fields and Transforms*, with the symbol rule quoted in derived form:

$$
\tilde\nabla_\Phi\longmapsto 2\pi i\tilde\Upsilon_\Phi ,
\qquad
(\tilde\nabla_\Phi)^{\natural}\longmapsto 2\pi i\tilde\Upsilon_\Phi^{\natural},
\qquad
\tilde\Upsilon_\Phi=2\pi i\nu_t'e_t+2\pi\vec\nu_\Phi ,
\qquad
2\pi\nu_t'=\frac{\omega}{c}.
$$

The temporal slot is fixed once and then used. Because $\partial/\partial R_t=-i\,\partial/\partial r_t'$ and the plane wave's phase carries $-\nu_t'r_t'$, the temporal slot of the symbol is $+ik_t'$. On $\tilde\Xi=\tilde\Xi_0\exp(i\theta_{\mathrm{pha}})$ with $\theta_{\mathrm{pha}}=2\pi\vec\nu_\Phi\cdot\vec r-2\pi\nu_t'r_t'$ one has $\tilde\nabla_\Phi e^{i\theta_{\mathrm{pha}}}=2\pi i\tilde\Upsilon_\Phi e^{i\theta_{\mathrm{pha}}}$, which is the polar parent's identity and the only symbol statement used below.

The coupled operator and the central phase. The parent's covariant derivative is $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{2\pi i\,ϙ}{h}\tilde A_\Phi$, the transformation law is $\tilde A_{\Phi,2}=\tilde A_\Phi-\tilde\nabla_\Phi\Gamma$ with the field transforming by $\digamma_{\mathrm{cph}}=\exp(i\theta_{\mathrm{cph}})$, and the connection angle is

$$
\theta_{\mathrm{cph}}=\frac{2\pi ϙ\,\Gamma}{h},
\qquad
\Gamma\ \text{real}.
$$

The connection is written anti-Hermitially, and that is the parent's writing. On $\mathbb{B}_\Phi$ one has $\tilde A_\Phi^{*}=-\tilde A_\Phi$, so $\frac{2\pi i\,ϙ}{h}\tilde A_\Phi$ is Hermitian and the coupling sits in the informational sector as an element. The article uses that element and does not replace it by a loosely related one: it is the same $\tilde A_\Phi$, multiplied by the same central $i$, in every display.

## The Word of a Mode

**A mode is a point of the wave-number space and one element attached to it.** The field of a single mode is $\tilde\Xi_0\exp(i\theta_{\mathrm{pha}})$, the transform is supported on the single wave number $\tilde\Upsilon_\Phi$, and the amplitude there is $\tilde\Xi_0$. This is a structural statement: the transform of a plane wave is a delta at the phase gradient, and nothing below needs a general field to make it.

The amplitude's word has four constants. Because $\tilde\Xi_0$ is one element of $\mathbb{B}$ it has a word $\tilde\Xi_0=r_0e^{i\theta_0}\tilde U_{\Psi,\mathrm b,0}\tilde u_{\mathrm r,0}$ wherever it is $N$-regular, and the four factors are numbers of the mode. None depends on the wave number, because the mode has one wave number.

The kinetic bracket becomes the label. The polar parent's second bracket is $i\partial_{\imath}\theta_{\mathrm{pha}}+\frac{2\pi i\,ϙ}{h}A_{\imath}$, a central imaginary element per component, and with the connection it is the covariant wave number of the mode. So the coupling's temporal slot is a change of the label and nothing else: it shifts $\tilde\Upsilon_\Phi$ to $\tilde\Upsilon_{\Phi,\mathrm{gco}}$ and leaves the amplitude's four constants where they are.

The constant-$\tilde A_\Phi$ licence, stated where the multiplier is first used. The momentum-space reading in this section treats $\frac{2\pi i\,ϙ}{h}\tilde A_\Phi$ as a multiplier at each wave number. That is legitimate exactly when $\tilde A_\Phi$ is constant, and the licence is stated here, used here, and dropped at §*What Is Diagonal and What Mixes*, where the mixing is counted.

The scale bracket has no share of the connection, and the check is exact. The parent's type table assigns the connection to the phase bracket and the boost bracket and to nothing else, because the scale bracket $\frac12\partial_{\imath}\ln \varrho^{2}$ is a real central scalar and a central imaginary element cannot produce one. In momentum space the corresponding statement is that the coupling cannot change the amplitude's density: over one hundred random amplitudes multiplied by a central phase, the norm changed exactly as $\langle\tilde\Xi_0\rangle_\natural\mapsto e^{2i\theta_{\mathrm{cph}}}\langle\tilde\Xi_0\rangle_\natural$ with deviation $4.2\times10^{-15}$, and the scale, read as the square root of the norm's modulus, changed by $0.0\times10^{0}$.

The boost is untouched at a point, and the rotor's invariant is untouched up to the norm. The boost is read from $\tilde\Xi\tilde\Xi^{*}$, which is invariant under a central phase: over the same one hundred draws the change was $5.3\times10^{-15}$. The rotor is not read from $\tilde\Xi^{\natural}\tilde\Xi$ alone, because that product is $\varrho^{2}e^{2i\theta}$ times the unit $\tilde U_{\Psi,\mathrm b}^{-1}\tilde u_{\mathrm r}^{-1}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$, in which both frames appear; but the ratio $\tilde\Xi^{\natural}\tilde\Xi/\langle\tilde\Xi\rangle_\natural$ is invariant, since $\natural$ does not conjugate coefficients and numerator and denominator are multiplied by the same square of the phase: over the same draws the ratio changed by $2.6\times10^{-16}$. Both statements are structural: a central element commutes with everything on its left, and $\natural$ is real-linear.

The boost bracket's share is a derivative and not a value. The connection's spatial slot adds to the boost bracket, which is the derivative of the boost along the path, so the potential changes the rate at which the frame turns and not the frame at an event. In momentum space the velocity is read from the boost, so the potential shifts the velocity and leaves the spin orientation of the amplitude alone.

## What Is Diagonal and What Mixes

Finding 1, first part. The kinetic term is diagonal in momentum in every setting. The derivative's symbol is $2\pi i\tilde\Upsilon_\Phi$, a multiplier at each wave number with no coupling between different ones, and the statement holds with or without a connection because the connection is a separate summand.

The weaker statement must not be substituted. It would be wrong to say that the kinetic term is diagonal only in the constant setting. The diagonal character belongs to the derivative: even in a position-dependent background the derivative's own contribution is $2\pi i\tilde\Upsilon_\Phi$ at each wave number, and what spoils the diagonality is the coupling, which is the other summand. The distinction is the article's first structural point, and the count makes it visible: three modes in, three modes out of sixty-four, with residual $9.2\times10^{-17}$ of the peak against $2\pi i\tilde\Upsilon_\Phi$ times the transform.

The mass is diagonal in momentum and off-diagonal in the part label. The symbol is

$$
\mathcal{D}(\tilde\Upsilon_\Phi)=
\begin{pmatrix}
-2\pi\nu_m & 2\pi i\tilde\Upsilon_\Phi^{\natural}+\frac{i\,ϙ}{h}\tilde A_\Phi^{\natural}\\[2pt]
2\pi i\tilde\Upsilon_\Phi+\frac{i\,ϙ}{h}\tilde A_\Phi & -2\pi\nu_m
\end{pmatrix},
$$

with the two diagonal entries equal to the same real central number and no wave number in either. The mass therefore cannot mix two wave numbers, because it carries none, and it does mix the two parts, because it multiplies one into the other.

The two halves of that sentence are independent, and both are checked. The equality of the diagonal blocks held at deviation $0.0$ over twenty random momenta and masses, and the source of the equality is structural: the mass coefficient multiplies the field without differentiating it. The off-diagonality is likewise structural: the pair's two members equate $\tilde\Xi_R$ with $\tilde\Xi_L$ through the same $\nu_m$.

The determinant is the shell, and the mass appears in it as a square. Composing the two members gives $2\pi i\tilde\Upsilon_\Phi^{\natural}2\pi i\tilde\Upsilon_\Phi=4\pi^{2}\nu_m^{2}$ and the determinant of the display above is $4\pi^{2}\nu_m^{2}-\langle 2\pi i\tilde\Upsilon_\Phi\rangle_\natural=4\pi^{2}\nu_m^{2}-k^{2}$. Over the same twenty draws the computed element equalled $\nu_m^{2}-k^{2}$ with deviation $0.0$. That is why the dispersion relation is one scalar equation: the mass's off-diagonality is annihilated by the second member's diagonal action, and what survives is one number.

The coupling mixes modes exactly when the connection depends on position. The count used a grid of sixty-four samples and one input mode at index eleven. A constant connection left one occupied mode of sixty-four, with the median coefficient at $3.6\times10^{-16}$ of the peak. A smooth bump of width $0.6$ left seventeen of sixty-four. A spike of one sample left sixty-three of sixty-four. A linear connection left all sixty-four, with the envelope $\lvert G(k_0+\Delta_\Phi)\rvert\cdot\lvert\Delta_\Phi\rvert$ constant at $38.4$ to within $1.3\%$ over $\Delta_\Phi=1,\dots,8$.

The envelope is the transform of the profile, and the numbers are its regimes. A constant profile has a delta for a transform, so the convolution reproduces the mode; a smooth profile has a narrow transform, so it mixes a few neighbours; a spike has a nearly flat transform, so it mixes everything; a linear profile has a transform that is a derivative of a delta, so the coupling falls as the inverse of the separation. **The mixing is a statement about the profile's smoothness and not about its size**: a strong constant connection mixes nothing and a weak spiky one mixes everything.

What the mixing does to the word is nothing, and that is the point. A mixed state is a superposition, a superposition is not an $N$-regular element with one word, and the polar variables describe one term of the sum at a time. So the polar reading survives the coupling mode by mode, and the mixing itself has no word. A reader who expects the rotor to tilt because the modes mix will not find it here: the tilt would be a property of a sum, and the word is a property of a term.

What the mixing does to the spectrum is a relocation of weight. Each occupied mode carries its own amplitude and its own four constants, and the coupling distributes weight across modes without changing the per-mode structure that §*The Word of a Mode* describes. That is why the polar variables can be used in a background at all: the background changes which modes are present, not what a mode is.

## Redundancy and the Two Settings

Redundancy is the only rearrangement that leaves the equation fixed. The parent's transformation moves $\tilde\Xi$ by a central phase and $\tilde A_\Phi$ by a gradient, and the pair is form-invariant. In the word it moves $\theta_{\mathrm{pha}}$ and nothing else. In momentum space it moves the support, and how it moves it depends on one property of $\Gamma$.

A linear central phase translates. With $\theta_{\mathrm{cph}}$ linear, the multiplication is a translation of the support by $\vec\nabla_\Phi\theta_{\mathrm{cph}}$, so the count of occupied modes is preserved and each mode keeps its amplitude up to the phase. The parent's constant-potential case is exactly this: the representative that removes a constant connection is linear in $\Gamma$, and it acts on a plane wave by multiplication.

A non-linear central phase re-superposes. With $\theta_{\mathrm{cph}}$ quadratic the multiplication is a convolution, the count of occupied modes grows, and the spectrum is rearranged rather than moved. The equation is still form-invariant, so nothing observable has changed; what has changed is the mode decomposition, which is a description.

**The invariant object is the curvature, and it is what decides which case one is in.** A connection that is a gradient has zero field strength and can be set to zero by a choice of representative, hence to a constant, hence to a multiplier. A connection with nonzero field strength cannot be removed by a choice of representative in any $\Gamma$, and the mixing it produces is physical in the only sense the equation has.

The two settings of the parent are the two cases of that distinction. The constant potential, solved in closed form, is the zero-curvature case: its connection is a gradient and its mixing is removable. The general static connection, whose constants of motion the parent lists, is the case in which the curvature need not vanish. The check is one line on each side: on a $32\times32$ grid of spacing $0.05$ the curvature component was $0.0\times10^{0}$ for a constant $\tilde A_t$ and $0.9$ for $\tilde A_t=i\,0.9\,x$.

So "redundancy is the only source of mode mixing" has a precise reading. Every mixing pattern that a local transformation can remove is removed exactly when the curvature vanishes; the remainder is not a representative artefact and no $\Gamma$ touches it. The sentence is not a claim that redundancy produces observable mixing, which it cannot, but that it is the only operation which changes the mixing without changing the equation.

What the polar variables add to that sentence is where the change lands. A local transformation moves the angle, so the momentum-space translation it induces is a translation of the label; the amplitude's scale, boost and rotor are untouched. That is the same type table as §*The Word of a Mode*, read now as a statement about a symmetry rather than about a background.

## Limits

Constant coefficients, and the licence's reach. The momentum-space reading needs the connection to be constant only where a multiplier is claimed; the count of mixed modes needs nothing, because a convolution is defined for any connection. The licence is stated once, used in §*The Word of a Mode*, and dropped in §*What Is Diagonal and What Mixes*.

The abelian component form. The parent separates the covariant derivative into components because the coefficients $A_{\imath}$ are central scalars. A non-abelian connection would add a commutator, the momentum-space coupling would not be a convolution of the field with a kernel alone, and the count of mixed modes would not be a property of one profile.

The companion's question is the order, and it is not this article's. *The Fourier Transform and the Coupled Dirac Equation in Biquaternionic Form* classifies the coupling as a multiplier, a first-order operator or a convolution, and shows that the rung of that ladder is representative-dependent while its floor is not. A count of occupied modes and an order of an operator are different measurements: a first-order operator can leave a mode count at one for a suitable profile, and a multiplier can spread a mode if it is a distribution. The two articles agree at the constant case and separate everywhere else.

The denial, once more. Every object above is an element of $\mathbb{B}$ or a coefficient of one. No step carries a field out of its sector, and the transform's amplitude at a wave number is the same eight real numbers at a point that the field had at an event, resummed.

## Open Questions

One question is left open: whether the mixing count has an invariant refinement. The count of occupied modes depends on the basis and on the threshold, and the curvature is the only invariant the article can point to. Whether some spectral measure of the mixing — a weight, a spread, a decay rate — is a function of the curvature alone, and not of the representative, is not settled here; the linear case suggests it, because its $1/\Delta k$ envelope is the transform of a constant field strength and nothing else.

## Summary

In momentum space a mode is a point and an element, and the element's word has four constants. The kinetic term is diagonal in momentum in every setting, because the derivative is a multiplier at each wave number; the mass term is diagonal in momentum and off-diagonal in the part label, because it is a constant central coefficient. The determinant of the symbol is $\nu_m^{2}-k^{2}$, exact over twenty draws, which is why the mass shell is one scalar equation.

The coupling is the only source of mode mixing, and the mixing is the smoothness of the connection read in the mode basis. One mode in gave one mode out for a constant connection, seventeen for a smooth bump, sixty-three for a spike and all sixty-four for a linear one, whose envelope fell as $1/\Delta k$ with $\lvert G\rvert\cdot\lvert\Delta_\Phi\rvert=38.4$ to within $1.3\%$. A strong constant connection mixes nothing and a weak spiky one mixes everything.

Redundancy is the only rearrangement that leaves the equation fixed, and it removes the mixing exactly when the connection is a pure gradient, which is exactly when the curvature vanishes: $0.0$ for a constant $\tilde A_t$ against $0.9$ for $\tilde A_t=i\,0.9x$. A linear central phase $\theta_{\mathrm{cph}}=\frac{2\pi ϙ\Gamma}{h}$ translates the support and preserves the count; anything else re-superposes. The parent's two settings are the two cases of that one distinction.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ | The polar word; four factors, eight parameters |
| $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{2\pi i\,ϙ}{h}\tilde A_\Phi$ | The parent's covariant derivative |
| $\tilde\Upsilon_{\Phi,\mathrm{gco}}=\tilde\Upsilon_\Phi+\frac{ϙ}{h}\tilde A_\Phi$ | The covariant wave number; the mode's label |
| $-\nu_m$ on the diagonal | The mass: diagonal in momentum, off-diagonal in the part label |
| $\nu_m^{2}-k^{2}$ | The determinant of the symbol; its zero is the shell |
| $\theta_{\mathrm{cph}}=\frac{2\pi ϙ\,\Gamma}{h}$ | The connection angle |
| $N(\tilde\Xi)=\langle\tilde\Xi\rangle_\natural$ | The quaternionic norm; scale and angle |
| $\tilde\Xi^{\natural}\tilde\Xi/N(\tilde\Xi)$ | The rotor read relative to the norm; invariant |
| $\lvert G(k_0+\Delta_\Phi)\rvert\cdot\lvert\Delta_\Phi\rvert$ | The envelope of the linear connection's mixing |

## Further Reading

- *The Coupled Dirac Equation in Biquaternionic Polar Variables*, for the coupled word, the type table of the four brackets, the kinetic momentum and the kinetic velocity.
- *The Fourier Transform and the Coupled Dirac Equation in Biquaternionic Form*, for the order of the momentum-space coupling and the constant-connection licence.
- *The Coupled Dirac Equation in Biquaternionic Form*, for the covariant derivative, the transformation law and the constant-potential solutions.
- *The Fourier Transform and the Dirac Equation in Biquaternionic Polar Variables*, for the free case: the transform of the word and the four constants of a mode.
- *The Dirac Equation in Biquaternionic Polar Variables*, for the word, its domain and the four brackets.
- *Derivatives, Fields and Transforms*, for the transform, its kernel and the symbol rule.
- *Biquaternion Continuous Harmonic Analysis*, for the convolution theorem and Plancherel's condition.
- *The Minimal Coupling in Biquaternionic Form*, for the localization of the central phase and the connection angle.
- *Norm and Pairing Conventions*, for the two forms and the centrality of the quaternionic norm.
