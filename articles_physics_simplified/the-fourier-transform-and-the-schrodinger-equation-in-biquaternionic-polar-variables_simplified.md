# __The Fourier Transform and the Schrödinger Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-schrodinger-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The transform's kernel $e^{-i\theta_{\mathrm{pwp}}}$ with $\theta_{\mathrm{pwp}}=\omega t'-2\pi\vec\nu_\Phi\cdot\vec r$ is a central unit times a sign, so the transform moves exactly one of the word's eight parameters — the phase — while the symbol's word exists exactly off the cone, its norm being the elementary determinant $\langle\sigma\rangle_\natural=(hf_{\mathrm{frq}}-h_t)^{2}-\lvert\vec h_\Psi\rvert^{2}$.

**Symbols:** $\varrho>0$ the scale; $\theta_{\mathrm{pha}}$ the phase; $\theta_{\mathrm{rpd}}$ the rapidity; $\tilde U_{\Psi,\mathrm b}$, $\tilde u_{\mathrm r}$ the boost and rotor; $n=\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ the density; $\rho_{\mathrm{num}}=2\varrho^{2}\cosh\theta_{\mathrm{rpd}}$; $\sigma(\omega)=hf_{\mathrm{frq}}e_t-\tilde H_\Psi$ the symbol; $\tilde H_\Psi=h_te_t+i\vec h_\Psi$; $\langle\sigma\rangle_\natural$ the quaternionic norm; $\theta_{\mathrm{pwp}}$ the plane-wave phase; $p_\theta$ the phase's conjugate momentum.

## The Load-Bearing Ideas

### 1. The kernel and the symbol both have words, and the cone is the spectrum

A central element of unit modulus has the word $\varrho=1$, $\theta_{\mathrm{pha}}=\theta_{\mathrm{pwp}}$, $\tilde U_{\Psi,\mathrm b}=e_t$, $\tilde u_{\mathrm r}=\pm e_t$: the kernel is a phase and a sign and nothing else. The symbol is an element at each real $\omega$, so it also has a word whenever it is off the cone; writing $\sigma=c_te_t+\sum_\imath c_\imath\vec e_\imath$ with $c_t=hf_{\mathrm{frq}}-h_t$ and $c_\imath=-ih_\imath$ gives $\langle\sigma(\omega)\rangle_\natural=(hf_{\mathrm{frq}}-h_t)^{2}-\lvert\vec h_\Psi\rvert^{2}$ and $\det\sigma=\langle\sigma\rangle_\natural^{2}$, verified over one hundred draws to $2.1\times10^{-14}$. Because the word exists exactly off the cone, the frequencies at which the symbol has no word are exactly the spectrum. The zeros are not a nodal set: the array is nonzero with rank dropped to two, and only the norm vanishes. With $h_t=0.4$ and $\lvert\vec h_\Psi\rvert=0.616$ the norm is $-0.2200$ at $\omega=0$, $0.2600$ at $\omega=1.2$ and $2.1800$ at $\omega=-1.2$; the negative value makes the phase $\pi/2$ and the scale the fourth root of the modulus.

### 2. The four brackets are the four types, and the symbol occupies two

| Type | Form | Real dimension | Name in the chart |
| --- | --- | --- | --- |
| real central | $ae_t$, $a\in\mathbb R$ | $1$ | the scale rate |
| imaginary central | $ibe_t$, $b\in\mathbb R$ | $1$ | the phase rate |
| Hermitian traceless | $i\vec g$, $\vec g\in\mathbb R^{3}$ | $3$ | the boost connection |
| anti-Hermitian scalar-free | $\vec v$, $\vec v\in\mathbb R^{3}$ | $3$ | the rotor connection |

The four add to eight, the algebra's real dimension, and the decomposition is direct because the two conjugations distinguish the types; the polar parent's logarithmic derivative is one element read in those four types, not four equations. The symbol occupies two of them: its imaginary central part and its anti-Hermitian scalar-free part vanish, leaving the real central part $(hf_{\mathrm{frq}}-h_t)$, the mean, and the Hermitian traceless part $\lvert\vec h_\Psi\rvert$, the gap — the parent's two rates. The empty types are filled by a varying word: a field whose phase rate varies or whose rotor turns has all four types, and its transform is not supported at one frequency.

