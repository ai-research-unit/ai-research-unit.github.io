# __Worked Case: A Fermion at a Potential Step__

## Introduction

This worked case takes the oldest scattering problem of the Dirac equation, a plane wave incident on a sharp electrostatic step in one spatial dimension, and solves it four times: with the four-component column, with the corpus's element $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$ in the idempotent basis, in the oriented orthonormal basis $e_t,i\vec e_z,i\vec e_x,i\vec e_y$, and in the coefficient basis $e_t,\vec e_x,\vec e_y,\vec e_z$ with complex coordinates.

**The physical situation.** An electron of mass $m=1$ and energy $E=2$ — twice its rest energy, so $\gamma=E/m=2$ and speed $p/E=\sqrt3/2=0.866$ — travels along $+\vec e_z$ and meets a region where the electrostatic potential jumps from $0$ to $V_0$ over a distance short compared with the electron's wavelength, so the jump is modelled as a step. The electron is spin-polarised along its direction of motion. The step is electrostatic and therefore spin-blind, which is why the spin will turn out to be a spectator and the problem will reduce to two components. The question a scattering experiment answers is: of the incident electron flux, what fraction comes back and what fraction goes through?

The problem is one-dimensional but not trivial. The step is sharp, so the matching is algebraic; the equation is first order, so the matching condition is the continuity of the field and nothing else; and the answer contains one of the standard surprises of the Dirac equation, that the reflected flux can exceed the incident flux. The numbers are chosen so that every square root is exact:

$$
m=1,\qquad E=2,\qquad p=\sqrt{E^2-m^2}=\sqrt3=1.732051 .
$$

One formula is evaluated in all four of the phases a step can have; the step heights below are one for each regime:

| $V_0$ | $q=\sqrt{(E-V_0)^2-m^2}$ | regime |
|---|---|---|
| $0.5$ | $\sqrt5/2=1.118034$ | below the step, $0<V_0<E-m$ |
| $3$ | $0$ | at the threshold, $V_0=E+m$ |
| $2.9$ | $0.435890\,i$ | in the gap, $E-m<V_0<E+m$ |
| $5$ | $2\sqrt2=2.828427$ | above the gap, $V_0>E+m$ |

The values of the reflectance and the transmittance are $0.0161$, $1$, $1$ and $5.663$ respectively: the last one is the Klein regime, in which the reflected flux is larger than the incident flux and the transmitted flux is negative. That is the Klein paradox, and it is a statement about charge currents and not about probabilities in the naive sense: what a detector counts is a current, and a current can be negative.

**The conventions.** The metric is $\eta=\mathrm{diag}(+1,-1,-1,-1)$, the gammas obey $\{\gamma_{\mu},\gamma_{\nu}\}=2(\eta^{-1})_{\mu\nu}I_4$, and the chiral basis is used throughout, so that the two blocks of the column are the two values and the potential term is off-diagonal:

$$
\gamma_{0}=\begin{pmatrix}0&I_2\\I_2&0\end{pmatrix},
\qquad
\gamma_{3}=\begin{pmatrix}0&\sigma_3\\-\sigma_3&0\end{pmatrix},
\qquad
\gamma_{0}\gamma_{3}=\mathrm{diag}(-\sigma_3,\sigma_3).
$$

The algebra and its units are those of *Algebra and Element Conventions*, the arrays those of *Matrix Representations Conventions*, the minimal coupling and the covariant derivative those of *The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism*, and the plane-wave symbol those of *Operator and Calculus Conventions*. The speed of light is one.

## The Problem

**The geometry.** The potential is

$$
V(z)=\begin{cases}0,&z<0,\\ V_0,&z>0,\end{cases}
$$

and it is a pure electrostatic potential, so it enters the equation as the time component of a four-potential and shifts the energy: a plane wave of energy $E$ in the region of potential $V$ has momentum $q$ given by $(E-V)^2=q^2+m^2$.

**The incident state.** A positive-frequency plane wave of energy $E>m$ moving along $+\vec e_z$, spin up along $\vec e_z$:

$$
\psi_{\mathrm{inc}}=u(p)\,e^{ipz},\qquad u(p)=\begin{pmatrix}1\\0\\\dfrac{E+p}{m}\\0\end{pmatrix},
$$

unnormalised; every ratio below is independent of the normalisation, and the integer one is the cheapest.

**Why the spin is a spectator.** The step is spin-independent and the momentum is along $\vec e_z$, so $[\Sigma_3,H]=0$ with $\Sigma_3=\mathrm{diag}(\sigma_3,\sigma_3)$ and $H$ the one-dimensional Dirac Hamiltonian. The spin-up sector is invariant, and the problem reduces to two components. Nothing below uses the spin-down sector; its amplitudes are zero by the symmetry, and the two sectors give the same $R$ and $T$, which is checked.

**What is asked.** The reflected and transmitted amplitudes $r$ and $t$, defined by

$$
\psi=\begin{cases}u(p)e^{ipz}+r\,u(-p)e^{-ipz},&z<0,\\[2pt] t\,u(q)e^{iqz},&z>0,\end{cases}
$$

and the reflectance and transmittance

$$
R=\frac{|j_{\mathrm{ref}}|}{j_{\mathrm{inc}}},\qquad T=\frac{j_{\mathrm{trans}}}{j_{\mathrm{inc}}},
$$

where $j=\psi^\dagger\gamma_{0}\gamma_{3}\psi$ is the conserved current of the one-dimensional problem. The signs are kept in $T$: in the Klein regime the transmitted current is negative, and $T$ is negative with it.

