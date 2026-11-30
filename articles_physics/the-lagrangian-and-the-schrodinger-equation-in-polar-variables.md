# __The Lagrangian and the Schrödinger Equation in Polar Variables__

----> <a href="../articles_physics_simplified/the-lagrangian-and-the-schrodinger-equation-in-polar-variables_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

*The Schrödinger Equation in Biquaternionic Polar Variables* substitutes the complete polar decomposition of the field into the equation. This article substitutes the same word into the *action*, and reads the Lagrangian and the Euler–Lagrange equations that come out. The action in element form is the companion's, *The Lagrangian and the Schrödinger Equation*:

$$
S[\tilde\Xi,\tilde\Xi^{*}]=\int \mathrm{d}t'\;\mathrm{Sc}\Bigl[\frac{i h}{4\pi}\bigl(\tilde\Xi^{*}\partial_{t'}\tilde\Xi-(\partial_{t'}\tilde\Xi^{*})\tilde\Xi\bigr)-\tilde\Xi^{*}\tilde H_\Psi\tilde\Xi\Bigr],
$$

with the polar form's variable $t'$, so that the constant multiplying the derivative is $\frac{h}{2\pi}$ and not $\frac{h}{2\pi}\,c$. The word is

$$
\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r},
\qquad
\tilde U_{\Psi,\mathrm b}=\exp\Bigl(i\frac{\theta_{\mathrm{rpd}}}{2}\vec u_{\mathrm b}\Bigr),
\qquad
\tilde u_{\mathrm r}=\exp\Bigl(\frac{\theta_{\mathrm{axr}}}{2}\vec u_{\mathrm r}\Bigr),
$$

with $\varrho>0$, $\theta_{\mathrm{pha}}\in(-\pi/2,\pi/2]$, $\theta_{\mathrm{rpd}}\ge0$, and the two unit real axes $\vec u_{\mathrm b}$, $\vec u_{\mathrm r}$. The word is a bijection from those eight parameters onto the invertibles of $\mathbb{B}$, so the eight parameters are coordinates on the invertibles, and the substitution adds nothing and drops nothing.

**Two cases, and they are not the same calculation.**

*The central field.* $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\varepsilon\,e_t$ with $\varepsilon=\pm1$. The word collapses to three parameters, the kinetic term is $-\frac{h}{2\pi}\,\varrho^{2}\dot\theta_{\mathrm{pha}}$, and the action is Madelung's. This case is closed and standard.

*The general element.* All four factors, with $\theta_{\mathrm{rpd}}\ne0$ and the rotor turning. The kinetic term is not the central one times a function of the rapidity: it carries, in addition, a term in which the rotor's angular velocity is contracted with the boost axis. That cross term is the article's main technical finding, because the naive reading of the polar action, in which the whole kinetic term is a function of the rapidity times $\dot\theta_{\mathrm{pha}}$, is wrong, and it is wrong in a way that the central case cannot show.

**What the article establishes, in four sentences.** The polar Lagrangian is computed exactly: its kinetic term is $-\frac{h}{2\pi} \varrho^{2}\cosh\theta_{\mathrm{rpd}}\,\dot\theta_{\mathrm{pha}}+\tfrac{h}{4\pi}\varrho^{2}\sinh\theta_{\mathrm{rpd}}\,(\vec\Omega\cdot\vec u_{\mathrm b})$, and its potential is $\varrho^{2}\bigl(h_t\cosh\theta_{\mathrm{rpd}}+\sinh\theta_{\mathrm{rpd}}\,(\vec h_\Psi\cdot\vec u_{\mathrm b})\bigr)$. Four of the eight momenta vanish identically, namely those conjugate to $\varrho$, to $\theta_{\mathrm{rpd}}$ and to the two angles of $\vec u_{\mathrm b}$. The Euler–Lagrange equations are equivalent to the parent's equation, because the eight residuals are exactly the eight real components of the equation in the parameter basis, and the word's Jacobian is invertible. Their solution is the parent's flow: $\varrho$ and $\theta_{\mathrm{rpd}}$ constant, $\dot\theta_{\mathrm{pha}}=-\frac{2\pi h_t}{h}$, $\vec\Omega=\frac{2\pi 2\vec h_\Psi}{h}$, and the boost axis fixed in the rotor's own frame.

**The constant setting throughout.** As in the polar parent, the Hamiltonian is a constant element, $\tilde H_\Psi=h_t\,e_t+i\vec h_\Psi$ with $h_t$ and $\vec h_\Psi$ fixed numbers, so that the equation is an ordinary differential equation in $t'$ and its solution is the closed form $\tilde Q(t')=\exp(-i\theta_{\mathrm{evo}})$. The operator setting appears only in the central case, where the action is Madelung's and the operator is the Laplacian; it is stated there and not re-derived. No result is transferred between the two settings.

The angle is $\theta_{\mathrm{evo}}=\frac{2\pi h_t t'}{h}$, the scalar part of the Hamiltonian times the interval over $\frac{h}{2\pi}$. The exponent $-\frac{2\pi i\tilde H_\Psi t'}{h}$ is anti-Hermitian, not the Hamiltonian, and that is what makes it unitary: a purely imaginary scalar part makes the phase a real angle, and a real vector part makes the rotor a unit rotor.

The formalism is that of *The Lagrangian and Hamiltonian Mechanics*, and the action principle is that of *The Non-Quantum Limit of the Action Principle and the Lagrangian*; this article applies the principle to the Schrödinger equation in its polar form.

**Two notational choices, made once.** First, the rotor's angular velocity is the real vector $\vec\Omega$ defined by

$$
\partial_{t'}\tilde u_{\mathrm r}\,\tilde u_{\mathrm r}^{-1}=\tfrac12\vec\Omega,
$$

so that for $\tilde u_{\mathrm r}=\exp(\theta_{\mathrm{axr}}\vec u_{\mathrm r}/2)$ with a fixed axis one has $\vec\Omega=\dot\theta_{\mathrm{axr}}\vec u_{\mathrm r}$. This is the **space-frame** angular velocity: it is the vector about which the rotor turns the axes of the space, and the product is taken with $\tilde u_{\mathrm r}^{-1}$ on the right for that reason. The other order, $\tilde u_{\mathrm r}^{-1}\partial_{t'}\tilde u_{\mathrm r}=\tfrac12\vec\Omega_{\mathrm{body}}$, gives the angular velocity read in the rotor's own frame, and the two are related by the rotation the rotor performs. The rotor equation below is a body-frame statement, and the distinction is what lets it hold with a fixed vector in one frame and a precessing one in the other. Second, the potential symbol is

$$
V=h_t\cosh\theta_{\mathrm{rpd}}+\sinh\theta_{\mathrm{rpd}}\,(\vec h_\Psi\cdot\vec u_{\mathrm b}),
$$

so that the potential term of the Lagrangian is $\varrho^{2}V$. Both symbols are used with these meanings throughout.

## Conventions

**The conventions are restated here so that every sign below is checkable from this page alone.** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, $e_t=1$, $\vec e_{\imath}^{2}=-e_t$, $i$ central; $\mathrm{Sc}$ is the coefficient of $e_t$; $*$ is Hermitian conjugation and $\natural$ quaternion conjugation. The pairing is $\mathrm{Sc}(\cdot^{*}\cdot)$ throughout, as in the companion, and the quaternion conjugate appears only where the parents use it. The density is $\rho_{\mathrm{num}}=2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)=2\varrho^{2}\cosh\theta_{\mathrm{rpd}}$.

## The Action in Polar Variables

### The General Element

The substitution is one differentiation, but the order of the factors matters and is the first place an error enters. Since $\tilde U_{\Psi,\mathrm b}^{*}=\tilde U_{\Psi,\mathrm b}$ and $\tilde u_{\mathrm r}^{*}=\tilde u_{\mathrm r}^{\natural}=\tilde u_{\mathrm r}^{-1}$ for a real unit rotor,

$$
\tilde\Xi^{*}=\varrho\,e^{-i\theta_{\mathrm{pha}}}\,\tilde u_{\mathrm r}^{-1}\,\tilde U_{\Psi,\mathrm b},
$$

with the rotor on the *left*. The other order, $\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}^{-1}$, is a different element, and the difference is not a convention.

