# __The Klein–Gordon Equation in Biquaternionic Polar Variables (simplified)__

----> <a href="../articles_physics/the-klein-gordon-equation-in-biquaternionic-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** On the central class the polar word collapses to $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\varepsilon e_t$, and substituting it into the Klein–Gordon equation separates that one complex equation into two exact real equations — the amplitude equation, which is the mass shell shifted by a quantum potential that depends on the density alone, and the transport equation, which is the conservation of a current equal to the density times the four-velocity.

**Symbols:** $\tilde\Xi$ the element; $\varrho>0$ the scale, $\theta_{\mathrm{pha}}$ the central angle with $S_{\tilde\Xi}=\frac{h}{2\pi}\theta_{\mathrm{pha}}$ the real action, $\varepsilon=\pm1$ the branch; $\rho_{\mathrm{num}}=\varrho^2$; $N=\Xi_t^2$ the quaternionic norm; $\Box_\Phi=\Delta_\Phi-\partial^2/\partial r_t^{\prime 2}$; $Q_{\mathrm{qnt}}=-\frac{hc}{8\pi^2\nu_m}\frac{\Box_\Phi\varrho}{\varrho}$ the quantum potential; $\tilde P_\Phi=i(E/c)e_t+\vec p$ the four-momentum with $\vec p=\vec\nabla_\Phi S_{\tilde\Xi}$ and $E=-c\partial S_{\tilde\Xi}/\partial r_t^{\prime}$; $\tilde V_\Phi=\tilde P_\Phi/m$; $\rho_{\mathrm{chg}}$ the charge density; $\nu_m=mc/h$.

## The Load-Bearing Ideas

### 1. The collapse of the word, its domain and its sign

On a central field two of the four factors have no data to carry, so the word collapses to $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\varepsilon e_t$ with $\varrho=(\langle\tilde\Xi\rangle_*)^{1/2}$: the boost is $e_t$ and the rotor is $\varepsilon e_t$. The sign is data and not a redundancy: $\varrho e^{i\theta_{\mathrm{pha}}}$ is the principal square root of $N=\Xi_t^2$ and $\varepsilon=\Xi_t/(\varrho e^{i\theta_{\mathrm{pha}}})=\pm1$ is its branch. The action is defined modulo $h$: a shift of the angle by a full turn leaves the field and every observable below unchanged, so the action is a coordinate of the field and not a property of it. The amplitude is not the polar modulus: the polar modulus is the principal square root of $\langle\tilde\Xi\rangle_\natural$, which is complex, and on the centre $\varrho e^{i\theta_{\mathrm{pha}}}=\varrho$.

The domain is $N$-regularity, and on the centre the quaternionic norm is the square of the coefficient, so $\varrho=0$ exactly when $\langle\tilde\Xi\rangle_\natural=0$: the locus where the word fails is the zero-divisor cone, which for a central field is the nodal set of the wave. The failure costs nothing observable — $S_{\tilde\Xi}$ is undefined at a node, the phase of zero being undefined, and the current vanishes there — what is lost is the differentiability of $S_{\tilde\Xi}$. This equivalence is a property of the central field: for a general field the condition is $\langle\tilde\Xi\rangle_\natural\neq0$ and the condition on a coefficient is $\Xi_\imath\neq0$, and the two differ.

### 2. The identity, and the two boxed equations

Because the amplitude and the action are real and the exponential is central, the d'Alembertian of the word separates into a real and an imaginary part with no remainder: $\Box_\Phi(\varrho e^{i\theta_{\mathrm{pha}}})=e^{i\theta_{\mathrm{pha}}}\{\Box_\Phi\varrho+\frac{(2\pi)^2\varrho}{h^2}[(\partial S_{\tilde\Xi}/\partial r_t^{\prime})^2-|\nabla S_{\tilde\Xi}|^2]+\frac{2\pi i}{h}[\ldots]\}$, the first two terms real and the third purely imaginary.

Dividing by $\varrho e^{i\theta_{\mathrm{pha}}}$ and using $h2\pi\nu_m=mc$, the equation becomes the pair: $(\partial S_{\tilde\Xi}/\partial r_t^{\prime})^2-|\nabla S_{\tilde\Xi}|^2=m^2c^2-\frac{h^2}{4\pi^2}\frac{\Box_\Phi\varrho}{\varrho}$ and $\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec\nabla_\Phi S_{\tilde\Xi})-\frac{\partial}{\partial r_t^{\prime}}(\rho_{\mathrm{num}}\frac{\partial S_{\tilde\Xi}}{\partial r_t^{\prime}})=0$ — the amplitude equation and the transport equation. Together they are equivalent to Klein–Gordon for a field of this form, and the equivalence runs both ways. Both are written with the temporal derivative $\partial/\partial r_t^{\prime}$, with no $c$ beside it and no factor $c^{-2}$ on the temporal term — one length unit, and no setting of the speed of light to one.

