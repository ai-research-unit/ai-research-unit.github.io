# __The Path Integral in Biquaternionic Form (simplified)__

----> <a href="the-path-integral-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The $i$ in the path integral's phase $e^{i\theta_{\mathrm{act}}}$ must be the algebra's central scalar imaginary, not a quaternion unit: only then is the phase factor a central $*$-unitary element of $\mathbb{B}_C$, so that the amplitude is a complex scalar times the identity, the phase multiplies both spinor components equally, and the global phase cancels in the state — while a non-central root of $-1$ would make the generator non-anti-Hermitian and the flow norm-violating, and would act as a relative (spin) phase rather than a global one.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ the biquaternion algebra; $\mathbb{B}_C=\operatorname{span}_{\mathbb{R}}\{e_t,ie_t\}$ its centre, $\mathbb{B}_H$ the real quaternions, $\mathbb{B}_\Phi$ the anti-Hermitian material sector (imaginary scalar part, real vector part), $\mathbb{B}_\Psi$ the Hermitian sector; $e_t$ the unit, $i$ the central scalar imaginary, $\vec e_x,\vec e_y,\vec e_z$ the quaternion units; $G_{\mathrm{prop}}$ the propagator, $S$ the action, $\theta_{\mathrm{act}}=2\pi S/h$ the phase angle, $h$ the action quantum, $c$ the speed of light; $m$ the mass, $V$ the potential, $\nu_m=mc/h$ the mass wave number, $\varepsilon$ the step length, $T$ the total length, $r_t^{\prime}$ the material time coordinate, $x$ the position; $\tilde P_\Phi$ the four-momentum with $\tilde\Upsilon_\Phi=\tilde P_\Phi/h$; $\tilde\Pi_{\mathrm{id}}$ an idempotent; $\tilde{Ϛ}_\Psi$ the state; $S_E$ the Euclidean action in real time $\tau$; $J$ a non-central root of $-1$; $\mathcal D x$ the path measure; $\delta^2S$ the Hessian of the action.

## The Load-Bearing Ideas

### 1. The exponent lies in the material sector, along the $ir_t^{\prime}$ direction

The action is a real scalar, so the exponent is $\frac{2\pi iS}{h}=(\frac{2\pi S}{h})ie_t$, a purely imaginary scalar with zero vector part, hence an element of $\mathbb{B}_C\cap\mathbb{B}_\Phi$. It is one product and not three symbols: $\frac{S}{h}=\int\operatorname{Sc}(\tilde\Upsilon_\Phi\,d\tilde R_\Phi^{\natural})$ with $\tilde\Upsilon_\Phi=\tilde P_\Phi/h$, because $h\operatorname{Sc}(\tilde\Upsilon_\Phi d\tilde R_\Phi^{\natural})=-E\,dr_t^{\prime}/c+\vec p\cdot d\vec r=\vec p\cdot d\vec r-E\,dt$, the Lagrangian reading. It lies along the imaginary-time direction the framework writes as $ir_t^{\prime}$ — the same direction as the propagator's deformation $-i\epsilon e_t$ — and its generator $ie_t$ is the central element that exchanges the sectors, $i\mathbb{B}_\Psi=\mathbb{B}_\Phi$.

### 2. The phase factor is central and $*$-unitary, but not a unit-norm rotor

Because the exponent is a complex scalar, $\exp(i\theta_{\mathrm{act}})=\cos(\frac{2\pi S}{h})e_t+\sin(\frac{2\pi S}{h})ie_t\in\mathbb{B}_C$, with Hermitian conjugate the inverse, so it is $*$-unitary: $\exp(i\theta_{\mathrm{act}})(\exp(i\theta_{\mathrm{act}}))^\dagger=e_t$. It is not unit-norm in the Lorentz sense: the rotors are the $\tilde U_{\mathrm{lor}}$ with $\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural}=e_t$, and for a central element $\exp(i\theta_{\mathrm{act}})(\exp(i\theta_{\mathrm{act}}))^{\natural}=\exp(2i\theta_{\mathrm{act}})\neq e_t$ unless $\frac{2\pi S}{h}\in\pi\mathbb Z$. So the phase is a $*$-unitary element and not a Lorentz rotor, and the two meanings of "unit" must be kept apart.