### 3. The transform moves one parameter of eight

The kernel's word has $\theta_{\mathrm{pha}}$ and nothing else, so the scale, the rapidity, the boost's axis and the rotor's angle and axis are carried by the amplitudes and not touched. The density $n=\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ is built from the amplitudes, so a transform that shifts only the phase leaves it unchanged — Parseval is the discrete form of that statement. A constant phase multiplies every coefficient by $e^{i\alpha}$ and leaves $\lvert c_j\rvert$ unchanged to $1.1\times10^{-16}$; that is why the phase is the redundant direction in the coupled chart, and here the fact appears before any connection is introduced. What the transform does move is the frequency, and the frequency is the time derivative of the phase for a single mode: the transform's variable and the chart's phase rate are one object read once as a label and once as a rate.

### 4. The angle is a character; the rotor, scale and density are not

For a constant Hamiltonian $\theta_{\mathrm{pha}}(t'_1+t'_2)=\theta_{\mathrm{pha}}(t'_1)+\theta_{\mathrm{pha}}(t'_2)$ with $\theta_{\mathrm{pha}}(t')=-\frac{2\pi h_t}{h}t'$: a homomorphism from times to the circle, exact, which is what a Fourier kernel's exponent is. The rotor obeys $\tilde u_Q(t'_1+t'_2)=\tilde u_Q(t'_1)\tilde u_Q(t'_2)$ but its angles do not add when the axes differ: composing a turn of $0.6$ about $\vec e_x$ with one of $0.9$ about $\vec e_y$ gives $1.070152$, not $1.5$ — while two turns about one axis give $1.500000000$ exactly. The scale multiplies rather than adds and the density of a superposition is not the sum of densities; so of the four factors only the phase composes additively, and the phase is the transform's variable. The pair is conjugate: the parent's kinetic Lagrangian $K=-\frac{h}{2\pi}\varrho^{2}\cosh\theta_{\mathrm{rpd}}\partial_{t'}\theta_{\mathrm{pha}}+\frac{h}{4\pi}\varrho^{2}\sinh\theta_{\mathrm{rpd}}(\vec\Omega\cdot\vec u_{\mathrm b})$ gives $p_\theta=\frac{\partial K}{\partial(\partial_{t'}\theta_{\mathrm{pha}})}=-\frac{h}{2\pi}n$, so the density is the conjugate momentum of the phase, with the sign fixed by the kinetic term's sign. The dual variable is flat: $n=\varrho^{2}$ gives $\mathrm{d}n=2\varrho\,\mathrm{d}\varrho$, a Jacobian polynomial in the chart's own variable vanishing only at the cone, so no weight beyond the flat one is needed — a norm is a square, and a square is a polynomial change of variable.

### 5. What the polar reading adds

A type statement: the symbol's two occupied types are the two rates and the two empty types are the two things a constant word cannot vary, so the chart says which of the eight parameters the frequency can address. A domain statement: the spectrum is the cone, and the symbol's word fails exactly where the symbol is singular, one failure and not two. A composition statement: the phase composes because it is a character; the rotor, the scale and the density do not. Nothing else: no new prediction, no new solution, and no closure of the operator setting — the chart is a lens, and the lens is exact. Where the Hamiltonian varies the symbol is a convolution and has no word to read; the cone is not a physical boundary, and the article claims only that the two failures coincide.

## Five-Sentence Summary

1. The kernel is a phase and a sign, and the symbol is an element with a word off the cone.
2. The symbol's norm is the elementary determinant, and the cone of the norm is the spectrum.
3. The four brackets are the algebra's four types, of which the symbol occupies the mean and the gap.
4. The transform moves only the phase, which is the one factor that composes additively, with the density its conjugate momentum.
5. The reading is a lens: it names the types, the domain and the composition, and adds no prediction.

## One-Sentence Version

In polar variables the Fourier transform touches only the phase, and the symbol's zero divisor cone is its spectrum.

## What This Simplification Omits

- The conventions list; the derivation of the kernel's word; the pole set and its residues beyond the norms; the checks on the degenerate scalar case; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the norm identity and its verification with the three numerical values; the type table; the one-parameter count with the $1.1\times10^{-16}$ check; the character and conjugate pair with the $0.6+0.9$ example; and the added/not-added ledger.
