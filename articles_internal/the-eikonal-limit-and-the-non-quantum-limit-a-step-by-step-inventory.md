# __The Non-Quantum Limit in Biquaternionic Form, Order by Order in the Small Parameter__

## Introduction

**The subject.** One identity, written with the letters of the biquaternion algebra, and its expansion in a small parameter. The limit is $\varepsilon_{\mathrm{ad}}\to0$ with $\varepsilon_{\mathrm{ad}}=\frac{h}{2\pi pL}$, and the article reads the limit three times: at order zero, at order one, and at order two.

**The identity.** With $\theta_{\mathrm{pha}}=\frac{2\pi S}{h}=\frac{2\pi\nu_{m}S}{m\,c}$ the phase in radians, $S$ the action, $A_{\mathrm{mhv}}$ the real positive amplitude, $\nu_{m}=\frac{m\,c}{h}$ and $c$ the speed of light,

$$
-\left[\frac{\left(\partial\theta_{\mathrm{pha}}/\partial t\right)^{2}}{c^{2}}-\left\lvert\nabla\theta_{\mathrm{pha}}\right\rvert^{2}-4\pi^{2}\nu_{m}^{2}\right]
+\left[\frac{1}{c^{2}A_{\mathrm{mhv}}}\frac{\partial^{2}A_{\mathrm{mhv}}}{\partial t^{2}}-\frac{\Delta A_{\mathrm{mhv}}}{A_{\mathrm{mhv}}}\right]
+\frac{i}{A_{\mathrm{mhv}}^{2}}\left[\frac{1}{c^{2}}\frac{\partial}{\partial t}\left(A_{\mathrm{mhv}}^{2}\frac{\partial\theta_{\mathrm{pha}}}{\partial t}\right)-\nabla\cdot\left(A_{\mathrm{mhv}}^{2}\nabla\theta_{\mathrm{pha}}\right)\right]=0 .
$$

This is the **parent identity**. It is not an approximation: it holds for every solution of the Dirac square of the chiral pair, at every value of every parameter, and every display in the article is read from it.

**The parameter.** $\varepsilon_{\mathrm{ad}}=\dfrac{1}{2\pi\nu_{\Phi}L}=\dfrac{h}{2\pi \lvert\vec p\rvert\,L}$, where $\nu_{\Phi}$ is the phase wave number of the state and $L$ is the length over which the amplitude varies. The non-quantum limit is

$$
\varepsilon_{\mathrm{ad}}\ll1\qquad\text{that is}\qquad L\gg\frac{\lambda_{\Phi}}{2\pi} ,
$$

the amplitude varying slowly while the phase advances many radians. The limit is $\varepsilon_{\mathrm{ad}}\to0$. **The regime $\varepsilon_{\mathrm{ad}}\gg1$ is the opposite one**: the amplitude varies faster than the phase, the quantum potential is not small, and no ray picture exists. §1.4 puts the boundary at a definite length and checks both sides numerically.

**What the expansion delivers.** Three orders, and their names are the names of the corpus's limit:

| order | slot | equation | name |
|---|---|---|---|
| $\varepsilon_{\mathrm{ad}}^{0}$ | real | $\left(\partial\theta_{0}/\partial\tau\right)^{2}-\left\lvert\nabla_{y}\theta_{0}\right\rvert^{2}=\mu^{2}$ | mass shell, Hamilton–Jacobi: the phase dominates |
| $\varepsilon_{\mathrm{ad}}^{1}$ | real | $\mathcal{V}\!\cdot\!\partial\theta_{1}=0$ | the sub-leading phase is frozen along the rays |
| $\varepsilon_{\mathrm{ad}}^{1}$ | imaginary | $\frac{\partial}{\partial\tau}\left(\chi_{0}^{2}\frac{\partial\theta_{0}}{\partial\tau}\right)-\nabla_{y}\cdot\left(\chi_{0}^{2}\nabla_{y}\theta_{0}\right)=0$ | transport: the density $\chi_{0}^{2}$ follows the rays |
| $\varepsilon_{\mathrm{ad}}^{2}$ | real | $\mathcal{V}\!\cdot\!\partial\theta_{2}=\tfrac{1}{2}\left(\frac{1}{\chi_{0}}\frac{\partial^{2}\chi_{0}}{\partial\tau^{2}}-\frac{\Delta_{y}\chi_{0}}{\chi_{0}}\right)$ | the quantum potential, as a source |

**The two equations of the limit are one order apart.** The mass shell is the real slot at order $\varepsilon_{\mathrm{ad}}^{0}$ and the transport equation is the imaginary slot at order $\varepsilon_{\mathrm{ad}}^{1}$, because the imaginary group of the identity carries one explicit factor of $\varepsilon_{\mathrm{ad}}$. Both are leading order in the sense of the semiclassical method: neither is a correction to the other, and their coupling is one-way. §3.9 explains the bookkeeping and reconciles it with the convention that calls both of them order zero.

**The one step between the identity and the expansion.** The parent identity cannot be ordered as it stands, because its three brackets all have the same dimension and nothing in the display says which one dominates. Three substitutions — scaling the coordinates by $L$, scaling the phase by $\varepsilon_{\mathrm{ad}}$, multiplying by $\frac{\lambda_{\Phi}^{2}}{4\pi^{2}}$ — turn it into a display whose three terms carry the powers $\varepsilon_{\mathrm{ad}}^{0}$, $\varepsilon_{\mathrm{ad}}^{1}$ and $\varepsilon_{\mathrm{ad}}^{2}$ explicitly. That display is the **$\varepsilon_{\mathrm{ad}}$-form**, §3.3. It is still exact, and it is the object every later section reads. Its derivation is four lines and is the whole of §3.1 to §3.3; no expansion is performed there, and none is needed.

**The chain, and why the article is organised this way.** Three links, and nothing else is introduced: the parent identity, exact, §2; the $\varepsilon_{\mathrm{ad}}$-form, the same identity graded, exact, §3.3; the three orders, the $\varepsilon_{\mathrm{ad}}$-form read one power at a time, §3.6 to §3.8. Everything after §3.8 is a consequence of that reading: the two equations of the limit, §7, and the Lorentz force, §8. The rescaling is not optional: without it the labels $\varepsilon_{\mathrm{ad}}^{0}$, $\varepsilon_{\mathrm{ad}}^{1}$, $\varepsilon_{\mathrm{ad}}^{2}$ are names attached to brackets whose ratio is $0/0$ on shell, §3.1.

**Road map.** §1 fixes the letters. §2 derives the parent identity in four steps. §3 builds the expansion and states the three orders. §4 reads order zero on the phase side. §5 reads the transport equation, the imaginary slot at order one. §6 reads order two, which is where the quantum potential and the error live. §7 is the analysis of the two equations as a system: what each projection encodes, why one is truncated and the other is not, and how both reduce to the non-relativistic pair. §8 puts the connection field in and derives the Lorentz force from the order-zero phase equation. §9 lists what the identity cannot contain. §10 is the numbers, §11 the checks, §12 the summary.

**Conventions.** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with basis $e_{t}=1,\vec e_{x},\vec e_{y},\vec e_{z}$ and $\vec e_k^{2}=-e_{t}$, sectors $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$, charge $ϙ$, and the labels fixed by *Index and Notation Conventions*: $\mathrm{sp}$ on the spinor, $\mathrm{mhv}$ on the amplitude, $\mathrm{gco}$ on the locally covariant operator. The conjugate gradient is written $\tilde\nabla^{\natural}$ and is an operator, $\sum_{{\imath}}\varepsilon_{{\imath}}e_{{\imath}}\partial/\partial R_{{\imath}}$, not the conjugate of an element.

**Where $\frac{h}{2\pi}$ appears.** In two places, both stated once.

It fixes the unit of the wave numbers, and there it is absorbed: $\nu_{m}=\frac{m\,c}{h}$, $\nu_{t}^{\prime}=\frac{E}{h\,c}$, $\vec\nu_{\Phi}=\frac{\vec p}{h}$, §1.2. Every $k$ in the article comes from one of these three lines and absorbs the mass, the energy or the momentum printed beside it.

It sets the scale of the representative shift, $\frac{2\pi ϙA_{{\imath}}}{h}$, and there the same fact is written twice because it is used twice. A potential is not a mass, a momentum or an energy, so no wave number absorbs it directly; the shift is a charge times a potential over an action, and it is a wave number only after the division. The identity $\frac{2\pi 1}{h}=\frac{2\pi\nu_{m}}{m\,c}$ of §1.6 is what turns the division into a rate: $\frac{2\pi\nu_{m}}{m\,c}$ is how many radians per metre one unit of action per speed buys. The rule of §1.2 governs which of the two spellings is written where, and no third spelling appears.

## 1. The Letters

### 1.1 The Field and Its Polar Decomposition

The Dirac field of the corpus is $\tilde{Ξ}_{\mathrm{sp}}$, an element of $\mathbb{B}$; $\mathrm{sp}$ names the spinor role. It is not a column and not an array. The operator that acts on it is central, and that is why the derivation below can be done on commuting scalars and lifted at the end.

Write

$$
\tilde{Ξ}_{\mathrm{sp}}=A_{\mathrm{mhv}}\,e^{i\theta_{\mathrm{pha}}}\,\xi .
$$

| letter | what it is | dimension | why the restriction |
|---|---|---|---|
| $A_{\mathrm{mhv}}$ | the amplitude, real, positive, central | that of $\tilde{Ξ}_{\mathrm{sp}}$ | a complex amplitude would move phase into the magnitude and make the split ambiguous |
| $\theta_{\mathrm{pha}}$ | the phase, real, central | none: an angle in radians | a complex phase would move magnitude into the phase |
| $e^{i\theta_{\mathrm{pha}}}$ | the exponential, with $i$ the central imaginary unit | none | it is central, so the product rule of §2.2 holds |
| $\xi$ | the spinor, an element taken locally constant | that of $\tilde{Ξ}_{\mathrm{sp}}$ | its variation is an order-$\varepsilon_{\mathrm{ad}}$ effect, §9.1; taking it locally constant is what decouples the spin at order zero |

**The phase letter, and the two letters it is not.** The phase is $\theta_{\mathrm{pha}}$, the corpus's letter for a phase with the corpus's label for it, and it is the same object as the action: $\theta_{\mathrm{pha}}=\frac{2\pi S}{h}=\frac{2\pi\nu_{m}S}{m\,c}$, which is the exponent of the companion's $\tilde{Ξ}_{\mathrm{sp}}=A_{\mathrm{mhv}}\exp\!\left(\frac{2\pi i\nu_{m}S}{m\,c}\right)\xi$. The two spellings are one, and the article uses the dimensionless one for a stated reason: an equation written in $S$ must carry $\frac{h}{2\pi}$, since $\frac{h}{2\pi}$ is the only action in the model, whereas an equation written in $\theta_{\mathrm{pha}}$ need not. Written that way every bracket is an inverse length squared and the identity has no coefficient at all, which is what §2.5 delivers.

$\Phi$ is not available for the phase and is not used for it. In this corpus $\Phi$ is the sector letter of the material sector $\mathbb{B}_{\Phi}$, and it stands on the momentum $\tilde P_{\Phi}$, the wave number $\tilde\Upsilon_{\Phi}$, the potential $\tilde A_{\Phi}$ and the component $\nu_{\Phi}$. A phase written $\Phi$ would collide with all four, so the phase carries the label $\mathrm{pha}$ and the sector letter stays where it belongs.

### 1.2 The Wave Numbers

Three wave numbers carry the state, all inverse lengths:

$$
\nu_{m}=\frac{m\,c}{h},\qquad \nu_{t}^{\prime}=\frac{E}{h\,c},\qquad \vec\nu_{\Phi}=\frac{\vec p}{h},\qquad \nu_{\Phi}=\left\lvert\vec\nu_{\Phi}\right\rvert .
$$

**The rule for when a wave number is allowed.** A $\nu$ is introduced only where it absorbs a mass, a momentum or an energy. Each of the three above does exactly that: $\nu_{m}$ absorbs $mc$, $\nu_{t}^{\prime}$ absorbs $E/c$, and $\vec\nu_{\Phi}$ absorbs $\vec p$. Written the other way round, $m=\frac{h\nu_{m}}{c}$, $E=h\,c\,\nu_{t}^{\prime}$ and $\vec p=h\vec\nu_{\Phi}$; each mechanical letter is recovered from a wave number and nothing is lost.

The rule has a sharp consequence, and it is what keeps the article from filling with $\nu$'s that mean nothing: **a $\nu$ that absorbs none of the three is a respelling of $\frac{1}{h}$ and is not written.** The bare combination $\nu_{m}/(m\,c)$ equals $\frac{1}{h}$, and on its own it absorbs nothing, so the article never writes it alone. It occurs once, in §1.6, and there only because it stands beside the $m\,c$ that its $\nu_{m}$ absorbs; the pair is allowed, the bare ratio is not.

The test is mechanical and can be applied to any display: strike the $\nu$ and ask whether a mass, a momentum or an energy fell out with it. If one did, the $\nu$ was doing work. If nothing did, the $\nu$ was $\frac{1}{h}$ in disguise and the display is rewritten with $\frac{1}{h}$.

They close into a right triangle,

$$
\nu_{t}^{\prime\,2}=\nu_{\Phi}^{2}+\nu_{m}^{2},
$$

which is the mass shell read on the coefficients. §4.1 shows that this triangle is what order zero produces.

One number is derived from the three and is used constantly:

$$
\mu:=\frac{\nu_{m}}{\nu_{\Phi}}=\frac{1}{\gamma\beta},\qquad \beta=\frac{\left\lvert\vec v\right\rvert}{c},\qquad \gamma=\frac{1}{\sqrt{1-\beta^{2}}} .
$$

$\mu$ is the shape of the state. It is not small at any ordinary speed: at $\beta=0.01$ it is $99.995$. It is therefore not a parameter of any limit, and §10.3 shows what goes wrong when it is mistaken for one.

### 1.3 The Lengths and the Parameter

Two lengths come from the wave numbers,

$$
\lambda_{\Phi}:=\frac{1}{\nu_{\Phi}}=\frac{h}{p},\qquad \lambda_{m}:=\frac{1}{\nu_{m}}=\frac{h}{m\,c},
$$

the two wavelengths, with $\lambda_{\Phi}=\mu\lambda_{m}$. A wavelength is one full turn of the phase, and the limit needs the length of one radian, which is the wavelength over $2\pi$: $\frac{\lambda_{\Phi}}{2\pi}=1/(2\pi\nu_{\Phi})$ for the phase, $242.619\ \mathrm{pm}$ divided by $2\pi$ at this speed. For the mass that length is $\frac{\lambda_{m}}{2\pi}=1/(2\pi\nu_{m})=386.159\ \mathrm{fm}$ for the electron: the range of the pair, and the length below which a one-particle description fails. **The $2\pi$ is the angle and nothing else.** No shorter length is defined and no barred letter is used: a wavelength is $1/\nu$, one radian of it is $\lambda/(2\pi)$, and the two are kept apart by writing the quotient.

The third length is not in the algebra. $L$ is the length over which the amplitude varies by order itself, $\left\lvert\nabla\ln A_{\mathrm{mhv}}\right\rvert\sim1/L$. It is a property of the state. Nothing in the model supplies it, and the limit needs it.

The parameter of the limit is the ratio of the first to the third:

$$
\boxed{\;\varepsilon_{\mathrm{ad}}:=\frac{\lambda_{\Phi}}{2\pi L}=\frac{1}{2\pi\nu_{\Phi}L}=\frac{h}{2\pi \lvert\vec p\rvert\,L}\;}
$$

The non-quantum limit is $\varepsilon_{\mathrm{ad}}\to0$, that is $L\gg\frac{\lambda_{\Phi}}{2\pi}$: the amplitude varies slowly while the phase advances many radians, the phase dominates, and the quantum potential is suppressed. **If instead $\varepsilon_{\mathrm{ad}}\gg1$, the amplitude varies faster than the phase and the ray picture fails.** That regime is not a limit of the article; it is its domain of invalidity.

If the amplitude also varies in time, on a coordinate scale $L_{t}$ read as $r'_{t}=ct$, then two gradients compete and the parameter is the larger of two ratios,

$$
\varepsilon_{\mathrm{ad}}=\max\left(\frac{1}{2\pi\nu_{\Phi}L_{r}},\,\frac{1}{2\pi\nu_{t}^{\prime}L_{t}}\right),
$$

with $L_{r}$ the spatial scale. The published articles write the spatial one, which is right for a stationary state and wrong for a spreading packet.

