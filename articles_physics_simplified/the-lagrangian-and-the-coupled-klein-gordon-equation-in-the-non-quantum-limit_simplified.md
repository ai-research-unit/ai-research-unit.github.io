# __The Lagrangian and the Coupled Klein–Gordon Equation in the Non-Quantum Limit (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-coupled-klein-gordon-equation-in-the-non-quantum-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Write the parent's coupled polar action, delete the scale's kinetic term — the same Lorentz scalar the free family deletes, $(\partial_{r_t'}\varrho)^{2}-\lvert\vec\nabla_\Phi\varrho\rvert^{2}$ — and the two variations of what is left are the mechanical mass shell and the covariant transport equation, with the coupling surviving the truncation entire.

**Symbols:** $S_{\mathrm{cpl}}=\int d^{4}x\{\varrho^{2}[(\partial_{r_t'}\theta_{\mathrm{pha}}+\frac{q}{h}\frac{\omicron_{\mathrm{pot}}}{c})^{2}-\lvert\vec\nabla_\Phi\theta_{\mathrm{pha}}-\frac{q}{h}\vec A\rvert^{2}]+(\partial_{r_t'}\varrho)^{2}-\lvert\vec\nabla_\Phi\varrho\rvert^{2}-4\pi^{2}\nu_m^{2}\varrho^{2}\}$ with scale $\varrho$ and phase $\theta_{\mathrm{pha}}$; $q$ the charge ($ϙ=-q$ in the parent's letter), $\omicron_{\mathrm{pot}}$ the scalar potential, $\vec A$ the vector potential; $S=\frac{h}{2\pi}\theta_{\mathrm{pha}}$; $\vec\pi=\vec\nabla_\Phi S-q\vec A$ the mechanical momentum, $\mathcal E/c=-(\partial_{r_t'}S+q\omicron_{\mathrm{pot}}/c)$; $m^{2}c^{2}=h^{2}\nu_m^{2}$; $\Box_\Phi$ the central d'Alembertian; $\epsilon$ the slowness parameter; $\rho_{\mathrm{num}}=\varrho^{2}\cosh\theta_{\mathrm{rpd}}\to\varrho^{2}$.

## The Load-Bearing Ideas

### 1. Four blocks, and the coupling is not a perturbation

| Block | What it carries | Order in $\epsilon$ |
| --- | --- | --- |
| $\varrho^{2}(\partial_{r_t'}\theta_{\mathrm{pha}}+\frac{2\pi q}{h}\frac{\omicron_{\mathrm{pot}}}{c})^{2}$ | scale squared, two derivatives of the phase | $0$ |
| $-\varrho^{2}\lvert\vec\nabla_\Phi\theta_{\mathrm{pha}}-\frac{2\pi q}{h}\vec A\rvert^{2}$ | scale squared, two derivatives of the phase | $0$ |
| $(\partial_{r_t'}\varrho)^{2}-\lvert\vec\nabla_\Phi\varrho\rvert^{2}$ | two derivatives of the scale | $2$ |
| $-\nu_m^{2}\varrho^{2}$ | scale squared, no derivative | $0$ |

The order is a property of the block and never of the potential: $q\vec A$ sits inside a bracket carrying two derivatives of the phase, and a potential does not change the bracket's derivative count, so the coupling is leading. The interaction has two pieces, both order zero: $\varrho^{2}(\partial\theta)^{2}-\varrho^{2}\lvert\vec\nabla\theta\rvert^{2}+\frac{2\pi 2q\varrho^{2}}{h}(\partial_{r_t'}\theta\frac{\omicron_{\mathrm{pot}}}{c}+\vec\nabla_\Phi\theta\cdot\vec A)+\frac{(2\pi)^{2}q^{2}\varrho^{2}}{h^{2}}((\frac{\omicron_{\mathrm{pot}}}{c})^{2}-\lvert\vec A\rvert^{2})$ — the first a current times the potential, the second the potential squared, which a "current times potential" presentation omits. The quadratic piece cannot be dropped, for the parent's two reasons: it makes the kinetic part bounded below, because $-\lvert\vec A\rvert^{2}$ enters with a plus sign after the overall minus, and it is what makes the action locally invariant.

### 2. The deletion and its covariance

Deleting the scale's block gives $S_{\mathrm{cl}}=\int d^{4}x\,\varrho^{2}[(\partial_{r_t'}S+\frac{q\omicron_{\mathrm{pot}}}{c})^{2}-\lvert\vec\pi\rvert^{2}-m^{2}c^{2}]$, degenerate in the scale: no term carries a derivative of $\varrho$, so the scale's variation is algebraic and its momentum vanishes, making it a Lagrange multiplier of one constraint, the mechanical mass shell. The deletion is invariant under both groups: $(\partial_{r_t'}\varrho)^{2}-\lvert\vec\nabla_\Phi\varrho\rvert^{2}$ is a Lorentz scalar of the material sector and contains no phase and no potential, so it is invariant under the symmetries and commutes with local phase translations. The contrast with the first-order families is one line: there the deleted term is $\lvert\vec\nabla_\Phi\varrho\rvert^{2}$ alone, which no boost preserves, so the limit there is defined in a frame.

