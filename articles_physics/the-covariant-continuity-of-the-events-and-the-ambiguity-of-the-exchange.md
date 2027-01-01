# __The Covariant Continuity of the Events and the Ambiguity of the Exchange__

----> <a href="../articles_physics_simplified/the-covariant-continuity-of-the-events-and-the-ambiguity-of-the-exchange_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** The [Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html) writes its two counting equations on the homogeneous isotropic background: the continuity of the events, $\dot n+3Hn=\Gamma n$, and the energy ledger with its exchange, $\nabla_\mu T^{\mu\nu}_m=Q^\nu$ with $\nabla_\mu T^{\mu\nu}_{\mathrm{create}}=-Q^\nu$. Both are written in cosmic time, on FLRW. Is there a covariant form of each, and is it unique?

**The answer, first.** The continuity has one covariant form — $\nabla_\mu(nu^\mu)=\Gamma n$ — and it is forced: the FLRW equation is its $u$-component, and the rate is a scalar, $\Gamma=n^{-1}\nabla_\mu(nu^\mu)=\dot n/n+\theta$. The exchange has no unique covariant form: the background fixes the component along $u$ and nothing else; any transverse vector field vanishing on the homogeneous background gives the same FLRW equation. **The covariant completion of the exchange is underdetermined by one transverse vector field.**

**What the article does.** It fixes the objects (§*Objects and Conventions*), proves the covariant continuity and reads the fixed point as $\Gamma=\theta$ (§*The Covariant Continuity*), shows the rate is a scalar (§*The Rate Is a Scalar*), shows what the background fixes and what it cannot fix (§*What the Background Fixes*), states the underdetermination and its two natural candidates (§*The Underdetermination*, §*Two Natural Candidates*), states the no-go (§*The No-Go*), and names what would close it and where the ambiguity is dead (§*What Would Fix It*, §*Where the Ambiguity Is Dead*).

## Objects and Conventions

$u^\mu$ is the unit timelike congruence of the matter sector, $u^\mu u_\mu=-1$ in the signature $(-,+,+,+)$; on FLRW it is the comoving congruence, $u^\mu=(1,0,0,0)$ in cosmic time, with expansion scalar $\theta=\nabla_\mu u^\mu=3H$. $n$ is the excitation number density measured in the rest frame of $u$, a scalar. $\rho$ and $p$ are the density and pressure of the matter sector, with enthalpy density $\rho+p$, and $T^{\mu\nu}_m=(\rho+p)u^\mu u^\nu+p\,g^{\mu\nu}$ its stress. $T^{\mu\nu}_{\mathrm{create}}$ is the creation stress, pure tension in the dark branch ([The Creation Tension and Its Conservation](the-creation-tension-and-its-conservation.html)).

The transverse projector is $h^{\mu\nu}=g^{\mu\nu}+u^\mu u^\nu$, so that a vector $W^\mu$ with $W^\mu u_\mu=0$ is $W^\mu=h^{\mu\nu}W_\nu$; the transverse gradient of a scalar is $\partial^\mu_\perp\rho=h^{\mu\nu}\partial_\nu\rho$.

The two FLRW equations under consideration are
$$
\dot n+3Hn=\Gamma n ,
\qquad
\nabla_\mu T^{\mu\nu}_m=Q^\nu,\quad \nabla_\mu T^{\mu\nu}_{\mathrm{create}}=-Q^\nu,\quad \nabla_\mu T^{\mu\nu}_{\mathrm{tot}}=0 ,
$$
with the FLRW value $Q^0=\Gamma(\rho+p)$ ([The Creation Tension and Its Conservation](the-creation-tension-and-its-conservation.html)).

## The Covariant Continuity

**Proposition (the continuity has one covariant form).** On a congruence $u^\mu$ the equation
$$
\nabla_\mu\bigl(nu^\mu\bigr)=\Gamma\,n
$$
reduces on FLRW to $\dot n+3Hn=\Gamma n$, and it fixes $\Gamma$ to be the scalar
$$
\Gamma=\frac{1}{n}\nabla_\mu\bigl(nu^\mu\bigr)=\frac{\dot n}{n}+\theta .
$$