### 3. Three consequences of centrality

First, the amplitude is a complex scalar: the integral of central elements is central, so $G_{\mathrm{prop}}(x_f,r_{t,f}^{\prime};x_i,r_{t,i}^{\prime})=\mathcal K e_t$ with $\mathcal K\in\mathbb{C}$ — a complex number times the identity, not a general biquaternion. Second, the phase multiplies every spinor component equally in the state module $\mathbb{B}\tilde\Pi_{\mathrm{id}}\cong\mathbb{C}^2$. Third, the overall phase cancels in the state: with $\tilde\Xi\mapsto\exp(i\theta_{\mathrm{act}})\tilde\Xi$ one gets $\tilde{Ϛ}_\Psi\mapsto\frac{\exp(i\theta_{\mathrm{act}})\tilde\Xi\tilde\Xi^\dagger\exp(-i\theta_{\mathrm{act}})}{2\operatorname{Sc}(\tilde\Xi^\dagger\tilde\Xi)}=\tilde{Ϛ}_\Psi$. The chain of these facts — exponent in the material sector, phase central, amplitude scalar, state unchanged — is a structural interpretation of the algebra, not a derivation: the algebra does not say the action must be a real scalar, it says that if it is, its phase is central and its consequences follow.

### 4. Why not a quaternion unit

| question | central $i$ | a non-central root $J$ |
| --- | --- | --- |
| the generator | $i\tilde H_\Psi$ is anti-Hermitian, so the flow preserves the norm | $J\tilde H_\Psi$ need not be: with $J=\vec e_z$, $\vec e_z(i\vec e_x)=i\vec e_y$ is Hermitian |
| the flow | $*$-unitary | not $*$-unitary: at $r_t^{\prime}=\frac{\pi h}{4\pi}$ the exponent is $-\frac{i\pi}{2}$, giving $\tilde U_{\mathrm{lor}}{}^{*}\tilde U_{\mathrm{lor}}=\exp(-i\pi\vec e_y)=\cosh(\pi)e_t-i\sinh(\pi)\vec e_y\neq e_t$, so the norm is not preserved |
| the phase seen by the two components | one global scalar | a relative phase: $\exp(\vec e_z\theta_{\mathrm{rat}})\mapsto\operatorname{diag}(\exp(-i\theta_{\mathrm{rat}}),\exp(+i\theta_{\mathrm{rat}}))$, opposite phases — that is a spin rotation, not a path's global phase |
| the source of the choice | supplied by the algebra: $\mathbb{C}\subset\mathbb{B}$ by construction, and the roots of $-1$ in the centre are exactly $\pm i$ | extra input |

An honest qualification: a fixed non-central root does not destroy interference — two paths still combine to $2\cos(\frac{\delta S}{2\frac{h}{2\pi}})$ — but the phase it produces is not the global phase a path contributes.

### 5. The rest of the construction: composition, interference, Wick rotation, semiclassical kernel

The kernel is the continuum limit of a product of short-time kernels, $G_{\mathrm{prop}}=\lim_{N\to\infty}\int\prod_{n=1}^{N-1}dx_{\mathrm{site},n}\prod_{n=0}^{N-1}G_{\mathrm{prop},\varepsilon}$, with $G_{\mathrm{prop},\varepsilon}=(\frac{2\pi\nu_m}{2\pi i\varepsilon})^{1/2}\exp[i2\pi\nu_m(\frac{(x_f-x)^2}{2\varepsilon}-\frac{\varepsilon V(x)}{mc^2})]+O(\varepsilon^2)$, where $\nu_m=\frac{mc}{h}$ and the step and total lengths $\varepsilon$, $T$ along $r_t^{\prime}$ correspond to durations $\varepsilon/c$, $T/c$. It composes over an intermediate time and it interferes: two path classes give $2\cos(\frac{\delta S}{2\frac{h}{2\pi}})\exp(i\theta_{\mathrm{act}})$, with complete destructive nodes at $\delta S=\pi\frac{h}{2\pi}(2n+1)$, and $N$ equal-amplitude paths with successive phase $\delta$ sum to $|\frac{\sin(N\delta/2)}{\sin(\delta/2)}|$; in the limit $h\to0$ stationary phase keeps only the classical trajectories. The Wick rotation is the bridge: with $r_t^{\prime}\mapsto-ic\tau$ the action becomes $S=iS_E$, so the phase becomes $\exp(\frac{2\pi i\,iS_E}{h})=\exp(-\frac{2\pi S_E}{h})$, a decaying real exponential, and the operation is the transfer $\mathbb{B}_\Phi\to\mathbb{B}_H$, $(ir_t^{\prime},r_x,r_y,r_z)\mapsto(c\tau,r_x,r_y,r_z)$ — real-linear, and not an isometry, since the quadratic form loses the sign reversal in the time direction. The semiclassical kernel is the classical phase times a Gaussian fluctuation integral whose prefactor is a central square root, the root of $2\pi i\frac{h}{2\pi}$ times the WKB determinant.

