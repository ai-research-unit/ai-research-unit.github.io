# __The Classical Spin-Half Fluid: Continuity, the Lorentz Force and the BMT Spin Transport (simplified)__

----> <a href="../articles_physics/the-classical-spin-half-fluid-continuity-the-lorentz-force-and-the-bmt-spin-transport.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Dirac wave's non-quantum limit is a fluid with density $\rho=\tilde\Xi^{\dagger}\tilde\Xi$, current $\tilde J=\rho\tilde V$, continuity $\partial_{\imath}(\rho V_{\imath})=0$, the Lorentz force and BMT precession — the Takabayasi fluid with the order-two terms dropped, the density, current and spin being exact and untouched by the limit.

**Symbols:** $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ with $\varrho>0$; $\rho_{\mathrm{num}}=\varrho^{2}$ the density, $\rho_{\mathrm{chg}}=\gamma\rho_{\mathrm{num}}$, $\gamma=\cosh\theta_{\mathrm{rap}}$, the charge density; $\tilde V_\Phi=i\tilde U_{\Psi,\mathrm b}^{-2}$ the four-velocity with norm $-1$; $\tilde S_\Psi=\rho_{\mathrm{num}}\frac{1}{4\pi}i\vec u_s$ with $\vec u_s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$ the spin direction, and $S_0$ the classical band's spin magnitude; $q$ the charge, $m$ the mass, $F_{\imath\jmath}$ the field strength, $B=\sum_{k,\jmath}S_kF_{k\jmath}V_{\jmath}$; $\tau$ proper time with $\mathrm{D}/\mathrm{d}\tau=V_{\jmath}\partial_{\jmath}$; $g$ the gyromagnetic factor; $T_{\imath\jmath}$ the stress, $p$ the pressure, $\epsilon$ the energy density, $L$ the Lagrangian density, $\Omega=\rho_{\mathrm{num}}\cos\theta_{\mathrm{pha}}$, $\digamma_{\mathrm{qnt}}$ the quantum potential.

## The Load-Bearing Ideas

### 1. Three bilinears, exact and un-rescaled

The density is $\rho_{\mathrm{num}}=\varrho^{2}$, and the current and spin are $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi$ with $\tilde V_\Phi=i\tilde U_{\Psi,\mathrm b}^{-2}$, and $\tilde S_\Psi=\rho_{\mathrm{num}}\frac{1}{4\pi}i\vec u_s$ with $\vec u_s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$: the current is the density times the four-velocity and the spin is the density times the rotated axis. Both are exact in the parent and the limit does not rescale either — the first inheritance. The magnitude $h/4\pi$ is the Dirac field's value; in the classical band it is a parameter $S_0$, used below where the parent writes $h/4\pi$. The density's bracket is the phase's and the spin's the rotor's; the two are independent, which is why the fluid has a continuity equation and a precession equation and no equation mixing them.

### 2. Continuity is exact and spin-independent

The phase's equation is the current's conservation, $\partial_{\imath}(\rho_{\mathrm{num}}V_{\imath})=0$ equivalent to $\partial_t\rho_{\mathrm{chg}}+\vec\nabla\cdot(\rho_{\mathrm{chg}}\vec v)=0$ with $\vec v$ the boost's three-velocity. It is exact and spin-independent: the spin's bracket is real-vector and the phase's central imaginary, so a variation of the rotor cannot enter. The velocity is a unit timelike element and not a gradient: $\tilde V_\Phi=i\tilde U_{\Psi,\mathrm b}^{-2}$ has norm $-1$ exactly, and the density cancels out of it, so the flow is the frame's. There is no separate marker density: the Dirac density is the conserved density and the charge density its time component, and the charge's sign is the energy's sign.

### 3. The velocity transport is the Lorentz force

The order-one part of the guidance equation is $m\frac{\mathrm{D}V_{\imath}}{\mathrm{d}\tau}=qF_{\imath\jmath}V_{\jmath}$ with $\frac{\mathrm{D}}{\mathrm{d}\tau}=V_{\jmath}\partial_{\jmath}$, the spin's contribution absent at this order: the free flow is geodesic, the charged flow the Lorentz force. The force is transverse to the flow, since $F_{\imath\jmath}$ is antisymmetric and $V$ the contraction, so the acceleration changes the direction and not the norm — the velocity stays a unit element. What is dropped is one term and it is the whole of the quantum potential: the polar fluid's Euler equation carries $-\partial_{\imath} \digamma_{\mathrm{qnt}}/m$ with $\digamma_{\mathrm{qnt}}=-(h^{2}/4\pi^{2})\Box_\Phi\varrho/(2m\varrho)$, absent here, which is the only difference between this Euler equation and the polar one.

### 4. The spin transport is BMT

The rotor's order-one equation is $\frac{dS_{\imath}}{d\tau}=\frac{q}{m}[\frac{g}{2}\sum_{\jmath} F_{\imath\jmath}S_{\jmath}-(\frac{g}{2}-1)V_{\imath} B]$ with $B=\sum_{k,\jmath}S_kF_{k\jmath}V_{\jmath}$. The two coefficients are fixed by two requirements: orthogonality $\langle\tilde S,\tilde V\rangle=0$ must be preserved, giving $\alpha+\beta=1$, and the rest-frame equation must be the gyromagnetic torque, giving $\alpha=g/2$. For $g=2$ the second term vanishes and the spin is transported exactly as the velocity; for $g\ne2$ the second term is Thomas precession's anomalous part; the spin is Fermi–Walker transported and the torque is the field's. The density multiplies both sides and cancels, so the spin direction obeys the same equation at every density — which is why the spin transport is a rotor equation and not a continuity equation. The spin current is density times velocity times spin; its divergence is the torque, and its conservation is not implied by the current's, because the spin is orthogonal to the flow and the current is along it.

