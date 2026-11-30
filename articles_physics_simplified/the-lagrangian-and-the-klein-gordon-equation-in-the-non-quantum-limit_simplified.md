# __The Lagrangian and the Klein–Gordon Equation in the Non-Quantum Limit (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-klein-gordon-equation-in-the-non-quantum-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Write the parent's polar action for the central field, delete the scale's kinetic term — one Lorentz scalar, $(\partial_{r_t'}\varrho)^{2}-\lvert\vec\nabla_\Phi\varrho\rvert^{2}$ — and the two variations of what is left are the mass shell and the transport equation: the scale becomes an auxiliary field, and the theory is a constrained system whose constraint is the mass shell.

**Symbols:** the parent's central action $S_{\mathrm{central}}=\int d^{4}x[(\partial_{r_t'}\varrho)^{2}-\lvert\vec\nabla_\Phi\varrho\rvert^{2}+\varrho^{2}((\partial_{r_t'}\theta_{\mathrm{pha}})^{2}-\lvert\vec\nabla_\Phi\theta_{\mathrm{pha}}\rvert^{2})-\nu_m^{2}\varrho^{2}]$ with scale $\varrho$ and phase $\theta_{\mathrm{pha}}$; $\Box_\Phi$ the central d'Alembertian; $S=\frac{h}{2\pi}\theta_{\mathrm{pha}}$ the action variable; $\nu_m=mc/h$; $\epsilon=1/(2\pi\nu_\Phi L)$ the slowness parameter with $\delta=1/(2\pi\nu_mL)$ the second one; $\rho_{\mathrm{num}}=\varrho^{2}\cosh\theta_{\mathrm{rpd}}$ the density, which becomes $\varrho^{2}$; $\vec v$ the transport velocity.

## The Load-Bearing Ideas

### 1. Three blocks, and one deletion

| Block | What it carries | Order in $\epsilon$ |
| --- | --- | --- |
| $(\partial_{r_t'}\varrho)^{2}-\lvert\vec\nabla_\Phi\varrho\rvert^{2}$ | two derivatives of the scale | $2$ |
| $\varrho^{2}((\partial_{r_t'}\theta_{\mathrm{pha}})^{2}-\lvert\vec\nabla_\Phi\theta_{\mathrm{pha}}\rvert^{2})$ | scale squared, two derivatives of the phase | $0$ |
| $-\nu_m^{2}\varrho^{2}$ | scale squared, no derivative | $0$ |

The first block is one object and not two: $\partial_{r_t'}$ and $\vec\nabla_\Phi$ carry the same power, because the scale varies on the length $L$ in space and on the same $L$ in the material time $r_t'=ct'$. The middle block is the mass shell before it is a shell: its bracket is $\lvert\partial\theta_{\mathrm{pha}}\rvert^{2}$ with the material signs, so the truncated action says this bracket equals $\nu_m^{2}$. Deleting the first block leaves $S_{\mathrm{cl}}=\int d^{4}x\,\varrho^{2}[(\partial\theta_{\mathrm{pha}})^{2}-4\pi^{2}\nu_m^{2}]$ — one block, no derivatives of the scale, degenerate in $\varrho$, and that degeneracy is the limit's content. The deletion is Lorentz invariant, and that is the family's theorem: $(\partial_{r_t'}\varrho)^{2}-\lvert\vec\nabla_\Phi\varrho\rvert^{2}$ is the material sector's invariant contraction of one gradient with itself, so the truncation commutes with a boost — unlike the first-order family, where the deleted $\lvert\vec\nabla_\Phi\varrho\rvert^{2}$ is not boost-invariant and the limit is a statement in a chosen frame. What is not deleted matters: the phase's block keeps both material signs, so the truncated action is neither Euclidean nor static.

### 2. The error is the deleted block, of order two

The truncated action differs from the parent by $(\partial\varrho)^{2}$ in the material signs, and each factor of $\partial$ carries one power of the parameter, so the error is of order $\epsilon^{2}$; restoring the block gives the parent's scale equation plus the divergence term the corpus calls the quantum potential, $\Box_\Phi\varrho/\varrho$. The error is a functional of the amplitude alone: the deleted block contains no phase and no potential, so the correction cannot move the phase's equation or the current. It is covariant, because the deleted block is a Lorentz scalar built from the invariant scale's gradient. It is not a bound on any solution: the expansion is asymptotic in $\epsilon$ and is not claimed to converge, so the statement is that the truncated equations hold to order $\epsilon^{2}$ for amplitudes varying on the length $L$. What survives exactly: the transport is unchanged verbatim, because the deleted block contains no phase; the mass shell is exact on the class where the amplitude is constant along the flow; the density and charge are first integrals of the transport; covariance is preserved; and the amplitude's dynamics is what does not survive — any solution whose density varies on the Compton scale is outside the truncated theory.

### 3. Varying the scale gives the mass shell

Because there is no $\partial\varrho$, the scale's variation is algebraic: $2\varrho[(\partial\theta_{\mathrm{pha}})^{2}-4\pi^{2}\nu_m^{2}]=0$, so away from the node $\varrho=0$, $(\partial_{r_t'}\theta_{\mathrm{pha}})^{2}-\lvert\vec\nabla_\Phi\theta_{\mathrm{pha}}\rvert^{2}=4\pi^{2}\nu_m^{2}$, which with $S=\frac{h}{2\pi}\theta_{\mathrm{pha}}$ is $(\partial_{r_t'}S)^{2}-\lvert\vec\nabla_\Phi S\rvert^{2}=m^{2}c^{2}$. On the full action the same variation carries the quantum potential: keeping the block, $2\varrho[(\partial\theta_{\mathrm{pha}})^{2}-4\pi^{2}\nu_m^{2}]-2\Box_\Phi\varrho=0$, which divided by $2\varrho$ is $(\partial\theta_{\mathrm{pha}})^{2}-4\pi^{2}\nu_m^{2}=\Box_\Phi\varrho/\varrho$, the parent's amplitude line. The scale is a Lagrange multiplier and the constraint is the mass shell; a degenerate Lagrangian of this shape has no independent momentum for the scale, and the Legendre transform produces the mass-shell condition as the only constraint.

### 4. There is one constraint, and it is not a fixing condition

The scale loses its momentum: no term of the truncated density carries a time derivative of $\varrho$, so the conjugate momentum vanishes identically. Restoring the block turns the constraint back into an equation, because the quantum potential is exactly the deleted block. The constraint's content is the energy relation tying the amplitude to the phase's gradient and the mass at each instant, so the constraint and the limit's leading result are the same statement. It is not a fixing condition, since the invariance here is global, and it is not a Gauss law, since no connection equation is varied; the phase's transport is untouched by the deletion, and that asymmetry is the point.

### 5. Varying the phase gives the transport, unchanged

The phase's variation is $\partial_{r_t'}(\varrho^{2}\partial_{r_t'}S)-\vec\nabla_\Phi\cdot(\varrho^{2}\vec\nabla_\Phi S)=0$, the parent's transport with the material d'Alembertian's sign; it is identical on the full action because the deleted block has no $\theta_{\mathrm{pha}}$, so no rearrangement is needed. The current follows from the same variation: differentiating $\varrho^{2}(\partial\theta)^{2}$ with respect to $\partial_\imath\theta$ returns $2\varrho^{2}\partial_\imath\theta$. The pair the limit produces is, in the parent's words, relativistic irrotational dust: a pressureless flow along the phase gradient, with the density carried by the flow and the four-velocity normalised to $mc$.

### 6. The currents, and what the variational route adds

The phase's momentum is the density, $\rho=\varrho^{2}\cosh\theta_{\mathrm{rpd}}\to\varrho^{2}$, and the phase's Euler–Lagrange equation is the continuity equation $\partial_{r_t'}\rho+\vec\nabla_\Phi\cdot(\rho\vec v)=0$ with $\vec v$ the transport velocity; the limit does not change the equation, it removes the terms that made $\rho$ differ from $\varrho^{2}$. The charge is the integral of $\rho$ times the coupling where the field is charged, and it carries no mass; the energy is the mass shell's value and carries the mass — a split exact in the parent and surviving here. The deleted term is a gradient of the scale, and a gradient cannot change a charge; it can change the energy's value at a given configuration but not its conservation. What the principle adds: that the deletion is covariant, that the scale's lost dynamics is visible as degeneracy, and that the constraint structure is explicit — the Hamiltonian is the mass shell and the density is a multiplier, the covariant form of the fluid's pressurelessness. What it does not add: the second parameter $\delta=1/(2\pi\nu_mL)$ does not appear in the term count, because both blocks carry two derivatives; deleting the block changes the natural boundary condition on the scale, the full action needing a Neumann datum at the boundary and the truncated one not; and the same rule applied to the sigma-model form would delete the scale's diagonal block of the metric $g_{ab}$ and keep the angular blocks, a truncation that is not performed.

## What the Article Does Not Claim

It does not claim that the error is a bound on any solution: the expansion is asymptotic in $\epsilon$ and not claimed to converge. It does not claim the truncated theory describes varying density on the Compton scale, and it does not claim the amplitude's dynamics survives. It does not claim the second parameter in the term count, and it does not claim the sigma-model truncation. The relativistic Madelung action, the Lagrange-multiplier mass-shell form and the irrotational-dust reading are standard, not new. The restriction is the parent's: the central field is $\theta_{\mathrm{rpd}}=0$ with the rotor a sign, invariant only under a central Hamiltonian.

## Five-Sentence Summary

1. The parent's central action has three blocks — scale kinetic at order two, phase kinetic at order zero, mass at order zero.
2. Deleting the scale's block is Lorentz invariant and leaves a degenerate action with the scale as an auxiliary field.
3. The error is the deleted block at order $\epsilon^{2}$, a functional of the amplitude alone, asymptotic and not a bound; the transport survives verbatim and the mass shell exactly on the constant-amplitude class.
4. Varying the scale gives the mass shell as the sole constraint; varying the phase gives the unchanged transport and its current.
5. The currents split charge from energy as in the parent, and the flow is relativistic irrotational dust.

## One-Sentence Version

The Klein–Gordon non-quantum limit is the parent's action with the scale's kinetic block deleted, which is a Lorentz-invariant deletion of order $\epsilon^{2}$ leaving the scale an auxiliary field whose variation is the mass shell and whose phase variation is the unchanged transport.

## What This Simplification Omits

- The conventions section; the notation table and further reading; the verification section's numerical checks; the summary's restatement of the blocks.

Kept: the claim; the symbol list; the three-block table with orders; the deletion, its covariance and its contrast with the first-order family; the full error discussion including the asymptotic caveat; the scale variation with the quantum-potential comparison; the constraint and its status; the phase variation, current and dust reading; the current split; the adds and non-adds; every non-claim and the domain restriction.