### 1.4 The Two Sides of the Boundary, Numerically

The boundary $\varepsilon_{\mathrm{ad}}=1$ is at $L=\frac{\lambda_{\Phi}}{2\pi}$. For an electron at $\beta=0.01$, $\nu_{\Phi}=4.1215\times10^{9}\ \mathrm{m^{-1}}$, so $\frac{\lambda_{\Phi}}{2\pi}=38.614\ \mathrm{pm}$:

| $L$ | $\varepsilon_{\mathrm{ad}}=\frac{\lambda_{\Phi}}{2\pi}/L$ | regime |
|---|---|---|
| $1\ \mathrm{pm}$ | $38.6$ | $\varepsilon_{\mathrm{ad}}\gg1$: amplitude varies faster than the phase, no ray picture |
| $38.6\ \mathrm{pm}$ | $1$ | the boundary |
| $1\ \mathrm{nm}$ | $3.86\times10^{-2}$ | $\varepsilon_{\mathrm{ad}}\ll1$: the limit holds, with the dropped term at $1.5\times10^{-3}$ of the scale |
| $1\ \mathrm{\mu m}$ | $3.86\times10^{-5}$ | $\varepsilon_{\mathrm{ad}}\ll1$: the limit holds comfortably |

The distinction matters in practice. An atomic wave function varies on $L\sim a_{0}=52.9\ \mathrm{pm}$ at this speed, which is $\varepsilon_{\mathrm{ad}}\simeq0.73$: borderline, and that is the correct verdict. The same wave function at $\beta=0.5$ has $\frac{\lambda_{\Phi}}{2\pi}=0.669\ \mathrm{pm}$ and $\varepsilon_{\mathrm{ad}}=1.26\times10^{-2}$: the limit holds. **The limit is not a statement about size, it is a statement about the ratio of two lengths, and both move with the state.**

### 1.5 The d'Alembertian and Its Sign

The operator $\Box=\tilde\nabla^{\natural}\tilde\nabla$ is central and scalar, so it acts on either sector and the sector never has to be named:

$$
\Box=-\frac{1}{c^{2}}\frac{\partial^{2}}{\partial t^{2}}+\Delta,\qquad \Delta=\sum_{k\in\{x,y,z\}}\frac{\partial^{2}}{\partial r_k^{2}} .
$$

The sign is not a convention. The corpus's temporal coordinate is $R_{t}=ict$, so a second derivative in $R_{t}$ is $-\frac{1}{c^{2}}$ times a second derivative in $t$, and the temporal term enters with the opposite sign to the three spatial ones. With the opposite choice the mass would enter with the wrong sign and the model would be tachyonic.

One consequence is used repeatedly. For real $f$ and $\theta_{\mathrm{pha}}$,

$$
-\frac{\Box f}{f}=\frac{1}{c^{2}}\frac{1}{f}\frac{\partial^{2}f}{\partial t^{2}}-\frac{\Delta f}{f},
$$

which is the second bracket of the identity.

### 1.6 The Covariant Operator

Minimal coupling replaces the gradient by

$$
\tilde\nabla_{\mathrm{gco},{\imath}}=\frac{\partial}{\partial R_{{\imath}}}+\frac{2\pi i\,ϙ}{h}A_{{\imath}}
=\frac{\partial}{\partial R_{{\imath}}}+\frac{2\pi i\,ϙ\,\nu_{m}}{m\,c}A_{{\imath}},
$$

with $A_{t}=i\digamma_{\mathrm{pot}}/c$ the temporal entry and $\vec A$ the three space entries; $ϙ$ is the charge of the field acted on, real, of dimension $\mathrm{Q}$.

**The two spellings are one, and the rule of §1.2 permits both.** They agree because $\frac{2\pi 1}{h}=\frac{2\pi\nu_{m}}{m\,c}$, which is the definition of $\nu_{m}$ read backwards and multiplied by $2\pi$. The second spelling passes the rule of §1.2 as it stands: the $\nu_{m}$ there stands beside the $m\,c$ it absorbs, so the pair $\left(2\pi\nu_{m},m\,c\right)$ carries one mass and no factor is smuggled. What the second spelling buys is the reading. In it the shift is the radian wave number $2\pi\nu_{m}$ times a dimensionless charge, $\frac{2\pi\nu_{m}ϙ}{m\,c}A_{{\imath}}$, and the identity $\frac{2\pi 1}{h}=\frac{2\pi\nu_{m}}{m\,c}$ is exactly the statement that **a potential converts into a phase gradient at the rate $\frac{2\pi\nu_{m}}{m\,c}$**: one volt of potential is worth so many radians per metre. The article writes $\frac{2\pi 1}{h}$ when it is doing units and $\frac{2\pi\nu_{m}}{m\,c}$ when it is doing counting, and it never writes a third form.

The coupling is central, so it commutes with every unit and the conjugation passes through it. The components do not commute:

$$
\left[\tilde\nabla_{\mathrm{gco},{\imath}},\tilde\nabla_{\mathrm{gco},{\jmath}}\right]=\frac{2\pi i\,ϙ}{h}F_{{\imath}{\jmath}},\qquad
\tilde\nabla_{\mathrm{gco}}^{\natural}\tilde\nabla_{\mathrm{gco}}=\sum_{{\imath}}\left(\tilde\nabla_{\mathrm{gco},{\imath}}\right)^{2}+\frac{2\pi i\,ϙ}{h}\tilde F .
$$

The curvature term $\tilde F$ is absent from this article. The identity of §2.5 is the square of the free gradient with the potentials inserted on the phase, so it carries the first-order coupling only. §9.4 says what that costs.

## 2. The Identity

Nine steps. The last one is the display of the introduction. No step is an approximation; the claim to audit is the lemma of §2.4.

### 2.1 The Equation Being Expanded

The dynamics of a field of mass $m$ is the chiral pair

$$
\tilde\nabla\tilde{Ξ}_{\mathrm{sp},R}=2\pi\nu_{m}\tilde{Ξ}_{\mathrm{sp},L},\qquad
\tilde\nabla^{\natural}\tilde{Ξ}_{\mathrm{sp},L}=2\pi\nu_{m}\tilde{Ξ}_{\mathrm{sp},R},\qquad \nu_{m}=\frac{m\,c}{h},
$$

with $R$ and $L$ the two chiral halves. Apply $\tilde\nabla^{\natural}$ to the first line and use the second:

$$
\tilde\nabla^{\natural}\tilde\nabla\tilde{Ξ}_{\mathrm{sp},R}=2\pi\nu_{m}\tilde\nabla^{\natural}\tilde{Ξ}_{\mathrm{sp},L}=4\pi^{2}\nu_{m}^{2}\tilde{Ξ}_{\mathrm{sp},R},
$$

and the same in the other order. Each half therefore obeys

$$
\left(\Box-4\pi^{2}\nu_{m}^{2}\right)\tilde{Ξ}_{\mathrm{sp}}=0 .
$$

Squaring costs something and the cost should be named before it is paid. The pair is first order in the gradient; the square is second order. The square cannot distinguish $\tilde{Ξ}_{R}$ from $\tilde{Ξ}_{L}$ once both obey it, so it loses the relative sign of the two halves, and with it the sign of the energy and the spin. §9.1 and §9.2 itemise the loss. What it buys is that the equation becomes scalar, so the whole expansion can be done on commuting functions. The rest of the article works inside that trade.

### 2.2 The Ansatz

Insert

$$
\tilde{Ξ}_{\mathrm{sp}}=A_{\mathrm{mhv}}\,e^{i\theta_{\mathrm{pha}}}\,\xi ,
$$

with $A_{\mathrm{mhv}}$, $\theta_{\mathrm{pha}}$ real and central and $\xi$ an element taken locally constant. No further condition is put on $\xi$: its four coefficients are free, and §9.1 shows that the identity never constrains them.

The product rule is legitimate because $\tilde\nabla$ acts on the left and both $A_{\mathrm{mhv}}$ and $e^{i\theta_{\mathrm{pha}}}$ commute with the units: $\tilde\nabla\left(f\tilde X\right)=\left(\tilde\nabla f\right)\tilde X+f\tilde\nabla\tilde X$ holds for central $f$. A non-central amplitude or phase would break the rule and the expansion with it, which is why §1.1 restricts them.

**What happens to $\xi$, stated exactly.** The corpus's wave is $\tilde{Ξ}_{\mathrm{sp}}=A_{\mathrm{mhv}}e^{i\theta_{\mathrm{pha}}}\xi$ with $\xi$ slowly varying, and a varying $\xi$ contributes $\partial\xi/\partial R_{{\imath}}$, which is of size $1/L$. That term stands beside $\partial\theta_{\mathrm{pha}}/\partial R_{{\imath}}$, of size $1/\frac{\lambda_{\Phi}}{2\pi}$, so its ratio to it is $\varepsilon_{\mathrm{ad}}$: **the derivative of the spinor is an order-$\varepsilon_{\mathrm{ad}}$ effect.** Dropping it is legitimate at orders zero and one and is not legitimate at order two, and §9.1 says what it is that returns there. Until §9.1 the article takes $\xi$ locally constant, which is the restriction that makes every line below an identity in one element rather than in a distribution.

The ansatz assumes that $A_{\mathrm{mhv}}$ varies slowly, on $L\gg\frac{\lambda_{\Phi}}{2\pi}$; that $\theta_{\mathrm{pha}}$ is single-valued on the region; and nothing else. It does not assume the amplitude is small, only that its logarithm is slow. It does not assume a plane wave: the plane wave is the case $A_{\mathrm{mhv}}$ constant, where $L=\infty$ and $\varepsilon_{\mathrm{ad}}=0$.

### 2.3 The First Derivative

Because $A_{\mathrm{mhv}}$ and $\theta_{\mathrm{pha}}$ are central,

$$
\frac{\partial}{\partial R_{{\imath}}}\left(A_{\mathrm{mhv}}e^{i\theta_{\mathrm{pha}}}\right)
=e^{i\theta_{\mathrm{pha}}}\left(\partial A_{\mathrm{mhv}}/\partial R_{{\imath}}+i\,A_{\mathrm{mhv}}\,\partial\theta_{\mathrm{pha}}/\partial R_{{\imath}}\right)
=A_{\mathrm{mhv}}e^{i\theta_{\mathrm{pha}}}\left(\partial\ln A_{\mathrm{mhv}}/\partial R_{{\imath}}+i\,\partial\theta_{\mathrm{pha}}/\partial R_{{\imath}}\right).
$$

The bracket has a real part and an imaginary part, and the split is not a convention: $A_{\mathrm{mhv}}$ is real, so its logarithmic derivative is real, and $\theta_{\mathrm{pha}}$ is real, so its gradient is real. The two terms have sizes $1/L$ and $1/\frac{\lambda_{\Phi}}{2\pi}$, and their ratio is $\varepsilon_{\mathrm{ad}}$. The parameter appears here for the first time, as a ratio inside one bracket.

### 2.4 The Second Derivative

Differentiating the bracket of §2.3 with respect to the coordinate $R_{{\imath}}$ gives four terms. The derivative of the exponential multiplies the bracket, and the derivative of the bracket adds its own:

$$
\frac{\partial^{2}}{\partial R_{{\imath}}^{2}}\left(A_{\mathrm{mhv}}e^{i\theta_{\mathrm{pha}}}\right)
=e^{i\theta_{\mathrm{pha}}}\left(i\,\partial\theta_{\mathrm{pha}}/\partial R_{{\imath}}\right)\left(\partial A_{\mathrm{mhv}}/\partial R_{{\imath}}+iA_{\mathrm{mhv}}\partial\theta_{\mathrm{pha}}/\partial R_{{\imath}}\right)
+e^{i\theta_{\mathrm{pha}}}\left(\partial^{2}A_{\mathrm{mhv}}/\partial R_{{\imath}}^{2}+i\,\partial A_{\mathrm{mhv}}/\partial R_{{\imath}}\,\partial\theta_{\mathrm{pha}}/\partial R_{{\imath}}+i\,A_{\mathrm{mhv}}\,\partial^{2}\theta_{\mathrm{pha}}/\partial R_{{\imath}}^{2}\right).
$$

The two crossed terms are equal and add:

$$
\frac{\partial^{2}}{\partial R_{{\imath}}^{2}}\left(A_{\mathrm{mhv}}e^{i\theta_{\mathrm{pha}}}\right)
=e^{i\theta_{\mathrm{pha}}}\left[\partial^{2}A_{\mathrm{mhv}}/\partial R_{{\imath}}^{2}+2i\,\partial A_{\mathrm{mhv}}/\partial R_{{\imath}}\,\partial\theta_{\mathrm{pha}}/\partial R_{{\imath}}+i\,A_{\mathrm{mhv}}\,\partial^{2}\theta_{\mathrm{pha}}/\partial R_{{\imath}}^{2}-A_{\mathrm{mhv}}\left(\partial\theta_{\mathrm{pha}}/\partial R_{{\imath}}\right)^{2}\right].
$$

Divide by $A_{\mathrm{mhv}}e^{i\theta_{\mathrm{pha}}}$:

$$
\frac{1}{A_{\mathrm{mhv}}e^{i\theta_{\mathrm{pha}}}}\frac{\partial^{2}\left(A_{\mathrm{mhv}}e^{i\theta_{\mathrm{pha}}}\right)}{\partial R_{{\imath}}^{2}}
=\frac{1}{A_{\mathrm{mhv}}}\frac{\partial^{2}A_{\mathrm{mhv}}}{\partial R_{{\imath}}^{2}}
+2i\,\frac{1}{A_{\mathrm{mhv}}}\frac{\partial A_{\mathrm{mhv}}}{\partial R_{{\imath}}}\,\partial\theta_{\mathrm{pha}}/\partial R_{{\imath}}
+i\,\partial^{2}\theta_{\mathrm{pha}}/\partial R_{{\imath}}^{2}
-\left(\partial\theta_{\mathrm{pha}}/\partial R_{{\imath}}\right)^{2}.
$$

This is the only lemma in the article, and everything from here to §2.6 is it applied four times and regrouped. Its four terms have sizes $1/L^{2}$, $2\pi/(L\lambda_{\Phi})$, $4\pi^{2}/\lambda_{\Phi}^{2}$ and $4\pi^{2}/\lambda_{\Phi}^{2}$. The lemma already carries the order structure of the limit, before any physics is read from it.

### 2.5 The Parent Identity

Apply the lemma to $\Box=-\frac{1}{c^{2}}\frac{\partial^{2}}{\partial t^{2}}+\Delta$ and set $\Box\tilde{Ξ}_{\mathrm{sp}}=4\pi^{2}\nu_{m}^{2}\tilde{Ξ}_{\mathrm{sp}}$. Divided by $\tilde{Ξ}_{\mathrm{sp}}$, the lemma gives eight terms. Six of them stay. The two that do not are the mixed terms of the imaginary group, and each collapses by one product rule:

$$
-\frac{1}{c^{2}}\frac{\partial^{2}\theta_{\mathrm{pha}}}{\partial t^{2}}-\frac{2}{c^{2}A_{\mathrm{mhv}}}\frac{\partial A_{\mathrm{mhv}}}{\partial t}\frac{\partial\theta_{\mathrm{pha}}}{\partial t}
=-\frac{1}{c^{2}A_{\mathrm{mhv}}^{2}}\frac{\partial}{\partial t}\left(A_{\mathrm{mhv}}^{2}\frac{\partial\theta_{\mathrm{pha}}}{\partial t}\right),
\qquad
\frac{2\nabla A_{\mathrm{mhv}}}{A_{\mathrm{mhv}}}\cdot\nabla\theta_{\mathrm{pha}}+\Delta \theta_{\mathrm{pha}}
=\frac{1}{A_{\mathrm{mhv}}^{2}}\nabla\cdot\left(A_{\mathrm{mhv}}^{2}\nabla\theta_{\mathrm{pha}}\right).
$$

Carry $4\pi^{2}\nu_{m}^{2}$ to the left and multiply by $-1$:

$$
\boxed{
-\left[\frac{1}{c^{2}}\left(\frac{\partial\theta_{\mathrm{pha}}}{\partial t}\right)^{2}-\left\lvert\nabla\theta_{\mathrm{pha}}\right\rvert^{2}-4\pi^{2}\nu_{m}^{2}\right]
+\left[\frac{1}{c^{2}A_{\mathrm{mhv}}}\frac{\partial^{2}A_{\mathrm{mhv}}}{\partial t^{2}}-\frac{\Delta A_{\mathrm{mhv}}}{A_{\mathrm{mhv}}}\right]
+\frac{i}{A_{\mathrm{mhv}}^{2}}\left[\frac{1}{c^{2}}\frac{\partial}{\partial t}\left(A_{\mathrm{mhv}}^{2}\frac{\partial\theta_{\mathrm{pha}}}{\partial t}\right)-\nabla\cdot\left(A_{\mathrm{mhv}}^{2}\nabla\theta_{\mathrm{pha}}\right)\right]=0 .
}
$$

