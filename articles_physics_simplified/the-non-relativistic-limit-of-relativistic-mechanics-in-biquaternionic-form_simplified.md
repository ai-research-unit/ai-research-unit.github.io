# __The Non-Relativistic Limit of Relativistic Mechanics in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-non-relativistic-limit-of-relativistic-mechanics-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Relativistic mechanics in biquaternion form rests on one element and one constraint — $\tilde V_\Phi=\cosh\theta_{\mathrm{rap}}(i\,e_t+\vec v)$ with $\langle\tilde V_\Phi\rangle_{\natural}=-1$ — and its non-relativistic limit is a single rule: keep the excess of $\cosh\theta_{\mathrm{rap}}$ (the Lorentz factor) to order $\tanh^{2}\theta_{\mathrm{rap}}$ in the temporal slot and drop it in the vector slot, which is exact to order $\tanh^{2}\theta_{\mathrm{rap}}$ with a leading error of order $\tanh^{4}\theta_{\mathrm{rap}}$.

## The Load-Bearing Ideas

### 1. One element, one constraint, and why the limit is taken on the velocity

The element is the four-velocity, a biquaternion of the material sector $\mathbb{B}_\Phi$ (the anti-Hermitian one: imaginary scalar part, real vector part); the constraint is its norm, the same for every particle and in every frame; the four-momentum, four-wave-number, four-current and one-charge potential are that element multiplied by a scale. The norm

$$
\langle\tilde V_\Phi\rangle_{\natural}=\tilde V_\Phi\tilde V_\Phi^{\natural}=\cosh^{2}\theta_{\mathrm{rap}}\bigl(-1+\vec v^{\,2}\bigr)=-1
$$

is the whole input: one equation, true of every particle, containing no mass, no scale and no energy. It is conserved and complete: the norm of $\mathbb{B}$ is multiplicative, $\langle\tilde Q_1\tilde Q_2\rangle_{\natural}=\langle\tilde Q_1\rangle_{\natural}\langle\tilde Q_2\rangle_{\natural}$, and a boost multiplies on the two sides by elements of unit norm, so $\langle\tilde V_\Phi'\rangle_{\natural}=-1$ in every frame and along the worldline — the group preserves the constraint rather than the constraint being imposed after the fact. The element has four real coefficients and the norm is one real condition; the three that remain are the three components of the velocity.

The limit is taken on $\tilde V_\Phi$ and not on $\tilde P_\Phi=m\tilde V_\Phi$ because the mass is a free real scale — the norm is homogeneous and the light cone is scale-invariant — so a limit on $\tilde P_\Phi$ would carry the mass in every coefficient and the mass would enter by a route the constraint never authorised; on $\tilde V_\Phi$ the limit is a statement about a dimensionless element and the mass enters once, at the end, where the scale is attached.

### 2. The excess, and the one rule

The two parts of the element are $\cosh\theta_{\mathrm{rap}}$ and $\cosh\theta_{\mathrm{rap}} v$, and their ratio is $\tanh\theta_{\mathrm{rap}}=\lvert\vec v\rvert$ exactly; the limit is the statement that this ratio is small. Define the excess once, without approximating,

$$
\bigl\lvert i\cosh\theta_{\mathrm{rap}}\,e_t\bigr\rvert=\cosh\theta_{\mathrm{rap}}=1+\varepsilon,\qquad \varepsilon:=\cosh\theta_{\mathrm{rap}}-1,
$$

which vanishes at rest and grows without bound as $\lvert\vec v\rvert\to1$. Squaring the constraint gives the exact difference of squares,

$$
\cosh^{2}\theta_{\mathrm{rap}}\tanh^{2}\theta_{\mathrm{rap}}=\cosh^{2}\theta_{\mathrm{rap}}-1=(\cosh\theta_{\mathrm{rap}}-1)(\cosh\theta_{\mathrm{rap}}+1)\qquad\Longleftrightarrow\qquad (1+\varepsilon)^{2}\tanh^{2}\theta_{\mathrm{rap}}=\varepsilon(2+\varepsilon),
$$

so the square of the vector part is twice the excess plus the square of the excess; solving for $\varepsilon$ and iterating from $\varepsilon_0=0$ gives