### 3. The amplitude equation is the mass shell shifted by the quantum potential

Reading the phase gradient as the four-momentum gives $\frac{E^2}{c^2}-|\vec p|^2=m^2c^2+2mQ_{\mathrm{qnt}}$ with $Q_{\mathrm{qnt}}=-\frac{hc}{8\pi^2\nu_m}\frac{\Box_\Phi\varrho}{\varrho}$: the mass shell with the mass term shifted by the quantum potential, which is the only place the amplitude enters, and it enters as a curvature.

On the four-wavevector the same statement is $\langle\tilde\Upsilon_\Phi\rangle_\natural=-4\pi^2\nu_m^2+\frac{\Box_\Phi\varrho}{\varrho}$, the companion's $\langle\tilde\Upsilon_\Phi\rangle_\natural=-\nu_m^2$ with one term added, and that term vanishes exactly when $\Box_\Phi\varrho=0$ — which a plane wave of constant amplitude satisfies. The quantum potential is the WKB one with the Laplacian promoted to the d'Alembertian. And it depends on the density alone: with $u=\ln\varrho$ and $\Box_\Phi e^u=e^u(\Box_\Phi u+(\partial u)^2)$ where $(\partial u)^2=|\nabla u|^2-(\partial u/\partial r_t^{\prime})^2$, one has $\Box_\Phi\varrho/\varrho=\Box_\Phi u+(\partial u)^2$, so with $u=\frac12\ln\rho_{\mathrm{num}}$, $Q_{\mathrm{qnt}}=-\frac{hc}{8\pi^2\nu_m}[\frac12\Box_\Phi\ln\rho_{\mathrm{num}}+\frac14(\partial\ln\rho_{\mathrm{num}})^2]$ — a functional of the density and of nothing else, defined without reference to the phase, being the curvature of the density on a logarithmic scale.

### 4. The current is the density times the four-velocity

Substituting the word into the companion's current gives $\rho_{\mathrm{chg}}=\frac{\rho_{\mathrm{num}}E}{mc^2}$, $\vec j=\frac{\rho_{\mathrm{num}}\vec\nabla_\Phi S_{\tilde\Xi}}{m}$, and $\tilde J_\Phi=\frac{\rho_{\mathrm{num}}}{m}\tilde P_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi$, with the coefficient $\rho_{\mathrm{num}}/m$ a positive real scalar. The normalisation is one chain: $j_{r_t^{\prime}}=2\varrho^2\partial\theta_{\mathrm{pha}}/\partial r_t^{\prime}=\frac{2\varrho^2}{h}\partial S_{\tilde\Xi}/\partial r_t^{\prime}=-\frac{2\varrho^2E}{hc}=-4\pi\nu_m\frac{\varrho^2E}{mc^2}=-4\pi\nu_m\rho_{\mathrm{chg}}$, so the factor $2\nu_m$ converts a phase rate into a charge density and the companion's prefactor $i/(2\nu_m)$ is its inverse, the sign being the sign of $E$ and of nothing else. The charge density and the proper density differ by the factor $\gamma$.

### 5. Conservation is the transport equation, and the two defects are one sign

$\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde J_\Phi)=\frac{1}{m}[\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec\nabla_\Phi S_{\tilde\Xi})-\frac{\partial}{\partial r_t^{\prime}}(\rho_{\mathrm{num}}\frac{\partial S_{\tilde\Xi}}{\partial r_t^{\prime}})]$, and the bracket is the transport equation — so the conservation law and the imaginary part of the Klein–Gordon equation are the same equation, not two that agree.