**What is measured, and what is conserved.** The experimenter counts electrons per unit time on the two sides of the step; the incident and reflected beams share the left half-space, so separating them requires a direction-sensitive measurement. The ratios $R$ and $T$ are ratios of *fluxes*, not of squared amplitudes, and that distinction is where the one serious trap of this problem lies (§*The Currents, and the Factor That Is Easy to Get Wrong*). What is conserved is the current, hence $R+T=1$ always — including in the Klein regime where $R>1$: the extra reflected current is supplied by the step itself, which is not a passive wall once $V_0>E+m$.

## The Mainstream Solution

### The Two-Component Reduction

**The equation with a potential.** The Dirac equation with an electrostatic potential is $(\gamma_{0}(E-V)-\gamma_{3}p-m)\psi=0$, that is, in the chiral basis,

$$
\begin{pmatrix}-m & E-V-p\sigma_3\\ E-V+p\sigma_3 & -m\end{pmatrix}
\begin{pmatrix}\xi\\\chi\end{pmatrix}=0,
$$

so the two lines are

$$
(E-V-p\sigma_3)\,\chi=m\,\xi,
\qquad
(E-V+p\sigma_3)\,\xi=m\,\chi .
$$

For spin up, $\sigma_3=+1$ on both components, and the second line gives

$$
\chi=\frac{E-V+p}{m}\,\xi ,
$$

which is the only relation the two components need. One complex number $\xi$ per region, and the spin label is carried along untouched.

**The matching.** The equation is first order in $\partial_z$, so no derivative of the field may jump: integrating the equation across the step gives the continuity of $\psi$ itself. In terms of $\xi$ this is two conditions, one for each component:

$$
\xi:\quad 1+r=t,
\qquad
\chi:\quad \frac{E+p}{m}+\frac{E-p}{m}\,r=\frac{E-V_0+q}{m}\,t ,
$$

the second line because the reflected wave has momentum $-p$ and therefore the coefficient $\frac{E-(-p)}{m}=\frac{E-p}{m}$, and the transmitted wave has the coefficient evaluated at the shifted energy.

### The Closed Forms

**Solving the two lines.** Substituting $t=1+r$ in the second,

$$
\frac{E+p}{m}+\frac{E-p}{m}r=\frac{E-V_0+q}{m}(1+r)
\;\Longrightarrow\;
r\left[\frac{E-p}{m}-\frac{E-V_0+q}{m}\right]=\frac{E-V_0+q}{m}-\frac{E+p}{m},
$$

that is

$$
\boxed{\;r=\frac{q-p-V_0}{V_0-p-q},
\qquad
t=1+r=\frac{2p}{p+q-V_0}\;}
$$

where the second form of $t$ follows from the first by one line of algebra. Both are real for real $q$ and complex for imaginary $q$. The formula has the two checks it must have: at $V_0=0$ it gives $q=p$, $r=0$ and $t=1$; and at $q=0$ it gives $R=1$ with the reflected amplitude of the next paragraph.

**The threshold.** At $q=0$, which is $V_0=E+m$ or $V_0=E-m$, the second form gives $t=\frac{2p}{p-V_0}=-1-\sqrt3=-2.732051$ and the first gives

$$
r=\left.\frac{-p-V_0}{V_0-p}\right|_{V_0=E+m}=\frac{-(p+E+m)}{E+m-p},
$$

which for $m=1$, $E=2$, $V_0=3$ is $\frac{-(\sqrt3+3)}{3-\sqrt3}=-2-\sqrt3=-3.732051$. The amplitude is larger than one in modulus and the reflectance is one: the wave is totally reflected, and the amplitude that does the reflecting is not bounded by one.

### The Currents, and the Factor That Is Easy to Get Wrong

**The one-dimensional current.** For the chiral column the current is

$$
j=\psi^\dagger\gamma_{0}\gamma_{3}\psi=-\xi^\dagger\sigma_3\xi+\chi^\dagger\sigma_3\chi ,
$$

which for the spin-up sector and the relation $\chi=\frac{E-V+p_z}{m}\xi$ becomes

$$
j=\frac{|E-V+p_z|^2-m^2}{m^2}\,|\xi|^2 .
$$

For real $p_z$ this is $\frac{2p_z(E-V+p_z)}{m^2}|\xi|^2$, and for imaginary $p_z$ the numerator is $(E-V)^2+|p_z|^2-m^2$, which vanishes identically because $p_z^2=(E-V)^2-m^2$. That single line is the whole of the evanescent case: an evanescent wave carries no current, so $T=0$ whatever its amplitude.

**The three currents.** With $\xi=1$ for the incident wave,

$$
j_{\mathrm{inc}}=\frac{2p(E+p)}{m^2}=12.9282,
\qquad
j_{\mathrm{ref}}=-\frac{2p(E-p)}{m^2}=-0.9282,
\qquad
j_{\mathrm{trans}}=\frac{2q(E-V_0+q)}{m^2}.
$$

**The trap.** The naive ratio $T=(q/p)|t|^2$ is wrong, and wrong by a large factor. The correct ratio carries the current of each state, and the current is not proportional to the momentum alone: it is proportional to $p(E+p)$ for the incident state and to $q(E-V_0+q)$ for the transmitted one. At $V_0=0.5$ the naive ratio would be $\frac{1.118}{1.732}(1.474)^2=1.403$, which is not a probability; the correct one is $0.983867$. The reason is that the Dirac current of a spin-up state at momentum $p$ is $\frac{2p(E+p)}{m^2}$, not $p$, and the two factors differ between the two sides of the step.

### The Four Regimes, Worked

**Below the step, $V_0=0.5$.** $q=1.118034$, and

$$
r=\frac{1.118034-1.732051-0.5}{0.5-1.732051-1.118034}
=\frac{-1.114014}{-2.350085}=0.474033,
\qquad
t=1.474033 .
$$

