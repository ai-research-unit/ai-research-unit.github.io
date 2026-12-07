# __The Non-Relativistic Limit of Relativistic Mechanics in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-non-relativistic-limit-of-relativistic-mechanics-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Relativistic mechanics in biquaternion form rests on one element and one constraint — $\tilde V_\Phi=\gamma(ic\,e_t+\vec v)$ with $\langle\tilde V_\Phi\rangle_{\natural}=-c^{2}$ — and its non-relativistic limit is a single rule: keep the excess of $\gamma$ (the Lorentz factor) to order $\beta^{2}$ in the temporal slot and drop it in the vector slot, which is exact to order $\beta^{2}$ with a leading error of order $\beta^{4}$.

## The Load-Bearing Ideas

### 1. One element, one constraint, and why the limit is taken on the velocity

The element is the four-velocity, a biquaternion of the material sector $\mathbb{B}_\Phi$ (the anti-Hermitian one: imaginary scalar part, real vector part); the constraint is its norm, the same for every particle and in every frame; the four-momentum, four-wave-number, four-current and one-charge potential are that element multiplied by a scale. The norm

$$
\langle\tilde V_\Phi\rangle_{\natural}=\tilde V_\Phi\tilde V_\Phi^{\natural}=\gamma^{2}\bigl(-c^{2}+\vec v^{\,2}\bigr)=-c^{2}
$$

is the whole input: one equation, true of every particle, containing no mass, no scale and no energy. It is conserved and complete: the norm of $\mathbb{B}$ is multiplicative, $\langle\tilde Q_1\tilde Q_2\rangle_{\natural}=\langle\tilde Q_1\rangle_{\natural}\langle\tilde Q_2\rangle_{\natural}$, and a boost multiplies on the two sides by elements of unit norm, so $\langle\tilde V_\Phi'\rangle_{\natural}=-c^{2}$ in every frame and along the worldline — the group preserves the constraint rather than the constraint being imposed after the fact. The element has four real coefficients and the norm is one real condition; the three that remain are the three components of the velocity.

The limit is taken on $\tilde V_\Phi$ and not on $\tilde P_\Phi=m\tilde V_\Phi$ because the mass is a free real scale — the norm is homogeneous and the light cone is scale-invariant — so a limit on $\tilde P_\Phi$ would carry the mass in every coefficient and the mass would enter by a route the constraint never authorised; on $\tilde V_\Phi$ the limit is a statement about a dimensionless element and the mass enters once, at the end, where the scale is attached.

### 2. The excess, and the one rule

The two parts of the element are $\gamma c$ and $\gamma v$, and their ratio is $\beta=\lvert\vec v\rvert/c$ exactly; the limit is the statement that this ratio is small. Define the excess once, without approximating,

$$
\tfrac{1}{c}\bigl\lvert i\gamma c\,e_t\bigr\rvert=\gamma=1+\varepsilon,\qquad \varepsilon:=\gamma-1,
$$

which vanishes at rest and grows without bound as $\lvert\vec v\rvert\to c$. Squaring the constraint and dividing by $c^{2}$ gives the exact difference of squares,

$$
\gamma^{2}\beta^{2}=\gamma^{2}-1=(\gamma-1)(\gamma+1)\qquad\Longleftrightarrow\qquad (1+\varepsilon)^{2}\beta^{2}=\varepsilon(2+\varepsilon),
$$

so the square of the vector part, in units of $c^{2}$, is twice the excess plus the square of the excess; solving for $\varepsilon$ and iterating from $\varepsilon_0=0$ gives

$$
\varepsilon=\frac{\beta^{2}}{2}+\frac{3\beta^{4}}{8}+\frac{5\beta^{6}}{16}+\cdots,
$$

and the first term is the whole limit.

The rule: keep the temporal slot to its first correction and the vector slot to its zeroth,

$$
\tilde V_\Phi=\gamma\bigl(i\,c\,e_t+\vec v\bigr)\quad\longrightarrow\quad \tilde V_{\Phi,1}=i\,c\Bigl(1+\frac{\beta^{2}}{2}\Bigr)e_t+\vec v .
$$

