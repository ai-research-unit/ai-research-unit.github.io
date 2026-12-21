# __The Lagrangian and the Dirac Equation in the Non-Quantum Limit (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-dirac-equation-in-the-non-quantum-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The Dirac action is already first order in every velocity, so there is no kinetic term to delete: the non-quantum limit in this family removes nothing, and what it says is that the three vanishing momenta are the order-zero constraints while the flow $\Omega\dot q=\mathrm{d}U$ is the order-one transport — an exact limit with no truncation error, because there is no truncation.

**Symbols:** the action $S=\int dt'\{\frac{1}{2\pi}\varrho^{2}[\cosh\theta_{\mathrm{rap}}\,d\theta_{\mathrm{pha}}-\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rot}}\cdot(\tilde u_{\mathrm r}^{-1}d\tilde u_{\mathrm r})]-U\}$ with potential $U=\frac{1}{2\pi}\,2\pi\nu_m\varrho^{2}\mathcal V$; $\varrho$ the scale, $\theta_{\mathrm{pha}}$ the phase, $\theta_{\mathrm{rap}}$ the rapidity; $\vec u_{\mathrm{rot}}$ and $\tilde u_{\mathrm r}$ the rotation axis and rotor; $\mathcal V$ a function of the boost, the rotor and the fixed direction; $q$ the eight coordinates $(\varrho,\theta_{\mathrm{pha}},\theta_{\mathrm{rap}},\text{two angles of }\vec u_{\mathrm b},\text{three of }\tilde u_{\mathrm r})$; $A_x(q)$ the one-form; $\Omega=dA$ the closed, degenerate two-form; $\Pi_\pm$ the chirality projectors, $\tilde\Xi_L,\tilde\Xi_R$ the chiral halves; $\mathrm{Sc}$ the scalar part; $\nu_m=m$.

## The Load-Bearing Ideas

### 1. No kinetic term exists to delete

The action is a one-form plus a potential: the bracket is the phase's momentum plus the spin's — its first term the phase rate weighted by $\cosh\theta_{\mathrm{rap}}=\gamma$, its second the rotor's body angular velocity weighted by $\sinh\theta_{\mathrm{rap}}$ — and the scale enters as $\varrho^{2}$ in both terms and never with its own derivative. In the Klein–Gordon and Proca families the limit deletes the scale's kinetic term and changes one Euler–Lagrange equation; here no such term exists, so the limit deletes nothing.

### 2. Three momenta vanish, and that is the constraint content

Every velocity enters linearly, so $\mathcal L=A_x(q)\dot q_{x}-U(q)$, and $p_x=A_x(q)$ gives $p_{\theta_{\mathrm{pha}}}=\frac{1}{2\pi}\varrho^{2}\cosh\theta_{\mathrm{rap}}$, $p_{\tilde u_{\mathrm r}}=-\frac{1}{2\pi}\varrho^{2}\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rot}}$ and $p_\varrho=p_{\theta_{\mathrm{rap}}}=p_{\vec u_{\mathrm b}}=0$. Three momenta vanish and the Hessian vanishes for all eight: the first is the constraint content, the second is why the equations are first order in the coordinates and not in their rates. The flow is $\Omega_{xy}\dot q_{y}=\partial_xU$ with $\Omega=dA$ closed because $d^{2}=0$ and degenerate for the same reason the Hessian is — eight first-order equations.

### 3. The limit is exact, hence vacuous as an approximation

No truncation error, because no truncation: the difference between the parent action and the limit's is zero, and so is the difference between their equations. A zero error means the limit is exact, and an exact limit carries no information about the small parameter, so it cannot be used to justify dropping anything; every later approximation belongs to another article. The exactness is bought by the limit being vacuous as an approximation: it is a reading of an exact structure rather than a controlled approximation, and the Dirac family's classical appearance is a property of its order count from the start. What the limit assigns: the vanishing momenta as three algebraic conditions at order $0$, the flow as eight first-order transport equations at order $1$, and products of two flow equations — the amplitude's curvature with the frame's — at order $2$. A variational principle on a first-order action cannot produce a second-derivative term, which is why no quantum potential appears.

### 4. The variation, and the one constraint

