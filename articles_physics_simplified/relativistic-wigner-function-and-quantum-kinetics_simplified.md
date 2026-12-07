# __The Action-Quantum Expansion of the Wigner Function: The Kinetic Equation and Its Relativistic Bookkeeping (simplified)__

----> <a href="../articles_physics/relativistic-wigner-function-and-quantum-kinetics.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The Wigner element of the scalar field satisfies the exact Moyal-bracket equation $\partial_tW=4\pi\sin\!\bigl(\frac{\Lambda}{4\pi}\bigr)(HW)$ ($\Lambda$ the antisymmetric bidifferential operator below, $H$ the Hamiltonian symbol, $W$ the Wigner element), whose expansion has exactly two load-bearing terms: the classical drift, and a correction at order $\frac{1}{4\pi^{2}}$ that is a third momentum derivative weighted by the third derivative of the potential — the first place the transport equation departs from the classical one, and the first moment it touches is the third, not the density, velocity or pressure.

## The Load-Bearing Ideas

### 1. The exact equation, and the counting that organises its expansion

With $H=\lvert\vec u_p\rvert^{2}/2m+V(\vec u_r)$ ($m$ the mass, $V$ the potential) and symbol $H(r,\vec p)=\lvert\vec p\rvert^{2}/(2m)+V(r)$,

$$
\frac{\partial W}{\partial t}=4\pi\sin\!\Bigl(\frac{\Lambda}{4\pi}\Bigr)(HW),\qquad \Lambda=\overleftarrow{\frac{\partial}{\partial r_{\imath}}}\overrightarrow{\frac{\partial}{\partial p_{\imath}}}-\overleftarrow{\frac{\partial}{\partial p_{\imath}}}\overrightarrow{\frac{\partial}{\partial r_{\imath}}},
$$

all indices low. The sine is what makes the equation exact — it is the whole of the difference between quantum and classical transport — and nothing is dropped in the display; what is dropped later is dropped explicitly and with a stated reason. The counting: each application of $\Lambda$ brings one power of the action quantum, $\frac{1}{2\pi}$, because one of its two derivatives must fall on $W$, which varies on the state's phase-space scale $\delta r\,\delta p\sim\frac{1}{2\pi}$ near the uncertainty limit; so the series is in the smallness of the state relative to the potential's variation scale — the gradient expansion — and not in a numeric small parameter. Hence: the series terminates at finite order for a polynomial potential, and the first correction is not universal — a state spread over a region where the potential is quadratic has no correction at any order.

### 2. The third-order term is an exact identity, not an approximation

From $\sin z=z-z^{3}/6+\cdots$ with $z=\frac{\Lambda}{4\pi}$,

$$
4\pi\sin\!\Bigl(\frac{\Lambda}{4\pi}\Bigr)=\Lambda-\frac{1}{96\pi^{2}}\Lambda^{3}+\mathcal{O}\Bigl(\frac{1}{(2\pi)^{4}}\Bigr).
$$

Checked symbolically, not remembered: applying the bidifferential operator three times to $(H,W)$ with a general symbol $W(r,\vec p)$, only one of the eight ordered terms survives, because every term in which position and momentum derivatives fall on the same side mixes them, and a mixed third derivative of a separable Hamiltonian vanishes:

$$
\Lambda^{3}(H,W)=\frac{\partial^{3}V}{\partial r_{\imath}^{3}}\frac{\partial^{3}W}{\partial p_{\imath}^{3}},
$$

the identity exact rather than leading — a computer-algebra evaluation of the four surviving monomials returns $\Lambda^{3}(H,W)-V'''\partial_{p}^{3}W=0$ as an identity in $W$. The reason is the separability of $H$: a third derivative carrying both a position and a momentum derivative is zero, since position derivatives must fall on $V$ and momentum derivatives on $\lvert\vec p\rvert^{2}/(2m)$. The same argument repeats at every order, giving

$$
4\pi\sin\Bigl(\frac{\Lambda}{4\pi}\Bigr)(H,W)=\Lambda(H,W)-\frac{1}{96\pi^{2}}V'''\frac{\partial^{3}W}{\partial p_{\imath}^{3}}+\frac{1}{30720\pi^{4}}V^{(5)}\frac{\partial^{5}W}{\partial p_{\imath}^{5}}+\mathcal{O}\Bigl(\frac{1}{(2\pi)^{6}}\Bigr),
$$

