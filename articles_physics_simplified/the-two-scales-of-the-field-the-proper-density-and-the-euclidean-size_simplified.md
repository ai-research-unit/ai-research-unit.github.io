# __The Two Scales of the Field: The Proper Density and the Euclidean Size (simplified)__

----> <a href="../articles_physics/the-two-scales-of-the-field-the-proper-density-and-the-euclidean-size.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The field carries two numbers, not one — the proper density $\rho_{\mathrm{num}}=\varrho^{2}=\lvert N(\tilde\Xi)\rvert$ (the invariant length, $\varrho$ the scale) and the Euclidean size $\langle\tilde\Xi\rangle_{*}=\sum_{\imath}\lvert\Xi_{\imath}\rvert^{2}$ (the real sum of squared coefficient moduli) — and their ratio is exactly the boost: off the N-null cone $\langle\tilde\Xi\rangle_{*}/\lvert N(\tilde\Xi)\rvert=\cosh\theta_{\mathrm{rap}}$ (the flow's Lorentz factor, $\theta_{\mathrm{rap}}$ its rapidity), so the proper density is the Euclidean size divided by the flow's own $\gamma$ and the two names are one four-vector's invariant length and its time component.

## The Load-Bearing Ideas

### 1. Two numbers, and why only one is invariant

$$
N(\tilde\Xi)=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}\ \Rightarrow\ \lvert N(\tilde\Xi)\rvert=\varrho^{2}=\rho_{\mathrm{num}},\qquad \langle\tilde\Xi\rangle_{*}=\varrho^{2}\cosh\theta_{\mathrm{rap}}=n .
$$

The second is not multiplicative: $e_t+i\vec e_x$ and $e_t-i\vec e_x$ each have Euclidean size $2$ and their product is $0$, so $\langle\cdot\rangle_{*}$ is not a homomorphism while the modulus $N$ is. What the size has instead is a definite transformation law: phase and rotor act on the four complex coefficients by unitary transformations and leave it fixed, the boost acts hyperbolically and moves it. The invariant is the modulus, the frame-dependent number is the size.

| element | $N$ | $\lvert N\rvert$ | $\langle\cdot\rangle_{*}$ | ratio |
|---|---|---|---|---|
| $e_t+\vec e_x$ | $2$ | $2$ | $2$ | $1$ |
| $2e_t+i\vec e_z$ | $3$ | $3$ | $5$ | $5/3=1.6667$ |
| $e_t+(1+i)\vec e_x$ | $1+2i$ | $\sqrt5=2.2361$ | $3$ | $1.3416$ |
| $e_t+i\vec e_z$ | $0$ | $0$ | $2$ | no value |
| $\vec e_x+i\vec e_y$ | $0$ | $0$ | $2$ | no value |

The first row is real, rapidity zero, and the numbers agree; the second is a pure boost with $\varrho=\sqrt3$ and $\cosh\theta_{\mathrm{rap}}=5/3$; the third carries a central phase the ratio does not see; the last two are on the cone, where the ratio has no value and the Euclidean size is still two — not small, not zero, and not tending to zero.

### 2. The inequality: a boost costs Euclidean size at fixed modulus

$$
\lvert N(\tilde Q)\rvert\le\langle\tilde Q\rangle_{*},
$$

because $\lvert\sum_{\imath}Q_{\imath}^{2}\rvert\le\sum_{\imath}\lvert Q_{\imath}\rvert^{2}$ is the triangle inequality, with equality exactly when the coefficients have a common argument modulo $\pi$, i.e. $\tilde Q=\varkappa\tilde R$ with $\varkappa$ a complex unit and $\tilde R$ real (the summands must be non-negative real multiples of one another, $Q_{\imath}^{2}=\varkappa^{2}r_{\imath}^{2}$, and the signs absorb into real coefficients). So a boost costs Euclidean size at fixed modulus: the word's scale is a modulus and its velocity a direction, and the size charges for the direction — which is why the ratio can be a kinematic quantity at all, being the price of the velocity rather than an arbitrary function of eight real numbers.

### 3. The gap is the boost: a Lorentzian pair and Lagrange's identity

Write $Q_{\imath}=a_{\imath}+ib_{\imath}$ with $a,b\in\mathbb{R}^{4}$:

$$
N(\tilde Q)=\bigl(\lvert a\rvert^{2}-\lvert b\rvert^{2}\bigr)+2i\,a\cdot b,\qquad \langle\tilde Q\rangle_{*}=\lvert a\rvert^{2}+\lvert b\rvert^{2},
$$