This is the **parent identity**: every other display in the article is this one rewritten, truncated or read. Three brackets, and each bracket is one statement about a solution. The first carries the phase and the mass. The second carries the amplitude alone. The third carries the two together, and its time slot is a total time derivative and its space slot a total divergence.

Every bracket has dimension of an inverse length squared, so the three are commensurable without a prefactor and can be read term against term.

### 2.6 The Two Exact Forms

The real group says that the mass-shell defect is the curvature of the amplitude:

$$
\frac{\left(\partial\theta_{\mathrm{pha}}/\partial t\right)^{2}}{c^{2}}-\left\lvert\nabla\theta_{\mathrm{pha}}\right\rvert^{2}-4\pi^{2}\nu_{m}^{2}=-\frac{\Box A_{\mathrm{mhv}}}{A_{\mathrm{mhv}}} .
$$

The same line in the action, $S=\frac{h}{2\pi}\theta_{\mathrm{pha}}$, costs one multiplication by $\frac{h^{2}}{4\pi^{2}}$ — the unit change of §1.6, applied to the phase — and gives

$$
\frac{\left(\partial S/\partial t\right)^{2}}{c^{2}}-\left\lvert\nabla S\right\rvert^{2}-m^{2}c^{2}=-\frac{h^{2}}{4\pi^{2}}\frac{\Box A_{\mathrm{mhv}}}{A_{\mathrm{mhv}}} ,
$$

which is the exact relativistic Bohm equation: the classical mass shell with a source proportional to $\frac{h^{2}}{4\pi^{2}}$ and to the curvature of the amplitude. The $\frac{h^{2}}{4\pi^{2}}$ here is not bookkeeping: it is the dimension the source must carry, so that a curvature of a real amplitude becomes an inverse length squared. It is also where the smallness comes from: the ratio of this source to the mass-shell scale is $\varepsilon_{\mathrm{ad}}^{2}$, computed once in §6.2. The imaginary group says

$$
\frac{1}{c^{2}}\frac{\partial}{\partial t}\left(A_{\mathrm{mhv}}^{2}\frac{\partial\theta_{\mathrm{pha}}}{\partial t}\right)-\nabla\cdot\left(A_{\mathrm{mhv}}^{2}\nabla\theta_{\mathrm{pha}}\right)=0,
$$

the exact continuity equation for the density $A_{\mathrm{mhv}}^{2}$ on the current whose entries are $\partial\theta_{\mathrm{pha}}/\partial t$ and $\nabla\theta_{\mathrm{pha}}$.

These two lines are the whole content of the identity, and they are exact. The expansion of §3 does not change them; it separates their orders.

## 3. The Expansion in $\varepsilon_{\mathrm{ad}}$

### 3.1 What Has to Change Before an Expansion Is Possible

The parent identity is exact, and its three brackets are of no definite relative size. In physical units every bracket has dimension of an inverse length squared, so nothing in the display says which term dominates.

Three substitutions fix that. They are the whole content of this section, and nothing else is done to the identity:

1. **Scale the coordinates.** $\tau:=ct/L$ and $y:=\vec r/L$, so that the region of interest is of order one in the new variables. Each derivative then brings a factor $1/L$.
2. **Scale the phase.** $\theta:=\varepsilon_{\mathrm{ad}}\theta_{\mathrm{pha}}$, so that the phase's own derivatives are of order one. Each phase derivative brings a factor $1/\varepsilon_{\mathrm{ad}}$ on top of the $1/L$.
3. **Multiply by $\lambda_{\Phi}^{2}/(4\pi^{2})$.** With $\varepsilon_{\mathrm{ad}} L=\frac{1}{2\pi\nu_{\Phi}}$ the length of one radian of the phase, the whole identity becomes dimensionless, and the mass term becomes $\mu^{2}=(\nu_{m}/\nu_{\Phi})^{2}$.

**Why the substitutions cannot be skipped.** Without them the labels are guesses. Attached to the parent identity as it stands, the label $\varepsilon_{\mathrm{ad}}^{0}$ on the first bracket is wrong in a way that hides itself: that bracket vanishes on shell, so the ratio of the second bracket to the first is $0/0$ and no order is defined. The scaling is what gives each bracket a size that can be compared, and it is why the powers in §3.3 are counted rather than assigned.

The two lengths $L$ and $\frac{\lambda_{\Phi}}{2\pi}$ are the only lengths in the problem, and $\varepsilon_{\mathrm{ad}}=\frac{\lambda_{\Phi}}{2\pi L}$ is their ratio. Scaling the coordinates by one and the phase by the other is what converts a comparison of two lengths into a power of a single number.

### 3.2 The Three Substitutions Written Out

$$
\tau:=\frac{c\,t}{L},\qquad y:=\frac{\vec r}{L},\qquad
\theta\left(\tau,y\right):=\varepsilon_{\mathrm{ad}}\,\theta_{\mathrm{pha}}\left(\vec r,t\right),\qquad
\chi\left(\tau,y\right):=A_{\mathrm{mhv}}\left(\vec r,t\right),
$$

$$
\frac{\partial}{\partial t}=\frac{c}{L}\frac{\partial}{\partial\tau},\qquad
\nabla=\frac{1}{L}\nabla_{y},\qquad
\frac{1}{c^{2}}\frac{\partial^{2}}{\partial t^{2}}=\frac{1}{L^{2}}\frac{\partial^{2}}{\partial\tau^{2}},\qquad
\Delta=\frac{1}{L^{2}}\Delta_{y}.
$$

The amplitude is not rescaled, and that is the point of the second substitution. The phase and the amplitude are slow in different senses: $\theta_{\mathrm{pha}}$ is large with a steep gradient, whereas $A_{\mathrm{mhv}}$ is moderate with a shallow one. Writing $\theta_{\mathrm{pha}}=\theta/\varepsilon_{\mathrm{ad}}$ moves the steepness into the power of $\varepsilon_{\mathrm{ad}}$ and leaves $\theta$ of order one: $\partial\theta/\partial\tau=-\frac{\lambda_{\Phi}}{2\pi}\,\partial\theta_{\mathrm{pha}}/\partial t=-\nu_{t}^{\prime}/\nu_{\Phi}$ and $\nabla_{y}\theta=\frac{\lambda_{\Phi}}{2\pi}\nabla\theta_{\mathrm{pha}}=\vec\nu_{\Phi}/\nu_{\Phi}$, both of order one. The scaled derivatives of $\chi$ are $\partial\chi/\partial\tau=(L/c)\,\partial A_{\mathrm{mhv}}/\partial t$ and $\nabla_{y}\chi=L\nabla A_{\mathrm{mhv}}$, of order $\chi$ by the definition of $L$. Before scaling the two fields have first derivatives of order $1/\frac{\lambda_{\Phi}}{2\pi}$ and $1/L$; after scaling both are of order one, and the two lengths no longer appear in the display. That is the whole purpose of the substitution.

### 3.3 The $\varepsilon_{\mathrm{ad}}$-Form

Substitute §3.2 into the three brackets of the parent identity and multiply by $\frac{\lambda_{\Phi}^{2}}{4\pi^{2}}$. Each bracket is then a ratio of the two lengths, and the ratio is computed once:

| bracket | derivatives on $\theta$ | derivatives on $\chi$ | power of $\varepsilon_{\mathrm{ad}}$ |
|---|---|---|---|
| first, the mass shell | two | none | $\varepsilon_{\mathrm{ad}}^{0}$ |
| second, the amplitude curvature | none | two | $\varepsilon_{\mathrm{ad}}^{2}$ |
| third, the divergence | one | one | $\varepsilon_{\mathrm{ad}}^{1}$ |

The count is one rule. Every bracket carries exactly two derivatives, and $\frac{\lambda_{\Phi}^{2}}{4\pi^{2}}$ supplies $\varepsilon_{\mathrm{ad}}^{2}L^{2}$, which cancels their $L^{-2}$ and leaves $\varepsilon_{\mathrm{ad}}^{2}$ to be spent. A derivative acting on $\theta$ spends nothing, because $\theta$ was scaled on $\frac{\lambda_{\Phi}}{2\pi}$ and its derivatives are already of order one. A derivative acting on $\chi$ spends one factor of $\varepsilon_{\mathrm{ad}}$, because $\chi$ was scaled on $L$ and $L$ is larger than $\frac{\lambda_{\Phi}}{2\pi}$ by $1/\varepsilon_{\mathrm{ad}}$. So the power of a bracket is the number of its derivatives that fall on the amplitude.

Term by term:

$$
\frac{\lambda_{\Phi}^{2}}{4\pi^{2}}\frac{1}{c^{2}}\left(\frac{\partial\theta_{\mathrm{pha}}}{\partial t}\right)^{2}=\left(\frac{\partial\theta}{\partial\tau}\right)^{2},
\qquad
\frac{\lambda_{\Phi}^{2}}{4\pi^{2}}\left\lvert\nabla\theta_{\mathrm{pha}}\right\rvert^{2}=\left\lvert\nabla_{y}\theta\right\rvert^{2},
\qquad
\frac{\lambda_{\Phi}^{2}}{4\pi^{2}}\,4\pi^{2}\nu_{m}^{2}=\mu^{2},
$$

$$
\frac{\lambda_{\Phi}^{2}}{4\pi^{2}}\left[\frac{1}{c^{2}A_{\mathrm{mhv}}}\frac{\partial^{2}A_{\mathrm{mhv}}}{\partial t^{2}}-\frac{\Delta A_{\mathrm{mhv}}}{A_{\mathrm{mhv}}}\right]
=\varepsilon_{\mathrm{ad}}^{2}\left[\frac{1}{\chi}\frac{\partial^{2}\chi}{\partial\tau^{2}}-\frac{\Delta_{y}\chi}{\chi}\right],
$$

$$
\frac{\lambda_{\Phi}^{2}}{4\pi^{2}}\frac{i}{A_{\mathrm{mhv}}^{2}}\left(\frac{1}{c^{2}}\frac{\partial}{\partial t}\left(A_{\mathrm{mhv}}^{2}\frac{\partial\theta_{\mathrm{pha}}}{\partial t}\right)-\nabla\cdot\left(A_{\mathrm{mhv}}^{2}\nabla\theta_{\mathrm{pha}}\right)\right)
=i\,\varepsilon_{\mathrm{ad}}\,\frac{1}{\chi^{2}}\left[\frac{\partial}{\partial\tau}\left(\chi^{2}\frac{\partial\theta}{\partial\tau}\right)-\nabla_{y}\cdot\left(\chi^{2}\nabla_{y}\theta\right)\right].
$$

The parent identity becomes

$$
\boxed{
-\underbrace{\left[\left(\frac{\partial\theta}{\partial\tau}\right)^{2}-\left\lvert\nabla_{y}\theta\right\rvert^{2}-\mu^{2}\right]}_{\varepsilon_{\mathrm{ad}}^{0}}
+\underbrace{\varepsilon_{\mathrm{ad}}^{2}\left[\frac{1}{\chi}\frac{\partial^{2}\chi}{\partial\tau^{2}}-\frac{\Delta_{y}\chi}{\chi}\right]}_{\varepsilon_{\mathrm{ad}}^{2}}
+\,i\,\underbrace{\varepsilon_{\mathrm{ad}}\,\frac{1}{\chi^{2}}\left[\frac{\partial}{\partial\tau}\left(\chi^{2}\frac{\partial\theta}{\partial\tau}\right)-\nabla_{y}\cdot\left(\chi^{2}\nabla_{y}\theta\right)\right]}_{\varepsilon_{\mathrm{ad}}^{1}}=0 .
}
$$

**This is the $\varepsilon_{\mathrm{ad}}$-form.** It is the same identity as the parent, neither truncated nor approximated, written in the scaled variables with the powers of $\varepsilon_{\mathrm{ad}}$ explicit. Every display from here on is this one read at one order at a time, and no further substitution is ever needed.

The name is chosen for what the display is: the identity *graded by powers of $\varepsilon_{\mathrm{ad}}$*. It is not an expansion and not an approximation — the three terms are exact — so it is not the "eikonal identity", the "$\varepsilon_{\mathrm{ad}}$ expansion" or the "WKB series"; those name what is done to it afterwards. The $\varepsilon_{\mathrm{ad}}$-form is the object on which those operations are performed.

### 3.4 The One Consequence of the Bookkeeping

The rule has a consequence that must be stated before the expansion is used, because it is the place where this article differs from a mechanical WKB computation: **the second bracket carries $\varepsilon_{\mathrm{ad}}^{2}$ because two derivatives fall on the amplitude, not because it is "the quantum term."** The quantum potential is what that bracket turns out to be, §6.2, and that is a result, not an input. The order of every bracket was fixed before any of them was interpreted.

### 3.5 The Series

Insert the series into the $\varepsilon_{\mathrm{ad}}$-form of §3.3 and collect each power of $\varepsilon_{\mathrm{ad}}$. Both real functions are expanded:

$$
\theta=\theta_{0}+\varepsilon_{\mathrm{ad}}\,\theta_{1}+\varepsilon_{\mathrm{ad}}^{2}\theta_{2}+\cdots,\qquad
\chi=\chi_{0}+\varepsilon_{\mathrm{ad}}\,\chi_{1}+\varepsilon_{\mathrm{ad}}^{2}\chi_{2}+\cdots .
$$

Each $\theta_{n}$ and $\chi_{n}$ is real and central. Nothing is assumed about their relative sizes beyond the powers of $\varepsilon_{\mathrm{ad}}$ written, and the series is asymptotic: §6.4 shows where it stops being uniform.

Collection is then mechanical. The $\varepsilon_{\mathrm{ad}}^{0}$ terms of the whole display give one equation, the $\varepsilon_{\mathrm{ad}}^{1}$ terms another, and the $\varepsilon_{\mathrm{ad}}^{2}$ terms a third; each is read in §3.6 to §3.8, and each is one of the two slots, real or imaginary.

Two useful abbreviations, used from here on:

$$
q_{\tau}:=\partial\theta_{0}/\partial\tau,\qquad q_{y}:=\nabla_{y}\theta_{0},\qquad
\mathcal{V}:=\left(q_{\tau},-q_{y}\right),\qquad
\mathcal{V}\!\cdot\!\partial:=q_{\tau}\partial/\partial\tau-q_{y}\cdot\nabla_{y}.
$$

$\mathcal{V}$ is the characteristic direction of the order-zero equation, §4.3, and $\mathcal{V}\!\cdot\!\partial$ is the derivative along a ray. In physical units $\mathcal{V}\!\cdot\!\partial$ is the total derivative along the ray divided by $L$, §4.3.

### 3.6 Order $\varepsilon_{\mathrm{ad}}^{0}$: The Mass Shell

Collect the terms of order $\varepsilon_{\mathrm{ad}}^{0}$. Only the first bracket contributes, and only its leading part:

$$
\left(\partial\theta_{0}/\partial\tau\right)^{2}-\left\lvert\nabla_{y}\theta_{0}\right\rvert^{2}=\mu^{2}.
$$

This is one equation for one unknown, $\theta_{0}$, and it is non-linear and first order. In the physical letters, with $\theta_{0}=\varepsilon_{\mathrm{ad}}\theta_{\mathrm{pha},0}$ and the scaling of §3.2 undone, it reads

$$
\frac{\left(\partial\theta_{\mathrm{pha},0}/\partial t\right)^{2}}{c^{2}}-\left\lvert\nabla\theta_{\mathrm{pha},0}\right\rvert^{2}=4\pi^{2}\nu_{m}^{2},
\qquad\text{equivalently}\qquad
\frac{E^{2}}{c^{2}}-\left\lvert\vec p\right\rvert^{2}=m^{2}c^{2},
$$

with $E:=-\partial S_{0}/\partial t$ and $\vec p:=\nabla S_{0}$, $S_{0}=\frac{h}{2\pi}\theta_{\mathrm{pha},0}$. It is the mass shell, and therefore the Hamilton–Jacobi equation of a free relativistic particle. §4 reads everything out of it.

