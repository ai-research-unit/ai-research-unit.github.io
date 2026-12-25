# __Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound in Biquaternionic Form__

----> <a href="../articles_physics_simplified/entropy-inequalities-subadditivity-monogamy-and-the-cut-bound-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The von Neumann entropy of a subsystem is the measure of the entanglement the rest shares with it. The inequalities that constrain the entropies of a register are the laws of that measure. This article states the four that the corpus uses — subadditivity, the Araki–Lieb triangle, strong subadditivity, and the monogamy of concurrence — and the cut (area) bound that the replica moments suggest for a chain. The finite-dimensional statements are standard quantum information; the biquaternion adaptation is the transcription of the entropy to twice the scalar part and the numerical checks on the register.

**Statement.** For a state $\tilde\rho_{AB}$ on $\mathbb{B}\otimes\mathbb{B}$,

$$
S(AB)\le S(A)+S(B),\qquad \lvert S(A)-S(B)\rvert\le S(AB),
$$

and for three factors

$$
S(ABC)+S(B)\le S(AB)+S(BC).
$$

For concurrence, $\mathcal C_{AB}^2+\mathcal C_{AC}^2\le \mathcal C_{A(BC)}^2$ (monogamy). The replica moments $\operatorname{tr}\rho_A^n$ determine $S(A)$ by $-\partial_n\operatorname{tr}\rho_A^n|_{n=1}$, and for a chain the dependence on the cut suggests the area-law bound.

**Status.** All are standard finite-dimensional quantum information theorems. The monogamy inequality is a theorem for pure three-qubit states and a definition-level constraint for mixed; the area law is a statement about ground states of local Hamiltonians, not a theorem of finite-dimensional systems, and is marked as such.

## Subadditivity and the Triangle

**Subadditivity.** The mutual information $I(A:B)=S(A)+S(B)-S(AB)$ equals the relative entropy $D(\tilde\rho_{AB}\|\tilde\rho_A\otimes\tilde\rho_B)$, hence is non-negative; subadditivity is the statement $I(A:B)\ge0$. Equality holds iff the state is a product.

**The triangle.** Araki–Lieb is the purification statement: for a pure state on $ABC$, $S(AB)=S(C)$, and the triangle follows from subadditivity applied to the purification. In the register, a pure four-qubit purification of any state gives the inequality by the same argument.

**Checks.** Bell pair: $S(AB)=0$ and $S(A)=S(B)=\ln2$; subadditivity is saturated, $0\le 2\ln2$; the triangle is saturated, $\lvert \ln2-\ln2\rvert=0=S(AB)$. Product state: both inequalities are equalities.

## Strong Subadditivity

Strong subadditivity says that the mutual information of $A$ and $C$ conditioned on $B$ is non-negative: $I(A:C|B)=S(AB)+S(BC)-S(B)-S(ABC)\ge0$. It is the theorem of Lieb–Ruskai; in the biquaternion framework it is the inequality the entropy's matrix image satisfies.

**Strictness on GHZ.** The three-qubit state $\tfrac1{\sqrt2}(|000\rangle+|111\rangle)$ has $S(ABC)=0$, $S(AB)=\ln2$, $S(BC)=\ln2$, $S(B)=\ln2$: the left side is $\ln2$ and the right side $2\ln2$, so the inequality is strict by one bit. The gap is the entanglement of $B$ with the rest that the cut does not see.

**The balanced and three-term examples.** In the diagonal Peirce basis the inequality reduces to the Shannon inequality; a balanced three-bit distribution with parameters gives equality only when the registers are Markov. The examples are finite and are the numerical checks.

## Monogamy of Concurrence

For a pure three-qubit state, the squared concurrences satisfy

$$
\mathcal C_{A B}^2+\mathcal C_{A C}^2\le \mathcal C_{A(BC)}^2,
$$

so entanglement of $A$ with $B$ excludes entanglement of $A$ with $C$ beyond the total. In the register, $\mathcal C_{A(BC)}^2$ is a property of the two-factor state of $A$ with the composite of the other two; the tangle is the difference. The statement is a theorem in the pure three-qubit case; for mixed states the monogamy inequality is the definition of the squared concurrence's admissibility (the tangle may be negative without purification).

**Why it is not subadditivity.** Subadditivity constrains entropies of a bipartite cut; monogamy constrains how a single factor's entanglement can be distributed among two others. They are independent.

## Replica Moments and the Cut Bound

**Replica moments.** The Rényi moments $S_n(A)=(1-n)^{-1}\log\operatorname{tr}\rho_A^n$ recover the von Neumann entropy in the limit $n\to1$; in the biquaternion register the trace is twice the scalar part and $\rho_A$ is the reduction of a $d=2^n$ state. The moments are the algebraic objects behind the replica trick.

**The cut bound.** For a chain of qubits in a gapped ground state, the entanglement entropy of an interval is bounded by a constant times the number of cut bonds, $S(A)\le c\,|\partial A|\log d$. In the finite-dimensional algebra this is a structural bound on the *family* of states, not a universal inequality on an arbitrary state: a random pure state has volume-law entropy. The corpus states the bound with its hypotheses; the article does not claim it for all states.

## Shearer's Inequality and Strong Subadditivity

Shearer's inequality is a classical entropy inequality: if a family of subsets covers each index at least $k$ times, the sum of the entropies of the subsets is at least $k$ times the joint entropy. In the diagonal Peirce basis the biquaternion register realises its classical instances, and the counterexamples are finite. Strong subadditivity is quantum and is not a consequence of Shearer: Shearer constrains the diagonal subalgebra only, while SSA holds for all states of the register. The two are compared in the mathematics article and are not conflated here.

## Status Ledger

| Statement | Status |
|---|---|
| Subadditivity, triangle | standard; proof by relative entropy / purification |
| Strong subadditivity | standard (Lieb–Ruskai) |
| Monogamy of concurrence | theorem for pure three-qubit; constraint for mixed |
| Replica moments | standard identity |
| Cut (area) bound | hypothesis-bearing bound on ground states, not a theorem for all states |
| Shearer comparison | classical; its adaptation is mathematics-only |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde\rho_{AB}$ | state on $\mathbb{B}\otimes\mathbb{B}$ |
| $S(A)$ | von Neumann entropy of the reduction |
| $I(A:B)$, $I(A:C|B)$ | mutual information; conditional mutual information |
| $\mathcal C_{AB}$ | concurrence |
| $S_n(A)$ | Rényi moment, $\operatorname{tr}\rho_A^n$ |

## Further Reading

- [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](../articles_maths/biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html), the proof primary.
- [Shearer's Inequality and the Entropy Method](../articles_maths/shearers-inequality-and-the-entropy-method.html), the classical inequality and its method.
- [Bipartite Entanglement: Schmidt Decomposition, Reduced States and the Cut Bound](bipartite-entanglement-schmidt-decomposition-and-reduced-states.html), the general finite-dimensional statement.
- [Quantum Relative Entropy and Data Processing](quantum-relative-entropy-and-data-processing-in-the-biquaternion-framework.html), the relative-entropy route to subadditivity.