The slots are truncated differently on purpose: the temporal slot decides the energy, so its order-$\beta^{2}$ correction is the kinetic energy and must be kept; the vector slot is already of order $\beta$, so its relative order-$\beta^{2}$ correction is of order $\beta^{3}$ in the element and lies beyond the order kept.

The error is closed-form and differs between the slots: from comparing each slot with the exact one,

$$
\frac{\tfrac12\beta^{2}}{\gamma-1}=\frac{\gamma+1}{2\gamma^{2}}=1-\frac{3}{4}\beta^{2}-\frac{1}{16}\beta^{4}+\cdots,\qquad \frac{v}{\gamma v}=\frac{1}{\gamma}=1-\frac{1}{2}\beta^{2}-\frac{1}{8}\beta^{4}+\cdots .
$$

Both ratios are exact at every speed and their series give the truncation order; the temporal slot undershoots by $\frac34\beta^{2}$ and the vector slot by $\frac12\beta^{2}$, so the rule is exact to order $\beta^{2}$ and its leading error is of order $\beta^{4}$ in the element.

Why not keep the norm exact? The two slots are one degree of freedom short of the constraint, so one can instead fix $\vec v$ and solve for the temporal coefficient, $c\sqrt{1+\beta^{2}}=c(1+\frac{\beta^{2}}{2}-\frac{\beta^{4}}{8}+\cdots)$, which satisfies the norm exactly at every speed. That element is not the one to keep, because the norm is not the observable — the energy is — and the coefficient $\frac12\beta^{2}$ is what makes the kinetic energy $\mathcal{E}$ equal both $\frac12mv^{2}$ and $\frac{p^{2}}{2m}$ in the same scheme. The two choices agree at the order kept and part at order $\beta^{4}$: the truncated element has $\langle\tilde V_{\Phi,1}\rangle_{\natural}=-c^{2}(1+\frac{\beta^{4}}{4})$, a relative error of $2.5\times10^{-9}$ at $\beta=0.01$.

In rapidity $\theta_{\mathrm{rpd}}$: with $\gamma=\cosh\theta_{\mathrm{rpd}}$ and $\gamma\beta=\sinh\theta_{\mathrm{rpd}}$ the constraint reads $\cosh^{2}\theta_{\mathrm{rpd}}-\sinh^{2}\theta_{\mathrm{rpd}}=1$, and $\gamma-1=\frac{\theta_{\mathrm{rpd}}^{2}}{2}+\frac{\theta_{\mathrm{rpd}}^{4}}{24}+\cdots$; the limit is the statement that the rapidity is small, and the excess is the squared rapidity, halved at leading order.

### 3. The scale attaches once

Let $\tilde X_\Phi=\digamma_{\mathrm{scl}}\tilde V_\Phi$ with $\digamma_{\mathrm{scl}}$ a real scale, the same for every state, and $\tilde X_{\Phi,1}=\digamma_{\mathrm{scl}}\tilde V_{\Phi,1}$; then

$$
\tilde X_\Phi=\digamma_{\mathrm{scl}}\gamma\bigl(ic\,e_t+\vec v\bigr),\qquad \langle\tilde X_\Phi\rangle_{\natural}=-\digamma_{\mathrm{scl}}^{2}c^{2},\qquad \tilde X_\Phi-\tilde X_{\Phi,1}=\digamma_{\mathrm{scl}}\bigl(\tilde V_\Phi-\tilde V_{\Phi,1}\bigr) :
$$

the norm scales as a square and the error as the first power, so the limit transfers by one multiplication and no member of the family needs its own expansion. That is why five elements form one table and not five derivations.

