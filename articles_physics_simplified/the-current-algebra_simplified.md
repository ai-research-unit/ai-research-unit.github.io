# __The Current Algebra (simplified)__

----> <a href="../articles_physics/the-current-algebra.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The word has four factors and the algebra has three independent bilinears, and the whole observable content of the fluid is that mismatch: the current $\rho_{\mathrm{num}}\tilde V_{\Phi}$ reads the scale and the boost, the spin $\rho_{\mathrm{num}}\frac{1}{4\pi}i\vec u_s$ reads the scale and the rotor, and the norm reads the scale and the phase doubled — so the phase and the spin never meet in one bilinear, and the algebra's own candidate $i\tilde\Xi\tilde\Xi^{*}$ is a second reading of the first two factors with the spatial part reversed.

## The Load-Bearing Ideas

### 1. Three bilinears, four factors, and the conjugation that does the killing

The word is $\tilde{\Xi}=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm{b}}\tilde u_{\mathrm r}$ ($\varrho>0$ real scale, phase central, boost Hermitian positive of unit natural norm, rotor real unitary). A bilinear is a product of the element with a conjugate of itself, and there are two conjugations: the natural conjugation $\natural$, which inverts an invertible element and leaves the central $i$ alone, and the star conjugation $*$, which is $\natural$ composed with coefficient conjugation — fixing a Hermitian factor, conjugating the central $i$, inverting a real rotor. Their difference is what makes two bilinears out of one product.

$$
\tilde J_{\Phi}=\rho_{\mathrm{num}}\tilde V_{\Phi},\qquad \tilde V_{\Phi}=i\,\tilde U_{\Psi,\mathrm{b}}^{-2},\qquad
\tilde S_{\Psi}=\rho_{\mathrm{num}}\frac{1}{4\pi}i\vec u_s,\qquad \vec u_s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural},\qquad
\langle\tilde\Xi\rangle_{\natural}=\rho_{\mathrm{num}}e^{2i\theta_{\mathrm{pha}}},
$$

with $\rho_{\mathrm{num}}=\varrho^{2}$ and $\gamma=\cosh\theta_{\mathrm{rap}}$. The rotor and boost are invertible, so each cancels against its own inverse in the natural product and the central part squares. The three displays are three extractions of one product, and each kills exactly the two factors it does not read, by a conjugation that inverts them: in the norm the two frames cancel and the centre survives; in the current the rotor and phase cancel and the boost survives; in the spin the boost and phase cancel and the rotor survives.

The current is invariant under the phase and the rotor, exactly. At $\varrho=1.3$, $\theta_{\mathrm{pha}}=0.4$, $\theta_{\mathrm{rap}}=0.9$, $\vec u_{\mathrm{b}}=\vec e_x$, $\theta_{\mathrm{rot}}=1.2$, $\vec u_{\mathrm r}=\vec e_y$, with velocity in light-speed units, the current is $\tilde J_{\Phi}=2.42192\,i\,e_t+1.73481\,\vec e_x$; a shift of the phase by $0.77$ changes every component by $0$, and a change of the rotor angle by $0.5$ changes every component by $0$ — the two zeros exact and not small. The spin is invariant under the phase and the boost: $\vec u_s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$ is built from the rotor alone, and on the same element $\vec u_s=0.932039\,\vec e_x+0.362358\,\vec e_z$ with $\vec u_s\cdot\vec u_s=1$ and $\vec u_s^{2}=-e_t$, neither number moving when phase or rapidity changes. The product $\rho_{\mathrm{num}}\frac{1}{4\pi}i\vec u_s$ has a real scalar part only if $\vec u_s$ has none, which it does not, and its three vector coefficients are purely imaginary — so the spin element lies in the informational sector, forced by the single $i$.

Two of the rotor's three parameters reach the spin and one does not: the spin direction is the image of the declared axis, a unit vector with two parameters, and the third — the rotation about the spin direction itself — leaves $\vec u_s$ fixed. It is the one motion the spin bilinear cannot see, and the same motion the spin torque leaves sourceless.

