# __The Mean-Field Gap Equation Above $M_{\mathrm{VR}}$: A Trivial Saddle by Symmetry and Two Self-Energies at Order $1/N$ (simplified)__

----> <a href="../articles_physics/the-mean-field-gap-equation-above-m-c-a-trivial-saddle-by-symmetry-and-two-self-energies-at-order-one-over-n.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The saddle is exactly trivial at every order in $1/N$ because $V(-\Xi)=V(\Xi)$, so a gap equation trivial by symmetry cannot be made non-trivial by a correction; and the fluctuations about that saddle carry two self-energies and not sixteen, because the saddle is $\mathrm{U}(4)$-invariant.

$$
\bar\Xi=0\ \text{at every order in }1/N\ \text{because } V(-\Xi)=V(\Xi);\qquad \delta m^2_{15}=\delta m^2_{\text{tr}}\ \text{in structure, two numbers and not sixteen}
$$

## The Load-Bearing Ideas

### 1. The gap equation, and why it is trivial at every order

$$
\frac{\delta\Gamma}{\delta\bar\Xi}\Big|_{\bar\Xi}=0\qquad\text{with}\qquad \Gamma[\bar\Xi]=S_{\mathrm{cl}}[\bar\Xi]+\frac{N}{2}\operatorname{tr}\ln S''[\bar\Xi],
$$

where $\bar\Xi$ is the mean field, $S_{\mathrm{cl}}$ the tree action and $N$ the number of colours. Every term of $S_{\mathrm{cl}}$ is even in $\Xi$, since the potential carries $\operatorname{tr}\Xi^2$, $(\operatorname{tr}\Xi)^2$ and the four quartic invariants, each of even degree; the trace-log is even too, because $S''[-\bar\Xi]$ is the same operator as $S''[\bar\Xi]$ under the reflection — so $\Gamma$ is even and its derivative vanishes at the origin term by term.

The saddle does not move: $\bar\Xi=0$ solves the gap equation at tree level, at one loop and at every order, so the gap equation has no non-trivial solution above $M_{\mathrm{VR}}$ — a theorem of the potential's parity and not a result of the $1/N$ truncation.

No mass is generated: a fermion mass requires $\langle\Xi\rangle\ne0$, and with $\bar\Xi=0$ the one-loop self-energy is proportional to $y^2\langle\Xi\rangle$ (with $y$ the Yukawa coupling) and vanishes, so the sixteen Weyl fields stay massless at order $1/N$. And no Goldstone boson appears, because nothing is broken: the sixteen scalars all remain massive, fifteen at $\mu_{\Xi}$ and one at $\mu_{\Xi}+4\mu_s$, with $1/N$ shifts.

The parity is load-bearing and not decorative: $\operatorname{tr}\Xi^3$ is dimensionally admissible and is set to zero because neither phase needs it, and a cubic would put a linear term in $\Gamma'$ and move the saddle off the origin even in the symmetric phase. The objection that an exactly trivial saddle carries no information is answered by its carrying the information that there is no gap: no condensate, no generated mass and no broken symmetry — three separate statements a non-trivial gap equation would have obscured.

### 2. The fluctuation operator at the saddle

$$
S''[\bar\Xi=0]=\bigl(-\partial^2+\mu_{\Xi}\bigr)\ \text{on the }\mathbf{15},\qquad \bigl(-\partial^2+\mu_{\Xi}+4\mu_s\bigr)\ \text{on the }\mathbf{1},
$$

two blocks because the saddle preserves $\mathrm{U}(4)$ and the $\mathbf{15}\oplus\mathbf{1}$ split is the decomposition of the scalar's sixteen components under it — the potential's quadratic form, quoted. The trace-log therefore splits into two traces,

$$
\frac{N}{2}\operatorname{tr}\ln S''=\frac{N}{2}\Bigl[15\operatorname{tr}\ln\bigl(-\partial^2+\mu_{\Xi}\bigr)+\operatorname{tr}\ln\bigl(-\partial^2+\mu_{\Xi}+4\mu_s\bigr)\Bigr],
$$

where the fifteen is a multiplicity and not a sum over independent operators, so the whole sixteen appears as the two numbers $15$ and $1$.