### 5. What the coupling can reach

The word has four factors and its logarithmic derivative splits into **four brackets of four irreducible types**: real central (the density), central imaginary (the phase, hence the momentum), Hermitian (the boost, hence the rapidity and axis), and real vector part (the rotor, hence the spin direction). Minimal coupling adds one **central** element, and a central element is a combination of the first two types only; multiplying by it preserves type. So the connection reaches the phase and the boost and **cannot reach the density or the rotor**. *The reach of a coupling is fixed by types, not by its size.*

Four consequences, one each: (i) **a force and no direct torque** — a torque would need the rotor bracket, and the magnetic moment is not a rotor rotation in this chart; (ii) **the spin direction is coupling-blind**, so its kinematics is exact and invariant; (iii) every observed precession is the rotor's own rate **composed** with the frame's transport — Thomas precession, not a torque; (iv) **no abelian coupling can close the fluid**, because the missing closure is a statement about brackets the connection cannot write in, and a longer equation in the reachable brackets cannot constrain the unreachable ones.

**The negative result is informative.** A fluid whose closure could be bought with a coupling would be a fluid whose degrees of freedom were not its own. This one's are. And it does **not** say spin never precesses: the BMT term and the anomalous moment are non-central insertions added precisely because they can write where minimal coupling cannot — their being additions is the structural fact.

### 6. The stress, and the pressure that is not barotropic

The Dirac stress is $T_{\imath\jmath}=\frac{1}{2\pi}\mathrm{Re}\,\mathrm{Sc}(\tilde\Xi^{*}\mathbf{g}_{\imath}\partial_{\jmath}\tilde\Xi)-\eta_{\imath\jmath}L$ with $p=\frac13\sum_{\imath} T_{\imath\imath}$; the trace is the mass term, $\sum_{\imath}\varepsilon_{\imath} T_{\imath\imath}=m\Omega$ with $\Omega=\rho_{\mathrm{num}}\cos\theta_{\mathrm{pha}}$, so the stress is not traceless and the violation is the mass, exactly as in the classical spin-one fluid. $p=\frac13(\epsilon-m\Omega)$ fixes the null part once the energy density is known, as a trace identity and not a barotropic law; the deviatoric part is not fixed, the shear being a function of the momentum's spread and not of the fluid's variables. The fluid is not barotropic: the pressure depends on $\Omega$ and hence on the phase and not on the density alone, and the baroclinic torque does not vanish in general — the sharp difference from the Proca fluid.

### 7. Solutions

The homogeneous spinor: constant $\rho$, $\tilde V$ and $\vec u_s$ in the fluid frame with a constant field — uniform density, constant velocity, spin precessing at the Larmor frequency: the band's Larmor solution. The plane wave $\tilde\Xi=\tilde\Xi_0e^{i(k\cdot x)}$ with $k^{2}=m^{2}$ and a constant spinor: uniform density, velocity $p/m$, spin precessing — a polarised beam. The BMT solution in a constant field: constant field and velocity with the spin obeying BMT — the band's classical spinning particle, read as a flow with a precessing polarisation. The free geodesic flow: $q=0$, constant velocity, spin parallel-transported, its direction fixed in the Fermi–Walker frame — the relativistic dust of the free Dirac wave. No generic solution is known: the charged flow's trajectories and the spin's precession couple through the field, and the coupled system is not integrable in closed form.

## What the Article Does Not Claim

It does not claim the density, current or spin as new: they are exact in the parent, and the limit does not touch them — the limit's order-one laws are the new reading. It does not claim a quantum potential: that term is order two and is dropped, and the article says so. It does not claim a barotropic equation of state, and it does not fix the shear. It does not claim a generic solution of the coupled charged system. The scope is a Dirac field in the non-quantum limit: four components, a density, a velocity and a spin, free and charged, with no pair creation, and the spin magnitude a parameter; the thermal slot belongs to the companion thermodynamics article.

## Five-Sentence Summary

1. The density, current and spin are exact bilinears the limit does not rescale, with the spin magnitude becoming the parameter $S_0$.
2. Continuity is the phase's equation, exact and spin-independent, with the velocity a unit timelike element rather than a gradient.
3. The velocity transport is the Lorentz force, the quantum potential being the single dropped order-two term.
4. The spin transport is BMT, its coefficients fixed by orthogonality and the rest-frame torque, and its direction independent of the density.
5. The stress gives a trace identity for the pressure rather than a barotropic law, so the fluid differs sharply from the Proca one.

## One-Sentence Version

The classical spin-half fluid is the Takabayasi fluid with the order-two quantum potential dropped: exact density, current and spin, continuity, the Lorentz force and BMT precession, with a non-barotropic stress fixed only in its null part.

## What This Simplification Omits

- The open questions; the notation table and further reading; the checks list, absorbed above; the relation to the thermal article's reading.

Kept: the claim; the symbol list; the three bilinears and the $S_0$ substitution; the continuity argument; the velocity transport and dropped $\digamma_{\mathrm{qnt}}$; the BMT coefficients and independence from density; the stress, trace identity and non-barotropic point; all four solution classes and the no-generic-solution statement; the scope and every non-claim.
