# __The Charged Spin-Zero Fluid: Vorticity Is the Field Strength (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics/the-charged-spin-zero-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The coupling changes one property of the scalar fluid and changes it exactly: $\omega_{\imath\jmath}=\frac{q}{m}F_{\imath\jmath}$ identically, for every solution and with no quantum correction, because the velocity is the mechanical momentum over the mass, $\tilde V_\Phi=\frac{1}{m}(\tilde\nabla_\Phi S_{\tilde\Xi}+q\tilde A_\Phi)$, the canonical gradient's curl vanishing and the potential's curl being the field strength — so the coupling gives the fluid a vorticity but not a vorticity dynamics, since that vorticity is a function of the connection and obeys no transport law.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$; $\tilde\Xi$ the field, $\varrho$ its scale, $\theta_{\mathrm{pha}}$ its phase, $\rho_{\mathrm{num}}=\varrho^{2}$; $S_{\tilde\Xi}=\frac{1}{2\pi}\theta_{\mathrm{pha}}$ the action; $\tilde A_\Phi=i a_t^{\prime} e_t+\vec A$ the connection with coupling $q$, charge $q=-q$, $h$ the action quantum; $\tilde P_\Phi=iE e_t+\vec p$ the free four-momentum with $E=-\frac{1}{2\pi}\,\partial\theta_{\mathrm{pha}}/\partial r_t^{\prime}$, $\vec p=\frac{1}{2\pi}\nabla\theta_{\mathrm{pha}}$; $\tilde P_{\mathrm{mech},\Phi}=\tilde P_\Phi+q\tilde A_\Phi$ the mechanical momentum; $m$ the mass, $\nu_m=m$; $\tilde V_\Phi=\tilde P_{\mathrm{mech},\Phi}/m$ the four-velocity; $F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}$ the field strength; $\omega_{\imath\jmath}$ the vorticity; $\digamma_{\mathrm{qnt}}=-\frac{1}{8\pi^{2}\nu_m}\frac{\Box_\Phi\varrho}{\varrho}$ the quantum potential; $\rho_{\mathrm{chg}}$ the charge density, $\gamma=-1 V_{t}=\cosh\theta_{\mathrm{rap}}$; $\digamma_{\mathrm{flx}}$ the enclosed flux, $n$ the winding, $\varrho$ the scale; $\operatorname{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. The connection lands in the two central brackets, and the split between them is fixed

The logarithmic derivative reads $\tilde\Xi^{-1}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi=\frac12\partial_{\imath}\ln\rho_{\mathrm{num}}+i(\partial_{\imath}\theta_{\mathrm{pha}}+2\pi qA_{\imath})+\tilde u_{\mathrm r}^{-1}(\tilde U_{\Psi,\mathrm b}^{-1}\partial_{\imath}\tilde U_{\Psi,\mathrm b})\tilde u_{\mathrm r}+\tilde u_{\mathrm r}^{-1}\partial_{\imath}\tilde u_{\mathrm r}$, four brackets of which the last two are rows of zeros on the central field, because the boost has no rapidity to carry and the rotor no axis, and of which the first two are both reached — the temporal slot's share is real, $-2\pi qa_t'$, and the three spatial slots' share imaginary, $2\pi iqA_{\imath}$, so the potential's four coefficients sit in the two central brackets and in no other. In the fluid's letters the shift of the bracket is a shift of the momentum, $\tilde P_{\mathrm{mech},\Phi}=\tilde P_\Phi+q\tilde A_\Phi$, and hence of the velocity — a central connection acts on the word as a whole, so it can move the phase and cannot reach inside the product that the frame's brackets describe.

### 2. The density and the velocity

The marker density is $\varrho^{2}$ unchanged, and the conserved density is mechanical, $\rho_{\mathrm{chg}}=\frac{\rho_{\mathrm{num}}}{m}(E+qa_t^{\prime})$, with the bracket invariant under $\theta_{\mathrm{pha}}\mapsto\theta_{\mathrm{pha}}+2\pi q\Lambda$, $\tilde A_\Phi\mapsto\tilde A_\Phi-\tilde\nabla_\Phi\Lambda$. The velocity is the mechanical momentum over the mass, $\tilde V_\Phi\tilde V_\Phi^{\natural}=-1-\frac{2\digamma_{\mathrm{qnt}}}{m}$, so it is invertible exactly where the quantum potential vanishes, as before. What changes is that the velocity is no longer a gradient: $\tilde V_\Phi=\frac{1}{m}(\tilde\nabla_\Phi S_{\tilde\Xi}+q\tilde A_\Phi)$, whose one-form is closed if and only if the potential is pure gradient — the free article's irrotationality is the statement $F=0$, a statement about the connection and not about the flow.

### 3. The vorticity is the field strength, and its rank is new