The self-energy corrections are $\delta m^2_{\mathbf{15}}=O(1/N)$ and $\delta m^2_{\mathbf{1}}=O(1/N)$, with coefficients built from the quartic couplings and one logarithm per internal mass; the article does not evaluate them, and says why — their evaluation needs the zero-point sum, which the corpus leaves open. What can be established without evaluating them is the pattern, and the pattern is exact: the one-loop self-energy is a function of the two masses alone, because the saddle's symmetry forbids any other invariant, so the correction cannot split the fifteen — the $15+1$ pattern survives at order $1/N$. The objection that the split's survival is vacuous when the corrections are unevaluated is answered by the correction being proportional to the identity on each block: $\delta m^2_{\mathbf{15}}\mathbb{1}_{15}\oplus\delta m^2_{\mathbf{1}}$ preserves the split for every value of its two numbers, which is a statement about tensor structure that no numerical value can change.

### 3. The fermions at order $1/N$

$$
\Sigma(p)\ \propto\ y^2\int\frac{d^4k}{(2\pi)^4}\,\frac{\mathbb{M}(\bar\Xi)}{(k^2-m^2)\bigl((p-k)^2-m^2\bigr)}=0\qquad\text{because }\mathbb{M}(0)=0,
$$

with $\Sigma$ the self-energy and $\mathbb{M}$ the mass matrix, which is linear in $\bar\Xi$: every diagram that would generate a fermion mass carries $\bar\Xi$ as a factor, and at the symmetric saddle the factor is zero. The mean field's "no gap" and the fermion's "no mass" are one fact: the object that would supply both is $\langle\Xi\rangle$, and the parity keeps it at zero.

What the fermions do carry at order $1/N$ is a wave-function renormalisation and a coupling correction, both proportional to $y^2$ and both nonzero — they change the fermion's dispersion at order $1/N$ and not its mass. A reader's likely error, stated so it can be avoided: the Yukawa coupling is nonzero and the one-loop diagram exists, and its value is zero because the external leg carries $\bar\Xi$, not because the loop vanishes; the loop integral is perfectly finite and nonzero, and the vertex is what vanishes.

### 4. What the saddle's triviality does not say

It does not say the potential is trivial: the effective potential on the $(u,w)$ plane is a quartic with a minimum at the origin and a curvature the trace-log shifts, and a minimum at the origin is a shape and not an absence. It does not say the fluctuations are free: they are free at tree level and corrected at $1/N$, and the correction is the content of the next order and not a refinement. It does not say the phase is stable forever: stability is the boundedness of $V$ on the cone, so a bounded potential with a minimum at the origin is stable in a neighbourhood and not at every amplitude. And it does not say the below-$M_{\mathrm{VR}}$ gap equation is trivial: there $\mu_{\Xi}<0$, the origin is a maximum and the saddle is the condensate, and the parity argument then says the two saddles are $\pm\bar\Xi$ — the $Z_2$ of the broken phase and the reason its vacuum is a pair.

## Five-Sentence Summary

1. Every term of the tree action and of the trace-log is even in $\Xi$, so the effective action is even and its derivative vanishes at the origin at every order in $1/N$.
2. Hence the saddle is exactly $\bar\Xi=0$ — no condensate, no generated mass and no Goldstone — by the parity that the declaration $\operatorname{tr}\Xi^3=0$ supplies.
3. At the saddle the fluctuation operator has two blocks, $\mathbf{15}$ and $\mathbf{1}$, so the trace-log is two determinants and the sixteen components appear as $15$ and $1$.
4. The two self-energies are $O(1/N)$ and unevaluated, needing the uncomputed zero-point sum, but each is proportional to the identity on its block, so the split survives.
5. The fermion self-energy vanishes because its external leg carries $\bar\Xi$, not because the loop vanishes, and the triviality says nothing about the potential's shape, the stability of the phase or the broken-phase gap equation.

## One-Sentence Version

The symmetric saddle is trivial exactly and at every order because the potential is even, the fluctuations about it come in two $\mathrm{U}(4)$-invariant self-energies that cannot split the fifteen, and the fermions stay massless because their only mass source is the vanishing mean field.

## What This Simplification Omits

- The checks list, the summary, the notation table and further reading; the position paragraph.

Kept: the boxed claim; the $\Gamma$ display; the evenness argument on both terms; the three consequences with both mass values; the cubic's role; the objection and answer; the two-block Hessian; the trace-log with multiplicity $15$; both $O(1/N)$ self-energies and the zero-point-sum reason; the identity-on-each-block argument; the $\Sigma$ display with $\mathbb{M}(0)=0$; the wave-function and coupling corrections; the loop-finite/vertex-zero distinction; and all four "does not say" statements including $\pm\bar\Xi$.