$$
R=0.474033^2\cdot\frac{0.9282}{12.9282}=0.016133,
\qquad
T=1.474033^2\cdot\frac{5.8541}{12.9282}=0.983867,
\qquad
R+T=1.000000 .
$$

The barrier is weak, four percent of the energy, and it reflects one and a half percent of the flux.

**At the threshold, $V_0=3$.** $q=0$, $r=-3.732051$, $t=-2.732051$, $j_{\mathrm{trans}}=0$, $R=1$, $T=0$, and $R+T=1$ exactly.

**In the gap, $V_0=2.9$.** $q^2=(E-V_0)^2-m^2=0.81-1=-0.19$, so $q=0.435890\,i$ and the transmitted wave is evanescent. The amplitudes are complex,

$$
r=-3.603359-0.971599\,i,
\qquad
t=-2.603359-0.971599\,i,
$$

but the current of the transmitted state vanishes identically and $T=0$ exactly; hence $R=1$ exactly, for every $V_0$ in the gap and not only at its two ends. The complex $r$ is still a definite number and its modulus is not one: $|r|^2=13.92$. The reflectance is one because the flux that would be transmitted is zero, not because the reflected amplitude equals the incident one.

**Above the gap, $V_0=5$: the Klein regime.** $E-V_0=-3$, $q=\sqrt{9-1}=2.828427$, and

$$
r=\frac{2.828427-1.732051-5}{5-1.732051-2.828427}
=\frac{-3.904376}{0.439898}=-8.881519,
\qquad
t=1+r=-7.881519 .
$$

$$
j_{\mathrm{trans}}=\frac{2(2.828427)(-3+2.828427)}{1}=-0.970563 ,
\qquad
R=5.663429,
\qquad
T=-4.663429,
\qquad
R+T=1 .
$$

The reflected flux is $5.66$ times the incident flux and the transmitted flux is negative: the current that leaves the step on the right flows backwards, towards the step. That is the Klein paradox in one dimension, and the arithmetic says it without any interpretation: charge is conserved ($R+T=1$), the transmitted charge density is negative relative to the incident one, and the reflected charge is larger than the incident charge because the step itself is supplying the difference. The negative transmitted current is the current of the antiparticle states that the step's potential has brought below the incident energy: at $V_0>E+m$ the energy $E-V_0$ of the transmitted wave is below $-m$, and the states it describes are the negative-frequency ones.

**A remark on the rows.** The four cases above are one formula evaluated four times, and the two sums $R+T=1$ are exact to the printed digits ($1.000000000000$ in the check). No case is special; the threshold and the gap are limits of the same expression.

**One formula, four physical faces.** Mathematically the four cases are one expression; physically they are four different situations, and it is worth naming what differs. *Below the step* the barrier is a small perturbation, four per cent of the energy, and it reflects one and a half per cent of the flux: this is ordinary scattering, and the one regime in which a non-relativistic intuition is even qualitatively right. *At the threshold* the transmitted momentum vanishes, the wave cannot propagate, and the barrier is a perfect mirror. *In the gap* the same thing happens for a different reason: the transmitted momentum is imaginary, the wave is evanescent, it carries no current at all, and again the reflection is total — but the reflected amplitude is now complex and its modulus is not one. *Above the gap* the transmitted momentum is real again and large, and the flux that crosses is negative: the step has pulled the transmitted states below $-m$, they are antiparticle states, and the current they carry runs backwards, towards the step. The reflectance exceeds one because the boundary is now a source as well as a scatterer.

**The infinite step.** It is worth recording what the formula does as $V_0\to\infty$, because it is not what a non-relativistic intuition expects. With $q=\sqrt{(E-V_0)^2-m^2}\approx V_0-E$ for $V_0\gg E$,

$$
r\longrightarrow-\frac{E+p}{E-p}=-13.9282,
\qquad
R\longrightarrow\frac{E+p}{E-p}=13.9282
$$

for $m=1$, $E=2$: the amplitudes stay finite and the reflectance tends to a constant larger than one, because an infinite step is still a Klein step. The transmitted current vanishes, so charge is still conserved, and the check at $V_0=2000$ gives $R=13.9041$, on its way to $13.9282$.

### The Massless Reading of the Same Formula

At $m=0$ the relations that produced the two lines degenerate, because $\chi=\frac{E+p}{m}\xi$ is undefined. Taking the limit in the amplitude of the reflected wave at fixed $\xi_{\mathrm{inc}}=1$ gives $r\to\frac{V_0}{E-V_0}$, which is $1/3$ at $V_0=0.5$, $E=2$: a finite number, and it is not zero. The reflectance nevertheless goes to zero, because the reflected current $\frac{2p(E-p)}{m^2}$ vanishes relative to the incident current $\frac{2p(E+p)}{m^2}$: the ratio is $\frac{E-p}{E+p}\to0$. The physical number $R$ is continuous and vanishes, and the amplitude is not; the two statements are compatible because the amplitude is normalisation-dependent and the reflectance is not.

## The Equation in the Algebra

**The free action, and where the energy sits.** The corpus writes the plane-wave equation as one action on one element (*The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit*, §*The field, the two values and the action*):

$$
\mathcal D(\tilde{\mathcal P})\tilde X=iE\,\tilde X\vec e_x-\sum_{\imath}ip_{\imath}\,\vec e_{\imath}\tilde X\vec e_y ,
\qquad
\mathcal D(\tilde{\mathcal P})\tilde\Xi=m\tilde\Xi ,
$$

read on the two values as $\mathcal D\tilde\Xi_R=m\tilde\Xi_L$ and $\mathcal D\tilde\Xi_L=m\tilde\Xi_R$. The energy enters through the first term only, and it enters as a *right* multiplication by $\vec e_x$.

