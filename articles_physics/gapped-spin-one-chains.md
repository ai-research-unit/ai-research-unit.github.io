# __Gapped Spin-One Chains__

----> <a href="../articles_physics_simplified/gapped-spin-one-chains_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The spin-one operators and their state space are written in *The Generalized Bloch Ball for Spin 1 in the Biquaternion Framework*; the index of a spectral problem in *The Index Theorem and the Zero-Mode Count in Biquaternionic Form*; the Gibbs layer in *Gibbs States and the Modular Hamiltonian in Biquaternionic Form*; the transfer operator and matrix-product states in *Area Laws and Tensor-Network Approximation*. This article writes the spin-one chain: the AKLT model and its exact ground state and gap, Haldane's conjecture as a conjecture, the rigorous status of the isotropic chain as a question, the transfer-matrix and boundary-field vocabulary, and the index reading of the edge state. The gap is stated as a question; no gap value and no certified gap statement is claimed.

## Spin-One Operators on the Chain

Let $\Lambda=\{1,\dots,N\}$ be a finite chain and let $\vec S_x$ be the spin-one operators: $\vec S_x^2=2$, the spectrum of $S_x^z$ is $\{-1,0,1\}$, and the components obey $[S_x^a,S_y^b]=i\epsilon_{abc}S_x^c\,\delta_{xy}$. The state space at each site is $\mathbb C^3$; the chain is the tensor product $\bigotimes_{x=1}^N\mathbb C^3$ of the three-level registers of *The Generalized Bloch Ball for Spin 1 in the Biquaternion Framework*. A **spin-one chain** is a local Hamiltonian
$$
H=\sum_x h_x(\vec S_x,\vec S_{x+1})
$$
with nearest-neighbour terms; the two models of this article are the isotropic Heisenberg chain, $h_x=\vec S_x\cdot\vec S_{x+1}$, and the AKLT chain below.

## The AKLT Model

The **AKLT model** (Affleck–Kennedy–Lieb–Tasaki) is
$$
H_{\mathrm{AKLT}}=\sum_x\Bigl(\vec S_x\cdot\vec S_{x+1}+\frac13\bigl(\vec S_x\cdot\vec S_{x+1}\bigr)^2\Bigr),
$$
which, up to an additive constant and the standard normalisation, is the projector onto the total-spin-$2$ channel of a neighbour pair: $\vec S_x\cdot\vec S_{x+1}$ has the eigenvalues $+1$, $-1$, $-2$ on the total-spin $2$, $1$, $0$ channels, so the term $\vec S_x\cdot\vec S_{x+1}+\frac13(\vec S_x\cdot\vec S_{x+1})^2+\frac23$ equals $2$ on the spin-$2$ channel and $0$ on the other two (standard literature, cited). The ground state is the **valence-bond solid**: each site's spin one is the symmetric part of two spin-$\tfrac12$ variables, and neighbouring sites share a singlet. The state has an exact representation as a **matrix-product state** of bond dimension $2$ with
$$
A^{+}=\sqrt{\tfrac{2}{3}}\begin{pmatrix}0&1\\ 0&0\end{pmatrix},\qquad
A^{0}=-\tfrac{1}{\sqrt3}\begin{pmatrix}1&0\\ 0&-1\end{pmatrix},\qquad
A^{-}=-\sqrt{\tfrac{2}{3}}\begin{pmatrix}0&0\\ 1&0\end{pmatrix},
$$
the $A$ of *Area Laws and Tensor-Network Approximation* (standard literature, cited). The AKLT ground state is the unique ground state with periodic boundary conditions, the gap of the AKLT Hamiltonian is a positive constant (proved by the standard transfer-matrix and spectral arguments of the literature, cited), and the open chain carries a spin-$\tfrac12$ edge degree of freedom at each end, giving a four-fold degeneracy.

## Haldane's Conjecture and Its Status

Haldane's conjecture (1983): the isotropic spin-$s$ Heisenberg chain is gapped for integer $s$ and gapless for half-integer $s$ (standard literature, Haldane; cited as a conjecture). The conjecture is supported by the nonlinear-sigma-model argument, by the Lieb–Schultz–Mattis theorem (which rules out a unique gapped ground state for half-integer $s$ — standard literature, cited), and by the spin-wave and numerical evidence.