*Proof.* For a homogeneous density, $u^\mu\nabla_\mu n=\dot n$ and $\nabla_\mu(nu^\mu)=u^\mu\nabla_\mu n+n\nabla_\mu u^\mu=\dot n+n\theta$; with $\theta=3H$ on FLRW the reduction is $\dot n+3Hn$. Dividing by $n$ gives the scalar expression.

**The fixed point, written covariantly.** With $\Gamma=\theta$ the equation becomes $\nabla_\mu(nu^\mu)=\theta n$, i.e.
$$
\dot n=0\qquad\text{identically: the count per proper volume is constant.}
$$
So $g=3$ is not a frame-dependent ratio: its covariant statement is **$\Gamma=\theta$**, the rate equals the expansion scalar of the congruence.

## The Rate Is a Scalar

$\Gamma$ as defined above is a scalar: $n$ is a scalar, $u^\mu$ a vector, and the divergence of a vector is a scalar. Three consequences.

- **The equation of state inherits it.** $w_{\mathrm{eff}}=-\Gamma/(3H)=-\Gamma/(3\theta)$ is a ratio of two scalars built on the congruence, hence a rest-frame quantity in the sense of relativity and not a coordinate artefact ([No Sound in the Water: The Negative Squared Acoustic Speed and the Three Dispersion Laws](no-sound-in-the-water-the-negative-squared-acoustic-speed-and-the-three-dispersion-laws.html)).
- **The bound inherits it.** $\lvert\Gamma/H-3\rvert<0.06$ is a bound on the scalar ratio $\Gamma/\theta-3$, hence a statement in every frame, not only in the comoving one ([The Rate the Fixed Point Forces: $\Gamma\propto H$ and the No-Go for a Grain-Scale Rate](the-rate-the-fixed-point-forces-gamma-proportional-to-h-and-the-no-go-for-a-grain-scale-rate.html)).
- **The supplier must be a scalar too.** A mechanism for $\Gamma$ must produce a scalar; anything carrying an index would pick out a frame and break the covariance that the definition has.

## What the Background Fixes

**Proposition (the background fixes one component of the exchange).** Contract $\nabla_\mu T^{\mu\nu}_m=Q^\nu$ with $u_\nu$. For $T^{\mu\nu}_m=(\rho+p)u^\mu u^\nu+p g^{\mu\nu}$,
$$
u_\nu\nabla_\mu T^{\mu\nu}_m = -\dot\rho-3H(\rho+p) ,
$$
which on FLRW is $-\Gamma(\rho+p)$ by the balance $\dot\rho+3H(\rho+p)=\Gamma(\rho+p)$. Hence
$$
Q^\mu u_\mu=-\Gamma(\rho+p) ,
$$
i.e. $Q^0=\Gamma(\rho+p)$ in the comoving frame — the corpus's value.

**What is not fixed.** The spatial part. On FLRW the transverse components of $Q^\mu$ vanish, but they vanish because the background is homogeneous and isotropic, not because a law says so: the transverse projection of $\nabla_\mu T^{\mu\nu}_m$ is a gradient, $\partial^i p$, which is zero on a homogeneous background for any $Q$ of the form the corpus writes. The background therefore cannot distinguish a $Q^\mu$ that is purely along $u$ from a $Q^\mu$ that acquires a transverse part off it.

## The Underdetermination

**Proposition (the completion is underdetermined by one transverse vector field).** Let $W^\mu$ be any vector field with $W^\mu u_\mu=0$ whose FLRW limit vanishes (a transverse gradient of a quantity that is homogeneous on the background, for instance). Then
$$
Q^\mu=\Gamma(\rho+p)u^\mu+W^\mu
$$
has the same FLRW limit as the corpus's $Q^\mu$, satisfies the same total conservation $\nabla_\mu T^{\mu\nu}_{\mathrm{tot}}=0$ and the same matter balance, and differs from it off the background.

*Proof.* On FLRW, $W^\mu u_\mu=0$ and the limit vanishes by hypothesis, so $Q^0=\Gamma(\rho+p)$ is unchanged; the total conservation is an identity in either sector, since $\pm Q^\mu$ cancel. Off the background the two differ by $W^\mu$.