The norm alone sees the phase, and the phase's range is a consequence. The field carries $e^{i\theta_{\mathrm{pha}}}$ and the norm $e^{2i\theta_{\mathrm{pha}}}$, so the modulus is unchanged by a shift through a half turn and the norm's argument traverses a full turn while the phase traverses a half turn. The range $-\tfrac{\pi}{2}<\theta_{\mathrm{pha}}\le\tfrac{\pi}{2}$ is therefore not a convenience: it is the range making the map from phase to the norm's argument a bijection. The phase is a coordinate angle and the norm is its only trace: a shift constant in space and time changes the field by a central phase and changes no bilinear of this article, and the norm's argument is where it is visible — invisible there too once the shift is a half turn.

### 2. The current's norm is fixed by the density alone

From $\tilde V_{\Phi}\tilde V_{\Phi}^{\natural}=i^{2}\tilde U_{\Psi,\mathrm{b}}^{-2}\tilde U_{\Psi,\mathrm{b}}^{2}=-1$,

$$
\langle\tilde J_{\Phi}\rangle_{\natural}=-\rho_{\mathrm{num}}^{2},
$$

so the current is a timelike element of fixed square and the density is its modulus: the current carries four of the eight parameters and its length carries one of those four, which is why a fluid can be described by a density and a direction and why the other four parameters need another bilinear. The scalar case is the exception: with the boost collapsed the formula returns the rest velocity, the fluid's velocity is the phase gradient instead, and the current's norm then carries the quantum term, $\langle\tilde J_{\Phi}\rangle_{\natural}=-\rho_{\mathrm{num}}^{2}(1+2\digamma_{\mathrm{qnt}}/m)$, the display giving $-2.8561$ against $\rho_{\mathrm{num}}^{2}=2.8561$ on the same element.

### 3. The mirror bilinear re-reads scale and boost

The algebra's own candidate is $i\tilde{\Xi}\tilde{\Xi}^{*}$: the star conjugation fixes the boost and inverts the rotor, so the product keeps the boost squared and cancels the rotor, and the outer $i$ rotates the result a quarter turn in the central direction.

$$
i\tilde{\Xi}\tilde{\Xi}^{*}=i\rho_{\mathrm{num}}\bigl(\cosh\theta_{\mathrm{rap}}e_t+i\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{b}}\bigr)=\rho_{\mathrm{num}}\bigl(i\cosh\theta_{\mathrm{rap}}e_t-\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{b}}\bigr),
$$

using $\tilde\Xi\tilde\Xi^{*}=\rho_{\mathrm{num}}\tilde U_{\Psi,\mathrm{b}}^{2}$. The temporal slots agree and the spatial parts are opposite: $i\rho_{\mathrm{num}}\cosh\theta_{\mathrm{rap}}$ against $i\gamma\rho_{\mathrm{num}}$ agree up to the unit, while $-\rho_{\mathrm{num}}\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{b}}$ and $+\rho_{\mathrm{num}}\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{b}}$ are opposite. At $\varrho=1.3$, $\theta_{\mathrm{pha}}=0$, $\theta_{\mathrm{rap}}=0.89997$ and trivial rotor, the display gives $2.42192\,i\,e_t-1.73481\,\vec e_x$ with vanishing $y$ and $z$ slots, and the current $2.42192\,i\,e_t+1.73481\,\vec e_x$ with the same slots empty — temporal entries in ratio $+1$, $x$ entries $-1$, i.e. $+1$ and $-1$ in light-speed units. The reversal is exact, and the agreement counts only where both objects are non-zero, since a ratio in a slot where both vanish says nothing.

The star conjugation carries the velocity twice and the spin not at all, and the outer $i$ reverses the spatial part because a real spatial vector times $i$ is imaginary while the temporal slot is already imaginary. Which of the two is conserved on the cone is open, and the corpus says so: the non-conservation of $i\tilde\Xi\tilde\Xi^{*}$ is exhibited on an exact solution of the minimally coupled Dirac field, and none is conserved there; on the plane-wave sectors the Hermitian current of The Current Algebra is conserved. The word says why the object is the wrong shape — a current is a frame, and the algebra's product cancels the frame into its square, so the bilinear's spatial part runs opposite to the motion; the conserved current is $\rho_{\mathrm{num}}\tilde V_{\Phi}$, the density times a frame factor rather than the field times itself. The lesson is not that the algebra lacks a current but that a bilinear of an element with its own conjugate cannot produce a four-vector of the algebra's own type, because the two factors multiply to a scalar and a frame rather than to a direction; the direction must be supplied, and the word supplies it through the boost.