Nothing about the amplitude appears at this order. The phase at order zero is determined as if the amplitude were constant, and §6.1 shows that the amplitude's effect re-enters only at order $\varepsilon_{\mathrm{ad}}^{2}$.

### 3.7 Order $\varepsilon_{\mathrm{ad}}^{1}$: The Transport Equation and the Freedom of the Split

Collect the terms of order $\varepsilon_{\mathrm{ad}}^{1}$. Three sources contribute: the expansion of the first bracket, the expansion of the third bracket, and nothing from the second, whose leading term is already $\varepsilon_{\mathrm{ad}}^{2}$.

The first bracket contributes $A_{1}=-2\left(q_{\tau}\partial\theta_{1}/\partial\tau-q_{y}\cdot\nabla_{y}\theta_{1}\right)=-2\,\mathcal{V}\!\cdot\!\partial\theta_{1}$.

The third bracket contributes $i\,\varepsilon_{\mathrm{ad}}\,C_{0}$ with

$$
C_{0}:=\frac{1}{\chi_{0}^{2}}\left[\frac{\partial}{\partial\tau}\left(\chi_{0}^{2}\frac{\partial\theta_{0}}{\partial\tau}\right)-\nabla_{y}\cdot\left(\chi_{0}^{2}\nabla_{y}\theta_{0}\right)\right].
$$

The order-$\varepsilon_{\mathrm{ad}}^{1}$ equation is therefore

$$
-2\,\mathcal{V}\!\cdot\!\partial\theta_{1}+i\,C_{0}=0 .
$$

Its left side is the sum of a real number and a purely imaginary one, so each vanishes:

$$
\boxed{\;\mathcal{V}\!\cdot\!\partial\,\theta_{1}=0\;}\qquad\text{and}\qquad
\boxed{\;\frac{\partial}{\partial\tau}\left(\chi_{0}^{2}\frac{\partial\theta_{0}}{\partial\tau}\right)-\nabla_{y}\cdot\left(\chi_{0}^{2}\nabla_{y}\theta_{0}\right)=0\;}
$$

The first says that the sub-leading phase is constant along the rays. The second is the transport equation for the density $\chi_{0}^{2}$ along the rays. Both are order $\varepsilon_{\mathrm{ad}}^{1}$, and they are of different kinds: the first is a restriction on a free function, the second is a genuine equation.

The first deserves a sentence, because it is the place where a reader expects physics and finds bookkeeping. $\theta_{1}$ is not fixed by the order-zero equation; it is fixed up to a function constant along the rays, and the natural choice is $\theta_{1}=0$. The same freedom applies to $\chi_{1}$, whose equation appears at order $\varepsilon_{\mathrm{ad}}^{2}$ and is homogeneous when $\theta_{1}=0$. **This article takes $\theta_{1}=\chi_{1}=0$**, which is the choice that makes the split of §1.1 unique order by order. The freedom itself is real and is the discrete analogue, in this setting, of the reparametrisation freedom of the amplitude-phase split: one may move an $\varepsilon_{\mathrm{ad}}$-suppressed constant along the rays from the phase into the amplitude without changing the field.

With that choice the two series are

$$
\theta=\theta_{0}+\varepsilon_{\mathrm{ad}}^{2}\theta_{2}+\cdots,\qquad
\chi=\chi_{0}+\varepsilon_{\mathrm{ad}}^{2}\chi_{2}+\cdots,
$$

and the next order that carries a source is $\varepsilon_{\mathrm{ad}}^{2}$.

### 3.8 Order $\varepsilon_{\mathrm{ad}}^{2}$: The Quantum Potential as a Source

Collect the terms of order $\varepsilon_{\mathrm{ad}}^{2}$, with $\theta_{1}=\chi_{1}=0$. The first bracket contributes $A_{2}=-2\,\mathcal{V}\!\cdot\!\partial\theta_{2}$; the second contributes its leading term $B_{0}$ with

$$
B_{0}:=\frac{1}{\chi_{0}}\frac{\partial^{2}\chi_{0}}{\partial\tau^{2}}-\frac{\Delta_{y}\chi_{0}}{\chi_{0}}=-\frac{\Box_{y}\chi_{0}}{\chi_{0}},\qquad \Box_{y}:=-\partial^{2}/\partial\tau^{2}+\Delta_{y}.
$$

The order-$\varepsilon_{\mathrm{ad}}^{2}$ equation is

$$
-2\,\mathcal{V}\!\cdot\!\partial\,\theta_{2}+B_{0}+i\,C_{1}=0 ,
$$

and the two slots separate again:

$$
\boxed{\;\mathcal{V}\!\cdot\!\partial\,\theta_{2}=\tfrac{1}{2}B_{0}=\tfrac{1}{2}\left(\frac{1}{\chi_{0}}\frac{\partial^{2}\chi_{0}}{\partial\tau^{2}}-\frac{\Delta_{y}\chi_{0}}{\chi_{0}}\right)\;}
\qquad
C_{1}=0 .
$$

The real equation is the important one. It says that the first correction to the phase accumulates along the ray at a rate fixed by the curvature of the amplitude. That curvature is the quantum potential, and §6.2 identifies it with the textbook expression. The imaginary equation, $C_{1}=0$, is the first correction to the density and is not needed below.

An equivalent way to state the order-$\varepsilon_{\mathrm{ad}}^{2}$ content, and the way it is used in practice, is the exact relation between the two slots of the real group:

$$
\left(\partial\theta/\partial\tau\right)^{2}-\left\lvert\nabla_{y}\theta\right\rvert^{2}-\mu^{2}=\varepsilon_{\mathrm{ad}}^{2}\left[\frac{1}{\chi}\frac{\partial^{2}\chi}{\partial\tau^{2}}-\frac{\Delta_{y}\chi}{\chi}\right].
$$

The mass-shell defect of the exact solution equals $\varepsilon_{\mathrm{ad}}^{2}$ times the curvature ratio. The expansion has simply separated the two sides into orders. **That line is the precise statement of the limit**: as $\varepsilon_{\mathrm{ad}}\to0$ the defect vanishes at a known rate, and the rate is the quantum potential.

### 3.9 The Ladder

| order | what appears | equation | in words |
|---|---|---|---|
| $\varepsilon_{\mathrm{ad}}^{0}$ | mass shell | $\left(\partial\theta_{0}/\partial\tau\right)^{2}-\left\lvert\nabla_{y}\theta_{0}\right\rvert^{2}=\mu^{2}$ | the phase dominates and satisfies Hamilton–Jacobi |
| $\varepsilon_{\mathrm{ad}}^{1}$ | sub-leading phase | $\mathcal{V}\!\cdot\!\partial\theta_{1}=0$ | the sub-leading phase is constant along the rays |
| $\varepsilon_{\mathrm{ad}}^{1}$ | transport | $\frac{\partial}{\partial\tau}\left(\chi_{0}^{2}\frac{\partial\theta_{0}}{\partial\tau}\right)-\nabla_{y}\cdot\left(\chi_{0}^{2}\nabla_{y}\theta_{0}\right)=0$ | the density follows the rays |
| $\varepsilon_{\mathrm{ad}}^{2}$ | quantum potential | $\mathcal{V}\!\cdot\!\partial\theta_{2}=\tfrac{1}{2}B_{0}$ | the amplitude's curvature drives the first phase correction |
| $\varepsilon_{\mathrm{ad}}^{2}$ | first density correction | $C_{1}=0$ | not needed here |

The order-zero and order-one rows are the two equations of the non-quantum limit. They are one order apart, and the reason is structural: the identity's imaginary group carries one explicit factor of $\varepsilon_{\mathrm{ad}}$, §3.4. In the textbook WKB treatment of the Schrödinger equation the same thing happens for the same reason: the Hamilton–Jacobi equation is the order-$\frac{h^{0}}{(2\pi)^{0}}$ statement and the transport equation the order-$\frac{h^{1}}{(2\pi)^{1}}$ statement.

A remark on the counting, because two conventions are in circulation and the corpus uses both. If one splits the exact identity into its real and imaginary groups *before* expanding, the imaginary group is $C=0$ exactly, and its own series begins at $\varepsilon_{\mathrm{ad}}^{0}$: $C_{0}=0$. On that counting the transport equation is "order zero" too. The two countings differ by the factor $\varepsilon_{\mathrm{ad}}$ in front of $C$ and give the same equations. **This article uses the expansion of the whole display**, in which the mass shell is $\varepsilon_{\mathrm{ad}}^{0}$ and the transport equation is $\varepsilon_{\mathrm{ad}}^{1}$, because that is the counting in which the small parameter multiplies terms of known size and the bookkeeping can be checked line by line.

## 4. Order Zero, Phase Side: Mass Shell, Energy, Flow

### 4.1 The Mass Shell as the Right Triangle of the Wave Numbers

The order-zero equation is $\left(\partial\theta_{0}/\partial\tau\right)^{2}-\left\lvert\nabla_{y}\theta_{0}\right\rvert^{2}=\mu^{2}$. Reading the scaled derivatives on the wave numbers, §3.2,

$$
\partial\theta_{0}/\partial\tau=-\frac{\nu_{t}^{\prime}}{\nu_{\Phi}},\qquad
\nabla_{y}\theta_{0}=\frac{\vec\nu_{\Phi}}{\nu_{\Phi}},\qquad
\mu=\frac{\nu_{m}}{\nu_{\Phi}},
$$

so the equation is

$$
\frac{\nu_{t}^{\prime\,2}}{\nu_{\Phi}^{2}}-1=\frac{\nu_{m}^{2}}{\nu_{\Phi}^{2}}
\qquad\Longleftrightarrow\qquad
\nu_{t}^{\prime\,2}=\nu_{\Phi}^{2}+\nu_{m}^{2}.
$$

Order zero is the right triangle of §1.2. This is the cleanest place to see that the corpus\'s wave numbers are not decoration: the equation the limit produces is literally the relation among them. Divided by $\nu_{m}^{2}$ it reads $\gamma^{2}=1+\nu_{\Phi}^{2}/\nu_{m}^{2}$; divided by $\nu_{\Phi}^{2}$ it reads $1/\beta^{2}-1=1/(\gamma^{2}\beta^{2})$, which at $\beta=0.01$ is $10\,000-1=9999$ exactly, §10.2.

The mass is not produced by the limit. The coefficient $2\pi\nu_{m}$ was in the operator from §2.1, and order zero produces the relation the mass satisfies. "The mass is recovered, not derived" is this observation.

### 4.2 Energy, Momentum, and the Wave-Number Element

Define

$$
E:=-\partial S_{0}/\partial t=-\frac{h}{2\pi}\,\partial\theta_{\mathrm{pha},0}/\partial t,\qquad
\vec p:=\nabla S_{0}=\frac{h}{2\pi}\nabla\theta_{\mathrm{pha},0}.
$$

The definitions are forced by the plane wave: its phase is $2\pi\vec\nu_{\Phi}\cdot\vec r-\omega t$, so $\nabla\theta_{\mathrm{pha}}=2\pi\vec\nu_{\Phi}$ and $\partial\theta_{\mathrm{pha}}/\partial t=-\omega$, and multiplying by $\frac{h}{2\pi}$ gives momentum and energy. The sign of $E$ is the corpus\'s convention, chosen so that a wave travelling in $+z$ with phase $2\pi\nu_{\Phi}z-\omega t$ carries positive energy.

The two assemble into an element of $\mathbb{B}_{\Phi}$,

$$
\tilde\Upsilon_{\Phi}=\frac{\tilde P_{\Phi}}{h}=i\,\nu_{t}^{\prime}\,e_{t}+\vec\nu_{\Phi},\qquad
\left\langle\tilde\Upsilon_{\Phi}\right\rangle_{\natural}=-\nu_{t}^{\prime\,2}+\nu_{\Phi}^{2}=-\nu_{m}^{2},
$$

so the mass shell is the statement that the norm of the wave-number element is $-\nu_{m}^{2}$. Same triangle, same equation, in the algebra\'s own letters.

The dispersion follows from the triangle:

$$
\gamma=\frac{1}{\sqrt{1-\beta^{2}}},\qquad E=\gamma mc^{2},\qquad
\left\lvert\vec p\right\rvert=\gamma m\left\lvert\vec v\right\rvert,\qquad
\frac{\nu_{t}^{\prime}}{\nu_{\Phi}}=\frac{1}{\beta},\qquad \frac{\nu_{\Phi}}{\nu_{m}}=\gamma\beta .
$$

The last ratio is the shape of the state, and it is the axis of every table in §8.

### 4.3 The Flow

Order zero is a Hamilton–Jacobi equation, so its characteristics are the rays. Two routes give the same velocity, and both are worth having.

From the Hamiltonian. The mass shell $\left(\partial S/\partial t\right)^{2}/c^{2}-\lvert\nabla S\rvert^{2}=m^{2}c^{2}$ is the HJ equation of $H=c\sqrt{\lvert\vec p\rvert^{2}+m^{2}c^{2}}$, so

$$
\frac{d\vec r}{dt}=\frac{\partial H}{\partial\vec p}=\frac{c^{2}\vec p}{E},\qquad
\frac{d\vec p}{dt}=-\nabla H=0
$$

for a free particle.

From the characteristics, without a Hamiltonian. The characteristic system of $\left(\partial\theta_{0}/\partial\tau\right)^{2}-\lvert\nabla_{y}\theta_{0}\rvert^{2}=\mu^{2}$ is generated by $\mathcal{V}=\left(q_{\tau},-q_{y}\right)$ of §3.5, and the ratio of its components is the ratio of $c\,dt$ to $d\vec r$:

$$
\frac{d\vec r}{dt}=\frac{-c\,q_{y}}{q_{\tau}}=\frac{c^{2}\nabla\theta_{\mathrm{pha}}}{-\partial\theta_{\mathrm{pha}}/\partial t}=\frac{c^{2}\vec p}{E}.
$$

Same answer, and this route needs nothing but the equation. That matters when a connection field is present and the Hamiltonian is not immediately available; §8 does the same computation with the potentials in.

The flow is not $\vec p/m$. It is $\vec p/m$ only after a second truncation, on $\beta$, which is a different limit; §4.5.

### 4.4 Two Kinds of Momentum, and Which One Moves

$\nabla S$ is the canonical momentum: it is what the phase gives, and it is the object in the mass shell when the connection field is written in. $\vec\pi=\nabla S-ϙ\vec A$ is the mechanical momentum: it is what the force acts on and what the velocity is built from, §8.2.

The distinction is not bookkeeping. $\vec\pi$ is locally invariant and $\nabla S$ is not, so any statement about the motion of the particle must be a statement about $\vec\pi$, and any statement about the phase must be a statement about $\nabla S$. The commonest sign error in textbook derivations of the Lorentz force from a Lagrangian comes from putting $\nabla S$ where $\vec\pi$ belongs; §8.4 step 5 avoids it by construction.

### 4.5 The Second Truncation, on $\beta$

The relativistic flow is $\vec v=c^{2}\vec\pi/\mathcal E$. The Newtonian flow is $\vec v=\vec\pi/m$. Passing between them is a truncation on $\beta$, and it is not the limit of this article.

The two errors are exact and opposite in sign:

$$
\frac{c^{2}\vec\pi/\mathcal E}{\vec\pi/m}=\gamma,\qquad
\frac{\left(\gamma-1\right)mc^{2}}{\left\lvert\vec\pi\right\rvert^{2}/2m}=\frac{2\left(\gamma-1\right)}{\gamma^{2}\beta^{2}}=\frac{2}{\gamma+1}.
$$

The Newtonian velocity is too small by $\gamma$ and the Newtonian kinetic energy too large by $\left(\gamma+1\right)/2$. At $\beta=0.01$ these are $5.0\times10^{-5}$ and $2.5\times10^{-5}$: same order, opposite sign. That signature is what a truncated dispersion relation looks like. It differs in kind from the eikonal error, which is an operator and not a number; §6.4.

The two limits must not be merged. $\varepsilon_{\mathrm{ad}}$ can be driven to zero at fixed $\beta$ by choosing a smoother state; $\beta$ can be driven to zero only by slowing the particle. One is a statement about the wave, the other about the state's speed, and §8.5 shows that the order in which they are taken matters at the first correction.

## 5. Order One, Amplitude Side: Transport

### 5.1 The Continuity Equation

The imaginary slot at order $\varepsilon_{\mathrm{ad}}^{1}$ is

$$
\frac{\partial}{\partial\tau}\left(\chi_{0}^{2}\frac{\partial\theta_{0}}{\partial\tau}\right)-\nabla_{y}\cdot\left(\chi_{0}^{2}\nabla_{y}\theta_{0}\right)=0 .
$$