| Element | $\digamma_{\mathrm{scl}}$ | Exact | Order $\beta^{2}$ | Next term |
|---|---|---|---|---|
| $\tilde V_\Phi$ | $1$ | $\gamma(ic\,e_t+\vec v)$ | $ic\bigl(1+\frac{\beta^{2}}{2}\bigr)e_t+\vec v$ | $\frac{3}{8}ic\,\beta^{4}e_t+\frac{\beta^{2}}{2}\vec v$ |
| $\tilde P_\Phi$ | $m$ | $i\frac{E}{c}e_t+\vec p$ | $imc\bigl(1+\frac{\beta^{2}}{2}\bigr)e_t+m\vec v$ | $\frac{3}{8}imc\,\beta^{4}e_t+\frac{\beta^{2}}{2}m\vec v$ |
| $\tilde J_\Phi$ | $\rho_0$ | $ic\rho\,e_t+\vec j$ | $ic\rho_0\bigl(1+\frac{\beta^{2}}{2}\bigr)e_t+\rho_0\vec v$ | $\frac{3}{8}ic\rho_0\beta^{4}e_t+\frac{\beta^{2}}{2}\rho_0\vec v$ |
| $\tilde A_\Phi$ | $a'_{t,0}/c$ | $ia'_te_t+\vec A$ | $ia'_{t,0}\bigl(1+\frac{\beta^{2}}{2}\bigr)e_t+a'_{t,0}\frac{\vec v}{c}$ | $\frac{3}{8}ia'_{t,0}\beta^{4}e_t+\frac{\beta^{2}}{2}a'_{t,0}\frac{\vec v}{c}$ |

Here $\vec\beta=\vec v/c$, $E=\gamma mc^{2}$, $\vec p=\gamma m\vec v$, $\rho$ is the charge density of $\tilde J_\Phi$, and $\tilde A_\Phi=ia'_te_t+\vec A$ with $a'_{t,0}$ its value at rest, $a'_{t,0}$ real. The first row is the base case, the second its scale, and the last three the same statement in wave numbers, in a charge density and in a potential; in every row the truncation drops the same two pieces — $\frac38$ of the temporal slot at order $\beta^{4}$ and $\frac12\beta^{2}$ of the vector slot.

### 4. What the momentum row reads off

The $\tilde P_\Phi$ row gives

$$
E=mc^{2}\Bigl(1+\frac{\beta^{2}}{2}\Bigr),\qquad \vec p=m\vec v,\qquad \mathcal{E}:=E-mc^{2}=\frac{1}{2}mv^{2},
$$

and the three are one statement: the kinetic energy is the leading correction of the temporal slot, the momentum is the vector slot with the scale attached, and the two agree because $\frac{p^{2}}{2m}=\frac12m\vec v^{\,2}=\mathcal{E}$ holds *exactly* in the truncated scheme. That consistency is the warrant for truncating the slots differently: any other split breaks the equality between the kinetic energy and $p^{2}/2m$.

The alternative rule — keep $\vec p$ exact and set $E=mc^{2}+p^{2}/2m$ — is closer, with

$$
\frac{p^{2}/2m}{\mathcal{E}}=\frac{\gamma+1}{2}=1+\frac{\beta^{2}}{2}+O(\beta^{4})
$$

against $1-\frac34\beta^{2}$ for the rule above, but its price is that the vector slot then carries $\gamma$, so the truncated element is not a polynomial in $\beta$ and the family of the table is lost: the rule above is the one truncation of the family that is polynomial at the order kept.

For the current, $\rho=\gamma\rho_0$ and $\vec j=\rho\vec v$, so the truncation gives $\rho=\rho_0(1+\frac{\beta^{2}}{2})$ and $\vec j=\rho_0\vec v$: the charge density is the temporal slot, so it keeps the correction and the current follows it. For the potential of one charge in uniform motion, $\tilde A_\Phi\propto\tilde V_\Phi$, so the scalar part scales as the temporal slot and the vector part as the velocity: $\lvert\vec A\rvert/a'_t=\beta$ and $\lvert\vec B\rvert/\lvert\vec E\rvert=\beta/c$ — the magnetic field is a first-order effect and the electric field zeroth order, the vector potential appearing at order $\beta$ where the scalar potential is already present at rest.

