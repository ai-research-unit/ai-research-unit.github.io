# __The Mean-Field Gap Equation Above $M_{\mathrm{VR}}$: A Trivial Saddle by Symmetry and Two Self-Energies at Order $1/N$__

----> <a href="../articles_physics_simplified/the-mean-field-gap-equation-above-m-c-a-trivial-saddle-by-symmetry-and-two-self-energies-at-order-one-over-n_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The mean-field action](the-mean-field-action-above-m-c-one-quarter-two-invariants-and-the-effective-potential-at-large-n.html) gives an effective potential on the $(u,w)$ plane whose saddle is the origin. **Is that saddle trivial by the approximation or by the theory, and what do the fluctuations about it carry?**

**The answer.**

$$
\boxed{\;\bar\Xi=0\ \text{at every order in }1/N\ \text{because } V(-\Xi)=V(\Xi);\qquad \delta m^{2}_{15}=\delta m^{2}_{\text{tr}}\ \text{in structure, two numbers and not sixteen}.\;}
$$

**The saddle is exactly trivial, and the exactness is a symmetry's.** The potential has no cubic invariant — $\operatorname{tr}\Xi^{3}$ is dimensionally admissible and is set to zero by declaration — so $V$ is even in $\Xi$ and the origin is stationary at every order. **A gap equation that is trivial by symmetry cannot be made non-trivial by a correction**, and this is the sharpest difference between this category and a condensate's.

**The fluctuations are the article's content.** At the symmetric saddle the fluctuation operator is $\mathrm{U}(4)$-invariant, so its self-energy has **two** independent values and not sixteen: one on the traceless block and one on the trace. **The $15+1$ pattern survives the $1/N$ correction**, and that survival is a statement about the saddle's symmetry and not about the size of the correction.

**The scope.** Above $M_{\mathrm{VR}}$: group $\mathrm{SU}(4)$, vacuum $\Xi=0$, sixteen real scalars, sixteen massless Weyl fields. **$N=4$** and $1/N=25\%$. **The trace-log's zero-point part is not computed anywhere in the corpus**, and this article is careful to separate what it establishes structurally from what would need that sum.

**Position.** Second article of this category: [the action](the-mean-field-action-above-m-c-one-quarter-two-invariants-and-the-effective-potential-at-large-n.html) writes the functional, this one solves the saddle and reads the fluctuations, and [the fluid](the-mean-field-fluid-above-m-c-a-gas-of-quanta-two-invariants-and-the-trace-only-the-scalars-fill.html) reads the thermodynamics.

## The Gap Equation, and Why It Is Trivial at Every Order

**The equation, and the symmetry that decides it.**

$$
\frac{\delta\Gamma}{\delta\bar\Xi}\Big|_{\bar\Xi}=0
\qquad\text{with}\qquad
\Gamma[\bar\Xi]=S_{\mathrm{cl}}[\bar\Xi]+\frac{N}{2}\operatorname{tr}\ln S''[\bar\Xi].
$$

**Every term of $S_{\mathrm{cl}}$ is even in $\Xi$**, since the potential carries $\operatorname{tr}\Xi^{2}$, $(\operatorname{tr}\Xi)^{2}$ and the four quartic invariants, each of even degree. **The trace-log is even too**, because $S''[-\bar\Xi]$ is the same operator as $S''[\bar\Xi]$ under the reflection. **So $\Gamma$ is even and its derivative vanishes at the origin term by term.**

**Three consequences, and the first is the one the corner article states.**

**The saddle does not move.** $\bar\Xi=0$ solves the gap equation at tree level, at one loop, and at every order; **the gap equation has no non-trivial solution above $M_{\mathrm{VR}}$**, and that is a theorem of the potential's parity and not a result of the $1/N$ truncation.

**No mass is generated.** A fermion mass requires $\langle\Xi\rangle\ne0$; with $\bar\Xi=0$ the one-loop self-energy is proportional to $y^{2}\langle\Xi\rangle$ and vanishes. **So the sixteen Weyl fields stay massless at order $1/N$**, which is the mean-field version of [the mass content](the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter.html)'s "declined".

**No Goldstone boson appears**, because nothing is broken; the sixteen scalars all remain massive, fifteen at $\mu_{\Xi}$ and one at $\mu_{\Xi}+4\mu_{s}$, with $1/N$ shifts.