a difference of squares and a sum of squares of the same two lengths — a Lorentzian pair, missing only the angle between them, which enters through Lagrange's identity in $\mathbb{R}^{4}$:

$$
\langle\tilde Q\rangle_{*}^{2}=\lvert N(\tilde Q)\rvert^{2}+4A^{2},\qquad A^{2}=\sum_{j<k}\bigl(a_jb_{\imath}-a_{\imath}b_j\bigr)^{2}=\lvert a\rvert^{2}\lvert b\rvert^{2}-(a\cdot b)^{2},
$$

with $A$ (the area of the parallelogram spanned by $a$ and $b$) summed over the six coordinate planes of $\mathbb{R}^{4}$; the first form displays the geometry, the second makes it algebraic. Dividing by $\lvert N\rvert^{2}$ turns the square into a hyperbolic identity:

$$
\Bigl(\frac{\langle\tilde Q\rangle_{*}}{\lvert N\rvert}\Bigr)^{2}-\Bigl(\frac{2A}{\lvert N\rvert}\Bigr)^{2}=1\ \Rightarrow\ \cosh\theta_{\mathrm{rap}}=\frac{\langle\tilde Q\rangle_{*}}{\lvert N\rvert},\quad \tanh\theta_{\mathrm{rap}}=\frac{2A}{\langle\tilde Q\rangle_{*}} .
$$

What this says and does not say: the pair $(\langle\cdot\rangle_{*},2A)$ lies on a hyperbola of radius $\lvert N\rvert$ and $\tanh\theta_{\mathrm{rap}}\le1$ is a property of that hyperbola — it does not derive physical causality, since a velocity bound follows only after $\vec v$ is identified with a tangent of the angle, which is the reading's input and not the algebra's output.

Measured on three boosted elements with $\varrho=1.3$, $\theta_{\mathrm{pha}}=0.4$ (second column from the eight real coordinates alone, third from the word's parameters):

| $\theta_{\mathrm{rap}}$ | $\langle\cdot\rangle_{*}/\lvert N\rvert$ | $\cosh\theta_{\mathrm{rap}}$ | $2A/\langle\cdot\rangle_{*}$ | $\tanh\theta_{\mathrm{rap}}$ |
|---|---|---|---|---|
| $0.5493$ | $1.1547005$ | $1.1547005$ | $0.5000000$ | $0.5000000$ |
| $1.0986$ | $1.6666667$ | $1.6666667$ | $0.8000000$ | $0.8000000$ |
| $3.0000$ | $10.0676620$ | $10.0676620$ | $0.9950548$ | $0.9950548$ |

Both columns agree to the seven decimals printed, a residual below $5\times10^{-8}$ — a check of the identity, not its proof.

### 4. The size is a time component; the modulus is a scalar

Boost an element by $\tilde U_{\mathrm{b}}=\cosh\frac{\theta_{\mathrm{rap},2}}{2}+i\sinh\frac{\theta_{\mathrm{rap},2}}{2}\vec u_{\mathrm b,2}$. The modulus does not move, because $N(\tilde U_{\mathrm{b}})=\cosh^{2}\frac{\theta_{\mathrm{rap},2}}{2}-\sinh^{2}\frac{\theta_{\mathrm{rap},2}}{2}=1$ and $N$ is multiplicative: $\lvert N(\tilde\Xi')\rvert=\varrho^{2}$ — the invariant length is invariant. The size moves as a time component: with $\theta_{\mathrm{btw}}$ the angle between the boost axis $\vec u_{\mathrm{b}}$ and $\vec u_{\mathrm b,2}$,

$$
\langle\tilde\Xi'\rangle_{*}=\varrho^{2}\bigl(\cosh\theta_{\mathrm{rap}}\cosh\theta_{\mathrm{rap},2}+\sinh\theta_{\mathrm{rap}}\sinh\theta_{\mathrm{rap},2}\cos\theta_{\mathrm{btw}}\bigr),
$$

which is $\cosh\theta_{\mathrm{rap},2}(u_{t}+\tanh\theta_{\mathrm{rap},2}\vec u_{\mathrm b,2}\cdot\vec u)$ for the material four-velocity element $\tilde U_\Phi=i\cosh\theta_{\mathrm{rap}}e_t+\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm b}$ (coefficient list $u_{\imath}=(\cosh\theta_{\mathrm{rap}},\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm b})$), scaled by $\varrho^{2}$. The memorable cases: a boost along the flow gives $\varrho^{2}\cosh(\theta_{\mathrm{rap}}+\theta_{\mathrm{rap},2})$ — rapidities add; a boost perpendicular gives $\varrho^{2}\cosh\theta_{\mathrm{rap}}\cosh\theta_{\mathrm{rap},2}$ — Lorentz factors multiply.

