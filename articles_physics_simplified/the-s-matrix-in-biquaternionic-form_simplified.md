# __The S-Matrix in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-s-matrix-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** Conditional on the Fock article's identification of a single fermionic mode, the S-matrix of that mode is a *star-unitary* element of $\mathbb{B}$, $\tilde{\mathcal S}_{\Psi}\tilde{\mathcal S}_{\Psi}^{*}=e_{t}$ — which is the compact group $\mathrm{U}(2)$ and not the unit-norm condition $\langle\tilde{\mathcal S}_{\Psi}\rangle_{\natural}=1$ of the Lorentz rotors, the group $\mathrm{SL}(2,\mathbb{C})$ — and its transition probabilities are the element formula $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},f}\tilde{\mathcal S}_{\Psi}\tilde\varsigma_{\Psi,i}\tilde{\mathcal S}_{\Psi}^{*})$; the field's S-matrix is not an element of the algebra, and the algebra does not select the $i\epsilon$ contour.

The boost factor is the rotor of the rapidity, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$.

## The Load-Bearing Ideas

### 1. The definition, and the three places the algebra enters

The S-matrix is the time-ordered exponential $S=T\exp(-i\int d^{4}r\,\mathcal{H}_{I}(x))$, the limit $U_{I}(+\infty,-\infty)$ of the interaction-picture evolution, whose Dyson expansion is $S=\sum_{n}\tfrac{1}{n!}(-i)^{n}\int d^{4}r_{1}\cdots d^{4}r_{n}T\{\mathcal{H}_{I}(x_{1})\cdots\mathcal{H}_{I}(x_{n})\}$; since $H_{I}$ is Hermitian the evolution operator is unitary and so is $S$, and the adjoint is written $\dagger$ on operators and $*$ on elements of $\mathbb{B}$ so the two cannot be confused. Three features are the biquaternion structure's: the time ordering is fermionic, carrying the anticommutation sign and hence a minus on every closed fermion loop, inherited from canonical quantization and not an extra convention; the $-i$ in the exponent is the algebra's central scalar imaginary, the same $i$ with $i^{2}=-1$ that makes material time $ir'_{t}$ and appears in the deformed mass shell $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}+m^{2}-i\epsilon$ — the algebra naming the element but not choosing its sign in the exponent; and the interaction is written in biquaternion notation, with nothing below depending on which interaction is chosen. The forward/transition split $S=1+iT$ is the standard one.

### 2. Two notions of unitarity, and which one the S-matrix satisfies

Two conditions carry that name inside $\mathbb{B}$, and they define different groups:

| Condition | Element form | Group | Real dimension |
|---|---|---|---|
| Unit quaternionic norm | $\langle\tilde U\rangle_{\natural}=1$ | $\mathrm{SL}(2,\mathbb{C})$ | $6$ (non-compact) |
| Star-unitary | $\tilde{\mathcal S}_{\Psi}\tilde{\mathcal S}_{\Psi}^{*}=e_{t}$ | $\mathrm{U}(2)$ | $4$ (compact) |

Neither implies the other: a boost has unit norm and is not star-unitary, a central phase is star-unitary and not of unit norm, and their intersection is the real unit quaternions, the spin rotations $\mathrm{SU}(2)$. The S-matrix acts on the module and preserves the Hermitian form there, so its condition is the star one — four real equations on the eight real parameters, whereas the unit-norm condition is one complex equation, that is two real conditions. Reading "unitarity" as unit norm therefore places the S-matrix in the wrong group; that is the whole content of this point.

### 3. The one-mode S-matrix, and its norm is a phase

The algebra can host an S-matrix only where the Fock identification applies: for one fermionic mode the Fock space is the two-dimensional fundamental module, on which $\mathbb{B}$ acts as the whole operator algebra, and an S-matrix there is an element of $\mathbb{B}$ read from the left, $\tilde\Xi\mapsto\tilde{\mathcal S}_{\Psi}\tilde\Xi$; for two modes the operator space has complex dimension sixteen and does not embed in the four-dimensional algebra, so the S-matrix of a spin flip or of any genuinely multi-mode process is not an element of $\mathbb{B}$ on any interpretation. The physical one-mode S-matrix conserves fermion parity: with $(-1)^{F}=i\vec u_{\mathrm r}$, $\vec u_{\mathrm r}=\vec e_{z}$ supplied by the physics, parity conservation means commuting with $i\vec u_{\mathrm r}$, whose commutant is the span of the two idempotents $\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})=\tfrac12(e_{t}+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})=\tfrac12(e_{t}- i\vec u_{\mathrm r})$ — the vacuum and the occupied state, each its own star; so $\tilde{\mathcal S}_{\Psi}=a\tilde\Pi_{\mathrm{id},++}+b\tilde\Pi_{\mathrm{id},--}$ and the star condition forces $\lvert a\rvert=\lvert b\rvert=1$:

