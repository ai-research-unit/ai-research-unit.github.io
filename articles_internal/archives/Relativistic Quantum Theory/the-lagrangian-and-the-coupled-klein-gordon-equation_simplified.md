# __The Lagrangian and the Coupled Klein–Gordon Equation (simplified)__

----> <a href="the-lagrangian-and-the-coupled-klein-gordon-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The coupled scalar action $S=\int\mathrm d^{4}x\{\operatorname{Sc}\sum_\imath[(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi)^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi]-4\pi^{2}\nu_m^{2}\operatorname{Sc}[\tilde\Xi^{*}\tilde\Xi]+\frac\epsilon2\operatorname{Re}\operatorname{Sc}[\tilde F\tilde F]\}$, with the coupling inside the covariant derivative $\tilde\nabla_{\mathrm{gco},\Phi,\imath}=\partial_\imath+2\pi iϙA_\imath$ and not as a separate term, has three variations and two equations whose consistency is automatic because the matter current is conserved.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ with $e_t=1$, $\vec e_\imath^{2}=-e_t$; $\tilde\Xi$ the complex scalar field, one element; $\operatorname{Sc}$ the scalar part, ${}^{*}$ the Hermitian conjugation, $\operatorname{Re}$ the real part; $\tilde A_\Phi$ the connection (potential) with components $A_\imath$; $\tilde\nabla_{\mathrm{gco},\Phi,\imath}=\partial_\imath+2\pi iϙA_\imath$ the covariant derivative with $ϙ$ the charge and $h$ the action quantum; $\Box_{\mathrm{gco},\Phi}=\sum_\imath\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}$; $\nu_m=mc$ the mass wave number, $m$ the mass, $c$ the speed of light; $\tilde F=c\operatorname{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ the field strength with $\operatorname{Vect}$ the vector part and $(\tilde\nabla_\Phi)^{\natural}$ the conjugated gradient; $\epsilon$ the field term's sign; $J_\imath=2\operatorname{Re}\operatorname{Sc}[i\tilde\Xi^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi]$ the matter current, $\tilde J_{(\mathrm{src}),\Phi}\propto2\piϙJ$ the source with $Z$ its normalisation; $\Lambda$ the gauge function, $\alpha$ a constant phase; $T_{\imath\jmath}$ the energy–momentum tensor; $F_{\jmath\imath}=\partial_\jmath A_\imath-\partial_\imath A_\jmath$; $\mathcal L$ the Lagrangian density.

## The Load-Bearing Ideas

### 1. The action and its placement

The matter term is the free action's sum over the four slots of $\operatorname{Sc}[(\partial_\imath\tilde\Xi)^{*}\partial_\imath\tilde\Xi]$ with the metric signs, minus $4\pi^{2}\nu_m^{2}\operatorname{Sc}[\tilde\Xi^{*}\tilde\Xi]$, with every derivative replaced by the covariant one; the coupling therefore sits inside the derivative and is not a separate term. The field term is $\frac\epsilon2\operatorname{Re}\operatorname{Sc}[\tilde F\tilde F]$, invariant under the central phase because the connection is real. The kinetic term is real in one line, $\operatorname{Sc}(Y^{*}Y)=\sum_\imath\lvert Y_\imath\rvert^{2}$, with no antisymmetrisation to arrange.

### 2. Varying the field

Varying $\tilde\Xi$ and $\tilde\Xi^{*}$ independently over the complex carrier gives $(\Box_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2})\tilde\Xi=0$, with $\Box_{\mathrm{gco},\Phi}=\sum_\imath\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}$, the overall sign fixed by the action's convention. The variation produces the squared operator because $\delta S_{\mathrm m}=2\operatorname{Re}\operatorname{Sc}\sum_\imath[(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi)^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\delta\tilde\Xi]+(\text{boundary})$ and integration by parts moves the derivative onto the first factor, leaving one and the same covariant operator squared; the boundary term vanishes for a variation of compact support. The equation is four complex equations for four complex coefficients, i.e. eight real equations for eight real functions, and the variations with respect to $\tilde\Xi$ and $\tilde\Xi^{*}$ are not independent information because the action is real. The action does not produce the algebra's other equation, since its kinetic term is the sum over slots of the squared moduli and not the modulus of the algebra's gradient.

### 3. The prohibition: no central field where the field strength is nonzero

For a central field the covariant square splits exactly, $(\tilde\nabla)^{\natural}\tilde\nabla(\xi e_t)=(\sum\tilde\nabla^{2}\xi)e_t+2\pi iϙ\xi\tilde F$ — **a central d'Alembertian plus a pure vector term**. Multiplying by $\xi^{-1}$, the two sides are central and non-central, so the covariant-square equation with a central field forces $\tilde F=0$ wherever $\tilde\Xi\ne0$: **no central field solves it in a region of nonzero field strength**, and the obstruction does not care whether the strength is electric or magnetic.

**Two readings**: drop the vector part and keep $\sum D^{2}\xi=4\pi^{2}\nu_m^{2}\xi$ — the standard charged Klein–Gordon equation, which is what the action produces; keep it and solutions must be non-central, so the field must carry a frame. **The corpus takes the projection, and this is the accounting**: the projection is a *restriction* of the algebra's equation, not a rewrite of it. That is also why the charged scalar is complex rather than biquaternionic — in a nonzero field strength there is no central element to be the solution.