**What the parity costs, and it is worth stating.** The corpus sets $\operatorname{tr}\Xi^{3}$ to zero **because neither phase needs it**; above $M_{\mathrm{VR}}$ that choice is what makes the saddle exactly trivial. **A cubic would put a linear term in $\Gamma'$ and move the saddle off the origin even in the symmetric phase**, so the parity is load-bearing and not decorative.

**The objection.** *An exactly trivial saddle means the gap equation carries no information.* **It carries the information that there is no gap**: the phase has no condensate, no generated mass and no broken symmetry, and these are three separate statements that a non-trivial gap equation would have obscured. **The article's job is to show that the triviality is structural**, and the symmetry argument is that demonstration.

## The Fluctuation Operator at the Saddle

**The Hessian, in the two blocks, at the saddle.**

$$
S''[\bar\Xi=0]=\bigl(-\partial^{2}+\mu_{\Xi}\bigr)\ \text{on the } \mathbf{15},
\qquad
\bigl(-\partial^{2}+\mu_{\Xi}+4\mu_{s}\bigr)\ \text{on the } \mathbf1 .
$$

**Two blocks, because the saddle preserves $\mathrm{U}(4)$** and the $\mathbf{15}\oplus\mathbf1$ split is the decomposition of the scalar's sixteen components under it. **This is [the potential article](the-primordial-potential-one-symmetric-minimum-above-m-c.html)'s quadratic form and it is quoted.**

**The trace-log therefore splits into two traces.**

$$
\frac{N}{2}\operatorname{tr}\ln S''=\frac{N}{2}\Bigl[15\operatorname{tr}\ln\bigl(-\partial^{2}+\mu_{\Xi}\bigr)+\operatorname{tr}\ln\bigl(-\partial^{2}+\mu_{\Xi}+4\mu_{s}\bigr)\Bigr],
$$

**and the fifteen is a multiplicity and not a sum over independent operators.** So the one-loop content of the scalar sector is two determinants, and **the whole $16$ of the scalar's components appears as the two numbers $15$ and $1$.**

**The self-energy corrections, and the reason there are two.**

$$
\delta m^{2}_{\mathbf{15}}=O\bigl(1/N\bigr),\qquad \delta m^{2}_{\mathbf1}=O\bigl(1/N\bigr),
$$

**with coefficients built from the quartic couplings and one logarithm per internal mass.** The article does not evaluate them, and it says why: **their evaluation needs the zero-point sum, which the corpus leaves open** — the same open item [the primordial vacuum](the-primordial-vacuum-zero-classical-trace-zero-stress-and-a-purely-quantum-source.html) names.

**What can be established without evaluating them is the pattern, and the pattern is exact.** The one-loop self-energy is a function of the two masses alone, **because the saddle's symmetry forbids any other invariant**, so the correction cannot split the fifteen. **The $15+1$ pattern therefore survives at order $1/N$**, and a reader who expects the degeneracy to be lifted by the correction has expected the wrong symmetry.

**The objection.** *If the corrections are not evaluated, the split's survival is vacuous.* **It is not vacuous: the claim is that the correction is proportional to the identity on each block**, and that is a statement about the tensor structure which no numerical value can change. **A correction that is $\delta m^{2}_{\mathbf{15}}\mathbb 1_{15}\oplus\delta m^{2}_{\mathbf1}$ preserves the split for every value of its two numbers.**

## The Fermions at Order $1/N$

**The self-energy, and the vanishing.**

$$
\Sigma(p)\ \propto\ y^{2}\int\frac{d^{4}k}{(2\pi)^{4}}\,\frac{\mathbb M(\bar\Xi)}{(k^{2}-m^{2})\bigl((p-k)^{2}-m^{2}\bigr)}=0
\qquad\text{because } \mathbb M(0)=0 .
$$

**The fermion's mass is the mass matrix's, and the mass matrix is linear in $\bar\Xi$.** So every diagram that would generate a fermion mass carries $\bar\Xi$ as a factor, **and at the symmetric saddle the factor is zero.**

**The same statement in the language of the previous section.** The mean field's "no gap" and the fermion's "no mass" are one fact: **the object that would supply both is $\langle\Xi\rangle$, and the parity keeps it at zero.**

**What the fermions do carry at order $1/N$ is a wave-function renormalisation and a coupling correction**, both proportional to $y^{2}$ and both non-zero. **They change the fermion's dispersion at order $1/N$ and not its mass**, and the distinction is the one [the adiabatic field equations](the-adiabatic-field-equations-above-m-c-hamilton-jacobi-the-transport-equation-and-the-commuting-wave-that-is-exact.html) draw between a mass and a transport.

