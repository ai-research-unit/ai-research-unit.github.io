# __Worked Case: The Non-Relativistic Limit of a Scalar Mode__

## Introduction

This worked case takes one mode — a positive-frequency plane wave of fixed momentum — and takes the non-relativistic limit of it twice: by factoring the rest phase in the mainstream equation $(\Box+M^{2})\xi=0$, and by factoring the corpus's rest-mass phase $f=e^{-2\pi i\nu_m r'_t}$ in $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=0$.

**The answers, in one line each.** The two routes give the identical equation, $i\partial_t\chi=-\frac{1}{2M}\nabla^{2}\chi$ in the mainstream's letters and $i\partial_{r'_t}\chi=-\frac{1}{4\pi\nu_m}\Delta_\Phi\chi$ in the corpus's, and the two are one equation because $2M=4\pi\nu_m$. The factoring is exact in both and approximate in neither. The approximation is made once, at the same place, and it is the same term: $\Omega^{2}$ dropped against $2\nu_m\Omega$, where $\Omega$ is the excess of the energy over the rest energy. The discarded term's size is $\Omega^{2}/(2\nu_m)$ in both, and it is exactly the gap between the exact energy and the Schrödinger energy, for every momentum.

**What the article is not.** It is not the non-quantum limit of the polar pair, which orders the quantum potential and separates two parameters ([The Klein–Gordon Equation in the Non-Quantum Limit](the-klein-gordon-equation-in-the-non-quantum-limit.html)); that article's discarded term is the amplitude's curvature, which vanishes identically for a plane wave, and the truncation made here is the one that survives when the amplitude is constant. It is not a derivation of the Schrödinger equation from the algebra, since the algebra plays no role beyond carrying the phase. And it is not the spin-half limit, which produces the Pauli terms because the column has components for the boost to mix; the scalar has none, and its limit is the plain Schrödinger equation with no correction at all.

## The Problem

**The mode.** A positive-frequency plane wave of momentum $p$ along $\vec e_z$, in the corpus's letters,

$$
\tilde\Xi=N\,e^{i2\pi\left(\nu_\Phi z-\nu_t'r'_t\right)}e_t,
\qquad
\nu_t'=\sqrt{\nu_\Phi^{2}+\nu_m^{2}},
$$

with the mass shell exact and no approximation in it. The non-relativistic regime is $\nu_\Phi\ll\nu_m$, which is to say that the mode's phase turns much faster in time at rest than it does in space, and that the excess of the temporal wave number over the mass is small against the mass.

**The excess, defined once.** Write

$$
E=\nu_t'=\nu_m+\Omega,
\qquad
\Omega=\sqrt{\nu_\Phi^{2}+\nu_m^{2}}-\nu_m>0,
$$

so that $\Omega$ is the part of the energy that is not the rest energy. The limit's small parameter is $\Omega/\nu_m$, and §*The Parameter* identifies it with $\beta^{2}/2$ for a slow particle. The rest of this article is the statement that the mode's phase factors into a rest phase turning at $\nu_m$ and a residual phase turning at $\Omega$, and that the residual phase obeys a first-order equation in time.

**Why a first-order equation can appear at all.** The Klein–Gordon equation is second order in the time, and its two orders are the positive and the negative branch. Factoring the positive branch's rest phase removes one of them: the residual phase turns slowly, in one direction, and its second time derivative is small by the same parameter that makes the limit a limit. **The limit is a statement about one branch and not about the equation**, and a general solution still has both.

**The numbers.** The mass is $\nu_m=m=1$ throughout, so the two mass letters are interchangeable in what follows and the article writes $m$ where the number is meant. The momentum runs from $0.2$ to $1$, and the mode at $p=0.6$ has $E=\sqrt{1.36}=1.166190$; it is the row quoted in the text.

## The Mainstream Solution

### The factoring

Substitute $\xi=e^{-iMt}\chi$ into the equation. The derivatives are