with the sine's coefficients $\tfrac{1}{3!\,2^{2}}$ and $\tfrac{1}{5!\,2^{4}}$, the fifth-order identity $\Lambda^{5}(H,W)=V^{(5)}\partial_p^{5}W$ checked the same way. So the expansion terminates for a potential whose fifth and higher odd derivatives vanish — a polynomial of degree at most four: a harmonic potential has $V'''=0$ and the classical equation is exact; a quartic has $V'''$ constant and $V^{(5)}=0$ and the one correction is exact; a general potential has every order.

### 3. Zeroth order: the classical drift, and why it is incompressible

$$
\frac{\partial W}{\partial t}+\frac{p_{\imath}}{m}\frac{\partial W}{\partial r_{\imath}}-\frac{\partial V}{\partial r_{\imath}}\frac{\partial W}{\partial p_{\imath}}=0 .
$$

The three terms are one statement written three ways: the rate of change at a fixed phase-space point; the transport by the flow velocity $\vec p/m$; the change produced by the force — their sum being zero says the density at a point moving with the flow does not change: a collisionless fluid's phase-space flow is incompressible. Why, in one line: the phase-space velocity $(\vec p/m,-\vec\nabla_\Phi V)$ has divergence $\partial_{\imath}(p_{\imath}/m)+\partial(-\partial_{\imath}V)/\partial p_{\imath}=0$, since the first term has no $r_{\imath}$ and the second no $p_{\imath}$ — Liouville's theorem is not an extra assumption but the observation that the drift vector field is divergenceless, which the flat phase-space metric with all coefficients $+1$ makes manifest.

The characteristics are the worldlines, $dr_{\imath}/dt=p_{\imath}/m$, $dp_{\imath}/dt=-\partial V/\partial r_{\imath}$ — Newton's equations; in the corpus's letters $v_{\Phi,k}=p_{\Phi,k}/m$. A Wigner element supported on a single characteristic is the phase-space image of a fluid element, and the fluid's velocity field is the projection of the characteristic's velocity; supported on a *family*, the projection has vorticity unless the family is a gradient family — the scalar/spinor distinction of the spin-half-fluid article, made visible: two elements with the same density and mean velocity but different velocity spreads have different projected vorticity.

The letters: since $r'_t$ is a length and the temporal derivative acts through the material sector's imaginary direction, the time derivative is $c\,\partial/\partial r'_t$ ($c$ the speed of light), so

$$
c\,\frac{\partial W}{\partial r'_t}+\frac{p_{\imath}}{m}\frac{\partial W}{\partial r_{\imath}}-\frac{\partial V}{\partial r_{\imath}}\frac{\partial W}{\partial p_{\imath}}=0,
$$

the same rule that gives $E=-c\,\partial S_{\tilde\Xi}/\partial r'_t$; a reader who writes $\partial/\partial r'_t$ without the $c$ has a dimensionally inconsistent equation and a drift speed off by that factor. This is the single place where the corpus's units bite in this article.

### 4. The order-$\frac{1}{4\pi^{2}}$ term: what it does and what it cannot touch

$$
\frac{\partial W}{\partial t}+\frac{p_{\imath}}{m}\frac{\partial W}{\partial r_{\imath}}-\frac{\partial V}{\partial r_{\imath}}\frac{\partial W}{\partial p_{\imath}}=-\frac{1}{96\pi^{2}}\frac{\partial^{3}V}{\partial r_{\imath}^{3}}\frac{\partial^{3}W}{\partial p_{\imath}^{3}}+\mathcal{O}\Bigl(\frac{1}{(2\pi)^{4}}\Bigr).
$$

Three readings, in increasing order of interpretation: it is a third momentum derivative, so it is a *spreading* term — it redistributes density among momenta without creating or destroying any; it is weighted by $V'''$, so it vanishes wherever the potential is locally quadratic; it is the phase-space form of the quantum force — the Bohm force $-\vec\nabla_\Phi Q_{\mathrm{qnt}}$ ($Q_{\mathrm{qnt}}$ the quantum potential) and this term are the same $\frac{1}{4\pi^{2}}$ seen on the shell and off it, stated as an interpretation, the mapping being a computation this article does not carry out.

Because it is a total momentum derivative, its moments vanish identically on a distribution falling off at large momentum:

| moment | value of $\int d^{3}p\,p_{\imath}^{\,n}\,\partial_{p}^{3}W$ |
|---|---|
| $n=0$ | $0$ |
| $n=1$ | $0$ |
| $n=2$ | $0$ |
| $n=3$ | $-6\rho_{\mathrm{num}}$ |