$$
\varepsilon=\frac{\tanh^{2}\theta_{\mathrm{rap}}}{2}+\frac{3\tanh^{4}\theta_{\mathrm{rap}}}{8}+\frac{5\tanh^{6}\theta_{\mathrm{rap}}}{16}+\cdots,
$$

and the first term is the whole limit.

The rule: keep the temporal slot to its first correction and the vector slot to its zeroth,

$$
\tilde V_\Phi=\cosh\theta_{\mathrm{rap}}\bigl(i\,e_t+\vec v\bigr)\quad\longrightarrow\quad \tilde V_{\Phi,1}=i\Bigl(1+\frac{\tanh^{2}\theta_{\mathrm{rap}}}{2}\Bigr)e_t+\vec v .
$$

The slots are truncated differently on purpose: the temporal slot decides the energy, so its order-$\tanh^{2}\theta_{\mathrm{rap}}$ correction is the kinetic energy and must be kept; the vector slot is already of order $\tanh\theta_{\mathrm{rap}}$, so its relative order-$\tanh^{2}\theta_{\mathrm{rap}}$ correction is of order $\tanh^{3}\theta_{\mathrm{rap}}$ in the element and lies beyond the order kept.

The error is closed-form and differs between the slots: from comparing each slot with the exact one,

$$
\frac{\tfrac12\tanh^{2}\theta_{\mathrm{rap}}}{\cosh\theta_{\mathrm{rap}}-1}=\frac{\cosh\theta_{\mathrm{rap}}+1}{2\cosh^{2}\theta_{\mathrm{rap}}}=1-\frac{3}{4}\tanh^{2}\theta_{\mathrm{rap}}-\frac{1}{16}\tanh^{4}\theta_{\mathrm{rap}}+\cdots,\qquad \frac{v}{\cosh\theta_{\mathrm{rap}} v}=\frac{1}{\cosh\theta_{\mathrm{rap}}}=1-\frac{1}{2}\tanh^{2}\theta_{\mathrm{rap}}-\frac{1}{8}\tanh^{4}\theta_{\mathrm{rap}}+\cdots .
$$

Both ratios are exact at every speed and their series give the truncation order; the temporal slot undershoots by $\frac34\tanh^{2}\theta_{\mathrm{rap}}$ and the vector slot by $\frac12\tanh^{2}\theta_{\mathrm{rap}}$, so the rule is exact to order $\tanh^{2}\theta_{\mathrm{rap}}$ and its leading error is of order $\tanh^{4}\theta_{\mathrm{rap}}$ in the element.

Why not keep the norm exact? The two slots are one degree of freedom short of the constraint, so one can instead fix $\vec v$ and solve for the temporal coefficient, $\sqrt{1+\tanh^{2}\theta_{\mathrm{rap}}}=1+\frac{\tanh^{2}\theta_{\mathrm{rap}}}{2}-\frac{\tanh^{4}\theta_{\mathrm{rap}}}{8}+\cdots$, which satisfies the norm exactly at every speed. That element is not the one to keep, because the norm is not the observable — the energy is — and the coefficient $\frac12\tanh^{2}\theta_{\mathrm{rap}}$ is what makes the kinetic energy $\mathcal{E}$ equal both $\frac12mv^{2}$ and $\frac{p^{2}}{2m}$ in the same scheme. The two choices agree at the order kept and part at order $\tanh^{4}\theta_{\mathrm{rap}}$: the truncated element has $\langle\tilde V_{\Phi,1}\rangle_{\natural}=-(1+\frac{\tanh^{4}\theta_{\mathrm{rap}}}{4})$, a relative error of $2.5\times10^{-9}$ at $\tanh\theta_{\mathrm{rap}}=0.01$.

In rapidity $\theta_{\mathrm{rap}}$: with $\cosh\theta_{\mathrm{rap}}=(1-\tanh^{2}\theta_{\mathrm{rap}})^{-1/2}$ and $\cosh\theta_{\mathrm{rap}}\tanh\theta_{\mathrm{rap}}=\sinh\theta_{\mathrm{rap}}$ the constraint reads $\cosh^{2}\theta_{\mathrm{rap}}-\sinh^{2}\theta_{\mathrm{rap}}=1$, and $\cosh\theta_{\mathrm{rap}}-1=\frac{\theta_{\mathrm{rap}}^{2}}{2}+\frac{\theta_{\mathrm{rap}}^{4}}{24}+\cdots$; the limit is the statement that the rapidity is small, and the excess is the squared rapidity, halved at leading order.

