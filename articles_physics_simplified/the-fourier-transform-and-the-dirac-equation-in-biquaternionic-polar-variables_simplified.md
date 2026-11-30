# __The Fourier Transform and the Dirac Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-dirac-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In polar variables the field's word is a product of four factors — scale, central phase, boost and rotor — but the Fourier transform of a product is a convolution, so no momentum-space function is any one of those factors: the transform keeps only the support point $\tilde\Upsilon_\Phi$, its direction $\hat n$, and two signs, and it reduces the phase to a place.

**Symbols:** $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ the word, with $\varrho\ge0$ the scale, $-\pi/2<\theta_{\mathrm{pha}}\le\pi/2$ the angle, $\tilde U_{\Psi,\mathrm b}=\exp(i\frac{\theta_{\mathrm{rpd}}}{2}\vec u_{\mathrm b})$ the boost with rapidity $\theta_{\mathrm{rpd}}\ge0$, and $\tilde u_{\mathrm r}=\exp(\frac{\theta_{\mathrm{axr}}}{2}\vec u_{\mathrm r})$ the rotor with angle $\theta_{\mathrm{axr}}\in[0,2\pi]$; $\tilde\nabla_\Phi\mapsto2\pi i\tilde\Upsilon_\Phi$ and $(\tilde\nabla_\Phi)^{\natural}\mapsto2\pi i\tilde\Upsilon_\Phi^{\natural}$ with $\tilde\Upsilon_\Phi=2\pi i\nu_t^{\prime}e_t+2\pi\vec\nu_\Phi$ and $2\pi\nu_t^{\prime}=\omega/c$; $\theta_{\mathrm{pwp}}$ the plane-wave angle; $\hat n$ the unit direction of the wave vector; $\mathcal F$ the transform.

## The Load-Bearing Ideas

### 1. The phase gradient is the Fourier variable

The parent's phase-gradient proposition, quoted not re-proved: $\tilde\nabla_\Phi\theta_{\mathrm{pha}}=\tilde\Upsilon_\Phi$, $\vec p=\frac{h}{2\pi}\nabla\theta_{\mathrm{pha}}$, $E=-\frac{h}{2\pi}c\frac{\partial\theta_{\mathrm{pha}}}{\partial r_t^{\prime}}$ — the wave number of a mode is the gradient of the mode's own angle, and the parent proves it for any real angle using only that the angle is real and that the gradient is the algebra's derivative. The transform reads the same coefficient: for $\tilde\Xi_0\exp(-i\theta_{\mathrm{pwp}})$ with $\theta_{\mathrm{pwp}}=2\pi\vec\nu_\Phi\cdot\vec r-2\pi\nu_t^{\prime}r_t^{\prime}$, the transform over position is supported on the single wave number $\tilde\Upsilon_\Phi$, and the amplitude is the mode's own element. So the transform adds no data to the mode and removes none; the polar reading and the Fourier reading name the same coefficient.

On a lattice the check is exact: 64 samples of $\exp(2\pi imn/64)$ with $m=5$ and a unitary discrete transform gave support on index $5$ with modulus $8.000000000000=\sqrt{64}$, the largest of the other 63 coefficients being $1.4\times10^{-14}$. The identity is not restricted to linear phases, only the point support is: for a general field the gradient of the angle varies from event to event and the transform is a superposition over the values it takes, and the parent's proof does not use linearity, so the identification holds pointwise.

A phase is a translation: $\mathcal F[e^{i\theta}f](\omega)=\hat f(\omega-\vec\nabla_\Phi\theta)$, so multiplying by a phase moves the support by the phase gradient and changes nothing else. Checked with 64 samples and $m=7$: the two sides agreed to $1.1\times10^{-14}$, and the coefficient that had stood at index $0$ with modulus $0.087043$ stood at index $7$ with the same modulus.

### 2. The word is a product, the transform is a convolution

The scale, the central phase, the boost and the rotor are each element-valued, two of them invertible, and the field is their product and not their sum — the polar reading depends on that, since the four brackets of the parent's logarithmic derivative come from differentiating a product. The transform does not respect a product: $\mathcal F[fg]=\mathcal F[f]*\mathcal F[g]$, the convolution of the two transforms; on 64 samples with two generic complex fields the relative residual was $1.4\times10^{-15}$. So no momentum-space function is the scale, the angle, the boost or the rotor: a convolution is not a factorization, the transform of $\tilde\Xi$ is not the product of the transforms of its four factors, and the factors cannot be recovered from it one at a time.

The failure is symmetric in the four: it would be natural to expect the scale to survive as an envelope and the angle as a phase, because both are scalar-like in the position-space display, and neither does, because the transform is linear and the factorization is multiplicative.

### 3. What the transform leaves of the word

For one mode the momentum-space object is a point and a density: a free solution is a superposition of modes, each supported on its own $\tilde\Upsilon_\Phi$, each contributing an element $\tilde\Xi_0$ at that point, so the transform of a solution is a measure supported on the mass shell. The mode's own word has four factors and they are constants: the amplitude $\tilde\Xi_0$ decomposes like any other $N$-regular element, and its scale, angle, rapidity and rotor are numbers of the mode, none depending on the wave number.

