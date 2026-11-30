# __Entanglement Monogamy and the CKW Inequality (simplified)__

----> <a href="../articles_physics/entanglement-monogamy-and-the-ckw-inequality.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For a pure state of three qubits the Coffman–Kundu–Wootters inequality $C_{AB}^{2}+C_{AC}^{2}\le4\det\rho_A$ is, after the identity $\det\rho_A=\frac14(1-\lvert\vec s_A\rvert^{2})$, exactly the simplex condition $C_{AB}^{2}+C_{AC}^{2}+\lvert\vec s_A\rvert^{2}\le1$ whose total deficit is the three-tangle $\tau$ — so monogamy is the statement that one unit of capacity is jointly spent on entanglement with one partner, entanglement with another, and the system's own mixedness, and the two extremes of the inequality are the two classes of three-qubit entanglement.

**Symbols:** $\lvert\Xi_{\mathrm{wfn}}\rangle\in(\mathbb C^{2})^{\otimes3}$ a normalized pure state; $\rho_{AB}$, $\rho_{AC}$, $\rho_A$ its reductions; $C(\cdot)$ the Wootters concurrence, $C_{AB}=C(\rho_{AB})$; $\vec s_A$ the Bloch vector of $\rho_A=\frac12(\mathrm I+\vec s_A\cdot\boldsymbol\sigma)$ with $\lvert\vec s_A\rvert\le1$; $\tilde\varpi_A=\frac12(e_t+i\vec s_A)$ the corresponding Hermitian element of $\mathbb B_\Psi$; $\tau$ the three-tangle; $\operatorname{Hdet}$ the hyperdeterminant; $\omega$ the alternating form; $d$ a local dimension.

## The Load-Bearing Ideas

### 1. The inequality, and what it is not

Let $\rho_{AB}$, $\rho_{AC}$ and $\rho_A$ be the reductions of a normalized three-qubit pure state and $C$ the Wootters concurrence; then $C(\rho_{AB})^{2}+C(\rho_{AC})^{2}\le4\det\rho_A$, and by symmetry the same holds with $B$ or $C$ singled out. The proof is not reproved here: the inequality is Coffman, Kundu and Wootters' theorem, a statement about the convex-roof extension of the concurrence; what is done is to verify it numerically, reformulate it exactly, and interpret it. The verification: on three hundred random normalized three-qubit states the maximum of the left-hand side minus the right-hand side was $-0.00996$, so the inequality held in every case with a margin; on $W$ it holds with equality, $\frac49+\frac49=\frac89$, on GHZ with a gap, $0\le1$. It is not a statement about all triples of systems: purity is used in the proof and the qubit dimension in the definition of the concurrence.

### 2. The two extremes

For $W$, $C_{AB}^{2}+C_{AC}^{2}=\frac49+\frac49=\frac89=4\det\rho_A$, so the bound is attained and every unit of $A$'s entanglement is accounted for pairwise; for GHZ, $C_{AB}^{2}+C_{AC}^{2}=0+0=0<1=4\det\rho_A$, so the bound is as far from attainment as the numbers allow, and none of $A$'s entanglement is pairwise. The difference $4\det\rho_A-C_{AB}^{2}-C_{AC}^{2}$ is the three-tangle $\tau$, which by the companion identity is $4\lvert\operatorname{Hdet}\rvert$, so the deficit in the inequality is the genuine three-way entanglement. The inequality is therefore not an accident of two numbers: it is the positivity of a specific quartic invariant, and its two extremes are the two classes, the gap being the invariant that separates them.

### 3. The geometry: monogamy as a simplex condition

Since the eigenvalues of $\rho_A$ are $\frac12(1\pm\lvert\vec s_A\rvert)$, $\det\rho_A=\frac14(1-\lvert\vec s_A\rvert^{2})$, and substituting gives $C_{AB}^{2}+C_{AC}^{2}+\lvert\vec s_A\rvert^{2}\le1$ with total deficit $\tau=1-C_{AB}^{2}-C_{AC}^{2}-\lvert\vec s_A\rvert^{2}$. The three numbers are non-negative — two squared concurrences and a squared norm — and their deficit is exactly the three-tangle. At the extremes: for GHZ the triple is $(0,0,0)$ with deficit one; for $W$ it is $(\frac49,\frac49,\frac19)$, summing to exactly one with deficit zero. Monogamy says a single qubit has one unit of capacity, drawn on jointly by entanglement with one partner, entanglement with another, and its own mixedness — the last being the part spent on being entangled with the rest, which in a pure three-qubit state is the third system. In the corpus's language this is not about three matrices but about one radius and two pairings: the radius is a property of the Hermitian slice and the pairings are the tensor square of the alternating form on the two cuts. For a state with $C_{AB}=C_{AC}$ saturation forces $\lvert\vec s_A\rvert^{2}=1-2C^{2}$, so saturation is a curve in the simplex with $W$ at $(\frac49,\frac49,\frac19)$ and GHZ at the origin, the only point of full deficit.

