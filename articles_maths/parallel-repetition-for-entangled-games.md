# __Parallel Repetition for Entangled Games__

## Introduction

A two-player game has a **value**: the largest probability with which two players, who see their own questions, can produce answers that satisfy the rule. The game can be repeated $n$ times, and the question is the value of the repetition. The classical answer is Raz's parallel repetition theorem for one-round games; the entangled case, in which the players share a quantum state, is the subject of this article. The corpus's rate-function language in *Large Deviations on an Informational Sector* and the tensor-product registers of *Registers: Tensor Products, Partial Trace and Entanglement* supply the vocabulary; the results are the standard literature's, and the questions are stated as questions.

## Two-Player Games and Their Values

A one-round two-player game $G$ has question sets $\mathcal X,\mathcal Y$, answer sets $\mathcal A,\mathcal B$, a question distribution $\pi$ and a predicate $V(x,y,a,b)\in\{0,1\}$. The **classical value** is
$$
\omega(G)=\max_{p,q}\ \Pr_{x,y\sim\pi}\bigl[V(x,y,a(x),b(y))=1\bigr],
$$
where the maximum is over deterministic functions $a:\mathcal X\to\mathcal A$, $b:\mathcal Y\to\mathcal B$. The **entangled value** allows the players to share a state $|\Psi\rangle\in\mathcal H_A\otimes\mathcal H_B$ and to apply a measurement depending on the question:
$$
\omega^*(G)=\sup_{|\Psi\rangle,\ \{A^a_x\},\ \{B^b_y\}}\ \Pr\bigl[V(x,y,a,b)=1\bigr].
$$
It is immediate that $\omega(G)\le\omega^*(G)$. The value of the CHSH game, $1/2+1/\sqrt8$, is the standard example of strict inequality.

## The $n$-Fold Repetition

The $n$-fold repetition $G^{\otimes n}$ is the game in which the questions are $n$ independent samples $(x_1,y_1),\dots,(x_n,y_n)$ and the predicate is satisfied when every coordinate is satisfied. The **parallel repetition question** asks for a relation between $\omega(G^{\otimes n})$ and $\omega(G)$; the **strong parallel repetition** conjecture asserted $\omega(G^{\otimes n})=\omega(G)^n$, and it is false: there are classical games whose repetition value decays more slowly (Feige–Verbitsky; standard literature, cited).

**Classical theorem (Raz, standard literature, cited).** For a one-round two-player game with $\omega(G)<1$ and answer sets of bounded size, there is a constant $c>0$ such that
$$
\omega(G^{\otimes n})\le \bigl(1-c(1-\omega(G))\bigr)^{\Omega(n)} ,
$$
and Holenstein's simplification of the proof keeps the same conclusion with a shorter argument. The proof is an information-theoretic argument; the sampling without replacement and the conditioning on a transcript are the standard steps.

## The Entangled Case

The entangled value behaves differently. The inequality $\omega^*(G^{\otimes n})\ge\omega^*(G)^n$ is trivial (the players repeat the strategy), and the question is whether the reverse holds up to a slack. The known counterexamples show that strong parallel repetition fails for entangled games as it fails classically; exponential decay has been proved in the cases that the standard literature records (Kempe–Vidick; standard literature, cited). The finite-dimension hypothesis — that the shared state lives in a fixed finite dimension $d$, possibly with $d$ depending on the game but not on $n$ — is the standard hypothesis of the theorems; without it, the answer can fail, because entanglement of unbounded dimension can be reused across the $n$ copies (standard literature, cited).

## Questions

- Does the entangled value of every finite-dimensional two-player one-round game decay exponentially under parallel repetition?
- What is the dependence on the local dimension $d$?
- Is there a threshold theorem — a value below which the repetition decays exponentially and above which it does not — and where is the threshold?
- Which sampling-without-replacement arguments survive in the entangled case?

These are stated as questions; the article claims no theorem beyond those quoted.

## Summary

The value of a two-player one-round game is defined classically and with shared entanglement. Classical parallel repetition is Raz's theorem; strong parallel repetition fails. The entangled case has exponential-decay results under finite dimension, counterexamples above the hypotheses, and the questions stated above.

## Summary of Notation

| symbol | meaning |
|---|---|
| $G$ | a two-player one-round game |
| $\omega(G)$ | classical value |
| $\omega^*(G)$ | entangled value |
| $G^{\otimes n}$ | $n$-fold repetition |
| $d$ | local dimension of the shared state |

## Further Reading

- Ran Raz, *A Parallel Repetition Theorem*, SIAM Journal on Computing (1998), for the classical theorem.
- Thomas Holenstein, *Parallel Repetition: Simplifications and the No-Signaling Case*, for the simplification of the proof.
- Julia Kempe and Thomas Vidick, *Parallel Repetition of Entangled Games*, for the entangled case.
- Uriel Feige and Moshe Verbitsky, *Error Reduction by Parallel Repetition — A Negative Result*, for the failure of strong parallel repetition.