What is momentum-dependent is the support and its direction: the point $\tilde\Upsilon_\Phi$ carries the frequency and the wave vector, and its direction $\hat n=2\pi\vec\nu_\Phi/\nu_t^{\prime}$ is the only other data the point carries — on the massless shell it is the data that divides the two ideals. So the four factors become one label, one direction and two signs: the label is the four-momentum, the direction its unit vector, and the signs are the sign of the frequency, which selects the branch, and the sign of $\hat n$, which selects the idempotent.

This is the article's finding about the polar variables, and it concerns where the reading lives: the word is a reading of the field at an event, the transform replaces the event by a point of the shell, and a point has no scale, no angle, no boost and no rotor of its own.

### 4. The cross-check with the polar path integral

The polar path-integral article states the same thing from the kernel's side: in momentum space the free Dirac kernel carries no action phase, and its angle is one of the two labels $0$ and $\pi/2$, selected by the side of the mass shell. The present article gives the reason: the action's phase is the word's angle $\theta_{\mathrm{pha}}$, a phase is a translation, so it moves the support and contributes nothing to it — a momentum-space kernel cannot carry the action's phase, because the transform of a phase is a place. The two statements are one statement, and the difference between them is the transform: the angle is the action in position space and a label in momentum space. Neither article's statement is weaker, and neither is a different physics.

### 5. Limits and the denial

The word's gradient identity is exact for any field, but the transform's algebraic reading needs constant coefficients, since a symbol depending on position turns the transform of the equation into a convolution; the mass is constant, so the free case is exact throughout. The Legendre momenta are not the Fourier variable: the canonical momenta conjugate to the word's parameters, $p_{\theta_{\mathrm{pha}}}=\frac{h}{2\pi}c\varrho^2\cosh\theta_{\mathrm{rpd}}=\frac{h}{2\pi}c\rho\gamma$ and $\vec p_{\mathrm{spin}}=-\frac{h}{2\pi}c\varrho^2\sinh\theta_{\mathrm{rpd}}$, are a different conjugacy and are not used here.

The denial, once more: the transform of a $\mathbb{B}_\Phi$-valued field is a $\mathbb{B}_\Phi$-valued field — the four factors parametrize one element at one event, and the transform's amplitude at one wave number is one element at one point of the shell, so at no step does a sector flip occur, and no field changes its type. The kernel's constant, the sign of its exponent and the placement of the kernel left or right are conventions on which no identity above depends. There is no new prediction and no new solution: the equation, the word and the physics are the parent's. One question is left and not answered: whether any function of the word corresponds to a selection rule in momentum space — a superselection of the support, a restriction of the amplitude to one ideal at a given point — is not known to the author, and nothing above assumes it.

## Five-Sentence Summary

1. The wave number of a mode is the gradient of its own angle, and the transform of a single mode is supported on exactly that wave number with the mode's element as amplitude.
2. Multiplying by a phase moves the support by the phase gradient and changes nothing else, so the action's phase becomes a place.
3. The word is a product of four factors and the transform of a product is a convolution, so no momentum-space function is the scale, the angle, the boost or the rotor.
4. What survives is one label (the four-momentum), one direction $\hat n$, and the two signs of frequency and direction, while the four factors become constants of the mode.
5. This explains the polar path integral's phase-free momentum-space kernel, whose angle is only the label $0$ or $\pi/2$ selected by the side of the shell.

## One-Sentence Version

Because the transform of a product is a convolution, the polar word's four factors leave no momentum-space function behind — only the support $\tilde\Upsilon_\Phi$, its direction, and two signs — so the phase becomes a place and the kernel's angle is only a label.

## What This Simplification Omits

- The open-questions section, the full statements of the parent's logarithmic-derivative brackets, the summary, the notation table and the further reading.

Kept: the claim; the symbol list with all four word parameters and their ranges; the quoted phase-gradient proposition in all three lines; the single-mode support and the no-added-data statement; the 64-sample lattice check with $8.000000000000$, $m=5$, $1.4\times10^{-14}$ and the pointwise extension; the translation identity with $m=7$, $1.1\times10^{-14}$ and $0.087043$; the four-factor product, its two invertibles and the polar dependence; the convolution theorem with the $1.4\times10^{-15}$ residual and the no-factorization conclusion; the symmetric failure with the envelope/phase expectation; the measure on the shell and the mode's constant parameters; the support and direction with $\hat n=2\pi\vec\nu_\Phi/\nu_t^{\prime}$; the label/direction/two-signs reduction; the location-of-the-reading finding; the kernel cross-check with the labels $0$ and $\pi/2$; the reason from phase-as-translation; the constant-coefficient limit; the Legendre momenta with both formulas; the sector denial; the convention independence; the no-new-prediction statement; and the open question.
