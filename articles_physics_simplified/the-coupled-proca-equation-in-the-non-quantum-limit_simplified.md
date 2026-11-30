# __The Coupled Proca Equation in the Non-Quantum Limit (simplified)__

----> <a href="../articles_physics/the-coupled-proca-equation-in-the-non-quantum-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The coupled Proca field lives on the complex carrier, so the complete polar decomposition regains a phase — the norm's argument, $\langle\tilde A\rangle_{\natural}=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ — and with the phase the non-quantum limit returns: order zero is the mechanical mass shell with a transverse polarisation, order one carries three transport laws, and order two is the curvature at size $\epsilon^{2}$.

**Symbols:** $\tilde A=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ the word on the complex carrier, with $\varrho>0$, phase $\theta_{\mathrm{pha}}$, boost $\tilde U_{\Psi,\mathrm b}$ and rotor $\tilde u_{\mathrm r}$; $\langle\tilde A\rangle_{\natural}=\tilde A\tilde A^{\natural}$ the biquaternion norm; $\tilde\nabla_{\mathrm{gco},\Phi,\imath}$ the covariant derivative with charge $q$ and potential $A_\imath$; $\kappa$ the mechanical wavevector, $\pi_\Phi=2\pi\lvert\vec\pi\rvert/h$ the mechanical momentum, $\vec\pi=\frac{h}{2\pi}\vec\kappa=\vec\nabla_\Phi S-q\vec A$, $\mathcal E=E-q\omicron_{\mathrm{pot}}$; $\epsilon=1/(\pi_\Phi L)$ the criterion with $L$ the amplitude's length; $\nu_m=mc/h$; $Q_{\mathrm{qnt}}$ the quantum potential; $\tilde A_0$ the leading amplitude.

## The Load-Bearing Ideas

### 1. The norm's argument is the phase, and that is why the charge exists

The word is $\tilde A=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ with eight real parameters — $\varrho$, the phase, the rapidity, the boost's two axis angles and the rotor's three angles — for eight real components, on the domain $\varrho>0$. $\tilde A\tilde A^{\natural}=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ exactly, for every value of the other six parameters, checked at machine precision on random draws, so the phase is the argument of the norm and the N-regular set is exactly $\varrho>0$. For a real field the norm is real and its argument is a sign; here the argument is $2\theta_{\mathrm{pha}}$, which is why the charge exists. What this restores: an eikonal, a wavevector and therefore a momentum, a guidance equation, a criterion, and a quantum potential whose size can be estimated — everything the free real chart lacked.

### 2. Four brackets again, and the Dirac order structure

| Bracket | Order | What it carries |
| --- | --- | --- |
| $i\partial_\imath\theta_{\mathrm{pha}}$ | $0$ | the mechanical wavevector |
| $\partial_\imath\ln\varrho$ | $1$ | the envelope's transport |
| the boost's connection | $1$ | the velocity's transport |
| the rotor's connection | $1$ | the polarisation's transport |
| products of two of the above | $2$ | the curvature |

The logarithmic derivative $\tilde A^{-1}\partial_\imath\tilde A=\partial_\imath\ln\varrho+i\partial_\imath\theta_{\mathrm{pha}}+(\text{the boost's connection})+(\text{the rotor's connection})$ has the four types of the Dirac chart — real central, central imaginary, Hermitian, real vector part — so the limit's order structure is the Dirac family's, because the carrier admits the same decomposition. The criterion is $\epsilon=1/(\pi_\Phi L)$ with $\pi_\Phi=2\pi\lvert\vec\pi\rvert/h$ the *mechanical* momentum, because the canonical one is not invariant. The oscillation is in the phase, so the amplitude is free to be slowly varying: a plane wave with constant amplitude is a solution, $\varrho=\text{const}$ and $\theta_{\mathrm{pha}}=2\pi\vec\nu_\Phi\cdot\vec r-\omega r_t'$, whereas no real solution has a constant scale because a real field must cross zero. Hence the general statement: a complex field's fast variable is continuous and can be differentiated into a wavevector, and a real field's is discrete.

### 3. Order zero: one shell, three states

The mechanical mass shell is $\frac{\mathcal E^{2}}{c^{2}}-\lvert\vec\pi\rvert^{2}=m^{2}c^{2}$ with $\vec\pi=\frac{h}{2\pi}\vec\kappa=\vec\nabla_\Phi S-q\vec A$ and $\mathcal E=-\frac{h}{2\pi}c\kappa_t=E-q\omicron_{\mathrm{pot}}$ — three conditions in one display, each of a different origin: the shell from the mass term, the transversality from the constraint, the polarisation from the frame. The transversality at leading order is $\kappa\cdot\tilde A_0=0$: the amplitude is orthogonal to the wavevector, the statement that a massive vector field has three polarisation states and not four. The three states are carried by the frame's unit, the boost giving the timelike direction and the rotor the two transverse ones. The rotor costs and the rapidity does not: with the rotor trivial the invariant length is $\varrho^{2}$ for every rapidity, and with the axes collinear the ratio is rapidity-independent.