### 4. The doubling of the rate is where interference comes from

Let two central branches have phases $\theta_{1}=\omega_{1}t$ and $\theta_{2}=\omega_{2}t$ and equal amplitudes. Then $\tilde\Xi_{1}+\tilde\Xi_{2}=ae^{i(\omega_{1}+\omega_{2})t/2}\cdot2\cos((\omega_{1}-\omega_{2})t/2)$, so the norm is $a^{2}e^{i\theta_{\mathrm{pwt}}}\cdot4\cos^{2}((\omega_{1}-\omega_{2})t/2)$: the density is $2+2\cos((\omega_{1}-\omega_{2})t)$ and the argument of the norm is $(\omega_{1}+\omega_{2})t$ — the density beats at the difference and the norm's argument runs at the sum.

With $\omega_{1}=0.9$, $\omega_{2}=1.3$, unit amplitudes and five sample times, the modulus is $4.000000$, $3.960133$, $3.842122$, $3.650671$, $3.393413$ against the prediction $2+2\cos(0.4t)$, and the argument is $0$, $1.100000$, $2.200000$, $-2.983185$, $-1.883185$ against $2.2t$ — both agreeing to every printed digit.

The field's own phase is unobservable; what is observable is the pair $(\rho_{\mathrm{num}},\arg\langle\tilde\Xi\rangle_{\natural})$, which mixes the branches by sum and difference. Zitterbewegung is the case $\omega_{2}=-\omega_{1}$: the density beats at $2\omega_{1}$ and the norm's argument is constant — a standing beat at twice the branch's rate, the frequency the standard theory calls $2\pi 2m$ at rest. The factor of two is not put in by hand; it is the doubling in the quaternionic norm, the same doubling that forces the phase's range to be a half turn.

### 5. Two brackets supplied, four required

The derivative of the word separates into four brackets of four algebraic types:

$$
\tilde\Xi^{-1}\tilde\nabla_{\Phi}\tilde\Xi=\tfrac12\tilde\nabla_{\Phi}\ln\varrho^{2}+i\tilde\nabla_{\Phi}\theta_{\mathrm{pha}}+\tilde u_{\mathrm r}^{-1}\bigl(\tilde U_{\Psi,\mathrm{b}}^{-1}\tilde\nabla_{\Phi}\tilde U_{\Psi,\mathrm{b}}\bigr)\tilde u_{\mathrm r}+\tilde u_{\mathrm r}^{-1}\tilde\nabla_{\Phi}\tilde u_{\mathrm r},
$$

respectively real central, central imaginary, Hermitian and real vector; no rule of the algebra converts one type into another, because the types are distinct subspaces and not merely distinct labels.

| bracket | type | zero when | supplied by |
|---|---|---|---|
| $\tfrac12\tilde\nabla_{\Phi}\ln\varrho^{2}$ | real central | the density is constant | the norm's modulus |
| $i\tilde\nabla_{\Phi}\theta_{\mathrm{pha}}$ | central imaginary | the phase is constant | the norm's argument |
| $\tilde u_{\mathrm r}^{-1}(\tilde U_{\Psi,\mathrm{b}}^{-1}\tilde\nabla_{\Phi}\tilde U_{\Psi,\mathrm{b}})\tilde u_{\mathrm r}$ | Hermitian | the boost is constant | the current, by one derivative |
| $\tilde u_{\mathrm r}^{-1}\tilde\nabla_{\Phi}\tilde u_{\mathrm r}$ | real vector | the rotor is constant | the spin, by one derivative |

The bilinears supply the first two and half of the other two. The norm supplies the scale and phase brackets exactly. The current supplies the boost's value but not its gradient: differentiating $\tilde J_{\Phi}$ returns the derivative of the frame, a connection, which is of the third bracket's type only after the rotor has been conjugated away — and that requires knowing the rotor. The spin supplies the rotor's value and, differentiating, its connection — but the rotor's connection enters the current's derivative conjugated by the rotor, so the two derivatives are coupled and neither is readable from its own bilinear alone. No bilinear returns one bracket in isolation, so none can eliminate one in favour of the others — the underdetermination is the spin-half fluid's, not the algebra's, and it is the same freedom the tensor formulations close by adding a subsidiary condition.