### 3. The scale attaches once

Let $\tilde X_\Phi=\digamma_{\mathrm{scl}}\tilde V_\Phi$ with $\digamma_{\mathrm{scl}}$ a real scale, the same for every state, and $\tilde X_{\Phi,1}=\digamma_{\mathrm{scl}}\tilde V_{\Phi,1}$; then

$$
\tilde X_\Phi=\digamma_{\mathrm{scl}}\cosh\theta_{\mathrm{rap}}\bigl(i\,e_t+\vec v\bigr),\qquad \langle\tilde X_\Phi\rangle_{\natural}=-\digamma_{\mathrm{scl}}^{2},\qquad \tilde X_\Phi-\tilde X_{\Phi,1}=\digamma_{\mathrm{scl}}\bigl(\tilde V_\Phi-\tilde V_{\Phi,1}\bigr) :
$$

the norm scales as a square and the error as the first power, so the limit transfers by one multiplication and no member of the family needs its own expansion. That is why five elements form one table and not five derivations.

| Element | $\digamma_{\mathrm{scl}}$ | Exact | Order $\tanh^{2}\theta_{\mathrm{rap}}$ | Next term |
|---|---|---|---|---|
| $\tilde V_\Phi$ | $1$ | $\cosh\theta_{\mathrm{rap}}(i\,e_t+\vec v)$ | $i\bigl(1+\frac{\tanh^{2}\theta_{\mathrm{rap}}}{2}\bigr)e_t+\vec v$ | $\frac{3}{8}ic\,\tanh^{4}\theta_{\mathrm{rap}}e_t+\frac{\tanh^{2}\theta_{\mathrm{rap}}}{2}\vec v$ |
| $\tilde P_\Phi$ | $m$ | $iE\,e_t+\vec p$ | $im\bigl(1+\frac{\tanh^{2}\theta_{\mathrm{rap}}}{2}\bigr)e_t+m\vec v$ | $\frac{3}{8}imc\,\tanh^{4}\theta_{\mathrm{rap}}e_t+\frac{\tanh^{2}\theta_{\mathrm{rap}}}{2}m\vec v$ |
| $\tilde J_\Phi$ | $\rho_0$ | $ic\rho\,e_t+\vec j$ | $i\rho_0\bigl(1+\frac{\tanh^{2}\theta_{\mathrm{rap}}}{2}\bigr)e_t+\rho_0\vec v$ | $\frac{3}{8}i\rho_0\tanh^{4}\theta_{\mathrm{rap}}e_t+\frac{\tanh^{2}\theta_{\mathrm{rap}}}{2}\rho_0\vec v$ |
| $\tilde A_\Phi$ | $a'_{t,0}$ | $ia'_te_t+\vec A$ | $ia'_{t,0}\bigl(1+\frac{\tanh^{2}\theta_{\mathrm{rap}}}{2}\bigr)e_t+a'_{t,0}\vec v$ | $\frac{3}{8}ia'_{t,0}\tanh^{4}\theta_{\mathrm{rap}}e_t+\frac{\tanh^{2}\theta_{\mathrm{rap}}}{2}a'_{t,0}\vec v$ |

Here $\vec v$ is the velocity, $E=\cosh\theta_{\mathrm{rap}} m$, $\vec p=\cosh\theta_{\mathrm{rap}} m\vec v$, $\rho$ is the charge density of $\tilde J_\Phi$, and $\tilde A_\Phi=ia'_te_t+\vec A$ with $a'_{t,0}$ its value at rest, $a'_{t,0}$ real. The first row is the base case, the second its scale, and the last three the same statement in wave numbers, in a charge density and in a potential; in every row the truncation drops the same two pieces — $\frac38$ of the temporal slot at order $\tanh^{4}\theta_{\mathrm{rap}}$ and $\frac12\tanh^{2}\theta_{\mathrm{rap}}$ of the vector slot.