**One function, or three.** If $W^\mu$ is a transverse gradient, $W^\mu=-\digamma_{\mathrm{ex}}\partial^\mu_\perp\rho$, the ambiguity is one free function-of-state, a transport coefficient $\digamma_{\mathrm{ex}}$; if $W^\mu$ is a general transverse vector, it is three free functions. The corpus's letters fix neither, and the corpus's own open item 2 names the gap: *the covariant local form of the exchange*.

## Two Natural Candidates

**Candidate (i): the exchange along the flow.** $Q^\mu=\Gamma(\rho+p)u^\mu$. It carries no transverse part at all; the exchange is a transfer of energy along the world lines of the matter, and the total energy is conserved because the creation sector takes exactly what the matter gives. This is the minimal completion and the one the corpus writes.

**Candidate (ii): the exchange along the flow plus a transverse gradient.** $Q^\mu=\Gamma(\rho+p)u^\mu-\digamma_{\mathrm{ex}}\partial^\mu_\perp\rho$. The transverse part is a transport: if $\digamma_{\mathrm{ex}}>0$ the exchange flows down the density gradient, which is the diffusive form a second law would demand; if $\digamma_{\mathrm{ex}}=0$ candidate (i) is recovered. Nothing in the corpus fixes $\digamma_{\mathrm{ex}}$, and its sign is not fixed either.

**A third candidate is not a completion.** The unprojected gradient $Q^\mu=-\digamma_{\mathrm{ex}}\partial^\mu\rho$ has, on the background, a time component proportional to $\dot\rho$ — zero in the dark branch, where $\rho_d$ is constant, and $\rho_m(\Gamma-3H)$ in the baryon branch. It therefore cannot reproduce the corpus's $Q^0=\Gamma(\rho+p)$ with a universal coefficient; only the transverse projection vanishes on the background for every coefficient, which is why the ambiguous part is the transverse one.

## The No-Go

**Proposition (no background condition fixes the transverse part).** The FLRW limit of $\nabla_\mu T^{\mu\nu}_m=Q^\nu$ constrains only $Q^\mu u_\mu$; no homogeneous isotropic condition, no conservation identity and no algebraic relation of the corpus constrains $Q^\mu_\perp$. The covariance of the exchange is therefore an **ansatz** and not a result.

*Proof.* The background limit supplies one scalar equation (the $00$ component) for the scalar $Q^\mu u_\mu$. The transverse components are projected out by isotropy; every $W^\mu$ of the proposition above is invisible to it.

**The status of the two statements, side by side.** The continuity is covariant and forced: $\nabla_\mu(nu^\mu)=\Gamma n$ is its unique completion, since it is the definition of $\Gamma$ rearranged. The exchange is covariant on the flow and ambiguous off it: the completion $Q^\mu=\Gamma(\rho+p)u^\mu$ is the simplest of a one-function family, and the corpus's FLRW equation does not choose among the family.

## Where the Ambiguity Is Dead

**At the dark branch the exchange vanishes.** There $\rho+p=0$, so $Q^\mu=\Gamma(\rho+p)u^\mu=0$, and the conservation $\nabla_\mu T^{\mu\nu}_{\mathrm{tot}}=0$ with $T^{\mu\nu}_{\mathrm{tot}}=-\rho_d g^{\mu\nu}$ gives
$$
\nabla_\mu\bigl(-\rho_d g^{\mu\nu}\bigr)=-\partial^\nu\rho_d=0 ,
$$
so $\rho_d$ is uniform: the stress is literally $\Lambda g^{\mu\nu}$, the relativistic vacuum, and no frame is picked out. The ambiguity of the exchange bites only in the baryon branch ($\rho+p\ne0$, rejected) and off the background — which is to say, not where the model lives.

## What Would Fix It

