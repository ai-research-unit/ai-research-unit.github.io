# __The Lagrangian and the Charged Spin-Zero Fluid (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-charged-spin-zero-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In the fluid variables the coupling adds no term to the action and changes one variable: with $V_{\Phi,\imath}=\frac{\partial_\imath S_{\tilde\Xi}-qA_\imath}{m}$ the free Lagrangian $\mathcal L_{\mathrm{fl}}=-\frac{m\rho_{\mathrm{num}}}{2}[\sum_\imath V_{\Phi,\imath}V_{\Phi,\imath}+c^{2}]-\frac{hc}{8\pi^{2}\nu_m}\sum_\imath(\partial_\imath\varrho)^{2}$ is written untouched, so the mass shell keeps its free form $-c^{2}-2Q_{\mathrm{qnt}}/m$, the vorticity is the field strength by identity, $\omega_{\imath\jmath}=\frac{ϙ}{m}F_{\imath\jmath}$, and the gradient energy, the quantum potential and the quantum stress are the free ones.

**Symbols:** $m$ the mass, $c$ the speed of light, $h$ the action quantum, $\nu_m=\frac{mc}{h}$ the mass wave number; $\varrho$ the amplitude (scale), $\rho_{\mathrm{num}}$ the number density, $S_{\tilde\Xi}$ the phase's action variable, $\theta_{\mathrm{pha}}$ the phase; $q=-ϙ$ the electric charge, $ϙ$ the coupling (a central element of $\mathbb B_\Phi$); $A_\imath$ the connection with $a_t^{\prime}$ its temporal component (real, the temporal slot; the spatial slot is Hermitian); $V_{\Phi,\imath}=\frac{\partial_\imath S_{\tilde\Xi}-qA_\imath}{m}$ the velocity, $W_\imath$ the same object written as one of the action's two arguments; $Q_{\mathrm{qnt}}=-\frac{h^{2}\Box_\Phi\varrho}{8\pi^{2}m\varrho}$ the quantum potential, $\sigma_{Q,ij}$ the quantum stress; $\tilde P_{\mathrm{mech},\Phi}=\tilde P_\Phi+ϙ\tilde A_\Phi$ the mechanical four-momentum, $E_{\mathrm{mech}}=E+ϙa_t^{\prime}$; $F_{\imath\jmath}$ the field strength with $\vec E,\vec B$; $\omega_{\imath\jmath}=\partial_\imath V_\jmath-\partial_\jmath V_\imath$ the vorticity; $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi$ the current; $\gamma=\frac{E+ϙa_t^{\prime}}{mc^{2}}$; $\Box_\Phi$ the d'Alembertian; $\Gamma$ a gauge function.

## The Load-Bearing Ideas

### 1. The action: one substitution, in the four-derivative of the phase

Every symbol of the free action survives — the dust term, the coefficient $m\rho_{\mathrm{num}}/2$, the $c^{2}$, the gradient energy with its $\frac{h^{2}}{4\pi^{2}}/2m$ — and what changes is that the phase's four-derivative becomes $V_{\Phi,\imath}$. The connection is a central element of $\mathbb B_\Phi$, so it multiplies the phase factor of the word and commutes past the amplitude; a term built from $\varrho$ and its derivatives therefore cannot contain it. The action has two arguments, the two invariant data of the fluid, $\varrho$ and $W_\imath=(\partial_\imath S_{\tilde\Xi}-qA_\imath)/m$.

### 2. The two variations

The phase gives $\partial_\imath(\rho_{\mathrm{num}}V_{\Phi,\imath})=0$, which is $\partial_\imath\tilde J_{\Phi,\imath}=0$ with $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi$; the charge current is $ϙ\tilde J_\Phi$ and its conservation is that equation. The amplitude gives the free shell verbatim, $\sum_\imath V_{\Phi,\imath}V_{\Phi,\imath}=-c^{2}-\frac{2Q_{\mathrm{qnt}}}{m}$ with $Q_{\mathrm{qnt}}=-\frac{h^{2}\Box_\Phi\varrho}{8\pi^{2}m\varrho}$, and the right-hand side is coupling-blind. Differentiating the shell with $\tilde P_{\mathrm{mech},\Phi}=\tilde P_\Phi+ϙ\tilde A_\Phi$ gives $\partial_\jmath\sum_\imath p_{\mathrm{mech},\imath}p_{\mathrm{mech},\imath}=-m\partial_\jmath Q_{\mathrm{qnt}}$, hence $\sum_\imath V_{\Phi,\imath}\partial_\imath p_{\mathrm{mech},\jmath}=-\partial_\jmath Q_{\mathrm{qnt}}-\frac{ϙ}{m}\sum_\imath p_{\mathrm{mech},\imath}F_{\jmath\imath}$, the second term the Lorentz force and the first the quantum force; in three-vector form $\frac{\mathrm d\vec p_{\mathrm{mech}}}{\mathrm dt}=-ϙ(\vec E+\vec v\times\vec B)-\frac{1}{\gamma}\vec\nabla_\Phi Q_{\mathrm{qnt}}$. The sign is fixed by the substitution's time slot: $E_{\mathrm{mech}}=E+ϙa_t^{\prime}$, so $E=E_{\mathrm{mech}}-ϙa_t^{\prime}$ and, with $q=-ϙ$, the potential enters with the standard sign. Two fields, $\varrho$ and $S_{\tilde\Xi}$ (equivalently $\varrho$ and $W$), two equations, no multiplier.

