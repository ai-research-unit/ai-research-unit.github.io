# __Quantum Relative Entropy and Data Processing in the Biquaternion Framework__

----> <a href="../articles_physics_simplified/quantum-relative-entropy-and-data-processing-in-the-biquaternion-framework_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The von Neumann entropy measures how mixed a state is. The relative entropy measures how far one state is from another, and it is the quantity from which the information inequalities and the data-processing theorems follow. In the biquaternion framework the Umegaki relative entropy is written with twice the scalar part in place of the trace, and its properties are those of finite-dimensional quantum information transcribed.

**Statement.** For states $\tilde\rho_{\Psi},\tilde\sigma_{\Psi}\in\mathbb{B}_{\Psi}$ with $\tilde\sigma_{\Psi}$ full rank,

$$
D(\tilde\rho_{\Psi}\|\tilde\sigma_{\Psi}) = 2\,\mathrm{Sc}\!\left(\tilde\rho_{\Psi}\bigl(\log\tilde\rho_{\Psi}-\log\tilde\sigma_{\Psi}\bigr)\right),
$$

extended by $+\infty$ when the support of $\tilde\rho_{\Psi}$ is not contained in that of $\tilde\sigma_{\Psi}$. It is non-negative, vanishes iff the states coincide, and is non-increasing under every completely positive trace-preserving map:

$$
D(\Phi(\tilde\rho_{\Psi})\|\Phi(\tilde\sigma_{\Psi})) \le D(\tilde\rho_{\Psi}\|\tilde\sigma_{\Psi}).
$$

**Status.** Both statements are standard finite-dimensional quantum information, proved by Klein's inequality and by the monotonicity of the relative entropy under CPTP maps. No new prediction is made; the biquaternion article records the transcription and the diagonal specialization.

## The Definition and Its Interpretation

**What is standard.** With $\log$ read spectrally on the finite-dimensional algebra, $D$ is the Umegaki relative entropy. The matrix image of $\mathbb{B}_{\Psi}$ is the qubit density matrix, and $2\,\mathrm{Sc}$ is the matrix trace; hence the formula is the usual $D(\rho\|\sigma)=\operatorname{Tr}\rho(\log\rho-\log\sigma)$.

**What the biquaternion reading adds.** The logarithms live in the algebra, the products are algebra products, and the trace is the scalar part normalized by the state weight. The relative entropy is therefore an element-level expression on $\mathbb{B}_{\Psi}$; the article uses only the spectral decomposition and the normalisation $2\,\mathrm{Sc}(\tilde\rho_{\Psi})=1$, exactly as the mathematics article does.

## Non-negativity and Equality

Klein's inequality, applied to the Hermitian spectral decompositions of $\tilde\rho_{\Psi}$ and $\tilde\sigma_{\Psi}$, gives $D\ge0$, with equality exactly when the two states have the same spectral idempotents and the same weights, i.e. $\tilde\rho_{\Psi}=\tilde\sigma_{\Psi}$. In the qubit parametrisation, the two-level example with $\tilde\rho_{\Psi}=\tfrac12(e_t+\epsilon\,i\vec e_z)$ and $\tilde\sigma_{\Psi}=\tfrac12 e_t$ gives

$$
D(\tilde\rho_{\Psi}\|\tilde\sigma_{\Psi}) = \tfrac{1+\epsilon}{2}\log(1+\epsilon)+\tfrac{1-\epsilon}{2}\log(1-\epsilon),
$$

which is $0$ at $\epsilon=0$ and $\log 2$ at the pure state $\epsilon=1$ (in nats; the base-2 value is one bit). The value is the standard one and the qubit check is the numerical check.

## Data Processing

Monotonicity under CPTP maps is the fundamental theorem. In the biquaternion language, a channel is a completely positive trace-preserving map on $\mathbb{B}_{\Psi}$, its Kraus operators live in $\mathbb{B}$, and the theorem states that the relative entropy of the outputs is never larger than that of the inputs. For a measurement channel (a POVM followed by the corresponding conditional states) the data-processing inequality is the statement that a measurement cannot increase the distinguishability of two states. The Holevo bound is the application to an ensemble, and the mutual information is the application to two subsystems.

## Conditional Entropy and Mutual Information

For a bipartite state $\tilde\rho_{\Psi,AB}$ of $\mathbb{B}\otimes\mathbb{B}$ the conditional entropy and the mutual information are defined by

$$
S(A|B)=S(AB)-S(B),\qquad I(A:B)=S(A)+S(B)-S(AB)=D(\tilde\rho_{\Psi,AB}\|\tilde\rho_{\Psi,A}\otimes\tilde\rho_{\Psi,B}).
$$

The second equality is the relative entropy of the composite state from the product of its marginals. In the diagonal Peirce specialisation, where the states commute and the eigenvalues are probability vectors, these become the Shannon entropy, the Shannon conditional entropy and the Shannon mutual information. The mutual information is the upper term in the discord: $I(A:B)=J(A:B)+\delta(A|B)$ with $J$ the classical mutual information of the measured ensemble and $\delta\ge0$ the discord.

## Status Ledger

| Statement | Status |
|---|---|
| Definition of $D$ with twice the scalar part | transcription of Umegaki relative entropy |
| Non-negativity and equality | standard, Klein's inequality |
| Data processing under CPTP | standard theorem |
| Conditional entropy and mutual information | standard definitions + transcription |
| Diagonal Shannon specialization | standard; the diagonal Peirce basis |
| Framework claim | none; the article is an adaptation and a check |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde\rho_{\Psi},\tilde\sigma_{\Psi}$ | states in $\mathbb{B}_{\Psi}$, $2\,\mathrm{Sc}(\cdot)=1$ |
| $D(\tilde\rho_{\Psi}\|\tilde\sigma_{\Psi})$ | Umegaki relative entropy, twice the scalar part |
| $S(\tilde\rho_{\Psi})$ | von Neumann entropy, $-2\,\mathrm{Sc}(\tilde\rho_{\Psi}\log\tilde\rho_{\Psi})$ |
| $S(A|B)$, $I(A:B)$ | conditional entropy and mutual information |
| $\delta(A|B)$ | quantum discord |

## Further Reading

- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](../articles_maths/biquaternion-information-theory-states-entropy-and-relative-entropy.html), the proof primary.
- [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](../articles_maths/biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html), the inequality primary.
- [Von Neumann Entropy and the Biquaternion Norm](von-neumann-entropy-and-the-biquaternion-norm.html), the entropy this article presupposes.
- [The Holevo Bound and Accessible Information in Biquaternionic Form](the-holevo-bound-and-accessible-information-in-biquaternionic-form.html), data processing applied to ensembles.