$$
\partial_t\xi=e^{-iMt}\left(\partial_t\chi-iM\chi\right),
\qquad
\partial_t^{2}\xi=e^{-iMt}\left(\partial_t^{2}\chi-2iM\partial_t\chi-M^{2}\chi\right),
\qquad
\nabla^{2}\xi=e^{-iMt}\nabla^{2}\chi,
$$

so

$$
\left(\Box+M^{2}\right)\xi=e^{-iMt}\left(\partial_t^{2}\chi-2iM\partial_t\chi-\nabla^{2}\chi\right),
$$

and the mass term has cancelled against the $M^{2}$ produced by the two time derivatives. **The factoring is exact**: the display is an identity for every $\chi$, and the exponential is invertible, so the equation for $\xi$ is equivalent to the bracket being zero.

The bracket is not yet the Schrödinger equation. It is the exact equation for the residual phase,

$$
\boxed{\;\partial_t^{2}\chi-2iM\partial_t\chi-\nabla^{2}\chi=0\;},
$$

and it is the same second-order equation as before, written on a different field. Nothing has been approximated and nothing has been gained.

### The equation for the residual phase

For the mode, $\chi=\lvert N\rvert e^{i\left(kz-\Omega_{\mathrm{ang}}t\right)}$ with $k=2\pi\nu_\Phi$ and $\Omega_{\mathrm{ang}}=2\pi\Omega$, so $\partial_t\chi=-i\Omega_{\mathrm{ang}}\chi$, $\partial_t^{2}\chi=-\Omega_{\mathrm{ang}}^{2}\chi$, $\nabla^{2}\chi=-k^{2}\chi$, and the bracket is

$$
-\Omega_{\mathrm{ang}}^{2}-2M\Omega_{\mathrm{ang}}+k^{2}=0
\qquad\Longleftrightarrow\qquad
k^{2}=2M\Omega_{\mathrm{ang}}+\Omega_{\mathrm{ang}}^{2},
$$

which is the exact dispersion with the rest energy subtracted. **The exact equation for $\chi$ is still second order, and the $\Omega_{\mathrm{ang}}^{2}$ is the whole difference between it and the first-order equation.**

### The one approximation

Delete the second time derivative:

$$
-2iM\partial_t\chi-\nabla^{2}\chi=0
\qquad\Longleftrightarrow\qquad
\boxed{\;i\partial_t\chi=-\frac{1}{2M}\nabla^{2}\chi\;},
$$

the free Schrödinger equation. On the mode it reads $\Omega_{\mathrm{ang}}=k^{2}/(2M)$, which is the non-relativistic dispersion $\Omega=p^{2}/(2m)$ in the corpus's letters. **One term has been dropped, it is the second derivative of the residual phase, and it is order $\Omega_{\mathrm{ang}}^{2}$ against the term that was kept, $2M\Omega_{\mathrm{ang}}$.**

### The size of the discarded term

The ratio is

$$
\frac{\Omega_{\mathrm{ang}}^{2}}{2M\Omega_{\mathrm{ang}}}=\frac{\Omega_{\mathrm{ang}}}{2M}=\frac{\Omega}{2m}=\frac{p^{2}}{4m^{2}}+O\left(p^{4}\right),
$$

so the ratio is $u/4$ with $u=p^{2}/m^{2}=\gamma^{2}\beta^{2}$, and $u=\beta^{2}+O(\beta^{4})$. **At $p=0.6$ and $m=1$ the exact ratio is $\Omega/(2m)=0.08310$**, and the leading term $p^{2}/(4m^{2})=0.09$ is what the expansion gives; the gap the discarded term produces in the energy is computed exactly in §*The Numbers*.

The gap has a closed form, and it is worth writing because it is the same in both routes. Since $p^{2}=\left(E-m\right)\left(E+m\right)=\Omega\left(\Omega+2m\right)$, the Schrödinger energy is

$$
m+\frac{p^{2}}{2m}=m+\Omega+\frac{\Omega^{2}}{2m}=E+\frac{\Omega^{2}}{2m},
$$

