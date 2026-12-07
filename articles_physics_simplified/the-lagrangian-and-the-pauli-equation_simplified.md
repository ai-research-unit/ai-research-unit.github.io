# __The Lagrangian and the Pauli Equation (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-pauli-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** Expanding the Dirac field about its rest phase, $\tilde\Xi=e^{-ik_m r_t'}\tilde\chi$, keeping terms to first order in $1/m$ and eliminating the small component leaves the Schrödinger action plus the magnetic term $-\frac{q}{m}\vec S\cdot\vec B$ with $\vec S=\frac{1}{4\pi}\vec n_{\mathrm{rot}}$ — and $g=2$ is not a parameter of that limit but a ratio the derivation fixes.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with $e_t=1$ and $\vec e_\imath^{2}=-e_t$; $\tilde\Xi$ the Dirac field, $\tilde\chi$ the residual field on the slow scale $r_t'$ with $\tilde\Xi=e^{-ik_m r_t'}\tilde\chi$, $k_m=2\pi\nu_m$ and $\nu_m=mc$; $q$ the charge, $A_t$ the scalar potential, $\vec A$ the vector potential; $\tilde\nabla_{\mathrm{mech},\Phi}=\tilde\nabla_\Phi-2\pi iq\vec A$ the mechanical gradient; $\vec S=\frac{1}{4\pi}\vec n_{\mathrm{rot}}$ the spin with direction $\vec n_{\mathrm{rot}}$; $\mathrm{Sc}$ the scalar part; $\vec B$ the magnetic field; $g$ the moment ratio; $\rho_{\mathrm{num}}$ the number density, $\vec j$ the current, $\vec v$ the velocity, $S$ the phase.

## The Load-Bearing Ideas

### 1. The action, and the two computations behind it