So the ratio is the flow's Lorentz factor and transforms as one, and "the Euclidean size is the coordinate density" is the statement that a coordinate density is a time component. $\lvert N\rvert$ is a scalar of the theory, $\langle\cdot\rangle_{*}$ is not, so "the field's size" is misleading wherever it appears in the reading: there is no Lorentz-invariant Euclidean size, only an invariant modulus and a frame-dependent time component. Verified with $\varrho=1$, $\theta_{\mathrm{rap}}=1.0986$, $\theta_{\mathrm{rap},2}=0.7$: the measured size and the displayed law agree to $1.3\times10^{-15}$ at $\theta_{\mathrm{btw}}=0^{\circ},30^{\circ},60^{\circ},90^{\circ},180^{\circ}$, and $\lvert N\rvert$ stays at $1$ to $2\times10^{-16}$ throughout.

### 5. The size *is* the current's time component at the spinor rung

The current is $\tilde J_{\Phi}=\rho_{\mathrm{num}}\tilde V_{\Phi}$ with $\tilde V_{\Phi}=i\tilde U_{\Psi,\mathrm{b}}^{-2}$ and $\tilde U_{\Psi,\mathrm{b}}^{-2}=\cosh\theta_{\mathrm{rap}}-i\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{b}}$, so

$$
\tilde J_{\Phi}=i\gamma\rho_{\mathrm{num}}e_t+\rho_{\mathrm{num}}\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}} .
$$

The corpus writes four-vector time components with an imaginary coefficient ($\tilde P_{\Phi}=iE\,e_t+\vec p$), so the coefficient of $e_t$ in a current is $i$ times the physical time component:

$$
\mathrm{Sc}(\tilde J_{\Phi})=i\,\gamma\rho_{\mathrm{num}}=i\,\langle\tilde\Xi\rangle_{*},\quad\text{so}\quad \langle\tilde\Xi\rangle_{*}=\frac{\mathrm{Sc}(\tilde J_{\Phi})}{i}=j_{0},
$$

with $j_{0}=\gamma\rho_{\mathrm{num}}=\mathrm{Im}\,\mathrm{Sc}(\tilde J_{\Phi})$ the real time component. The bare $\mathrm{Sc}(\tilde J_{\Phi})$ is wrong by a factor $i$ and would give an imaginary density. Checked on three words — $\varrho=1.3$, $\theta_{\mathrm{pha}}=0.4$ with $\theta_{\mathrm{rap}}\in\{0,1.0986\}$, and $\varrho=0.7$, $\theta_{\mathrm{pha}}=-2$, $\theta_{\mathrm{rap}}=2.5$ — the two sides agree to $4\times10^{-16}$, and $\mathrm{Re}\,\mathrm{Sc}(\tilde J_{\Phi})$ vanishes to $0$.

So the pair is one four-vector's invariant length and time component: proper density $=$ invariant length, Euclidean size $=$ time component, ratio $=$ the flow's Lorentz factor. Two names, and one letter twice: a reader taking $\rho_{\mathrm{num}}=\varrho^{2}$ for the field's size is reading $j_{0}/\gamma$; one taking $n$ for the proper density is reading $j_{0}$ unnormalised — neither name is wrong, and the error is using one where the other is meant, costing exactly $\cosh\theta_{\mathrm{rap}}$: one at rest, unbounded near the cone, precisely where the two get confused.

### 6. The scalar rungs show nothing, and the cone has no ratio

A central element has $a$ and $b$ collinear (both along one real line through the origin), so $A=0$ and $\langle\tilde\Xi\rangle_{*}=\lvert N(\tilde\Xi)\rvert$. The reason is dimensional: the eight coordinates occupy a two-dimensional real subspace, the parallelogram has no area, and no boost exists in one complex dimension, so $\cosh\theta_{\mathrm{rap}}=1$ identically and the Schrödinger and Klein–Gordon rungs have one scale. That is why the reading could be written below the spinor rung and exhibit none of this: the boost, the velocity and the $\gamma$ are exactly what the first-order rung lacks.

On the cone the ratio is not merely large — it has no value, diverging along every approach to a nonzero cone point (a path whose amplitude also vanishes can give any ratio and carries no information). At fixed field size the two numbers behave oppositely:

$$
\rho_{\mathrm{num}}=\lvert N\rvert\to0,\qquad \langle\tilde\Xi\rangle_{*}=\varrho^{2}\cosh\theta_{\mathrm{rap}}\to\langle\tilde\Xi\rangle_{*}\neq0 .
$$

The clean case is a chiral field with $\tilde\Xi\vec e_z=-i\tilde\Xi$: $N=0$ and $\langle\tilde\Xi\rangle_{*}=2$ for $\tilde\Xi=e_t+i\vec e_z$, with no word to read. The cone is reached at infinite rapidity with vanishing scale — $\varrho\to0$, $\theta_{\mathrm{rap}}\to\infty$, with $\varrho\cosh\frac{\theta_{\mathrm{rap}}}{2}$ and $\varrho\sinh\frac{\theta_{\mathrm{rap}}}{2}$ finite — sending $\rho_{\mathrm{num}}\to0$ while the size tends to twice the square of the surviving half-amplitude (for the chiral element, $2$, and $j_{0}=2$). So the cone is where the ratio is undefined and the pair is not: $\cosh\theta_{\mathrm{rap}}$ diverges and $\varrho^{2}$ vanishes separately while the size is continuous, so a limit on the ratio is meaningless and a limit on $(\rho_{\mathrm{num}},\langle\tilde\Xi\rangle_{*})$ is not.

| quantity | off the cone | on the cone | reason |
|---|---|---|---|
| $\rho_{\mathrm{num}}=\varrho^{2}=\lvert N\rvert$ | $>0$ | $0$ | the norm vanishes |
| $\langle\tilde\Xi\rangle_{*}$ | $\ge\rho_{\mathrm{num}}$ | $>0$ | definite on the whole algebra |
| $n=\varrho^{2}\cosh\theta_{\mathrm{rap}}$ | $=\langle\tilde\Xi\rangle_{*}$ | $=\langle\tilde\Xi\rangle_{*}$ | the same number throughout |
| $\cosh\theta_{\mathrm{rap}}$ | finite, $\ge1$ | no value | the word's factor does not exist |
| $\vec v=\tanh\theta_{\mathrm{rap}}\vec u_{\mathrm{b}}$ | $\lvert\vec v\rvert<1$ | word absent; $\lvert\vec v\rvert\to 1$ on the limiting flow | the boost cannot be normalised |
| $\varrho$ | $>0$ | $0$ | the modulus does not exist |
| $A$ | $\le\langle\tilde\Xi\rangle_{*}/2$ | $=\langle\tilde\Xi\rangle_{*}/2$ | equality is $\tanh\theta_{\mathrm{rap}}=1$ |

The fourth and last rows are one statement: a zero divisor has $\lvert N\rvert=0$ and $A=\langle\cdot\rangle_{*}/2$, so its real and imaginary parts span a maximal parallelogram — as non-parallel as two vectors of fixed lengths allow — and the flow that would carry it moves at the unit speed in the limit.

### 7. Rung by rung, and the factor of two

| rung | element | $\langle\cdot\rangle_{*}/\lvert N\rvert$ | the density in use |
|---|---|---|---|
| Schrödinger, Klein–Gordon | central | $1$ | $\rho_{\mathrm{num}}=\varrho^{2}$ |
| spin, spinor | $\tilde\Xi$ | $\cosh\theta_{\mathrm{rap}}$ | $\rho_{\mathrm{num}}=\varrho^{2}$ and $n=\varrho^{2}\cosh\theta_{\mathrm{rap}}$ |
| Proca, spin one | $\tilde A_{\Phi}$ timelike | $\cosh 2\theta_{\mathrm{rap}}$ | $\varrho=m=\sqrt{-N(\tilde A_{\Phi})}$ |

For the vector row $N(\tilde A_{\Phi})=-m^{2}$, $\varrho=m$, $\langle\tilde A_{\Phi}\rangle_{*}=m^{2}\cosh2\theta_{\mathrm{rap}}$: the modulus is the mass and the density is the mass, while the Euclidean size is the energy squared at that rapidity. The sign in $\sqrt{-N}$ is what makes $\varrho$ real and positive on the timelike branch, where the norm is negative; each column is an exact identity for its carrier, and the difference between rows is the action of the boost on that carrier, not a hierarchy of accuracy.