**The step is one substitution.** Minimal coupling replaces the gradient by $\tilde\nabla_\Phi+2\pi i\,q\tilde A_\Phi$ (*The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism*, §*The Minimal Coupling Prescription*). For a pure electrostatic potential $\tilde A_\Phi=iV_0e_t$, constant on each half-space, the covariant derivative on a plane wave is left multiplication by $2\pi i(\tilde{\mathcal P}-q\tilde{\mathcal A})$, so the action on each side is the free action with

$$
E\longmapsto E-qV_0 ,
$$

and no derivative of the potential appears because the potential is constant in each region. The step is therefore not a new equation: it is the same action with one number changed, and the interface is the only place where the two versions meet.

**What the extra term does to the values.** The change is

$$
\mathcal D\longrightarrow\mathcal D-iqV_0\,\tilde X\vec e_x ,
$$

a right multiplication by $\vec e_x$ times a scalar. Right multiplication by $\vec e_x$ reverses the value, so the potential term is the second value-reversing term of the equation besides $\mathcal D$ itself; the mass, a left multiplication by a central scalar, is not. In the column the same statement is the off-diagonal $\gamma_{0}$ of the potential term. The two formulations agree on which term can turn one value into the other, and the answer is: the derivative-like terms, and not the mass. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## The Solution in the Oriented Orthonormal Basis

**The basis and the element.** At this axis $\vec u_{\mathrm r}=\vec e_z$, $\vec u_2=\vec e_x$, $\vec u_3=\vec e_y$, and $\tilde\Xi=a\,e_t+b\,i\vec e_z+c\,i\vec e_x+d\,i\vec e_y$ with $\mathrm{Gram}=\mathrm{diag}(1,1,1,1)$ and the column of the four numbers $(a_P,c_P,b_P,d_P)=(a+b,\ c+id,\ c-id,\ a-b)$; the two sections below compute the same four numbers and the residual one reads them as the plane's coordinates.

**Every wave of the case, in one line.** A spin-up plane wave of momentum $q$ in a region of potential $V$ is, in this basis,

$$
\tilde\Xi=\tfrac12\bigl(e_t+i\vec e_z\bigr)+\frac{E-V+q}{2m}\bigl(i\vec e_x-\vec e_y\bigr),
\qquad
(a,\,b,\,c,\,d)=\bigl(\tfrac12,\ \tfrac12,\ \tfrac{E-V+q}{2m},\ i\,\tfrac{E-V+q}{2m}\bigr),
$$

which is exactly the column $(1,\,0,\,\frac{E-V+q}{m},\,0)$ — checked symbolically, not numerically. So every wave in the problem has $a=b=\tfrac12$ and $d=ic$, and the whole momentum and potential dependence sits in the single real-or-imaginary number $c$. The pair of relations is the spin condition $\vec u_{\mathrm r}\tilde\Xi=-i\tilde\Xi$ read in this basis; the value conditions would carry $d=-ic$, and they hold for no wave of the case, since $m\ne0$.

**The matching, and why four conditions become two.** Continuity at $z=0$ is $\tilde\Xi_{\mathrm{inc}}+r\,\tilde\Xi_{\mathrm{ref}}=t\,\tilde\Xi_{\mathrm{tr}}$, four complex equations in the two unknowns $r,t$. Since $a=b=\tfrac12$ for the three waves, the $a$- and $b$-equations are the same equation, and since $d=ic$ for the three waves, the $c$- and $d$-equations are the same equation:

$$
1+r=t,\qquad
c_{\mathrm{inc}}+r\,c_{\mathrm{ref}}=t\,c_{\mathrm{tr}},
$$

with $c_{\mathrm{inc}}=\frac{E+p}{2m}=1.866025$ and $c_{\mathrm{ref}}=\frac{E-p}{2m}=0.133975$ fixed, and the transmitted value $c_{\mathrm{tr}}=\frac{E-V_0+q}{2m}$ the only number that moves.

| $V_0$ | $q$ | $c_{\mathrm{tr}}$ | $r$ | $t$ | $R$ | $T$ |
|---|---|---|---|---|---|---|
| $0.5$ | $\sqrt5/2$ | $1.309017$ | $0.474033$ | $1.474033$ | $0.016133$ | $0.983867$ |
| $3$ | $0$ | $-0.500000$ | $-3.732051$ | $-2.732051$ | $1$ | $0$ |
| $2.9$ | $0.435890\,i$ | $-0.450000+0.217945\,i$ | $-3.603359-0.971599\,i$ | $-2.603359-0.971599\,i$ | $1$ | $0$ |
| $5$ | $2\sqrt2$ | $-0.085786$ | $-8.881519$ | $-7.881519$ | $5.663429$ | $-4.663429$ |

The residual of the two equations is $0$ in every row, and the amplitudes are those of §*The Matching and the Numbers* to every printed digit, the Klein regime included.

**The currents without an operator.** Because $a=b=\tfrac12$ and $d=ic$, the two bilinears of this basis,

$$
j_0=\sum_k|B_k|^2|a_k|^2=2\sum_k|a_k|^2=1+4|c|^2,\qquad
j_3=2\bigl(-|a|^2-|b|^2+|c|^2+|d|^2\bigr)=4|c|^2-1,
$$

are functions of $|c|^2$ alone, and the incident, reflected and transmitted values are $12.9282$, $-0.9282$ and $5.8541$ at $V_0=0.5$ — the three numbers of §*The Currents, and the Factor That Is Easy to Get Wrong*. The reflectance is $R=|r|^2|j_3(-p)|/j_3(p)$ and the transmittance $T=|t|^2j_3(q)/j_3(p)$, both read off these two lines, and the Klein sign is the sign of $4|c_{\mathrm{tr}}|^2-1$: at $V_0=5$, $c_{\mathrm{tr}}=-0.085786$ gives $j_3=4(0.00736)-1=-0.970564$ against $j_0=1.029436$, a negative transmitted current with positive density. That is the whole paradox in this basis: the transmitted weight sits almost entirely in the first pair, whose contribution to $j_3$ is negative.