Undoing the scaling, and writing $\rho:=A_{\mathrm{mhv}}^{2}$,

$$
\frac{\partial}{\partial t}\left(\frac{\rho}{c^{2}}\frac{\partial\theta_{\mathrm{pha}}}{\partial t}\right)+\nabla\cdot\left(\rho\nabla\theta_{\mathrm{pha}}\right)=0
\qquad\Longleftrightarrow\qquad
\frac{\partial}{\partial t}\left(\frac{\rho\,E}{c^{2}}\right)+\nabla\cdot\left(\rho\,\vec p\right)=0 .
$$

This is a conservation law for a density $\rho$ carried by the current $\left(\rho E/c,\rho\vec p\right)$. It is linear in $\rho$ and first order in its derivatives, and its coefficients are built from the order-zero phase. So the phase must be solved first and the density transported afterwards: one-way coupling.

The square, and not the amplitude, is what appears. Nothing was inserted: §2.5 multiplied by $A_{\mathrm{mhv}}^{2}$ and divided again, and what survived is the square. A first-order conservation law for a real field on a second-order equation always carries the square, and the derivation shows the mechanism rather than asserting the result.

### 5.2 The Density, the Current, and the Four-Velocity

In the mechanical letters $\vec p=\gamma m\vec v$ and $E=\gamma mc^{2}$, so

$$
j^{0}=\frac{\rho E}{c}=\rho\,\gamma mc,\qquad
\vec j=\rho\,\vec p=\rho\,\gamma m\vec v,\qquad
j_{{\imath}}=\rho\,m\,u_{{\imath}},\qquad u_{{\imath}}=\gamma\left(c,-\vec v\right),
$$

and the conservation law is $\frac{\partial}{\partial t}\left(\rho\gamma\right)+\nabla\cdot\left(\rho\gamma\vec v\right)=0$. The $\gamma$ is not decoration: it is what makes the current a four-vector. The integrated $j^{0}$ over a Cauchy surface is conserved, and it is the number of excitations in the region.

### 5.3 The Amplitude in a Steady Beam

For a steady one-dimensional flow, $\rho\,\gamma mv$ is constant along the ray, so

$$
\rho\propto\frac{1}{\gamma v},\qquad
A_{\mathrm{mhv}}\propto\frac{1}{\sqrt{\gamma v}} .
$$

A bundle narrows where the flow speeds up and the amplitude is the inverse square root of $\gamma v$. In the non-relativistic case the $\gamma$ goes and one recovers $A_{\mathrm{mhv}}\propto1/\sqrt{v}$: the cross-section times the speed is constant, which is what flux conservation says.

$\frac{h}{2\pi}$ does not appear in this answer and cannot: the amplitude is fixed by a flux condition, and the flux is fixed by the phase. An amplitude that came out proportional to $\frac{h}{2\pi}$ would signal an error somewhere upstream. That is a useful check on any semiclassical amplitude, and it is one of the reasons for keeping the amplitude free of explicit constants.

### 5.4 The Charge

Multiplying by $ϙ$ gives $\frac{\partial}{\partial t}\left(ϙ\rho\gamma\right)+\nabla\cdot\left(ϙ\rho\gamma\vec v\right)=0$, so the charge current is conserved by the same equation that conserves the number current. The two conservations are not independent: the model has one continuity equation, and the charge is a label on the carriers. The consequence is that $ϙ$ is an input and cannot be derived from this equation; §9.3.

With the potentials in, the conserved current is built from the mechanical four-momentum:

$$
\frac{\partial}{\partial t}\left(\frac{\rho\,\mathcal E}{c^{2}}\right)+\nabla\cdot\left(\rho\,\vec\pi\right)=0,\qquad
\mathcal E=E-ϙ\digamma_{\mathrm{pot}},\qquad \vec\pi=\nabla S-ϙ\vec A .
$$

This is the locally invariant form and the one to use with a field. Note what did not change: the form of the equation is invariant under minimal coupling, and only the current changed. That is the strongest evidence that this equation is structural and not an artifact of the expansion.

### 5.5 What the Transport Equation Cannot Do

It cannot fix the phase: it is homogeneous in $\rho$ and its coefficients depend on $\theta_{\mathrm{pha}}$, so it transports a given density on a given congruence and says nothing about which congruence.

It cannot fix the overall scale: a constant multiplies any solution, and the constant is set by normalisation, which is a statement about the state.

It cannot survive a constant phase: if $\partial\theta_{\mathrm{pha}}/\partial t=0$ and $\nabla\theta_{\mathrm{pha}}=0$ the equation degenerates to $0=0$. A uniform phase carries no current, so the equation is a constraint that needs the phase to have content.

## 6. Order Two: The Quantum Potential, and the Size of the Error

### 6.1 The Exact Relation the Orders Come From

The real group of the identity is exact:

$$
\left(\partial\theta/\partial\tau\right)^{2}-\left\lvert\nabla_{y}\theta\right\rvert^{2}-\mu^{2}
=\varepsilon_{\mathrm{ad}}^{2}\left[\frac{1}{\chi}\frac{\partial^{2}\chi}{\partial\tau^{2}}-\frac{\Delta_{y}\chi}{\chi}\right]
=-\varepsilon_{\mathrm{ad}}^{2}\frac{\Box_{y}\chi}{\chi}.
$$

Two readings of this line, and both are used.

As a statement about solutions: the mass-shell defect of any solution is $\varepsilon_{\mathrm{ad}}^{2}$ times the curvature ratio of its amplitude. Nothing was truncated. This is what order zero approximates, and the approximation is the replacement of the right side by zero.

As a statement about orders: the left side begins at order zero and the right side at order $\varepsilon_{\mathrm{ad}}^{2}$, so the order-$\varepsilon_{\mathrm{ad}}^{2}$ coefficient of the left side must equal $-\Box_{y}\chi_{0}/\chi_{0}$. That is the equation of §3.8.

### 6.2 The Identification With the Quantum Potential

Reduce to the non-relativistic case as in §7.5, with $S=-mc^{2}t+\sigma$. The phase equation becomes

$$
\partial\sigma/\partial t+\frac{\left\lvert\nabla\sigma\right\rvert^{2}}{2m}+Q=0,\qquad
Q:=-\frac{h^{2}}{8\pi^{2}m}\frac{\Delta A_{\mathrm{mhv}}}{A_{\mathrm{mhv}}},
$$

which is the corpus's phase equation with the quantum potential added. The identification is not an analogy: same expression, same coefficient, obtained by the same reduction.

The size of $Q$ against the kinetic term is the parameter squared, and the computation is one line. The mass cancels between $Q$ and the kinetic term, $\frac{h^{2}}{4\pi^{2}}/m$ against $\lvert\vec p\rvert^{2}/m$, and what is left is a ratio of $\frac{h^{2}}{4\pi^{2}}$ to $\lvert\vec p\rvert^{2}$, which is $\frac{\lambda_{\Phi}^{2}}{4\pi^{2}}$ by the definition of $\frac{\lambda_{\Phi}}{2\pi}$ in §1.3:

$$
\frac{\left\lvert Q\right\rvert}{\left\lvert\nabla\sigma\right\rvert^{2}/2m}
=\frac{h^{2}\left\lvert\Delta A_{\mathrm{mhv}}/A_{\mathrm{mhv}}\right\rvert}{(2\pi)^{2} \left\lvert\nabla\sigma\right\rvert^{2}}
=\frac{\lambda_{\Phi}^{2}}{4\pi^{2}}\left\lvert\frac{\Delta A_{\mathrm{mhv}}}{A_{\mathrm{mhv}}}\right\rvert
\simeq\frac{\frac{\lambda_{\Phi}^{2}}{4\pi^{2}}}{L^{2}}=\varepsilon_{\mathrm{ad}}^{2}.
$$

So the quantum potential is suppressed by $\varepsilon_{\mathrm{ad}}^{2}$, which is the statement the article is built on. In the scaled letters the same computation is the comparison of the first bracket with the second in §3.3: orders one and $\varepsilon_{\mathrm{ad}}^{2}$.

### 6.3 The Error, in Radians

The truncated phase equation drops a term of size $\varepsilon_{\mathrm{ad}}^{2}$ times the kinetic scale. To turn that into a phase error, integrate it along a ray of length $L$:

$$
\frac{2\pi \delta S}{h}=\frac{2\pi 1}{h}\int\left\lvert Q\right\rvert dt
=\frac{2\pi 1}{h}\,\varepsilon_{\mathrm{ad}}^{2}\frac{\lvert\vec p\rvert^{2}}{2m}\frac{L}{v}
=\varepsilon_{\mathrm{ad}}^{2}\frac{\lvert\vec p\rvert\,L}{2\frac{h}{2\pi}}
=\frac{\varepsilon_{\mathrm{ad}}^{2}\,2\pi\nu_{\Phi}L}{2}
=\frac{\varepsilon_{\mathrm{ad}}}{2},
$$

using $p=mv$ in the second equality, $p=h\nu_{\Phi}$ in the fourth, and $2\pi\nu_{\Phi}L=1/\varepsilon_{\mathrm{ad}}$ in the last.

So the error is $\varepsilon_{\mathrm{ad}}/2$ radians of phase over the length $L$. The accumulated phase over the same length is $2\pi\nu_{\Phi}L=1/\varepsilon_{\mathrm{ad}}$ radians, so the error is the fraction $\varepsilon_{\mathrm{ad}}^{2}/2$ of it. At $L=1\ \mathrm{nm}$ that fraction is $7.46\times10^{-4}$; §10.4 tabulates it.

There is no other error. The truncation does not disturb $E=-\partial S/\partial t$ or $\vec p=\nabla S$; those are definitions and they hold at every order. It does not disturb the transport equation, which is the next order of an exact statement in the other slot, §7.3.

### 6.4 The Error Is an Operator, Not a Number

The dropped term contains two derivatives of the amplitude, so its value depends on position, on the sign of the curvature, and on the direction. No single number represents it. By contrast, the error of the $\beta$ truncation is the number $2/(\gamma+1)-1$, bounded, of one sign, monotone on $0\le\beta<1$; §4.5.

That contrast is the difference between a limit on an element and a limit on a solution. A reader who asks which limit is better is asking to compare a number with an operator, and the question has no answer until a region and a state are named.

The consequence is that the expansion is not uniform in space. Take one dimension with a Gaussian amplitude, $\chi=e^{-y^{2}/(4\sigma^{2})}$ in scaled units, so that $\varepsilon_{\mathrm{ad}}=1/(2\pi\nu_{\Phi}\sigma)$. Then

$$
\frac{\lambda_{\Phi}^{2}}{4\pi^{2}}\left\lvert\frac{\chi''}{\chi}\right\rvert
=\varepsilon_{\mathrm{ad}}^{2}\left\lvert\frac{y^{2}}{4}-\frac{1}{2}\right\rvert .
$$

| $\left\lvert y\right\rvert$ | $0$ | $1$ | $\sqrt{2}$ | $2$ | $3$ |
|---|---|---|---|---|---|
| the ratio, over $\varepsilon_{\mathrm{ad}}^{2}$ | $0.500$ | $0.250$ | $0$ | $0.500$ | $1.750$ |

The ratio vanishes at $y=\sqrt{2}$, where the Gaussian's curvature changes sign, and grows as $y^{2}$ beyond it. It reaches one at $y\simeq\sqrt{2}/\varepsilon_{\mathrm{ad}}$. So for every $\varepsilon_{\mathrm{ad}}$, no matter how small, there is a radius beyond which the truncated phase equation fails. The expansion is a local statement, and the semiclassical literature needs uniform approximations for exactly this reason.

### 6.5 Caustics

At a caustic $\chi$ diverges, $\varepsilon_{\mathrm{ad}}$ is not small there, and the expansion fails. The transport equation still holds and gives an infinite density; the ray equation still holds and says the rays have crossed. Together they say the ray picture has ended, which is the correct reading. The ansatz assumed a finite slowly varying amplitude, and a caustic is the boundary of that assumption. Replacing the diverging amplitude by an Airy function near the fold is the uniform approximation, and it is outside this article.

### 6.6 Superposition, Which the Limit Refuses

Two plane waves of wave numbers $\nu_{\Phi}$ and $\nu_{\Phi}+\Delta\nu$ are each semiclassical exactly: each has a constant amplitude, so $\varepsilon_{\mathrm{ad}}=0$ for each. Their sum has an envelope of wave number $\Delta\nu$ and an amplitude whose scale is $L\sim1/(2\pi\Delta\nu)$, so its parameter is $\varepsilon_{\mathrm{ad}}\sim1/(2\pi\Delta\nu\,L)\sim1$.

The sum of two exact eikonal states is therefore not an eikonal state:

$$
\lim\left(\tilde{Ξ}_{1}+\tilde{Ξ}_{2}\right)\neq\lim\tilde{Ξ}_{1}+\lim\tilde{Ξ}_{2},
$$

and the difference is the interference term. The limit is not linear and is not defined on a superposition. It is defined on each state separately, and that is enough for a one-particle description but not for the module.

## 7. The Two Equations, and How One Identity Carries Both

This section is the analysis the rest of the article supports. The non-quantum limit is stated as two equations, one for the phase and one for the amplitude. Here is what each is, how the identity produces both, and why one of them is truncated and the other is not.

### 7.1 The Two Equations as They Are Usually Stated

In the corpus's non-relativistic article:

$$
\underbrace{\frac{\partial S}{\partial t}+\frac{\left\lvert\nabla S\right\rvert^{2}}{2m}+V=0}_{\text{phase: Hamilton--Jacobi}},
\qquad
\underbrace{\frac{\partial\rho}{\partial t}+\nabla\cdot\left(\rho\vec v\right)=0,\quad \rho=A_{\mathrm{mhv}}^{2},\quad \vec v=\frac{\nabla S}{m}}_{\text{amplitude: continuity}} .
$$

The first is non-linear, first order, and determines one function. The second is linear, first order, and is solved afterwards, because $\vec v$ in it is the gradient of the solution of the first. That one-way coupling is the shape of every eikonal method, and it survives everything below unchanged.

In this article, from §4.1 and §5.1:

$$
\underbrace{\frac{\left(\partial\theta_{\mathrm{pha}}/\partial t\right)^{2}}{c^{2}}-\left\lvert\nabla\theta_{\mathrm{pha}}\right\rvert^{2}=4\pi^{2}\nu_{m}^{2}}_{\text{phase}},
\qquad
\underbrace{\frac{1}{c^{2}}\frac{\partial}{\partial t}\left(A_{\mathrm{mhv}}^{2}\frac{\partial\theta_{\mathrm{pha}}}{\partial t}\right)-\nabla\cdot\left(A_{\mathrm{mhv}}^{2}\nabla\theta_{\mathrm{pha}}\right)=0}_{\text{amplitude}} .
$$

Same pair, in relativistic letters, with $\rho=A_{\mathrm{mhv}}^{2}$ and $\vec v=c^{2}\vec\pi/\mathcal E$ instead of $\nabla S/m$.

### 7.2 Where Each Equation Sits in the Slots

The identity has two slots, and they are not a convention: a real number plus a purely imaginary number is zero only if both are zero. The table gives the placement.

| what | slot | order | equation | unknown |
|---|---|---|---|---|
| mass shell | real | $\varepsilon_{\mathrm{ad}}^{0}$ | $\left(\partial\theta_{0}/\partial\tau\right)^{2}-\left\lvert\nabla_{y}\theta_{0}\right\rvert^{2}=\mu^{2}$ | $\theta_{0}$, that is the phase |
| sub-leading phase | real | $\varepsilon_{\mathrm{ad}}^{1}$ | $\mathcal{V}\!\cdot\!\partial\theta_{1}=0$ | $\theta_{1}$, frozen along rays |
| transport | imaginary | $\varepsilon_{\mathrm{ad}}^{1}$ | $\frac{\partial}{\partial\tau}\left(\chi_{0}^{2}\frac{\partial\theta_{0}}{\partial\tau}\right)-\nabla_{y}\cdot\left(\chi_{0}^{2}\nabla_{y}\theta_{0}\right)=0$ | $\chi_{0}$, that is the density |
| quantum potential | real | $\varepsilon_{\mathrm{ad}}^{2}$ | $\mathcal{V}\!\cdot\!\partial\theta_{2}=\tfrac{1}{2}B_{0}$ | $\theta_{2}$, the phase correction |

The phase lives in the real slot and the density in the imaginary slot. That is the structural fact the biquaternionic form makes visible: the two equations of the limit are not two postulates about two functions, they are the two slots of one complex equation. The split into slots is arithmetic, and it needs no averaging, no representative choice, and no thermodynamic argument.