**A reader's likely error, stated so it can be avoided.** The Yukawa coupling is non-zero and the one-loop diagram exists; **its value is zero because the *external* leg carries $\bar\Xi$, not because the loop vanishes.** The loop integral is perfectly finite and non-zero; the vertex is what vanishes.

## What the Saddle's Triviality Does Not Say

**Four statements, each of which the trivial saddle leaves open.**

**It does not say the potential is trivial.** The effective potential on the $(u,w)$ plane is a quartic with a minimum at the origin and a curvature that the trace-log shifts; **a minimum at the origin is a shape and not an absence.**

**It does not say the fluctuations are free.** They are free *at tree level* and corrected at $1/N$; **the correction is the content of the next order and not a refinement.**

**It does not say the phase is stable forever.** Stability is the boundedness of $V$ on the cone, which is [the potential article](the-primordial-potential-one-symmetric-minimum-above-m-c.html)'s condition, **and a bounded potential with a minimum at the origin is stable in a neighbourhood and not at every amplitude.**

**It does not say the below-$M_{\mathrm{VR}}$ gap equation is trivial.** There $\mu_{\Xi}<0$, the origin is a maximum, and the saddle is the condensate; **the parity argument then says the *two* saddles are $\pm\bar\Xi$, which is the $Z_{2}$ of the broken phase** and the reason its vacuum is a pair.

## Checks

1. Every monomial of $V$ is of even degree in $\Xi$, so $V(-\Xi)=V(\Xi)$ and $V'(0)=0$.
2. $S''[-\bar\Xi]=S''[\bar\Xi]$ under the reflection, so the trace-log is even and $\Gamma'(0)=0$ at every order.
3. A cubic $\operatorname{tr}\Xi^{3}$ would give $\Gamma'(0)\ne0$; its absence is what makes the saddle exactly trivial.
4. The Hessian at the saddle is $\mu_{\Xi}$ on the $\mathbf{15}$ and $\mu_{\Xi}+4\mu_{s}$ on the $\mathbf1$.
5. The trace-log is $15$ determinants of one mass plus $1$ of the other, and $15+1=16$.
6. The self-energy is block-diagonal, so the $15+1$ pattern survives at $1/N$ for any values of its two numbers.
7. $\mathbb M(0)=0$, so every fermion-mass diagram carries a vanishing factor at the vertex.
8. $1/N=25\%$ at $N=4$ is the size of the correction whose tensor structure is fixed.

## Summary

**The gap equation is trivial at every order in $1/N$, and the triviality is the potential's parity.** With no cubic invariant the origin is stationary term by term, so no correction can move the saddle and no mass is generated — **the mean-field version of the phase's three verdicts.**

**The fluctuations carry two numbers and not sixteen**, because the saddle preserves $\mathrm{U}(4)$ and the self-energy is block-diagonal; **the $15+1$ pattern survives at order $1/N$ for any values of those numbers**, which is a tensor statement and not a numerical one.

**The fermions stay massless because their mass matrix is linear in the mean field**, and the vanishing is at the vertex and not in the loop.

## Summary of Notation

| symbol | meaning |
|---|---|
| gap equation | $\delta\Gamma/\delta\bar\Xi=0$; trivial at the origin by parity |
| $\mathbf{15}\oplus\mathbf1$ | the decomposition of the sixteen scalars under the saddle's $\mathrm{U}(4)$ |
| $\delta m^{2}_{\mathbf{15}}$, $\delta m^{2}_{\mathbf1}$ | the two self-energies at order $1/N$, block-diagonal |
| $\mathbb M(\bar\Xi)$ | the fermion mass matrix, linear in the mean field |
| zero-point sum | the trace-log's constant part, open in the corpus |

## Further Reading

- [The Mean-Field Action Above $M_{\mathrm{VR}}$](the-mean-field-action-above-m-c-one-quarter-two-invariants-and-the-effective-potential-at-large-n.html). The functional whose saddle this solves.
- [Mean Field Above $M_{\mathrm{VR}}$](mean-field-above-m-c-one-quarter-two-invariants-and-the-trace-that-only-the-scalar-sector-fills.html). The corner and its one quarter.
- [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html). The parity, the cubics and the two signs.
- [The One-Loop Effective Potential](the-one-loop-effective-potential-of-the-scalar-matrix-at-sixteen-real-components.html). The trace-log computed.
- [The Mass Content Above $M_{\mathrm{VR}}$](the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter.html). Forced, chosen, permitted.