**What this reading adds.** The interface condition is two scalar equations on one number $c$ per region, and the matching collapses for a structural reason visible in the coordinates themselves: $a=b$ and $d=ic$ are preserved by every wave of the case, so two of the four equations are copies. In the idempotent basis the same collapse is the statement that two of the four coordinates are zero; here it is the statement that two *relations* hold, and the relations are the ones that the spin-up condition imposes at this axis.

### The Solution in the Coefficient Basis

**Why this basis is the test.** The coefficient basis is $e_t,\vec e_x,\vec e_y,\vec e_z$ with complex coordinates, and it is the one basis of the four that is adapted to nothing in the problem: no element of it is Hermitian, the symmetric form $\mathrm{Sc}(AB)$ is indefinite on it, its real coordinates span $\mathbb{H}$, and the axis sits in the fourth slot. A scattering problem solved here, with the same amplitudes and fluxes, is therefore a scattering problem solved in *any* orthonormal basis with complex coordinates (*The Dirac Equation in an Oriented Orthonormal Basis*, §*Any Oriented Orthonormal Basis, and Why the Coordinates Are Complex*), and that is what the section shows.

**The coordinates.** The change from the column defined above is the same one as in *A Boosted Spin-Half State*,

$$
\begin{pmatrix}a\\ b\\ c\\ d\end{pmatrix}
=\begin{pmatrix}\tfrac12&0&0&\tfrac12\\[2pt] 0&\tfrac i2&\tfrac i2&0\\[2pt] 0&\tfrac12&-\tfrac12&0\\[2pt] \tfrac i2&0&0&-\tfrac i2\end{pmatrix}
\begin{pmatrix}a_P\\ c_P\\ b_P\\ d_P\end{pmatrix},
\qquad \det=-\tfrac14,
$$

with $\tilde\Xi=a\,e_t+b\,\vec e_x+c\,\vec e_y+d\,\vec e_z$.

**Every wave of the case, in one line.** A spin-up plane wave of momentum $q$ in a region of potential $V$ is, in this basis,

$$
\tilde\Xi=\tfrac12\,e_t+\frac{i(E-V+q)}{2m}\,\vec e_x-\frac{E-V+q}{2m}\,\vec e_y+\tfrac i2\,\vec e_z,
\qquad
(a,\,b,\,c,\,d)=\Bigl(\tfrac12,\ \tfrac{i(E-V+q)}{2m},\ -\tfrac{E-V+q}{2m},\ \tfrac i2\Bigr).
$$

The four slots of the three waves are

| slot | incident, $q=p$, $V=0$ | reflected, $q=-p$, $V=0$ | transmitted, $q$, $V_0$ |
|---|---|---|---|
| $a$ | $\tfrac12$ | $\tfrac12$ | $\tfrac12$ |
| $b$ | $\frac{i(E+p)}{2m}=1.866025\,i$ | $\frac{i(E-p)}{2m}=0.133975\,i$ | $\frac{i(E-V_0+q)}{2m}$ |
| $c$ | $-\frac{E+p}{2m}=-1.866025$ | $-\frac{E-p}{2m}=-0.133975$ | $-\frac{E-V_0+q}{2m}$ |
| $d$ | $\tfrac i2$ | $\tfrac i2$ | $\tfrac i2$ |

so the whole momentum and potential dependence sits in one complex number $b$, and every wave has $a=\tfrac12$ and $d=\tfrac i2$: the $t$–$z$ pair is fixed, and the $x$–$y$ pair carries the physics as the single relation $c=ib$. That relation is the spin-up condition $\vec e_z\tilde\Xi=-i\tilde\Xi$ read in this basis; the value conditions would read $c=-ib$, and they hold for no wave of the case, since $m\ne0$.

**The matching, in these slots.** Continuity at $z=0$ is $\tilde\Xi_{\mathrm{inc}}+r\,\tilde\Xi_{\mathrm{ref}}=t\,\tilde\Xi_{\mathrm{tr}}$. The $a$- and $d$-equations are the same equation, $1+r=t$, because all three waves have $a=\tfrac12$ and $d=\tfrac i2$; the $b$- and $c$-equations are the same equation up to the factor $i$, because all three waves have $c=ib$:

$$
1+r=t,\qquad
b_{\mathrm{inc}}+r\,b_{\mathrm{ref}}=t\,b_{\mathrm{tr}},
\qquad b_{\mathrm{inc}}=\tfrac{i(E+p)}{2m},\ \ b_{\mathrm{ref}}=\tfrac{i(E-p)}{2m},\ \ b_{\mathrm{tr}}=\tfrac{i(E-V_0+q)}{2m}.
$$

Dividing the second by $i$ recovers $\frac{E+p}{2m}+r\frac{E-p}{2m}=t\frac{E-V_0+q}{2m}$, which is the $c$-equation of §*The Solution in the Oriented Orthonormal Basis*: the two bases impose the same two scalar conditions because $-ib$ here *is* the oriented coordinate $c$ there. The least-squares residual of the four equations in two unknowns is $2.7\times10^{-16}$ at $V_0=0.5$, $4.7\times10^{-16}$ at $V_0=3$, $7.6\times10^{-16}$ in the gap and $1.8\times10^{-15}$ at $V_0=5$: the system is consistent, which is the numerical form of the collapse.