### 4. What the momentum row reads off

The $\tilde P_\Phi$ row gives

$$
E=m\Bigl(1+\frac{\tanh^{2}\theta_{\mathrm{rap}}}{2}\Bigr),\qquad \vec p=m\vec v,\qquad \mathcal{E}:=E-m=\frac{1}{2}mv^{2},
$$

and the three are one statement: the kinetic energy is the leading correction of the temporal slot, the momentum is the vector slot with the scale attached, and the two agree because $\frac{p^{2}}{2m}=\frac12m\vec v^{\,2}=\mathcal{E}$ holds *exactly* in the truncated scheme. That consistency is the warrant for truncating the slots differently: any other split breaks the equality between the kinetic energy and $p^{2}/2m$.

The alternative rule — keep $\vec p$ exact and set $E=m+p^{2}/2m$ — is closer, with

$$
\frac{p^{2}/2m}{\mathcal{E}}=\frac{\cosh\theta_{\mathrm{rap}}+1}{2}=1+\frac{\tanh^{2}\theta_{\mathrm{rap}}}{2}+O(\tanh^{4}\theta_{\mathrm{rap}})
$$

against $1-\frac34\tanh^{2}\theta_{\mathrm{rap}}$ for the rule above, but its price is that the vector slot then carries $\cosh\theta_{\mathrm{rap}}$, so the truncated element is not a polynomial in $\tanh\theta_{\mathrm{rap}}$ and the family of the table is lost: the rule above is the one truncation of the family that is polynomial at the order kept.

For the current, $\rho=\cosh\theta_{\mathrm{rap}}\rho_0$ and $\vec j=\rho\vec v$, so the truncation gives $\rho=\rho_0(1+\frac{\tanh^{2}\theta_{\mathrm{rap}}}{2})$ and $\vec j=\rho_0\vec v$: the charge density is the temporal slot, so it keeps the correction and the current follows it. For the potential of one charge in uniform motion, $\tilde A_\Phi\propto\tilde V_\Phi$, so the scalar part scales as the temporal slot and the vector part as the velocity: $\lvert\vec A\rvert/a'_t=\tanh\theta_{\mathrm{rap}}$ and $\lvert\vec B\rvert/\lvert\vec E\rvert=\tanh\theta_{\mathrm{rap}}$ — the magnetic field is a first-order effect and the electric field zeroth order, the vector potential appearing at order $\tanh\theta_{\mathrm{rap}}$ where the scalar potential is already present at rest.

Outside the family: a general four-potential is a four-vector of the sector but not a multiple of one $\tilde V_\Phi$, and neither is a superposition of charges, their components being independent; the field biquaternion $\tilde F$ is a multiple of no $\tilde V_\Phi$; and the boost rotor has unit norm and belongs to the group, not to the state, its limit being a degeneration in which the boost becomes a shear.

### 5. What the limit does not do

- No branch is selected: the temporal part is $\cosh\theta_{\mathrm{rap}}$ with $\cosh\theta_{\mathrm{rap}}>0$ by construction, so there is no second branch to exclude; a second root appears only when the constraint is squared into $E^{2}=p^{2}+m^{2}$, and that root is not a second kind of four-velocity — no solution has been thrown away.
- The constant is not a knob: the limit is taken on the state, and the unit speed is fixed, not varied; only $\cosh\theta_{\mathrm{rap}}-1$ goes to zero.
- It does not produce spin or antiparticles: the constraint is one equation on one element and intrinsic angular momentum needs a multicomponent field; the corpus reaches the spinor case through the square root of the wave operator and the negative energy branch through second quantisation.
- It does not produce a wave equation: a velocity is not an operator and no derivative is taken; the truncated energy becomes the free Schrödinger equation only once a derivative acts on a field, which is a separate step.
- It does not re-derive Galilean kinematics: what is expanded is the state, not the transformation law between frames.

Two limits, not one: this is the *kinematic* limit, the vector part of the element small against the temporal part; the central-scalar restriction says which directions of the algebra are occupied and holds at any speed, and a slowly moving spinning top satisfies the kinematic limit while violating the central-scalar restriction.

## Numbers Kept from the Original