Outside the family: a general four-potential is a four-vector of the sector but not a multiple of one $\tilde V_\Phi$, and neither is a superposition of charges, their components being independent; the field biquaternion $\tilde F$ is a multiple of no $\tilde V_\Phi$; and the boost rotor has unit norm and belongs to the group, not to the state, its limit being a degeneration in which the boost becomes a shear.

### 5. What the limit does not do

- No branch is selected: the temporal part is $\gamma c$ with $\gamma>0$ by construction, so there is no second branch to exclude; a second root appears only when the constraint is squared into $E^{2}=p^{2}c^{2}+m^{2}c^{4}$, and that root is not a second kind of four-velocity — no solution has been thrown away.
- The constant is not a knob: the limit is taken on the state, not on $c$; setting $c\to\infty$ would contradict the Maxwell equations the constant comes from, and only $\gamma-1$ goes to zero.
- It does not produce spin or antiparticles: the constraint is one equation on one element and intrinsic angular momentum needs a multicomponent field; the corpus reaches the spinor case through the square root of the wave operator and the negative energy branch through second quantisation.
- It does not produce a wave equation: a velocity is not an operator and no derivative is taken; the truncated energy becomes the free Schrödinger equation only once a derivative acts on a field, which is a separate step.
- It does not re-derive Galilean kinematics: what is expanded is the state, not the transformation law between frames.

Two limits, not one: this is the *kinematic* limit, the vector part of the element small against the temporal part; the central-scalar restriction says which directions of the algebra are occupied and holds at any speed, and a slowly moving spinning top satisfies the kinematic limit while violating the central-scalar restriction.

## Numbers Kept from the Original

The case check, exact in its first columns: at $\beta=0.01$, $\gamma=1.00005000$ and $\gamma-1=5.0004\times10^{-5}$ against $\frac12\beta^{2}=5.0000\times10^{-5}$, with ratios $0.999925$ and $0.999950$; at $\beta=0.10$, $\gamma=1.00503782$, $\gamma-1=5.0378\times10^{-3}$ against $5.0000\times10^{-3}$, ratios $0.992494$ and $0.994987$; at $\beta=0.50$, $\gamma=1.15470054$, $\gamma-1=1.5470\times10^{-1}$ against $1.2500\times10^{-1}$, ratios $0.808013$ and $0.866025$; at $\beta=0.90$, $\gamma=2.29415734$, $\gamma-1=1.2942$ against $4.0500\times10^{-1}$, ratios $0.312945$ and $0.435890$. The fourth column over the third is the fifth, which equals $1-\frac34\beta^{2}-\frac{1}{16}\beta^{4}$, and the sixth equals $1-\frac12\beta^{2}-\frac18\beta^{4}$, the residual being of order $\beta^{6}$ in each case; the limit is for the first row and not the last, since at $\beta=0.5$ the temporal slot already costs nineteen per cent.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

With the scale attached, for the electron with $mc^{2}=1.670\times10^{-23}$: at $\beta=0.01$, $E=1.6698\times10^{-23}$, $\mathcal{E}=8.3495\times10^{-28}$, $\frac12mv^{2}=8.3488\times10^{-28}$, ratio $0.999925$; at $\beta=0.10$, $E=1.6782\times10^{-23}$, $\mathcal{E}=8.4119\times10^{-26}$, $\frac12mv^{2}=8.3488\times10^{-26}$, ratio $0.992494$; at $\beta=0.50$, $E=1.9281\times10^{-23}$, $\mathcal{E}=2.5830\times10^{-24}$, $\frac12mv^{2}=2.0872\times10^{-24}$, ratio $0.808013$; at $\beta=0.90$, $E=3.8308\times10^{-23}$, $\mathcal{E}=2.1609\times10^{-23}$, $\frac12mv^{2}=6.7626\times10^{-24}$, ratio $0.312945$. The ratio column is the same in the two tables, as it must be, since the scale multiplies the exact and the truncated excess alike.