### 3. Local invariance is a redundancy, not a symmetry

Both arguments $\varrho$ and $W_\imath$ are fixed by a local transformation, so $\mathcal L_{\mathrm{fl}}$ is fixed by construction and no boundary term arises; the free action's terms were each invariant but $S$ and the potential appeared separately and the invariance had to be checked. The redundancy removes one of the word's eight parameters from the action's arguments — $\theta_{\mathrm{pha}}$ and $a_t^{\prime}$ enter only through $W_0$ — and the global subgroup supplies the charge current. The canonical stress computed with $S_{\tilde\Xi}$ as the variable moves under a local transformation by terms in $\partial\Gamma$, but the difference is a total derivative.

### 4. The vorticity is the field strength, and what the charge does not change

With $V_\imath=(\partial_\imath S_{\tilde\Xi}-qA_\imath)/m$ the computation $\omega_{\imath\jmath}=\partial_\imath V_\jmath-\partial_\jmath V_\imath=\frac{ϙ}{m}F_{\imath\jmath}$ is an identity about the variables, not an equation of motion and not a constraint: the phase's part of the curl vanishes because a gradient's curl does, and the potential's part is the field strength. The velocity here is a four-vector and its curl a two-form, so the vorticity's rank is the field strength's — at the first rung, where the velocity is $\vec\pi/m$ and its curl is the three-vector $ϙ\vec B/m$, the rank is two at most. Three objects are exactly the free ones: the gradient energy $-\frac{hc}{8\pi^{2}\nu_m}\sum_\imath(\partial_\imath\varrho)^{2}$, which carries the amplitude while the connection reaches the phase; the quantum potential $Q_{\mathrm{qnt}}$ and the quantum stress $\sigma_{Q,ij}$ together with the identity $\partial_j\sigma_{Q,j\imath}=-\rho_{\mathrm{num}}\partial_\imath Q_{\mathrm{qnt}}$; and the shell's right-hand side $-c^{2}-2Q_{\mathrm{qnt}}/m$. The coupling's entire content is therefore one substitution in one variable.

### 5. The velocity is the observable, and the threshold is invariant

The free velocity $\partial S/m$ is **not gauge invariant**; $W=(\partial S-qA)/m$ is, because the local transformation moves its two halves oppositely. **So the velocity is an observable of the chart and the canonical momentum is not** — which is why the action's arguments are $\varrho$ and $W$.

**The free article's irrotationality is the statement $F=0$**: a flow that is irrotational because its velocity is a gradient is a flow coupled to a connection with no curl, and the coupling is what makes that reading available. The charge density changes sign where $E+ϙca'_t=0$, and **that bracket is the invariant one, so the surface is not an artefact of the representative** — the Klein threshold as a statement about invariance. The number density never changes sign. And **the connection cannot reach the branch $\varepsilon$**: it multiplies the phase and commutes past the amplitude, so **charge conjugation is not an effect of the connection**.

### 6. The charge and the energy

The charge current is $q\rho_{\mathrm{num}}$ and $q\rho_{\mathrm{num}}\vec v$, so its sign is $q$'s and the density is positive: a change of sign of $q$ reverses the current and not the density, which is what the article means by the charge not changing the fluid. The stress is the free scalar fluid's, because the coupling enters only the phase's rate and gradient while the stress is built from $\varrho$ and $S$. Not claimed: no new equation — continuity and the shell are the block's and the boxed law is the shell's gradient; no field equation, since the action is the matter action and $A_\imath$ is given; and the chart fails at $\varrho=0$, where the failure sits on a surface that also carries a phase singularity with a flux through it. Also left open: with $\rho_{\mathrm{chg}}=\gamma\rho_{\mathrm{num}}$ and $\gamma=\frac{E+ϙa_t^{\prime}}{mc^{2}}$, the charge density's sign is the energy's, so the action's indefiniteness is inherited.

## Five-Sentence Summary

1. In the fluid variables the charged action is the free one with the phase's four-derivative replaced by $V_{\Phi,\imath}=(\partial_\imath S_{\tilde\Xi}-qA_\imath)/m$, because a central connection cannot reach the amplitude.
2. The phase's variation gives $\partial_\imath(\rho_{\mathrm{num}}V_{\Phi,\imath})=0$ and the amplitude's gives the free shell $-c^{2}-2Q_{\mathrm{qnt}}/m$, whose gradient is the Lorentz-plus-quantum-force law.
3. Local invariance is a redundancy already quotiented out, since the action's arguments are $\varrho$ and $W$.
4. The vorticity equals the field strength by identity, $\omega_{\imath\jmath}=\frac{ϙ}{m}F_{\imath\jmath}$, so rotation costs no field.
5. The gradient energy, quantum potential, quantum stress and shell's right-hand side are the free ones; only the velocity changed, and the charge's sign is the current's, not the density's.

## One-Sentence Version

Charging the spin-zero fluid adds nothing to its Lagrangian and shifts only one variable, so the whole of the coupling appears as the mechanical velocity — whose curl is the field strength and whose shell is the free shell — while density, gradient energy and quantum stress go untouched.

## What This Simplification Omits

- The comparison with the uncharged companion's separate-treatment of $S$ and the potential, the Clebsch-potential discussion of vorticity rank, the frame and degeneracy remarks, the open questions, the notation table and the further-reading list.

Kept: the claim; the symbol list; the action with its single substitution; both variations and the force law with its sign; the redundancy statement; the vorticity identity; and what the charge does and does not change.