### 6. The fermionic measure: a Pfaffian, whose sign is a convention

An antisymmetric bilinear makes the Gaussian a **Pfaffian**, $\int d\tilde\Xi_{2N}\cdots d\tilde\Xi_1\,e^{-\tilde\Xi A\tilde\Xi/2}=\mathrm{Pf}(A)$ with $\mathrm{Pf}^2=\det A$ — a square root, because the pairing is antisymmetric and the integral picks the coefficient of the top pairing rather than a determinant.

**The existence of the pairing is the algebra's** ($\flat=-{}^{*}$, with the material sector as fixed space), **the normalisation is the measure's, the orientation is a convention** — and that last slot is not innocent: **the Pfaffian's sign is fixed by the ordering of the generators, not by the algebra**, and it is what separates the two parity sectors of a Majorana field. Nothing in $\mathbb{B}$ fixes it, which is why the article keeps the order fixed and records the convention.

### 7. What is added and what remains open

Added: a canonical complex structure (the $i$ is fixed, not chosen), a location for the exponent, a name for the generator, the Wick rotation as a sector transfer, and a central square root for the prefactor. Open: the measure $\mathcal D x$, which the algebra does not supply; the fluctuation operator, a Hessian of a real action; the curved-space ordering and the measure factor $\prod_x\sqrt g$, both external, with an ordering ambiguity proportional to curvature; the space of paths, which is infinite-dimensional while $\mathbb{B}\cong M_2(\mathbb{C})$ is finite-dimensional; a $\mathbb{B}$-valued action, which would change the centrality; spin in the path integral, the free kernel being spin-independent because central; the local complex structure set by a medium through $c=1/\sqrt{\epsilon\mu}$ against the global central $i$; real-time dynamics and the sign problem; and empirical content, which nothing here changes.

## Five-Sentence Summary

1. The exponent of the path phase is a purely imaginary scalar, lying in the centre and in the material sector along $ir_t^{\prime}$, with generator $ie_t$.
2. The phase factor is thereby central and $*$-unitary but not unit-norm, so it is not a Lorentz rotor.
3. Centrality makes the amplitude a complex scalar times $e_t$, multiplies both spinor components equally, and cancels in the state.
4. A non-central root of $-1$ would give a non-anti-Hermitian generator, a norm-violating flow and a relative spin phase instead of a global one.
5. The Wick rotation is the sector transfer that turns the oscillatory phase into a decaying weight, and the measure, the fluctuation operator, the path space and the empirical content remain open.

## One-Sentence Version

In biquaternionic form the path integral's phase is a central $*$-unitary element generated by the central $ie_t$, which is what makes the amplitude a scalar, the phase global and the state phase-invariant, and which no quaternion unit can supply.

## What This Simplification Omits

- The Dirac transformation-function derivation, the free-particle kernel computation, the detailed propagator composition proof, the stationary-phase Gaussian evaluation, the curved-space ordering discussion in full, the six open questions, and the notation table.

Kept: the claim; the symbol list; the exponent's sector and direction with the Lagrangian identity; centrality, $*$-unitarity and the non-rotor distinction; the three consequences and the sector chain's status; the comparison table of central versus non-central roots with the norm-violation numbers and the interference caveat; the short-time kernel with its constants, composition, interference nodes and $N$-path sum; the Wick rotation with its boxed exponential and transfer; the semiclassical prefactor; and the added-versus-open division.