1. **A scalar supplier for $\Gamma$** — the block's open item 1. It would decide the scalar's functional form (the rate article shows it must be proportional to $H$).
2. **A constitutive relation for the transverse part** — the corpus's open item 2: a transport coefficient $\digamma_{\mathrm{ex}}$, its sign, and its value.
3. **A second law for the exchange** — the entropy production of the transverse channel would fix the sign of $\digamma_{\mathrm{ex}}$ as it fixes the sign of the viscosities ([The Local Entropy Current](the-local-entropy-current.html)).
4. **A covariant formulation of the grain**, without which the rate's and the exchange's cutoff has no home ([The Spacetime Medium and the Probability Fluid](the-spacetime-medium-and-the-probability-fluid-constitutive-response-constituent-substance-and-the-excitation-content.html)).

## Checks

1. **The reduction.** $\Gamma=n^{-1}\nabla_\mu(nu^\mu)=\dot n/n+\theta$ with $\theta=3H$; setting $\Gamma=\theta$ gives $\dot n=0$ identically at $H=0.05,1,2.5$, deviation $0$.
2. **The scalar.** $\Gamma$ is built from a scalar, a vector and a divergence: it is invariant by construction, and its FLRW limit is the corpus's $\dot n/n+3H$.
3. **The transverse vanishing.** For $W^\mu=-\digamma_{\mathrm{ex}}\partial^\mu_\perp\rho$ with $\rho=\rho(t')$, the spatial part is $\partial^i\rho=0$ and $W^0=0$ because the projection removes the $u$ direction: $W^\mu=0$ on the background for every $\digamma_{\mathrm{ex}}$.
4. **The dark branch.** $Q^\mu=\Gamma(\rho+p)u^\mu=0$ with $\rho+p=0$; $\nabla_\mu(-\rho_d g^{\mu\nu})=0$ gives $\partial^\nu\rho_d=0$.

## What This Article Does Not Claim

- It does not assert candidate (i) as the corpus's result: it is the simplest completion of a one-function family, and no datum in the corpus chooses it.
- It does not give a transport coefficient: $\digamma_{\mathrm{ex}}$ has no value, no sign and no microphysical expression.
- It does not derive $\Gamma$: the scalar's supplier is the block's open item 1.
- It does not write the exchange's second-order (causal) form: the exchange is first-order wherever it is written at all.

The exchange $Q^\nu$ is the medium's; the conserved current of the layer it exchanges with is the excitation layer's, (O6), and its continuity is the probability fluid's.

**The probability fluid and the excitation content.** The probability fluid of the fluid corpus is the polar reading of one element of $\mathbb B$ at each event, a function of its eight real data alone, and it carries no equation of its own. This block labels that element the **excitation content**: its equation is the excitation layer, (O6), $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=0$, with the polar word, the pair and $\digamma_{\mathrm{qnt}}$, recorded as the corpus's and imported ([The Equations of the Particle Ocean](the-equations-of-the-particle-ocean-an-ocean-with-a-tide-and-no-water.html), [The Drops and the Water](the-drops-and-the-water-the-excitation-layer-the-two-wave-speeds-and-the-selection-gap-in-equation-language.html)). So **the probability fluid describes the excitation content on the medium, and is not the medium**: the medium's only wave equation is the metric's, (O5), the water's own wave equation is the one the ocean lacks, and identity is refused on five counts — carrier, variables, frame, domain, order ([The Spacetime Medium and the Probability Fluid](the-spacetime-medium-and-the-probability-fluid-constitutive-response-constituent-substance-and-the-excitation-content.html)). The relation is a labelling and not a derivation: no source $T_{\imath\jmath}$ from the excitations' stress in (O5), no coefficient from the grain in (O6), the sectors coupling only through the Lorentz rotor conjugation — the two absences being the selection gap written as equations. It gives no Born weight, no frequency and no stochastic law ([Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), §*The Excitation Content and the Probability Fluid*).

## Summary

- The continuity has one covariant form, $\nabla_\mu(nu^\mu)=\Gamma n$, and the FLRW equation is its $u$-component; $\Gamma=n^{-1}\nabla_\mu(nu^\mu)=\dot n/n+\theta$ is a scalar, and the fixed point $g=3$ reads $\Gamma=\theta$, i.e. $\dot n=0$.
- Because $\Gamma$ is a scalar, the equation of state $w_{\mathrm{eff}}=-\Gamma/(3\theta)$ and the bound $\lvert\Gamma/\theta-3\rvert<0.06$ are rest-frame statements; a supplier for $\Gamma$ must be a scalar.
- The exchange's background limit fixes one component, $Q^\mu u_\mu=-\Gamma(\rho+p)$; the transverse part is invisible on a homogeneous isotropic background and is not fixed by any corpus condition.
- **The underdetermination.** $Q^\mu=\Gamma(\rho+p)u^\mu+W^\mu$ with $W^\mu u_\mu=0$ and vanishing on FLRW reproduces the corpus's equation for every such $W$: the covariant completion of the exchange is fixed up to one transverse vector field (three functions), or one scalar function $\digamma_{\mathrm{ex}}$ if it is taken as a gradient.
- The two natural candidates are the pure-flow exchange $Q^\mu=\Gamma(\rho+p)u^\mu$ and the flow exchange plus a transverse gradient $-\digamma_{\mathrm{ex}}\partial^\mu_\perp\rho$; nothing in the corpus chooses between them.
- **The failure case.** The covariance of the continuity is forced and the covariance of the exchange is an ansatz; the ambiguity is dead where the model lives — in the dark branch $Q^\mu=0$ and $\partial^\nu\rho_d=0$, the stress being exactly $\Lambda g^{\mu\nu}$ — and lives everywhere the baryon branch or a departure from homogeneity does.

## Summary of Notation

| symbol | reading |
|---|---|
| $u^\mu$, $\theta$ | the matter congruence; its expansion $\theta=\nabla_\mu u^\mu=3H$ on FLRW |
| $n$ | excitation number density in the rest frame of $u$ |
| $\Gamma$ | scalar creation rate, $\Gamma=n^{-1}\nabla_\mu(nu^\mu)=\dot n/n+\theta$ |
| $g$ | $\Gamma/H$; the fixed point $g=3$ is $\Gamma=\theta$ |
| $h^{\mu\nu}$, $\partial^\mu_\perp$ | transverse projector; transverse gradient |
| $Q^\mu$, $W^\mu$ | exchange, $Q^\mu u_\mu=-\Gamma(\rho+p)$; its transverse ambiguity |
| $\digamma_{\mathrm{ex}}$ | the exchange's transverse transport coefficient; unfixed |
| $\rho+p$, $\rho_d$ | enthalpy density of the matter sector; the dark density, $\partial^\nu\rho_d=0$ |
| $T^{\mu\nu}_m$, $T^{\mu\nu}_{\mathrm{create}}$ | matter stress; creation stress, pure tension in the dark branch |

## Further Reading

- [The Creation Tension and Its Conservation](the-creation-tension-and-its-conservation.html), for $\nabla_\mu T^{\mu\nu}_{\mathrm{tot}}=0$, the exchange $\pm Q^\nu$ and the combined sector.
- [Creation Pressure and the Two Branches](creation-pressure-and-the-two-branches.html), for the balance the $u$-component of the exchange reproduces.
- [The Rate the Fixed Point Forces: $\Gamma\propto H$ and the No-Go for a Grain-Scale Rate](the-rate-the-fixed-point-forces-gamma-proportional-to-h-and-the-no-go-for-a-grain-scale-rate.html), for the scalar's functional form.
- [What the Ocean Conserves: Two Continuities, the Winding, and the Absent Wave Action](what-the-ocean-conserves-two-continuities-the-winding-and-the-absent-wave-action.html), for the two continuities distinguished.
- [The Local Entropy Current](the-local-entropy-current.html), for the second law that would fix the sign of a transverse transport coefficient.
- [The Euler and Continuity Equations in Biquaternionic Form](the-euler-and-continuity-equations-in-biquaternionic-form.html), for the fluid equations in the corpus's letters.
- [The Equations of the Particle Ocean: The Status Ledger](the-equations-of-the-particle-ocean-the-status-ledger.html), for the status of this ansatz among the rest.
- [Ocean-Particle Theory: Transient Excitations, Records and the Selection Gap](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), for the block this article belongs to.
