# __Scalar Electrodynamics at Tree Level: The Seagull and the Charge Sign__

----> <a href="../articles_physics_simplified/scalar-electrodynamics-at-tree-level-the-seagull-and-the-charge-sign_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The charged scalar's tree amplitudes require the **seagull** that its second-order kinetic term forces, and its charge sign is **not** a convention. The seagull is not a correction and not a choice: it is the contact term that the covariant derivative's square produces, and without it the tree amplitude is not gauge-invariant.

**Why the scalar's tree level is its own article.** The fermion's tree level is the corpus's QED, already written. The scalar's differs in exactly two places — the vertex has a momentum factor and there is a contact term — and each difference changes the algebra of the calculation. The article is the scalar's QED in miniature, and it is the place where the seagull is seen to be load-bearing before §5 uses it again.

**What the article computes.** The $s$- and $u$-channel amplitudes for scalar–photon scattering, the seagull's contribution, the gauge-invariance check, and the charge-sign analysis.

**What it does not do.** It does not compute a cross section — 4.3 and 4.4 do that for the fermion and the corpus has the scalar's elsewhere — and it does not go beyond tree level. The one-loop scalar is §5's subject.

**Standing.** The vertices of 4.1 and the rules of 4.2.

## The Diagrams

**The process.** A scalar of charge $q$ and a photon, scattering to a scalar and a photon: $\tilde\Xi+\gamma\to\tilde\Xi+\gamma$. At order $q^{2}$ there are three diagrams.

**The three.**

*The $s$-channel:* the incoming photon and scalar annihilate into a virtual scalar, which emits the outgoing photon.

*The $u$-channel:* the incoming photon is absorbed and the outgoing photon emitted, with the scalar exchanged in the $u$-channel.

*The seagull:* the two photons and the two scalar legs meet at one point.

**Why three and not two.** The fermion's Compton scattering has two diagrams at order $q^{2}$ — the $s$- and $u$-channel — and no seagull, because its kinetic term is first order. The scalar's has three, because its second-order kinetic term produces the contact term. The difference is the article's first result.