The scalar case has two brackets and closes: with the boost at $e_t$ and the rotor at $\varepsilon e_t$ the third and fourth vanish, and what remains is the scale and the phase — one complex equation separating into two real equations, continuity and energy, an exact separation because two real equations for two real functions is determined. That is why the scalar fluid is a closed fluid physics and the spinor fluid is not.

## What the Article Does Not Claim

- It does not claim the three bilinears exhaust the quadratic invariants of the algebra: they exhaust those built from the word's own factors.
- Conservation is settled on the plane-wave sectors and open on the cone: the Hermitian current $j_0=\langle\tilde\Xi\rangle_*$, $j_{\imath}=-i\langle\tilde\Xi,e_{\imath}\tilde\Xi\rangle_*$ is conserved on the one-sided massless solution, and on the pair $j_0=\langle\tilde\Xi_R\rangle_*+\langle\tilde\Xi_L\rangle_*$, $j_{\imath}=i\langle\tilde\Xi_L,e_{\imath}\tilde\Xi_L\rangle_*-i\langle\tilde\Xi_R,e_{\imath}\tilde\Xi_R\rangle_*$ is conserved; its spatial slots are $\tilde J_\Phi$'s and its temporal slot is $\tilde J_\Phi$'s divided by $i$. The pair's current is the element $i\bigl[(\tilde\Xi_R\tilde\Xi_R^{*})^{\natural}+\tilde\Xi_L\tilde\Xi_L^{*}\bigr]=\tilde J_\Phi(\tilde\Xi_R)+(\tilde J_\Phi(\tilde\Xi_L))^{\natural}$, not the current of one element. $\tilde J_\Phi$ of the sum is not conserved on a two-mode massive superposition, and on the lightlike zero-divisor solution the divergence is $-2e^{-2Q_t}$.
- It does not claim the four brackets are independent — only that no bilinear separates them.
- It does not claim the naming is proved: that the current is the fluid's current and the spin the fluid's spin, that the phase gradient is the momentum, that the doubling is the origin of zitterbewegung, and that the underdetermination is the spin-half fluid's non-closure are readings, argued in the case articles.

**The reading.** The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The probability-fluid reading takes the current bilinear; it declares that current rather than deriving it from the even algebra. See [The Relativistic Quantum Space as a Fluid](../articles_physics/the-relativistic-quantum-space-as-a-fluid.html), §*The Probability Fluid and the Pilot Wave*.

## Five-Sentence Summary

1. Each bilinear reads two of the word's four factors and kills the other two by an inverting conjugation: the current the scale and boost, the spin the scale and rotor, the norm the scale and the phase doubled.
2. The current is invariant under phase and rotor with exact zeros, its natural norm is $-\rho_{\mathrm{num}}^{2}$, and the scalar case carries the quantum term instead.
3. The mirror bilinear $i\tilde\Xi\tilde\Xi^{*}$ agrees in the temporal slot and reverses the spatial part, carries the velocity twice and the spin not at all; its natural conjugate is the current, $\tilde J_\Phi=i(\tilde\Xi\tilde\Xi^{*})^{\natural}$, and conservation is settled on the plane-wave sectors and open on the cone.
4. A two-branch superposition has its density beating at the difference of the rates and its norm's argument running at their sum, which is where zitterbewegung's factor of two comes from.
5. The derivative of the word separates into four brackets of four types, of which the bilinears supply two and half of the others, so the scalar case closes and the spinor case does not.

## One-Sentence Version

In biquaternion form the fluid's observables are three bilinears reading the polar word's four factors two at a time — current for scale and boost, spin for scale and rotor, norm for scale and phase at double rate — which is why the phase and the spin never meet, why the current's square is fixed by the density, and why four derivative brackets are only partly supplied.

## What This Simplification Omits

- The introduction's framing, the second "what the bilinears signify" section's two objections and answers, the pointer to the scalar case article, and the summary, notation and further reading.

Kept: the word and its conjugations; the three-bilinear display with the extraction argument; the numerical invariance checks with all quoted values; the spin's informational-sector remark and the sourceless rotation; the phase range argument; the current norm with the scalar exception; the mirror bilinear's display, the slot comparison, the numerical reversal and the non-conservation remark; the two-branch proposition with the five sample values for modulus and argument; the zitterbewegung case; and the four-bracket display with the table and the scalar closure.
