# __The Massless Fluid: Where the Label and Value Charts Both Fail (simplified)__

----> <a href="../articles_physics/the-massless-fluid-where-the-label-and-value-charts-both-fail.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Two failures are easy to confuse — a fluid that exists with quantities going to zero or infinity, and a corner where the fluid's own variables have gone — and here they are kept apart: at $m>0$ the fluid is fully defined and nothing is a limit, while at $m=0$ on the label cone the word has no value, the logarithm does not exist, the generator diverges and the inverse does not exist, so what remains is a direction, an intensity and the sign of the energy — a null current, not a fluid, and the two charts' failures are one object because the kernel of a null symbol is a right ideal every element of which has zero norm.

## The Load-Bearing Ideas

### 1. Two charts on two variables, with different codimensions

The fluid chart is a chart on values: given $\tilde\Xi$ it extracts $\varrho$, $\theta_{\mathrm{pha}}$, $\theta_{\mathrm{rap}}$ and the two axes, totally off the value cone and undefined on it, since the word needs $\varrho^{2}=\lvert N(\tilde\Xi)\rvert$. The Fourier chart is a chart on labels: given a mode it names a point $\tilde\Upsilon_{\Phi}$ (the label, a four-vector with imaginary time coefficient, $\tilde\Upsilon_{\Phi}=i\nu_t'e_t+\vec\nu_{\Phi}$) and writes the weight as the reciprocal of the symbol there, totally off the pole set and undefined on it.

|  | fluid chart | Fourier chart |
|---|---|---|
| variable | the value $\tilde\Xi(X)$ | the label $\tilde\Upsilon_{\Phi}$ |
| fails when | $N(\tilde\Xi)=0$ | the symbol has no inverse |
| the set | the value cone, real codimension two | the pole set, real codimension one |
| what is lost | the word: $\varrho$, the phase, the velocity | the weight: the reciprocal symbol |
| what survives | the pair $(\rho_{\mathrm{num}},\langle\tilde\Xi\rangle_{*})$ | a least-squares inverse, and the homogeneous solutions |

Neither chart refers to the other's variable — one a condition on the field at an event, the other on a label; two real equations on eight coordinates against one real on four. A failure of a chart is not a failure of the object: the field keeps its two numbers, the operator keeps its kernel, and the corner is where those two survivals are the same set.

### 2. One parameter separates them: the mass is the spacing of two level sets

The label's norm is real, so its level sets are genuine hypersurfaces:

$$
\underbrace{N(\tilde\Upsilon_{\Phi})=0}_{\text{label cone}}\qquad\text{and}\qquad\underbrace{N(\tilde\Upsilon_{\Phi})=-\nu_m^{2}}_{\text{pole set}},
$$

with $N(\tilde\Upsilon_{\Phi})=-\nu_t'^{2}+\lvert\vec\nu_{\Phi}\rvert^{2}\in\mathbb{R}$ (the mass shell being $N=-\nu_m^{2}$, i.e. $\nu_t'^{2}=\lvert\vec\nu_{\Phi}\rvert^{2}+\nu_m^{2}$, $\nu_m$ the mass in wave-number units). For $\nu_m\neq0$ no label satisfies both; for $\nu_m=0$ the two level sets are one. The content of the parameter is not that the mass shifts the dispersion but that it is the only quantity whose vanishing makes the two failures coincide in the label space.

| $\nu_t'$ | $\lvert\vec\nu_{\Phi}\rvert$ | $\nu_m$ | $N(\tilde\Upsilon_{\Phi})$ | symbol $\mathcal N$ | propagator |
|---|---|---|---|---|---|
| $1$ | $0$ | $1$ | $-1$ | $0$ | pole, on shell |
| $2$ | $\sqrt3$ | $1$ | $-1$ | $0$ | pole, on shell |
| $1$ | $1$ | $0$ | $0$ | $0$ | no inverse |
| $1$ | $1$ | $0.5$ | $0$ | $-0.25$ | exists |