$S_{\mathrm{Pauli}}=\int d^{4}r\{\mathrm{Sc}[\tilde\chi^{*}(i\frac{1}{2\pi}\partial_{r_t'}-qA_t)\tilde\chi]-\frac{c}{8\pi^{2}\nu_m}\mathrm{Sc}[(\tilde\nabla_{\mathrm{mech},\Phi}\tilde\chi)^{*}\tilde\nabla_{\mathrm{mech},\Phi}\tilde\chi]-\frac{q}{m}\mathrm{Sc}[\tilde\chi^{*}\vec S\cdot\vec B\tilde\chi]\}$. First computation, the kinetic term: the cross term between the rest phase and the slow derivative is $-ik_m\mathrm{Sc}[\tilde\chi^{*}\partial_{r_t'}\tilde\chi]$ and the mass term contributes $+\nu_m^{2}\mathrm{Sc}[\tilde\chi^{*}\tilde\chi]$, the two combining to the first-order time term. Second computation, the moment: the spatial part of the covariant derivative does not commute with the fixed spin direction — it is a rotation of $\vec n_{\mathrm{rot}}$ as well as a translation of the field — and the commutator produces the magnetic term. No other term appears, because the elimination is exact to the order kept: the Dirac action has one derivative and one mass, so it has nothing else to give.

### 2. The error is order $1/m$ and not uniform

The dropped second time derivative is $\frac{1}{8\pi^{2}mc^{2}}\partial^{2}_{r_t'^{2}}\tilde\chi$ in energy units, small when the kinetic energy is small against $mc^{2}$. The cost, in three items: the negative-energy branch is discarded, so pair creation is out of reach; the field is fixed, so radiation is out of reach; and the spin's dynamics is reduced to precession. Stating the truncation rather than hiding it is deliberate: the dropped term is displayed with its coefficient, and the claim that it is small is the claim that the state's energy is small.

### 3. The variation gives the Pauli equation, and no connection equation

Varying $\tilde\chi^{*}$ gives $i\frac{1}{2\pi}\partial_{r_t'}\tilde\chi=[-\frac{c}{8\pi^{2}\nu_m}(\tilde\nabla_{\mathrm{mech},\Phi})^{2}+qA_t-\frac{q}{m}\vec S\cdot\vec B]\tilde\chi$, the Schrödinger equation with the spin term added, and varying $\tilde\chi$ gives its conjugate. The first-order structure is inherited: the action is first order in $\partial_{r_t'}\tilde\chi$, so the conjugate momentum is $\tilde\chi^{*}$ and no second time derivative appears; the spatial integration by parts gives the usual surface term, killed by compact support, and the spin term contributes none. It does not give the connection's equation: the field is fixed in this limit, so the current computed below sources nothing here.

### 4. No Gauss law, and a value is not a constraint

The connection does not vary, so no constraint arrives from it — the sharp difference from the electrodynamics article, where varying the same coupling produces the identity and the Gauss law. The spinor's first-order form is a constraint pair, since the density carries one time derivative and the momentum conjugate to $\tilde\chi$ is its own adjoint. What the action imposes is a coefficient and not a restriction: the $g=2$ strength is the ratio the spin term's coefficient bears to the kinetic one, read off the display, and a value changes the equation and leaves the solution space open.

### 5. Why $g=2$ is not free

The moment's coefficient is the ratio of the spin current to the mass current, and both come from the same Dirac kinetic term, so the limit cannot have a free $g$: it has $g=2$ or it is not the limit. The hand check: the spin current of the Dirac companion is $\vec p_{\mathrm{spin}}=-\frac{1}{2\pi}c\rho_{\mathrm{chg}}\beta\vec n_{\mathrm{rot}}$, whose non-relativistic value is $-\rho_{\mathrm{num}}\vec S$ up to the charge factor. This forbids adding $\frac{g-2}{2}\frac{q}{m}\vec S\cdot\vec B$ to this action and calling the result a limit: the result would be a different theory, the one an anomalous moment would need, and the corpus does not have it.

### 6. The currents

The global phase is a symmetry of the limit and its current is the parent's bilinear, $\rho_{\mathrm{num}}=\mathrm{Sc}(\tilde\chi^{*}\tilde\chi)$, $\vec j=\rho_{\mathrm{num}}\vec v$ with $\vec v=(\vec\nabla_\Phi S-q\vec A)/m$; the spin term contributes nothing, being a function of $\vec B$ and the spin direction with no derivative of the field. The spin is not transported as a separate current here: the rotor's dynamics is reduced to an algebraic dependence, and the spin precesses under $\frac{q}{m}\vec S\cdot\vec B$ without a conservation law of its own. The energy density is the Schrödinger one plus the spin term's contribution $-\frac{q}{m}\vec S\cdot\vec B$ with the sign of the display; its positivity is not automatic, since the spin term can be negative and the bound is the parent's. The charge's sign is $q$'s, while the moment's sign is the product of $q$'s sign and the spin's orientation — the reason a spin-up and a spin-down electron have opposite magnetic moments.

### 7. Foldy–Wouthuysen is the odd part divided by the mass

Splitting the Hamiltonian into even and odd parts, the generator that removes the odd part at first order is $S=-iO/2m$: **the odd part divided by twice the mass**. The split is not a matrix trick but **the algebra's parity grading**, and the expansion converges in $1/m$ because each order applies the same split to the new odd part.

## What the Article Does Not Claim

It is not a derivation of the anomalous moment, which needs the quantised theory; it is not a discussion of the fine structure, the Darwin term or the spin-orbit coupling, all of order $1/m^{2}$ and unreachable from an action written to order $1/m$; and it is not a replacement for the polar companion. It does not decide the rest frame: the expansion about $e^{-ik_m r_t'}\tilde\chi$ is a choice of chart the action does not supply. It does not build the bracket, and it does not claim the spinor is unconstrained — the first-order pair is a constraint. It claims no Gauss law, and it does not claim the number $g=2$ as new: the Dirac equation already fixes it.

## Five-Sentence Summary

1. Expanding the Dirac field about its rest phase and keeping first order in $1/m$ with the small component eliminated gives the Pauli action.
2. The kinetic term comes from the rest-phase cross term and the mass term, and the magnetic term from the covariant derivative's failure to commute with the fixed spin direction.
3. The error is order $1/m$, with pair creation, radiation and full spin dynamics all lost.
4. The variation gives the Pauli equation and no connection equation, because the field is fixed.
5. The $g=2$ coefficient is a ratio of spin to mass current fixed by the same kinetic term, not a free parameter.

## One-Sentence Version

The Pauli action is the Dirac action expanded to first order in $1/m$ in the rest frame, giving Schrödinger plus the magnetic term with $g=2$ fixed by the shared kinetic term rather than chosen.

## What This Simplification Omits

- The conventions section; the notation table and further reading; the fuller derivation of the two computations and the discussion of Takabayasi-style multipliers.

Kept: the claim; the symbol list; the full action and both computations; the $1/m$ error with its coefficient and three costs; the variation and the absent connection equation; the constraint discussion and the value-not-constraint point; the $g=2$ argument with the spin current; the three currents and the sign remark; every non-claim.