### 7.3 The Asymmetry: One Slot Is Truncated, the Other Is Not

Look again at the $\varepsilon_{\mathrm{ad}}$-form:

$$
-\left[\left(\partial\theta/\partial\tau\right)^{2}-\left\lvert\nabla_{y}\theta\right\rvert^{2}-\mu^{2}\right]+\varepsilon_{\mathrm{ad}}^{2}\left[\frac{1}{\chi}\frac{\partial^{2}\chi}{\partial\tau^{2}}-\frac{\Delta_{y}\chi}{\chi}\right]+\,i\,\varepsilon_{\mathrm{ad}}\,\frac{1}{\chi^{2}}\left[\frac{\partial}{\partial\tau}\left(\chi^{2}\frac{\partial\theta}{\partial\tau}\right)-\nabla_{y}\cdot\left(\chi^{2}\nabla_{y}\theta\right)\right]=0 .
$$

The real group has two terms, of orders $\varepsilon_{\mathrm{ad}}^{0}$ and $\varepsilon_{\mathrm{ad}}^{2}$. Setting the second to zero is an approximation with a computable remainder. The imaginary group has one term, multiplied by an explicit $\varepsilon_{\mathrm{ad}}$; since the bracket is zero, the factor is irrelevant to its content and the equation is exact at every order.

So the mass shell is an approximation and the transport equation is not. This looks like an inconsistency and it is three lines of arithmetic:

1. Real equals zero exactly, so the real group is a sum of two terms that cancel. Dropping one leaves a remainder.
2. Imaginary equals zero exactly, and the imaginary group is a single term. It is zero, not small, and there is nothing to drop.
3. The order labels therefore land differently in the two slots: the phase equation appears at $\varepsilon_{\mathrm{ad}}^{0}$ with an $\varepsilon_{\mathrm{ad}}^{2}$ remainder, and the transport equation appears at $\varepsilon_{\mathrm{ad}}^{1}$ with no remainder of its own kind.

The practical consequence: the density statement is more robust than the phase statement. A ray calculation whose phase is slightly wrong still transports its density correctly along the slightly wrong rays. This is why eikonal methods survive well past the point where their phase errors would be worrying.

### 7.4 The Algorithm the Two Slots Encode

In the order the mathematics imposes:

1. Solve the phase equation, $\left(\partial\theta_{0}/\partial\tau\right)^{2}-\lvert\nabla_{y}\theta_{0}\rvert^{2}=\mu^{2}$, on the region. It is a Hamilton–Jacobi equation, so it is solved by a complete integral, with as many constants as coordinates.
2. Read the flow off the gradient of that solution, $\vec v=c^{2}\vec\pi/\mathcal E$. The flow is the characteristic field of step 1, so it is not new information.
3. Transport $\rho=\chi^{2}$ along that flow with the transport equation. Because the equation is linear and first order, this is an integration along each ray, needing one function on the initial surface.

Textbook eikonal methods are this list. The gain from deriving it is that the list is now a consequence of one identity, and the place where an approximation enters is a single term, named, with a known size.

Skipping step 3 gives trajectories without weights: a description of one particle's possible paths, not of a beam. Skipping step 1 is not possible: the transport equation can be solved against any phase, but the density will not be the density of a solution of the wave equation, and the two slots will be inconsistent with the identity they came from.

### 7.5 The Non-Relativistic Reduction of Both

The corpus's other limit article is non-relativistic, so the reduction should be displayed for both equations.

The phase. Separate the rest energy,

$$
S=-mc^{2}t+\sigma,\qquad \theta_{\mathrm{pha}}=-2\pi\nu_{m}c\,t+\frac{2\pi \sigma}{h},
$$

so that $\partial S/\partial t=-mc^{2}+\partial\sigma/\partial t$ and

$$
\left(\partial S/\partial t\right)^{2}=m^{2}c^{4}-2mc^{2}\partial\sigma/\partial t+\left(\partial\sigma/\partial t\right)^{2}.
$$

The mass shell becomes

$$
m^{2}c^{2}-2m\,\partial\sigma/\partial t+\frac{\left(\partial\sigma/\partial t\right)^{2}}{c^{2}}-\left\lvert\nabla\sigma\right\rvert^{2}=m^{2}c^{2},
$$

that is

$$
\partial\sigma/\partial t+\frac{\left\lvert\nabla\sigma\right\rvert^{2}}{2m}=\frac{\left(\partial\sigma/\partial t\right)^{2}}{2mc^{2}} .
$$

The right side is the correction. It is of relative order $\beta^{2}$: $\partial\sigma/\partial t\sim mv^{2}/2$, so the right side is $\sim mv^{4}/(8c^{2})$ against $\lvert\nabla\sigma\rvert^{2}/2m\sim mv^{2}/2$. Dropping it gives the corpus's phase equation, with $V$ absent because no connection field is coupled yet.

The amplitude. In the mechanical letters $\partial\theta_{\mathrm{pha}}/\partial t=-\frac{2\pi E}{h}$, $\nabla\theta_{\mathrm{pha}}=\frac{2\pi \vec p}{h}$, and at leading order in $\beta$, $E\simeq mc^{2}$ and $\vec p\simeq m\vec v$:

$$
\frac{\partial}{\partial t}\left(\rho\,m\right)+\nabla\cdot\left(\rho\,m\vec v\right)=0
\qquad\Longrightarrow\qquad
\frac{\partial\rho}{\partial t}+\nabla\cdot\left(\rho\vec v\right)=0 .
$$

The amplitude equation keeps its form. Its relativistic and non-relativistic versions are the same conservation law written on different currents, which is a further sign that it is structural rather than expanded.

The two truncations are independent. $\beta$ measures a ratio of the element's own coefficients; $\varepsilon_{\mathrm{ad}}$ measures a ratio of the state's two lengths. They commute at leading order and differ at the first correction by a term of order $\beta^{2}\varepsilon_{\mathrm{ad}}^{2}$.

### 7.6 One Identity or Two

One identity, two slots, and the pair is the physics.

The count of objects is worth stating plainly. There is one exact complex identity, §2.5. There are two slots, real and imaginary, §7.2. There are two unknowns, the phase and the density. There is one truncation, in the real slot, §7.3. There is one reparametrisation freedom, at order $\varepsilon_{\mathrm{ad}}^{1}$, which fixes the split of §1.1 order by order and is used to set $\theta_{1}=\chi_{1}=0$.

"Two equations" is the right way to say it because the two slots determine different unknowns and neither determines the other. "One identity" is also right, and stronger, because the two slots are the real and imaginary parts of one complex equality. The coupling between them is not a modelling choice: it is the arithmetic of $\mathbb{C}$. That is the honest claim available here, and it is narrow: not that the corpus derives new physics, but that in this form the two equations of the limit come out of one line, with the truncation isolated in one term whose size is $\varepsilon_{\mathrm{ad}}^{2}$.

## 8. The Connection, and the Lorentz Force

### 8.1 The Symbol of the Covariant Operator

Act on the ansatz with the covariant operator of §1.6. Because the coupling is central and commutes with the units, the derivative multiplies the ansatz by a symbol:

$$
\tilde\nabla_{\mathrm{gco},{\imath}}\left(A_{\mathrm{mhv}}e^{i\theta_{\mathrm{pha}}}\xi\right)
=e^{i\theta_{\mathrm{pha}}}\xi\left(\partial A_{\mathrm{mhv}}/\partial R_{{\imath}}+A_{\mathrm{mhv}}\,i\left(\partial\theta_{\mathrm{pha}}/\partial R_{{\imath}}+\frac{2\pi ϙ}{h}A_{{\imath}}\right)\right).
$$

The bracket is the only new object: the phase gradient, shifted by the charge times the potential, slot by slot. The shift $\frac{2\pi ϙ}{h}A_{{\imath}}$ has the dimension of a wave number and is left in that form, §1.6.

The squared equation is then a statement about the norm of that symbol. Its leading part is the symbol of the operator itself,

$$
\frac{2\pi i}{h}\left(\tilde P_{\Phi}-ϙ\tilde A_{\Phi}\right),
\qquad
\tilde P_{\Phi}=i\frac{E}{c}e_{t}+\vec p,\qquad
\tilde A_{\Phi}=i\frac{\digamma_{\mathrm{pot}}}{c}e_{t}-\vec A ,
$$

where $\tilde A_{\Phi}$ is written with the temporal entry $A_{t}=i\digamma_{\mathrm{pot}}/c$ and the space entries $-\vec A$ because the mechanical combination subtracts the potential. The norm of *Norm and Unitary Conventions* is $\langle\tilde Q\rangle_{\natural}=Q_{t}^{2}+Q_{x}^{2}+Q_{y}^{2}+Q_{z}^{2}$, with no signs, so a temporal coefficient that is imaginary contributes a negative square. That single fact is what puts the minus sign in front of the energy and produces the Minkowski signature from a Euclidean-looking sum.

### 8.2 The Coupled Phase Equation

Compute the norm. From $\tilde P_{\Phi}-ϙ\tilde A_{\Phi}$, the temporal coefficient is $i\left(E/c-ϙ\digamma_{\mathrm{pot}}/c\right)=-i\,\Pi_{t}/c$ with $\Pi_{t}:=\partial S/\partial t+ϙ\digamma_{\mathrm{pot}}$, and the space coefficients are $\pi_{j}:=\partial S/\partial r_{j}-ϙA_{j}$. So

$$
\left\langle\tilde P_{\Phi}-ϙ\tilde A_{\Phi}\right\rangle_{\natural}
=-\frac{\Pi_{t}^{2}}{c^{2}}+\left\lvert\vec\pi\right\rvert^{2}
=-\frac{1}{c^{2}}\left(\partial S/\partial t+ϙ\digamma_{\mathrm{pot}}\right)^{2}+\left\lvert\nabla S-ϙ\vec A\right\rvert^{2}.
$$

The squared equation says that the norm of the symbol $i\left(\tilde P_{\Phi}-ϙ\tilde A_{\Phi}\right)\frac{1}{h}$ equals $\nu_{m}^{2}$. That symbol is a wave number: the $\frac{1}{h}$ is the conversion of §1.6 applied to momenta, and it is what lets a momentum be compared with $\nu_{m}$ at all. Multiplication by the central $i$ flips the sign of the norm, since every squared coefficient changes sign, so

$$
\left\langle\frac{i}{h}\left(\tilde P_{\Phi}-ϙ\tilde A_{\Phi}\right)\right\rangle_{\natural}
=\frac{1}{h^{2}}\left[\frac{\Pi_{t}^{2}}{c^{2}}-\left\lvert\vec\pi\right\rvert^{2}\right]=\nu_{m}^{2}.
$$

This is the mass shell **in wave numbers**, and $h$ is in it for the honest reason: $\Pi_{t}$ and $\vec\pi$ are momenta and $\nu_{m}$ is a reciprocal length, so a unit has to be divided out before the two sides can be equal. Converting back to mechanical letters costs one multiplication by $h^{2}$, and it is done once here and not again:

$$
\boxed{\;\frac{\Pi_{t}^{2}}{c^{2}}-\left\lvert\vec\pi\right\rvert^{2}=m^{2}c^{2}\;}
$$

The right side is $m^{2}c^{2}$ and not $h^{2}\nu_{m}^{2}$: the two are equal by the definition $\nu_{m}=\frac{m\,c}{h}$, so writing $h^{2}\nu_{m}^{2}$ would be a statement about units masquerading as a coefficient. The wave-number form is the one that carries information; the boxed form is the same equation in the units an experiment uses, and the change of units alters nothing but the letter on the right.

Written out on the phase, and then on $\mathcal E$ and $\vec\pi$, the boxed equation is $\left(1/c^{2}\right)\left(\partial S/\partial t+ϙ\digamma_{\mathrm{pot}}\right)^{2}-\left\lvert\nabla S-ϙ\vec A\right\rvert^{2}=m^{2}c^{2}$ and $\mathcal E^{2}/c^{2}-\left\lvert\vec\pi\right\rvert^{2}=m^{2}c^{2}$, with

$$
\Pi_{t}=\partial S/\partial t+ϙ\digamma_{\mathrm{pot}},\qquad \vec\pi=\nabla S-ϙ\vec A,\qquad \mathcal E:=-\Pi_{t}=E-ϙ\digamma_{\mathrm{pot}} .
$$

This is the mass shell written on the mechanical rather than the canonical variables, and that is the content of the section: the canonical momentum is what the phase gives, the mechanical momentum is what the force acts on.

The signs check in one line: $\Pi_{t}=-E+ϙ\digamma_{\mathrm{pot}}=-\mathcal E$, so $\vec v=-c^{2}\vec\pi/\Pi_{t}=c^{2}\vec\pi/\mathcal E$.

The amplitude equation, coupled, is §5.4: $\frac{\partial}{\partial t}\left(\rho\mathcal E/c^{2}\right)+\nabla\cdot\left(\rho\vec\pi\right)=0$.

### 8.3 Local Invariance Forces the Pairing

| convention | $S\mapsto$ | $\digamma_{\mathrm{pot}}\mapsto$ | $\vec A\mapsto$ | invariant pair |
|---|---|---|---|---|
| as computed | $S-ϙ\chi$ | $\digamma_{\mathrm{pot}}-\partial\chi/\partial t$ | $\vec A+\nabla\chi$ | $\left(\partial S/\partial t-ϙ\digamma_{\mathrm{pot}}\right)$, $\left(\nabla S+ϙ\vec A\right)$ |
| after $-ϙ\toϙ$ | $S-ϙ\chi$ | $\digamma_{\mathrm{pot}}+\partial\chi/\partial t$ | $\vec A-\nabla\chi$ | $\left(\partial S/\partial t+ϙ\digamma_{\mathrm{pot}}\right)$, $\left(\nabla S-ϙ\vec A\right)$ |

The relative sign is not free. In either row the two shifts must have opposite signs so that one representative function cancels both. The alternative, with both shifts the same sign, fails by $-2ϙ\,\partial\chi/\partial R_{{\imath}}$ and is not a symmetry. Which row is used is free, and it is the sign convention for the charge.

The published article computes the first row and then writes $-ϙ$ for $ϙ$ so that the kinetic momentum has ordinary sign. This article follows it and uses the second row. A reader comparing an intermediate display carrying $\digamma_{\mathrm{pot}}$ with a final one carrying $-\digamma_{\mathrm{pot}}$ has met this relabelling, not an error.

The connection pairing is therefore fixed by the potential's four-vector structure, and the coupled mass shell of §8.2 is its consequence.

### 8.4 The Lorentz Force

Start from the coupled mass shell, which is the order-zero equation with the potentials in:

$$
\frac{\Pi_{t}^{2}}{c^{2}}-\sum_{j}\pi_{j}^{2}=m^{2}c^{2}.
$$

Step 1. Differentiate with respect to the coordinate $r_{i}$. The coefficients are constant, so

$$
\frac{2\Pi_{t}}{c^{2}}\partial\Pi_{t}/\partial r_{i}-2\sum_{j}\pi_{j}\partial\pi_{j}/\partial r_{i}=0
\qquad\Longrightarrow\qquad
\frac{\Pi_{t}}{c^{2}}\partial\Pi_{t}/\partial r_{i}=\sum_{j}\pi_{j}\partial\pi_{j}/\partial r_{i}.
$$

Step 2. Write the two derivatives out: $\partial\Pi_{t}/\partial r_{i}=\partial^{2}S/\partial r_{i}\partial t+ϙ\partial\digamma_{\mathrm{pot}}/\partial r_{i}$ and $\partial\pi_{j}/\partial r_{i}=\partial^{2}S/\partial r_{i}\partial r_{j}-ϙ\partial A_{j}/\partial r_{i}$.

Step 3. Replace the mixed derivatives of $S$ by derivatives of $\vec\pi$. From $\pi_{i}=\partial S/\partial r_{i}-ϙA_{i}$,

$$
\partial\pi_{i}/\partial t=\partial^{2}S/\partial t\partial r_{i}-ϙ\partial A_{i}/\partial t
\;\Longrightarrow\;
\partial^{2}S/\partial r_{i}\partial t=\partial\pi_{i}/\partial t+ϙ\partial A_{i}/\partial t,
$$

and from $\pi_{j}=\partial S/\partial r_{j}-ϙA_{j}$, differentiated with respect to $r_{i}$ and using $\partial^{2}S/\partial r_{i}\partial r_{j}=\partial^{2}S/\partial r_{j}\partial r_{i}$,