### 4. Order one: three transport laws

The density's law, $\partial_{r_t'}\rho_{\mathrm{num}}+\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec v)=0$ with $\rho_{\mathrm{num}}=\varrho^{2}$ and $\vec v$ the mechanical velocity of the frame's boost. The velocity's law: the boost's connection transported along the ray — with the coupling the Lorentz force, without it the straight ray; the complex Proca field's rays are the same rays as the Klein–Gordon field's. The polarisation's law: the rotor's connection transported along the ray, which is the spin-density's precession; the coupling reaches it only through the frame. Because the equation is read in the field's own frame — $\tilde A^{-1}(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}\tilde A=\sum_\imath(\tilde A^{-1}e_\imath^{\natural}\tilde A)\tilde\nabla_{\mathrm{gco},\Phi,\imath}(\tilde A^{-1}\tilde\nabla_{\mathrm{gco},\Phi}\tilde A)+(\text{the frame's derivative terms})$ — the three laws are the free ones with the connection's shift, and the shift is the same in all three. Nothing new appears, and that is the sense in which the chart is the free one in the field's own tetrad.

### 5. Order two: the curvature, and a meaningful estimate

The deleted content is the amplitude's curvature and the frame's curvature, both quadratic in the order-one brackets, $Q_{\mathrm{qnt}}=-\frac{hc}{8\pi^{2}\nu_m}\frac{\Box_\Phi\varrho}{\varrho}$ and the frame's curvature terms. Their size is $\epsilon^{2}$ against the leading term, because the amplitude is an envelope — and here, unlike the free chart, the estimate is meaningful: the amplitude's local length is $L$ and $\varrho$'s rate is $1/L$. The contrast that closes the pair of Proca articles: in the free chart the carrier is real, the fast variable the sign at the nodes, the amplitude's rate $\nu_m$, and the limit is not controlled; in the coupled chart the carrier is complex, the fast variable the phase, the rate $1/L$, and the limit is controlled. The second row is the article's result, and the fast variable is the reason for the verdict.

### 6. The constraint and the pure-gradient check

The constraint is $\mathrm{Sc}((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A)=0$, the covariant Lorenz condition, one real equation among eight, which at leading order is the transversality $\kappa\cdot\tilde A_0=0$. For $A_\imath=\partial_\imath\Lambda$ the covariant derivative acts as $i\partial_\imath(\theta_{\mathrm{pha}}+\frac{2\pi q}{h}\Lambda)$, so the entire effect of a pure gradient potential is a reparametrisation of the phase. The second-order operator is the free one written in the field's own frame, the four units conjugated by $\tilde A$; that conjugation is the chart's real content, and in the limit it says which frame the transport is read in.

## What the Article Does Not Claim

The mass term's invariant length is not displayed as a closed expression in the six frame angles, and no solution of the order-one system was integrated; the first omission is the parent's and is a limitation of the chart, not of the limit. Minimal coupling of a massive vector field, the transverse polarisation of a Proca field and the condensate reading of a complex vector field are standard, not new here. The word is defined for $\varrho>0$, the cone is $\varrho=0$, and the limit is a statement on that domain. Added here is the identification of the phase with the norm's argument; nothing else is claimed as new.

## Five-Sentence Summary

1. On the complex carrier the norm's argument is $2\theta_{\mathrm{pha}}$, so the phase is available and the charge exists.
2. The logarithmic derivative again has four brackets, giving the Dirac chart's order structure, with criterion $\epsilon=1/(\pi_\Phi L)$.
3. Order zero is the mechanical mass shell together with the transverse polarisation, three states and one shell.
4. Order one gives the density, velocity and polarisation transports, read in the field's own tetrad.
5. Order two is the curvature at $\epsilon^{2}$, meaningful here because the amplitude is an envelope — the free chart's opposite.

## One-Sentence Version

The coupled Proca field's complex carrier restores the phase as the norm's argument, so the four-bracket limit returns with a mechanical mass shell, a transverse polarisation, three transport laws and a controlled curvature at $\epsilon^{2}$.

## What This Simplification Omits

- The conventions paragraph; the notation table and further reading; the verification notes beyond the exactness of the norm and the plane-wave existence.

Kept: the claim; the symbol list; the eight-parameter count and the exact norm; the restored list; the five-row bracket table; the criterion and the constant-amplitude plane wave; the order-zero display and transversality; all three transport laws and the field-frame reading; the order-two curvature and the free-versus-coupled contrast; the constraint and the pure-gradient check; every non-claim.
