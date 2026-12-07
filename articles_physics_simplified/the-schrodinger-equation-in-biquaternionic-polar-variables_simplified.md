# __The Schrödinger Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-schrodinger-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** Substituting the polar word $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ into $i\frac{1}{2\pi}\partial_{t'}\tilde\Xi=\tilde H_\Psi\tilde\Xi$ turns the equation into four brackets equated to the conjugated Hamiltonian, and the propagator's own word has only two running parameters — so the field's scale and rapidity are constants of the motion, its phase runs at the mean of the two eigenvalues and every direction it carries runs at their gap.

**Symbols:** $\varrho>0$ the scale; $\theta_{\mathrm{pha}}$ the phase; $\theta_{\mathrm{rpd}}$ the rapidity; $\vec u_{\mathrm b}$ the boost axis; $\theta_{\mathrm{axr}}$ the rotor's angle; $\vec u_{\mathrm r}$ the rotor's axis; $\tilde U_{\Psi,\mathrm b}=\exp(i\frac{\theta_{\mathrm{rpd}}}{2}\vec u_{\mathrm b})$; $\tilde u_{\mathrm r}=\exp(\frac{\theta_{\mathrm{axr}}}{2}\vec u_{\mathrm r})$; $\tilde H_\Psi=h_te_t+i\vec h_\Psi$; $\vec u_\Psi=\vec h_\Psi/\lvert\vec h_\Psi\rvert$; $\tilde Q$ the propagator; $S$ the action variable; $Q$ the quantum potential; $\nu_m$ the mass frequency.

## The Load-Bearing Ideas

### 1. The equation in polar variables is four brackets, exactly

