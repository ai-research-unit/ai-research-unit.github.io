# __Worked Case: A Boosted Spin-Zero State__

## Introduction

This worked case takes one concrete problem — a spin-zero particle at rest, boosted along its direction of motion — and solves it twice: with the mainstream complex scalar and the operator $\Box+M^{2}$, and with the corpus's central element $\tilde\Xi=\xi e_t$ and its operator $\Box_\Phi-4\pi^{2}\nu_m^{2}$. The numbers are chosen so that every square root is exact:

$$
m=1,\qquad p=\frac34,\qquad E=\frac54,\qquad
\gamma=\frac{E}{m}=\frac54,\qquad \beta=\frac{p}{E}=\frac35,\qquad \theta_{\mathrm{rap}}=\operatorname{arctanh}\beta=\ln 2 .
$$

The last line is where the arithmetic is concentrated: $\cosh\theta_{\mathrm{rap}}=5/4$ and $\sinh\theta_{\mathrm{rap}}=3/4$, so the rapidity is $\ln2$ and every hyperbolic function of it is rational. The rapidity is written $\theta_{\mathrm{rap}}$, the corpus's letter, so that $\omega$ keeps its one meaning, the angular frequency.

**The question the worked case answers.** What does a boost do to a scalar state? For a spin-half particle the answer has four parts — the components of a column, the spin expectation, the norm, and the chiral fractions — and the boost mixes them, because its generator in the spinor representation is a matrix that acts inside the column ([Worked Case: A Boosted Spin-Half State](worked-case-a-boosted-spin-half-state.html) is that computation). For a scalar there is no column and no matrix: the boost has no internal space to act on, and the only thing it can move is the phase. The worked case shows that the whole of the boost is there, in the phase, and that nothing else moves.

**The answers, in one line each.** The amplitude is invariant. The density grows by $\gamma=5/4$. The flux grows from zero to $\beta\gamma=3/4$. The current is a timelike four-vector of fixed length, and its length is the proper density. The dispersion relation holds in both frames, exactly, because $\gamma^{2}(1-\beta^{2})=1$. The sign of the frequency is preserved, so the particle and the antiparticle readings are frame-independent. And the two computations agree numerically at every one of those points, because the corpus's letters differ from the mainstream's only by the turn of the phase, §*The Dictionary* of [The Klein–Gordon Transition](the-klein-gordon-transition-from-the-complex-scalar-equation-to-the-central-biquaternionic-field.html).

## The Problem

**The state at rest.** In the rest frame a positive-frequency plane wave of amplitude $N$ is a phase turning at the mass frequency and nothing else:

$$
\xi_0=N\,e^{-iMt},
\qquad M=2\pi\nu_m,
\qquad \omega_0=M,\qquad \vec k_0=0,
$$

in the mainstream's letters, and

$$
\tilde\Xi_0=N\,e^{-i\theta_{\mathrm{rst}}}e_t,
\qquad
\theta_{\mathrm{rst}}=2\pi\nu_m r'_t=M t,
\qquad
\tilde P_{\Phi,0}=i\nu_m e_t,
$$

in the corpus's. The two are one object under the identification of the two fields, $r'_t=t$ and $M=2\pi\nu_m$; the corpus writes the rest phase as an angle in turns, the mainstream as an angle in radians, and the two angles are equal because $2\pi\nu_m=M$.

**The boost.** Rapidity $\theta_{\mathrm{rap}}=\ln2$ along $+\vec e_z$, which carries the rest frame to the lab frame with $\gamma=\cosh\theta_{\mathrm{rap}}=5/4$ and $\beta\gamma=\sinh\theta_{\mathrm{rap}}=3/4$. The material momentum element of the state is then

$$
\tilde P_{\Phi}=iEe_t+p\vec e_z,\qquad
E=m\cosh\theta_{\mathrm{rap}}=\frac54,\qquad
p=m\sinh\theta_{\mathrm{rap}}=\frac34,
\qquad
\langle\tilde P_{\Phi}\rangle_{\natural}=-E^{2}+p^{2}=-1=-m^{2}.
$$

