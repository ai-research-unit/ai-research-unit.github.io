# __The Polar Word and the General Solution in the Biquaternionic Schrödinger Equation__

## Introduction

**Two objects, and a reader who merges them.** *The Schrödinger Equation in Biquaternionic Polar Variables* writes two displays that look like the same statement:

$$
\tilde\Xi=\varrho\,e^{i\alpha}\,\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r},
\qquad\qquad
\tilde\Xi(t')=\tilde Q(t')\,\tilde\Xi(0),
\qquad
\tilde Q(t')=\exp\Bigl(-i\frac{2\pi \tilde H_\Psi t'}{h}\Bigr).
$$

The first is a parametrization of the field. The second is the solution of the equation. This note separates them and keeps them apart.

**The difference in one sentence.** The first holds for every $N$-regular element of $\mathbb{B}$, whether or not it solves anything. The second holds only for the elements that solve the Schrödinger equation, and it says what they do in time. The first is a chart on the algebra; the second is the flow of the equation in that chart.

**Why the note is needed.** A display with an amplitude, a phase, a boost and a rotor reads like an ansatz. Madelung's substitution $\tilde\Xi=A\,e^{\frac{2\pi iS}{h}}e_t$ is an ansatz: it names a class of fields and it drops six parameters. The word names no class and drops nothing. The reader who takes it for an ansatz takes it for a solution, and then asks how a solution can be a change of coordinates.

**The four questions answered here.** First, in what sense the word is a parametrization and not a solution. Second, in what sense the propagator formula is the general solution. Third, how the two connect: the composition $\tilde Q\tilde\Xi$, read back in the chart. Fourth, whether the two unit factors $\tilde U_{\Psi,\mathrm b}$ and $\tilde u_{\mathrm r}$ are the identity, when they are, and why the propagator's own boost is the identity.

**What was checked, and how.** Every statement below was recomputed on a hundred random cases in a biquaternion arithmetic independent of the corpus's formulas. The word was rebuilt from the four coordinates and compared with the element; the flow was applied and the coordinates were re-extracted; the derivative laws were checked against finite differences. The residuals are collected in §*The Checks*.

**Conventions.** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1$ and $\vec e_{\imath}^{2}=-e_t$; $i$ is the central scalar imaginary; $\natural$ is quaternion conjugation and $*$ the Hermitian one; $\mathrm{Sc}$ is the coefficient of $e_t$, and $2\,\mathrm{Sc}$ is the trace of the $2\times2$ image; $\langle\tilde X\rangle_{\natural}=\tilde X\tilde X^{\natural}$ is the quaternionic norm and $N(\tilde X)=\langle\tilde X\rangle_{\natural}$ its value, which is the determinant of the image. The Hamiltonian is $\tilde H_\Psi=h_t\,e_t+i\vec h_\Psi$ with $h_t\in\mathbb{R}$ and $\vec h_\Psi\in\mathbb{R}^{3}$, so $\tilde H_\Psi^{*}=\tilde H_\Psi$. Time is $t'$ and the parent's material length is $r'_t=c\,t'$; the note uses $t'$ only. The two frequencies that recur are

$$
\omega_t=\frac{2\pi h_t}{h},
\qquad
\omega_\Psi=\frac{2\pi |\vec h_\Psi|}{h},
\qquad
\vec u_\Psi=\frac{\vec h_\Psi}{|\vec h_\Psi|}\ \ (\vec h_\Psi\neq0).
$$

## 1. The Word Is a Parametrization

### 1.1 A chart, not a solution

**The word is a map from eight numbers to one element.** It is

$$
\digamma_{\mathrm{plr}}:(\varrho,\alpha,\theta_{\mathrm{rpd}},\vec u_{\mathrm b},\theta_{\mathrm r},\vec u_{\mathrm r})\longmapsto \varrho\,e^{i\alpha}\exp\Bigl(i\frac{\theta_{\mathrm{rpd}}}{2}\vec u_{\mathrm b}\Bigr)\exp\Bigl(\frac{\theta_{\mathrm r}}{2}\vec u_{\mathrm r}\Bigr).
$$

The eight numbers are one positive scale, one angle, one rapidity, one unit vector, a second angle and a second unit vector; the two vectors carry two parameters each. The element has four complex coefficients, that is eight real components. The map is a bijection on the units once the branches are fixed (§1.3), so it neither adds an object nor drops a datum.