| $V_0$ | $b_{\mathrm{tr}}$ | $c_{\mathrm{tr}}$ | $r$ | $t$ | $R$ | $T$ |
|---|---|---|---|---|---|---|
| $0.5$ | $1.309017\,i$ | $-1.309017$ | $0.474033$ | $1.474033$ | $0.016133$ | $0.983867$ |
| $3$ | $-0.500000\,i$ | $0.500000$ | $-3.732051$ | $-2.732051$ | $1$ | $0$ |
| $2.9$ | $-0.217945-0.450000\,i$ | $0.450000-0.217945\,i$ | $-3.603359-0.971599\,i$ | $-2.603359-0.971599\,i$ | $1$ | $0$ |
| $5$ | $-0.085786\,i$ | $0.085786$ | $-8.881519$ | $-7.881519$ | $5.663429$ | $-4.663429$ |

the amplitudes and fluxes of §*The Matching and the Numbers* to every printed digit, the Klein regime included.

**The currents, as one number squared.** With $|a|^2+|d|^2=\tfrac12$ and $|b|=|c|$ for every wave, the two bilinears of this basis,

$$
j_0=2\sum_k|a_k|^2=1+4|b|^2,\qquad
j_3=2\bigl(-|a|^2+|b|^2+|c|^2-|d|^2\bigr)=4|b|^2-1,
$$

are functions of $|b|^2$ alone — the same two functions of the same number that the oriented basis wrote of $|c|^2$, because $|b|=|c|$. The three states at $V_0=0.5$ give $j_3=12.928203$, $-0.928203$ and $5.854102$, with $j_0=14.928203$, $1.071797$ and $7.854102$; the reflectance and the transmittance are $R=|r|^2|j_3(-p)|/j_3(p)$ and $T=|t|^2j_3(q)/j_3(p)$ as before.

**The Klein sign, in this basis.** At $V_0=5$ the transmitted number is $b_{\mathrm{tr}}=-0.085786\,i$, so $|b_{\mathrm{tr}}|^2=0.007360$ and

$$
j_3=4(0.007360)-1=-0.970563,\qquad j_0=1+4(0.007360)=1.029437 :
$$

a negative current with a positive density. Since $4|b|^2=(E-V_0+q)^2/m^2$, the sign is one inequality: $j_3<0$ exactly when $|E-V_0+q|<m$, which is the Klein regime $V_0>E+m$; $j_3=0$ exactly when $|E-V_0+q|=m$, which is the threshold $q=0$ and the whole gap, where $|b|=\tfrac12$ and $j_0=2$ — the numbers of the row $V_0=2.9$ above; and $j_3>0$ below the threshold.

**What this reading adds.** The interface condition is one equation on one complex number per region, and the reason it is one and not two is visible in the slots: the $t$–$z$ pair of every wave is the same fixed pair $(\tfrac12,\tfrac i2)$, so the equations that come from it are a single equation $1+r=t$, while the pair that carries the momentum is a single complex number $b$ with its mirror $c=ib$. In the oriented basis the same two facts read $a=b=\tfrac12$ and $d=ic$; here they read $d=ia=\tfrac i2$ and $c=ib$. The two readings are the same two relations permuted by the change of coordinates, and the four matching conditions collapse to two in either, for the same reason: a spin-up wave at this axis has only two free complex numbers, and no basis can change that.

## The Solution in the Peirce Bispinor Basis

*The residual names printed below — the corner coordinates, the idempotent glyphs, the minimal left ideals and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*

### The Dictionary

*The dictionary.** The four corner coordinates of $\tilde\Xi$ are the four entries of the chiral column,

$$
(a,c,b,d)=(\xi_1,\xi_2,\chi_1,\chi_2),
\qquad
\tilde\Xi_L=a\tilde\Pi_{\mathrm{id},++}+c\vec\Pi_{\mathrm{nil},-+},\quad
\tilde\Xi_R=b\vec\Pi_{\mathrm{nil},+-}+d\tilde\Pi_{\mathrm{id},--},
$$

at a residual of $1.4\times10^{-15}$ on a generic element at a generic momentum (§*Checks*). So the two matching conditions of §*The Solution in the Oriented Orthonormal Basis* are the four coefficients of one element, and the continuity of the field is the continuity of the element.

### The Matching and the Numbers

**One equation, four coefficients.** Write the three plane waves as elements by the dictionary,

$$
\tilde\Xi_{\mathrm{inc}}=u_{\mathrm{el}}(p)\,e^{ipz},
\qquad
\tilde\Xi_{\mathrm{ref}}=r\,u_{\mathrm{el}}(-p)\,e^{-ipz},
\qquad
\tilde\Xi_{\mathrm{tr}}=t\,u_{\mathrm{el}}(q)\,e^{iqz},
$$

with $u_{\mathrm{el}}$ the element whose corner coordinates are the column $u$. Continuity at $z=0$ is the single element equation

$$
u_{\mathrm{el}}(p)+r\,u_{\mathrm{el}}(-p)=t\,u_{\mathrm{el}}(q),
$$

solved for the two numbers $r$ and $t$ by least squares on the four complex coefficients; the residual of the solution is $2.2\times10^{-16}$ at $V_0=0.5$, $8.9\times10^{-16}$ at $V_0=3$ and $1.3\times10^{-15}$ at $V_0=5$. The solution is

| $V_0$ | $r$ | $t$ | $R$ | $T$ |
|---|---|---|---|---|
| $0.5$ | $0.474033$ | $1.474033$ | $0.016133$ | $0.983867$ |
| $3$ | $-3.732051$ | $-2.732051$ | $1.000000$ | $0$ |
| $5$ | $-8.881519$ | $-7.881519$ | $5.663429$ | $-4.663429$ |

the same numbers as the column, to every printed digit. What the corpus changes is not the answer but the object the answer is about; §*The Four Readings Agree, Number by Number* says why the four answers cannot differ.