The case check, exact in its first columns: at $\tanh\theta_{\mathrm{rap}}=0.01$, $\cosh\theta_{\mathrm{rap}}=1.00005000$ and $\cosh\theta_{\mathrm{rap}}-1=5.0004\times10^{-5}$ against $\frac12\tanh^{2}\theta_{\mathrm{rap}}=5.0000\times10^{-5}$, with ratios $0.999925$ and $0.999950$; at $\tanh\theta_{\mathrm{rap}}=0.10$, $\cosh\theta_{\mathrm{rap}}=1.00503782$, $\cosh\theta_{\mathrm{rap}}-1=5.0378\times10^{-3}$ against $5.0000\times10^{-3}$, ratios $0.992494$ and $0.994987$; at $\tanh\theta_{\mathrm{rap}}=0.50$, $\cosh\theta_{\mathrm{rap}}=1.15470054$, $\cosh\theta_{\mathrm{rap}}-1=1.5470\times10^{-1}$ against $1.2500\times10^{-1}$, ratios $0.808013$ and $0.866025$; at $\tanh\theta_{\mathrm{rap}}=0.90$, $\cosh\theta_{\mathrm{rap}}=2.29415734$, $\cosh\theta_{\mathrm{rap}}-1=1.2942$ against $4.0500\times10^{-1}$, ratios $0.312945$ and $0.435890$. The fourth column over the third is the fifth, which equals $1-\frac34\tanh^{2}\theta_{\mathrm{rap}}-\frac{1}{16}\tanh^{4}\theta_{\mathrm{rap}}$, and the sixth equals $1-\frac12\tanh^{2}\theta_{\mathrm{rap}}-\frac18\tanh^{4}\theta_{\mathrm{rap}}$, the residual being of order $\tanh^{6}\theta_{\mathrm{rap}}$ in each case; the limit is for the first row and not the last, since at $\tanh\theta_{\mathrm{rap}}=0.5$ the temporal slot already costs nineteen per cent.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

With the scale attached, for the electron with $m=1.670\times10^{-23}$: at $\tanh\theta_{\mathrm{rap}}=0.01$, $E=1.6698\times10^{-23}$, $\mathcal{E}=8.3495\times10^{-28}$, $\frac12mv^{2}=8.3488\times10^{-28}$, ratio $0.999925$; at $\tanh\theta_{\mathrm{rap}}=0.10$, $E=1.6782\times10^{-23}$, $\mathcal{E}=8.4119\times10^{-26}$, $\frac12mv^{2}=8.3488\times10^{-26}$, ratio $0.992494$; at $\tanh\theta_{\mathrm{rap}}=0.50$, $E=1.9281\times10^{-23}$, $\mathcal{E}=2.5830\times10^{-24}$, $\frac12mv^{2}=2.0872\times10^{-24}$, ratio $0.808013$; at $\tanh\theta_{\mathrm{rap}}=0.90$, $E=3.8308\times10^{-23}$, $\mathcal{E}=2.1609\times10^{-23}$, $\frac12mv^{2}=6.7626\times10^{-24}$, ratio $0.312945$. The ratio column is the same in the two tables, as it must be, since the scale multiplies the exact and the truncated excess alike.

The identities — the difference of squares, the two ratios $\frac{\cosh\theta_{\mathrm{rap}}+1}{2\cosh^{2}\theta_{\mathrm{rap}}}$ and $1/\cosh\theta_{\mathrm{rap}}$, and the truncated norm $-(1+\frac{\tanh^{4}\theta_{\mathrm{rap}}}{4})$ — were evaluated at one hundred speeds spanning $\tanh\theta_{\mathrm{rap}}=10^{-2}$ to $0.99$ and hold to $10^{-13}$ relative, which is the arithmetic; the norm-exact alternative $\sqrt{1+\tanh^{2}\theta_{\mathrm{rap}}}$ holds to the same accuracy.

## Five-Sentence Summary