The rigorous status of the isotropic spin-one chain is a question: the existence of a positive spectral gap for the isotropic spin-one Heisenberg chain has been the subject of a long proof literature, and the status is recorded here as a question, not as a theorem. The article claims no gap value and no gap theorem. What is established is the AKLT case (an explicit Hamiltonian with an exact gapped ground state) and the Lieb–Schultz–Mattis obstruction for the half-integer chains.

## The Transfer Matrix and Boundary Fields

The transfer matrix is the operator on the auxiliary (bond) space that builds the state: in the AKLT case it is the matrix $M=\sum_{i} A^{i}\otimes \bar A^{i}$ acting on pairs of spin-$\tfrac12$ variables, and the correlation functions and the gap of the model are read from its eigenvalues (standard literature, cited). The transfer operator of *Area Laws and Tensor-Network Approximation* is the same object in the general matrix-product language.

**Boundary fields.** A chain with free ends carries the edge spin-$\tfrac12$ of the valence-bond construction; a boundary field or a boundary term $\vec B\cdot\vec S_1$ lifts or keeps the edge degeneracy. The edge state is the standard boundary phenomenon of the AKLT and Haldane chains (standard literature, cited); the article states the vocabulary and leaves the phase structure of general boundary fields as a question.

## The Gap as a Spectral Question

The **gap** of the chain is the spectral gap of the Hamiltonian above its ground state, defined as the infimum of the spectrum above the ground-state energy in the thermodynamic limit. For the AKLT model it is positive; for the isotropic spin-one chain it is the Haldane question; for the isotropic spin-$\tfrac12$ chain it is zero (Lieb–Schultz–Mattis; standard literature, cited). The gap is the quantity that the area-law and matrix-product theory of *Area Laws and Tensor-Network Approximation* takes as its hypothesis; the article records that the hypothesis is a theorem only in the AKLT and related cases.

## The Index Reading of the Edge State

The edge spin-$\tfrac12$ is a zero mode of the open chain, and the index of *The Index Theorem and the Zero-Mode Count in Biquaternionic Form* is the algebraic count of such modes: the bulk matrix-product state with bond dimension $2$ carries a half-integer end degree of freedom, and the index counts the unpaired modes of the boundary. The biquaternion reading of the index article is the corpus's; the standard reading is the one of the matrix-product classification (standard literature, cited). The article states the reading and does not go beyond it.

## Summary

The spin-one chain has the AKLT Hamiltonian with its exact valence-bond ground state (a bond-dimension-2 matrix-product state), a positive gap, and edge spin-$\tfrac12$ modes; the isotropic Heisenberg chain has Haldane's conjecture (gapped for integer spin) as a conjecture, the Lieb–Schultz–Mattis obstruction for half-integer spin, and the rigorous gap status of the isotropic spin-one chain is a question. The transfer matrix and the boundary fields are the standard tools; the index counts the edge modes.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\vec S_x$ | spin-one operator at site $x$ |
| $H_{\mathrm{AKLT}}$ | the AKLT Hamiltonian |
| $A^{i}$ | matrix-product tensors of bond dimension $2$ |
| $M$ | transfer matrix |
| $\Delta$ | spectral gap |

## Further Reading

- Ian Affleck, Tom Kennedy, Elliott H. Lieb and Hal Tasaki, *Valence Bond Ground States in Isotropic Quantum Antiferromagnets*, Communications in Mathematical Physics (1988), for the AKLT model.
- Duncan Haldane, *Continuum Dynamics of the 1-D Heisenberg Antiferromagnet: Identification with the $O(3)$ Nonlinear Sigma Model*, for the conjecture.
- Elliott H. Lieb, Theodore Schultz and Daniel Mattis, *Two Soluble Models of an Antiferromagnetic Chain*, for the Lieb–Schultz–Mattis theorem.
- Matthew B. Hastings, *An Area Law for One-Dimensional Quantum Systems*, and *Area Laws and Tensor-Network Approximation*, for the matrix-product reading.