The last row is the point: a label on the cone with nonzero mass has an invertible symbol — the label chart does not fail there at all. Note $\mathcal N$ (the scalar symbol $\nu_t'^{2}-\lvert\vec\nu_{\Phi}\rvert^{2}-\nu_m^{2}=-N-\nu_m^{2}$) is a different object from the quaternionic norm $N$; dropping the script manufactures a self-reference that is not there.

### 3. "Massless" names two families, and they approach different sets

|  | family one: the four-momentum | family two: the field |
|---|---|---|
| what is varied | $m$, at fixed energy $E$ | $m$, at fixed density and shape |
| the element | $\tilde P_{\Phi}$, with $\varrho=m$ | $\tilde\Xi$, with $\varrho$ the field's own scale |
| the set approached | the label cone, since $N(\tilde P_{\Phi})=-m^{2}\to0$ | none: $N(\tilde\Xi)$ does not contain $m$ |
| $\rho_{\mathrm{num}}$ | $m^{2}\to0$ | fixed by the field |
| $\gamma=E/m$ | $\to\infty$ | $\to\infty$ |
| $\digamma_{\mathrm{qnt}}$ | $\propto1/m$ | $\propto1/m$ |
| what is lost | the rest frame | the quantum layer |

The field does not thin as its mass vanishes — the mass is a parameter of the equation, not of the value. Family one at fixed energy ($m$ in units of $m$, energy in $m$):

| $m$ | $\lvert N(\tilde P_{\Phi})\rvert=m^{2}$ | $1/\lvert N\rvert$ | $\gamma=E/m$ | $\lvert\vec v\rvert$ |
|---|---|---|---|---|
| $1$ | $1$ | $1$ | $1$ | $0$ |
| $0.3$ | $0.09$ | $11.111$ | $3.333$ | $0.953939$ |
| $0.1$ | $0.01$ | $100$ | $10$ | $0.994987$ |
| $0.01$ | $10^{-4}$ | $10^{4}$ | $100$ | $0.999950$ |

One fact read four times: the invariant mass squared, its reciprocal, the frame factor that pays for it, the speed that follows ($\lvert\vec v\rvert=\sqrt{1-m^{2}/E^{2}}$). The density here is not a number of anything: its vanishing says there is no rest frame, not that a medium emptied. The last decade of mass is the only one where the speed is measurably below the unit speed, so the corner is a limit a massive momentum recedes towards, not a place it visits.

Family two holds the field fixed; the mass appears only as $1/m$ in the quantum potential, with $\Box_{\Phi}\varrho/\varrho$ a functional of shape alone:

$$
\digamma_{\mathrm{qnt}}=-\frac{1}{8\pi^{2}\nu_m}\frac{\Box_{\Phi}\varrho}{\varrho}\propto\frac{1}{m},\qquad p_{\mathrm{qnt}}=\rho_{\mathrm{num}}\digamma_{\mathrm{qnt}}\propto\frac{1}{m},
$$

and the quantum stress $\sigma_{\mathrm{qnt},ij}$ carries the same factor — so the whole quantum layer of a fixed field diverges as the mass vanishes. Checked on the two-mode superposition $\rho_{\mathrm{num}}=1+\digamma_{\mathrm{amp}}^{2}+2\digamma_{\mathrm{amp}}\cos(\Delta k\,x)$ with $\digamma_{\mathrm{amp}}=0.2$, $\Delta k=1$ in units of $\nu_m$:

| $m$ | $\digamma_{\mathrm{qnt}}$ | $m\digamma_{\mathrm{qnt}}$ |
|---|---|---|
| $1$ | $-0.010417$ | $-0.010417$ |
| $0.5$ | $-0.020833$ | $-0.010417$ |
| $0.25$ | $-0.041667$ | $-0.010417$ |

The third column's constancy is the $1/m$ law; halving the mass doubles the potential.

The force is the exception: $\mathrm{d}\vec p/\mathrm{d}t=-\gamma^{-1}\vec\nabla_{\Phi}\digamma_{\mathrm{qnt}}$ with $\gamma^{-1}=m/E$ cancels the $1/m$,

$$
\frac{\mathrm{d}\vec p}{\mathrm{d}t}=\frac{1}{8\pi^{2}E}\vec\nabla_{\Phi}\Bigl(\frac{\Box_{\Phi}\varrho}{\varrho}\Bigr),
$$

mass-free — the Bohm potential diverges and the Bohm force does not; quoting "$\digamma_{\mathrm{qnt}}$ diverges" as a failure of guidance near the wall quotes the potential and not the force. We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

The velocity defect is the fastest divergence: since $\langle\tilde V_{\Phi}\rangle_{\natural}=-1-2\digamma_{\mathrm{qnt}}/m$ and $\digamma_{\mathrm{qnt}}\propto1/m$, it grows as $1/m^{2}$ — $-0.021$ at $2\pi\nu_m=4.05\times10^{-20}$, $-0.083$ at $8.10\times10^{-20}$, $-0.333$ at $1.62\times10^{-19}$, a factor four per halving; the velocity is invertible only at a mode, and its departure from the unit fails first.

In fluid words: the fluid does not thin; the frame degrades ($\gamma\propto1/m$, no value at $m=0$); the quantum layer goes first (needs a mass); the guidance does not go (mass-free momentum rate); the momentum's frame goes and nothing else about it.

### 4. At zero mass the description stops, and what remains is a current

Set $m=0$ and every quantity stops being a value of a fluid: the density, because $\rho_{\mathrm{num}}=0$ at every event and $\gamma$ has no value, so there is no rest volume to divide by; $\digamma_{\mathrm{qnt}}$, $p_{\mathrm{qnt}}$, $\sigma_{\mathrm{qnt},ij}$ by $1/m$; $\gamma$ and the rest frame; the three-velocity, whose limit is the unit speed with no frame to measure it; the four-factor word by $N=0$; the logarithm and generator ($\ln\varrho\to-\infty$ against a divergent rapidity); the inverse ($\tilde Q^{\natural}/N$ at $N=0$). The amplitude is not driven to zero by a path: it is forced into the kernel of a null symbol, the right ideal $\tilde Q_{\mathrm{id}}\mathbb{B}$ (with $\tilde Q_{\mathrm{id}}=\tfrac12(e_t+i\vec u)$, $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$, $N(\tilde Q_{\mathrm{id}})=0$, Euclidean size $\tfrac12$), every element of which has $N=0$.

What survives is three data, none a density: a unit direction $\vec u$, an intensity $\lvert\alpha\rvert^{2}$, and the sign of the energy —

$$
\tilde J_{\Phi}=i j_0 e_t+\vec j=j_0\bigl(i e_t+\vec u\bigr),\qquad j_0=\tfrac12\lvert\alpha\rvert^{2},\qquad N(\tilde J_{\Phi})=0,
$$

a null current in $\mathbb{B}_{\Phi}$. A current has a direction and a flux and no state; a fluid has a state, a stress and a quantum potential, and none of those exists here. $\gamma$ and $\lvert\vec v\rvert$ do not belong among the corner's quantities: both are family one's, limits and not values. This is neither a failure of the reading nor a defect of the algebra: $\rho_{\mathrm{num}}$, $\digamma_{\mathrm{qnt}}$ and $\sigma_{\mathrm{qnt},ij}$ are functions of $\varrho$ and $m$, and at the corner $\varrho=0$ and $m=0$, so a quantity whose definition divides by either has no value there.

### 5. The label chart's residue: it fails like a projection, not like a vanishing

At $\nu_m=0$ on the cone the first-order symbol is null, and left multiplication by an N-null element fails not by vanishing but by halving:

$$
N(\tilde\Upsilon_{\Phi})=0,\quad\tilde\Upsilon_{\Phi}=ik e_t+k\vec u\neq0,\quad\operatorname{rank}L_{\tilde\Upsilon_{\Phi}}=4\ \text{of}\ 8,
$$

and the kernel is $\tilde Q_{\mathrm{id}}\mathbb{B}$ (four real parameters, two complex), while the mirror product is untouched: $\tilde\Upsilon_{\Phi}\tilde\Pi_{\mathrm{id},--}=\tilde\Upsilon_{\Phi}$. The wrong chirality is passed through unchanged, a stronger statement than "not in the kernel" — the algebraic form of helicity-momentum locking. At $k=1$ and $k=2.7$ the singular values of $L$ are $\{2,2,2,2,0,0,0,0\}$ and $\{5.4,5.4,5.4,5.4,0,0,0,0\}$, and the mirror product equals the symbol to $0$ exactly.

A rank drop of four is not a catastrophe, and the residue is a number: the least-squares inverse exists, has rank four, and

$$
\bigl\lVert L_{+}\bigr\rVert=\frac{1}{2\lvert k\rvert},
$$

unique modulo the kernel and bounded by $\lVert W\rVert/(2\lvert k\rvert)$. The nonzero singular values are $2\lvert k\rvert$ and not $\lvert k\rvert$ — the factor of two is the algebra's, not a normalisation:

| $k$ | nonzero singular values | $\lVert L_{+}\rVert$ | $1/(2k)$ |
|---|---|---|---|
| $0.5$ | $1,1,1,1$ | $1.000000$ | $1.000000$ |
| $1$ | $2,2,2,2$ | $0.500000$ | $0.500000$ |
| $2.7$ | $5.4,5.4,5.4,5.4$ | $0.185185$ | $0.185185$ |
| $10$ | $20,20,20,20$ | $0.050000$ | $0.050000$ |

The measure of the failure is the measure of the survival: the four dimensions the symbol loses are the four the inverse leaves undetermined, and the undetermined part is the wave. The scalar propagator's $1/\mathcal N$ diverges as the pole is approached, while this inverse is bounded at every $k\neq0$ and diverges only as $k\to0$ — two failures, two behaviours, the difference again the rank, now a condition number.

The rank is the rung's: at first order the symbol is an algebra element losing four of eight; at the scalar rung the symbol is one number $\mathcal N$, whose failure at the corner is total ($8$ to $0$). Both are "no inverse" and not equally severe — a vanishing scalar symbol leaves no inverse and no kernel worth the name, a null symbol leaves a four-dimensional kernel which is exactly the set of solutions. The first-order rung loses half, and the half it keeps is the half the value chart refuses.

### 6. The value chart at the corner: a wave off the chart everywhere

$$
\tilde\Xi(X)=\alpha\,\tilde Q_{\mathrm{id}}e^{i\theta},\qquad \tilde\Upsilon_{\Phi}\tilde Q_{\mathrm{id}}=0,\qquad N(\tilde\Upsilon_{\Phi})=0,\qquad \theta=-2\pi\nu_t't'+2\pi\vec\nu_{\Phi}\cdot\vec X,
$$

solves the massless first-order equation exactly because the symbol annihilates the amplitude; and $N$ multiplicative with $N(\tilde Q_{\mathrm{id}})=0$ gives $N(\tilde\Xi(X))=0$ at every $X$ — the whole world line is off the chart's domain, not a set of events and not a hypersurface. The label chart fails at one point of label space and the value chart fails everywhere in spacetime.

| quantity | the null wave |
|---|---|
| $N(\tilde\Xi(X))$ | $0$ at every event, forced by the kernel |
| $\langle\tilde\Xi\rangle_{*}$ | $\tfrac12\lvert\alpha\rvert^{2}$, constant |
| $\rho_{\mathrm{num}}$ | $0$ |
| $j_{0}$ | $\tfrac12\lvert\alpha\rvert^{2}$ |
| $\gamma$ | no value |
| $\lvert\vec v\rvert$ | no value |

A current with no density: the time component is finite while the proper density vanishes, so $\gamma\rho_{\mathrm{num}}$ is finite with $\gamma$ without a value and $\rho_{\mathrm{num}}$ zero — the wave carries a current and has no rest frame, the same statement twice. The pair is continuous at the corner, exactly as the two-scales article proved. And a density is quadratic in the field, so the labels it can carry are differences of the amplitude's labels: the corner has one label, hence no pair and no difference, and $\rho_{\mathrm{num}}=0$ is the absence of the second label rather than a cancellation — the wave has no interference structure, which is why every quantity is constant along it. The amplitude is a fixed projector, so the only thing changing along the world line is the phase, and neither $N$ nor $\langle\cdot\rangle_{*}$ sees it: the algebraic content of a mode with no rest frame.

### 7. One factorisation, two failures; two waves, not one

$$
N\bigl(\tilde Q_{\mathrm{id}}\tilde B\bigr)=N(\tilde Q_{\mathrm{id}})N(\tilde B)=0\quad\text{for every }\tilde B,
$$

so the kernel of the null symbol is contained in the value cone — the set the label chart keeps is a subset of the set the value chart refuses, and the same idempotent names both. Checked on a hundred random right multiples: the largest $\lvert N(\tilde Q_{\mathrm{id}}\tilde B)\rvert$ is $4.4\times10^{-16}$, the arithmetic's zero. The kernel is four real dimensional, the value cone six (two real equations on eight coordinates), so the kernel is a four-dimensional slice of the cone and not the cone; the corner is one label crossed with a four-dimensional family of amplitudes.

"The one-sided wave" needs repair on both halves. A given null label's solutions are a family, not a single wave: the kernel has four real parameters, the amplitudes being $\alpha\tilde Q_{\mathrm{id}}\tilde B$ for arbitrary $\tilde B$, with only the scale and phase of $\alpha$ visible here — "one wave" is shorthand for "one label". And the chiralities are two waves at two labels: $\tilde\Upsilon_{\Phi}=k(ie_t+\vec u)$ annihilates $\tfrac12(e_t+i\vec u)$ but passes $\tfrac12(e_t-i\vec u)$ through unchanged, and the mirror label the mirror set — because $2ik\tilde\Pi_{\mathrm{id},--}=k(ie_t+\vec u)=\tilde\Upsilon_{\Phi}$. So the label selects the value and the value does not select the label: one label, one value, one wave, which is helicity-momentum locking as a rank count, and the two are opposite momenta rather than two labels on one direction. "One-sided" also collides with the corpus's meaning (the Dirac chiral pair), so this article says null wave — the wave whose label is null, whose amplitude is null, and whose value is null at every event.

### 8. What survives in both charts, and the limits of the claim

The value chart leaves $(\rho_{\mathrm{num}},\langle\tilde\Xi\rangle_{*})$, the label chart the four-dimensional kernel plus a least-squares inverse on its complement; neither residue needs the other, and together they describe the corner completely. The Lagrangian evaluates to zero on the wave for the same reason it does on every solution — the zero is stationarity, not pathology; what fails is the reading of the field and the inversion of the symbol, not the writing of either. The identity is algebraic and its subject a conditional: no statement is made about any particular field of Nature; a reader quoting "rank four" without the rung will be wrong half the time; the value cone is two real equations and the label cone one, so "the same cone" is shorthand for "one level set of one function".

## What the Article Does Not Claim

- It does not claim a massless field of Nature is a null wave: the conditional is examined, not the physics.
- It does not claim the massless fluid exists at zero density: the cone is not an inhabited state of the fluid.
- It does not commit to a chiral convention for the massive first-order symbol: only invertibility off the pole set is used.
- It does not claim "rank four" without its rung: the scalar rung loses all eight dimensions, the first-order rung four.
- It does not claim the two cones are the same kind of object: only their level sets coincide at $\nu_m=0$.

**The reading.** The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. At zero mass the reading stops: a null current, not a fluid. See [The Relativistic Quantum Space as a Fluid](../articles_physics/the-relativistic-quantum-space-as-a-fluid.html), §*The Probability Fluid and the Pilot Wave*.

## Five-Sentence Summary

1. The fluid chart fails on the value cone (codimension two) and the Fourier chart on the pole set (codimension one), and the mass is exactly the spacing between the label cone and the pole set, so at $\nu_m=0$ the two failures coincide.
2. "Massless" names two families: a momentum whose frame degrades while its speed approaches the unit, and a field whose density is fixed while its quantum layer diverges as $1/m$ — with the Bohm force, a mass-free exception.
3. At $m=0$ the fluid stops: no word, no logarithm, no inverse, no density, and what remains is a null current carrying a direction, an intensity and an energy sign.
4. The label chart fails like a projection — rank four of eight, kernel $\tilde Q_{\mathrm{id}}\mathbb{B}$, least-squares bound $1/(2\lvert k\rvert)$ — while the value chart fails at every event of the wave.
5. The containment $N(\tilde Q_{\mathrm{id}}\tilde B)=0$ makes the two failures one factorisation, checked to $4.4\times10^{-16}$, and the corner holds a family of waves at one label per value, not one wave.

## One-Sentence Version

At zero mass the label cone and the pole set become one level set, so the field's polar word and the symbol's inverse fail together — the symbol by losing exactly the half that the value chart refuses, which is a null current with no density and no rest frame, not a fluid.

## What This Simplification Omits

- The introduction's and conventions sections in full, the appendix's rank, idempotent, containment and scalar-symbol proofs with their residual tables, the fluid-words summary, and the summary, notation and further reading.

Kept: both charts with the failure table; the level-set and symbol distinction; the four-row label check; the two-family table; both mass tables with all values; the quantum-potential law with the force cancellation and the velocity-defect values; the list of what stops at $m=0$; the null-current display; the rank and least-squares results with the four-frequency table; the value-chart table; the containment with $4.4\times10^{-16}$; the two-waves analysis with the chirality table; and the limits on the claim.

## Situation in Case of a Chosen Axis

**This section is conditional.** One axis is chosen for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field for a chosen axis](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
