# __The Classical Limit as a Coherent State__

----> <a href="the-classical-limit-as-a-coherent-state_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The classical field is the expectation value of the quantised field in a **coherent state**, and the state is one in which the annihilation operators' eigenvalues are the classical amplitudes. The limit $\frac{1}{2\pi}\to0$ is not a separate axiom; it is the statement that the coherent state's spread is $\sqrt{\frac{1}{2\pi}}$ and its mean is $O(1)$.

**Why the article is the category's closing argument.** Because the whole category has moved from the classical functional (1.1) to the quantised fields (§3) to the loops (§5), and the classical limit is the way back. If the limit did not reproduce the functional, the promotion would have changed the theory; the article shows that it does not.

**Why a coherent state and not a number eigenstate.** Because a number eigenstate has a definite particle number and an indefinite phase, and a classical field has a definite phase and an indefinite number. The coherent state is the one with the right trade-off, and it is the closest quantum state to a classical field.

**What the article does not do.** It does not derive the coherent state from the functional, and it does not discuss the classical limit of the *gravitational* sector (which the corpus's other blocks do). It constructs the state, shows the limit, and states what the limit preserves.

**Standing.** The quantised fields of §3, the promotion of 2.3, and the functional of 1.1.

## The Coherent State

**The definition.** For a mode with annihilation operator $a$, the coherent state $|\alpha\rangle$ satisfies $a|\alpha\rangle=\alpha|\alpha\rangle$, with $\alpha$ a complex number.

**The construction.**

$$
|\alpha\rangle=e^{-|\alpha|^{2}/2}\sum_{n=0}^{\infty}\frac{\alpha^{n}}{\sqrt{n!}}|n\rangle .
$$

**Why the Poissonian weights.** Because the state is the eigenstate of $a$, and expanding in number states gives the Poisson distribution with mean $|\alpha|^{2}$. The distribution's width is $\sqrt{|\alpha|^{2}}$, which is the state's spread.

**Why the state is the classical one.** Because its expectation values are the classical amplitudes and its uncertainties are minimal — the product $\Delta q\,\Delta p=\frac{1}{2\pi}/2$, the uncertainty principle's lower bound. No state is closer to a point in phase space, and the coherent state is the closest.

**Why the phase is definite.** Because $\alpha$ has a phase, and the state's expectation of the field oscillates with that phase. A number eigenstate's expectation is zero; the coherent state's is the classical oscillation.

## The Field's Expectation

**The statement.**

$$
\langle\alpha|\phi_{\mathrm{fop}}(r)|\alpha\rangle=\phi_{\text{cl}}(r),
$$

with $\phi_{\text{cl}}$ the solution of the classical equation.

**Why the expectation is the classical solution.** Because the field operator is a sum of $a$ and $a^{\dagger}$, and in the coherent state $a\to\alpha$ and $a^{\dagger}\to\alpha^{*}$. The expectation is therefore the mode expansion with the classical amplitudes substituted, which is the classical solution.

**Why the substitution is exact and not approximate.** The coherent state is an eigenstate of $a$, so the substitution is an equality and not a mean-field approximation. The state's *fluctuations* are the quantum corrections, and they are separate from the mean.

**Why the fluctuations are $\sqrt{\frac{1}{2\pi}}$.** The state's width in $\phi$ is $\sqrt{\frac{1}{2\pi}/(2\omega)}$ per mode, which vanishes as $\frac{1}{2\pi}\to0$. The mean is $O(1)$, so the relative fluctuation is $\sqrt{\frac{1}{2\pi}}$, and the limit is the mean.

## The Limit

**The statement.** As $\frac{1}{2\pi}\to0$ with the classical action fixed, the quantum theory's predictions reduce to the classical ones.

**The mechanism.** The path integral's saddle point is the classical solution, and the fluctuations around it are $\frac{1}{2\pi}$-suppressed. The coherent state is the saddle point's quantum representative, and the limit is the saddle-point approximation's exactness.

**Why the limit is not a theorem about all states.** A number eigenstate has no classical limit: its field expectation is zero and its fluctuations are $O(1)$. The limit is a statement about *coherent* states, and the article's scope is the states that have one.

**Why the limit's existence is the promotion's consistency.** If the limit did not exist, the promotion would have changed the theory's classical content, and the bracket-to-commutator map would not be a quantisation. The limit's existence is the map's defining property.

## What the Limit Preserves

**The equations of motion.** The expectation obeys the classical equation to leading order in $\frac{1}{2\pi}$, because the saddle point does. The corpus's 1.1 functional's Euler–Lagrange equations are the limit's equations.

**The symmetries.** The $U(1)$ survives, and the coherent state's phase is the symmetry's parameter. The Ward identities are the symmetry's quantum consequences, and their classical limit is the current's conservation.

**The parameters.** The four numbers are the same. The limit does not change them, because the promotion did not (2.4).

**The carriers.** The three fields are the same. The limit does not merge them or split them.

**What the limit does not preserve.** The statistics. A coherent state of fermions does not exist in the ordinary sense — the fermionic coherent state is Grassmann-valued — and the classical limit of a fermion field is a Grassmann number, not a function. The article notes the exception and 9.2's ledger records it.

## The Fermionic Exception

**The statement.** The fermion's classical limit is a Grassmann-valued field, not a commuting function.

**Why.** Because the fermion's annihilation operators anticommute, and a coherent state's eigenvalue must anticommute with the operator. The eigenvalue is therefore Grassmann-valued, and the classical field is a Grassmann number.

**What the exception means.** The fermion has no ordinary classical limit. Its "classical" description is the Dirac equation's spinor solution, which is a *one-particle* object and not a field's expectation. The distinction is the same distinction as 7.5's truncation: the one-particle picture is not the field's classical limit.

**Why the exception is not a defect.** Because it is the statistics' consequence. A fermion field cannot have a commuting classical limit without violating the anticommutation, and the Grassmann limit is the correct one. The exception is the theory's consistency, not its failure.

**What the bosons do.** The photon and the scalar have ordinary coherent states, and their limits are the classical fields. The article's main construction applies to them, and the fermion is the exception that proves the rule.

## Why This Closes the Category

**The arc.** The category began with a functional (1.1), promoted its brackets (2.3), built its quantised fields (§3), computed its loops (§5), and now returns to the functional via the coherent state. The return is the statement that the promotion was a *quantisation* and not a replacement.

**The consistency.** Every step of the arc is a computation, and the arc's closure is the statement that the computations agree. The coherent state's expectation is 1.1's solution; the loops' divergences are 6.1's counterterms; the running is 5.1's residue. The arc's closure is the category's self-consistency.

**What the closure does not claim.** It does not claim that the category is complete. The absences of 1.1 are still absent, the limits of 6.5 are still limits, and the display is still out of reach (9.1). The closure is the *internal* consistency of the model's scope, and the scope's boundaries are 6.5's table.

**What a reader should take away.** That the model is a consistent quantum theory of its three carriers, with a classical limit that reproduces its functional, and that its consistency is checkable at every step. The checkability is the category's claim, and the coherent state is its last check.

## The Construction, Written Out

**The displacement operator.** $D(\alpha)=\exp(\alpha a^{\dagger}-\alpha^{*}a)$ is unitary, and $D^{\dagger}aD=a+\alpha$. The coherent state is $D(\alpha)|0\rangle$, and the displacement is the reason the state's mean field is the classical one.

**The expectation of the field.** With $\phi_{\mathrm{fop}}=\sum_k(2\omega_k)^{-1/2}(a_k e^{ikx}+a_k^{\dagger}e^{-ikx})$, the expectation in $\prod_k|\alpha_k\rangle$ is the same sum with $\alpha_k$ in place of $a_k$. The substitution is exact, and the sum is the classical solution with the classical amplitudes.

**The variance.** The variance in $\phi_{\mathrm{fop}}$ is $\sum_k(2\omega_k)^{-1}\frac{1}{2\pi}$, and it is independent of $\alpha$. The mean grows with $|\alpha|$ and the variance does not, so the relative fluctuation is $\frac{1}{2\pi}/(2\omega|\alpha|^{2})^{1/2}$ and it vanishes as $\frac{1}{2\pi}\to0$ at fixed classical amplitude.

**The energy.** The state's energy is $\sum_k\omega_k|\alpha_k|^{2}$ plus the zero-point sum, and the first term is the classical field's energy. The zero-point sum is the vacuum's, and the article's limit keeps the first and drops the second's relative size.

**The phase.** The state's phase advances as $e^{-i\omega t}$, and the field's expectation oscillates with it. The oscillation is the classical field's time dependence, and the phase's definiteness is the coherent state's.

**The overcompleteness.** The coherent states form an overcomplete basis, and the resolution of the identity is an integral over $\alpha$ with a Gaussian weight. The overcompleteness is the reason the states can represent every classical configuration, and the Gaussian weight is the measure.

## The Reader's Objections

**"Why not a number eigenstate?"** Because a number eigenstate's field expectation is zero, and a classical field is not zero. The number state has a definite particle count and an indefinite phase, and the classical field needs the opposite trade-off.

**"Is the classical limit a theorem?"** It is a theorem about coherent states, not about all states. A state with a macroscopic superposition has no classical limit in this sense, and the article's scope is the states that have one.

**"Why is the fermion's limit Grassmann-valued?"** Because the fermionic annihilation operators anticommute, and an eigenstate's eigenvalue must anticommute with them. The eigenvalue is therefore a Grassmann number, and the "classical" field is Grassmann-valued.

**"Does the limit recover the loops' corrections?"** No. The limit is $\frac{1}{2\pi}\to0$ at fixed classical action, and the loops are the $\frac{1}{2\pi}$-corrections. The limit recovers the tree-level functional, and the loops are the limit's beyond.

**"Why does the limit matter for the category?"** Because it is the consistency check on the promotion. If the promotion changed the classical theory, the limit would not recover the functional, and the category's arc would not close.

## The Photon's Coherent State

**The construction.** A coherent state of the electromagnetic field is a product over modes of displaced vacua, one per polarisation. The displacement's magnitude is the mode's classical amplitude, and its phase is the field's phase.

**The expectation.** The electric and magnetic fields' expectations are the classical fields, and their commutators' expectations give the uncertainty relations. The state is as classical as a quantum state can be.

**The polarisation.** Each mode has two polarisations, and each gets its own displacement. A classical wave with definite polarisation is a product of two coherent states with a fixed relative phase.

**The limit.** Taking the displacement large at fixed $\frac{1}{2\pi}$ times the intensity gives the classical Maxwell field. The limit is the same as the scalar's, applied mode by mode.

**The laser.** A laser's output is the standard physical realisation: many photons in one mode with a definite phase, which is a coherent state. The classical limit is not a fiction; it is a laboratory condition.

**The check.** The expectation of Maxwell's equations in the coherent state is Maxwell's equations. That is the statement the limit must deliver, and it does.

## Summary

The classical field is the coherent state's expectation, the state's spread is $\sqrt{\frac{1}{2\pi}}$, and the limit is the mean. The limit preserves the equations, the symmetries, the parameters and the carriers; it does not preserve the statistics, and the fermion's limit is Grassmann-valued. The arc from functional to quantised fields and back is the category's self-consistency.

## Summary of Notation

| symbol | meaning |
|---|---|
| $|\alpha\rangle$ | the coherent state |
| $a|\alpha\rangle=\alpha|\alpha\rangle$ | the eigenstate condition |
| $\Delta q\,\Delta p=\frac{1}{2\pi}/2$ | the minimal uncertainty |
| $\phi_{\text{cl}}$ | the classical field |
| Grassmann number | the fermionic classical limit |

## Further Reading

- *The Promotion: One Substitution, Two Statistics*, the map whose consistency this article checks.
- *Fock Space and Creation/Annihilation Operators in Biquaternionic Form*, the states the coherent state is built from.
- *Native and Imported: What the Algebra Supplies per Carrier*, the ledger the fermionic exception feeds.
- *The Model: One Lagrangian, Three Carriers, and One Charge*, the functional the limit returns to.