so the first-order dispersion overestimates the exact energy by exactly $\Omega^{2}/(2m)$, with no remainder. **The discarded term is not a small correction to be estimated; it is the error, exactly.** The next order, $E_{2}=m+\Omega_{S}-\Omega_{S}^{2}/(2m)$ with $\Omega_{S}=p^{2}/(2m)$, lands on the other side of the exact value, by $m\,u^{3}/16$ at leading order in $u=p^{2}/m^{2}$; §*The Numbers* prints both.

## The Biquaternionic Solution

### The rest-mass phase

The corpus's rest phase is

$$
f=e^{-i\theta_{\mathrm{rst}}},
\qquad
\theta_{\mathrm{rst}}=2\pi\nu_m r'_t,
\qquad
\frac{\partial f}{\partial r'_t}=-2\pi i\nu_m f,
\qquad
\frac{\partial^{2}f}{\partial r'^{\,2}_t}=-4\pi^{2}\nu_m^{2}f,
$$

and its angular frequency is $\omega_C=2\pi\nu_m=M$, the Compton clock. It is the same object as the mainstream's $e^{-iMt}$, and the identification is the dictionary's row $M=2\pi\nu_m$: **the corpus writes the rest phase as an angle in turns and the mainstream as an angle in radians, and the two angles are equal.**

### The identity for the factored field

Compose the corpus's box with $f\chi$. The two time derivatives produce three terms and the mass term cancels one:

$$
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\left(f\chi\right)
=f\left(-\frac{\partial^{2}}{\partial r'^{\,2}_t}+4\pi i\nu_m\frac{\partial}{\partial r'_t}+\Delta_\Phi\right)\chi ,
$$

with $\Box_\Phi=\Delta_\Phi-\partial^{2}/\partial r'^{\,2}_t$. The display is one line of the product rule: the two time derivatives act on $f$ and produce $-4\pi^{2}\nu_m^{2}f\chi$ plus the two cross terms, and the mass term cancels the first of the three. It is the identity behind the boxed relation of [The Free Klein–Gordon Equation in Biquaternionic Form](the-free-klein-gordon-equation-in-biquaternionic-form.html) §*The Non-Relativistic Limit*. **It is exact for every $\chi$, and the factor $f$ is central and invertible**, so dividing it out is a division and not an approximation: the corpus's rest phase is an element of the centre, the box is central, and the equivalence of the two equations is the equivalence of the two brackets.

### The same equation, and the same $1/(2M)$

Delete the second derivative of the residual phase:

$$
4\pi i\nu_m\frac{\partial\chi}{\partial r'_t}+\Delta_\Phi\chi=0
\qquad\Longleftrightarrow\qquad
\boxed{\;i\frac{\partial\chi}{\partial r'_t}=-\frac{1}{4\pi\nu_m}\Delta_\Phi\chi\;},
$$

which is the mainstream's equation because $4\pi\nu_m=2M$ and $\Delta_\Phi=\nabla^{2}$; and the corpus's own article writes the same box. **The two constants are one constant**, and the coincidence is not a coincidence: the corpus's normalising constant $1/(4\pi\nu_m)$ is the mainstream's $1/(2M)$, exactly as the two currents' normalisations were one constant in §*The Equality* of the Klein–Gordon transition.

On the mode, $\chi=\lvert N\rvert e^{i2\pi\left(\nu_\Phi z-\Omega r'_t\right)}$ gives $\partial_{r'_t}\chi=-2\pi i\Omega\chi$ and $\Delta_\Phi\chi=-4\pi^{2}\nu_\Phi^{2}\chi$, so the box reads

$$
8\pi^{2}\nu_m\Omega=4\pi^{2}\nu_\Phi^{2}
\qquad\Longleftrightarrow\qquad
\Omega=\frac{\nu_\Phi^{2}}{2\nu_m},
$$

the non-relativistic dispersion in the corpus's letters, and the same two numbers as the mainstream's $\Omega_{\mathrm{ang}}=k^{2}/(2M)$.

### The other term, and why it is absent

The corpus's polar article's amplitude equation carries a quantum potential $\digamma_{\mathrm{qnt}}=-\frac{1}{8\pi^{2}\nu_m}\frac{\Box_\Phi\varrho}{\varrho}$, which is $O(\epsilon^{2})$ against the kinetic energy and $O(\delta^{2})$ against the rest energy. **For a plane wave the amplitude is constant, so that term vanishes identically and the only truncation left is the kinetic one made above.** That is why the present article and the non-quantum-limit article do not disagree about the same equation: they discard different terms, and for the mode treated here the other term is not merely small but zero.

## The Two Answers, Side by Side

### The dictionary at each step

| step | mainstream | corpus | relation |
|---|---|---|---|
| the rest phase | $e^{-iMt}$ | $f=e^{-2\pi i\nu_m r'_t}$ | $M=2\pi\nu_m$ |
| the residual phase | $\chi$, $\Omega_{\mathrm{ang}}=\omega-M$ | $\chi$, $\Omega=\nu_t'-\nu_m$ | $\Omega_{\mathrm{ang}}=2\pi\Omega$ |
| the exact bracket | $\partial_t^{2}-2iM\partial_t-\nabla^{2}$ | $-\partial^{2}_{r'_t}+4\pi i\nu_m\partial_{r'_t}+\Delta_\Phi$ | the same after multiplying by $-1$ |
| the exact dispersion | $k^{2}=2M\Omega_{\mathrm{ang}}+\Omega_{\mathrm{ang}}^{2}$ | $\nu_\Phi^{2}=2\nu_m\Omega+\Omega^{2}$ | the same, $2\pi$ on each letter |
| the truncation | $\partial_t^{2}\chi$ deleted | $\partial^{2}_{r'_t}\chi$ deleted | the same term |
| the equation | $i\partial_t\chi=-\frac{1}{2M}\nabla^{2}\chi$ | $i\partial_{r'_t}\chi=-\frac{1}{4\pi\nu_m}\Delta_\Phi\chi$ | the same, $2M=4\pi\nu_m$ |
| the error | $\Omega_{\mathrm{ang}}^{2}/(2M)$ | $\Omega^{2}/(2m)$ | the same number |

**The table is one step per row and the relation column is never an approximation.** The two routes differ in the letters and in nothing else; the factoring is exact in both, the deleted term is the same derivative of the same function, and the error is the same number.

### The density

The corpus's density for the factored field is not the density of $\chi$ alone. From the definition $\rho=\frac{i}{4\pi\nu_m}(\tilde\Xi^{*}\partial_{r'_t}\tilde\Xi-\tilde\Xi\partial_{r'_t}\tilde\Xi^{*})$ of §*The Current and the Density* of the Klein–Gordon transition, and with $\partial_{r'_t}f=-2\pi i\nu_m f$,

$$
\rho\left[f\chi\right]=\frac{i}{4\pi\nu_m}\left(\lvert f\rvert^{2}\left(\chi^{*}\partial_{r'_t}\chi-\chi\partial_{r'_t}\chi^{*}\right)-4\pi i\nu_m\lvert\chi\rvert^{2}\right)=\rho\left[\chi\right]+\lvert\chi\rvert^{2},
$$

and with $\rho[\chi]=\left(\Omega/\nu_m\right)\lvert\chi\rvert^{2}$ on the mode,

$$
\rho\left[f\chi\right]=\left(1+\frac{\Omega}{\nu_m}\right)\lvert\chi\rvert^{2}.
$$

The mainstream's is the same number,

$$
j_{0}=\frac{\omega}{M}\lvert\chi\rvert^{2}=\left(1+\frac{\Omega_{\mathrm{ang}}}{M}\right)\lvert\chi\rvert^{2}=\left(1+\frac{\Omega}{\nu_m}\right)\lvert\chi\rvert^{2},
$$

so the corpus's decomposition into the rest-mode density $\lvert\chi\rvert^{2}$ and the residual density $\rho[\chi]$ is the mainstream's single bracket read in two pieces. **The rest phase contributes one unit of density per unit amplitude and nothing else**; that is what a unit-modulus central factor does to the current, and it is the sense in which the rest phase is "the mass term in the density".

At $p=0.6$ the factor is $1.166190$ in both formulations, and the mode's density is $1.166190\lvert N\rvert^{2}$ against the rest value $\lvert N\rvert^{2}$.

## The Numbers

$m=1$, $\Omega=E-1$, and $E_{S}=1+p^{2}/2$ is the Schrödinger energy. The column $\Omega^{2}/(2m)$ is the discarded term's energy, and the last column is the residual of $E_{S}=E+\Omega^{2}/(2m)$.

| $p$ | $E$ | $E_{S}$ | $E_{2}$ | $\left(E_{S}-E\right)/E$ | $\left(E_{2}-E\right)/E$ | $\Omega$ | $\Omega^{2}/(2m)$ | residual |
|---|---|---|---|---|---|---|---|---|
| $0.2$ | $1.019803903$ | $1.02$ | $1.0198$ | $1.923\times10^{-4}$ | $-3.827\times10^{-6}$ | $0.0198039$ | $0.0001961$ | $0$ |
| $0.4$ | $1.077032961$ | $1.08$ | $1.0768$ | $2.755\times10^{-3}$ | $-2.163\times10^{-4}$ | $0.0770330$ | $0.0029670$ | $0$ |
| $0.6$ | $1.166190379$ | $1.18$ | $1.1638$ | $1.184\times10^{-2}$ | $-2.050\times10^{-3}$ | $0.1661904$ | $0.0138096$ | $0$ |
| $0.8$ | $1.280624847$ | $1.32$ | $1.2688$ | $3.075\times10^{-2}$ | $-9.234\times10^{-3}$ | $0.2806248$ | $0.0393752$ | $0$ |
| $1.0$ | $1.414213562$ | $1.5$ | $1.375$ | $6.066\times10^{-2}$ | $-2.773\times10^{-2}$ | $0.4142136$ | $0.0857864$ | $-2.2\times10^{-16}$ |

The lessons of the table, one line each. The Schrödinger energy is always above the exact one, because the discarded term is positive. The excess is exactly $\Omega^{2}/(2m)$, not approximately, and the residual column is zero to machine precision — the identity $E_{S}=E+\Omega^{2}/(2m)$ follows from $p^{2}=\Omega\left(\Omega+2m\right)$ and holds for every $p$ and $m$. The next order, $E_{2}=m+\Omega_{S}-\Omega_{S}^{2}/(2m)$, lands on the other side: at $p=0.6$ the overshoot $0.01381$ becomes an undershoot $0.00239$. The two errors differ by the factor $0.173$, against the $u/2=0.18$ that the leading terms $m\,u^{2}/8$ and $m\,u^{3}/16$ predict — the agreement one can expect of a leading order at $u=0.36$.

## What the Rest Phase Is and Is Not

**It is a phase.** $f$ has unit modulus, so it changes no density by itself and no flux; its whole effect on the current is the one unit of density printed above, and that unit is the $M^{2}$ the mass term contributes to the energy. In the algebra it is a central element of unit norm and it commutes with everything, which is the algebraic statement that the rest phase is unobservable in any central quantity.

**It is not a motion.** The rest phase turns at the Compton frequency and it does not move anything: a scalar has no velocity operator whose expectation could oscillate, and $f$ multiplies the whole field by one number. The spin-half case is where a rest phase and a negative branch beat against each other and produce a trembling of a bilinear ([Worked Case: The Velocity of a Dirac Electron](worked-case-the-velocity-of-a-dirac-electron.html)); for the scalar the same beating shows as an oscillation of the *density* and, for a state that moves, of the flux — the two-branch interference, its flux share proportional to $\vec\nu_\Phi$ — and what it does not show is a spin: there is no polarisation to precess, no chiral pair to trade amplitude, and no matrix element for a rest phase to multiply. **The difference from *A Boosted Spin-Half State* is the missing spin and not a missing interference.** **The rest phase of the scalar is a clock and not a motion**, and that is why the non-relativistic limit of the scalar is the Schrödinger equation with nothing added.

**It is where the mass enters twice.** The mass sets the phase's rate, $2\pi\nu_m$, and it sets the coefficient of the kinetic term, $1/(2M)=1/(4\pi\nu_m)$. The two are one number and they appear in the two places a mass appears in the non-relativistic limit: as the rest energy that is removed, and as the inertia that remains.

## The Parameter

**The limit's parameter is $u=p^{2}/m^{2}=\gamma^{2}\beta^{2}$, which is $\beta^{2}$ to leading order.** The discarded term is $\Omega^{2}$ against $2m\Omega$, so the ratio is $\Omega/(2m)=u/4+O(u^{2})$, and the error in the energy is $\Omega^{2}/(2m)$ against $m$, which is $u^{2}/8$ at leading order. The two powers are worth separating: the equation is correct to first order in $u$ and the energy to second, because the error in the equation is quadratic in the momentum and the energy is the momentum squared over the mass.

**This is not the one-particle parameter.** The non-quantum-limit article separates $\epsilon$, the amplitude's gradient over the phase's, from $\delta$, the Compton length over the length on which the amplitude varies, and proves that neither implies the other. For a plane wave $\epsilon=0$ and $\delta=0$, so both of that article's criteria are satisfied trivially and the only parameter left is $u$. **The three parameters are independent and this article uses the third**, which is why its result is the Schrödinger equation and not the ordered polar pair.

## Checks

| statement | sample | residual |
|---|---|---|
| $\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\left(f\chi\right)=f\left(-\partial^{2}_{r'_t}+4\pi i\nu_m\partial_{r'_t}+\Delta_\Phi\right)\chi$ | $100$ modes, $\nu_m\in(0.3,2.3)$, $\nu_\Phi\in(0,1.5)$, $\Omega$ off shell | $1.1\times10^{-13}$ |
| $\partial^{2}_{r'_t}\chi$ against $-\left(2\pi\Omega\right)^{2}\chi$ | the same $100$ | $0$ |
| the truncated equation at $\Omega=\nu_\Phi^{2}/(2\nu_m)$ | the same $100$ | $2.1\times10^{-14}$ |
| $i\partial_t\chi$ against $-\frac{1}{2M}\nabla^{2}\chi$, mainstream | $p=0.2,0.6,1.0$ | $0$ |
| $2M$ against $4\pi\nu_m$ | $M=2\pi\nu_m$ at $10$ masses | $0$ |
| $\nu_\Phi^{2}-2\nu_m\Omega-\Omega^{2}$ | $100$ modes | $\le1.7\times10^{-15}$ |
| $E_{S}-E-\Omega^{2}/(2m)$ | the five rows of §*The Numbers* | $0$ |
| $\rho\left[f\chi\right]-j_{0}$ | $p=0.6$, $\lvert N\rvert=1$ | $0$ |
| $\Omega_{\mathrm{ang}}/M-\Omega/\nu_m$ | the same five rows | $0$ |

The first row is the one identity that could fail and does not: it was checked symbolically for every mode by comparing the two sides' action on $e^{i2\pi\left(\nu_\Phi z-\Omega r'_t\right)}$ and then on $100$ random modes, with the residual at the round-off of double precision. The exact zeros are rows where both sides are the same expression after $2M=4\pi\nu_m$ and $\nu_t'=\nu_m+\Omega$.

## Summary

One positive-frequency plane wave of fixed momentum is taken to the non-relativistic limit twice — by factoring the rest phase $e^{-iMt}$ in the mainstream equation $(\Box+M^{2})\xi=0$ and the corpus's rest-mass phase $f=e^{-2\pi i\nu_m r'_t}$ in $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=0$. The two routes give the identical equation, $i\partial_t\chi=-\frac{1}{2M}\nabla^{2}\chi$ and $i\partial_{r'_t}\chi=-\frac{1}{4\pi\nu_m}\Delta_\Phi\chi$, because $2M=4\pi\nu_m$. The factoring is exact in both; the approximation is made once, at the same place and on the same term, $\Omega^{2}$ dropped against $2\nu_m\Omega$, where $\Omega$ is the excess of the energy over the rest energy. The discarded term's size $\Omega^{2}/(2\nu_m)$ is the gap between the exact and the Schrödinger energy at every momentum. The scalar limit is the plain Schrödinger equation, with no spin correction.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\xi=e^{-iMt}\chi$ | the mainstream field, written with a lowercase phi there, factored into rest phase and residual phase |
| $M$ | the mainstream mass, $2\pi\nu_m$ |
| $\Omega_{\mathrm{ang}}$ | $\omega-M$, the mainstream's excess energy |
| $f=e^{-2\pi i\nu_m r'_t}$ | the corpus's rest-mass phase, central, unit modulus, invertible |
| $\theta_{\mathrm{rst}}$ | $2\pi\nu_m r'_t$, the rest angle; its rate is $\omega_C=2\pi\nu_m=M$ |
| $\Omega$ | $\nu_t'-\nu_m=E-m$, the excess energy in the corpus's letters |
| $\chi$ | the residual field; $\lvert N\rvert e^{i\left(kz-\Omega_{\mathrm{ang}}t\right)}$ in the mainstream and $\lvert N\rvert e^{i2\pi\left(\nu_\Phi z-\Omega r'_t\right)}$ in the corpus |
| $\nu_m=m$ | the mass wave number; $\nu_m=1$ in the numbers |
| $\beta$, $u$ | $p/E$ and the limit's parameter $u=p^{2}/m^{2}=\gamma^{2}\beta^{2}$, with $u=\beta^{2}+O(\beta^{4})$ |
| $\epsilon$, $\delta$ | the semiclassical and one-particle parameters of the non-quantum limit; both vanish for a plane wave |
| $\rho[f\chi]$ | $\rho[\chi]+\lvert\chi\rvert^{2}$, the density of the factored field |
| $E_{S}$, $E_{2}$ | $m+p^{2}/(2m)$ and $m+\Omega_{S}-\Omega_{S}^{2}/(2m)$, the first and second orders of the dispersion |

## Further Reading

- [The Klein–Gordon Transition: From the Complex Scalar Equation to the Central Biquaternionic Field](the-klein-gordon-transition-from-the-complex-scalar-equation-to-the-central-biquaternionic-field.html), for the dictionary and the operator identity that this article factors.

- [The Free Klein–Gordon Equation in Biquaternionic Form](the-free-klein-gordon-equation-in-biquaternionic-form.html), §*The Non-Relativistic Limit*, for the identity on the factored field and the box on $\chi$.

- [The Klein–Gordon Equation in the Non-Quantum Limit](the-klein-gordon-equation-in-the-non-quantum-limit.html), for the ordering of the polar pair and the two parameters that this article does not use.

- [The Klein–Gordon Equation in Biquaternionic Polar Variables](the-klein-gordon-equation-in-biquaternionic-polar-variables.html), for the amplitude–phase split and the quantum potential that vanishes for a plane wave.

- [The Three Wavenumbers of a Particle](the-three-wavenumbers-of-a-particle.html), for the Compton clock $\omega_C=2\pi\nu_m$ that the rest phase turns at.

- [Worked Case: The Velocity of a Dirac Electron](worked-case-the-velocity-of-a-dirac-electron.html), for the rest phase that does beat against a negative branch, and for the trembling that a scalar does not have.

- [Physics Units and the Original Planck Units](physics-units-and-the-original-planck-units.html), for the turn that separates $M$ from $\nu_m$ and $\omega$ from $\nu_t'$.