1. The kinematic content is one element and one constraint, $\tilde V_\Phi=\cosh\theta_{\mathrm{rap}}(i\,e_t+\vec v)\in\mathbb{B}_\Phi$ with $\langle\tilde V_\Phi\rangle_{\natural}=-1$, frame-independent and conserved because the norm is multiplicative and a boost is a rotor conjugation.
2. The parameter is the exact ratio $\tanh\theta_{\mathrm{rap}}=v$, and the excess $\varepsilon=\cosh\theta_{\mathrm{rap}}-1$ obeys $(1+\varepsilon)^{2}\tanh^{2}\theta_{\mathrm{rap}}=\varepsilon(2+\varepsilon)$, with series $\frac{\tanh^{2}\theta_{\mathrm{rap}}}{2}+\frac{3\tanh^{4}\theta_{\mathrm{rap}}}{8}+\frac{5\tanh^{6}\theta_{\mathrm{rap}}}{16}+\cdots$.
3. The limit is one rule — keep the excess to order $\tanh^{2}\theta_{\mathrm{rap}}$ in the temporal slot and drop it in the vector slot — giving $\tilde V_{\Phi,1}=ic(1+\frac{\tanh^{2}\theta_{\mathrm{rap}}}{2})e_t+\vec v$, exact to order $\tanh^{2}\theta_{\mathrm{rap}}$ with leading error of order $\tanh^{4}\theta_{\mathrm{rap}}$, and $\frac{\cosh\theta_{\mathrm{rap}}+1}{2\cosh^{2}\theta_{\mathrm{rap}}}=1-\frac34\tanh^{2}\theta_{\mathrm{rap}}+\cdots$ against $\frac1\cosh\theta_{\mathrm{rap}}=1-\frac12\tanh^{2}\theta_{\mathrm{rap}}+\cdots$.
4. The scale attaches once, so every element of the family truncates by one multiplication, giving $E=m+\frac12mv^{2}$, $\vec p=m\vec v$, $\mathcal{E}=p^{2}/2m$, and the same statements in charge density and in the potential of one charge.
5. A wave equation takes one more step, applying a derivative to the field, and that step is not part of the limit.

## One-Sentence Version

The non-relativistic limit is one rule applied to one element — keep the excess of $\cosh\theta_{\mathrm{rap}}$ to order $\tanh^{2}\theta_{\mathrm{rap}}$ in the temporal slot and drop it in the vector slot — and the scale then carries it to energy, momentum, current and potential unchanged.

## What This Simplification Omits

- The conventions paragraph on the basis, the two sectors, the discussion of the second limit in detail, the full case-check tables in their original layout, and the Summary of Notation and Further Reading.

Kept: the element and both its parts; the norm with the multiplicity argument and the four-coefficients-minus-one count; the velocity-versus-momentum argument; $\tanh\theta_{\mathrm{rap}}$ as the exact ratio; the definitions of $\cosh\theta_{\mathrm{rap}}$, $1+\varepsilon$ and $\varepsilon$; the difference of squares with $(1+\varepsilon)^{2}\tanh^{2}\theta_{\mathrm{rap}}=\varepsilon(2+\varepsilon)$; the series with all three coefficients; the rule and the reason the slots are truncated differently; both closed-form ratios with their exactness and leading errors; the norm-exact alternative $\sqrt{1+\tanh^{2}\theta_{\mathrm{rap}}}$, the observable argument, and the truncated norm with $2.5\times10^{-9}$ at $\tanh\theta_{\mathrm{rap}}=0.01$; the rapidity reading with $\cosh$, $\sinh$ and the $\frac{\theta^{2}}{2}+\frac{\theta^{4}}{24}$ series; the scale relations; the four-row element table with exact, order-$\tanh^{2}\theta_{\mathrm{rap}}$ and next-term columns and the $\frac38$/$\frac12$ error pieces; the energy–momentum triple with $p^{2}/2m$ and its exactness; the alternative rule with $\frac{\cosh\theta_{\mathrm{rap}}+1}{2}$ and its price; the current and potential rows with $\lvert\vec A\rvert/a'_t=\tanh\theta_{\mathrm{rap}}$ and $\lvert\vec B\rvert/\lvert\vec E\rvert=\tanh\theta_{\mathrm{rap}}$; the outside-the-family items; all five "does not do" items; the two-limits distinction; every number in both case tables with the $\tanh^{6}\theta_{\mathrm{rap}}$ residual and the nineteen-per-cent remark; and the $10^{-13}$ verification over one hundred speeds from $10^{-2}$ to $0.99$.
