# __Biquaternion Information Thermodynamics: Erasure, Work and the Demon__

## Introduction

This article connects three quantities inside the biquaternion algebra: the entropy of a state, the free energy relative to a Gibbs reservoir, and the work carried by a feedback protocol. The central statement is the Landauer bound in its exact finite-dimensional form:
$$
W_{\mathrm{cost}}\ \ge\ F_\beta(\sigma)-F_\beta(\tilde\rho),
\qquad
F_\beta(\tilde\rho)=\langle H\rangle_{\tilde\rho}-\frac1\beta S(\tilde\rho),
$$
for a state $\tilde\rho$ carried to $\sigma$ while in contact with a reservoir at inverse temperature $\beta$. When the Hamiltonian is degenerate and $\tilde\rho$ is erased to a pure state, the bound reduces to $W_{\mathrm{cost}}\ge\beta^{-1}S(\tilde\rho)$, which is $k_BT\ln2$ for one bit.

The conventions are those of *Biquaternion Gibbs States and the Modular Hamiltonian* and *Biquaternion Information Theory: States, Entropy and Relative Entropy*. In this article $k_B=1$, so temperature is $T=\beta^{-1}$ and work is measured in units of $T$; a bit costs $\beta^{-1}\ln2$.

## Erasure

**Definition.** An **erasure** of a system to a fixed pure state $P$ is the reset channel
$$
\mathcal R_P(\tilde\rho)=P\,2\,\mathrm{Sc}(\tilde\rho)=P,
$$
where $P$ is a rank-one projection. More generally, an erasure to a state $\sigma$ is any channel that maps every input to $\sigma$.

**Proposition (entropy cost).** If the system Hamiltonian is degenerate, $H=0$, then any erasure $\tilde\rho\mapsto\sigma$ changes the entropy by $S(\sigma)-S(\tilde\rho)$ and requires work at least
$$
W_{\mathrm{cost}}\ge \frac{1}{\beta}\bigl(S(\tilde\rho)-S(\sigma)\bigr).
$$
In particular, erasing a maximally mixed qubit to a pure state requires at least $\beta^{-1}\ln2$.

*Proof.* The free energy at $H=0$ is $F_\beta(\tilde\rho)=-\beta^{-1}S(\tilde\rho)$. The work bound is $F_\beta(\sigma)-F_\beta(\tilde\rho)=\beta^{-1}(S(\tilde\rho)-S(\sigma))$, and for $\tilde\rho=e_t/2$, $S(\tilde\rho)=\ln2$ while $S(\sigma)=0$.

**Proof of the general work bound.** Model the system plus reservoir by a unitary $U$ on the joint system. The work supplied to the system is the change in total energy. The second law for the reservoir, or equivalently the nonnegativity of the relative entropy of the final reservoir state against its Gibbs state, gives
$$
W_{\mathrm{cost}}\ge \Delta\langle H\rangle-\frac1\beta\Delta S
 =F_\beta(\sigma)-F_\beta(\tilde\rho).
$$
Equality is approached by a quasistatic protocol. This is the finite-dimensional form of the Landauer principle; it is the same variational inequality as the Gibbs variational principle of *Biquaternion Gibbs States*.

**Work versus heat.** The bound is on work supplied to the system. A protocol may release heat to the reservoir; if the system entropy decreases, the reservoir entropy increases by at least the same amount, and the heat is at least $T\Delta S$.

## The Qubit Example

Let
$$
H=\omega\widetilde\Pi_{\mathrm{id},-},\qquad \widetilde\Pi_{\mathrm{id},-}=\frac12(e_t-i\vec e_z),
$$
and take a state
$$
\tilde\rho=p\widetilde\Pi_{\mathrm{id},+} +(1-p)\widetilde\Pi_{\mathrm{id},-},
\qquad p\in[0,1].
$$
Its mean energy is $(1-p)\omega$, so its free energy is $F_\beta(\tilde\rho)=(1-p)\omega-\beta^{-1}h_{\mathrm{nat}}(p)$.

**Erasure to the ground projection $\widetilde\Pi_{\mathrm{id},+}$.** Since $F_\beta(\widetilde\Pi_{\mathrm{id},+})=0$,
$$
W_{\mathrm{cost}}\ge -F_\beta(\tilde\rho)
 =-(1-p)\omega+\frac1\beta h_{\mathrm{nat}}(p).
$$
At $p=1/2$ and $\omega=0$ this is $\beta^{-1}\ln2$, the one-bit Landauer cost. At $\omega\ne0$ the first term accounts for the energy released when the excited population relaxes to the ground projection, while the second term is the entropy cost.

**Numerical check.** Take $p=3/4$ and $\omega=0$. Then
$$
W_{\mathrm{cost}}\ge \frac1\beta h_{\mathrm{nat}}\!\left(\frac34\right)
 \approx\frac{0.562335}{\beta}
 =0.811278\,\beta^{-1}\ln2.
$$
The state has $0.811278$ bits of entropy, and the cost is correspondingly $0.811278$ of the one-bit cost. For $p=1$, both entropy and cost vanish.

