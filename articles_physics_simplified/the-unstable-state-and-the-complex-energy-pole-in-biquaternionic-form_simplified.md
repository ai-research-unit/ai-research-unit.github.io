# __The Unstable State and the Complex Energy Pole in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-unstable-state-and-the-complex-energy-pole-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** A state decays when the Hamiltonian couples it to a continuum, and the coupling displaces the resolvent's pole off the real axis to $z_\star=E_0+\mathcal{E}_{\mathrm{shift}}-\frac{i}{2}\Gamma$; that pole is a single complex number of the centre $\mathbb{B}_C$ — the width and the level shift are its imaginary and real parts — and it lies on the second sheet, whatever non-central coupling is present.

**Symbols:** $\tilde Q_{\Psi,\mathrm{id}}$ the initial-state idempotent; $\tilde Q$ the evolution operator; $A(r'_t)$ the survival amplitude; $P=\lvert A\rvert^{2}$ the survival probability; $G(z)=(z-\tilde H_{\Psi,\mathrm{ham}})^{-1}$ the Green's function with central complex $z$; $\Sigma(z)$ the self-energy; $E_0$ the unperturbed level; $\mathcal{E}_{\mathrm{shift}}$ the level shift; $\Gamma$ the width; $\rho(E)$ the density of states; $V_0(E)$ the coupling to the continuum; $\tau$ the lifetime; $\nu_m$ the mass wave number.

## The Load-Bearing Ideas

### 1. The survival probability and the exact quadratic start

With $\tilde Q_{\Psi,\mathrm{id}}$ of rank one, $\tilde Q_{\Psi,\mathrm{id}}\tilde Q\tilde Q_{\Psi,\mathrm{id}}=A(r'_t)\tilde Q_{\Psi,\mathrm{id}}$ where $A=2\mathrm{Sc}(\tilde Q_{\Psi,\mathrm{id}}\exp(-i\theta_{\mathrm{evo}}))$, so $P(r'_t)=\lvert A(r'_t)\rvert^{2}$ with $0\le P\le1$ and $P(0)=1$: the survival amplitude is the scalar reduction of the evolution operator, and the unstable state is the case in which it is not a pure phase. Expanding the exponential gives the exact short-time law $P(r'_t)=1-\frac{(2\pi)^{2}(\delta\tilde H_{\Psi,\mathrm{ham}})^{2}}{h^{2}}r'^{2}_t+O(r'^{4}_t)$, where $(\delta\tilde H_{\Psi,\mathrm{ham}})^{2}=2\mathrm{Sc}(\tilde Q_{\Psi,\mathrm{id}}\tilde H_{\Psi,\mathrm{ham}}^{2})-(2\mathrm{Sc}(\tilde Q_{\Psi,\mathrm{id}}\tilde H_{\Psi,\mathrm{ham}}^{*}))^{2}\ge0$. The odd powers are absent: at order $r'_t$ the linear terms of $A$ and its conjugate combine into the quadratic term of the modulus, and the cubic term of $A$ is purely imaginary and does not reach the modulus at order $r'^{3}_t$. So decay begins quadratically for every state with $(\delta\tilde H_{\Psi,\mathrm{ham}})^{2}>0$; the exponential $\exp(-2\pi \Gamma r'_t)$ can hold only for times long against the inverse spectral width and short against the onset of the tail; and the two statements do not conflict, because the measured exponential is a fit over an intermediate window.

### 2. The self-energy and the Golden Rule width

Splitting $\tilde H_{\Psi,\mathrm{ham}}=\tilde H_{\Psi,\mathrm{ham},0}+\tilde V_\Phi$ and projecting on the state of interest gives $G_{00}(z)=\frac{1}{z-E_0-\Sigma(z)}$ with $\Sigma(z)=2\mathrm{Sc}(\tilde Q_{\Psi,\mathrm{id}}\tilde V_\Phi\tilde Q_{\Psi,\mathrm{id}})+2\mathrm{Sc}(\tilde Q_{\Psi,\mathrm{id}}\tilde V_\Phi\tilde Q_{\Psi,\mathrm{id}}'\frac{1}{z-\tilde Q_{\Psi,\mathrm{id}}'\tilde H_{\Psi,\mathrm{ham}}\tilde Q_{\Psi,\mathrm{id}}'}\tilde Q_{\Psi,\mathrm{id}}'\tilde V_\Phi\tilde Q_{\Psi,\mathrm{id}})$, a scalar function of the central variable $z$ that collects the coupling's whole effect. To second order $\Sigma(z)=\langle0\lvert\tilde V_\Phi\rvert0\rangle+\sum_{n\ne0}\frac{\lvert\langle0\lvert\tilde V_\Phi\rvert n\rangle\rvert^{2}}{z-E_n}+O(\tilde V_\Phi^{3})$. Writing the boundary value from above as $\Sigma(E+i0^{+})=\mathcal{E}_{\mathrm{shift}}(E)-\frac{i}{2}\Gamma(E)$, the real part is the level shift, present even without a continuum, and the imaginary part comes from on-shell states only: $\Gamma(E)=2\pi\sum_n\lvert\langle0\lvert\tilde V_\Phi\rvert n\rangle\rvert^{2}\delta(E-E_n)=2\pi\lvert V_0(E)\rvert^{2}\rho(E)$, the Golden Rule width. It is non-negative, so the pole moves into the lower half plane and never into the upper one.

### 3. The pole is central, second-sheet, and not an exceptional point

The pole is the zero $z_\star=E_0+\mathcal{E}_{\mathrm{shift}}(E_0)-\frac{i}{2}\Gamma(E_0)+O(\Gamma^{2})$ to leading order in the width, and it does not lie on the first sheet, whose analytic structure is the real axis with a cut: it lies on the second sheet, reached by continuing through the cut. Because $\tilde H_{\Psi,\mathrm{ham}}$ is Hermitian, $G(\bar z)=G(z)^{\dagger}$ and $G_{00}(\bar z)=\overline{G_{00}(z)}$, so on the first sheet a complex zero would need a conjugate partner; none exists, and the partner of $z_\star$ sits on the mirror sheet. Both the pole and the equation $z-E_0-\Sigma(z)=0$ involve only complex numbers of the centre: the pole, the level shift, the width and the lifetime are central, and that is a consequence of taking the trace over the module, since the trace of a module operator is central — not a coincidence of the models. The pole is not an exceptional point: a resonance pole is a complex zero of a scalar denominator, not the coalescence of two eigenvalues of one element.

### 4. The complex angle: five readings of one element

The pole term is $\tilde U_\star=\exp(-2\pi iz_\star r'_t)=\exp(-\pi\Gamma r'_t)\exp(-2\pi iE_Rr'_t)e_t$ with $E_R=E_0+\mathcal{E}_{\mathrm{shift}}$, and one element carries five descriptions:

| reading | form | value | what it carries |
| --- | --- | --- | --- |
| word | $\varrho e^{i\theta_{\mathrm{pha}}}$ | $\varrho=e^{-\pi\Gamma r'_t}$, $\theta_{\mathrm{pha}}=-2\pi E_Rr'_t$ | the scale is the survival amplitude, the phase the oscillation |
| central exponent | $e^{\Theta}$ | $\Theta=-2\pi iz_\star r'_t$ | the complex angle |
| Cartan | $\tilde A_\Phi\tilde Q$ | $\tilde A_\Phi=e^{-\pi\Gamma r'_t}e_t$, $\tilde Q=e^{-i\theta_{\mathrm{evo}}}e_t$ | the amplitude and the phase |
| generator | $-iz_\star$ | $-\frac{\Gamma}{2}e_t-iE_Re_t$ | Hermitian damping plus anti-Hermitian energy |
| mass-unit angle | $\theta_\star=z_\star/m=-i\theta_{\mathrm{rap}}$, $\theta_{\mathrm{rap}}$ the complex rapidity | $\epsilon_\star-i\gamma_\star$, $\epsilon_\star=E_R/m$, $\gamma_\star=\Gamma/(2m)$ | the half-width is $\gamma_\star$ |

The element is central, so the Hamilton pairing does not apply: its vector part is zero while the pairing's domain is $B\ne0$, and the Hamilton chart value is a complex number of the centre, $\mathrm{H}_{\mathrm{hvs}}=-2\pi iz_\star r'_t$, not a pair. Its imaginary part is the phase; its real part is not an angle but the decay exponent, the logarithm of the scale. The Cartan reading is the cleanest: the positive factor is the survival amplitude in the pole approximation, and the survival probability is its Hermitian norm $\langle\tilde U_\star\rangle_{*}=e^{-2\pi \Gamma r'_t}$. The generator splits as $-\frac{\Gamma}{2}e_t\in\mathbb{B}_\Psi$ and $-iE_Re_t\in\mathbb{B}_\Phi$: damping is Hermitian, energy anti-Hermitian; a stable state has $\Gamma=0$ and a $*$-unitary evolution, and a resonance adds an absorptive Hermitian part. The sign of $\mathrm{Im}\,z_\star$ is the sheet: the retarded pole has $-\Gamma/2<0$ and decays, the advanced mirror $+\Gamma/2>0$ and grows. Check: for $E_R=2$, $\Gamma=0.5$, $r'_t=1$ in units of $\frac{1}{2\pi}$, the amplitude is $e^{-0.25}=0.778800783\ldots$, the probability $e^{-0.5}=0.606530660\ldots$, and $\Theta=-0.25-2i$.

### 5. Eliminating a coupling, the soluble model, and the limits

A Hamiltonian coupling the module's two slots in block form gives $G_{\mathrm{c}}(z)=(z-H_{\mathrm{c}}-\Sigma_{\mathrm{nc}}(z))^{-1}$ with $\Sigma_{\mathrm{nc}}(z)=V\frac{1}{z-H_{\mathrm{nc}}}V^{*}$: the coupling disappears from the first slot and reappears as an energy-dependent addition, a real shift for a discrete eliminated slot and an absorptive complex potential for a continuum — the optical potential. The soluble model is one discrete state coupled to a continuum with no continuum–continuum coupling, so the pole equation $z-E_0-v-\int\mathrm{d}E\frac{\lvert V(E)\rvert^{2}\rho(E)}{z-E}=0$ is one scalar equation; with a band $\int_{-B}^{B}\frac{\rho\,\mathrm{d}E}{z-E}=\rho\ln\frac{z+B}{z-B}$, and the whole analytic structure is that logarithm: a cut on the band, no complex zero on the first sheet, one complex zero on the second at $E_0+v-\frac{i}{2}\Gamma$ for small coupling. The decay law is $P(r'_t)\simeq e^{-2\pi \Gamma r'_t}$ with lifetime $\tau=\frac{1}{2\pi\Gamma}$, an approximation with a definite window: at very short times the exact law is $1-O(r'^{2}_t)$ and the pole sum cannot be correct at the origin, and at very long times the survival probability falls as a power law set by the density of states at the band edge. The checks: from the moments $\langle\tilde H_{\Psi,\mathrm{ham}}^{n}\rangle=-0.021836735$, $0.622340816$, $0.446589449$, $0.727840803$ come the variance $(\delta\tilde H_{\Psi,\mathrm{ham}})^{2}=0.621863973344$ and the fourth-order coefficient $0.160731108310$; the ratios of $P-[1-(\delta\tilde H_{\Psi,\mathrm{ham}})^{2}r'^{2}_t]$ to $r'^{4}_t$ are $0.160690$, $0.160724$, $0.160729$ at $r'_t=0.05$, $0.02$, $0.01$; $P$ never exceeds one on $[0,20]$; $G(\bar z)=G(z)^{\dagger}$ holds to $3\times10^{-15}$; the block identity to $2\times10^{-16}$ on a $2+3$ splitting; and the discontinuity $\Sigma(E_0+i0^{+})-\Sigma(E_0-i0^{+})=-i\Gamma$ to nine digits, with no first-sheet complex zero in four thousand random points. No scale is added — the algebra fixes no value of $\Gamma$ — and no prediction and no specific particle's lifetime.

## Five-Sentence Summary

1. The survival probability is the squared modulus of the scalar reduction of the evolution operator, and it starts quadratically.
2. The coupling's whole effect is a scalar self-energy whose imaginary boundary value is the Golden Rule width.
3. The pole is one complex number of the centre, on the second sheet, with its conjugate on the mirror sheet.
4. The pole term is one central element readable as scale and phase, damping and energy, width and level shift.
5. The exponential decay law is an intermediate-window approximation with lifetime $\frac{1}{2\pi\Gamma}$, and the algebra adds no scale.

## One-Sentence Version

An unstable state's pole is a single central complex number on the second sheet, whose imaginary part is the half-width and whose real part is the shifted energy.

## What This Simplification Omits

- The resolvent conventions and the four branch prescriptions; the derivation of the block identity; the transcribed/recomputed/own ledger in full; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the quadratic short-time law; the self-energy and Golden Rule width; the centrality, second-sheet placement and non-exceptional-point statement; the five-reading table with the numerical check; the block elimination and the band logarithm; the decay law with its window and all the listed tolerances.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the decaying mode, and the projection read is the width.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