So the zeroth, first and second moments of the equation are exactly the classical ones, at this order and every higher one, and the continuity equation is exact, not approximate: $c\,\partial\rho_{\mathrm{num}}/\partial r'_t+\partial j_{\imath}/\partial r_{\imath}=0$ with $\rho_{\mathrm{num}}=\int d^{3}p\,W$, $j_{\imath}=\int d^{3}p\,(p_{\imath}/m)W$; the same holds of momentum balance and pressure. The first moment that does not vanish is the third, which acquires $+\tfrac{h^{2}}{16\pi^{2}}V'''\rho_{\mathrm{num}}$. This is where the correction enters the fluid hierarchy: not in density, velocity or pressure, but in the heat-flow-type moment — the first the ideal fluid does not carry. A description truncated at the pressure is blind to it; one that keeps the heat flow is not.

Exactness for a quadratic potential: with $V=\tfrac12m\omega^{2}r_{\imath}^{2}$ the third derivative is zero and every higher term vanishes too, so the classical drift equation is the exact quantum equation — visible without expansion in the oscillator ground state

$$
W_0(r,\vec p)=2\exp\!\Bigl(-2\pi m\omega\,r_{\imath}^{2}-\frac{2\pi p_{\imath}^{2}}{m\omega}\Bigr),
$$

whose variances are $\sigma^{2}=\frac{1}{4\pi m\omega}$, $\sigma_{p}^{2}=m\omega\frac{1}{4\pi}$, and whose drift terms cancel identically because the two coefficients are $-4\pi p_{\imath}\omega r_{\imath}$ and $+4\pi p_{\imath}\omega r_{\imath}$ — in the units of the check, $\sigma^{2}=\sigma_{p}^{2}=\frac{1}{4\pi}$, $1/(m\sigma^{2})=4\pi$ and $m\omega^{2}/\sigma_{p}^{2}=4\pi$. A factor of two anywhere in the drift display would leave $2$ against $1$ or $2$ against $4$, and the residual would be a non-zero multiple of $W_0$.

### 5. The two $\frac{1}{4\pi^{2}}$'s are one fact

This is the article's central observation. The Wigner element is defined off the mass shell, and the states populate a shell whose width is the quantum potential; the polar form modifies it to $E^{2}/c^{2}-\lvert\vec p\rvert^{2}=m^{2}c^{2}+2mQ_{\mathrm{qnt}}$ with $Q_{\mathrm{qnt}}=-\frac{1}{8\pi^{2}\nu_m}\frac{\Box_\Phi\lVert\tilde\Xi\rVert}{\lVert\tilde\Xi\rVert}$ ($\nu_m$ the mass frequency, $\Box_\Phi$ the spatial Laplacian), so the shell's width is itself of order $\frac{1}{4\pi^{2}}$. The kinetic correction and the shell broadening are therefore two readings of one fact: the state is not a point in phase space — the on-shell reading says the energy at momentum $\vec p$ differs from the classical value by $Q_{\mathrm{qnt}}$, the off-shell reading says the density is not supported on the classical shell. The equation-of-state article uses the first for the pressure and this one the second for transport; the two must agree, and they do: in equilibrium the distribution depends on momentum only through $E$, and the correction's odd moments integrate to zero over a symmetric distribution — so the equilibrium heat flow is zero, as it must be, and no spurious equilibrium current appears.

### 6. Relativistic bookkeeping, and what the correction is not

Relativistically the drift is the contraction of the flow element with the gradient, and the shell is a constraint on the support rather than an equation:

$$
p_{\Phi,\jmath}\frac{\partial W}{\partial R_{\jmath}}=\frac{E}{c}\frac{\partial W}{\partial r'_t}+p_{\Phi,k}\frac{\partial W}{\partial r_{\imath}},\qquad p_{\Phi,t}\frac{\partial}{\partial R_t}=\frac{iE}{c}\Bigl(-i\frac{\partial}{\partial r'_t}\Bigr)=\frac{E}{c}\frac{\partial}{\partial r'_t},
$$

no component raised; the two factors of the temporal term are separately imaginary and their product real — the two $i$'s cancel, which is why a drift built from two imaginary objects is a real equation; at rest this is $mc\,\partial/\partial r'_t=m\,\partial/\partial t$ since $r'_t=ct$. A reader who writes $p_{\Phi,t}c\,\partial/\partial r'_t$ keeps one $i$, makes the drift imaginary, and puts the $c$ in the wrong place — the cancellation is in the derivative's temporal slot, not in the coefficient. The shell enters as the constraint $p_{\Phi,\jmath}p_{\Phi,\jmath}+m^{2}c^{2}+2mQ_{\mathrm{qnt}}=0$: a constraint that fixes the shell plus a transport equation that moves the distribution along it — the relativistic pair; and since the shell ties energy to momentum, $p_{\Phi,t}=imc\sqrt{1+\lvert\vec p\rvert^{2}/(m^{2}c^{2})+2Q_{\mathrm{qnt}}/(mc^{2})}$, whose small-momentum expansion reproduces the non-relativistic drift as first correction and the quantum potential's temporal contribution as second — the same expansion read on the shell instead of off it.

Temperature: nothing in the free equation knows about temperature; it enters through the state, as the boundary condition selecting the thermal solution (the KMS condition), not in the operator — the drift and the correction are the same at every temperature.

Three things the term is not. Not a collision term: a collision term is an integral operator from the self-energy, changes the particle number in a phase-space cell and drives to equilibrium; this is a third-order differential operator that conserves number, momentum and energy exactly and is present in the *free* equation with no interaction and no bath — and since a collision term is the only place entropy production can enter, the entropy of a collisionless quantum fluid is conserved at this order, not increased. Not the whole quantum correction to transport: it is the leading gradient term of the free equation; collision-width, off-shell self-energy and action-quantum corrections to the collision integral belong to the Kadanoff–Baym structure — this is the "quantum Vlasov" correction, the one surviving when the collision integral is switched off. Not a thermal pressure: it redistributes momentum at fixed particle number, while a thermal pressure does work at fixed entropy and changes the density — same dimensions, different symmetries.

## What the Article Does Not Claim

- It does not derive the Bohm force from the kinetic equation: the identification with $-\vec\nabla_\Phi Q_{\mathrm{qnt}}$ is a reading, related by the third moment and beyond since the lower ones vanish.
- It does not claim the correction suffices for a quantum kinetic theory of an interacting system, or that the gradient expansion is correct at all densities and couplings: with a finite collision rate the gradient and collision-width expansions compete.
- It does not claim nonzero entropy production for a collisionless quantum fluid — it is zero at this order, with production living in the collision term.
- It is not a fully relativistic Wigner equation: the expansion is taken on the non-relativistic reduction's Hamiltonian, filling the scalar column with no internal index; what is relativistic is the bookkeeping of the drift, and the corpus's relativistic version is the shell constraint, not a closed equation.
- The free equation is the collisionless limit of the Kadanoff–Baym kinetic equation — not a truncation of the formalism but a choice inside it.

## Five-Sentence Summary

1. The Wigner element obeys the exact Moyal-bracket equation, and for a Hamiltonian at most quadratic in momentum its third-order term is exactly $V'''\partial_p^{3}W$, so at order $\frac{1}{4\pi^{2}}$ the expansion is exact.
2. At order zero the equation is the classical drift along the flow, incompressible because the drift field is divergenceless, with the temporal derivative carrying the factor $c$ that the length coordinate $r'_t$ requires.
3. The correction $-\frac{1}{96\pi^{2}}V'''\partial_p^{3}W$ is a total momentum derivative, so the zeroth, first and second moments are untouched, the continuity equation is exact, and its third moment $-6\rho_{\mathrm{num}}$ places the quantum correction in the heat flow.
4. It vanishes for a quadratic potential, so the classical equation is exactly the quantum one there, checked on the oscillator ground state where the drift coefficients cancel to give $2$ against $2$.
5. The $\frac{1}{4\pi^{2}}$ of the kinetic correction and that of the shell broadening by $Q_{\mathrm{qnt}}$ are one fact — the state is not a point in phase space — and because the term is not a collision term the collisionless entropy is conserved rather than produced.

## One-Sentence Version

The Wigner element's exact Moyal equation expands into a classical incompressible drift plus one order-$\frac{1}{4\pi^{2}}$ term that is a total momentum derivative, so it leaves the density, velocity and pressure untouched while entering the third moment, vanishes for a quadratic potential, and is the same $\frac{1}{4\pi^{2}}$ that broadens the mass shell.

## What This Simplification Omits

- The introduction's division of labour with the Schwinger–Keldysh article, the full parametric derivation of the surviving monomials, the shell-expansion algebra beyond its leading terms, the Kadanoff–Baym comparison table, and the summary, notation table and further reading.

Kept: the exact equation with its counting; the third- and fifth-order identities with the termination statement; the drift with incompressibility, characteristics, vorticity remark and the $c$ rule; the correction with its three readings, the moment table, the continuity exactness, the third-moment value and the oscillator check with its numbers; the identity of the two $\frac{1}{4\pi^{2}}$'s with the equilibrium consistency; the relativistic contraction with the $i$-cancellation and the shell constraint; the temperature statement; all three "not" qualifications; and every "not claimed" item.