## The Szilard Engine and the Demon

**The cycle.** A single maximally mixed qubit represents a particle in a two-cell box, one cell per Peirce projection $\widetilde\Pi_{\mathrm{id},+},\widetilde\Pi_{\mathrm{id},-}$, with the two cells of equal volume. A measurement in the Peirce basis gives one classical bit $X$ telling which cell contains the particle. The feedback protocol then couples the occupied half-box to the reservoir at temperature $T=\beta^{-1}$ and lets it expand isothermally to the full box, extracting
$$
W_{\mathrm{ext}}=\int_{V/2}^{V}\frac{T}{V'}\,dV'=T\ln2=\beta^{-1}\ln2.
$$
The expansion is isothermal, so the work comes from heat supplied by the reservoir while the particle's internal energy is unchanged.

**Why the second law is not violated.** The measurement produces a record $X$ correlated with the system. The record must eventually be erased to complete the cycle. Erasing the record, which initially has entropy $\ln2$, costs at least $\beta^{-1}\ln2$ by the erasure bound. The net work of the full cycle is therefore
$$
W_{\mathrm{net}}\le W_{\mathrm{ext}}-W_{\mathrm{erase}}\le0.
$$

**The information balance.** More generally, if a measurement outcome $X$ carries mutual information $I(X:S)$ with the system, the work that can be extracted by feedback is bounded by
$$
W_{\mathrm{ext}}\le \frac{1}{\beta}I(X:S).
$$
The record is a physical system with its own entropy; the mutual information counts the correlation that the feedback can convert into work. Erasing the record removes that correlation and pays the corresponding entropy cost. The demon is not a violation of the second law; it is a bookkeeping of the memory.

**A biased state.** For $\tilde\rho=\frac12(e_t+i r\vec e_z)$ the outcome probabilities are $p_\pm=(1\pm r)/2$ and
$$
I(X:S)=h_{\mathrm{nat}}\!\left(\frac{1+r}{2}\right)=S(\tilde\rho)
$$
for a measurement in the Peirce basis, because the measurement is a rank-one projective measurement with no disturbance of the diagonal state. Thus the extractable work is at most $\beta^{-1}S(\tilde\rho)$. At $r=1$, the state is pure, $S=0$, and no work is available; at $r=0$, the extractable work is $\beta^{-1}\ln2$.

## The Ledger

| process | work | entropy change |
| --- | --- | --- |
| erase $\tilde\rho$ to pure ($H=0$) | $W\ge\beta^{-1}S(\tilde\rho)$ | $S$ decreases by $S(\tilde\rho)$ |
| erase one bit | $W\ge\beta^{-1}\ln2$ | one bit removed |
| feedback with record $X$ | $W_{\mathrm{ext}}\le\beta^{-1}I(X:S)$ | correlation converted |
| erase record | $W\ge\beta^{-1}I(X:S)$ | correlation removed |
| full demon cycle | $W_{\mathrm{net}}\le0$ | total entropy nondecreasing |

The balance is exact in the finite-dimensional algebra. It requires no thermodynamic limit and no classical approximation; it is the variational principle for the Gibbs state applied to the system, the reservoir, and the memory together.

## Summary

Landauer erasure of a biquaternion state $\tilde\rho$ to a pure state at degenerate Hamiltonian costs at least $\beta^{-1}S(\tilde\rho)$, and at general Hamiltonian the cost is the free-energy difference $F_\beta(\sigma)-F_\beta(\tilde\rho)$. A feedback measurement can extract at most $\beta^{-1}I(X:S)$, and erasing the record costs at least the same amount, so the demon's full cycle obeys the second law. The one-bit cost is $\beta^{-1}\ln2$.

## Further Reading

- [Biquaternion Gibbs States and the Modular Hamiltonian](biquaternion-gibbs-states-and-the-modular-hamiltonian.html). Free energy and the variational principle.
- [Biquaternion Thermality: KMS States and the Modular Flow](biquaternion-thermality-kms-states-and-the-modular-flow.html). The thermal state and its KMS characterization.
- [Biquaternion Measurements: POVMs, Effects and the Positive Cone](biquaternion-measurements-povms-effects-and-the-positive-cone.html). The measurement that produces the demon's record.
- [Gibbs States and the Modular Hamiltonian](gibbs-states-and-the-modular-hamiltonian.html). The general Part III treatment of the free-energy identity.
- [Landauer's Principle and the Material–Informational Exchange in Biquaternionic Form](../articles_physics/landauers-principle-and-the-material-informational-exchange-in-biquaternionic-form.html). The physical adaptation of erasure and the exchange rate.
- [Maxwell's Demon and the Informational Sector in Biquaternionic Form](../articles_physics/maxwells-demon-and-the-informational-sector-in-biquaternionic-form.html). The demon, the record and the two-sector ledger.
- [Energy and Information: Four Conservation Laws from One Identity](../articles_physics/energy-and-information-four-conservation-laws-from-one-identity.html). The ledger reading of energy and information.