$$
\tilde{\mathcal S}_{\Psi}=e^{i\theta_{\mathrm{phs},0}}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})+e^{i\theta_{\mathrm{phs},1}}\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r}),
$$

a phase on the vacuum and a phase on the occupied mode — "no particle creation or annihilation in the asymptotic region" at this level. Its quaternionic norm is a phase, not one: since $\tilde\Pi_{\mathrm{id},++}^{\natural}=\tilde\Pi_{\mathrm{id},--},\quad \tilde\Pi_{\mathrm{id},--}^{\natural}=\tilde\Pi_{\mathrm{id},++}$,

$$
\tilde{\mathcal S}_{\Psi}\tilde{\mathcal S}_{\Psi}^{\natural}=e^{i(\theta_{\mathrm{phs},0}+\theta_{\mathrm{phs},1})}\bigl(\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}\bigr)=e^{i(\theta_{\mathrm{phs},0}+\theta_{\mathrm{phs},1})}e_{t},
$$

unit only when $\theta_{\mathrm{phs},0}+\theta_{\mathrm{phs},1}\in2\pi\mathbb{Z}$ — so a physical star-unitary S-matrix is generally not a Lorentz rotor and should not be assigned to $\mathrm{SU}(2)$ on the strength of the word; on $100$ random parameter pairs the star condition held, the commutation held, and the norm matched the phase to machine precision, with none of the $100$ having unit norm. In generator form, for Hermitian $\tilde H_{\Psi,\mathrm{ham}}$ and duration $\tau$, $\tilde{\mathcal S}_{\Psi}=e^{-i\theta_{\mathrm{evo}}\tilde H_{\Psi,\mathrm{ham}}}$ with $\theta_{\mathrm{evo}}=2\pi\tau$ is star-unitary automatically, and splitting $\tilde H_{\Psi,\mathrm{ham}}=h_{t}e_{t}+\tilde V_{\Phi,\mathrm{pu}}$ with $\tilde V_{\Phi,\mathrm{pu}}=i\vec h_{\Psi}$ gives

$$
\langle\tilde{\mathcal S}_{\Psi}\rangle_{\natural}=\exp\Bigl(-2i\tau\,\mathrm{Sc}(\tilde H_{\Psi,\mathrm{ham}})2\pi\Bigr),
$$

so the quaternionic norm is the exponential of the scalar part of the generator and equals $1$ whenever $\mathrm{Sc}(\tilde H_{\Psi,\mathrm{ham}})=0$, or at the special durations with $2\tau\mathrm{Sc}(\tilde H_{\Psi,\mathrm{ham}})2\pi\in2\pi\mathbb{Z}$ (e.g. $\tilde H_{\Psi,\mathrm{ham}}=\tfrac12\times1.351\times10^{-43}e_{t}$ at $\tau=7.400\times10^{42}$ gives $\tilde{\mathcal S}_{\Psi}=-e_{t}$, star-unitary with unit norm); verified numerically at $1$ to $10^{-15}$ for vanishing scalar part, and matching $e^{-2i\tau\mathrm{Sc}(\tilde H_{\Psi,\mathrm{ham}})2\pi}$ for $\mathrm{Sc}(\tilde H_{\Psi,\mathrm{ham}})=1.72\times10^{-44}$ at $\tau=4.44\times10^{42}$ and $1.26\times10^{43}$, with the star condition holding throughout. The quaternionic norm is thus not a unitarity condition at all: it measures the scalar part of the generator, and unitarity is blind to it.

### 4. The Born rule for the S-matrix element

For an initial positive element $\tilde\varsigma_{\Psi,i}\in\mathbb{B}_{\Psi}$ normalised by $\langle\tilde\varsigma_{\Psi,i},e_{t}\rangle_{*}=\tfrac12$ and a final pure state $\tilde\Pi_{\mathrm{id},f}$,

$$
P_{i\to f}=2\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id},f}\tilde{\mathcal S}_{\Psi}\tilde\varsigma_{\Psi,i}\tilde{\mathcal S}_{\Psi}^{*}\bigr),
$$