### 3. The error is order two, amplitude-only and invariant

The truncated action differs from the parent by the scale's kinetic term, which carries two derivatives and therefore two powers of the parameter: the error is of order $\epsilon^{2}$, and the ratio that makes it small is the amplitude's variation over the length $L$. Restoring the block adds the quantum potential through a divergence of a gradient over the density. The error contains no phase and no connection, and the scale is invariant, so it cannot move the transport equation, the current, or covariance. The coupling changes nothing here: the connection sits inside the covariant bracket and never enters the deleted scale gradient, so the error is the same function as in the free case. It is not a bound: the expansion is asymptotic and convergence is not claimed, so the statement is that the truncated equations hold to order $\epsilon^{2}$ where the amplitude varies slowly, not that the solution is close. What survives exactly: the covariant transport verbatim, because the deleted block has no phase and no connection; the mass shell on the class of constant amplitude along the flow; the currents, as first integrals; and the covariance under boosts and local transformations — while what does not survive is the amplitude's dynamics near a node, and any configuration whose density varies on the Compton scale.

### 4. The scale's variation gives the mechanical mass shell

The variation is $2\varrho[(\partial_{r_t'}S+\frac{q\omicron_{\mathrm{pot}}}{c})^{2}-\lvert\vec\pi\rvert^{2}-m^{2}c^{2}]=0$, hence away from the node and with $\mathcal E/c=-(\partial_{r_t'}S+q\omicron_{\mathrm{pot}}/c)$, $\frac{\mathcal E^{2}}{c^{2}}-\lvert\vec\pi\rvert^{2}=m^{2}c^{2}$ — the mechanical mass shell of the equation-route companion. With the block kept, the same variation carries the quantum potential: $2\varrho[\cdots]-2\Box_\Phi\varrho=0$, which divided by $2\varrho$ is $\mathcal E^{2}/c^{2}-\lvert\vec\pi\rvert^{2}=m^{2}c^{2}+\frac{h^{2}}{4\pi^{2}}\Box_\Phi\varrho/\varrho$ — the parent's amplitude equation, the two differing by the deleted block. The constraint is the truncated theory's Hamiltonian: no momentum is conjugate to the scale, and the Legendre transform returns the mechanical shell as the only constraint.

### 5. Local invariance, and the phase's variation

The truncated action is built from two invariants, $(\partial_{r_t'}S+q\omicron_{\mathrm{pot}}/c)$ and $\vec\nabla_\Phi S-q\vec A$, both unchanged under the local phase translation with the potential's transformation; the deletion commutes with the transformation because the deleted block is built from the scale, which is inert, and an invariant object removed from an invariant action leaves an invariant action. This is what makes the limit a statement about the field and not about the chart. The phase's variation gives $\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec\pi)+\frac{\partial}{\partial r_t'}(\rho_{\mathrm{num}}\frac{\mathcal E}{c})=0$, the covariant transport, with the mechanical momentum in the spatial divergence and the mechanical energy in the temporal one; it is identical on the full action, because the deleted block carries no phase. The conjugate momentum is the mechanical one, and the quadratic piece is what makes it so: differentiating the spatial bracket with respect to $\vec\nabla_\Phi\theta_{\mathrm{pha}}$ returns $-2\varrho^{2}\vec\pi$. The pair produced is charged relativistic dust: a flow along the mechanical momentum, a density carried by it, no pressure, and a normalisation that is the mechanical shell.

### 6. Currents, and the route's blind spots

The phase's momentum is the density, $\rho=\varrho^{2}\cosh\theta_{\mathrm{rpd}}\to\varrho^{2}$, and the phase's equation is the continuity equation $\partial_{r_t'}\rho+\vec\nabla_\Phi\cdot(\rho\vec v)=0$; the limit does not change the equation, it removes the terms that made $\rho$ differ from $\varrho^{2}$. The charge is the integral of $\rho$ times the coupling where the field is charged and carries no mass; the energy is the mass shell's value and carries the mass; the split is exact in the parent and survives. A gradient of the scale cannot change a charge, and can change the energy's value at a given configuration but not its conservation. What the principle adds: the deletion is a scalar of both groups, so covariance and local invariance are properties of the deleted block and not estimates; both interaction pieces are leading, visible in the table, with the quadratic one required by boundedness and local invariance; and the scale's lost dynamics is visible as degeneracy. What it does not add: the second parameter $\delta$ is invisible to a term count, because both blocks carry two derivatives, and the one-particle condition must come from the discarded term's size against $m^{2}c^{2}$; the slow-connection hypothesis cannot be stated by the action, because a potential varying as fast as the phase makes the bracket vary as fast as the scale; and deleting the block changes the natural boundary condition on the scale from Neumann to none, a gap the corpus records.

## What the Article Does Not Claim

It does not claim convergence: the expansion is asymptotic, and the error is not a bound. It does not claim validity for densities varying on the Compton scale or near a node. It does not claim the second parameter or the slow-connection hypothesis from the action route. The covariant Madelung action, the interaction's two pieces, the boundedness argument and the Lagrange-multiplier mass shell are standard, not new. The restriction is the parent's: the central field is $\theta_{\mathrm{rpd}}=0$ with the rotor a sign, invariant only under a central Hamiltonian.

## Five-Sentence Summary

1. The coupled action has four blocks, with both interaction pieces at order zero and the scale's kinetic block at order two.
2. Deleting that block is a Lorentz and gauge scalar, leaving the scale an auxiliary field and the coupling intact.
3. The error is order $\epsilon^{2}$, amplitude-only and invariant, asymptotic and not a bound; the transport, currents and covariance survive exactly.
4. The scale's variation is the mechanical mass shell, which is also the truncated Hamiltonian's only constraint.
5. The phase's variation is the covariant transport, unchanged, and the resulting pair is charged relativistic dust.

## One-Sentence Version

Deleting the scale's kinetic term from the coupled polar action — a legitimate scalar of both groups — leaves the coupling entire and yields the mechanical mass shell and the unchanged covariant transport, with an error of order $\epsilon^{2}$ confined to the amplitude.

## What This Simplification Omits

- The conventions section; the notation table, further reading and verification; the summary's restatement.

Kept: the claim; the symbol list; the four-block table and the leading-coupling argument; both interaction pieces and the two boundedness and invariance reasons for the quadratic one; the deletion, degeneracy and covariance; the entire error discussion; the mechanical mass shell and its quantum-potential comparison; local invariance; the covariant transport and mechanical momentum; the density limit and current split; the blind spots; every non-claim.