$\omega_{\imath\jmath}=\partial_{\imath} V_{\jmath}-\partial_{\jmath} V_{\imath}=\frac{1}{m}(\partial_{\imath}\partial_{\jmath}-\partial_{\jmath}\partial_{\imath})S_{\tilde\Xi}+\frac{q}{m}F_{\imath\jmath}=\frac{q}{m}F_{\imath\jmath}$, the first bracket vanishing because the action is a function and not a one-form, with no term dropped and no order taken. So the charged scalar fluid is irrotational exactly where the field strength vanishes, and the rank of the vorticity is the rank of the field strength — a two-form on four dimensions has even rank, so $0$, $2$ or $4$:

| field strength | singular values of $\omega$ | rank |
| --- | --- | --- |
| $\vec E=0$, $\vec B=0$ | $0,\ 0,\ 0,\ 0$ | $0$ |
| $\vec E=(0.7,0,0)$, $\vec B=0$ | $0.7,\ 0.7,\ 0,\ 0$ | $2$ |
| $\vec E=(0.7,0,0)$, $\vec B=(0.9,0,0)$ | $0.921,\ 0.921,\ 0.632,\ 0.632$ | $4$ |

The third row is the sharpest statement: rank four exactly where $\vec E\cdot\vec B\ne0$, which no free fluid of the block reaches with its vorticity proper. The rung below states the same identity with no qualifier and lower rank, its vorticity a vector's curl.

### 4. Circulation, force, and the sign that moves

Circulation is the canonical winding plus the flux: $\oint\tilde P_{\mathrm{mech}}\cdot\mathrm d\vec l=\oint\vec p\cdot\mathrm d\vec l+q\oint\vec A\cdot\mathrm d\vec l=hn+q\digamma_{\mathrm{flx}}$, the first term because $\vec p$ is a gradient and the phase's single-valuedness makes its circulation an integer multiple of $h$; the canonical quantisation $\oint\vec p\cdot\mathrm d\vec l=hn$ is untouched, and the flux term survives on a loop where the field strength vanishes, as around a solenoid. The gradient of the coupled mass shell gives $m\frac{\mathrm dV_{\imath}}{\mathrm d\tau}=-q\sum_{\jmath}\varepsilon_{\jmath} F_{\imath\jmath}V_{\jmath}-\partial_{\imath} \digamma_{\mathrm{qnt}}$, whose spatial slots are $\frac{\mathrm d\vec p_{\mathrm{mech}}}{\mathrm dt}=-q(\vec E+\vec v\times\vec B)-\gamma^{-1}\vec\nabla_\Phi \digamma_{\mathrm{qnt}}$, and this was verified symbolically in one time and one space dimension with no residual term. The quantum potential is untouched because it depends on the amplitude and the connection cannot reach the scale. The charge density's sign can change on a fixed branch at $\lvert qa_t^{\prime}\rvert=\lvert E\rvert$ while the number density's cannot: the boundary moves and does not vanish, and the local transformation does not move it because the bracket is invariant. Not claimed: the fluid has no vorticity dynamics, no equation of state, and no new stress; the quantum stress is the free Korteweg stress and the field's stress is the field's. Left open: the explicit frame gradients under coupling, and whether the interaction's linear term is a total derivative off shell.

## The Probability Fluid and the Pilot Wave

The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The pair $(\rho_{\mathrm{chg}},\vec j)$ with $\rho_{P}=\lvert\rho_{\mathrm{chg}}\rvert$ and the guidance $\vec v=\vec j/\rho_{P}$, with the mechanical velocity the coupling supplies, are that reading here; the flow line of $\vec v$ is the beable and the reading is exact off the nodal set.

## Five-Sentence Summary

1. The connection enters the two central brackets, one real shift of the energy and one imaginary shift of the momentum, and the two are one substitution in the four-momentum.
2. The vorticity is then $\frac{q}{m}F$ exactly, with no correction, so the fluid is irrotational exactly where the field strength vanishes.
3. The vorticity's rank is the field strength's — $0$, $2$ or $4$, with rank four exactly where $\vec E\cdot\vec B\ne0$ — which no free fluid reaches.
4. Circulation is $hn+q\digamma_{\mathrm{flx}}$ with the canonical winding untouched, and the force is the Lorentz force plus the free quantum gradient, verified with no residual.
5. The charge density's sign moves at $\lvert qa_t^{\prime}\rvert=\lvert E\rvert$ while the number density never vanishes, and nothing here is a vorticity dynamics or an equation of state.

## One-Sentence Version

Making the velocity mechanical turns the field strength directly into the fluid's vorticity, ω = qF/m, exactly and without correction — which gives the charged scalar fluid a vorticity of rank up to four but no law governing it.

## What This Simplification Omits

- The conventions restatement; the reverse-map discussion in full; the twelve-property list; the three-charged-fluids comparison table; the established-versus-interpretation section; the notation table and the further-reading list.

Kept: the claim; the symbol list; the bracket type table's content in prose; the density and velocity; the vorticity with the singular-value table; the circulation, force and sign statements with the not-claimed list.