$$
\partial\pi_{j}/\partial r_{i}=\partial\pi_{i}/\partial r_{j}+ϙ\partial A_{i}/\partial r_{j}-ϙ\partial A_{j}/\partial r_{i}.
$$

The equality of the mixed derivatives is the first cancellation: it removes the second derivatives of the phase, and it holds because $\nabla S$ is a gradient.

Step 4. Substitute into step 1:

$$
\frac{\Pi_{t}}{c^{2}}\left(\partial\pi_{i}/\partial t+ϙ\partial A_{i}/\partial t+ϙ\partial\digamma_{\mathrm{pot}}/\partial r_{i}\right)
=\sum_{j}\pi_{j}\partial\pi_{i}/\partial r_{j}+ϙ\sum_{j}\pi_{j}\left(\partial A_{i}/\partial r_{j}-\partial A_{j}/\partial r_{i}\right).
$$

Step 5. Use the flow. Since $\Pi_{t}=-\mathcal E=-\gamma mc^{2}$ and $\pi_{j}=\gamma mv_{j}$,

$$
\frac{c^{2}}{\Pi_{t}}\pi_{j}=-v_{j}
\qquad\Longrightarrow\qquad
\sum_{j}\pi_{j}\partial\pi_{i}/\partial r_{j}=-\frac{\Pi_{t}}{c^{2}}\sum_{j}v_{j}\partial\pi_{i}/\partial r_{j}.
$$

This is the second cancellation, and the only place where the velocity enters. Without it one has a relation among fields, not an equation of motion.

Step 6. Divide by $\Pi_{t}/c^{2}$ and use the same flow relation in the last term:

$$
\partial\pi_{i}/\partial t+ϙ\partial A_{i}/\partial t+ϙ\partial\digamma_{\mathrm{pot}}/\partial r_{i}
=-\sum_{j}v_{j}\partial\pi_{i}/\partial r_{j}-ϙ\sum_{j}v_{j}\left(\partial A_{i}/\partial r_{j}-\partial A_{j}/\partial r_{i}\right).
$$

Step 7. Identify the cross product. With $B_{k}=\sum_{l,m}\varepsilon_{klm}\partial A_{m}/\partial r_{l}$ and $\sum_{k}\varepsilon_{ijk}\varepsilon_{klm}=\delta_{il}\delta_{jm}-\delta_{im}\delta_{jl}$,

$$
\left(\vec v\times\vec B\right)_{i}=\sum_{j,k}\varepsilon_{ijk}v_{j}B_{k}
=\sum_{j,l,m}\varepsilon_{ijk}\varepsilon_{klm}v_{j}\frac{\partial A_{m}}{\partial r_{l}}
=\sum_{j}v_{j}\left(\frac{\partial A_{j}}{\partial r_{i}}-\frac{\partial A_{i}}{\partial r_{j}}\right)
=-\sum_{j}v_{j}\left(\frac{\partial A_{i}}{\partial r_{j}}-\frac{\partial A_{j}}{\partial r_{i}}\right).
$$

Step 8. Collect. The left side plus the first term of the right side is the material derivative, and the remaining potential terms are $ϙ\left(-\partial\digamma_{\mathrm{pot}}/\partial r_{i}-\partial A_{i}/\partial t\right)=ϙE_{i}$ with $\vec E=-\nabla\digamma_{\mathrm{pot}}-\partial\vec A/\partial t$:

$$
\boxed{\;\frac{d\vec\pi}{dt}=ϙ\left(\vec E+\vec v\times\vec B\right),\qquad \vec\pi=\gamma m\vec v\;}
$$

Two cancellations, both named, and nothing else. No spin, no approximation beyond the truncation already made in the phase equation, and no use of the amplitude equation at all. The force follows from order zero alone: **this is the answer to whether the Lorentz force is in the identity, and it is yes, in the first bracket.**

The error is inherited from the phase equation, so the force holds to relative accuracy $\varepsilon_{\mathrm{ad}}^{2}$. The $\beta$ limit is not taken: $\vec\pi=\gamma m\vec v$ is relativistic, and the Newtonian force needs the second truncation of §4.5.

### 8.5 What the Force Is and Is Not

It is exact given the phase equation, and the phase equation holds to order $\varepsilon_{\mathrm{ad}}^{2}$.

It is a statement about $\vec\pi$, not about $\nabla S$. Writing $\vec p$ on the left loses $ϙ\vec A$ and produces a spurious $ϙ\partial\vec A/\partial t$; that is the standard sign error.

It is not a force on a spin. The magnetic moment, the Thomas precession and $g=2$ are not here and cannot be: the equation is the square of a central operator, §9.1.

It is not the Newtonian force. $m\ddot{\vec r}=ϙ\left(\vec E+\vec v\times\vec B\right)$ needs $\vec\pi\to m\vec v$, §4.5.

## 9. What the Identity Does Not Contain

### 9.1 Spin and Chirality

$\Box$ is scalar and $A_{\mathrm{mhv}}$, $\theta_{\mathrm{pha}}$ are central, so the identity involves no unit but $e_{t}$. Write the spinor as $\xi=\sum_{{\imath}}s_{{\imath}}e_{{\imath}}$. The identity holds for every choice of the four coefficients, because $\xi$ cancelled in §2.2 and no line of §2.3 to §2.5 ever touched it. So order zero does not select a polarisation, does not rotate one, and does not see one. This is exact, not approximate.

**The reason, in one line.** What multiplies the wave at leading order is $i\tilde\Upsilon_{\Phi}$, and the mass shell is the statement that its norm is a scalar, $\left\langle\tilde\Upsilon_{\Phi}\right\rangle_{\natural}=-\nu_{m}^{2}$ (§4.2). A central scalar commutes with every element, so it cannot act on $\xi$: there is nothing for the spin to couple to in a display whose every factor is central. The spin is therefore an order-$\varepsilon_{\mathrm{ad}}$ effect by construction, not by neglect.

**Where the spin actually is.** Two places, both outside this identity.

In the unsquared pair,

$$
\tilde\nabla\tilde{Ξ}_{\mathrm{sp},R}=2\pi\nu_{m}\tilde{Ξ}_{\mathrm{sp},L},\qquad
\tilde\nabla^{\natural}\tilde{Ξ}_{\mathrm{sp},L}=2\pi\nu_{m}\tilde{Ξ}_{\mathrm{sp},R},
$$

the leading order relates the halves by an invertible momentum-dependent map, $i\tilde\Upsilon_{\Phi}\xi_{R}=2\pi\nu_{m}\xi_{L}$, which acts on the spinor index and is where the chirality lives. Squaring it away is the trade of §2.1.

In the covariant square of §1.6, the two orderings of the components stop commuting, and the failure is exactly the curvature term: $\tilde\nabla_{\mathrm{gco}}^{\natural}\tilde\nabla_{\mathrm{gco}}=\sum_{{\imath}}\left(\tilde\nabla_{\mathrm{gco},{\imath}}\right)^{2}+\frac{2\pi i\,ϙ}{h}\tilde F$. The identity of §2.5 is the square of the *free* gradient with the potentials promoted into the phase gradient, so it carries the coupling linearly and the commutator does not arise in it at all. That is why $\tilde F$ is declared absent in §1.6 and why the spin cannot be recovered here: the term that carries it is a term of the operator that this article never squares.

What is lost, itemised: the magnetic moment and the value of $g$; the Thomas precession; the spin transport equation along a ray; precession in a curved background. The companion locates the first of them at order one, as $-\frac{ϙ}{m}\sum_{k\in\{x,y,z\}}\tilde S_{\Psi,k}B_k$, which is $g=2$; this article does not reproduce it, and a reader who tries to obtain it from the identity of §2.5 will produce a term with no coefficient to fix it.

### 9.2 The Sign of the Energy

$\left(\partial\theta_{\mathrm{pha}}/\partial t\right)^{2}$ cannot distinguish $E$ from $-E$, so the identity describes both signs on the same footing and says nothing about which is the particle. The pair's two lines are not symmetric under that flip; the square is. The antiparticle content is in the pair, and any statement about pair creation is outside this article.

### 9.3 The Charge

$ϙ$ enters only where it is inserted, through the covariant derivative of §1.6. The identity does not determine it, quantise it, or relate it to anything. It can describe a particle of any charge, including zero, and the Lorentz force of §8.4 carries $ϙ$ as a parameter. The identity is a kinematic statement about a charged particle, not a theory of charge.

### 9.4 The Curvature Coupling $\tilde F$

Making local the squared operator adds a term, §1.6. The $\tilde F$ term is the second-order spin coupling and it is absent here, because the identity is the square of the free gradient with the potentials inserted on the phase. A reader who wants spin-orbit coupling must work from the local square; the coefficient is fixed by the corpus's convention for $\tilde F$.

### 9.5 No State

A ray is a congruence of curves and a density is a function on them. Neither is an element of the module. So the limit has no image object, and "the classical limit of $\tilde{Ξ}_{\mathrm{sp}}$" is not defined as an element. What is defined is the pair $\left(\theta_{\mathrm{pha}},A_{\mathrm{mhv}}\right)$, which is a section of the ansatz and not a state.

The corpus's reading of the divide is a count of partitions: two projective measurements make a case quantum, one makes it classical. A superposition of two rays is one excitation across two modes, so two partitions; a single ray is one partition carrying the excitation with no second to sort. The limit destroys the two-partition cases, §6.6, and leaves the one-partition ones. That is the precise sense in which the limit is non-quantum: not that wave phenomena disappear, but that the second partition has nowhere to live.

The mathematics alone does not settle the question, and the article does not pretend otherwise: classical optics performs the same passage from a wave to a ray, and nobody calls classical optics quantum mechanics before the passage. The mathematics says "short wavelength". The count says "one partition". The corpus's claim is the second, and the identity is what makes the first available.

### 9.6 Table of the Omissions

| object | in the pair? | in the square? | where it appears | recoverable here? |
|---|---|---|---|---|
| mass shell | yes | yes | real slot, order zero | yes |
| flow and Lorentz force | yes | yes | real slot, order zero | yes |
| density and transport | yes | yes | imaginary slot, order one | yes |
| quantum potential | yes | yes | real slot, order two | yes |
| chirality, $g=2$ | yes | no | the pair's leading map | no |
| sign of $E$ | yes | no | the pair | no |
| curvature coupling $\tilde F$ | yes | only if made local before squaring | the local square | no |
| the value of $ϙ$ | input | input | the covariant derivative | no |
| a state | no | no | nowhere | no |

## 10. The Numbers

### 10.1 The Four Numbers

For an electron at $\beta=0.01$, with $m=9.109\,383\,7015\times10^{-31}\ \mathrm{kg}$, $c=2.997\,924\,58\times10^{8}\ \mathrm{m\,s^{-1}}$ and $h=6.626\,070\,9.11\times10^{-14}\ \mathrm{eV\,s}$:

| number | definition | value | what it fixes |
|---|---|---|---|
| $\nu_{m}$ | $\frac{m\,c}{h}$ | $4.121\,484\times10^{11}\ \mathrm{m^{-1}}$ | the mass term, the range of the pair |
| $\lambda_{m}$ | $\frac{1}{\nu_{m}}$ | $2.426\,310\ \mathrm{pm}$ | the Compton wavelength, one turn of the rest-frame phase |
| $\frac{\lambda_{m}}{2\pi}$ | $\frac{1}{2\pi\nu_{m}}$ | $386.159\ \mathrm{fm}$ | the one-particle length, the length of one radian |
| $\nu_{\Phi}$ | $\gamma\beta\nu_{m}$ | $4.121\,691\times10^{9}\ \mathrm{m^{-1}}$ | the phase wave number of the ray |
| $\lambda_{\Phi}$ | $\frac{1}{\nu_{\Phi}}$ | $242.619\ \mathrm{pm}$ | the ray's wavelength, one turn of its phase |
| $\frac{\lambda_{\Phi}}{2\pi}$ | $\frac{1}{2\pi\nu_{\Phi}}$ | $38.614\ \mathrm{pm}$ | the length of one radian of the phase |
| $\gamma$ | $1/\sqrt{1-\beta^{2}}$ | $1.000\,050\,003\,75$ | the boost factor |
| $\mu$ | $\nu_{m}/\nu_{\Phi}=1/(\gamma\beta)$ | $99.995$ | the shape of the state |

$\mu^{2}=9999.000$. The two wavelengths differ by $\mu$: $\lambda_{\Phi}=\mu\lambda_{m}$, and the ratio is what separates the classicality length from the one-particle length.

### 10.2 Order Zero, Numerically

On shell, with $\beta=0.01$,

$$
\frac{1}{\beta^{2}}-1-\frac{1}{\gamma^{2}\beta^{2}}=10\,000-1-9999=0 .
$$

The computed residual is $1.6\times10^{-27}$, which is round-off at thirty digits. The identity is exact: $1/\beta^{2}-1=\left(1-\beta^{2}\right)/\beta^{2}=1/(\gamma^{2}\beta^{2})$.

### 10.3 The Parameter on Both Sides of the Boundary

The boundary is at $L=\frac{\lambda_{\Phi}}{2\pi}=38.614\ \mathrm{pm}$.

| $L$ | $\varepsilon_{\mathrm{ad}}=\frac{\lambda_{\Phi}}{2\pi L}$ | $\varepsilon_{\mathrm{ad}}^{2}$ | $\frac{\lambda_{m}}{2\pi L}$ | verdict |
|---|---|---|---|---|
| $1\ \mathrm{pm}$ | $38.614$ | $1.491\times10^{3}$ | $0.386$ | $\varepsilon_{\mathrm{ad}}\gg1$: no ray picture, the expansion fails |
| $38.614\ \mathrm{pm}$ | $1.000$ | $1.000$ | $1.00\times10^{-2}$ | the boundary |
| $1\ \mathrm{nm}$ | $3.8614\times10^{-2}$ | $1.491\times10^{-3}$ | $3.862\times10^{-4}$ | $\varepsilon_{\mathrm{ad}}\ll1$: holds, dropped term at $1.5\times10^{-3}$ of the scale |
| $1\ \mathrm{\mu m}$ | $3.8614\times10^{-5}$ | $1.491\times10^{-9}$ | $3.862\times10^{-7}$ | holds comfortably |
| $52.9\ \mathrm{pm}$ (the Bohr radius) | $0.7299$ | $0.5328$ | $7.30\times10^{-3}$ | borderline: $\varepsilon_{\mathrm{ad}}^{2}$ is not small, the limit is failing |

The $\frac{\lambda_{m}}{2\pi L}$ row is $\mu$ times smaller than the $\varepsilon_{\mathrm{ad}}$ row, at every length, because $\lambda_{\Phi}=\mu\lambda_{m}$. That ratio is why the two must not be used interchangeably: taking $\frac{\lambda_{m}}{2\pi L}$ as the classicality parameter puts the boundary at $386\ \mathrm{fm}$ instead of $38.6\ \mathrm{pm}$, two and a half orders of magnitude too small, and declares the limit dead for atoms when it is merely marginal. The two columns are two lengths in the end, which is the point: the classicality parameter is one radian of the phase over $L$, not one radian of the mass over $L$.

The atomic row is the honest one. At $\beta=0.01$ an atomic wave function has $\varepsilon_{\mathrm{ad}}=0.73$, so $\varepsilon_{\mathrm{ad}}^{2}=0.53$ and the quantum potential is not a correction. At $\beta=0.5$ the same wave function has $\frac{\lambda_{\Phi}}{2\pi}=0.669\ \mathrm{pm}$ and $\varepsilon_{\mathrm{ad}}=1.26\times10^{-2}$, so $\varepsilon_{\mathrm{ad}}^{2}=1.6\times10^{-4}$ and the limit holds. Both statements are about the state, not about the size of the system.

### 10.4 The Error in Radians

The relative phase error is $\varepsilon_{\mathrm{ad}}^{2}/2$, §6.3:

| $L$ | $\varepsilon_{\mathrm{ad}}^{2}/2$ | reading |
|---|---|---|
| $1\ \mathrm{nm}$ | $7.46\times10^{-4}$ | less than a milliradian per radian |
| $1\ \mathrm{\mu m}$ | $7.46\times10^{-10}$ | unmeasurable |
| $52.9\ \mathrm{pm}$ | $0.266$ | a quarter radian per radian: the limit has failed |

### 10.5 The Macroscopic End