The identities — the difference of squares, the two ratios $\frac{\gamma+1}{2\gamma^{2}}$ and $1/\gamma$, and the truncated norm $-c^{2}(1+\frac{\beta^{4}}{4})$ — were evaluated at one hundred speeds spanning $\beta=10^{-2}$ to $0.99$ and hold to $10^{-13}$ relative, which is the arithmetic; the norm-exact alternative $c\sqrt{1+\beta^{2}}$ holds to the same accuracy.

## Five-Sentence Summary

1. The kinematic content is one element and one constraint, $\tilde V_\Phi=\gamma(ic\,e_t+\vec v)\in\mathbb{B}_\Phi$ with $\langle\tilde V_\Phi\rangle_{\natural}=-c^{2}$, frame-independent and conserved because the norm is multiplicative and a boost is a rotor conjugation.
2. The parameter is the exact ratio $\beta=v/c$, and the excess $\varepsilon=\gamma-1$ obeys $(1+\varepsilon)^{2}\beta^{2}=\varepsilon(2+\varepsilon)$, with series $\frac{\beta^{2}}{2}+\frac{3\beta^{4}}{8}+\frac{5\beta^{6}}{16}+\cdots$.
3. The limit is one rule — keep the excess to order $\beta^{2}$ in the temporal slot and drop it in the vector slot — giving $\tilde V_{\Phi,1}=ic(1+\frac{\beta^{2}}{2})e_t+\vec v$, exact to order $\beta^{2}$ with leading error of order $\beta^{4}$, and $\frac{\gamma+1}{2\gamma^{2}}=1-\frac34\beta^{2}+\cdots$ against $\frac1\gamma=1-\frac12\beta^{2}+\cdots$.
4. The scale attaches once, so every element of the family truncates by one multiplication, giving $E=mc^{2}+\frac12mv^{2}$, $\vec p=m\vec v$, $\mathcal{E}=p^{2}/2m$, and the same statements in charge density and in the potential of one charge.
5. A wave equation takes one more step, applying a derivative to the field, and that step is not part of the limit.

## One-Sentence Version

The non-relativistic limit is one rule applied to one element — keep the excess of $\gamma$ to order $\beta^{2}$ in the temporal slot and drop it in the vector slot — and the scale then carries it to energy, momentum, current and potential unchanged.

## What This Simplification Omits

- The conventions paragraph on the basis, the two sectors and $c=1/\sqrt{\epsilon\mu}$, the discussion of the second limit in detail, the full case-check tables in their original layout, and the Summary of Notation and Further Reading.

Kept: the element and both its parts; the norm with the multiplicity argument and the four-coefficients-minus-one count; the velocity-versus-momentum argument; $\beta$ as the exact ratio; the definitions of $\gamma$, $1+\varepsilon$ and $\varepsilon$; the difference of squares with $(1+\varepsilon)^{2}\beta^{2}=\varepsilon(2+\varepsilon)$; the series with all three coefficients; the rule and the reason the slots are truncated differently; both closed-form ratios with their exactness and leading errors; the norm-exact alternative $c\sqrt{1+\beta^{2}}$, the observable argument, and the truncated norm with $2.5\times10^{-9}$ at $\beta=0.01$; the rapidity reading with $\cosh$, $\sinh$ and the $\frac{\theta^{2}}{2}+\frac{\theta^{4}}{24}$ series; the scale relations; the four-row element table with exact, order-$\beta^{2}$ and next-term columns and the $\frac38$/$\frac12$ error pieces; the energy–momentum triple with $p^{2}/2m$ and its exactness; the alternative rule with $\frac{\gamma+1}{2}$ and its price; the current and potential rows with $\lvert\vec A\rvert/a'_t=\beta$ and $\lvert\vec B\rvert/\lvert\vec E\rvert=\beta/c$; the outside-the-family items; all five "does not do" items; the two-limits distinction; every number in both case tables with the $\beta^{6}$ residual and the nineteen-per-cent remark; and the $10^{-13}$ verification over one hundred speeds from $10^{-2}$ to $0.99$.