### 4. Why three systems are needed, and why saturation is not generic

With two systems there is nothing to bound: the concurrence of the pair is fixed by the state and there is no third party against which to trade, so monogamy is intrinsically a statement about three systems. The third system enters through the purity: in a pure three-qubit state the reduction to $A$ is mixed exactly to the extent that $A$ is entangled with $BC$, so $\lvert\vec s_A\rvert^{2}$ measures that entanglement and the inequality says it cannot be less than the sum of the two pairwise contributions. With four systems the corresponding statement is more complicated and not of this form, so the inequality as written belongs to three qubits and no other number. Equality holds exactly when the three-tangle vanishes, that is exactly when the hyperdeterminant vanishes, that is exactly for the states outside the GHZ class: the inequality is an equality on the $W$ class and the degenerate classes and strict on the GHZ class. Saturation is not generic — a random three-qubit state is in the GHZ class with probability one, since vanishing of a polynomial is measure-zero — and indeed every one of the three hundred trials gave a strict margin; a state saturates when all its entanglement is pairwise, which is why $W$ is called distributed and GHZ concentrated.

### 5. Beyond qubits: the statement is a qubit statement

Both the concurrence and the $4\det\rho_A$ term are two-by-two objects and the proof uses the spin-flip structure of a two-dimensional space, so there is no automatic extension to higher spin. The quantity $4\det\rho_A$ generalizes as $2(1-\operatorname{tr}\rho_A^{2})$ only in the qubit case; for a $d$-dimensional system the natural analogue is different and the resulting inequality is not the same statement — replacing $2$ by $d$ and $4\det$ by $2(1-\operatorname{tr}\rho_A^{2})$ does not give a theorem. Structurally, the reason the qubit case is exact is that the concurrence is the square of a determinant, and a determinant of a $d\times d$ array is not the same kind of object. The parity rule again: the pairwise term is quadratic because it lives on a two-factor cut, while the three-way term is quartic; the inequality relates degree two to degree two, and at higher spin no such pairing of degrees is available. Not claimed: no proof of the inequality; no claim that the geometric form is new as a theorem, only as a reading; no claim that monogamy holds for all measures, since the concurrence is monogamous for qubits and other measures are not; no claim about mixed states; and no claim that the framework is needed to compute anything, every number being computable in $M_8(\mathbb C)$.

## Five-Sentence Summary

1. For pure three-qubit states the CKW inequality bounds the two pairwise squared concurrences by $4\det\rho_A$, verified on three hundred random states with maximum excess $-0.00996$.
2. $W$ saturates the bound at $\frac89$ and GHZ misses it maximally, and the deficit is the three-tangle.
3. After substituting the Bloch radius, monogamy becomes $C_{AB}^{2}+C_{AC}^{2}+\lvert\vec s_A\rvert^{2}\le1$, a simplex condition on one unit of capacity.
4. Three systems are needed because the third absorbs the entanglement not spent pairwise, entering through the purity of $A$'s reduction.
5. Saturation is non-generic — the GHZ class has measure one — and the statement is confined to qubits, since the $d$-dimensional analogue is not the same theorem.

## One-Sentence Version

Monogamy is the positivity of a quartic invariant: one qubit's capacity is divided among its two pairwise entanglements and its mixedness, summing to at most one with the three-tangle as the deficit, exactly for pure three-qubit states and no other case.

## What This Simplification Omits

- The introduction's framing; the note that the three inequalities are three readings of one fact; the discussion of four-qubit monogamy; the summary-of-notation and further-reading lists.

Kept: the claim; the symbol list; the inequality with its numerical check; the two extremes; the simplex reformulation with the $\frac49,\frac49,\frac19$ point; the necessity of three systems and the non-genericity of saturation; and the qubit-only scope with every not-claimed statement.