The Earth in its orbit has $\left\lvert\vec p\right\rvert=1.78\times10^{29}\ \mathrm{kg\,m\,s^{-1}}$, so $\nu_{\Phi}=2.6865\times10^{62}\ \mathrm{m^{-1}}$, and over $L=1\ \mathrm{AU}=1.496\times10^{11}\ \mathrm{m}$ the parameter is $\varepsilon_{\mathrm{ad}}=4.0\times10^{-75}$.

The limit is true and empty there. The length of one radian of the phase, $\frac{\lambda_{\Phi}}{2\pi}$, reaches the Planck length at $\left\lvert\vec p\right\rvert=6.52\ \mathrm{kg\,m\,s^{-1}}$, beyond which the criterion holds where the model cannot resolve. A limit that holds everywhere the model fails is not evidence for the model.

## 11. What Was Checked

### 11.1 Method

The identity of §2.5 was verified on a scalar reduction in one time and one space dimension, with $A_{\mathrm{mhv}}$ and $\theta_{\mathrm{pha}}$ arbitrary real functions. That is sufficient for the four-component statement, because every unit in the identity is $e_{t}$ and $\Box$ is central: the components separate and the scalar check applies to each.

The $\varepsilon_{\mathrm{ad}}$-form of §3.3 was verified as an identity in the scaled variables, by applying $\partial/\partial t=(c/L)\partial/\partial\tau$ and $\nabla=(1/L)\nabla_{y}$ to $\theta_{\mathrm{pha}}=\theta/\varepsilon_{\mathrm{ad}}$ and $A_{\mathrm{mhv}}=\chi$.

The order coefficients were verified by expanding both fields to $\varepsilon_{\mathrm{ad}}^{2}$ and collecting, with each derivative treated as an independent real variable at a point.

The Lorentz force was verified in two ways, and the distinction between them matters.

First, as an identity **conditional on the eikonal**:

$$
\frac{\Pi_{t}}{c^{2}}\partial\Pi_{t}/\partial r_{i}-\sum_{j}\pi_{j}\partial\pi_{j}/\partial r_{i}=\frac{\Pi_{t}}{c^{2}}\left[\frac{d\pi_{i}}{dt}-ϙ\left(\vec E+\vec v\times\vec B\right)_{i}\right]
$$

holds for arbitrary $S$, $\digamma_{\mathrm{pot}}$, $\vec A$ with $\vec v=-c^{2}\vec\pi/\Pi_{t}$, $E_{i}=-\partial\digamma_{\mathrm{pot}}/\partial r_{i}-\partial A_{i}/\partial t$ and $B_{k}=\sum_{l,m}\varepsilon_{klm}\partial A_{m}/\partial r_{l}$. The left side is half the gradient of the eikonal defect, so the display holds wherever that defect vanishes. It does *not* hold off shell, and no display in §8 claims that it does.

Second, on two explicit on-shell families, after checking that the defect vanishes on each. One is a uniform magnetic field, $\vec B=B\vec u_z$, $\digamma_{\mathrm{pot}}=0$, $\vec A=Bx\,\vec u_y$, $S=-Et+p_{z}z+\sigma\left(x\right)$ with $\sigma^{\prime\,2}=E^{2}/c^{2}-\left(p_{z}-ϙBx\right)^{2}-m^{2}c^{2}$. The other has both fields, $\digamma_{\mathrm{pot}}=-E_{0}x$, $\vec A=Bx\,\vec u_y$, $S=-Et+p_{z}z+\sigma\left(x\right)$ with $\sigma^{\prime\,2}=\left(E+ϙE_{0}x\right)^{2}/c^{2}-\left(p_{z}-ϙBx\right)^{2}-m^{2}c^{2}$. On both, all three components of the force identity vanish identically in $x$ once the derivative of $\sigma$ is substituted.

**Why the conditional form is the honest one.** A reader who evaluates the force identity at a random point of momentum space, without imposing the eikonal there, finds a nonzero residual and has tested nothing: the defect is not zero at that point, so the hypothesis is absent and the identity has no claim to make.

Numbers use thirty-digit arithmetic.

### 11.2 The Table

| # | claim | method | residual |
|---|---|---|---|
| 1 | the parent identity equals $-\left(\Box\tilde{Ξ}_{\mathrm{sp}}/\tilde{Ξ}_{\mathrm{sp}}-4\pi^{2}\nu_{m}^{2}\right)$ | symbolic, arbitrary real $\theta_{\mathrm{pha}}$ and $A_{\mathrm{mhv}}$ | $0$ |
| 2 | the third bracket is $\left(1/A_{\mathrm{mhv}}^{2}\right)\frac{1}{c^{2}}\frac{\partial}{\partial t}\left(A_{\mathrm{mhv}}^{2}\frac{\partial\theta_{\mathrm{pha}}}{\partial t}\right)-\nabla\cdot\left(A_{\mathrm{mhv}}^{2}\nabla\theta_{\mathrm{pha}}\right)$ | product rule, no assumption | $0$ |
| 3 | the real group equals $-\frac{h^{2}}{4\pi^{2}}\Box A_{\mathrm{mhv}}/A_{\mathrm{mhv}}$ after $\theta_{\mathrm{pha}}=\frac{2\pi S}{h}$ | substitution, term by term | $0$ |
| 4 | the $\varepsilon_{\mathrm{ad}}$-form of §3.3 | chain rule with $\theta_{\mathrm{pha}}=\theta/\varepsilon_{\mathrm{ad}}$, $A_{\mathrm{mhv}}=\chi$ | $0$ |
| 5 | order $\varepsilon_{\mathrm{ad}}^{0}$ coefficient is $-\left[\left(\partial\theta_{0}/\partial\tau\right)^{2}-\lvert\nabla_{y}\theta_{0}\rvert^{2}-\mu^{2}\right]$ | series in $\varepsilon_{\mathrm{ad}}$ | $0$ |
| 6 | order $\varepsilon_{\mathrm{ad}}^{1}$ real coefficient is $-2\,\mathcal{V}\!\cdot\!\partial\theta_{1}$ | series in $\varepsilon_{\mathrm{ad}}$ | $0$ |
| 7 | order $\varepsilon_{\mathrm{ad}}^{1}$ imaginary coefficient is $C_{0}$ | series in $\varepsilon_{\mathrm{ad}}$ | $0$ |
| 8 | order $\varepsilon_{\mathrm{ad}}^{2}$ real coefficient is $A_{2}+B_{0}$ | series in $\varepsilon_{\mathrm{ad}}$ | $0$ |
| 9 | $\tilde\nabla^{\natural}\tilde\nabla=-\partial^{2}/\partial t^{2}/c^{2}+\Delta$ | symbolic, four arbitrary functions | $0$ |
| 10 | the Lorentz identity of §11.1, conditional on the eikonal | symbolic, three components, arbitrary $S$, $\digamma_{\mathrm{pot}}$, $\vec A$ | $0,0,0$ |
| 11 | $\left(\Pi_{t},\vec\pi\right)$ is locally invariant | one representative function, direct substitution | $0$ |
| 12 | $2\left(\gamma-1\right)/\left(\gamma^{2}\beta^{2}\right)=2/\left(\gamma+1\right)$ | algebra, thirty digits | $0$ |
| 13 | the numbers of §10 | thirty digits | as tabulated |
| 14 | the Gaussian ratios of §6.4 | closed form, substitution at the five tabulated points | as tabulated |
| 15 | the force of §8.4 on a uniform-$\vec B$ on-shell family | substitution of $\sigma^{\prime}$, three components, symbolic in $x$ | $0,0,0$ |
| 16 | the force of §8.4 with $\vec E$ and $\vec B$ both present | same, with $\digamma_{\mathrm{pot}}=-E_{0}x$ | $0,0,0$ |

Check 1 is the one that matters, and check 4 is the one that makes the expansion legitimate. A reader who wants to audit one line should audit §2.4, then §2.5, then §3.3.

### 11.3 What Was Not Checked

The spin statement of §9.1 was not derived here; it is an argument from the centrality of the equation, and it is exact in the sense that no unit other than $e_{t}$ appears. The curvature coupling of §9.4 was not computed. The $g$ value, the Thomas precession and the spin transport equation were not obtained, and §9.1 says why they cannot be. The uniform approximation near a caustic, §6.5, was not constructed.

## 12. Summary

**One identity.** The equation of §2.5 is the exact, untruncated, $\frac{h}{2\pi}$-free content of the Dirac square of the chiral pair on the polar decomposition of the field. Every bracket is an inverse length squared, so the three are commensurable and the identity needs no prefactor.

**One parameter.** $\varepsilon_{\mathrm{ad}}=1/(2\pi\nu_{\Phi}L)=\frac{h}{2\pi pL}$, the length of one radian of the phase over the amplitude's length. The non-quantum limit is $\varepsilon_{\mathrm{ad}}\to0$, that is $L\gg\frac{\lambda_{\Phi}}{2\pi}$. The regime $\varepsilon_{\mathrm{ad}}\gg1$ is the opposite one, where the amplitude varies faster than the phase and no ray picture exists, §1.4.

**Three orders.** Order $\varepsilon_{\mathrm{ad}}^{0}$ is the mass shell, which is the right triangle $\nu_{t}^{\prime\,2}=\nu_{\Phi}^{2}+\nu_{m}^{2}$ and the Hamilton–Jacobi equation of $H=c\sqrt{\lvert\vec p\rvert^{2}+m^{2}c^{2}}$. Order $\varepsilon_{\mathrm{ad}}^{1}$ carries two statements: the sub-leading phase is frozen along the rays, and the density obeys the transport equation. Order $\varepsilon_{\mathrm{ad}}^{2}$ is the quantum potential, which drives the first phase correction.

**Two slots.** The phase lives in the real slot and the density in the imaginary slot, and the split is arithmetic: a real number and a purely imaginary number cannot cancel each other. That is why one identity carries both equations of the limit, and why no averaging or representative choice is needed to separate them.

**One truncation.** Only the real slot is truncated, and only at one place: the source is set to zero to obtain the mass shell. The remainder is $\varepsilon_{\mathrm{ad}}^{2}$ times the curvature ratio of the amplitude, which is $\varepsilon_{\mathrm{ad}}^{2}/2$ in radians of phase error accumulated over the region.

**What is delivered.** The mass shell; $E=-\partial S/\partial t$ and $\vec p=\nabla S$; the flow $\vec v=c^{2}\vec\pi/\mathcal E$; the Lorentz force $\frac{d\vec\pi}{dt}=ϙ\left(\vec E+\vec v\times\vec B\right)$ from two named cancellations; the transport equation $\frac{\partial}{\partial t}\left(\rho\gamma\right)+\nabla\cdot\left(\rho\gamma\vec v\right)=0$; an amplitude $\propto1/\sqrt{\gamma v}$; and the quantum potential as the measure of the limit's own failure.

**What is not delivered.** Spin, chirality, $g=2$, the sign of the energy, the curvature coupling, the value of the charge, and a state. The first four are lost when the chiral pair is squared; the last is lost by the limit itself.

## Summary of Notation

| symbol | what it is | dimension | where defined |
|---|---|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra, $e_{t}=1$, $\vec e_k^{2}=-e_{t}$ | — | §1.1 |
| $\tilde{Ξ}_{\mathrm{sp}}$ | the Dirac field, an element of $\mathbb{B}$ | — | §1.1 |
| $A_{\mathrm{mhv}}$ | the amplitude, real, positive, central | that of $\tilde{Ξ}_{\mathrm{sp}}$ | §1.1 |
| $\theta_{\mathrm{pha}}=\frac{2\pi S}{h}$ | the phase in radians | none | §1.1 |
| $\xi$ | the spinor, an element taken locally constant | that of $\tilde{Ξ}_{\mathrm{sp}}$ | §1.1 |
| $\nu_{m}=\frac{m\,c}{h}$ | the mass wave number | $\mathrm{L}^{-1}$ | §1.2 |
| $\nu_{t}^{\prime}=\frac{E}{h\,c}$ | the temporal wave number | $\mathrm{L}^{-1}$ | §1.2 |
| $\vec\nu_{\Phi}=\frac{\vec p}{h}$, $\nu_{\Phi}$ | the momentum wave number and its modulus | $\mathrm{L}^{-1}$ | §1.2 |
| $\mu=\nu_{m}/\nu_{\Phi}=1/(\gamma\beta)$ | the shape of the state | none | §1.2 |
| $\beta$, $\gamma$ | speed over $c$, and its boost factor | none | §1.2 |
| $\lambda_{\Phi}=\frac{1}{\nu_{\Phi}}$, $\lambda_{m}=\frac{1}{\nu_{m}}$ | the two wavelengths | $\mathrm{L}$ | §1.3 |
| $\frac{\lambda_{\Phi}}{2\pi}$, $\frac{\lambda_{m}}{2\pi}$ | the length of one radian of the phase and of the mass | $\mathrm{L}$ | §1.3 |
| $L$ | the amplitude's length, from the state | $\mathrm{L}$ | §1.3 |
| $\varepsilon_{\mathrm{ad}}=\frac{\lambda_{\Phi}}{2\pi L}=1/(2\pi\nu_{\Phi}L)$ | the parameter of the limit | none | §1.3 |
| $\tau=ct/L$, $y=\vec r/L$ | the scaled coordinates | none | §3.2 |
| $\theta=\varepsilon_{\mathrm{ad}}\theta_{\mathrm{pha}}$, $\chi=A_{\mathrm{mhv}}$ | the scaled phase and the scaled amplitude | none | §3.2 |
| $\theta_{n}$, $\chi_{n}$ | the coefficients of the expansion | none | §3.5 |
| $\mathcal{V}=\left(q_{\tau},-q_{y}\right)$ | the characteristic direction of order zero | none | §3.5 |
| $\mathcal{V}\!\cdot\!\partial$ | the derivative along a ray | none | §3.5 |
| $\Box=-\partial^{2}/\partial t^{2}/c^{2}+\Delta$; $\Box_{y}=-\partial^{2}/\partial\tau^{2}+\Delta_{y}$ | the d'Alembertians, physical and scaled | $\mathrm{L}^{-2}$, none | §1.5, §3.8 |
| $\tilde\nabla_{\mathrm{gco},{\imath}}$ | the locally covariant derivative | $\mathrm{L}^{-1}$ | §1.6 |
| $ϙ$ | the charge of the field acted on | $\mathrm{Q}$ | §1.6 |
| $A_{t}=i\digamma_{\mathrm{pot}}/c$, $\vec A$ | the connection entries | — | §1.6 |
| $E=-\partial S/\partial t$, $\vec p=\nabla S$ | the canonical energy and momentum | — | §4.2 |
| $\tilde\Upsilon_{\Phi}=i\nu_{t}^{\prime}e_{t}+\vec\nu_{\Phi}$ | the wave-number element | $\mathrm{L}^{-1}$ | §4.2 |
| $\Pi_{t}=\partial S/\partial t+ϙ\digamma_{\mathrm{pot}}$ | the canonical temporal entry | — | §8.2 |
| $\vec\pi=\nabla S-ϙ\vec A$ | the mechanical momentum | — | §8.2 |
| $\mathcal E=-\Pi_{t}=E-ϙ\digamma_{\mathrm{pot}}$ | the kinetic energy | — | §8.2 |
| $\rho=A_{\mathrm{mhv}}^{2}=\chi^{2}$ | the density | — | §5.1 |
| $u_{{\imath}}=\gamma\left(c,-\vec v\right)$ | the four-velocity, all indices low | — | §5.2 |
| $Q=-\frac{h^{2}}{4\pi^{2}}\Delta A_{\mathrm{mhv}}/(2m\,A_{\mathrm{mhv}})$ | the quantum potential | — | §6.2 |
| $B_{0}=-\Box_{y}\chi_{0}/\chi_{0}$ | the source at order $\varepsilon_{\mathrm{ad}}^{2}$ | none | §3.8 |

## Further Reading

- Michael V. Berry and K. E. Mount, "Semiclassical approximations in wave mechanics," *Reports on Progress in Physics* **35** (1972) 315–397, for uniform approximations and the failure at caustics, §6.4 and §6.5.
- Robert G. Littlejohn, "The semiclassical evolution of wave packets," *Physics Reports* **138** (1986) 193–291, for error estimates that replace a closed-form remainder, and for the spin transport that §9.1 excludes.
- V. P. Maslov and M. V. Fedoriuk, *Semiclassical Approximation in Quantum Mechanics* (Reidel, 1981), for the Lagrangian manifold, and for why a ray is a characteristic and not a trajectory.
- Peter R. Holland, *The Quantum Theory of Motion* (Cambridge University Press, 1993), for the quantum potential and for the exactness of the Bohm rewriting identified in §2.6.