**The six questions.** (i) the amplitude in the lab frame; (ii) the density; (iii) the flux; (iv) the invariant length of the current; (v) the dispersion relation; (vi) the sign of the frequency. Each is answered below in both formulations, and §*The Two Answers, Side by Side* collects the answers.

**Why there is nothing to rotate.** A Lorentz transformation acts on a field through the representation carried by the field's index. The scalar has no index: the representation is the trivial one, the generator is the number zero, and the transformation reduces to the change of the argument, $\xi'(x')=\xi(x)$. In the algebra the same fact appears as an invariance: the centre $\mathbb{B}_C=\operatorname{span}_{\mathbb{R}}\{e_t,ie_t\}$ is the commutant of the algebra's action and is preserved by every element of the Lorentz group, so no one-sided multiplication by a boost can move a central value. **The value has no parts, and a transformation that acts on parts has nothing to act on.** That single sentence is the difference between this article and its spin-half sibling, and everything below is its arithmetic.

## The Mainstream Solution

**The transformation law.** The scalar is a Lorentz scalar, so the boost leaves the amplitude and moves the phase four-momentum:

$$
\omega'=\gamma\left(\omega+\beta k_z\right),
\qquad
k_z'=\gamma\left(k_z+\beta\omega\right),
\qquad
k_x'=k_x,\quad k_y'=k_y .
$$

The displayed law is the quoted mainstream component chart written with momentum coordinates $p_{\mu}=(\omega,0,0,k_z)$; in the corpus the same statement is the action of the boost on the wave-number element $\tilde P_{\Phi}=i\omega e_t+\vec k_{\Phi}$ below. It is not an approximation and it holds for every $\omega$, $\vec k$ in the representation, including the negative branch, where $\omega<0$ and the same linear map applies.

**The numbers.** From the rest frame at $\omega=M=2\pi$ and $k_z=0$,

$$
\omega'=\gamma M=\frac54\cdot2\pi=\frac{5\pi}{2},
\qquad
k_z'=\gamma\beta M=\frac34\cdot2\pi=\frac{3\pi}{2},
$$

so the lab-frame wave is

$$
\xi=N\,e^{i\left(\frac{3\pi}{2}z-\frac{5\pi}{2}t\right)},
\qquad
\lambda=\frac{2\pi}{k_z'}=\frac43,
\qquad
v_{\mathrm{ph}}=\frac{\omega'}{k_z'}=\frac53,
\qquad
v_{\mathrm{gr}}=\frac{k_z'}{\omega'}=\frac35 .
$$

Three numbers worth separating. The wavelength is $4/3$, and it is the Compton wavelength over $\gamma\beta$,

$$
\lambda_{\Phi}=\frac{1}{\nu_\Phi}=\frac{1}{\gamma\beta\,\nu_m}=\frac{\lambda_m}{\gamma\beta}=\frac{1}{3/4}=\frac43,
$$

which is the de Broglie relation with the corpus's letters: the boost has shortened the wavelength from the Compton length by the factor $\gamma\beta=3/4$. The phase velocity is $5/3$, above one, and the group velocity is $3/5$, below one; their product is one, and only the second is the speed at which the state's energy travels.

**The dispersion.** One line, and it is the whole reason the boost is a symmetry rather than a deformation:

$$
\omega'^{2}-k_z'^{2}=\gamma^{2}\left(\omega+\beta k_z\right)^{2}-\gamma^{2}\left(k_z+\beta\omega\right)^{2}
=\gamma^{2}\left(1-\beta^{2}\right)\left(\omega^{2}-k_z^{2}\right)=M^{2},
$$

because $\gamma^{2}(1-\beta^{2})=1$ identically. With the numbers: $(5\pi/2)^{2}-(3\pi/2)^{2}=\pi^{2}(25-9)/4=4\pi^{2}=M^{2}$. So an on-shell wave is on shell in every frame, and the mass is the invariant that the boost cannot move.

**The amplitude.** Unchanged, and the statement is structural: $\xi$ has one component and the transformation is the identity on it. This is the point at which the spin-half computation differs, and the difference is worth stating in its own numbers. There $u^{\dagger}u=2m\cosh\theta_{\mathrm{rap}}$ at the boosted momentum and $2m$ at rest, so the norm grows by the same $\gamma=5/4$ — but the growth is carried by the entries, which grow as $\sqrt{(E+p)/m}=\sqrt2$ in one chiral block and $\sqrt{(E-p)/m}=1/\sqrt2$ in the other. Here nothing grows, and the density still does, which tells the reader where the growth lives: in the phase, not in the field's value.

**The current.** With the normalisation of §*The Conserved Current* of the Klein–Gordon transition,

$$
j_{0}=\frac{\omega'}{M}\lvert N\rvert^{2}=\frac54\lvert N\rvert^{2},
\qquad
j_{3}=\frac{k_z'}{M}\lvert N\rvert^{2}=\frac34\lvert N\rvert^{2},
\qquad
j_{\mu}j_{\mu}=\frac{\omega'^{2}-k_z'^{2}}{M^{2}}\lvert N\rvert^{4}=\lvert N\rvert^{4}.
$$

At rest the same formulas give $j_{0}=\lvert N\rvert^{2}$ and $j_{3}=0$, so the density has grown by exactly $\gamma$ and the flux has grown from zero to $\gamma\beta$. **The current is the momentum element over the mass times the density, and a boost acts on it by the material-sector vector representation.** Nothing else has happened: the density's growth is not a compression of the state, it is the time coefficient of a material element whose norm is fixed.

## The Biquaternionic Solution

**The transformation law.** The corpus writes the same boost on the phase four-wave element,

$$
\tilde P_\Phi=iE e_t+\vec\nu_\Phi\;\longmapsto\;iE'e_t+\vec\nu_\Phi^{\,\prime},
\qquad
E'=\gamma\left(E+\beta p_z\right),
\qquad
p_z'=\gamma\left(p_z+\beta E\right),
$$

and the element is otherwise untouched, because $\tilde\Xi=\xi e_t$ is central and every Lorentz transformation in the corpus's writing is a two-sided operation that reduces to the identity on the centre. The reduction is not an extra assumption: the centre commutes with the algebra, so a conjugation that fixes the algebra's units fixes the centre, and the only freedom left is the change of the argument. §*The centre* and §*The Solution Count and the Carrier* of the Klein–Gordon transition are where the invariance is stated and counted.

**The numbers.** From rest, $\tilde P_{\Phi,0}=i\nu_m e_t=i\,e_t$ with $\nu_m=1$,

$$
\tilde P_\Phi=i\frac54e_t+\frac34\vec e_z,
\qquad
\tilde P_\Phi\tilde P_\Phi^{\natural}
=-E^{2}-\vec\nu_\Phi\cdot\vec\nu_\Phi=-\frac{25}{16}+\frac{9}{16}=-1=-\nu_m^{2},
$$

where $\vec\nu_\Phi\cdot\vec\nu_\Phi=-\lvert\vec\nu_\Phi\rvert^{2}=-\nu_\Phi^{2}$ because $\vec e_{\imath}^{\,2}=-e_t$. The product is written through the dot because the corpus's dispersion relations use $\vec\nu_\Phi^{\,2}$ for the *Euclidean* square $\nu_{\Phi x}^{2}+\nu_{\Phi y}^{2}+\nu_{\Phi z}^{2}$, and one glyph must not carry both readings. The shell condition is the corpus's own $\langle\tilde\Upsilon_\Phi\rangle_{\natural}=-\nu_m^{2}$, satisfied at the boosted momentum with the same number that satisfied it at rest.

**The current.** With $\rho_{\mathrm{num}}=\lvert N\rvert^{2}$, $\tilde J_\Phi=(\rho_{\mathrm{num}}/m)\tilde P_\Phi$ gives

$$
\tilde J_\Phi=\lvert N\rvert^{2}\left(i\frac54e_t+\frac34\vec e_z\right),
\qquad
\rho=\frac54\lvert N\rvert^{2},
\qquad
j_z=\frac34\lvert N\rvert^{2},
\qquad
\tilde V_\Phi=\frac{\tilde P_\Phi}{m},
\qquad
\tilde V_\Phi\tilde V_\Phi^{\natural}=-1,
$$

which are the mainstream's three numbers again: the same density, the same flux, and the same unit length of the velocity. The velocity's components — the coefficients of $ie_t$ and $\vec e_z$, which is where the material sector keeps them — are the hyperbolic functions of the rapidity,

$$
V_{0}=\cosh\theta_{\mathrm{rap}}=\frac54,
\qquad
V_{3}=\sinh\theta_{\mathrm{rap}}=\frac34,
\qquad
V_{0}^{2}-V_{3}^{2}=1,
$$

so the boost's parameter and the velocity's components are one datum read twice, which is the corpus's statement $\tilde V_\Phi=\tilde P_\Phi/m$ and the mainstream's $\vec v=\vec k/\omega$ together, the two fractions being one number, $p/E=3/5$, because $\vec k=2\pi\vec\nu_\Phi$ and $\omega=2\pi E$.

**The phase, in the corpus's letters.** The lab-frame wave is

$$
\tilde\Xi=N\,e^{i2\pi\left(\nu_\Phi z-\nu_t'r'_t\right)}e_t,
\qquad
\nu_\Phi=\frac34,\quad\nu_t'=\frac54,\quad\nu_m=1,
$$

with $\lambda_\Phi=1/\nu_\Phi=4/3$ and $\lambda_t=1/\nu_t'=4/5$. The two wavelengths are the inverses of two wave numbers of one phase, and the rest phase is the check that the corpus's angle and the mainstream's are one object:

$$
\theta_{\mathrm{rst}}=2\pi\nu_m r'_t=2\pi r'_t=Mt
\qquad\text{with}\qquad
2\pi\nu_m=2\pi=M,
$$

which is the exchange rate of §*The Dictionary* of the Klein–Gordon transition, applied to the numbers of this worked case.

## The Two Answers, Side by Side

The rest frame and the lab frame, in both sets of letters. Every entry is exact.

| quantity | rest | lab | mainstream expression | corpus expression |
|---|---|---|---|---|
| amplitude | $N$ | $N$ | unchanged, $\xi$ scalar | unchanged, $\xi$ central |
| energy / frequency | $1$ | $5/4$ | $\omega=2\pi$; $\omega'=5\pi/2$ | $\nu_t'=1$; $\nu_t'=5/4$ |
| momentum / wave number | $0$ | $3/4$ | $k=0$; $k'=3\pi/2$ | $\nu_\Phi=0$; $\nu_\Phi=3/4$ |
| $\gamma$ | $1$ | $5/4$ | $\omega'/M$ | $\nu_t'/\nu_m$ |
| $\beta$ | $0$ | $3/5$ | $k'/\omega'$ | $\nu_\Phi/\nu_t'$ |
| density | $1$ | $5/4$ | $j_{0}=\omega'\lvert N\rvert^{2}/M$ | $\rho=\nu_t'\lvert N\rvert^{2}/\nu_m$ |
| flux | $0$ | $3/4$ | $j_{3}=k'\lvert N\rvert^{2}/M$ | $j_z=\nu_\Phi\lvert N\rvert^{2}/\nu_m$ |
| invariant length | $1$ | $1$ | $j_{\mu}j_{\mu}=\lvert N\rvert^{4}$ | $\tilde J_\Phi\tilde J_\Phi^{\natural}=-\rho_{\mathrm{num}}^{2}$ |
| dispersion | $1$ | $1$ | $\omega'^{2}-k'^{2}=M^{2}$ | $\nu_t'^{\,2}-\nu_\Phi^{2}=\nu_m^{2}$ |
| wavelength | $\infty$ | $4/3$ | $2\pi/k'$ | $1/\nu_\Phi$ |
| phase velocity | $\infty$ | $5/3$ | $\omega'/k'$ | $\nu_t'/\nu_\Phi$ |
| group velocity | $0$ | $3/5$ | $k'/\omega'$ | $\nu_\Phi/\nu_t'$ |

The two columns of expressions are the same numbers because $M=2\pi\nu_m$, $\omega=2\pi\nu_t'$ and $k=2\pi\nu_\Phi$; the table is the dictionary of §*The Dictionary* of the Klein–Gordon transition, read as arithmetic on one state.

**The three ratios that carry the physics**, and each is boost-invariant in a different sense.

- $\rho/\rho_{\mathrm{num}}=\gamma$: the density is the time component of a four-vector, so it grows. The proper density does not.
- $j_z/\rho=\beta$: the flux over the density is the speed, and the speed composes by the relativistic law, not by addition.
- $\rho^{2}-j_z^{2}=\rho_{\mathrm{num}}^{2}$: the invariant length, and the statement $\tilde V_\Phi\tilde V_\Phi^{\natural}=-1$ in the corpus's letters.

## What the Boost Cannot Do

**It cannot change the amplitude.** The scalar has no internal space; the paragraph *Why there is nothing to rotate* of §*The Problem* is the reason, and the centre's invariance is the algebra's form of it. In *A Boosted Spin-Half State* the corresponding statement is false, and the two worked cases' numbers differ exactly there.

**It cannot change the sign of the frequency.** A proper orthochronous boost acts on a timelike four-momentum by a linear map that preserves the sign of the time component, because

$$
E'=\gamma\left(E+\beta p_z\right)\ge\gamma\left(E-\lvert p_z\rvert\right)>0
\qquad\text{whenever } E>0 \text{ and } E>\lvert p_z\rvert,
$$

and a massive on-shell momentum satisfies $E>\lvert p_z\rvert$ strictly. The negative branch is the same statement with both sides negated. **So a state that is negative-frequency in one frame is negative-frequency in every frame**, and the particle–antiparticle reading is not a frame-dependent convention. This is worth stating because the opposite is sometimes asserted: the sign of the energy can be flipped by a boost only for a spacelike momentum, and no on-shell massive state has one.

**It cannot change the proper density.** $\rho_{\mathrm{num}}=\lvert N\rvert^{2}$ is a scalar: the algebra's coefficient count is invariant, and no one-sided multiplication by a Lorentz element touches a central coefficient. The mainstream's $\lvert N\rvert^{2}$ is invariant for the same reason, since the transformation is the identity on the field's single component.

**It cannot change the velocity's length, and it composes the velocity relativistically.** Two boosts along one axis with parameters $\beta$ and $\beta'$ give

$$
\beta''=\frac{\beta+\beta'}{1+\beta\beta'},
$$

and with $\beta'=-\beta=-3/5$ the result is $\beta''=0$: the inverse boost returns the state to rest. With the numbers, $(3/5-3/5)/(1-9/25)=0$, and the composition of the two gives back $\gamma''=1$, $E''=1$, $p''=0$ exactly. **The rapidity is the parameter that adds linearly**, $\theta_{\mathrm{rap}}''=\theta_{\mathrm{rap}}+(-\theta_{\mathrm{rap}})=0$, which is the statement that the boost group is abelian along one axis and that the hyperbolic parametrisation is the one in which it is.

## The Two Branches

**The negative-frequency state.** Take the same momentum and the opposite sign of the energy: $E=-5/4$, $p=3/4$. The current is

$$
\rho=-\frac54\lvert N\rvert^{2},
\qquad
j_z=+\frac34\lvert N\rvert^{2},
\qquad
\rho^{2}-j_z^{2}=\lvert N\rvert^{4},
$$

so the density is negative, the flux is positive, and the four-vector is past-directed. Both formulations give the same three numbers, since the current is linear in $\tilde P_\Phi$ and $\tilde P_\Phi$ is linear in $E$.

**The boost of the negative branch.** With the same $\gamma$ and $\beta$,

$$
E'=\frac54\left(-\frac54+\frac35\cdot\frac34\right)=\frac54\left(-\frac54+\frac{9}{20}\right)=-1,
\qquad
p_z'=\frac54\left(\frac34+\frac35\cdot\left(-\frac54\right)\right)=0 .
$$

So the negative-frequency state with $p=3/4$ is carried to the negative-frequency state at rest, $E'=-1=-\nu_m$, $p'=0$. That is the antiparticle's rest frame, and the worked case has produced it by a boost and not by a reinterpretation. **The two branches are two orbits of the same group**, and the boost of one never lands on the other.

**The density on the two branches.** At rest the positive branch has $\rho=+1$ and the negative branch $\rho=-1$, and the same $\lvert N\rvert^{2}$. The pair is the corpus's $\rho=(\nu_t'/\nu_m)\rho_{\mathrm{num}}$ at $\nu_t'=\pm\nu_m$, and the mainstream's $j_{0}=\pm1$. The sign is the sheet's, in both, and no boost moves it.

## Checks

The computations below were done in exact rational and integer arithmetic where the numbers are rational, and in double precision for the transcendental comparisons. Residuals are Euclidean maxima.

| statement | residual |
|---|---|
| $\omega'^{2}-k'^{2}=M^{2}$ at $\omega'=5\pi/2$, $k'=3\pi/2$ | $0$ |
| $\nu_t'^{\,2}-\nu_\Phi^{2}=\nu_m^{2}$ at $\nu_t'=5/4$, $\nu_\Phi=3/4$ | $0$ |
| $\tilde P_\Phi\tilde P_\Phi^{\natural}+\nu_m^{2}$ at the lab momentum | $0$ |
| $\rho-\nu_t'\lvert N\rvert^{2}/\nu_m$ | $0$ |
| $j_z-\nu_\Phi\lvert N\rvert^{2}/\nu_m$ | $0$ |
| $j_{\mu}-\tilde J_{\Phi,\mu}$ component by component | $2.2\times10^{-16}$ |
| $\tilde V_\Phi\tilde V_\Phi^{\natural}+1$ | $1.1\times10^{-16}$ |
| $\beta''=(\beta-\beta)/(1-\beta^{2})$ | $0$ |
| $\theta_{\mathrm{rap}}-\operatorname{arctanh}(3/5)$ at $\theta_{\mathrm{rap}}=\ln2$ | $0$ |
| $e^{\theta_{\mathrm{bst}}/2}$ against $\sqrt2$, $e^{-\theta_{\mathrm{bst}}/2}$ against $1/\sqrt2$ | $2.2\times10^{-16}$ |
| $\cosh^{2}\theta_{\mathrm{rap}}-\sinh^{2}\theta_{\mathrm{rap}}-1$ at $\cosh\theta_{\mathrm{rap}}=5/4$, $\sinh\theta_{\mathrm{rap}}=3/4$ | $0$ |

The last two rows are the only ones that need a transcendental, and they are the check that the rapidity of the problem is $\ln2$: $\operatorname{arctanh}(3/5)=\tfrac12\ln\frac{1+3/5}{1-3/5}=\tfrac12\ln4=\ln2$, and $e^{\ln2}=2$ exactly.

## Summary

A spin-zero particle of mass $m=1$ at rest, with $p=\frac34$, $E=\frac54$, $\gamma=\frac54$, $\beta=\frac35$ and rapidity $\theta_{\mathrm{rap}}=\ln2$, is solved twice — the mainstream scalar with $\Box+M^{2}$ and the corpus's central element $\tilde\Xi=\xi e_t$ with $\Box_\Phi-4\pi^{2}\nu_m^{2}$. The amplitude is invariant, the density grows by $\gamma=\frac54$, the flux grows from zero to $\beta\gamma=\frac34$, the current is a timelike four-vector of fixed length equal to the proper density, and the dispersion holds in both frames because $\gamma^{2}(1-\beta^{2})=1$. The sign of the frequency is preserved, so particle and antiparticle readings are frame-independent, and the boost moves only the phase: a scalar has no internal space to rotate.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\xi=N e^{i(kz-\omega t)}$ | the mainstream complex scalar plane wave |
| $M$ | the mainstream mass, $2\pi\nu_m$ |
| $\omega$, $k$ | the mainstream angular frequency and wave number; $\omega=2\pi\nu_t'$, $k=2\pi\nu_\Phi$ |
| $N$ | the constant complex amplitude; $\lvert N\rvert^{2}=\rho_{\mathrm{num}}$ |
| $j_{\mu}$ | $\frac{i}{2M}\left(\xi^{*}\partial_{\mu}\xi-\xi\partial_{\mu}\xi^{*}\right)$, the mainstream current |
| $\beta$, $\gamma$, $\theta_{\mathrm{rap}}$ | $p/E$, $E/m$ and the rapidity $\operatorname{arctanh}\beta$; $\theta_{\mathrm{rap}}=\ln2$ here |
| $\tilde\Xi=\xi e_t$ | the corpus's central field; $\xi=Ne^{i2\pi(\nu_\Phi z-\nu_t'r'_t)}$ |
| $\nu_m=m$ | the mass wave number; $\nu_m=1$ here |
| $\nu_t'=E$, $\nu_\Phi=p$ | the temporal and spatial wave numbers; $5/4$ and $3/4$ in the lab |
| $\tilde P_\Phi=iEe_t+\vec\nu_\Phi$ | the four-wave element; $i\frac54e_t+\frac34\vec e_z$ in the lab |
| $\rho_{\mathrm{num}}$ | $\lvert N\rvert^{2}$, the proper density, boost-invariant |
| $\tilde J_\Phi=(\rho_{\mathrm{num}}/m)\tilde P_\Phi$ | the corpus current; $i\frac54\lvert N\rvert^{2}e_t+\frac34\lvert N\rvert^{2}\vec e_z$ |
| $\tilde V_\Phi=\tilde P_\Phi/m$ | the four-velocity; $\tilde V_\Phi\tilde V_\Phi^{\natural}=-1$ |
| $\lambda_\Phi=1/\nu_\Phi$, $\lambda_m=1/\nu_m$ | the wavelengths; $4/3$ in the lab, $1$ for the mass |

## Further Reading

- [The Klein–Gordon Transition: From the Complex Scalar Equation to the Central Biquaternionic Field](the-klein-gordon-transition-from-the-complex-scalar-equation-to-the-central-biquaternionic-field.html), for the dictionary, the currents and the norm that this article uses as arithmetic.

- [The Free Klein–Gordon Equation in Biquaternionic Form](the-free-klein-gordon-equation-in-biquaternionic-form.html), for the plane waves, the current and the boxed dispersion.

- [The Three Wavenumbers of a Particle](the-three-wavenumbers-of-a-particle.html), for $\nu_t'$, $\nu_\Phi$ and $\nu_m$, their triangle, and the rest-frame clock $\omega_C=2\pi\nu_m$ that the rest phase turns at.

- [The Charged Spin-Zero Fluid: Vorticity Is the Field Strength](the-charged-spin-zero-fluid.html), for the same current read as density times four-velocity, and for the mechanical momentum.

- [Worked Case: A Boosted Spin-Half State](worked-case-a-boosted-spin-half-state.html), for the same boost on a state that has components, and for the numbers that this article does not have.

- [Frame and Metric Conventions](frame-and-metric-conventions.html), for the boost parameter, the signature and the material coordinates.
