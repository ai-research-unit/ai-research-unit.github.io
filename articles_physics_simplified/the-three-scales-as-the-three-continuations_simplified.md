# __The Three Scales: $c$, $\frac{h}{2\pi}$ and $k_B$ as the Three Continuations (simplified)__

----> <a href="../articles_physics/the-three-scales-as-the-three-continuations.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The corpus's chain of arrows crosses a change of unit exactly three times and carries exactly three constants for the crossing — $c$ between space and time, $\frac{h}{2\pi}$ between action and phase, $k_B$ between energy and period — and each is an exchange rate between two quantities the algebra itself does not distinguish, marking one of the three continuations (causal, quantum, thermal) that turn a Lagrangian's solutions into a physical world.

That these are the constants of relativity, quantum mechanics and thermodynamics is not a claim. What the corpus adds is the count: why three and not four, what each converts, which arrow each belongs to, and the observation that the corpus's own symbols already exhibit the exchange rates without ever saying so. A reader who has followed the chain will have seen each constant used and none accounted for; this article is the accounting.

## The Load-Bearing Ideas

### 1. The algebra has no unit, so a constant is an exchange rate

Every element of $\mathbb{B}$ (the biquaternion algebra) is a number: the basis $e_{\imath}$ is fixed by $e_0^{2}=-1$ and the metric $\mathrm{U}(1,3)$, the imaginary unit $i$ is the algebra's own, and no display in the algebra carries a dimension. Every dimension in the corpus belongs to the physical reading — to the labelling of a coefficient as a length, an energy or a period.

So if the reading labels one quantity in metres and another in seconds while the algebra relates the two coefficients as one number, the reading must supply the rate. That rate is the constant, and setting it to one is the statement that the two labels are the same unit. Nothing physical changes: a chart of units is a chart, and the rule that a display carries its whole dimension or none keeps the choice visible.

The test of whether a constant is of this kind: ask whether the algebra's statements remain true when it is varied. For all three the answer is yes — the biquaternion equations hold for any $c$, the phase–action relation for any $\frac{h}{2\pi}$, the Gibbs exponent for any $k_B$. A constant that failed the test would be a parameter of the dynamics, and the corpus's mass, coupling and $\nu_m$ (the mass wave number) are of that kind instead.

### 2. $c$: space and time

The reading labels one coordinate a length and one a time, and the algebra's temporal coordinate is a length:

$$
r'_t:=c\,t ,\qquad \partial_{t'}=c\,\partial_{r'_t} .
$$

The element's components then carry $c$ explicitly: the anti-Hermitian sector's electric part enters as $i\vec E/c$ and its magnetic part as $ic\vec B$, and the invariant $\tilde F\tilde F^{*}$ splits into $\vec B^{2}-\vec E^{2}/c^{2}$ and $\vec E\cdot\vec B/c$. Those $c$'s are not decoration — they are what makes the two three-vectors commensurable inside one bivector. $c$ is the rate between the temporal and spatial coefficients of one bivector, which the algebra refuses to distinguish and the reading distinguishes as seconds and metres; the light cone is the algebra's metric read through that rate, which is why the signature is given and the speed of light is a labelling.

Its limit is the corpus's cleanest continuation. $c\to\infty$ at fixed time sends $r'_t\to\infty$, and the displays lose their magnetic–electric asymmetry: the Galilean structure is the $c\to\infty$ limit of the bivector. The relativistic theory is a one-parameter family whose endpoint is the Galilean one. Not claimed: that $c$ is derived — $\mathrm{U}(1,3)$ fixes the signature and not the exchange rate.

### 3. $\frac{h}{2\pi}$: action and phase

The polar word's exponent is a phase, and the phase is the action divided by the quantum:

$$
\tilde\Xi=n_{\mathrm{num}}\,e^{\frac{2\pi iS}{h}},
\qquad
\theta_{\mathrm{act}}=\frac{2\pi S}{h}
$$

with $n_{\mathrm{num}}$ the number density, $S$ the action and $\theta_{\mathrm{act}}$ the action angle. The constant appears as $\frac{h}{2\pi}$ and not as $h$ because the exponent must be an angle and one turn is $2\pi$; the corpus writes the quotient and leaves the $2\pi$ on the page wherever a turn is meant. The chemical potential article is where the two writings meet: $\mu_{\mathrm{chm}}=-\partial_{t'}S=\frac{h}{2\pi}\omega_\mu$ ($\mu_{\mathrm{chm}}$ the chemical potential, $\omega_\mu$ its frequency).

Its other entrance is the same rate: the canonical bracket's $i\frac{h}{2\pi}$ and the commutator's $i$ say that the algebra's non-commutativity, read as a physical commutator, has the units of action. So $\frac{h}{2\pi}$ is the rate between the algebra's angle and the reading's action, exactly as $c$ is the rate between the algebra's temporal coefficient and the reading's second. Its limit — $\varepsilon_{\mathrm{cls}}\to0$ at fixed action — is the ray limit: the phase oscillates without limit, the polar word's interference terms average away, and the fluid's guidance relation becomes the classical one; the reverse-Madelung map is its exact statement.

The trap: writing $\frac{h}{2\pi}=1$ is a chart choice and hides that phase and action are different labels; a display that sets it to one and then claims a dimension has forgotten its chart, which is why the exponent is written $\frac{2\pi S}{h}$ and not $S$.

### 4. $k_B$: energy and period, and the asymmetry

Temperature is a scale of energy per degree and enters the corpus in its inverse, as a period:

$$
\beta=\frac{h}{2\pi k_BT},\qquad \text{a time};
\qquad
\beta\omega_\mu=\frac{\mu_{\mathrm{chm}}}{k_BT},\ \text{a number}.
$$

The corpus's $\beta$ is a period, not a reciprocal temperature, which is why it can be the circumference of the imaginary-time circle and why the fugacity is a number of turns. $k_B$ converts the period back to a temperature, and $\frac{h}{2\pi}$ enters with it because a period and an energy are related through the action quantum: $k_B$ is the one of the three whose combination already contains another, since a thermal period is a statement about both the quantum and the degree.

There is no independent $k_B\to0$ or $k_B\to\infty$ limit: at fixed $T$ the constant is a unit conversion, and the limit that matters is $T\to0$, which is $\beta\to\infty$. A temperature is not a regime in the way a velocity or an action is; it is a rate on the same footing as a frequency. So two of the three constants mark a regime and one marks a unit — a reader expecting a third continuation in the sense of the first two will look and not find it. This does not weaken the thermal structure: the Euclidean rotation $r'_t\mapsto-i\tau$ is the step, and it is a continuation of the *coordinate*, not of the constant. The three continuations are the light cone, the phase and the thermal circle; the third arrow's continuation parameter is $\beta$, and $k_B$ is what names it.

### 5. One length carries all three

$$
L_\beta:=c\,\beta=\frac{hc}{2\pi k_BT} .
$$

The first writing is geometric — the thermal circle has circumference $\beta$ in the time coordinate and $c\beta$ in the spatial ones, so $L_\beta$ is the circle's size in the length the spacetime uses; the second is the constant-counting one, with $h$, $c$ and $k_B$ each appearing once and nothing else. It is the relativistic thermal wavelength: below $L_\beta$ the thermal ensemble's typical mode is relativistic and above it is not, so the combination is the boundary of the regime where all three structures are simultaneously relevant.

| Object | The constants it carries | What is missing, and why |
|---|---|---|
| $L_\beta=c\beta=\frac{hc}{2\pi k_BT}$ | $c$, $\frac{h}{2\pi}$, $k_B$ | nothing; the meeting point |
| $\lambda_T=\frac{h}{\sqrt{2\pi mk_BT}}$ | $\frac{h}{2\pi}$, $k_B$, the mass $m$ | $c$, because it is the non-relativistic limit |
| $\frac{\mu_{\mathrm{chm}}}{k_BT}=\beta\omega_\mu$ | $\frac{h}{2\pi}$, $k_B$ | $c$, because it is a ratio of rates |
| $mc^{2}$ | $c$, the mass | $\frac{h}{2\pi}$ and $k_B$, because it is a rest energy |
| $\frac{2\pi S}{h}$ | $\frac{h}{2\pi}$ | $c$ and $k_B$, because it is a phase |
| $\frac{2\pi mc}{h}=2\pi\nu_m$ | $c$, $\frac{h}{2\pi}$, the mass | $k_B$, because it is a zero-temperature rate |

Each row says which structure the object is blind to; the fluid articles sit in the third row, the quantisation articles in the fifth, the mass articles in the sixth.

### 6. Why exactly three

One constant per arrow that crosses a unit: from the algebra's element to spacetime ($c$), from the field's configuration to its amplitude and phase ($\frac{h}{2\pi}$), from the configuration's rate to a thermal weight ($k_B$). The other arrows do not cross a unit — the variation, the Legendre transform, the Noether construction and the Hamiltonian transcription are unit-preserving operations on displays that already carry their dimensions.

What a fourth would be, and why it is absent: Newton's $G$ is the exchange rate between a mass and a length, the one the corpus does not carry, because gravity is not one of the arrows — the metric is given and not generated, and its curvature is a curvature of a connection and not of spacetime. The absence of $G$ from the three is the same statement as the absence of a gravitational rung from the chain.

## What the Article Does Not Claim

- It does not give the values. $c$, $\frac{h}{2\pi}$ and $k_B$ are not derived from the algebra; they are the reading's rates, and a rate is supplied and not computed.
- It does not claim the constants are unreal or that setting them to one is wrong — that is the correct chart for many computations; the claim is only that the choice must be visible.
- It does not address varying constants: a constant that varied would be a field, a dynamical parameter of the reading, and the corpus has no such object.
- It does not rank the three. The order $c$, $\frac{h}{2\pi}$, $k_B$ is the order of the arrows, and the third's lack of a limit is a fact about temperature, not a demotion.

## Five-Sentence Summary

1. The algebra carries no unit, so every dimension belongs to the reading and a constant is the exchange rate between two labels the algebra does not distinguish, setting it to one being a chart choice.
2. The test of such a constant is that the algebra's statements survive its variation, which holds for all three but not for the mass, a coupling or $\nu_m$.
3. $c$ converts the temporal and spatial coefficients of one bivector — entering as $i\vec E/c$, $ic\vec B$ and the split of $\tilde F\tilde F^{*}$ — and its $c\to\infty$ limit is the Galilean structure.
4. $\frac{h}{2\pi}$ converts action to phase in $e^{2\pi iS/h}$, with $\varepsilon_{\mathrm{cls}}\to0$ the ray limit, while $k_B$ converts the period $\beta=\frac{h}{2\pi k_BT}$ back to a temperature and so marks a unit rather than a regime.
5. The single combination $L_\beta=c\beta=\frac{hc}{2\pi k_BT}$ carries all three and is the relativistic thermal wavelength, and the count is three because exactly three arrows cross a unit, with $G$ absent along with any gravitational arrow.

## One-Sentence Version

Three arrows cross a unit, so three constants — $c$, $\frac{h}{2\pi}$, $k_B$ — are the exchange rates of the causal, quantum and thermal continuations, and their meeting point is the length $L_\beta=\frac{hc}{2\pi k_BT}$.

## What This Simplification Omits

- The Summary of Notation, the Further Reading, and the article's own closing summary; the detailed discussion of which corpus articles sit in which row of the table.

Kept: the no-unit premise and the exchange-rate reading; the variation test with its passing and failing examples; the $c$ entrance formulas with the invariant split and the Galilean limit; the $\frac{h}{2\pi}$ entrance with $\theta_{\mathrm{act}}$ and $\mu_{\mathrm{chm}}$, the ray limit and the chart trap; the $\beta$ period, $\beta\omega_\mu$, the absence of a $k_B$ limit and the regime-versus-unit asymmetry with the Euclidean rotation as the coordinate's continuation; $L_\beta$ in both writings; the full six-row table; the one-constant-per-arrow count and the $G$ argument; and all four "does not claim" statements.