**The current, in one bilinear.** The corpus does not need a current operator. The conserved current is the bilinear (*The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit*, §*The bilinears*)

$$
j_0=2\,\mathrm{Sc}\!\left(\tilde\Xi^*\tilde\Xi\right),
\qquad
j_3=2\,\mathrm{Sc}\!\left(\tilde\Xi^*\vec e_z\tilde\Xi\vec e_z\right),
$$

and the three states above give $j_3=12.9282$, $-0.9282$ and $5.8541$ at $V_0=0.5$, which are the three numbers of §*The Four Regimes, Worked*. The ratio of two bilinears is the reflectance, and the bilinears are read off the elements with no reference to a matrix, a spinor index or a gamma:

$$
R=\frac{|r|^2\,|j_3(-p)|}{j_3(p)},
\qquad
T=\frac{|t|^2\,j_3(q)}{j_3(p)} .
$$

**What the corpus adds, stated once.** Three things, and none of them is a different number.

*One element, one matching.* The four matching conditions are the four coefficients of one element, so the interface condition is a single equation between two elements rather than a pair of conditions on two blocks. The blocks are a reading of the element, not two objects that have to be matched separately.

*The potential is a shift in the symbol, not a new term.* The step does not introduce a potential term into the equation; it changes the number $E$ inside the single action. In the column the same statement is the substitution $E\to E-qV_0$ inside $\not p$, and both are one line. What the corpus makes visible is that the potential and the energy enter through the same slot of the same action, which is why the step is a *shift* and not a coupling.

*The current is a bilinear of the field.* No current operator is introduced, so no question arises about its ordering, its eigenvalues or its interpretation. The reflectance is a ratio of two numbers computed from two elements.

**Where the corpus is silent.** It has nothing to say about the Klein paradox beyond the arithmetic, and this article does not add anything: the negative transmitted current is the arithmetic of $j_3(q)$ for $E-V_0<-m$, and the interpretation of that arithmetic is the standard one. The article's only remark is that the corpus computes the same negative number with the same one bilinear, so the paradox is not an artefact of the matrix representation.

## The Four Readings Agree, Number by Number

**The same numbers from four computations.** The column is solved by matching two components at the interface; the element is solved by least squares on four corner coefficients; in the oriented basis of §*The Solution in the Oriented Orthonormal Basis* the same matching collapses to two scalar equations on one coordinate per region; and in the coefficient basis of §*The Solution in the Coefficient Basis* it collapses to the same two equations on the momentum-carrying coordinate $b$. The four return the same amplitudes and the same fluxes:

| | Dirac column | element $\tilde\Xi$, corner | oriented basis | coefficient basis |
|---|---|---|---|---|
| unknowns | $r$, $t$, in the two non-zero components | four coefficients, two of them zero | $r$, $t$, through the single coordinate $c$ per region | $r$, $t$, through the single coordinate $b$ per region |
| conditions imposed | two matching equations | four equations, solved by least squares | two equations, $1+r=t$ and $c_{\mathrm{inc}}+r\,c_{\mathrm{ref}}=t\,c_{\mathrm{tr}}$ | two equations, $1+r=t$ and $b_{\mathrm{inc}}+r\,b_{\mathrm{ref}}=t\,b_{\mathrm{tr}}$, which is the pair above divided by $i$ |
| residual | $0$ | $2.2\times10^{-16}$, $8.9\times10^{-16}$, $1.3\times10^{-15}$ | $0$ | $2.7\times10^{-16}$, $4.7\times10^{-16}$, $1.8\times10^{-15}$ |
| amplitudes and fluxes | $0.474033$, $1.474033$, $0.016133$, $0.983867$ | same | same | same |

and the four regimes are

| $V_0$ | $r$ | $t$ | $R$ | $T$ | regime |
|---|---|---|---|---|---|
| $0.5$ | $0.474033$ | $1.474033$ | $0.016133$ | $0.983867$ | below the step |
| $3$ | $-3.732051$ | $-2.732051$ | $1$ | $0$ | at the threshold |
| $2.9$ | $-3.603359-0.971599\,i$ | $-2.603359-0.971599\,i$ | $1$ | $0$ | in the gap |
| $5$ | $-8.881519$ | $-7.881519$ | $5.663429$ | $-4.663429$ | Klein |

in all four notations, digit for digit.

**Why the four must agree.** The matching is four linear conditions on four coefficients, and the dictionary $(a,c,b,d)=(\xi_1,\xi_2,\chi_1,\chi_2)$ is an invertible change of basis; the change to the oriented coordinates is the invertible matrix of $\det=4i$, and the change to the coefficient coordinates one of $\det=-\tfrac14$. A linear system solved in four bases has the same solution, so the four computations are one linear system read in four notations and not four theories of the step. The current makes the same point without any basis at all: under the dictionary the corpus bilinear $j_3=2\,\mathrm{Sc}(\tilde\Xi^*\vec e_z\tilde\Xi\vec e_z)$ is exactly the column's $\psi^\dagger\gamma_{0}\gamma_{3}\psi$, and $j_0=2\,\mathrm{Sc}(\tilde\Xi^*\tilde\Xi)$ is exactly $\psi^\dagger\psi$. So the ratio $j_3/j_0$ is *identically* the column's $\langle\alpha_3\rangle=\psi^\dagger\alpha_3\psi/\psi^\dagger\psi$: the four currents are one bilinear written with four sets of coordinates, and in the coefficient basis the ratio is the plainly readable $\dfrac{4|b|^2-1}{4|b|^2+1}$, with $j_0=1+4|b|^2$.