Differentiating the word once gives $\partial_{t'}\tilde\Xi=\tilde\Xi[\frac12\partial_{t'}\ln\varrho^{2}+i\partial_{t'}\theta_{\mathrm{pha}}+\tilde u_{\mathrm r}^{-1}(\tilde U_{\Psi,\mathrm b}^{-1}\partial_{t'}\tilde U_{\Psi,\mathrm b})\tilde u_{\mathrm r}+\tilde u_{\mathrm r}^{-1}\partial_{t'}\tilde u_{\mathrm r}]$, so the equation becomes $i\frac{1}{2\pi}$ times that bracket equals $\tilde\Xi^{-1}\tilde H_\Psi\tilde\Xi$. The four brackets are a real scale term, a central imaginary phase term, a Hermitian boost connection and a real-vector rotor connection, and the right-hand side is the Hamiltonian conjugated by the field: the identity is exact and no term is dropped. On a central field the third and fourth brackets vanish and the first two remain; on a general field all four are present.

### 2. The propagator's word: two parameters frozen, six moving

Since the scalar and vector parts commute, $\tilde Q(t')=\exp(-i2\pi \tilde H_\Psi t')=\exp(-i2\pi h_tt')(\cos\theta\,e_t+\sin\theta\,\vec u_\Psi)$ with $\theta=2\pi \lvert\vec h_\Psi\rvert t'$; the constant is $\frac{1}{2\pi}$ alone because the variable is the time $t'$ and not the material length $ct'$. Its word is:

| Parameter | Value in the propagator's word |
| --- | --- |
| scale $\varrho_Q$ | $1$ |
| rapidity $\theta_{\mathrm{rpd},Q}$ | $0$ |
| boost $\tilde U_{\Psi,\mathrm b,Q}$ | $e_t$ |
| phase $\theta_{\mathrm{pha},Q}$ | $-2\pi h_tt'$ |
| rotor angle $\theta_{\mathrm{axr},Q}$ | $4\pi\lvert\vec h_\Psi\rvert t'$ |

The factor of two is the word's and not the parent's: the parent's quaternion is a rotation through $2\theta$ about $\vec u_\Psi$, so its rotor angle is twice $\theta$, and the half-angle runs at half the gap. Left multiplication gives $\tilde Q\tilde\Xi=\varrho\,e^{i(\theta_{\mathrm{pha}}+\theta_{\mathrm{pha},Q})}(\tilde u_Q\tilde U_{\Psi,\mathrm b}\tilde u_Q^{\natural})(\tilde u_Q\tilde u_{\mathrm r})$, and the rotor does not pass through the boost, since a real rotor and a Hermitian boost commute only when their axes are parallel or one vanishes. Hence $\varrho$ is constant and $\theta_{\mathrm{rpd}}$ is constant — conjugation preserves the $e_t$ coefficient — but the boost's axis is not: $\frac{d\vec u_{\mathrm b}}{dt'}=4\pi\vec h_\Psi\times\vec u_{\mathrm b}$, and the rotor is carried by left multiplication, $\tilde u_{\mathrm r}(t')=\tilde u_Q(t')\tilde u_{\mathrm r}(0)$. Two of the eight parameters are frozen and six move: the scale and rapidity stay, the phase, both angles and both axes move.

### 3. The two rates are the mean and the gap, and there are no others

The symbol's eigenvalues are $h_t-\lvert\vec h_\Psi\rvert$ and $h_t+\lvert\vec h_\Psi\rvert$, each twice; the phase advances at minus the mean, $\frac{d\theta_{\mathrm{pha}}}{dt'}=-2\pi h_t$. Every carried direction obeys $\frac{d\vec u_s}{dt'}=4\pi\vec h_\Psi\times\vec u_s$: angular velocity $2\lvert\vec h_\Psi\rvert2\pi $, the gap and not half of it, because a direction turns at twice the half-angle; in the word's own parameter the half-angle runs at half the gap. So the Hamiltonian supplies two numbers, mean and gap, and the word has exactly two frequencies to spend them on. At $\theta=\pi$, that is $\lvert\vec h_\Psi\rvert t'=\frac{1}{2}$, the rotor is $-e_t$ and $\tilde\Xi(t')=-\exp(-i2\pi h_tt')\tilde\Xi(0)$: the field returns to minus itself up to the central phase, the sign from the rotor and the phase from the centre. Not said: the flow need not be periodic — only when $h_t/\lvert\vec h_\Psi\rvert$ is rational — and the propagator's word does not fix the field's own rotor.

### 4. The central field: the exact Madelung pair

For $\tilde\Xi=\Xi_te_t$ the word degenerates, $\varrho=\lvert\Xi_t\rvert$, $\tilde U_{\Psi,\mathrm b}=e_t$, $\tilde u_{\mathrm r}=\varepsilon e_t$ with $\varepsilon=\pm1$, where $\varrho e^{i\theta_{\mathrm{pha}}}$ is the principal square root of $N=\Xi_t^{2}$ and $\varepsilon$ its branch, so the half-turn branch is carried by the sign and not by a free angle. The class is not invariant under a general Hamiltonian: if $\vec h_\Psi\ne0$ then $\tilde H_\Psi\tilde\Xi$ has a vector part and a central field leaves the centre at once; invariance holds exactly when the Hamiltonian is central. The word's two real functions satisfy an exact pair, $\frac{\partial S}{\partial t'}+\frac{\lvert\vec\nabla_\Phi S\rvert^{2}}{2m}+V+Q=0$ and $\frac{\partial\varrho^{2}}{\partial t'}+\vec\nabla_\Phi\cdot(\varrho^{2}\frac{\vec\nabla_\Phi S}{m})=0$, with $Q=-\frac{1}{8\pi^{2}\nu_m}\frac{\Delta_\Phi\varrho}{\varrho}$ — a Hamilton–Jacobi equation with one extra term and a continuity equation, neither an approximation, and the second derivative in $Q$ is spatial because the temporal one never enters. The current is $\vec j=\varrho^{2}\frac{\vec\nabla_\Phi S}{m}=\rho_{\mathrm{num}}\vec v$ with $\rho_{\mathrm{num}}=\varrho^{2}$; the flow is irrotational, $\vec\nabla_\Phi\times\vec v=0$, and the circulation vanishes around any loop not enclosing a node. There is no mass shell: a first-order equation has no second time derivative to constrain, so the dispersion relation defines the frequency instead of restricting the field, and the exact pair replaces the shell.

### 5. What the polar word adds and does not add

It adds coordinates, not predictions: the flow becomes a statement about two numbers and their two rates. It settles the domain: the word exists exactly on the invertibles, which are generic, and the flow preserves them; the excluded set is the cone, a real set of measure zero, and not the nodal set. The frozen parameters are the statement of unitarity: of the propagator's four factors the scale and the boost are frozen, and the two that remain are the two a unitary element can carry when the Hamiltonian is fixed.

## Five-Sentence Summary

1. One differentiation puts the polar word into the equation as four brackets equated to the conjugated Hamiltonian, exactly and with nothing dropped.
2. The propagator's word freezes the scale at $1$ and the rapidity at $0$, leaving the phase and the rotor's angle to run.
3. The field's scale and rapidity are therefore constants of the motion, its boost's axis precesses, and its rotor is carried by left multiplication.
4. The phase runs at the mean $-2\pi h_t$ and every carried direction at the gap $4\pi\lvert\vec h_\Psi\rvert$.
5. On a central field the same word gives the exact Madelung pair with quantum potential $Q=-\frac{1}{8\pi^{2}\nu_m}\frac{\Delta_\Phi\varrho}{\varrho}$ and no mass shell.

## One-Sentence Version

In polar variables the Schrödinger equation is four brackets, two of which the propagator freezes, and the two that run are the mean phase rate and the gap angular velocity.

## What This Simplification Omits

- The introduction's room-by-room roadmap; the detailed differentiation of each factor; the domain discussion; the current's probability reading; the discussion of why the word is not a carrier; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the four brackets; the propagator's word with its table; the constants of motion and the precessing axis; the two rates and the half turn; the central-field pair, current and irrotationality; and the added/settled ledger.
