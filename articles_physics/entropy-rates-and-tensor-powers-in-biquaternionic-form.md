# __Entropy Rates and Tensor Powers in Biquaternionic Form__

----> <a href="../articles_physics_simplified/entropy-rates-and-tensor-powers-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The entropy of one state is a finite-dimensional quantity. The entropy rate is its asymptotic version: for a growing register, the entropy per factor. In the biquaternion framework the $n$-factor register is $\mathbb{B}^{\otimes n}\cong M_{2^n}(\mathbb{C})$, and the entropy rate of a consistent family of states is the Fekete limit of its subadditive entropy. This is the first of the three asymptotic lifts of the Part III theory; it adapts *Biquaternion Entropy Rates and Tensor Powers* and the Part III Shannon–McMillan–Breiman article.

**Statement.** Let $\tilde\rho^{(n)}$ be a sequence of states on $\mathbb{B}^{\otimes n}$ with consistent marginals. Subadditivity across a cut gives $S(\tilde\rho^{(n+m)})\le S(\tilde\rho^{(n)})+S(\tilde\rho^{(m)})$. For a stationary family Fekete's lemma gives the entropy rate

$$
s=\lim_{n\to\infty}\frac{1}{n}S(\tilde\rho^{(n)})=\inf_{n\ge1}\frac{1}{n}S(\tilde\rho^{(n)}).
$$

In the diagonal Peirce basis the rate is the Shannon entropy rate and the Shannon–McMillan–Breiman theorem states that the typical-sequence measure of a length-$n$ word is $e^{-ns}$.

**Status.** Standard asymptotic quantum information for the subadditivity and the Fekete limit; the SMB theorem is standard for the commuting/diagonal case and is stated only there. The biquaternion adaptation is the identification of the register with the complex matrix algebra and of the entropy with twice the scalar part.

## Tensor Powers and Consistent Families

**The register.** $\mathbb{B}^{\otimes n}\cong M_{2^n}(\mathbb{C})$ has complex dimension $4^n$ and real dimension $8^n$. A state on the register is a positive Hermitian element of trace one; its reductions are partial traces over factors, and consistency of a family means the marginals at $n$ are those obtained from $n+1$ by tracing out a factor.

**Translation invariance.** A family is stationary if a shift of the factors leaves the state invariant. Stationarity is the hypothesis that lets the entropy per factor have a limit; without it subadditivity still holds but the Fekete limit is taken over subsequences.

## Subadditivity, Fekete and the Rate

**The subadditive inequality.** For a bipartition of the $n+m$ factors into two blocks, the state's entropy is at most the sum of the block entropies. Letting the blocks grow gives subadditivity of the sequence $a_n=S(\tilde\rho^{(n)})$, and Fekete's lemma converts it into convergence of $a_n/n$ to its infimum. The proof is the standard Fekete argument and the inequality is the entropy subadditivity of the finite-dimensional article.

**Product states and Bell pairs.** A product state of $n$ copies of a qubit state $\tilde\rho_1$ has $S=nS(\tilde\rho_1)$ and rate $S(\tilde\rho_1)$. A register of $k$ disjoint Bell pairs, with the remaining factors uncorrelated, has $S=k\ln2$ and rate $(k/n)\ln2$. Both are exact checks of the rate formula.

## The Shannon–McMillan–Breiman Specialization

**The theorem in the diagonal case.** When all reduced states commute with a fixed Peirce resolution, the model is a classical probability space with a finite alphabet; the SMB theorem states that for a stationary ergodic process the information $-\frac1n\log p(X_1\dots X_n)$ converges to the entropy rate. The typical set has measure tending to one and its size grows like $e^{ns}$.

**Scope.** The noncommuting quantum analogue of SMB requires the theory of quantum typicality (the Hiai–Petz approach) and is not part of this adaptation. The article states the diagonal theorem and does not claim it for general states of $\mathbb{B}^{\otimes n}$.

## The Boundary with the Other Lifts

The entropy-rate article is the first asymptotic lift. The large-deviation article treats the rate function of fluctuations; the codes article treats block codes and capacities. The thermodynamic section's limit statements (the thermodynamic limit of the fluid equations) are the field-level analogue and are cited, not duplicated. The mathematics-only lifts (asymptotic tensor rank, spectral points, description length, method of types, Shearer, bit accounting) are not adapted in this category.

## Status Ledger

| Statement | Status |
|---|---|
| Tensor powers and reductions | standard finite-dimensional algebra |
| Subadditivity and Fekete limit | standard; finite-dimensional subadditivity |
| Diagonal SMB | standard classical theorem |
| Noncommuting SMB | not claimed; outside this adaptation |
| Product and Bell-pair rates | exact checks |
| Framework claim | transcription and check |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}^{\otimes n}$ | $n$-factor register, $\cong M_{2^n}(\mathbb{C})$ |
| $\tilde\rho^{(n)}$ | state on the register |
| $S(\tilde\rho^{(n)})$ | von Neumann entropy, twice the scalar part |
| $s$ | entropy rate, $\lim_n S/n$ |
| $h$ | Shannon entropy rate in the diagonal case |

## Further Reading

- [Biquaternion Entropy Rates and Tensor Powers](../articles_maths/biquaternion-entropy-rates-and-tensor-powers.html), the proof primary.
- [Entropy Rates and the Shannon–McMillan–Breiman Theorem](../articles_maths/entropy-rates-and-the-shannon-mcmillan-breiman-theorem.html), the Part III primary.
- [Large Deviations and the Rate Function in Biquaternionic Form](large-deviations-and-the-rate-function-in-biquaternionic-form.html), the second asymptotic lift.
- [Codes: Rate, Capacity and the Asymptotic Picture in Biquaternionic Form](codes-rate-capacity-and-the-asymptotic-picture-in-biquaternionic-form.html), the third.