Varying gives $\delta S=\int dt'[(A_x\dot q_{x}-U)_{,y}\delta q_{y}-\frac{d}{dt'}(A_y\delta q_{y})]$, the second term a total derivative contributing only a boundary term, so the bracket's vanishing with $\Omega=dA$ gives $p_y=A_y(q)$ and $\Omega_{yx}\dot q_{x}=\partial_yU$. Because the action is linear in every rate, $\partial^{2}S/\partial\dot q_{x}\partial\dot q_{y}=0$ identically and the Legendre transform is not invertible — the same fact as the vanishing momenta. A momentum that vanishes everywhere is a primary constraint, and it is the whole constraint content: $p_r=0$ says the scale is not a dynamical variable, its equation being the mass shell once $\mathcal V$ is evaluated on the constraint surface, while $p_{\theta_{\mathrm{rap}}}=0$ and $p_{\vec u_{\mathrm b}}=0$ are the frame's conditions. The mass term breaks the local invariance of the field it multiplies, so the constraint generates no transformation; it pairs with the inherited redundant direction and the count of degrees falls by one pair.

### 5. The mass term needs a direction, and that direction is the polarisation

With $\tilde\Xi_L=\tilde\Xi\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Xi_R=\tilde\Xi\tilde\Pi_{\mathrm{id},--}$, $\mathrm{Sc}[\tilde\Xi_L^{*}\tilde\Xi_R]=\mathrm{Sc}[\tilde\Pi_{\mathrm{id},++}\tilde\Xi^{*}\tilde\Xi\tilde\Pi_{\mathrm{id},--}]=\mathrm{Sc}[\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}\tilde\Xi^{*}\tilde\Xi]=0$, using $\tilde\Pi_{\mathrm{id},++}^{*}=\tilde\Pi_{\mathrm{id},++}$, cyclicity and $\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0$. Right multiplication by $i\vec v$ with $\vec v$ a fixed unit spatial direction reverses the value, since $\vec v\vec e_z=-\vec e_z\vec v$ for $\vec v\perp\vec e_z$, so $\mathrm{Sc}[\tilde\Xi_L^{*}\tilde\Xi_R i\vec v]\ne0$ for $\vec v\perp\vec e_z$. The direction is the spin axis's own frame direction, so the mass term and the spin's axis are one object in this action: the polarisation the companion's order zero fixes is not an extra assumption but what the mass term requires.

### 6. The Noether currents

The phase rotation is a symmetry and its conserved quantity is the momentum the one-form carries, $p_{\theta_{\mathrm{pha}}}=\frac{1}{2\pi}\varrho^{2}\cosh\theta_{\mathrm{rap}}$; division by $\frac{1}{2\pi}$ gives the density. The rotor's momentum is $-\frac{1}{2\pi}\varrho^{2}\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rot}}$, a vector along the boost axis weighted by the rapidity, whose conservation says the spin direction is transported with the frame. The Legendre transform of a first-order action is $E=U$, because $p\dot q=A\dot q$ cancels the kinetic term, so the energy of a configuration is the mass term evaluated on it.

## What the Article Does Not Claim

It does not claim that the action truncates, because it does not, and it does not claim that a quantum potential emerges from the action, because there is none to emerge. It does not build the Dirac bracket and does not assert a Gauss law: the connection is fixed in this limit, so no constraint arrives from its equation. It offers no accuracy estimate: with nothing discarded there is nothing to size, and the equation route's statement that corrections are order $\epsilon$ has no variational counterpart. It does not resolve the orbit of the parametrisation: the first-order Lagrangian is degenerate, so the velocities are not determined by the momenta, and whether that freedom is the symmetry group is left as a question. The word exists where $N(\tilde\Xi)\ne0$, and the limit is defined on that domain.

## Five-Sentence Summary

1. The Dirac action is a one-form plus a potential, linear in every velocity, with no scale-kinetic term to delete.
2. Three momenta vanish identically, making them the primary constraints, while the flow gives eight first-order transport equations.
3. The limit therefore has zero truncation error and is a reading of an exact structure rather than an approximation.
4. The mass term needs a direction, fixing the spin axis as the polarisation rather than assuming it.
5. The Noether currents are the phase momentum, the rotor momentum and the energy $E=U$.

## One-Sentence Version

The Dirac family's non-quantum limit deletes nothing and is therefore exact: it reads the three vanishing momenta as order-zero constraints and the first-order flow as the transport, with the mass term itself fixing the spin direction.

## What This Simplification Omits

- The conventions section; the notation table and further reading; the detailed verification notes; the discussion of Takabayasi multipliers and the parent's printing of three equations.

Kept: the claim; the symbol list; the one-form structure; the three vanishing momenta and the Hessian; the zero-error argument and the order assignment; the variation, the primary constraint and its status; the chirality operator trace and the direction reversal; all three Noether quantities; every non-claim and the domain restriction.