One boost, two angles, and the difference is how the carrier transforms: a spinor transforms by left multiplication, $\xi\mapsto\tilde U\xi$, so a boost of rapidity $\theta_{\mathrm{rap}}$ enters at half the rapidity; a four-vector by congruence, $X\mapsto\tilde UX\tilde U^{*}$, so the same boost enters at full rapidity. Hence $\langle\tilde\Xi\rangle_{*}=\varrho^{2}\cosh\theta_{\mathrm{rap}}$ on a spinor and $\lvert N(\tilde A_{\Phi})\rvert\cosh2\theta_{\mathrm{rap}}$ on a four-vector, both for an element boosted from rest by $\theta_{\mathrm{rap}}$. For the vector, with $\tilde A_{\Phi}=m(i\cosh\theta_{\mathrm{rap}}e_t+\sinh\theta_{\mathrm{rap}}\vec u)$: $N=-m^{2}(\cosh^{2}-\sinh^{2})=-m^{2}$ and $\langle\cdot\rangle_{*}=m^{2}(\cosh^{2}+\sinh^{2})=m^{2}\cosh2\theta_{\mathrm{rap}}$. The factor of two is the carrier's: the four-vector carries the boost twice, once in each factor of the congruence — which explains why the vector-case ratio is $\cosh\theta_{\mathrm{rap},w}$ and not $\cosh\theta_{\mathrm{rap}}$, by the half-angle and not by a convention.

## What the Article Does Not Claim

- It does not claim a new algebraic theorem: the identity $\langle\tilde Q\rangle_{*}^{2}=\lvert N\rvert^{2}+4A^{2}$ is Lagrange's in $\mathbb{R}^{4}$; the contribution is the relation between the corpus's two names.
- It does not derive physical causality: $\tanh\theta_{\mathrm{rap}}\le1$ is a property of the hyperbola, and the velocity bound enters only with the reading's identification $\vec v\leftrightarrow\tanh$.
- It does not extend the reading of the size as $j_{0}$ beyond the spinor rung: at the vector rung the current is the field strength's.
- It does not settle whether a physical field puts an event on the cone.

## The Probability Fluid and the Pilot Wave

The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The reading may take the chart-free Euclidean size $\langle\tilde\Xi\rangle_{*}$ or the conserved magnitude $\rho_{P}=\lvert\rho_{\mathrm{chg}}\rvert$ as its density; probability is not required to be the conserved density. The velocity is $\vec v=\vec j/\rho_{P}$, continuity carries $\rho_{P}$ along the flow, and the pair is defined off the cone, which is where the ratio of this article has no value.

## Five-Sentence Summary

1. The proper density is the modulus of the quaternionic norm while the Euclidean size is the sum of squared coefficient moduli, and the norm never exceeds the size in modulus, with equality only for a real element up to a complex unit.
2. Writing the element as two real four-vectors makes the pair $(\lvert N\rvert,\langle\cdot\rangle_{*})$ a difference and sum of squares, and Lagrange's identity puts them on a hyperbola whose rapidity is exactly the ratio.
3. Under a boost the modulus is invariant and the size moves as a time component, so the ratio is the flow's Lorentz factor.
4. At the spinor rung the size is the current's time component (with the $i$ of the corpus's convention), so the two numbers are one four-vector's invariant length and time component.
5. The scalar rungs show nothing because there is no boost in one complex dimension, the cone is where the ratio has no value while the pair stays finite, and the Proca row's $\cosh2\theta_{\mathrm{rap}}$ is the factor of two belonging to the carrier.

## One-Sentence Version

In biquaternion form the field's two numbers are one current's invariant length and its time component, their ratio being exactly the flow's Lorentz factor, which is why "density" and "size" differ by $\cosh\theta_{\mathrm{rap}}$ — one at rest, unbounded at the cone.

## What This Simplification Omits

- The introduction's provenance and citation survey, the conventions section, the appendix's four proofs (triangle inequality, Lagrange identity, polar ratio, boost composition) and the residual tables, and the summary, notation and further reading.

Kept: the two displays and non-multiplicativity remark; the five-element table; the inequality with its equality case; the real-four-vector split with Lagrange's identity and the hyperbolic ratio; the non-causality caveat; the three-row boost check and the $5\times10^{-8}$ residual; the transformation law with both special cases and the $1.3\times10^{-15}$, $2\times10^{-16}$ checks; the current identification with the $i$ caveat and the $4\times10^{-16}$ check; the scalar-rung argument; the cone discussion with the massless path; the off/on-cone table; the rung table; and the factor-of-two argument with the vector proof.