**The kinetic term.**

Differentiating the word gives

$$
\partial_{t'}\tilde\Xi=\dot \varrho\,e^{i\theta}\tilde U\tilde u+\varrho\,e^{i\theta}\bigl(i\dot\theta\,\tilde U\tilde u+\partial_{t'}\tilde U\,\tilde u+\tilde U\,\partial_{t'}\tilde u\bigr),
$$

where $\theta=\theta_{\mathrm{pha}}$, $\tilde U=\tilde U_{\Psi,\mathrm b}$ and $\tilde u=\tilde u_{\mathrm r}$ in the computation, and the abbreviations are restored at the end. Multiplying,

$$
\tilde\Xi^{*}\partial_{t'}\tilde\Xi
=\varrho\dot \varrho\;\tilde u^{-1}\tilde U^{2}\tilde u
+i\dot\theta\,\varrho^{2}\;\tilde u^{-1}\tilde U^{2}\tilde u
+\varrho^{2}\;\tilde u^{-1}\bigl(\tilde U\partial_{t'}\tilde U\bigr)\tilde u
+\varrho^{2}\;\tilde u^{-1}\tilde U^{2}\,\partial_{t'}\tilde u .
$$

Now $\mathrm{Sc}(\tilde u^{-1}X\tilde u)=\mathrm{Sc}(X)$ for every $X$, because the scalar part is invariant under any cyclic permutation and $\tilde u^{-1}\tilde u=e_t$. So the four terms are evaluated one by one:

1. $\varrho\dot \varrho\,\mathrm{Sc}(\tilde U^{2})=\varrho\dot \varrho\cosh\theta_{\mathrm{rpd}}$, using $\tilde U^{2}=\cosh\theta_{\mathrm{rpd}}+i\sinh\theta_{\mathrm{rpd}}\,\vec u_{\mathrm b}$.
2. $i\dot\theta\,\varrho^{2}\cosh\theta_{\mathrm{rpd}}$, by the same identity.
3. $\varrho^{2}\,\mathrm{Sc}(\tilde U\partial_{t'}\tilde U)$. With $\tilde U=c+is\vec u_{\mathrm b}$, $c=\cosh(\theta_{\mathrm{rpd}}/2)$ and $s=\sinh(\theta_{\mathrm{rpd}}/2)$, the product $\tilde U\partial_{t'}\tilde U$ has scalar part $\dot\theta_{\mathrm{rpd}}\,cs=\tfrac12\dot\theta_{\mathrm{rpd}}\sinh\theta_{\mathrm{rpd}}$. The term is real.
4. $\varrho^{2}\,\mathrm{Sc}(\tilde U^{2}\partial_{t'}\tilde u\,\tilde u^{-1})$. The last factor is a real pure quaternion, $\tfrac12\vec\Omega$. Of the two pieces of $\tilde U^{2}$, the central $\cosh\theta_{\mathrm{rpd}}$ has no scalar part against a real pure quaternion, and the Hermitian $i\sinh\theta_{\mathrm{rpd}}\vec u_{\mathrm b}$ contributes $i\sinh\theta_{\mathrm{rpd}}\,\mathrm{Sc}(\vec u_{\mathrm b}\tfrac12\vec\Omega)=-\tfrac{i}{2}\sinh\theta_{\mathrm{rpd}}\,(\vec\Omega\cdot\vec u_{\mathrm b})$. The term is imaginary.

Adding, and using $\dot\rho_{\mathrm{num}}=4\bigl(\varrho\dot \varrho\cosh\theta_{\mathrm{rpd}}+\tfrac12 \varrho^{2}\dot\theta_{\mathrm{rpd}}\sinh\theta_{\mathrm{rpd}}\bigr)$ for the density $\rho_{\mathrm{num}}=2\varrho^{2}\cosh\theta_{\mathrm{rpd}}$,

$$
\mathrm{Sc}\bigl(\tilde\Xi^{*}\partial_{t'}\tilde\Xi\bigr)
=\tfrac14\dot\rho_{\mathrm{num}}
+i\,\varrho^{2}\Bigl(\cosh\theta_{\mathrm{rpd}}\,\dot\theta_{\mathrm{pha}}-\tfrac12\sinh\theta_{\mathrm{rpd}}\,(\vec\Omega\cdot\vec u_{\mathrm b})\Bigr).
$$

The real part is a total derivative, exactly as in the element form, and the imaginary part is the whole of the kinetic Lagrangian. The antisymmetrised kinetic term of the action is $-\frac{h}{2\pi}$ times the imaginary part, that is,

$$
\frac{i h}{4\pi}\Bigl(\mathrm{Sc}(\tilde\Xi^{*}\partial_{t'}\tilde\Xi)-\mathrm{Sc}(\partial_{t'}\tilde\Xi^{*}\,\tilde\Xi)\Bigr)
=-\frac{h}{2\pi}\,\varrho^{2}\Bigl(\cosh\theta_{\mathrm{rpd}}\,\dot\theta_{\mathrm{pha}}-\tfrac12\sinh\theta_{\mathrm{rpd}}\,(\vec\Omega\cdot\vec u_{\mathrm b})\Bigr).
$$

So the kinetic Lagrangian is

$$
K=-\frac{h}{2\pi}\,\varrho^{2}\cosh\theta_{\mathrm{rpd}}\,\dot\theta_{\mathrm{pha}}+\frac{h}{4\pi}\varrho^{2}\sinh\theta_{\mathrm{rpd}}\,(\vec\Omega\cdot\vec u_{\mathrm b}).
$$

**The factor is $\cosh\theta_{\mathrm{rpd}}$, and it is not the whole story.** The coefficient of $\dot\theta_{\mathrm{pha}}$ is $-\frac{h}{2\pi} \varrho^{2}\cosh\theta_{\mathrm{rpd}}$, so the metric factor of the phase term is the rapidity's hyperbolic cosine, and it is $1$ on the central field. But the kinetic term is *not* a function of the rapidity times $\dot\theta_{\mathrm{pha}}$: the second term couples the rotor's angular velocity to the boost axis, and it survives at $\dot\theta_{\mathrm{pha}}=0$. A computation that drops it gives an action whose Euler–Lagrange equations have almost no solutions, as the fourth section shows. The cross term is therefore not a refinement; it is part of the leading term.

**A check that isolates the cross term.** Set $\dot\theta_{\mathrm{pha}}=0$, $\dot \varrho=0$, $\dot\theta_{\mathrm{rpd}}=0$, and let only the rotor's angle run, about an axis parallel to $\vec u_{\mathrm b}$. Then $\vec\Omega=\dot\theta_{\mathrm{axr}}\vec u_{\mathrm b}$ and the cross term equals $\tfrac{h}{4\pi}\varrho^{2}\sinh\theta_{\mathrm{rpd}}\,\dot\theta_{\mathrm{axr}}$, which is not zero. Computed from the element, with $\varrho=1.3$, $\theta_{\mathrm{rpd}}=0.8$ and $\dot\theta_{\mathrm{axr}}=1$, the kinetic Lagrangian is $0.7504$ for parallel axes and $0.4747$ for the axes $\vec u_{\mathrm b}$ at the spherical angles $(1.1,1.2)$ and $\vec u_{\mathrm r}$ at $(2.0,1.4)$. The formula gives $0.7504$ and $\tfrac12\varrho^{2}\sinh\theta_{\mathrm{rpd}}\,(\vec u_{\mathrm r}\cdot\vec u_{\mathrm b})=0.7504\times0.6325=0.4747$. The element was evaluated without the formula, and the formula reproduces both numbers.

**The potential term.**

The potential density is

$$
\mathrm{Sc}\bigl(\tilde\Xi^{*}\tilde H_\Psi\tilde\Xi\bigr)
=\varrho^{2}\,\mathrm{Sc}\bigl(\tilde u^{-1}\tilde U\tilde H_\Psi\tilde U\tilde u\bigr)
=\varrho^{2}\,\mathrm{Sc}\bigl(\tilde U\tilde H_\Psi\tilde U\bigr)
=\varrho^{2}\,\mathrm{Sc}\bigl(\tilde H_\Psi\tilde U^{2}\bigr),
$$

the central phase cancelling between $\tilde\Xi$ and $\tilde\Xi^{*}$, the rotor disappearing by cyclicity, and the last step using $\tilde U^{-1}=\tilde U$ and $\mathrm{Sc}(XYZ)=\mathrm{Sc}(ZXY)$. With $\tilde H_\Psi=h_t\,e_t+i\vec h_\Psi$ and $\tilde U^{2}=\cosh\theta_{\mathrm{rpd}}+i\sinh\theta_{\mathrm{rpd}}\vec u_{\mathrm b}$,

$$
\mathrm{Sc}\bigl(\tilde H_\Psi\tilde U^{2}\bigr)
=h_t\cosh\theta_{\mathrm{rpd}}+\sinh\theta_{\mathrm{rpd}}\,(\vec h_\Psi\cdot\vec u_{\mathrm b})=V,
$$

using $\mathrm{Sc}(i\vec h_\Psi\,i\vec u_{\mathrm b})=-\mathrm{Sc}(\vec h_\Psi\vec u_{\mathrm b})=\vec h_\Psi\cdot\vec u_{\mathrm b}$. So the potential Lagrangian is $-\varrho^{2}V$.

**The potential does not see the rotor.** It reads the scale, the rapidity, and the angle between the boost axis and the Hamiltonian's axis. It does not read $\theta_{\mathrm{axr}}$, and it does not read the rotor's axis. This is the structural difference between the two halves of the action: the kinetic term carries the rotor through $\vec\Omega$ and the potential does not carry it at all, so the rotor's only coupling to the Hamiltonian is through the kinetic cross term.

**The action.**

Collecting,

$$
S=\int \mathrm{d}t'\;\Bigl[-\frac{h}{2\pi}\,\varrho^{2}\cosh\theta_{\mathrm{rpd}}\,\dot\theta_{\mathrm{pha}}
+\frac{h}{4\pi}\varrho^{2}\sinh\theta_{\mathrm{rpd}}\,(\vec\Omega\cdot\vec u_{\mathrm b})
-\varrho^{2}V\Bigr].
$$

Its Lagrangian is first order in the velocities and carries no $\dot \varrho$ and no $\dot\theta_{\mathrm{rpd}}$.

**The momenta.**

Reading the coefficients of the velocities,

$$
p_{\varrho}=0,\qquad p_{\theta_{\mathrm{rpd}}}=0,\qquad p_{\vec u_{\mathrm b}}=0,\qquad p_{\theta_{\mathrm{pha}}}=-\frac{h}{2\pi}\,\varrho^{2}\cosh\theta_{\mathrm{rpd}},
$$

and the momentum conjugate to the rotor is the real vector

$$
\vec P=\frac{h}{4\pi}\varrho^{2}\sinh\theta_{\mathrm{rpd}}\,\vec u_{\mathrm b},
$$

with $\vec P=\partial K/\partial\vec\Omega$. Four momenta vanish identically and four do not. The four that vanish are conjugate to $\varrho$, to $\theta_{\mathrm{rpd}}$ and to the two angles of the boost axis; the four that do not are conjugate to the phase and to the three coordinates of the rotor.

**What the four vanishing momenta mean.** They are primary constraints in the Dirac sense: the momentum conjugate to $\varrho$ is not a function of the state that happens to vanish at a point, it vanishes for every state. The Euler–Lagrange equations for those four coordinates are therefore not evolution equations but constraints, and they are what fixes the four velocities the momenta do not fix.

The word "degenerate" needs care here, because the standard test does not apply. The Lagrangian is linear in all eight velocities, so its Hessian vanishes identically and says nothing. What carries the information for a first-order Lagrangian is the curl of the coefficients, $S_{ab}=\partial p_b/\partial q_a-\partial p_a/\partial q_b$ with $p_a=\partial L/\partial\dot q_a$, which plays the role the Hessian plays in the second-order case. $S$ has rank eight at every one of a hundred random parameter points. So the equations determine all eight velocities, the four primary constraints are second class, and the chart carries no redundancy. The degeneracy is of the first-order kind: four momenta vanish identically, and the four equations that follow from them are constraints on the other four velocities.

**No multiplier is needed for the unit conditions.** The two axes are unit vectors by construction, because the word parametrises them by angles; the rapidity is real and the scale is positive. Nothing in the Lagrangian is a constrained variable, so the action carries no Lagrange multiplier at all. This is the structural difference from a formulation in which a unit vector is an independent variable and its normalisation enters with a multiplier: here the normalisation is the parametrisation.

**The two currents in the word.**

The companion's two currents are read off the same four lines. The phase charge is

$$
N=\mathrm{Sc}\bigl(\tilde\Xi^{*}\tilde\Xi\bigr)=\varrho^{2}\cosh\theta_{\mathrm{rpd}},
$$

and the energy is

$$
E=\mathrm{Sc}\bigl(\tilde\Xi^{*}\tilde H_\Psi\tilde\Xi\bigr)=\varrho^{2}V=\varrho^{2}\bigl(h_t\cosh\theta_{\mathrm{rpd}}+\sinh\theta_{\mathrm{rpd}}\,(\vec h_\Psi\cdot\vec u_{\mathrm b})\bigr).
$$

Both are the parent's numbers: $N$ is the Hermitian norm read on the word, and $E$ is the potential term. Two remarks place them.

*The charge and the momentum coincide.* In a first-order action the Noether charge of a shift symmetry is the momentum conjugate to the shifted coordinate, and here the shifted coordinate is the phase: $p_{\theta_{\mathrm{pha}}}=-\frac{h}{2\pi} \varrho^{2}\cosh\theta_{\mathrm{rpd}}=-\frac{h}{2\pi} N$. So the conservation of $N$ is not an extra equation; it is the Euler–Lagrange equation of $\theta_{\mathrm{pha}}$, which the fourth section writes as $\mathrm{d}(\varrho^{2}\cosh\theta_{\mathrm{rpd}})/\mathrm{d}t'=0$. The same identity holds in the element form, where the phase rotation's charge is $N=\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ and its conservation follows from the equation and its conjugate.

*The Hamiltonian is the energy.* The Legendre transform of a velocity-linear Lagrangian is a sum of momenta against velocities, $H=p_{\theta_{\mathrm{pha}}}\dot\theta_{\mathrm{pha}}+\vec P\cdot\vec\Omega-L$, and the two momentum terms cancel the two kinetic terms, leaving

$$
H=\varrho^{2}V=E .
$$

So the polar Hamiltonian is the parent's energy, and the two kinetic terms are the terms the momenta produce. A consequence is worth stating because it looks like an accident: on the flow $\sum_a p_a\dot q_a=H$, so the Lagrangian density vanishes identically. The $\varrho$-equation, divided by $2\varrho$, is exactly $L/\varrho^{2}=0$, so the vanishing is the equation and not a coincidence.

**Why the cross term has the shape it has.**

The two connections have opposite algebraic types. The rotor's connection $\partial_{t'}\tilde u\,\tilde u^{-1}=\tfrac12\vec\Omega$ is a real pure quaternion, and the boost enters the kinetic term through $\tilde U^{2}=\cosh\theta_{\mathrm{rpd}}+i\sinh\theta_{\mathrm{rpd}}\,\vec u_{\mathrm b}$, whose Hermitian part is the second term. A scalar part can be formed only from the pairing of a Hermitian piece with a real vector, so only that second term contributes, and it contributes $i\sinh\theta_{\mathrm{rpd}}\,\mathrm{Sc}(\vec u_{\mathrm b}\tfrac12\vec\Omega)=-\tfrac{i}{2}\sinh\theta_{\mathrm{rpd}}\,(\vec\Omega\cdot\vec u_{\mathrm b})$. The kinetic term carries $-\frac{h}{2\pi} \varrho^{2}$ times the imaginary content of that number. The weight $\sinh\theta_{\mathrm{rpd}}$ is why the term is invisible at $\theta_{\mathrm{rpd}}=0$ and grows with the rapidity, and the contraction is with the boost axis because that is the direction the Hermitian part carries.

There is no analogous term in the potential because the potential has no velocity: it is the scalar part of a product of two elements and carries no connection at all. The asymmetry between the two halves of the action is therefore not an accident of the calculation: the kinetic term is the only place where a connection can appear, and the word has two connections, one of each type.

### The Central Field

Set $\theta_{\mathrm{rpd}}=0$ and let the rotor be a sign, $\tilde u_{\mathrm r}=\varepsilon\,e_t$ with $\varepsilon=\pm1$. Then $\tilde U_{\Psi,\mathrm b}=e_t$, $\vec\Omega=0$, $\cosh\theta_{\mathrm{rpd}}=1$ and $\sinh\theta_{\mathrm{rpd}}=0$, so the kinetic term is $-\frac{h}{2\pi} \varrho^{2}\dot\theta_{\mathrm{pha}}$ and the potential is $\varrho^{2}h_t$. The action is

$$
S_{\mathrm{central}}=\int \mathrm{d}t'\;\bigl[-\frac{h}{2\pi}\,\varrho^{2}\dot\theta_{\mathrm{pha}}-\varrho^{2}V\bigr],
$$

with $V=h_t$ for a constant central Hamiltonian.

**The Euler–Lagrange equations.** Varying $\theta_{\mathrm{pha}}$ gives $\mathrm{d}(\varrho^{2})/\mathrm{d}t'=0$: the density is conserved. Varying $\varrho$ gives $-\frac{h}{2\pi}\,\varrho\dot\theta_{\mathrm{pha}}-rV=0$, that is, $\dot\theta_{\mathrm{pha}}=-\frac{2\pi V}{h}=-\frac{2\pi h_t}{h}$. Varying $\varepsilon$ gives nothing: the sign is the branch of the modulus, fixed by the field and not by an equation. These are Madelung's pair read on a constant Hamiltonian, and the pair is exact.

**The operator setting, stated and not re-derived.** For $\tilde H_\Psi=\hat H\,e_t$ with $\hat H=-\frac{h^{2}}{4\pi^{2}}\Delta_\Phi/2m+V_{\mathrm{op}}(\vec x)$, the same substitution in the field-theoretic action gives

$$
S_{\mathrm{central}}=\int \mathrm{d}t'\,\mathrm{d}^{3}x\;\Bigl[-\frac{h}{2\pi}\,\varrho^{2}\dot\theta_{\mathrm{pha}}-\frac{hc}{8\pi^{2}\nu_m}\bigl(|\vec\nabla_\Phi \varrho|^{2}+\varrho^{2}|\vec\nabla_\Phi\theta_{\mathrm{pha}}|^{2}\bigr)-\varrho^{2}V_{\mathrm{op}}\Bigr],
$$

whose Euler–Lagrange equations are the continuity equation for $\varrho^{2}$ and the Hamilton–Jacobi equation with the quantum potential $Q=-\frac{h^{2}}{4\pi^{2}}\Delta_\Phi \varrho/(2m\varrho)$. The subscript matters: $V_{\mathrm{op}}(\vec x)$ is the scalar potential of the operator, a function of position, while $V=h_t\cosh\theta_{\mathrm{rpd}}+\sinh\theta_{\mathrm{rpd}}(\vec h_\Psi\cdot\vec u_{\mathrm b})$ is the polar potential read from the word. They coincide only when the operator's potential is the constant $h_t$. This is the standard Madelung variational principle, in the literature since 1927 and read as a fluid by Takabayasi and by Bohm; the article cites it and claims nothing new. The reader should note that the two gradient terms are both present: the one in $|\vec\nabla_\Phi \varrho|^{2}$ is the quantum potential's source, and it is not optional.

**Why the central case cannot detect the cross term.** On the central field $\sinh\theta_{\mathrm{rpd}}=0$, so the cross term vanishes identically and the action is indistinguishable from the naive one. Every statement about the central field in this section would therefore survive the error of dropping the cross term. That is why the general element must be computed, and why the next section is the article's test.

**The pairing. Inherited, and the substitution cannot disturb it.** The parent pairs with $\mathrm{Sc}(\cdot^{*}\cdot)$ and its kinetic term is the anti-Hermitian combination $\tfrac{i h c}{4\pi}\bigl(\tilde\Xi^{*}\partial_{r'_t}\tilde\Xi-(\partial_{r'_t}\tilde\Xi^{*})\tilde\Xi\bigr)$. The chart turns that combination into a real product: with the density $\varrho^{2}$ and the phase $\theta_{\mathrm{pha}}$, the kinetic term is $\frac{h}{2\pi}\varrho^{2}\partial_{r'_t}\theta_{\mathrm{pha}}$, a real number times a real derivative. **The chart is where the anti-Hermitian device becomes a plain product**, and that is the whole of what the substitution does to the pairing.

**The type of the coefficient. The Hamiltonian, and nothing else.** The action carries $\tilde H_\Psi$, and the density is real when $\tilde H_\Psi$ is Hermitian with respect to $\mathrm{Sc}(\cdot^{*}\cdot)$. In the chart its contribution is $\varrho^{2}$ times the expectation of $\tilde H_\Psi$, a real density. No coefficient of the kinetic term is free.

**The selection rule. Declared.** The potential is the operator $\tilde H_\Psi$, fixed by the problem and not a free element of the algebra, so there is no inadmissible sector to exclude. The exclusion needs a potential written as a general element, which is the scalar family's situation.

**What reality does not buy. Reality does not make $\tilde H_\Psi$ bounded below.** The density is real for every Hermitian $\tilde H_\Psi$, including the ones whose spectrum is unbounded below; the sign of the energy is *The Noether Currents*' question and not this section's.

## The Variation: The Euler–Lagrange Equations

Write $a=\vec\Omega\cdot\vec u_{\mathrm b}$ and $V$ as above. The Euler–Lagrange equations are four from the coordinates whose momenta vanish and four from the others:

$$
\frac{\mathrm{d}}{\mathrm{d}t'}\bigl(\varrho^{2}\cosh\theta_{\mathrm{rpd}}\bigr)=0,
\qquad
-\frac{h}{2\pi}\cosh\theta_{\mathrm{rpd}}\,\dot\theta_{\mathrm{pha}}+\frac{h}{4\pi}\sinh\theta_{\mathrm{rpd}}\,a=V,
$$

$$
-\frac{h}{2\pi}\sinh\theta_{\mathrm{rpd}}\,\dot\theta_{\mathrm{pha}}+\frac{h}{4\pi}\cosh\theta_{\mathrm{rpd}}\,a=\frac{\partial V}{\partial\theta_{\mathrm{rpd}}},
\qquad
\frac{h}{4\pi}\bigl(\vec\Omega-a\,\vec u_{\mathrm b}\bigr)=\vec h_\Psi-(\vec h_\Psi\cdot\vec u_{\mathrm b})\,\vec u_{\mathrm b},
$$

and, from the rotor,

$$
\frac{\mathrm{d}}{\mathrm{d}t'}\Bigl[\bigl(\varrho^{2}\sinh\theta_{\mathrm{rpd}}\bigr)\,\tilde u_{\mathrm r}^{-1}\vec u_{\mathrm b}\Bigr]=0.
$$

The first is the phase equation, the second and third are the $\varrho$ and $\theta_{\mathrm{rpd}}$ equations, the fourth is the tangential part of the $\vec u_{\mathrm b}$ equation, and the fifth is the rotor equation written in the rotor's own frame.

**Which equation fixes which velocity.** The eight equations fall into two groups of four, and each group fixes the velocities of the other group's coordinates. The first group is formed by the four coordinates whose momenta vanish, $\varrho$, $\theta_{\mathrm{rpd}}$ and the two angles of $\vec u_{\mathrm b}$; their equations are $\partial L/\partial q=0$, they contain $\dot\theta_{\mathrm{pha}}$ and $\vec\Omega$ and nothing else, and they therefore fix the phase rate and the rotor's angular velocity. The second group is formed by the four coordinates whose momenta do not vanish, $\theta_{\mathrm{pha}}$ and the three rotor coordinates; their equations are $\mathrm{d}p_a/\mathrm{d}t'=\partial L/\partial q_a$, and since $L$ has no explicit dependence on any of them the equations are conservation statements, and they fix $\dot \varrho$, $\dot\theta_{\mathrm{rpd}}$ and $\dot{\vec u}_{\mathrm b}$. Nothing is left over and nothing is asked twice: the two groups close against each other. This is what the first-order degeneracy means in practice, and it is why the action is degenerate without being an obstruction.

**The pair for the phase and the rapidity.** Multiply the second by $\cosh\theta_{\mathrm{rpd}}$, the third by $\sinh\theta_{\mathrm{rpd}}$, and subtract. The terms in $a$ cancel and, with $V=h_t\cosh\theta_{\mathrm{rpd}}+\sinh\theta_{\mathrm{rpd}}(\vec h_\Psi\cdot\vec u_{\mathrm b})$ and $\partial V/\partial\theta_{\mathrm{rpd}}=h_t\sinh\theta_{\mathrm{rpd}}+\cosh\theta_{\mathrm{rpd}}(\vec h_\Psi\cdot\vec u_{\mathrm b})$,

$$
-\frac{h}{2\pi}\,\dot\theta_{\mathrm{pha}}=V\cosh\theta_{\mathrm{rpd}}-\sinh\theta_{\mathrm{rpd}}\frac{\partial V}{\partial\theta_{\mathrm{rpd}}}=h_t .
$$

So $\dot\theta_{\mathrm{pha}}=-\frac{2\pi h_t}{h}$, the parent's phase rate, independent of the field's own rapidity and of the axis. Substituting back into the second equation,

$$
\frac{h}{4\pi}\sinh\theta_{\mathrm{rpd}}\,a=\sinh\theta_{\mathrm{rpd}}\,(\vec h_\Psi\cdot\vec u_{\mathrm b}),
\qquad\text{that is}\qquad
a=\frac{2\pi 2}{h}(\vec h_\Psi\cdot\vec u_{\mathrm b}),
$$

so the longitudinal part of the angular velocity is fixed too. The fourth equation then gives

$$
\frac{h}{4\pi}\vec\Omega=\vec h_\Psi,
\qquad\text{that is}\qquad
\vec\Omega=\frac{2\pi 2\vec h_\Psi}{h},
$$

the parent's angular velocity: every direction the field carries turns at $2|\vec h_\Psi|\frac{2\pi}{h}$ about $\vec h_\Psi$, and the rotor's half-angle at half of that.

**The rotor equation.** The fifth equation says that the boost axis is a constant vector in the rotor's own frame. Its part along $\tilde u_{\mathrm r}^{-1}\vec u_{\mathrm b}$ gives $\mathrm{d}(\varrho^{2}\sinh\theta_{\mathrm{rpd}})/\mathrm{d}t'=0$, and its transverse part gives $\dot{\vec u}_{\mathrm b}=\vec\Omega\times\vec u_{\mathrm b}$. Together with the first equation this makes $\varrho$ and $\theta_{\mathrm{rpd}}$ separately constant, and the transverse part is the parent's precession of the boost axis.

**The solution is the parent's flow.** The five statements are: $\varrho$ constant; $\theta_{\mathrm{rpd}}$ constant; $\dot\theta_{\mathrm{pha}}=-\frac{2\pi h_t}{h}$; $\vec\Omega=\frac{2\pi 2\vec h_\Psi}{h}$; and the boost axis fixed in the rotor's frame, hence precessing in space at $\frac{2\pi 2\vec h_\Psi}{h}$. That is exactly the flow of *The Schrödinger Equation in Biquaternionic Polar Variables*, read there from the equation directly. The variational derivation reproduces it, and the cross term is what makes it reproduce it.

**What dropping the cross term would do.** Suppose the kinetic term were taken to be only $-\frac{h}{2\pi} \varrho^{2}\cosh\theta_{\mathrm{rpd}}\dot\theta_{\mathrm{pha}}$. Then the $\varrho$ and $\theta_{\mathrm{rpd}}$ equations would be $-\frac{h}{2\pi}\cosh\theta_{\mathrm{rpd}}\dot\theta_{\mathrm{pha}}=V$ and $-\frac{h}{2\pi}\sinh\theta_{\mathrm{rpd}}\dot\theta_{\mathrm{pha}}=\partial V/\partial\theta_{\mathrm{rpd}}$. Eliminating $\dot\theta_{\mathrm{pha}}$ from the pair gives $V\sinh\theta_{\mathrm{rpd}}=\partial V\cosh\theta_{\mathrm{rpd}}$, whose left side minus right side is $-(\vec h_\Psi\cdot\vec u_{\mathrm b})$. So the naive system has a solution only when $\vec h_\Psi\cdot\vec u_{\mathrm b}=0$, or when $\sinh\theta_{\mathrm{rpd}}=0$ and the two equations degenerate into one. For a general field it has none. The cross term is therefore not a correction to a working formula; it is what makes the formula have solutions at all, and the failure is invisible on the central field because there $\sinh\theta_{\mathrm{rpd}}=0$.

**No critical path is lost, and this is a theorem rather than a hope.** For a real variation of the parameters, with $\delta\tilde\Xi=\sum_a\delta p_a\,\partial\tilde\Xi/\partial p_a$, the variation of the element action is

$$
\delta S=2\,\mathrm{Re}\int \mathrm{d}t'\;\mathrm{Sc}\bigl[\delta\tilde\Xi^{*}E\bigr],
\qquad
E=i \frac{h}{2\pi}\,\partial_{t'}\tilde\Xi-\tilde H_\Psi\tilde\Xi,
$$

since the two halves of the real variation are conjugates of one another. Writing the same variation as $\delta S=\int\mathrm{d}t'\sum_aR_a\,\delta p_a$ identifies the eight Euler–Lagrange residuals with

$$
R_a=2\,\mathrm{Re}\,\mathrm{Sc}\Bigl[\Bigl(\frac{\partial\tilde\Xi}{\partial p_a}\Bigr)^{*}E\Bigr].
$$

The eight vectors $\partial\tilde\Xi/\partial p_a$ are the columns of the word's real Jacobian, which is invertible on the units because the word is a bijection there. Hence the eight residuals vanish exactly when $E$ vanishes: the Euler–Lagrange system and the parent's equation have the same solutions. The degeneracy of the previous section is a statement about the velocities, not about the solution set.

**What was checked.** The kinetic formula was recomputed from the element on a hundred random parameter points and random velocities, and the largest relative deviation was $4.6\times10^{-10}$; the potential formula, on a hundred random points, to $7\times10^{-16}$; the four vanishing momenta, on a hundred random points, to $3\times10^{-10}$; and the residual identity, on a hundred random triples of a point, a velocity and a variation, to $2.3\times10^{-9}$. The five Euler–Lagrange equations above were verified by substitution rather than numerically: the pair for $\dot\theta_{\mathrm{pha}}$ and $a$ is linear and its solution is the one displayed.

**The parameter basis and the four brackets.** There are two bases of the tangent space at $\tilde\Xi$, and the article's last technical point is the relation between them.

**The bracket basis.** The logarithmic derivative of the parent decomposes as

$$
\partial_{t'}\tilde\Xi=\tilde\Xi\Bigl[\tfrac12\partial_{t'}\ln \varrho^{2}
+i\dot\theta_{\mathrm{pha}}
+\tilde u_{\mathrm r}^{-1}\bigl(\tilde U_{\Psi,\mathrm b}^{-1}\partial_{t'}\tilde U_{\Psi,\mathrm b}\bigr)\tilde u_{\mathrm r}
+\tilde u_{\mathrm r}^{-1}\partial_{t'}\tilde u_{\mathrm r}\Bigr],
$$

and the four brackets are the real scale term, the central imaginary phase term, the Hermitian boost connection, and the real-vector rotor connection. Each is one object of one algebraic type and carries one role.

**The parameter basis.** The eight derivatives $\partial\tilde\Xi/\partial p_a$, for $p_a=(\varrho,\theta_{\mathrm{pha}},\theta_{\mathrm{rpd}},\vec u_{\mathrm b},\theta_{\mathrm{axr}},\vec u_{\mathrm r})$, are another basis of the same eight-dimensional real tangent space, because the word is a bijection on the units.

**The relation.** The residuals $R_a$ are the coordinates of $E$ in the parameter basis, up to the pairing $\mathrm{Sc}(\cdot^{*}\cdot)$; the four brackets are the coordinates of $\tilde\Xi^{-1}E$ in the bracket basis. The Jacobian of the word relates the two, and the relation is a change of basis and not an identification.

**Three statements, in order of strength.**

*The equivalence is exact.* Eight parameter equations hold exactly when the equation holds. This is the residual identity of the previous section, and it needs nothing further.

*The four brackets are the cleaner form.* They are four objects of four roles, and each can be read against the Hamiltonian's own decomposition. The parameter equations mix them, because the parameterisation is nonlinear and the derivative with respect to one parameter carries pieces of several brackets: the derivative with respect to $\theta_{\mathrm{rpd}}$, for instance, changes the boost axis's contribution as well as the rapidity's.

*The parameter equations are not the brackets.* They are the same equations in another basis. Saying that they are "the four brackets" would be an error, and the sixth section's ledger keeps the two apart.

## The Constraints the Action Imposes: The Density Is the Phase's Momentum

**The density carries one time derivative, on the phase.** The momentum conjugate to $S$ is therefore $-\frac{h}{2\pi}\varrho^{2}$, which is the density, so the relation is a determination of the momentum by a field and not a determination of a rate. **A momentum that is a function of the field is a primary constraint**, and the amplitude carries no time derivative at all, so its momentum vanishes identically and gives a second.

**The pair is second class.** The two constraints do not commute, because the phase and the density are conjugate, and a non-vanishing bracket is the definition of second class. The canonical structure is a Dirac bracket, and the count of degrees is the two fields and two equations the variation section states rather than the naive count of four.

**The coupling changes none of this.** The connection is central and carries no velocity, so it shifts the potential's temporal slot and leaves the momentum map alone. **That is why the variation section's sentence "the momenta are the free ones" is exact** and not an approximation, and why the constrained structure of this chart is the free chart's.

**What the section does not claim.** It does not build the bracket, and it does not claim the chart needs a multiplier: nothing has to be imposed from outside, because the amplitude's missing momentum is the structure and not a defect to be repaired.

## The Structural Consequence: The Chart Is Diagonal on the Central Field

**The claim in one sentence.** On the central field the general polar action reduces to the central one and the Jacobian of the word is diagonal, with $\det J=\varrho>0$; on the general element the first statement survives by inspection and the second is open.

**The reduction.** With $\theta_{\mathrm{rpd}}=0$ and $\tilde u_{\mathrm r}=\varepsilon e_t$ the boost is the identity and $\sinh\theta_{\mathrm{rpd}}=0$, so the cross term that separates the general action from the naive one vanishes identically and the action is $-\frac{h}{2\pi}\varrho^{2}\dot\theta_{\mathrm{pha}}-\varrho^{2}V$ (§*The Action in Polar Variables: The Central Field*).

**The Jacobian.** There the map is $(\varrho,\theta_{\mathrm{pha}})\mapsto(\varrho\cos\theta_{\mathrm{pha}},\varrho\sin\theta_{\mathrm{pha}})$ from the two parameters to the two real components of the single complex coefficient, and its Jacobian is

$$
J=\begin{pmatrix}\cos\theta_{\mathrm{pha}} & -\varrho\sin\theta_{\mathrm{pha}}\\ \sin\theta_{\mathrm{pha}} & \varrho\cos\theta_{\mathrm{pha}}\end{pmatrix},
\qquad
\det J=\varrho>0,
$$

a rotation composed with a dilation, invertible everywhere except at $\varrho=0$, which the parameter domain excludes. The two parameter equations are the conservation of $\varrho^{2}$ and the phase rate, and they are the same two numbers as the two brackets $(\dot\varrho/\varrho,\dot\theta_{\mathrm{pha}})$ of the same field. That is what "the chart is diagonal here" means: one parameter per bracket, and no mixing.

**What the claim does not say.** A diagonal Jacobian on one subclass is not a general statement, and the article does not make one. The general-element Jacobian is not computed, and §*Open Questions* records it as the third open question. The value of the claim is that it separates what is proved from what is inherited: exactness on the central field, an open computation elsewhere.

### The Reconstruction and Its Limits

**The reconstruction of the central field.** For the central field the word reduces to $\varrho\,e^{i\theta_{\mathrm{pha}}}$ and the inverse is the inverse of a plane polar coordinate map: $\varrho$ is the modulus and $\theta_{\mathrm{pha}}$ the argument. The two-norm form of the general element is not needed, because the rotor is trivial and the rapidity is zero; the reconstruction here is exactly the classical one, and the article uses it without comment.

**The one real limit is the node.** At $\varrho=0$ the phase is undefined, so the reconstruction fails at every zero of the field and the chart must be patched across it. **The failure is not removable and it is not an artefact**: a field with a nodal line has a phase that winds, the winding is an integer, and the integer is not a function of the local parameters. The corpus's circulation article owns that statement; this article inherits it and states it once so that the reconstruction is not read as global.

**The phase's range.** The phase ranges over a half-open interval of length $\pi$, because the element and its negative are distinct and a shift by $\pi$ is not a symmetry of the action. A reconstruction that used $(-\pi,\pi]$ would double-count every element; the interval the chart uses is the one the action's invariance allows.

**What the reconstruction does not give.** The flow. For the central field the two parameter equations are the continuity equation and the guidance equation, and the article derives both; but the derivation is the Euler–Lagrange argument, and the reconstruction argument — that the field at each instant is recovered — says nothing about which field comes next. **The two are often run together in the literature and the article keeps them apart.**

**What the coupling does to the reconstruction.** Nothing, in the free article, because there is no coupling; and in the coupled companion the same holds, because the word does not contain the connection. **The chart is the free one's and the dynamics is where the connection lives**, which is why the reconstruction section of a polar article is short and its constraint section is long.

## The Noether Currents: Density and Energy

**The density is the phase's conjugate momentum, with a sign.** The boxed action for the central field is

$$
L=-\frac{h}{2\pi}\,\varrho^{2}\cosh\theta_{\mathrm{rpd}}\,\dot\theta_{\mathrm{pha}}-\varrho^{2}V+\text{(rotor terms)},
$$

so

$$
p_{\theta_{\mathrm{pha}}}=-\frac{h}{2\pi}\,\varrho^{2}\cosh\theta_{\mathrm{rpd}}=-\frac{h}{2\pi} N,
\qquad
N=\varrho^{2}\cosh\theta_{\mathrm{rpd}}>0 .
$$

The conserved quantity is $N$, the number density, and the minus sign is the convention on the action's overall factor, not a negative density. The article states it once here and uses $N$ throughout.

**The energy.** The Legendre transform of the box is the Hamiltonian, and the two terms are the kinetic energy of the frame and the potential $\varrho^{2}V$; the first is what the free element article calls the quadratic form and the second is the parent's potential. The conservation of $N$ is the Euler–Lagrange equation of $\theta_{\mathrm{pha}}$, which the fourth section displays as $\mathrm{d}(\varrho^{2})/\mathrm{d}t'=0$ in the central case; the two statements are one equation read as a current and as an equation.

**What the chart does not add.** No new current and no new conservation law. The phase current is the parent's density, the energy is the parent's Hamiltonian, and the chart's contribution is that both are functions of the density and the frame rather than of the field. That is the honest ledger, and it is the reason the article is short.

## What the Principle Adds and What It Relabels: In the Polar Chart

**Adds.** A biquaternionic derivation of Madelung's variational principle, which is standard as a variational principle and new only in the algebra's notation. The exact polar Lagrangian of the general element, with the metric factor $\cosh\theta_{\mathrm{rpd}}$ and the rotor–boost cross term. The statement that four of the eight momenta vanish identically, and the identification of the four that do not. And the equivalence proof: the eight parameter equations hold exactly when the equation does, and the flow is their solution.

**Adds, on the structural side.** The parameterisation absorbs the unit conditions, so the action carries no multiplier for them. This is the contrast with a tensor formulation, where the unit vector is a constrained variable and its normalisation enters with a multiplier; here the normalisation is the definition of the two angles, and the only price is the cross term.

**Does not add.** No new prediction; the equation is the parent's. No new solution; the flow is the parent's. No simplification of the four brackets, which remain the natural form. And no claim that the parameter equations are simpler than the brackets: they are the same equations, in a basis that mixes the four roles.

**The distinction that matters.** In the element form the variational principle is standard and its Lagrangian is degenerate in the same way, because it is first order. In the polar form the degeneracy is explicit and computable: four momenta vanish, four do not, and the four constraints that follow are what fixes the velocities the momenta leave free. The polar chart therefore does not make the variational principle weaker; it makes the degeneracy visible.

### The two forms side by side

|  | Element form | Polar form |
|---|---|---|
| Coordinates | the eight real components of $\tilde\Xi$ | the eight parameters of the word |
| Kinetic term | $-\frac{h}{2\pi}\,\mathrm{Im}\,\mathrm{Sc}\bigl(\tilde\Xi^{*}\partial_{t'}\tilde\Xi\bigr)$ | $-\frac{h}{2\pi} \varrho^{2}\cosh\theta_{\mathrm{rpd}}\,\dot\theta_{\mathrm{pha}}+\tfrac{h}{4\pi}\varrho^{2}\sinh\theta_{\mathrm{rpd}}\,(\vec\Omega\cdot\vec u_{\mathrm b})$ |
| Potential term | $\mathrm{Sc}\bigl(\tilde\Xi^{*}\tilde H_\Psi\tilde\Xi\bigr)$ | $\varrho^{2}V$ |
| Momenta | eight, generically non-zero | four vanish identically |
| Phase charge | $N=\mathrm{Sc}\bigl(\tilde\Xi^{*}\tilde\Xi\bigr)$ | $N=\varrho^{2}\cosh\theta_{\mathrm{rpd}}$ |
| Energy | $E=\mathrm{Sc}\bigl(\tilde\Xi^{*}\tilde H_\Psi\tilde\Xi\bigr)$ | $E=\varrho^{2}V$ |
| Critical path | the equation $E=0$ | the parent's flow |
| Closure | the variation returns the equation | the eight residuals are the equation's components |
| Degeneracy | none visible | four vanishing momenta, four constraints |

Two rows carry the whole difference. The kinetic row has no element-form counterpart to the cross term, because in the element form the rotor and the boost are not separated, so the term is inside one bilinear and cannot be seen. And the degeneracy row is the polar chart's own discovery: the same action, written in the eight parameters, exhibits the four vanishing momenta that the eight components hide.

## Open Questions

**The Dirac form of the four constraints.** The four vanishing momenta are primary constraints, and the article shows that their Euler–Lagrange equations fix the four velocities the momenta do not. The Dirac bracket on the reduced phase space, and the explicit proof that the reduced flow is the parent's, are not written out here. The equivalence identity makes the conclusion safe; the constraint algebra itself is open.

**The operator setting for the general element.** The article treats the constant Hamiltonian for the general element and the operator Hamiltonian only for the central field. In the operator setting the gradient of the word produces, in addition to the Madelung quantum potential, terms in the gradient of the boost and of the rotor. Whether the cross term of this article has a gradient counterpart, and whether the parameterisation still absorbs the unit conditions, is not attempted.

## Summary

The polar action of the Schrödinger field is

$$
S=\int \mathrm{d}t'\;\Bigl[-\frac{h}{2\pi}\,\varrho^{2}\cosh\theta_{\mathrm{rpd}}\,\dot\theta_{\mathrm{pha}}
+\frac{h}{4\pi}\varrho^{2}\sinh\theta_{\mathrm{rpd}}\,(\vec\Omega\cdot\vec u_{\mathrm b})
-\varrho^{2}V\Bigr],
\qquad
V=h_t\cosh\theta_{\mathrm{rpd}}+\sinh\theta_{\mathrm{rpd}}\,(\vec h_\Psi\cdot\vec u_{\mathrm b}),
$$

where $\vec\Omega$ is the rotor's angular velocity, $\partial_{t'}\tilde u_{\mathrm r}\tilde u_{\mathrm r}^{-1}=\tfrac12\vec\Omega$. The coefficient of $\dot\theta_{\mathrm{pha}}$ is $-\frac{h}{2\pi} \varrho^{2}\cosh\theta_{\mathrm{rpd}}$, so the metric factor of the phase term is the rapidity's hyperbolic cosine; the kinetic term also carries a rotor–boost cross term, and the cross term is not optional.

Four of the eight momenta vanish identically, those conjugate to $\varrho$, to $\theta_{\mathrm{rpd}}$ and to the two angles of the boost axis; the phase momentum is $-\frac{h}{2\pi} \varrho^{2}\cosh\theta_{\mathrm{rpd}}$ and the rotor's momentum is $\tfrac{h}{4\pi}\varrho^{2}\sinh\theta_{\mathrm{rpd}}\vec u_{\mathrm b}$.

The Euler–Lagrange equations give $\varrho$ and $\theta_{\mathrm{rpd}}$ constant, $\dot\theta_{\mathrm{pha}}=-\frac{2\pi h_t}{h}$, $\vec\Omega=\frac{2\pi 2\vec h_\Psi}{h}$, and the boost axis fixed in the rotor's frame. That is the parent's flow, derived from the action. The derivation is exact: the eight Euler–Lagrange residuals are the eight real components of the equation in the parameter basis, and the word's Jacobian is invertible, so the two systems have the same solutions.

For the central field $\theta_{\mathrm{rpd}}=0$, the cross term vanishes, the action is Madelung's, and the Euler–Lagrange equations are Madelung's pair, with the continuity equation for $\varrho^{2}$ and the quantum Hamilton–Jacobi equation. That case is closed and standard, and it cannot detect the cross term, because the cross term is proportional to $\sinh\theta_{\mathrm{rpd}}$.

Dropping the cross term does not give a weaker variational principle; it gives one with no general solution, since the $\varrho$ and $\theta_{\mathrm{rpd}}$ equations are then compatible only when $\vec h_\Psi\cdot\vec u_{\mathrm b}=0$ or $\theta_{\mathrm{rpd}}=0$. That is the article's sharpest technical finding, and it is the reason the kinetic term was computed from the element rather than assumed.

The parameterisation absorbs the unit conditions, so no multiplier is needed for them; the price is the cross term. The four brackets remain the natural form; the parameter equations are the same equations in a basis that mixes them.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\ \vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^{2}=-e_t$ |
| $i$ | Central scalar imaginary |
| $*,\ \natural$ | Hermitian conjugation, quaternion conjugation |
| $\mathrm{Sc}$ | Scalar part |
| $t'$ | The variable of the polar form |
| $\tilde\Xi$ | The field: one element of $\mathbb{B}$ |
| $\tilde H_\Psi=h_t\,e_t+i\vec h_\Psi$ | Hermitian Hamiltonian, a constant element |
| $h_t,\ \vec h_\Psi$ | Its scalar and vector parts |
| $-i\tilde H_\Psi$ | $i$ times the observable; the generator, over $\frac{h}{2\pi}$ |
| $\varrho>0$ | The scale |
| $\theta_{\mathrm{pha}}\in(-\pi/2,\pi/2]$ | The central phase angle |
| $\theta_{\mathrm{rpd}}\ge0$ | The rapidity of the boost |
| $\vec u_{\mathrm b}$ | The boost axis, a unit real vector |
| $\theta_{\mathrm{axr}},\ \vec u_{\mathrm r}$ | Angle and axis of the rotor |
| $\tilde U_{\Psi,\mathrm b}$ | The Hermitian boost, $\cosh\tfrac{\theta_{\mathrm{rpd}}}{2}+i\sinh\tfrac{\theta_{\mathrm{rpd}}}{2}\vec u_{\mathrm b}$ |
| $\tilde u_{\mathrm r}$ | The real rotor, $\exp(\tfrac{\theta_{\mathrm{axr}}}{2}\vec u_{\mathrm r})$ |
| $\vec\Omega$ | The rotor's angular velocity, $\partial_{t'}\tilde u_{\mathrm r}\tilde u_{\mathrm r}^{-1}=\tfrac12\vec\Omega$ |
| $a$ | The contraction $\vec\Omega\cdot\vec u_{\mathrm b}$ |
| $V$ | The polar potential, $h_t\cosh\theta_{\mathrm{rpd}}+\sinh\theta_{\mathrm{rpd}}(\vec h_\Psi\cdot\vec u_{\mathrm b})$ |
| $V_{\mathrm{op}}(\vec x)$ | The scalar potential of the operator setting, as in $\hat H=-\frac{h^{2}}{4\pi^{2}}\Delta_\Phi/2m+V_{\mathrm{op}}$ |
| $p_a$ | The momentum conjugate to the parameter $p_a$ |
| $L$ | The polar Lagrangian |
| $\rho_{\mathrm{num}}=2\varrho^{2}\cosh\theta_{\mathrm{rpd}}$ | The density, $2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ |
| $R_a$ | The Euler–Lagrange residual of the parameter $p_a$ |
| $E=i \frac{h}{2\pi}\partial_{t'}\tilde\Xi-\tilde H_\Psi\tilde\Xi$ | The equation's element; $E=0$ is the equation |
| $J$ | The real Jacobian of the word, invertible on the invertibles |
| $Q=-\frac{h^{2}}{4\pi^{2}}\Delta_\Phi \varrho/(2m\varrho)$ | Quantum potential, in the operator setting |

## Further Reading

- [The Lagrangian and the Schrödinger Equation](the-lagrangian-and-the-schrodinger-equation.html), the companion, for the element-form action, its two currents and its two settings.
- [The Schrödinger Equation in Biquaternionic Polar Variables](the-schrodinger-equation-in-biquaternionic-polar-variables.html), for the word, the two norms, the four brackets and the flow that this article re-derives.
- [The Schrödinger Equation in Biquaternionic Form](the-schrodinger-equation-in-biquaternionic-form.html), for the equation, the carrier and the centrality of $i$.
- [The Complete Polar Decomposition of an N-Regular Biquaternion](../articles_maths/the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the word as a bijection on the invertibles.
- [The Meaning of N-Regularity and Degeneracy](../articles_maths/n-regularity-and-n-degeneracy-in-the-biquaternion-algebra.html), for $N$, the invertibles and the cone.
- [The Schrödinger equation in the Non-Quantum Limit](the-schrodinger-equation-in-the-non-quantum-limit.html), for Madelung's pair read as the first term of a series.
- [The Hydrogen Atom in Biquaternionic Form: The Non-Relativistic Case](the-hydrogen-atom-in-biquaternionic-form-the-non-relativistic-case.html), for the operator setting in which the central pair is solved.
- [The Nodal Set and Quantized Circulation](the-nodal-set-and-quantized-circulation.html), for the exception at a nodal line, where the action is multivalued.
- Erwin Madelung, "Quantentheorie in hydrodynamischer Form," *Zeitschrift für Physik* **40** (1927) 322–326, for the continuity equation and the Hamilton–Jacobi equation of a scalar wave, and for their variational principle.
- Takehiko Takabayasi, "On the formulation of quantum mechanics associated with classical pictures," *Progress of Theoretical Physics* **8** (1952) 143–182, for the fluid reading of the same pair.
- David Bohm, "A suggested interpretation of the quantum theory in terms of hidden variables," *Physical Review* **85** (1952) 166–193, for the quantum potential and the guidance equation.
- Paul A. M. Dirac, *Lectures on Quantum Mechanics* (Belfer Graduate School of Science, 1964), for the constraint analysis that the four vanishing momenta invite.