The mechanism of the two defects: the current is a positive scalar times $\tilde P_\Phi$, so the sign of its temporal component is the sign of the temporal component of $\tilde P_\Phi$, and the mass shell constrains the norm of $\tilde P_\Phi$ and not the sign of its time part — so on the positive-frequency branch $E>0$ and $\rho_{\mathrm{chg}}>0$ with $\varrho>0$, and on the negative-frequency branch $E<0$ and $\rho_{\mathrm{chg}}<0$ with $\varrho>0$ still. The density is positive on both sheets; what changes sign is the energy, and with it the charge density. The transport equation cannot see the difference: it is linear in $\partial S_{\tilde\Xi}/\partial r_t^{\prime}$ and in $\vec\nabla_\Phi S_{\tilde\Xi}$, hence invariant under $S_{\tilde\Xi}\to-S_{\tilde\Xi}$, and both rows satisfy it. Read on the action, multiplication by the central $i$ multiplies the coefficient by a quarter turn, $i\Xi_t=\varrho\exp(\frac{2\pi i}{h}(S_{\tilde\Xi}+\frac{\pi h}{4\pi}))$, and complex conjugation reflects it, $\Xi_t^{*}=\varrho\exp(-\frac{2\pi iS_{\tilde\Xi}}{h})$: since $E=-c\partial S_{\tilde\Xi}/\partial r_t^{\prime}$, the translation preserves the sheet of the mass shell and the reflection exchanges the sheets — the material and informational parts are the two quadratures of one amplitude. The pair is Takabayasi's relativistic spin-$0$ fluid system.

### 6. The non-relativistic limit

In that limit the temporal term of the transport equation keeps only the large part of $\partial S_{\tilde\Xi}/\partial r_t^{\prime}$, which is $-mc$, so $\frac{\partial}{\partial r_t^{\prime}}(\rho_{\mathrm{num}}\frac{\partial S_{\tilde\Xi}}{\partial r_t^{\prime}})\simeq-mc\frac{\partial\rho_{\mathrm{num}}}{\partial r_t^{\prime}}$ and the equation becomes $c\frac{\partial\rho_{\mathrm{num}}}{\partial r_t^{\prime}}+\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\frac{\vec\nabla_\Phi\sigma}{m})=0$ — the continuity equation for the density with velocity $\vec p/m$. The quantum potential becomes the WKB one, and the action carries the rest energy.

### 7. The ledger: coordinates, not equation

For a scalar field the word is a change of coordinates, two real functions for one complex one, and the two equations are Madelung's pair in relativistic form, the spin-$0$ case of Takabayasi's fluid physics: no prediction is added and the equation is not changed. But three things are not a relabelling: the dispersion relation is a plane-wave statement whose remainder $\Box_\Phi\varrho/\varrho$ is visible; the two defects become one mechanism, the sign of the charge being the sign of the energy because the current is the density times the four-velocity; and the stress tensor is read off the same two functions, built from $\rho_{\mathrm{num}}$, $\tilde V_\Phi$ and their derivatives. The algebra's own structure also becomes legible: the four-momentum is the gradient of the action, the mass shell the quaternionic norm of that gradient, the transport equation the scalar part of a divergence. The ledger is therefore: the equation, no; the coordinates, yes — what the coordinates add is that the algebra's structure and the fluid's structure are one structure written twice.

## Five-Sentence Summary

1. On the central class the polar word collapses to a scale, an angle and a sign, and its domain is exactly the nodal set where the quaternionic norm vanishes.
2. Substituting the word into the equation splits it into a real amplitude equation and an imaginary transport equation, exactly and both ways.
3. The amplitude equation is the mass shell shifted by a quantum potential that is a functional of the density alone.
4. The current is the density times the four-velocity, conservation is the transport equation, and the charge's sign is the energy's sign on either branch.
5. The non-relativistic limit gives the continuity equation and the WKB quantum potential, and the ledger is coordinates and no new equation.

## One-Sentence Version

The polar word turns the Klein–Gordon equation into Madelung's relativistic pair — the mass shell shifted by a density-only quantum potential and a transport equation — with the current equal to the density times the four-velocity.

## What This Simplification Omits

- The section on general fields outside the centre, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the collapse with the principal square root and the $\pm1$ branch; the action's mod-$h$ character and the amplitude-versus-modulus distinction; the nodal-set equivalence with the general-field caveat; the full d'Alembertian identity; both boxed equations with the two-way equivalence and the no-$c^{-2}$ remark; the mass shell with $2mQ_{\mathrm{qnt}}$, the four-wavevector form and the $\Box_\Phi\varrho=0$ condition; the WKB promotion; the full density-only derivation of $Q_{\mathrm{qnt}}$; the current's components and the $\rho_{\mathrm{num}}/m$ coefficient; the whole $-4\pi\nu_m$ normalisation chain and the sign remark; the $\gamma$ distinction; the conservation-equals-transport identity; the mechanism paragraph with both branch rows and the transport's invariance under sign flip; the quarter-turn and reflection displays with their sheet assignments; the Takabayasi identification; the non-relativistic continuity limit; and the full ledger with its three non-relabelling items and the one-structure-written-twice conclusion.
