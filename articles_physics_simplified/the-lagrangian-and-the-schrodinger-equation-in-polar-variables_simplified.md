# __The Lagrangian and the Schrödinger Equation in Polar Variables (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-schrodinger-equation-in-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Substituting the polar word $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ into the action gives the exact polar Lagrangian $L=-\frac{h}{2\pi}\varrho^{2}\cosh\theta_{\mathrm{rpd}}\,\dot\theta_{\mathrm{pha}}+\frac{h}{4\pi}\varrho^{2}\sinh\theta_{\mathrm{rpd}}(\vec\Omega\cdot\vec u_{\mathrm b})-\varrho^{2}V$, and the cross term — the rotor's angular velocity contracted with the boost axis — is the article's main technical finding, because the naive reading of the polar action misses it; its Euler–Lagrange equations nevertheless recover the parent's flow.

**Symbols:** $\varrho>0$ the amplitude; $\theta_{\mathrm{pha}}$ the phase, in a half-open interval of length $\pi$; $\theta_{\mathrm{rpd}}\ge0$ the rapidity; $\vec u_{\mathrm b}$ the boost axis and $\vec u_{\mathrm r}$ the rotor axis, both unit real vectors; $\tilde U_{\Psi,\mathrm b}=\exp(i\frac{\theta_{\mathrm{rpd}}}{2}\vec u_{\mathrm b})$ the boost; $\tilde u_{\mathrm r}=\exp(\frac{\theta_{\mathrm{axr}}}{2}\vec u_{\mathrm r})$ the rotor; $\vec\Omega$ the space-frame angular velocity, $\partial_{t'}\tilde u_{\mathrm r}\tilde u_{\mathrm r}^{-1}=\frac12\vec\Omega$; $\tilde H_\Psi=h_te_t+i\vec h_\Psi$; $V=h_t\cosh\theta_{\mathrm{rpd}}+\sinh\theta_{\mathrm{rpd}}(\vec h_\Psi\cdot\vec u_{\mathrm b})$; $N$ the number density; $t'$ the polar article's time.

## The Load-Bearing Ideas

### 1. The action in polar variables, and the cross term

The action is $S=\int\mathrm{d}t'\,\mathrm{Sc}[\frac{ih}{4\pi}(\tilde\Xi^{*}\partial_{t'}\tilde\Xi-(\partial_{t'}\tilde\Xi^{*})\tilde\Xi)-\tilde\Xi^{*}\tilde H_\Psi\tilde\Xi]$ with the polar article's time, so the derivative's constant is $\frac{h}{2\pi}$ and not $\frac{h}{2\pi}c$; the word is a bijection from its eight parameters onto the invertibles of $\mathbb B$. The order of the factors matters in the differentiation — the first place an error enters — and the result is the kinetic term $-\frac{h}{2\pi}\varrho^{2}\cosh\theta_{\mathrm{rpd}}\dot\theta_{\mathrm{pha}}+\frac{h}{4\pi}\varrho^{2}\sinh\theta_{\mathrm{rpd}}(\vec\Omega\cdot\vec u_{\mathrm b})$ and the potential $\varrho^{2}V$. The kinetic term is not the central one times a function of the rapidity: it carries the cross term, which is the article's main technical finding. Verified: the kinetic formula recomputed from the element on a hundred random parameter points and velocities deviates by at most $4.6\times10^{-10}$, the potential formula on a hundred random points by $7\times10^{-16}$, the four vanishing momenta by $3\times10^{-10}$, and the residual identity on a hundred random triples by $2.3\times10^{-9}$.

### 2. The Euler–Lagrange equations recover the parent's flow

Write $a=\vec\Omega\cdot\vec u_{\mathrm b}$; the eight equations fall into two groups of four, each fixing the velocities of the other group's coordinates, with $\frac{d}{dt'}(\varrho^{2}\cosh\theta_{\mathrm{rpd}})=0$ as the phase equation. Combining the $\varrho$ and $\theta_{\mathrm{rpd}}$ equations cancels the terms in $a$ and, with $V=h_t\cosh\theta_{\mathrm{rpd}}+\sinh\theta_{\mathrm{rpd}}(\vec h_\Psi\cdot\vec u_{\mathrm b})$, gives $-\frac{h}{2\pi}\dot\theta_{\mathrm{pha}}=V\cosh\theta_{\mathrm{rpd}}-\sinh\theta_{\mathrm{rpd}}\frac{\partial V}{\partial\theta_{\mathrm{rpd}}}=h_t$, so $\dot\theta_{\mathrm{pha}}=-\frac{2\pi h_t}{h}$, independent of the rapidity and the axis. Substituting back fixes the longitudinal part $a=\frac{2\pi\,2}{h}(\vec h_\Psi\cdot\vec u_{\mathrm b})$ and then $\vec\Omega=\frac{2\pi\,2\vec h_\Psi}{h}$: every direction the field carries turns at $2\lvert\vec h_\Psi\rvert\frac{2\pi}{h}$ about $\vec h_\Psi$, the rotor's half-angle at half of that. The five statements are: $\varrho$ constant, $\theta_{\mathrm{rpd}}$ constant, that phase rate, that angular velocity, and the boost axis fixed in the rotor's own frame — the parent's flow.

### 3. Why the cross term cannot be dropped, and why the central field cannot see it

Were the kinetic term only $-\frac{h}{2\pi}\varrho^{2}\cosh\theta_{\mathrm{rpd}}\dot\theta_{\mathrm{pha}}$, the $\varrho$ and $\theta_{\mathrm{rpd}}$ equations would change and the flow would not follow. On the central field $\theta_{\mathrm{rpd}}=0$ and $\tilde u_{\mathrm r}=\varepsilon e_t$ with $\varepsilon=\pm1$: then $\tilde U_{\Psi,\mathrm b}=e_t$, $\vec\Omega=0$, $\cosh=1$ and $\sinh=0$, so the cross term vanishes identically and the action is indistinguishable from the naive one — every statement about the central field would survive its omission. There the action is Madelung's, $S_{\mathrm{central}}=\int\mathrm{d}t'[-\frac{h}{2\pi}\varrho^{2}\dot\theta_{\mathrm{pha}}-\varrho^{2}V]$ with $V=h_t$ for a constant central Hamiltonian; varying $\theta_{\mathrm{pha}}$ gives $\frac{d}{dt'}\varrho^{2}=0$ and varying $\varrho$ gives $\dot\theta_{\mathrm{pha}}=-\frac{2\pi V}{h}$. No critical path is lost by using the parameters: with $\delta\tilde\Xi=\sum_a\delta p_a\,\partial\tilde\Xi/\partial p_a$, $\delta S=2\operatorname{Re}\int\mathrm{d}t'\,\mathrm{Sc}[\delta\tilde\Xi^{*}E]$ and the residuals $R_a=2\operatorname{Re}\mathrm{Sc}[(\partial\tilde\Xi/\partial p_a)^{*}E]$ vanish exactly when $E=i\frac{h}{2\pi}\partial_{t'}\tilde\Xi-\tilde H_\Psi\tilde\Xi$ does, the Jacobian being invertible on the units.

### 4. The density is the phase's momentum, and the chart is diagonal on the central field

The density carries one time derivative, on the phase, so the conjugate momentum is $-\frac{h}{2\pi}\varrho^{2}\cosh\theta_{\mathrm{rpd}}=-\frac{h}{2\pi}N$ with $N=\varrho^{2}\cosh\theta_{\mathrm{rpd}}>0$: a determination of the momentum by a field, not of a velocity. The pair is second class, because phase and density are conjugate and their bracket does not vanish; the coupling changes none of this, since the connection is central and carries no velocity. On the central field the general polar action reduces to the central one and the Jacobian of the word is diagonal, $J=\begin{pmatrix}\cos\theta_{\mathrm{pha}}&-\varrho\sin\theta_{\mathrm{pha}}\\ \sin\theta_{\mathrm{pha}}&\varrho\cos\theta_{\mathrm{pha}}\end{pmatrix}$ with $\det J=\varrho>0$, invertible everywhere except $\varrho=0$; on the general element the reduction survives by inspection but the general Jacobian is not computed. The one real limit is the node: at $\varrho=0$ the phase is undefined, so the chart must be patched there, and the phase ranges over a half-open interval of length $\pi$ because the element and its negative are distinct. Not claimed: no Dirac bracket is built, no multiplier is needed, and a diagonal Jacobian on one subclass is not a general statement.

### 5. The two currents, and the two forms side by side

The Noether charge is $N=\varrho^{2}\cosh\theta_{\mathrm{rpd}}$, the number density, the minus sign in $p_{\theta_{\mathrm{pha}}}=-\frac{h}{2\pi}N$ being the convention on the action's overall factor and not a negative density; the energy is $E=\varrho^{2}V$. The chart adds no new current and no new conservation law; its contribution is that both are functions of the density and the frame.

| | Element form | Polar form |
| --- | --- | --- |
| Coordinates | the eight real components of $\tilde\Xi$ | the eight parameters of the word |
| Kinetic term | $-\frac{h}{2\pi}\operatorname{Im}\mathrm{Sc}(\tilde\Xi^{*}\partial_{t'}\tilde\Xi)$ | $-\frac{h}{2\pi}\varrho^{2}\cosh\theta_{\mathrm{rpd}}\dot\theta_{\mathrm{pha}}+\frac{h}{4\pi}\varrho^{2}\sinh\theta_{\mathrm{rpd}}(\vec\Omega\cdot\vec u_{\mathrm b})$ |
| Potential | $\mathrm{Sc}(\tilde\Xi^{*}\tilde H_\Psi\tilde\Xi)$ | $\varrho^{2}V$ |
| Momenta | eight, generically non-zero | four vanish identically |
| Phase charge | $N=\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ | $N=\varrho^{2}\cosh\theta_{\mathrm{rpd}}$ |
| Energy | $E=\mathrm{Sc}(\tilde\Xi^{*}\tilde H_\Psi\tilde\Xi)$ | $E=\varrho^{2}V$ |
| Critical path | the equation $E=0$ | the parent's flow |

The kinetic row carries half the difference: in the element form the rotor and the boost are not separated, so the cross term sits inside one bilinear and cannot be seen; the degeneracy row carries the other, with four vanishing momenta explicit here and no visible degeneracy there. What the principle adds is a biquaternionic derivation of Madelung's variational principle and the exact general-element Lagrangian; it predicts nothing new and simplifies none of the four brackets.

## Five-Sentence Summary

1. The polar word put into the action gives an exact Lagrangian whose kinetic term carries a cross term between the rotor's angular velocity and the boost axis.
2. The eight Euler–Lagrange equations split into two groups of four and reduce to the parent's flow: constant $\varrho$ and rapidity, phase rate $-\frac{2\pi h_t}{h}$, angular velocity $\frac{2\pi\,2\vec h_\Psi}{h}$.
3. The central field cannot see the cross term because $\sinh\theta_{\mathrm{rpd}}=0$ there, so the naive action suffices only on that subclass.
4. The density is the phase's conjugate momentum $-\frac{h}{2\pi}\varrho^{2}\cosh\theta_{\mathrm{rpd}}$, a second-class pair, with the central-field Jacobian diagonal and $\det J=\varrho>0$.
5. The currents are $N=\varrho^{2}\cosh\theta_{\mathrm{rpd}}$ and $E=\varrho^{2}V$, and the polar chart adds no new conservation law.

## One-Sentence Version

The polar Lagrangian is exact, carries a cross term the central field cannot show, and its equations return the parent's flow unchanged.

## What This Simplification Omits

- The introduction's conventions and notation choices in full; the derivation of the kinetic term from the word; the reconstruction limits beyond the node; the four-bracket basis discussion; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the Lagrangian with all four verification tolerances; the Euler–Lagrange reduction; the reason the cross term matters; the constraint and Jacobian statements; the currents; and the element-versus-polar table.