**What a disagreement would tell you.** Had the four readings differed, the cause would be a bug — a mis-signed $\vec e_x$ in the potential term, a dictionary that orders the blocks wrongly, a dropped factor of $E-V_0$ in the transmitted symbol, an exchanged $\vec e_x$ and $\vec e_y$ in the third basis, a factor $i$ dropped between the two pairs in the fourth — and not new physics, because all four readings impose the same boundary condition on the same first-order equation. Computing four times is worth it precisely because each reading uses different machinery, so a mistake in one is unlikely to be reproduced in the others.

## Checks

All numbers were recomputed in the coefficient basis over $\mathbb C$, with the units represented by $2\times2$ matrices and left and right multiplication built as $4\times4$ matrices. Residuals are Euclidean maxima.

| statement | residual |
|---|---|
| continuity of the column at the step, $V_0=0.5$ | $0$ (exact solve of the $2\times2$ system) |
| continuity of the element at the step, $V_0=0.5$ | $2.2\times10^{-16}$ |
| the same, $V_0=3$ | $8.9\times10^{-16}$ |
| the same, $V_0=5$ | $1.3\times10^{-15}$ |
| $R+T=1$, $V_0=0.5$ | $1.1\times10^{-12}$ |
| $R+T=1$, $V_0=5$ | $1.4\times10^{-12}$ |
| $T=0$ and $R=1$ in the gap, $V_0=2.9$ and $2.0$ | $0$ (the transmitted current vanishes identically) |
| corpus $j_3$ equals the column $j$ on the three states | $0$ |
| spin-down sector gives the same $R$ and $T$ | $1.8\times10^{-15}$ |
| corner coordinates equal the chiral column, generic $\vec p$ | $1.4\times10^{-15}$ |
| continuity of the element in the coefficient basis, $V_0=0.5$ | $2.7\times10^{-16}$ |
| the same, $V_0=3$ | $4.7\times10^{-16}$ |
| the same, $V_0=5$ | $1.8\times10^{-15}$ |
| four coefficient-basis equations in two unknowns are consistent, all four regimes | $2.7\times10^{-16}$, $4.7\times10^{-16}$, $7.6\times10^{-16}$, $1.8\times10^{-15}$ |
| gap: $\lvert b_{\mathrm{tr}}\rvert=\tfrac12$ and $j_0=2$, $V_0=2.9$ | $5.6\times10^{-17}$ |
| coefficient-basis $j_3/j_0=(4\lvert b\rvert^2-1)/(4\lvert b\rvert^2+1)$ equals $p/E$ on the incident state | $0$ |

## Summary

An electron of mass $m=1$, energy $E=2$ ($p=\sqrt3$) and spin polarised along its direction of motion meets a sharp electrostatic step of height $V_0$ in one dimension, solved four times — the column, the element $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$, the oriented orthonormal basis and the coefficient basis. The step is spin-blind, so the spin stays polarised; the first-order equation matches one datum at the junction, the field; and the four heights $V_0=0.5$, $3$, $2.9$, $5$ give the four regimes (below the step, at the threshold $V_0=E+m$, in the gap $E-m<V_0<E+m$, above the gap) with reflectance $0.0161$, $1$, $1$ and $5.663$. The four readings agree because $R$ and $T$ are ratios of currents $j=\psi^{\dagger}\gamma_{0}\gamma_{3}\psi$, which is the corpus's bilinear $2\,\mathrm{Sc}(\tilde\Xi^{*}\vec e_z\tilde\Xi\vec e_z)$.

**The failure locus.** Above the gap the transmitted wave has $\Omega<0$ and $q<0$, its current is negative, the reflectance exceeds one and $R+T=1$ still holds: the extra reflected current is supplied by the step, which is not a passive wall once $V_0>E+m$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $V_0$ | the step height, a pure electrostatic potential |
| $p,q$ | the momenta in the two regions, $p^2=E^2-m^2$, $q^2=(E-V_0)^2-m^2$ |
| $r,t$ | reflected and transmitted amplitudes |
| $R,T$ | $\|j_{\mathrm{ref}}\|/j_{\mathrm{inc}}$ and $j_{\mathrm{trans}}/j_{\mathrm{inc}}$ |
| $j$ | $\psi^\dagger\gamma_{0}\gamma_{3}\psi$, the one-dimensional current |
| $\tilde{\mathcal P}$ | $iEe_t+\vec p$, the wave element of a plane wave |
| $\mathcal D(\tilde{\mathcal P})$ | $iE\tilde X\vec e_x-\sum_{\imath} ip_{\imath}\vec e_{\imath}\tilde X\vec e_y$ |
| $j_3$ | $2\,\mathrm{Sc}(\tilde\Xi^*\vec e_z\tilde\Xi\vec e_z)$ |

## Further Reading

- [The Dirac Equation in an Oriented Orthonormal Basis](the-dirac-equation-in-an-oriented-orthonormal-basis.html), for the naming of the oriented orthonormal basis, its four Hermitian units, its Gram matrix and the change of coordinates used in §*The Solution in the Oriented Orthonormal Basis*.

*Matrix Representations Conventions* for the chiral basis and the gammas; *Algebra and Element Conventions* for the units; *Operator and Calculus Conventions* for the plane-wave symbol; *The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism* for the substitution $\tilde\nabla_\Phi\to\tilde\nabla_\Phi+2\pi iq\tilde A_\Phi$ and for the statement that the potential enters as a left multiplication.

*The Free Dirac Equation in Biquaternionic Form* for the chiral pair; *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit* for the action $\mathcal D$, the plane-wave amplitudes and the bilinears.

*Worked Case: The Two Components, the Two Ideals and the Norm* for the corner coordinates; *A Boosted Spin-Half State* for the other one-parameter problem in which the same dictionary and the same element-valued operators are used.