### 4. Varying the connection, and why the two equations cannot contradict

Varying $A_\imath$ acts only inside the covariant derivatives, and $\frac{\delta S_{\mathrm m}}{\delta A_\imath}=-2\piϙJ_\imath$ with $J_\imath=2\operatorname{Re}\operatorname{Sc}[i\tilde\Xi^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi]$, real by construction, the sign coming from the two appearances of $A_\imath$ in the squared covariant derivative. With the field term, $\tilde\nabla_\Phi\tilde F=-Z\tilde J_{(\mathrm{src}),\Phi}$ — the Maxwell article's inhomogeneous equation with the matter current as source, $Z$ being the field term's normalisation fixed once there. The two equations cannot contradict: the connection equation's left side is the divergence of a pure vector and $\Box_\Phi$ is scalar, so its scalar part vanishes identically, and the right side's scalar part is $\operatorname{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde J_{(\mathrm{src}),\Phi})=0$, which the matter equation supplies through $\partial_\imath J_\imath=-2\operatorname{Im}\operatorname{Sc}[\tilde\Xi^{*}(\Box_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2})\tilde\Xi]=0$ on solutions — the continuity equation $\partial_t\rho_{\mathrm{ch}}+\vec\nabla_\Phi\cdot\vec J=0$ written in the algebra. This is structural and not a coincidence: the same identity that makes the coupling possible is the one that makes the equations consistent, and a coupling entering anywhere but inside the covariant derivative would break it.

### 5. Local invariance and what it forces

Under $\tilde\Xi\mapsto e^{2\pi iϙ\Lambda}\tilde\Xi$ and $A_\imath\mapsto A_\imath-\partial_\imath\Lambda$ the covariant derivative is unchanged and the matter term is exactly invariant; $\tilde F$ is unchanged because the local transformation of the connection is a gradient and the field strength is the antisymmetrised gradient, so the field term is exactly invariant too. The interaction is not a separate term, which is what the placement buys: written as $\sum_\imath\epsilon_\imath A_\imath J_\imath$ it would not be invariant. What the invariance forces is nothing beyond the transformation laws — the content of the second Noether theorem in this setting.

### 6. The currents and the stress

The phase symmetry's charge is the same object, $J_{\mathrm N,\imath}=2\operatorname{Re}\operatorname{Sc}[i\tilde\Xi^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi]$, its conservation being the identity above; the current is invariant under a local transformation because every derivative is covariant and the phase factor cancels between the two terms, and it lies entirely inside the algebra with no adjoint row and no bilinear to repair. Under a translation with the connection held fixed the matter action is invariant only for a constant connection, and $T_{\imath\jmath}=\operatorname{Sc}[(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi)^{*}\tilde\nabla_{\mathrm{gco},\Phi,\jmath}\tilde\Xi+(\tilde\nabla_{\mathrm{gco},\Phi,\jmath}\tilde\Xi)^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi]-\delta_{\imath\jmath}\mathcal L$ is real and symmetric by construction, the two terms being each other's complex conjugates, so no antisymmetric piece needs removing. For a varying connection the matter tensor alone is not conserved: $\partial_\imath T_{\imath\jmath}=F_{\jmath\imath}J_\imath$ up to normalisation, the rate at which the field does work on the matter, and the total tensor, matter plus field, is conserved. No improvement term is needed for symmetry, since the tensor is already symmetric, nor for the trace. Not claimed: no new prediction, the action being the standard scalar-electrodynamics action; no new solution, the solutions being the standard charged scalar's; no repair of the density's sign, which is the carrier's; and no statement about the operator setting's renormalisation.

## Five-Sentence Summary

1. The coupled scalar action puts the coupling inside the covariant derivative rather than in a separate term, which is what makes the local invariance exact.
2. Varying the field gives $(\Box_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2})\tilde\Xi=0$, eight real equations for eight real functions.
3. Varying the connection gives the inhomogeneous Maxwell equation with the matter current $J_\imath=2\operatorname{Re}\operatorname{Sc}[i\tilde\Xi^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi]$ as its source.
4. The two equations are consistent automatically because the current is conserved, the continuity equation being the scalar part of $(\tilde\nabla_\Phi)^{\natural}J$.
5. The same current is the phase symmetry's Noether charge, and the energy–momentum tensor is real and symmetric with divergence equal to the Lorentz force density.

## One-Sentence Version

One action with three variations yields the coupled Klein–Gordon equation and the inhomogeneous Maxwell equation with the matter current as source, and they cannot contradict because the current's conservation — the algebra's continuity equation — is exactly what makes the connection's equation integrable.

## What This Simplification Omits

- The bookkeeping of the temporal slot's cross term (recorded as an open question in the source), the full derivation of the Maxwell term's variation, the remaining open questions, the notation table and the further-reading list.

Kept: the claim; the symbol list; the action with the placement of the coupling; both variations with their equations; the consistency argument and the continuity equation; the invariance statement; and the Noether current and stress tensor.