**A parametrization is not a solution, because the two objects have different domains.** A parametrization is a map from a parameter space to the field space. A solution is a map from time to the field space. To compare them one must compose: a solution becomes a curve $t'\mapsto(\varrho(t'),\alpha(t'),\dots)$ in the parameter space. The word alone supplies no such curve. Nothing in $\varrho\,e^{i\alpha}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ says how any of the eight numbers depends on $t'$; the equation says it.

**The complex analogue is exact.** Every nonzero complex number is $z=\varrho\,e^{i\theta}$. That is a change of coordinates on $\mathbb{C}^{\times}$, not a solution of the Cauchy–Riemann equations, and not a statement about any particular holomorphic function. The word is the same construction with eight coordinates instead of two. It is defined on the units of $\mathbb{B}$, which is the biquaternionic analogue of $\mathbb{C}^{\times}$.

**The test that settles it.** Take a constant field, $\tilde\Xi(t')=\tilde X$ for all $t'$. Its word exists at every time, because $\tilde X$ is a unit for a generic choice. It does not solve the equation unless $\tilde H_\Psi\tilde X=0$. One example, with $\tilde X=(0.3+0.4i,\ 0.1-0.2i,\ 0.5,\ 0.2i)$ and $\tilde H_\Psi=0.4\,e_t+i(0.1,0.2,0.3)$, has the word $(\varrho,\alpha,\theta_{\mathrm{rpd}},\theta_{\mathrm r})=(0.4778,\ 0.534,\ 1.603,\ 1.528)$ and fails the equation by $\lVert\tilde H_\Psi\tilde X\rVert=0.428$. The word is there; the solution is not. A parametrization is exactly the kind of object that exists where the solution does not.

### 1.2 What the word does not do

**It does not restrict the field.** An ansatz is a proper subset of the fields, and it is introduced to make an equation solvable. The word is the whole set of units. The Schrödinger field lies in that set at every time or at none (§1.4), so the word restricts nothing.

**It does not determine the time dependence.** Four of the eight coordinates are angles or axes, and the equation moves them at rates that depend on the Hamiltonian. Two fields with the same scale and the same rapidity and different rotors are different fields, and the flow moves them differently. The word is a label of the field, not a law for it.

**It brings nothing in behind the element.** No module, no ideal, no projector, no column stands behind the four factors. This is the discipline the parent article states in its introduction, and the parametrization does not weaken it: the product of the four factors is the element.

### 1.3 The branches, and where the word is two-to-one

**The scale and the phase.** $N=\langle\tilde\Xi\rangle_{\natural}=\varrho^{2}e^{2i\alpha}$ fixes $\varrho=\sqrt{|N|}>0$ and $2\alpha\equiv\operatorname{Arg}N\pmod{2\pi}$. With the principal argument in $(-\pi,\pi]$ and $\alpha$ taken in $(-\pi/2,\pi/2]$, the phase is unique.

**The rotor.** $\tilde u_{\mathrm r}=\exp(\frac{\theta_{\mathrm r}}{2}\vec u_{\mathrm r})$ is a point of the unit three-sphere, parametrized by $\theta_{\mathrm r}\in[0,2\pi)$ and $\vec u_{\mathrm r}\in S^{2}$. The axis is undefined at $\theta_{\mathrm r}=0$ and at $\theta_{\mathrm r}=2\pi$, where the rotor is $e_t$ and $-e_t$.

**The one ambiguity that matters below.** A shift

$$
\alpha\longmapsto\alpha+\pi,
\qquad
\tilde u_{\mathrm r}\longmapsto-\tilde u_{\mathrm r}
$$

leaves the element unchanged, because $e^{i\pi}=-e_t$ is central. The strip for $\alpha$ removes the ambiguity, but it reappears every time the phase is allowed to run: when $\alpha$ crosses the edge of the strip, the representative jumps by $\pi$ and the rotor absorbs a sign. Every additive statement about $\alpha$ below is therefore a statement modulo $\pi$, and every statement about $\tilde u_{\mathrm r}$ is a statement about the element up to that sign.

### 1.4 The domain

**The word exists exactly on the units.** $N(\tilde\Xi)\neq0$ is necessary and sufficient, and the cone $N=0$ is a set of real codimension two in an eight-dimensional real space. Two facts make the domain harmless here. A generic element is a unit. The flow preserves the cone, because $\langle\tilde Q\tilde\Xi\rangle_{\natural}=\langle\tilde Q\rangle_{\natural}\langle\tilde\Xi\rangle_{\natural}$ and $\langle\tilde Q\rangle_{\natural}$ is a unit of the centre, so a field is a unit at every time or at none. The parametrization is therefore total on the fields that occur, and the equation itself makes sense on the cone: only the chart fails there.

**What the flow conserves is the modulus of the determinant, and not the determinant.** The quaternionic norm is multiplicative, and the propagator's is not $e_t$:

$$
\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=e^{-2i\omega_t t'},
\qquad
\langle\tilde Q\tilde\Xi\rangle_{\natural}=e^{-2i\omega_t t'}\langle\tilde\Xi\rangle_{\natural},
$$

so $N$ itself turns with the central phase while $|N|=\varrho^{2}$ is constant exactly. The two norms say different things about the propagator, and the difference is not an inconsistency: the Hermitian norm is trivial, $\tilde Q\tilde Q^{*}=e_t$, and the quaternionic norm is not. The statements were checked separately, the first to $4.4\times10^{-16}$ and the second to $1.4\times10^{-15}$. The determinant's phase running at $-2\omega_t$ is the same fact as $\alpha$ running at $-\omega_t$, since $N=\varrho^{2}e^{2i\alpha}$; it is one invariant read twice, and it is the reason the scale is frozen while the phase is not.

### 1.5 Why the confusion is easy

**The word has the shape of the substitution that solves the central case.** For a central field the word collapses to $\varrho\,e^{i\alpha}(\pm e_t)$, and the equation becomes the pair

$$
\frac{\partial S}{\partial t'}+\frac{|\vec\nabla_\Phi S|^{2}}{2m}+V+Q=0,
\qquad
\frac{\partial A^{2}}{\partial t'}+\vec\nabla_\Phi\cdot\Bigl(A^{2}\frac{\vec\nabla_\Phi S}{m}\Bigr)=0,
$$

with $A=\varrho$, $S=\frac{h}{2\pi}\alpha$. Those are Madelung's equations, and they are a rewriting of the equation for that class. A reader who meets the four-factor word after Madelung reads it as the same kind of object. It is not: Madelung's form is the word restricted to the central class, where the boost and the rotor have collapsed (§4.2).

**The word is a coordinate system, and coordinates are not dynamics.** The rest of this note is the dynamics written in those coordinates.

## 2. The General Solution

### 2.1 The statement

**For a time-independent Hamiltonian the solution is the exponential of the generator applied to the initial field.** It is

$$
\boxed{\;\tilde\Xi(t')=\tilde Q(t')\,\tilde\Xi(0),
\qquad
\tilde Q(t')=\exp\Bigl(-i\frac{2\pi \tilde H_\Psi t'}{h}\Bigr)\;}
$$

for every $\tilde\Xi(0)\in\mathbb{B}$. The formula is exact. It is not a perturbation, not a semiclassical approximation, and not restricted to an ideal or a sector.

**Why it is exact.** The equation is $i \frac{h}{2\pi}\,\partial_{t'}\tilde\Xi=\tilde H_\Psi\tilde\Xi$ with $\tilde H_\Psi$ independent of $t'$. Differentiating the display gives

$$
i \frac{h}{2\pi}\,\partial_{t'}\tilde\Xi
=i \frac{h}{2\pi}\,\Bigl(-i\frac{2\pi \tilde H_\Psi}{h}\Bigr)\tilde Q\tilde\Xi(0)
=\tilde H_\Psi\tilde Q\tilde\Xi(0)
=\tilde H_\Psi\tilde\Xi,
$$

and $\tilde Q(0)=e_t$. The check is one line and it was confirmed on a hundred random pairs $(\tilde H_\Psi,t')$ with residual at machine precision.

**What "general" means, and what it does not.** It means that the initial element is arbitrary: no condition on $N$, no projector, no declared axis, no spinor ideal. The equation is complex-linear and its flow is a one-parameter group of complex-linear maps of $\mathbb{B}$, and $\tilde Q$ is that group. It does not mean that the Hamiltonian is arbitrary: $h_t$ and $\vec h_\Psi$ are numbers here, so the equation is an ordinary differential equation in $t'$, exactly as the parent article states. When the coefficients contain $\nabla$, the same display holds coefficient by coefficient and $\tilde Q$ is an operator; that is the differential case of the companion article on the hydrogen atom.

**The name "the parent's solution" is the source of the trouble.** It suggests an object imported from elsewhere. It is the answer to this equation. The parent article calls it *Solution*; this note calls it the general solution, which is what it is.

### 2.2 The word of the propagator

**The propagator is a central phase times a real rotor, and nothing else.** Since the scalar and the vector parts of $\tilde H_\Psi$ commute,

$$
\tilde Q(t')=\exp(-i\omega_t t')\exp\Bigl(\omega_\Psi t'\,\vec u_\Psi\Bigr)
=\exp(-i\omega_t t')\bigl(\cos\theta\,e_t+\sin\theta\,\vec u_\Psi\bigr),
\qquad
\theta=\omega_\Psi t'.
$$

The second factor is $\exp(\theta\vec u_\Psi)$ with $\vec u_\Psi$ a real unit pure quaternion, so $\vec u_\Psi^{2}=-e_t$ and the exponential is $\cos\theta+\sin\theta\,\vec u_\Psi$: a bounded rotation, not a hyperbolic boost. Reading the word off the display, with the subscript Q marking the propagator's own data,

$$
r_Q=1,
\qquad
\tilde U_{\Psi,\mathrm b,Q}=e_t,
\qquad
\alpha_Q=-\omega_t t',
\qquad
\tilde u_{Q}=\cos\theta\,e_t+\sin\theta\,\vec u_\Psi,
\qquad
\theta_{\mathrm r,Q}=2\theta=2\omega_\Psi t'.
$$

**Four of the eight parameters are frozen, at every time and for every Hamiltonian.** The scale is one and the boost is the identity, so the rapidity is zero and the boost's axis carries nothing: those four coordinates are fixed. The phase and the rotor's angle run, at $\omega_t$ and $2\omega_\Psi$, and the rotor's axis is the Hamiltonian's own. Nothing else is present: the propagator's word carries no fourth quantity.

**The factor of two is the word's, not the parent's.** $\cos\theta+\sin\theta\,\vec u_\Psi$ is a rotor of angle $2\theta$, because a unit quaternion $\cos(\theta_{\mathrm{exm}}/2)+\sin(\theta_{\mathrm{exm}}/2)\vec u$ turns vectors through $\theta_{\mathrm{exm}}$. The parent writes $\theta$; the word writes $\theta_{\mathrm r}=2\theta$. The same element is read once as a half-angle and once as an angle.

### 2.3 The eigenvalues, the mean and the gap

**The symbol has two eigenvalues, each twice.** For $\tilde H_\Psi=h_t\,e_t+i\vec h_\Psi$ the left multiplication $L_{\tilde H_\Psi}$ has characteristic roots

$$
\lambda_\pm=h_t\pm|\vec h_\Psi|,
$$

each of multiplicity two, and both real. The computation was checked on a hundred random Hamiltonians against the eigenvalues of the $4\times4$ array of left multiplication, to $2.7\times10^{-15}$.

**The propagator's two rates are the mean and the gap.** The phase runs at $-\omega_t$, minus the mean $(\lambda_++\lambda_-)/2$. The rotor's angle runs at $2\omega_\Psi$, the gap $\lambda_+-\lambda_-$; its half-angle runs at half the gap. A direction carried by the metric rotates at the gap, because a direction turns at twice the half-angle. These are the two frequencies of the propagator's word, and the word has no third.

## 3. From the Word to the Solution

### 3.1 The composition

**The link between (1) and (2) is the product $\tilde Q\tilde\Xi$, read back in the chart.** Write the initial field in its word and multiply on the left by the propagator:

$$
\tilde Q\,\tilde\Xi(0)
=\Bigl(e^{i\alpha_Q}\tilde u_Q\Bigr)\Bigl(\varrho\,e^{i\alpha}\,\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r}\Bigr)
=\varrho\,e^{i(\alpha+\alpha_Q)}\,\bigl(\tilde u_Q\,\tilde U_{\Psi,\mathrm b}\,\tilde u_Q^{\natural}\bigr)\bigl(\tilde u_Q\,\tilde u_{\mathrm r}\bigr).
$$

The second equality is an identity: $\tilde u_Q\tilde u_Q^{\natural}=e_t$ was inserted, and the central phase and the real scale were moved to the front, which they may be because they are central.

**The rotor does not pass through the boost.** A real rotor and a Hermitian boost commute only when their axes are parallel or one of the two is trivial. In general $\tilde u_Q\tilde U_{\Psi,\mathrm b}\neq\tilde U_{\Psi,\mathrm b}\tilde u_Q$, so the word of $\tilde Q\tilde\Xi$ is not the word of $\tilde\Xi$ with $\tilde u_Q$ moved to the front. The rotor is applied on both sides of the boost, and what that does is rotate the boost's axis and leave everything else alone:

$$
\tilde u_Q\,\tilde U_{\Psi,\mathrm b}\,\tilde u_Q^{\natural}
=\cosh\frac{\theta_{\mathrm{rpd}}}{2}+i\sinh\frac{\theta_{\mathrm{rpd}}}{2}\bigl(\tilde u_Q\,\vec u_{\mathrm b}\,\tilde u_Q^{\natural}\bigr).
$$

**Reading the parameters off the product.**

$$
\boxed{\;r'=\varrho,
\qquad
\theta_{\mathrm{rpd}}'=\theta_{\mathrm{rpd}},
\qquad
\alpha'\equiv\alpha+\alpha_Q\ (\mathrm{mod}\ \pi),
\qquad
\tilde U_{\Psi,\mathrm b}'=\tilde u_Q\,\tilde U_{\Psi,\mathrm b}\,\tilde u_Q^{\natural},
\qquad
\tilde u_{\mathrm r}'=\tilde u_Q\,\tilde u_{\mathrm r}\;}
$$

with $\alpha_Q=-\omega_t t'$. The congruence is the one of §1.3: the representative of $\alpha$ is taken in $(-\pi/2,\pi/2]$, and when the running phase leaves the strip, the rotor absorbs a sign.

**The product is the answer, and it is the whole answer.** The element $\tilde Q\tilde\Xi(0)$ is the solution; the five formulas are its word. Nothing else is needed: the solution is (1) at time zero, transported by $\tilde Q$, and re-read in the coordinates of (1).

### 3.2 The eight parameters, one at a time

| Parameter | Law | Value at $t'=0$ | Character |
|---|---|---|---|
| scale $\varrho$ | $\varrho(t')=\varrho(0)$ | arbitrary $>0$ | frozen |
| rapidity $\theta_{\mathrm{rpd}}$ | $\theta_{\mathrm{rpd}}(t')=\theta_{\mathrm{rpd}}(0)$ | arbitrary $\ge0$ | frozen |
| phase $\alpha$ | $\alpha(t')\equiv\alpha(0)-\omega_t t'\ (\mathrm{mod}\ \pi)$ | arbitrary | runs at minus the mean |
| boost axis $\vec u_{\mathrm b}$ | $\tilde u_Q(t')\,\vec u_{\mathrm b}(0)\,\tilde u_Q^{\natural}(t')$ | arbitrary | precesses at the gap |
| rotor $\tilde u_{\mathrm r}$ | $\tilde u_Q(t')\,\tilde u_{\mathrm r}(0)$ | arbitrary | left multiplication |
| rotor angle $\theta_{\mathrm r}$ | read from $\tilde u_{\mathrm r}'$ | arbitrary | not additive (§3.3) |
| rotor axis $\vec u_{\mathrm r}$ | read from $\tilde u_{\mathrm r}'$ | arbitrary | not transported (§3.3) |

**Two are frozen and six move.** The scale and the rapidity are constants of the motion. The phase, the rotor, its angle and its axis, and the boost's axis all move. The count is the one the parent article gives, and it follows from the composition without any further input.

**The two frozen parameters are the two invariants.** The equation preserves the quaternionic norm in modulus and the Hermitian norm in value:

$$
|\langle\tilde\Xi(t')\rangle_{\natural}|=\varrho^{2},
\qquad
\rho(t')=2\,\mathrm{Sc}\bigl(\tilde\Xi(t')^{\dagger}\tilde\Xi(t')\bigr)=2r^{2}\cosh\theta_{\mathrm{rpd}}.
$$

The first gives $\varrho$, the second gives $\theta_{\mathrm{rpd}}$ once $\varrho$ is known. Both are unchanged in the flow, to $10^{-15}$ in the checks. The six that move are the ones no norm reads, which is the statement that the rotor and the axes are frame data.

### 3.3 The derivative laws

**At the level of the elements the laws are linear and exact.** Differentiating the composition gives

$$
\frac{d\tilde u_{\mathrm r}}{dt'}=\omega_\Psi\,\vec u_\Psi\,\tilde u_{\mathrm r},
\qquad
\frac{d\tilde U_{\Psi,\mathrm b}}{dt'}=\omega_\Psi\bigl[\vec u_\Psi,\tilde U_{\Psi,\mathrm b}\bigr],
\qquad
\frac{d\alpha}{dt'}=-\omega_t,
\qquad
\frac{dr}{dt'}=0,
\qquad
\frac{d\theta_{\mathrm{rpd}}}{dt'}=0,
$$

where $[\ ,\ ]$ is the commutator. The first is a left multiplication, not a similarity: the rotor is transported, not conjugated. The second is a commutator, and it is why the boost's rapidity survives while its axis does not: the commutator with a fixed vector rotates the vector part and annihilates the scalar part. Both were checked against finite differences, to $1.6\times10^{-6}$ and $3.1\times10^{-6}$ relative with a step $10^{-6}$.

**The axes obey one law.** Because $\tilde u_Q\vec v\tilde u_Q^{\natural}$ turns any vector through $2\theta$ about $\vec u_\Psi$,

$$
\frac{d\vec u_{\mathrm b}}{dt'}=2\omega_\Psi\,\vec u_\Psi\times\vec u_{\mathrm b},
$$

checked to $3.4\times10^{-6}$ against a finite difference. The same law holds for every real direction the field carries, $\vec u_s=\tilde u_{\mathrm r}\vec u_{s,0}\tilde u_{\mathrm r}^{\natural}$:

$$
\frac{d\vec u_s}{dt'}=2\omega_\Psi\,\vec u_\Psi\times\vec u_s.
$$

The angular velocity is $2\omega_\Psi$, the gap, not half of it.

**The chart does not diagonalise the flow, and that is the point.** The element laws above are laws for the *elements* $\tilde U_{\Psi,\mathrm b}$ and $\tilde u_{\mathrm r}$. The laws for their coordinates are not linear, because the parameters are Euler-like angles and the flow is a left action. One example is enough. The rotor angle $\theta_{\mathrm r}$, read in the fixed frame, satisfies at $t'=0$

$$
\frac{d\theta_{\mathrm r}}{dt'}=2\omega_\Psi\cos\theta_{\mathrm{axr}},
$$

where $\theta_{\mathrm{axr}}$ is the angle between the rotor's axis and $\vec u_\Psi$. The sign follows the branch, not the physics: the branch $(\theta_{\mathrm r},\vec u_{\mathrm r})\mapsto(\theta_{\mathrm r}+2\pi,\vec u_{\mathrm r})$ replaces $\tilde u_{\mathrm r}$ by $-\tilde u_{\mathrm r}$, which the shift $\alpha\mapsto\alpha+\pi$ absorbs, and the derivative changes sign with it. The element law $\tilde u_{\mathrm r}(t')=\tilde u_Q(t')\tilde u_{\mathrm r}(0)$ carries no such ambiguity. The angle is therefore not driven at the gap unless the two axes are parallel, and over time it oscillates rather than grows: in one run with $$h=2\pi$$ and $|\vec h_\Psi|=0.83$, the values at $t'=0,1,\dots,6$ were $4.72,\,4.79,\,3.71,\,2.42,\,4.87,\,4.61,\,3.43$. The additive law

$$
\theta_{\mathrm r}(t')=\theta_{\mathrm r}(0)+2\omega_\Psi t'
$$

is not a law of the field's word. It is a law of the propagator's word, where the initial rotor is trivial, and it holds for the field only when the field's rotor starts trivial or its axis is the Hamiltonian's axis.

**The reason is structural, and it is not a defect of the calculation.** A product of two rotors is a third rotor whose angle is not the sum of the two angles: for rotations through $a$ and $b$ about axes at angle $\theta_{\mathrm{axr}}$,

$$
\cos\frac{\theta_{\mathrm r}'}{2}=\cos\frac{a}{2}\cos\frac{b}{2}-\sin\frac{a}{2}\sin\frac{b}{2}\cos\theta_{\mathrm{axr}}.
$$

The composition law of the group is not the addition of the coordinates. The element-level law $\tilde u_{\mathrm r}(t')=\tilde u_Q(t')\tilde u_{\mathrm r}(0)$ is exact and needs no qualification beyond the branch sign; the coordinate law is not.

**The clean statement about the rotor is about the frame it carries.** In the frame that co-rotates with $\tilde u_Q$, the rotor is constant:

$$
\tilde u_Q^{\natural}(t')\,\tilde u_{\mathrm r}(t')=\tilde u_{\mathrm r}(0),
$$

to $2.9\times10^{-15}$. The rotor does not run; the frame does. This is the precise content of "the rotor is carried by the propagator's rotor".

### 3.4 The one-line answer to "how do you get from (1) to (2)"

**You do not derive one from the other, because they are different kinds of object.** (1) is a chart; (2) is a flow. The link is the composition: take the word at $t'=0$, multiply on the left by $\tilde Q(t')$, and read the product back in the chart. The result is (1) with the five evolved parameters of §3.1. In that sense (2) is (1) at time zero plus the propagator, re-expressed in the coordinates of (1).

## 4. Are $\tilde U_{\Psi,\mathrm b}$ and $\tilde u_{\mathrm r}$ Equal to One?

### 4.1 No, and the flow says exactly how they move

**They are not the identity in general, and the flow does not set them to the identity.** It transforms them:

$$
\tilde U_{\Psi,\mathrm b}'=\tilde u_Q\,\tilde U_{\Psi,\mathrm b}\,\tilde u_Q^{\natural},
\qquad
\tilde u_{\mathrm r}'=\tilde u_Q\,\tilde u_{\mathrm r}.
$$

The boost is conjugated and the rotor is multiplied on the left. Neither operation is the identity map, and neither is trivial on a generic field.

**The two operations do different things to the two factors.** Conjugation rotates the boost's axis and preserves its rapidity; left multiplication composes the rotor with the propagator's rotor. The first is a similarity, the second is not, and the difference is why the boost keeps a constant rapidity while the rotor keeps no constant angle.

### 4.2 They are trivial exactly in the central case

**A field is central when $\tilde\Xi=\Xi_t\,e_t$ with $\Xi_t\in\mathbb{C}$.** Its word collapses to

$$
\varrho=|\Xi_t|,
\qquad
\tilde U_{\Psi,\mathrm b}=e_t,
\qquad
\tilde u_{\mathrm r}=\pm e_t,
\qquad
\alpha\equiv\arg\Xi_t\ (\mathrm{mod}\ \pi),
$$

checked on a hundred random central fields to $4.4\times10^{-16}$. Two of the four factors have collapsed: the boost is the identity and the rotor is a sign, so the word is a scale, a phase and a sign. This is Madelung's pair with $A=\varrho$ and $S=\frac{h}{2\pi}\alpha$.

**The sign of the rotor is the branch of the angle.** With $\alpha$ in $(-\pi/2,\pi/2]$, a central field whose argument lies outside the strip needs $\tilde u_{\mathrm r}=-e_t$. The sign is not a physical datum; it is the half-turn branch of the double cover, and it is the same ambiguity as $\alpha\mapsto\alpha+\pi$ in §1.3.

**The central class is not invariant under a general Hamiltonian.** If $\vec h_\Psi\neq0$ then $\tilde H_\Psi\tilde\Xi$ has a vector part, so a central field leaves the centre at once. The class is invariant exactly when $\tilde H_\Psi$ is central, that is when $\vec h_\Psi=0$. In the check, a central field evolved with $h_t=0.3$ and $\vec h_\Psi=(0.2,0,0)$ acquired a vector part of norm $0.304$ in time $0.9$, while the same field evolved with $\vec h_\Psi=0$ stayed central to machine precision.

**So the answer to "are they one?" is: only for the fields whose word has collapsed, and those fields are not stable under the flow unless the Hamiltonian is central too.**

### 4.3 The propagator's boost is $e_t$, for a structural reason

**The propagator's word has no boost at all.** The reason is the exponent. With $\tilde H_\Psi=h_t\,e_t+i\vec h_\Psi$ Hermitian,

$$
-i\frac{2\pi \tilde H_\Psi}{h}=-\frac{2\pi i h_t}{h}\,e_t+\frac{2\pi \vec h_\Psi}{h}.
$$

The first term is an imaginary scalar and the second is a real vector. Exponentiating,

$$
\tilde Q(t')=\exp(-i\omega_t t')\,\exp\bigl(\omega_\Psi t'\,\vec u_\Psi\bigr)
=\exp(-i\omega_t t')\bigl(\cos\theta\,e_t+\sin\theta\,\vec u_\Psi\bigr).
$$

**A real vector in the exponent gives a rotation; an imaginary vector gives a boost.** For a real unit pure quaternion $\vec u$,

$$
\exp(\theta\vec u)=\cos\theta\,e_t+\sin\theta\,\vec u,
\qquad
\exp(i\theta\vec u)=\cosh\theta\,e_t+i\sinh\theta\,\vec u.
$$

The first is bounded and periodic; the second is unbounded and hyperbolic. The propagator's exponent has a real vector part, so its non-central factor is a rotor and its boost is $e_t$.

**This is a property of the propagator, not of the field.** The field's boost $\tilde U_{\Psi,\mathrm b}$ is read from the field's Hermitian part, and it is non-trivial whenever $\tilde\Xi\tilde\Xi^{*}$ has a non-zero imaginary vector part. The propagator conjugates that boost and does not remove it. The two statements — "the propagator's boost is trivial" and "the field's boost is trivial" — are independent, and only the first is true in general.

**The same reason gives the propagator its unitarity.** $\tilde Q\tilde Q^{*}=e_t$ because the two factors are a central phase and a real rotor. The triviality of the boost and the unitarity of the propagator are one fact, read twice.

### 4.4 The one-line answer

**$\tilde U_{\Psi,\mathrm b}$ and $\tilde u_{\mathrm r}$ are not set to one by the flow.** The flow transforms them, $\tilde U_{\Psi,\mathrm b}'=\tilde u_Q\tilde U_{\Psi,\mathrm b}\tilde u_Q^{\natural}$ and $\tilde u_{\mathrm r}'=\tilde u_Q\tilde u_{\mathrm r}$, with $\tilde u_Q$ the propagator's rotor. They are trivial only for a central field, and a central field stays central only under a central Hamiltonian. The propagator's own boost is trivial for a different reason — its generator has a real vector part, and the exponential of a real vector is a rotation, not a boost — and that is a property of the propagator, not of the field.

## 5. A Worked Case

**One field, three times.** Take

$$
h_t=0.62,
\qquad
\vec h_\Psi=(0.31,-0.18,0.44),
\qquad
\tilde\Xi(0)=0.9-0.3i,\ 0.4+0.7i,\ -0.2+0.1i,\ 0.5-0.6i,
$$

in the order $(e_t,\vec e_x,\vec e_y,\vec e_z)$, so $\omega_t=0.62$ and $\omega_\Psi=0.5675$. The word of the evolved field is

| $t'$ | $\varrho$ | $\theta_{\mathrm{rpd}}$ | $\alpha$ | $\theta_{\mathrm r}$ | $\vec u_{\mathrm b}$ | $\vec u_{\mathrm r}$ |
|---|---|---|---|---|---|---|
| $0.0$ | $0.832574965408$ | $1.827048186382$ | $-0.553574$ | $1.395334$ | $(0.7815,0.5909,-0.2001)$ | $(-0.0359,-0.2877,0.9570)$ |
| $0.8$ | $0.832574965408$ | $1.827048186382$ | $-1.049574$ | $2.186851$ | $(0.1875,0.9171,0.3518)$ | $(0.1579,-0.4817,0.8620)$ |
| $1.6$ | $0.832574965408$ | $1.827048186382$ | $-1.545574$ | $3.022618$ | $(-0.5154,0.5171,0.6834)$ | $(0.2755,-0.5852,0.7626)$ |

**The table reads as the laws say.** The scale and the rapidity do not move in the first ten digits. The phase advances by exactly $0.62\times0.8=0.496$ per step, which is $-\omega_t\Delta t'$. Both axes move, and the rotor angle moves by $0.7915$ and $0.8358$ over the two steps, not by the $2\omega_\Psi\Delta t'=0.908$ that the additive law would give. The two invariants are constant: $|\langle\tilde\Xi\rangle_{\natural}|=0.6931810730$ and $\rho=4.4200000000$ at all three times.

## 6. Where Each Statement Comes From

**Hermitian versus anti-Hermitian.** The equation's generator is $-\frac{2\pi i\tilde H_\Psi}{h}$. Hermitian elements exponentiate to $*$-unitary ones, so the flow preserves the Hermitian norm. Inside the word, the boost is the Hermitian factor and the rotor is the real unitary one, and the two behave differently because they sit in the two sectors: $\tilde U_{\Psi,\mathrm b}\in\mathbb{B}_{\Psi}$ and $\tilde u_{\mathrm r}$ in the real quaternion subalgebra.

**Why the real rotor cancels in both norms.** The rotor satisfies $\tilde u_{\mathrm r}\tilde u_{\mathrm r}^{\natural}=e_t$ and $\tilde u_{\mathrm r}\tilde u_{\mathrm r}^{*}=e_t$, and it commutes with the central factor because it is real. So it cancels in $\langle\tilde X\rangle_{\natural}$ and in $2\,\mathrm{Sc}(\tilde X^{\dagger}\tilde X)$. That is why neither norm reads it: the quaternionic norm sees the scale and the phase, and the Hermitian norm sees the scale and the boost.

**Why conjugation preserves the rapidity.** $\tilde u_Q\tilde U_{\Psi,\mathrm b}\tilde u_Q^{\natural}$ has the same $e_t$ coefficient as $\tilde U_{\Psi,\mathrm b}$, namely $\cosh(\theta_{\mathrm{rpd}}/2)$, and the same vector coefficient up to the rotation of $\vec u_{\mathrm b}$. Rapidity is a scalar under conjugation; the axis is a vector.

**Why the central phase is the only scalar that runs.** The central factor is $e^{i\alpha}$, and the only central datum in the Hamiltonian is $h_t$. So the phase can run at $\omega_t$ and at nothing else. The gap is carried by the vector part, and the vector part can only move the frame. That is the two-rate structure in one sentence.

**How this meets the path integral.** The path-integral articles write the evolution operator as $\tilde Q(r'_t)=\exp(-ik'_t r'_t)e_t$ and the position kernel as $Ke_t$, a scalar times $e_t$, and they say so explicitly because their Hamiltonian is central. That is this note's $\tilde Q$ in the case $\vec h_\Psi=0$: the rotor $\tilde u_Q$ is $e_t$, the word of the propagator is a phase alone, and the kernel is a scalar. With $\vec h_\Psi\neq0$ the same object carries the rotor, the word does not collapse, and the kernel is no longer a scalar times $e_t$ but a matrix element of a non-central element. The two treatments agree on the central case and differ only in what the rotor does.

## 7. The Checks

**The list, with the largest residual in each case.** A hundred random samples per row unless stated.

| Check | Residual |
|---|---|
| word rebuilt from the four coordinates | $1.6\times10^{-15}$ relative |
| $i \frac{h}{2\pi}\,\partial_{t'}\tilde Q=\tilde H_\Psi\tilde Q$ | machine precision |
| propagator's word: $\varrho=1$, boost $=e_t$ | $2.2\times10^{-16}$ |
| propagator's word: $\alpha=-\omega_t t'$, $\tilde u_Q$ up to sign | $2.2\times10^{-16}$, $3.6\times10^{-16}$ |
| $\tilde u_{\mathrm r}(t')=\tilde u_Q(t')\tilde u_{\mathrm r}(0)$ up to sign | $2.2\times10^{-15}$ |
| co-rotating rotor constant | $2.9\times10^{-15}$ |
| boost rapidity constant | $5.3\times10^{-15}$ |
| boost axis $=\tilde u_Q\vec u_{\mathrm b}\tilde u_Q^{\natural}$ | $9.4\times10^{-16}$ |
| $d\vec u_{\mathrm b}/dt'=2\omega_\Psi\vec u_\Psi\times\vec u_{\mathrm b}$ | $3.4\times10^{-6}$ relative, step $10^{-6}$ |
| $d\tilde u_{\mathrm r}/dt'=\omega_\Psi\vec u_\Psi\tilde u_{\mathrm r}$ | $1.6\times10^{-6}$ relative |
| $d\tilde U_{\Psi,\mathrm b}/dt'=\omega_\Psi[\vec u_\Psi,\tilde U_{\Psi,\mathrm b}]$ | $3.1\times10^{-6}$ relative |
| eigenvalues $h_t\pm|\vec h_\Psi|$, each twice | $2.7\times10^{-15}$ |
| central word, $\varrho$, $e_t$, $\pm e_t$, $\alpha\equiv\arg\Xi_t$ | $4.4\times10^{-16}$ |
| half turn, $\tilde Q=-\exp(-i\omega_t t')$ at $\omega_\Psi t'=\pi$ | $5.7\times10^{-16}$ |
| both norms constant in the flow | $1.1\times10^{-15}$, $6.9\times10^{-16}$ |
| $\langle\tilde Q\rangle_{\natural}=e^{-2i\omega_t t'}$ and $\langle\tilde Q\tilde\Xi\rangle_{\natural}=e^{-2i\omega_t t'}\langle\tilde\Xi\rangle_{\natural}$ | $4.4\times10^{-16}$, $1.4\times10^{-15}$ |
| $\tilde Q\tilde Q^{*}=e_t$ (Hermitian norm) | $4.5\times10^{-16}$ |
| $d\alpha/dt'=-\omega_t$ | $3.4\times10^{-9}$ |
| additive rotor angle, generic axes | fails, deviation up to $2.97$ rad |

**What the failure means.** One row is not an identity and is not expected to converge: the additive rotor angle (§3.3). It fails because the composition of two rotations is not the addition of their angles. The companion statement, that the rotor's axis is not the transported axis (deviation up to $1.41$ rad), is not tabulated because it is a negative result and has no residual to converge. Both are the content of §3.3, not defects of the arithmetic.

**One more check, on the domain.** A hundred random fields were evolved and $|\langle\tilde\Xi\rangle_{\natural}|$ was constant in every case, so no field crossed the cone. A field placed on the cone at $t'=0$, such as $(i,1,0,0)$ with $N=0$, has no word at any time: the formulas divide by $|N|$ and the rapidity diverges as the cone is approached.

## 8. Corrections and Open Points

**1. A correction in the parent article's central case.** The parent writes $2\alpha\equiv\arg\Xi_t\pmod{\pi}$. The correct statement is

$$
\alpha\equiv\arg\Xi_t\ (\mathrm{mod}\ \pi),
$$

equivalently $2\alpha\equiv2\arg\Xi_t\pmod{2\pi}$, because $\alpha=\frac12\operatorname{Arg}(\Xi_t^{2})$ and halving a congruence modulo $2\pi$ leaves a congruence modulo $\pi$. A counterexample is immediate: $\Xi_t=e^{2i}$ gives $\alpha=-1.1416$, and $2\alpha=-2.2832$ is not congruent to $2$ modulo $\pi$. The check over a hundred random central fields gives $4.4\times10^{-16}$ for the corrected form. The one-token correction has been applied to the parent article.

**2. The rotor's angle is not linear, and the parent's sentence needs the qualifier.** The parent states $d\theta_{\mathrm r}/dt'=2|\vec h_\Psi|\frac{2\pi}{h}$ for the field's rotor angle. That is the propagator's rate. The field's angle runs at $2\omega_\Psi\cos\theta_{\mathrm{axr}}$ at $t'=0$ and oscillates in general (§3.3). The exact law is $\tilde u_{\mathrm r}(t')=\tilde u_Q(t')\tilde u_{\mathrm r}(0)$; the additive law is the special case of a trivial rotor or a parallel axis. The sentence belongs to the propagator's word, not to the field's.

**3. "The rotor's axis precesses at the gap" is loose.** What precesses is the frame the rotor carries. The axis of the composite $\tilde u_Q\tilde u_{\mathrm r}$ is a combination of the transported old axis, the Hamiltonian axis and their cross product; it deviates from the transported axis by up to $1.41$ rad in the check. The boost's axis does precess, because it is conjugated and not multiplied.

**4. The general solution is exact for constant coefficients.** With $\nabla$ in $h_t$ or $\vec h_\Psi$ the display holds coefficient by coefficient and $\tilde Q$ is an operator; the note does not treat that case, and neither does the parent's solution section.

**5. What is not settled.** The physical reading of a rapidity that is constant while its axis turns is open: a constant rapidity on a moving axis is not yet a velocity, because nothing in the equation selects the axis. The non-Hermitian generator and the relativistic limit are the two other open points the parent records, and the word is the natural place to test them: an imaginary part in $h_t$ makes $\varrho$ run, and a real part in $\vec h_\Psi$ makes the boost leave $e_t$.

## Summary

The polar word $\tilde\Xi=\varrho\,e^{i\alpha}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ is a parametrization of the units of $\mathbb{B}$, not a solution of the Schrödinger equation. It is a bijection between eight real coordinates and eight real components once the branches are fixed, it exists exactly on the complement of the zero-divisor cone, and it holds for every field, solution or not. A constant field has a word and fails the equation; that is the difference in one example.

The general solution is $\tilde\Xi(t')=\tilde Q(t')\tilde\Xi(0)$ with $\tilde Q=\exp(-\frac{2\pi i\tilde H_\Psi t'}{h})$, exact for a time-independent Hamiltonian and for every initial element. The propagator's word is a central phase times a rotor, with scale $1$ and boost $e_t$ frozen; its phase runs at $-\omega_t$ and its rotor's angle at $2\omega_\Psi$, the mean and the gap of the two eigenvalues $h_t\pm|\vec h_\Psi|$.

The two are linked by the composition $\tilde Q\tilde\Xi$, re-read in the chart: $\varrho$ and $\theta_{\mathrm{rpd}}$ are frozen, the phase runs, the rotor is multiplied on the left and the boost is conjugated. Six of the eight coordinates move and two are not coordinates but invariants: $\varrho$ is the fourth root of the conserved $|N|$, and $\theta_{\mathrm{rpd}}$ is the conserved Hermitian norm over $2r^{2}$. The determinant itself is not conserved; it turns with the central phase, $\langle\tilde\Xi(t')\rangle_{\natural}=e^{-2i\omega_t t'}\langle\tilde\Xi(0)\rangle_{\natural}$, which is the same statement as the phase running at $-\omega_t$. The chart does not diagonalise the flow: the element laws are linear, the coordinate laws are not, and the rotor's angle is additive only when the axes are parallel.

$\tilde U_{\Psi,\mathrm b}$ and $\tilde u_{\mathrm r}$ are not the identity. They are the identity only for a central field, and a central field is invariant only under a central Hamiltonian. The propagator's boost is $e_t$ for a different reason: its generator has a real vector part, and the exponential of a real vector is a rotation. That is a property of the propagator; the field's boost is non-trivial in general, and the propagator conjugates it rather than removing it.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\ \vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^{2}=-e_t$ |
| $i$ | Central scalar imaginary |
| $\tilde\Xi$ | The field: one element of $\mathbb{B}$ |
| $\tilde H_\Psi=h_t\,e_t+i\vec h_\Psi$ | Hermitian Hamiltonian |
| $h_t,\ \vec h_\Psi$ | Its real scalar and real vector parts |
| $\omega_t=\frac{2\pi h_t}{h},\ \omega_\Psi=\frac{2\pi \lvert\vec h_\Psi\rvert}{h}$ | The mean rate and the gap rate |
| $\vec u_\Psi=\vec h_\Psi/\lvert\vec h_\Psi\rvert$ | The Hamiltonian axis |
| $N(\tilde\Xi)=\langle\tilde\Xi\rangle_{\natural}$ | Determinant; the word exists iff $N\neq0$ |
| $\langle\tilde Q\rangle_{\natural}=e^{-2i\omega_t t'}$ | The propagator's quaternionic norm, not $e_t$ |
| $\langle\tilde Q\tilde\Xi\rangle_{\natural}=e^{-2i\omega_t t'}\langle\tilde\Xi\rangle_{\natural}$ | The determinant law; $\lvert N\rvert$ is the invariant |
| $\varrho>0$ | The scale, $\varrho=\sqrt{\lvert N\rvert}$ |
| $\alpha\in(-\pi/2,\pi/2]$ | The central angle, $2\alpha\equiv\operatorname{Arg}N\ (\mathrm{mod}\ 2\pi)$ |
| $\theta_{\mathrm{rpd}},\ \vec u_{\mathrm b}$ | Rapidity and axis of the boost |
| $\theta_{\mathrm r},\ \vec u_{\mathrm r}$ | Angle and axis of the rotor |
| $\tilde U_{\Psi,\mathrm b}=\exp(i\tfrac{\theta_{\mathrm{rpd}}}{2}\vec u_{\mathrm b})$ | The Hermitian positive boost |
| $\tilde u_{\mathrm r}=\exp(\tfrac{\theta_{\mathrm r}}{2}\vec u_{\mathrm r})$ | The real rotor |
| $\tilde Q(t')=\exp(-\frac{2\pi i\tilde H_\Psi t'}{h})$ | The propagator |
| $\tilde u_Q=\cos\theta\,e_t+\sin\theta\,\vec u_\Psi$ | The propagator's rotor, $\theta=\omega_\Psi t'$ |
| $\alpha_Q=-\omega_t t'$ | The propagator's phase |
| $\rho=2\,\mathrm{Sc}(\tilde\Xi^{\dagger}\tilde\Xi)$ | The Hermitian norm (density) |
| $\natural,\ *$ | Quaternion conjugation, Hermitian conjugation |

## Further Reading

- [The Schrödinger Equation in Biquaternionic Polar Variables](../../articles_physics/the-schrodinger-equation-in-biquaternionic-polar-variables.html), for the word, the flow and the central case.
- [The Schrödinger Equation in Biquaternionic Form](../../articles_physics/the-schrodinger-equation-in-biquaternionic-form.html), for the equation and the propagator formula called the solution there.
- [The Complete Polar Decomposition of an N-Regular Biquaternion](../../articles_maths/the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the word and its factors.
- [The Complete Polar Decomposition of an N-Regular Biquaternion](../../articles_maths/the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the boxed formulas of the seven data.
- [The Partition: Two Invariants and Four Regimes](../../articles_physics/the-partition-two-invariants-and-four-regimes.html), for $N$, the units and the cone.
- [The Path Integral and the Schrödinger Equation in Biquaternionic Form](../../articles_physics/the-path-integral-and-the-schrodinger-equation-in-biquaternionic-form.html), for the same evolution operator in the central case, where it is a phase alone and the kernel is $Ke_t$.
- [The Dirac Equation in Biquaternionic Polar Variables](Relativistic%20Quantum%20Theory/the-dirac-equation-in-biquaternionic-polar-variables.html) and [The Klein–Gordon Equation in Biquaternionic Polar Variables](Relativistic%20Quantum%20Theory/the-klein-gordon-equation-in-biquaternionic-polar-variables.html), for the same construction in the two relativistic cases.