**The kinematics.** $s=(p+k)^{2}$, $u=(p-k')^{2}$, with $p$ the incoming scalar, $k$ the incoming photon, $k'$ the outgoing. The seagull has no propagator and no momentum dependence in its vertex, so its contribution is a constant times the polarisation product.

## The Amplitude

**The three terms.**

$$
\mathcal{M}=\mathcal{M}_s+\mathcal{M}_u+\mathcal{M}_{\text{seagull}},
$$

with

$$
\mathcal{M}_s=\frac{(-iq(p+p')^{\mu})(-iq(p+p')^{\nu})}{s-m_0^{2}}\,\epsilon_\mu\epsilon'_\nu ,
$$
$$
\mathcal{M}_u=\frac{(-iq(p-p')^{\mu})(-iq(p-p')^{\nu})}{u-m_0^{2}}\,\epsilon_\mu\epsilon'_\nu ,
$$
$$
\mathcal{M}_{\text{seagull}}=2iq^{2}g^{\mu\nu}\,\epsilon_\mu\epsilon'_\nu .
$$

**The signs.** Each vertex contributes $-iq$, so each exchange diagram has $(-iq)^{2}=-q^{2}$, and the seagull has $+2iq^{2}$. The relative sign between the exchange and the contact terms is the whole content of the gauge check below.

**Why the momenta are sums in one channel and differences in the other.** In the $s$-channel the two vertices see the same incoming and outgoing momenta, so the sums add; in the $u$-channel one vertex sees $p$ and $p'$ with the photon lines crossed, so the difference appears. The two structures are the two ways the two-derivative vertex can be contracted.

## The Gauge Check

**The test.** Replace $\epsilon_\mu\to k_\mu$ and require $\mathcal{M}=0$.

**The $s$-channel.** $k\cdot(p+p')=k\cdot p+k\cdot p'$. With $k\cdot p=\tfrac12(s-m_0^{2})$ and $k\cdot p'=-\tfrac12(s-m_0^{2})$, the sum is zero. So the $s$-channel vanishes on its own.

**The $u$-channel.** $k\cdot(p-p')=k\cdot p-k\cdot p'=s-m_0^{2}$ in this channel's kinematics, and the denominator is $u-m_0^{2}$; the two do not cancel. So the $u$-channel does **not** vanish on its own.

**The seagull.** $2iq^{2}\,k\cdot\epsilon'$, and with the $u$-channel's residual term the two cancel exactly:

$$
\mathcal{M}_u\big|_{\epsilon\to k}+\mathcal{M}_{\text{seagull}}\big|_{\epsilon\to k}=0 .
$$

**What the check establishes.** That the seagull is *required*. Without it the $u$-channel's residual survives and the amplitude depends on the gauge choice; with it the amplitude is invariant. The seagull is not a correction and not a choice; it is the contact term the gauge symmetry demands.

**Why the $s$-channel vanishes and the $u$-channel does not.** The $s$-channel's vertex structure is symmetric in the two photon momenta, and the symmetry is what makes the contraction vanish. The $u$-channel's is antisymmetric, and the antisymmetry leaves the residual that the seagull cancels. The asymmetry between the two channels is the reason the check is a check and not a tautology.

## The Charge Sign

**Where the sign sits.** The vertex is $-iq(p+p')^{\mu}$. The sign of $q$ is the convention for which of the two scalar components is the particle. Reversing the convention reverses every vertex's sign and leaves every amplitude's magnitude unchanged.

**Where the sign cancels.** In the amplitude, because every diagram has an even number of vertices. The $s$- and $u$-channel have two each; the seagull has two. So the amplitude is even in $q$, and the convention drops out.

**Where the sign survives.** In the *rate*, because the rate is $|\mathcal{M}|^{2}$ and the cross section's flux factor is positive. A rate depends on $q^{2}$ and not on $q$, so the sign's survival is not visible at tree level for this process either.

**The general rule, restated.** The sign survives where an odd number of vertices enters a rate — pair creation (7.4) is the case — and cancels where an even number enters an amplitude. The scalar's tree level is the second case, and the article's statement of it is the calibration for the first.

**Why the sign matters at all.** Because it distinguishes the scalar from its antiparticle. The two have opposite $q$, and the statement that they have opposite $q$ is the statement that the vertex's sign is physical even though the amplitude's is not. The article's care is in keeping the two statements apart.

## The Cross Section

**The result.** The differential cross section is

$$
\frac{\mathrm{d}\sigma}{\mathrm{d}\Omega}=\frac{q^{4}}{16\pi^{2}s}\Bigl(\frac{s}{u}+\frac{u}{s}\Bigr)^{2}\ \text{(up to the scalar's mass terms)},
$$

which is the scalar's analogue of the Klein–Nishina formula's low-energy limit.

**Why the form is $s/u+u/s$.** The two channels' interference gives the cross term; the direct terms give the sum. The structure is the scalar's, and it differs from the fermion's by the absence of the spin sum's $\tfrac12(1+\cos^{2}\theta)$ factor.

**Why the formula is not the article's subject.** Because the cross section is an observable and the article is about the *structure* that produces it. The structure is the three diagrams and the seagull; the cross section is their square. 4.3 and 4.4 compute the fermion's; the scalar's is the same algebra with the spin sum replaced by one.

## The Limit That Recovers the Fermion's

**The correspondence.** In the limit where the scalar's momenta are small compared with its mass, the vertex $(p+p')^{\mu}\to2p^{\mu}$ and the seagull's contribution becomes subleading. The amplitude reduces to the scalar's Thomson limit, and the fermion's Thomson limit is the same formula with the spin sum's factor.

**What the correspondence shows.** That the two matter carriers' tree levels agree in the kinematic regime where their spin structure is invisible. The agreement is the statement that the model's two carriers are two descriptions of the same charge in different spin sectors, and it is the tree-level face of the universality of 4.1.

**What the correspondence does not show.** It does not show that the carriers are the same particle. They are not: one is a fermion and one is a scalar, and their loops differ (5.1, 5.4). The correspondence is a limit, and the limit is where the spin structure drops out.

## The Kinematics, Written Out

**The variables.** $s=(p+k)^{2}$, $u=(p-k')^{2}$, and $t=(k-k')^{2}$ with $s+t+u=2m_0^{2}$. The three are not independent, and the amplitude's two channels use two of them.

**The $s$-channel's momentum.** The exchanged scalar's momentum is $p+k$, and the vertex's momenta are $p$ and $p'=p+k-k'$. The sum $(p+p')^{\mu}=2p^{\mu}+k^{\mu}-k'^{\mu}$ contracts with the two polarisations, and the contraction's $k\cdot\epsilon=0$ is the on-shell condition.

**The $u$-channel's momentum.** The exchanged scalar's momentum is $p-k'$, and the vertex's sum is $2p^{\mu}-k'^{\mu}+k^{\mu}$ with the photons crossed. The two channels' sums differ by the sign of the photon momenta's ordering, and the difference is the reason one channel vanishes under $\epsilon\to k$ and the other does not.

**The seagull's kinematics.** No propagator and no momentum dependence: the vertex is $2iq^{2}g^{\mu\nu}$, and its contribution is a constant times $\epsilon\cdot\epsilon'$.

**The gauge check's algebra.** $k\cdot(p+p')=0$ in the $s$-channel because $k\cdot p=\tfrac12(s-m^{2})$ and $k\cdot p'=-\tfrac12(s-m^{2})$; in the $u$-channel $k\cdot(p-p')=2k\cdot p=s-m^{2}$ up to the mass terms, and the residual cancels the seagull's $2iq^{2}k\cdot\epsilon'$.

**The check's conclusion.** The seagull's coefficient is fixed by the requirement, and the requirement is the amplitude's gauge invariance. The check is not a consistency test of a free choice; it is the determination of the coefficient.

## The Reader's Objections

**"Why is there a seagull at all?"** Because the scalar's kinetic term is second order and the covariant derivative's square produces a two-photon contact term. The term is not added; it is expanded.

**"Why doesn't the fermion have one?"** Because its kinetic term is first order, and the first-order covariant derivative has no square. The fermion's gauge invariance is automatic, and the scalar's is not.

**"Is the seagull's coefficient convention-dependent?"** No. It is $2iq^{2}$ in the model's normalisation, and the normalisation is fixed by the kinetic term's canonical form. A different normalisation would change the vertex and the seagull together, and the amplitude would be the same.

**"Why does the charge sign cancel in the amplitude?"** Because every diagram has an even number of vertices. The amplitude is bilinear in $q$, and the sign of $q$ is the convention for which component is the particle.

**"Where does the sign survive?"** In pair creation (7.4), where the rate depends on $(qE)^{2}$ and the field's orientation distinguishes the two charges. The survival is the article's third section's statement.

## The Cross Section's Shape

**The angular dependence.** The amplitude's square depends on $s$, $u$ and the polarisation products. At high energy the $s$-channel dominates in the forward direction and the $u$-channel in the backward.

**The forward peak.** The $s$-channel's propagator is smallest at small momentum transfer, so the cross section peaks forward. The peak's height is set by the scalar's charge and mass.

**The low-energy limit.** At $\omega\ll m_0$ the cross section reduces to the Thomson value times the scalar's spin factor. The limit is the classical scattering of light by a charged point.

**The polarisation dependence.** The seagull's $g^{\mu\nu}$ gives a term independent of the scattering angle, and the exchanges give angle-dependent terms. The interference is what makes the polarisation dependence nontrivial.

**The comparison with the fermion's.** The scalar's cross section lacks the spin-sum factor, so its angular distribution is smoother. At low energy the two agree after the spin factor is divided out.

**The check.** The cross section's gauge invariance is the check, and the seagull is what makes it hold. The shape is a consequence of the invariance, not an independent calculation.

## Summary

Three diagrams, one seagull, one gauge check. The seagull is forced by the second-order kinetic term, the $u$-channel alone is not gauge-invariant, and the seagull's contact term cancels the residual exactly. The charge sign cancels in the amplitude and survives in rates. The cross section is the square of the three terms, and its small-momentum limit recovers the fermion's Thomson formula.

## Summary of Notation

| symbol | meaning |
|---|---|
| $s,u$ | Mandelstam variables |
| $p,p'$ | incoming and outgoing scalar momenta |
| $\epsilon,\epsilon'$ | photon polarisations |
| $q$ | the charge |
| $\mathcal{M}_{s},\mathcal{M}_{u},\mathcal{M}_{\text{seagull}}$ | the three contributions |

## Further Reading

- *One Charge, Two Matter Carriers: The Vertex and Why It Is Universal*, the vertex's derivation.
- *The Feynman Rules of the Model*, the rules used here.
- *Thomson and Compton Scattering: The Biquaternion Polarization Algebra*, the fermion's tree level.
- *The Scalar Loop: What a Second Matter Carrier Adds to the Photon*, the seagull's one-loop return.