the Born rule applied to the channel $\tilde\varsigma_{\Psi,i}\mapsto\tilde{\mathcal S}_{\Psi}\tilde\varsigma_{\Psi,i}\tilde{\mathcal S}_{\Psi}^{*}$; the S-matrix is a *reversible* channel, star-unitary, in contrast with the pure states that implement measurement — the reversible/irreversible dichotomy visible in scattering, with the S-matrix on the reversible side. It was checked off the diagonal: for $\tilde{\mathcal S}_{\Psi}=\cos\tfrac{\theta_{\mathrm{rat}}}{2}e_{t}+\sin\tfrac{\theta_{\mathrm{rat}}}{2}\vec e_{y}$ (a rotation about $\vec e_{y}$ that does *not* conserve parity and mixes the occupation levels),

$$
2\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id},++}(\tilde{\mathcal S}_{\Psi}\tilde\Pi_{\mathrm{id},--}\tilde{\mathcal S}_{\Psi}^{*})\bigr)=\sin^{2}\tfrac{\theta_{\mathrm{rat}}}{2}=\tfrac12(1-\cos\theta_{\mathrm{rat}})=0.141044665\ldots
$$

at $\theta_{\mathrm{rat}}=0.77$, agreeing to machine precision with the Bloch-sphere route (the state's vector $-\vec u_{\mathrm r}$ rotated to $-\cos\theta_{\mathrm{rat}}\vec u_{\mathrm r}$, weight $\tfrac12(1+\vec s_{\Psi}\cdot\vec u_{\mathrm r})$); and the mixed state $\tilde\varsigma_{\Psi,i}=\tfrac12(e_{t}+0.4\,i\vec u_{\mathrm r})$ gave $0.643582134\ldots$, matching $\tfrac12(1+0.4\cos\theta_{\mathrm{rat}})$. Nothing here is specific to scattering: the formula would apply to any star-unitary element, and interpreting the pairing as a cross-section needs the field-theoretic measure the algebra does not contain.

### 5. Unitarity as an algebra identity, and the optical theorem

With $\tilde{\mathcal S}_{\Psi}=e_{t}+i\tilde T$, the condition $\tilde{\mathcal S}_{\Psi}^{*}\tilde{\mathcal S}_{\Psi}=e_{t}$ gives $(e_{t}-i\tilde T^{*})(e_{t}+i\tilde T)=e_{t}+i(\tilde T-\tilde T^{*})+\tilde T^{*}\tilde T=e_{t}$, hence

$$
2\,\mathrm{Im}\,\tilde T=\tilde T^{*}\tilde T,\qquad \mathrm{Im}\,\tilde T:=\tfrac{1}{2i}(\tilde T-\tilde T^{*})\in\mathbb{B}_{\Psi},
$$

the same relation as the operator identity $2\,\mathrm{Im}\,T=T^{\dagger}T$ written for the truncation (the other order gives $2\,\mathrm{Im}\,\tilde T=\tilde T\tilde T^{*}$, which agrees because $\tilde T$ from a star-unitary $\tilde{\mathcal S}_{\Psi}$ is normal). It was checked on four independently generated star-unitary elements with random central phase and spin axis: the largest component of $2\,\mathrm{Im}\,\tilde T-\tilde T^{*}\tilde T$ was of order $10^{-16}$. The physical content is the optical theorem: the diagonal element of $2\,\mathrm{Im}\,T$ in an initial state equals the squared norm of $T$ applied to it, the summed transition probability out of it — positive, hence the total rate. The article is explicit that this identity is a consequence of unitarity alone, true for any unitary operator, so the numerical check confirms that the algebra implements it correctly rather than testing a biquaternion-specific claim; the genuinely biquaternion statements are the star-versus-norm condition and the one-mode reach.

### 6. The Dyson series, the Cartan factor, and the gaps

The Dyson series is evaluated by Wick's theorem, each contraction a two-point function, so the S-matrix's biquaternion content is inherited from the propagator's: the fermionic sign is carried by the numerator of the propagator and not by the contour; and the $i\epsilon$ — the adiabatic switching of the interaction — is located by the algebra along the $ir'_{t}$ axis of $\mathbb{B}_{\Phi}$, but its *orientation* (Feynman versus anti-Feynman, and the in/out splitting itself) is a boundary condition the algebra does not select. The asymptotic states are the solutions article's biquaternion plane waves, solutions of the corpus's one-sided pair $\tilde\nabla_{\Phi}\tilde\Xi_{R}=2\pi\nu_{m}\tilde\Xi_{L}$, $(\tilde\nabla_{\Phi})^{\natural}\tilde\Xi_{L}=2\pi\nu_{m}\tilde\Xi_{R}$ (both gradients from the left, mass as the pairing) — with the on-shell condition $\tilde P_{\Phi}\tilde P_{\Phi}^{\natural}=-m^{2}$. In the polar decomposition every element off the zero-divisor cone is $\tilde{\mathcal S}_{\Psi}=\tilde A_{\Phi}\tilde Q_{0}$ with $\tilde A_{\Phi}=\sqrt{\tilde{\mathcal S}_{\Psi}\tilde{\mathcal S}_{\Psi}^{*}}$ Hermitian positive and $\tilde Q_{0}=\tilde A_{\Phi}^{-1}\tilde{\mathcal S}_{\Psi}$ star-unitary; the star condition says exactly that the amplitude is trivial, $\tilde A_{\Phi}=e_{t}$, so a star-unitary S-matrix carries only phase — scale one and no boost — and its content is the central phase and the spin rotation. The non-trivial amplitude is a truncation, not the full S-matrix: for an open-system or lossy element $\tilde{\mathcal S}_{\Psi}=\tilde\Pi_{\mathrm{id},++}+a\tilde\Pi_{\mathrm{id},--}$ with $0<a<1$ (or $a>1$ for gain) one has $\tilde A_{\Phi}=\tilde\Pi_{\mathrm{id},++}+a\tilde\Pi_{\mathrm{id},--}$ and $\tilde Q_{0}=e_{t}$, with $1-a^{2}$ the probability lost (negative for gain), and at $a=0$ the amplitude is not invertible and the generalized pairing applies.

## What the Article Does Not Claim

- It does not claim the field's S-matrix is a biquaternion: it is an operator on an infinite-dimensional module-valued Fock space, and the algebra hosts at most the one-mode truncation.
- It does not choose the $i\epsilon$ orientation or the in/out splitting, which is a boundary condition outside the algebra.
- It does not claim the optical-theorem identity is biquaternion-specific: it follows from unitarity alone, and the check verifies implementation only.
- It does not claim the physical one-mode S-matrix is a Lorentz rotor, nor that the norm condition and the star condition coincide.
- It does not decide whether the one-mode identification is structural or a coincidence of dimension counting.

## Five-Sentence Summary

1. The S-matrix is the time-ordered exponential of the interaction, unitary in the interaction picture and expanded by the Dyson series.
2. Inside the algebra two conditions carry the name unitarity — unit quaternionic norm for $\mathrm{SL}(2,\mathbb{C})$ and the star condition for $\mathrm{U}(2)$ — and the S-matrix satisfies only the star one.
3. The parity-conserving one-mode S-matrix is a phase on each of the two idempotents, and its quaternionic norm is the exponential of the scalar part of its generator, generally not one.
4. Its matrix elements are given by the Born formula, checked off the diagonal, and its unitarity gives the identity $2\,\mathrm{Im}\,\tilde T=\tilde T^{*}\tilde T$, whose diagonal is the optical theorem.
5. The Dyson series inherits the fermionic sign and the $i\epsilon$ axis from the propagator, while the contour's orientation and any multi-mode process lie outside the algebra.

## One-Sentence Version

The biquaternion algebra hosts the S-matrix of exactly one fermionic mode, where it is a star-unitary element of $\mathrm{U}(2)$ whose norm is the phase of its generator's scalar part, while the field's S-matrix, the choice of contour, and every multi-mode process stay outside.

## What This Simplification Omits

- The introduction's inventory of companion results, the extended discussion of the contraction that builds a propagator (the two-sided multiplier form), the section separating what the algebra supplies from what it only transcribes, the open questions, the summary, the summary of notation, and the further reading.

Kept: the definition with the Dyson series and the three points where the algebra enters; the two-unitarity table with dimensions and examples; the one-mode construction with the parity argument, the two-phase form, the norm computation, the $100$-pair check, the generator form with the norm formula and all numerical values ($10^{-15}$, $1.72\times10^{-44}$, $4.44\times10^{42}$, $1.26\times10^{43}$, $-e_{t}$); the Born formula with $0.141044665$ and $0.643582134$; the $2\,\mathrm{Im}\,\tilde T$ identity with $10^{-16}$ and the optical-theorem reading and caveat; the Dyson/propagator inheritances with the one-sided versus two-sided equation distinction; and the Cartan factor with the truncation reading.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
