# __Quantum Complexity: The Circuit Model, the Query Model and the Classes__

## Introduction

The corpus has the classical complexity classes of *Complexity Classes, Cook–Levin and the Matrix-Multiplication Exponent* and the gate-level circuits of *Quantum Gates and Circuits in Biquaternionic Form*. The present article puts the two together: the uniform circuit family, the query model with its oracle, and the classes BQP and QMA. The article states definitions and the standard results, cites the literature for the separations and the lower bounds, and records the open questions.

## From Circuits to Uniform Families

A quantum circuit on $n$ qubits is a finite composition of gates from a fixed set; the corpus's gate article writes the gates as elements of the biquaternion algebra and computes their action. A **uniform family** is a sequence $\{C_n\}$ of circuits, one for each input length $n$, whose description is produced from $n$ by a classical algorithm in time $\operatorname{poly}(n)$. The uniform family is the quantum analogue of the Turing machine of *Decision Problems and Reductions*: without uniformity, a non-computable sequence of circuits could decide any language, and the class would be uninteresting.

The standard gate set is universal: the Hadamard gate, the controlled-phase gate and the Toffoli gate generate a dense subgroup of the unitary group on $n$ qubits (standard literature, cited). Solovay–Kitaev quantises the density into an approximation with polylogarithmic overhead, and the exact versus approximate gate set is one of the technical questions of the field.

## The Query Model and Oracles

In the **query model** the algorithm is given oracle access to an unknown function $f:\{0,1\}^n\to\{0,1\}^m$ and is charged for each query. The query complexity is the number of queries; the quantum query is a unitary $O_f$ acting as $|x\rangle|y\rangle\mapsto|x\rangle|y\oplus f(x)\rangle$. The model separates from the uniform circuit model at the level of technique, and it is the model in which the lower bounds are proved.

Two lower-bound methods are standard: the **adversary method**, which bounds the number of queries by a spectral quantity of the adversary matrix (Ambainis; standard literature, cited), and the **polynomial method**, which expresses the acceptance amplitude as a polynomial in the oracle's bits and bounds its degree (Beals–Buhrman–Cleve–Mosca–de Wolf; standard literature, cited). The corpus's *Spectral Bounds for Matrix Products* is the spectral-proxy technique for the classical analogue; the adversary bound is the same kind of certificate on a different object.

## The Classes BQP and QMA

**BQP** is the class of languages decidable by a uniform family of polynomial-size quantum circuits with error at most $1/3$. **QMA** is its verification analogue: a language is in QMA when a polynomial-time quantum verifier accepts a yes-instance with a witness of polynomial size with probability at least $2/3$ and rejects a no-instance for every witness with probability at least $2/3$. The two definitions are the standard ones (cited).

The known containments are
$$
\mathrm{P}\subseteq \mathrm{BQP}\subseteq \mathrm{PP},\qquad
\mathrm{NP}\subseteq \mathrm{QMA}\subseteq \mathrm{NEXP},
$$
the unconditional containment $\mathrm{QMA}\subseteq\mathrm{PP}$ (Marriott–Watrous; standard literature, cited), and the oracle separation: relative to an oracle, BQP is not contained in $\mathrm{PH}$ (Raz–Tal; standard literature, cited). The containment $\mathrm{BPP}\subseteq\mathrm{BQP}$ is an equality only if quantum circuits can be simulated classically in polynomial time, which is the central open question.

## The Classical Contrast

The Cook–Levin theorem of *Complexity Classes, Cook–Levin and the Matrix-Multiplication Exponent* says that SAT is NP-complete: every NP language reduces to it in polynomial time. The quantum analogue is the local Hamiltonian problem: given a $k$-local Hamiltonian on $n$ qubits and two thresholds, decide whether the ground-state energy is below the lower threshold or above the upper one. The local Hamiltonian problem is QMA-complete (Kitaev; standard literature, cited). The classical article's reduction is the template: a local constraint system is encoded as a Hamiltonian term.

## Open Questions

- Does BQP equal BPP?
- Does the complexity class BQP contain NP, or is NP not contained in BQP?
- Is there a quantum analogue of the PCP theorem for QMA?
- Are the two query lower-bound methods (adversary and polynomial) equivalent in strength? The standard literature gives cases where they differ.

## Summary

Uniform quantum circuit families define BQP; verifier-based circuits define QMA; the local Hamiltonian problem is QMA-complete. The query model gives the adversary and polynomial lower bounds. All theorems quoted are standard literature; the article's questions are those the literature leaves open.

## Summary of Notation

| symbol | meaning |
|---|---|
| $n$ | input length / number of qubits |
| $C_n$ | the circuit of the uniform family at size $n$ |
| $O_f$ | the oracle unitary for $f$ |
| BQP, QMA | the quantum complexity classes |
| $k$ | locality of the local Hamiltonian |

## Further Reading

- John Watrous, *The Theory of Quantum Information* (Cambridge, 2018), for the circuit model and the classes.
- Michael Nielsen and Isaac Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for the query model and the standard algorithms.
- Alexei Kitaev, *Quantum NP*, and the QMA-completeness literature, for the local Hamiltonian problem.
- Robert Beals, Harry Buhrman, Richard Cleve, Michele Mosca and Ronald de Wolf, *Quantum Lower Bounds by Polynomials*, for the polynomial method.
