# __Entropy Inequalities for Bosonic Gaussian Channels__

----> <a href="../articles_physics_simplified/entropy-inequalities-for-bosonic-gaussian-channels_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The entropy of a bosonic state is the entropy of its density operator on the Fock space of *Fock Space and Creation/Annihilation Operators in Biquaternionic Form*; the Gaussian states are the ones fixed by their covariance matrix. The present article writes the entropy inequalities in which two bosonic inputs are combined at a beam splitter: the entropy photon-number inequality and the entropy power inequality. The inequalities are the standard literature's; where they are conjecture rather than theorem, the article says so.

## The Bosonic Mode and the Gaussian State

A bosonic mode is the pair of canonical operators $a,a^\dagger$ with $[a,a^\dagger]=1$ on $\ell^2(\mathbb N)$, the number basis $|n\rangle$ with $N=a^\dagger a$. The quadratures are $x=(a+a^\dagger)/\sqrt2$ and $p=(a-a^\dagger)/(i\sqrt2)$, with $[x,p]=i$. A state is **Gaussian** when its Wigner function is Gaussian: equivalently, it is the thermal state
$$
\rho(\bar n)=\frac{1}{\bar n+1}\sum_{n\ge0}\left(\frac{\bar n}{\bar n+1}\right)^n|n\rangle\langle n|
$$
under a displacement and a symplectic transformation. A Gaussian state is fixed by its first and second moments; the covariance matrix is the object the standard theory uses (cited).

## The Beam Splitter as a Channel

A beam splitter of transmissivity $\eta\in(0,1)$ is the unitary
$$
U_\eta=\exp\bigl(\theta(a^\dagger b-ab^\dagger)\bigr),\qquad \cos^2\theta=\eta ,
$$
acting on two modes. It sends the pair of input states $\rho,\sigma$ to the output $\Phi_\eta(\rho\otimes\sigma)=\operatorname{tr}_B(U_\eta(\rho\otimes\sigma)U_\eta^\dagger)$. The beam splitter is the standard model of loss in the channel of the corpus's *Covariant Qubit Channels* brought to the bosonic mode; the two modes at the output are correlated even when the inputs are independent, and the output entropy exceeds the input-entropy sum in the examples of the literature.

## The Entropy Photon-Number Inequality

The **entropy photon-number inequality** (EPNI) is the inequality between the von Neumann entropy of the output of the beam splitter and the input entropies and mean photon numbers. The standard statement (cited) bounds the output entropy from below by a function of the input entropies $S(\rho),S(\sigma)$ and the input mean photon numbers $\bar n_\rho,\bar n_\sigma$, with the beam-splitter transmissivity $\eta$ as parameter. The literature states it as a theorem in some regimes and as a conjecture in general; this article states it as the corpus states it, as a question, and cites the standard references (cited) for the cases in which it is proved.

## The Entropy Power Inequality

The **entropy power inequality** is the classical inequality
$$
\exp(2h(X+Y))\ge\exp(2h(X))+\exp(2h(Y))
$$
for independent continuous random variables $X,Y$ with the differential entropy $h$. The quantum version replaces the differential entropy by the von Neumann entropy of a bosonic Gaussian state and the sum by the beam-splitter combination (Giovannetti–Holevo–Mari–Werner; standard literature, cited). The quantum statement is the one relevant to the corpus: the output entropy of the beam splitter is bounded below by the entropy-powers of the inputs, and the inequality is the standard route to the additivity of the Gaussian-channel capacities.

## Finite Energy and the Convexity Route

The inequalities are stated for states of finite energy: $\operatorname{tr}(\rho N)<\infty$. The finite-energy hypothesis is needed for the entropies to be finite and for the Gaussian optimiser to exist; the standard literature states the finite-energy condition with the inequalities (cited). The **convexity** route goes through the relative entropy: the data-processing inequality of *Quantum Relative Entropy and Data Processing in the Biquaternion Framework* makes $D(\Phi(\rho)\|\Phi(\sigma))\le D(\rho\|\sigma)$, and the convexity of the entropy photon-number inequality follows from the convexity of $D$ in its first argument and the linearity of the channel. The route is standard (cited); this article does not reprove it.

## What the Corpus's Channel Family Covers

The corpus's qubit channels are the finite-dimensional spin-$\tfrac12$ channels; they do not contain the bosonic mode, because the beam splitter acts on the Fock space and not on $\mathbb C^2$. The bosonic mode is the Fock-space article's; the present article joins the two families by the entropy inequalities and records which statement belongs to each.

## Summary

The entropy photon-number inequality and the entropy power inequality bound the output entropy of a beam splitter below in terms of the input entropies and mean photon numbers. The entropy power inequality is a theorem; the entropy photon-number inequality is a question in general and a theorem in the regimes the literature records. Both are stated on finite-energy Gaussian states; the convexity route goes through the relative entropy.

## Summary of Notation

| symbol | meaning |
|---|---|
| $a,a^\dagger$ | bosonic annihilation and creation operators |
| $N=a^\dagger a$ | number operator, $\bar n$ its mean |
| $\eta$ | beam-splitter transmissivity |
| $S(\rho)$ | von Neumann entropy |
| $h$ | differential entropy |

## Further Reading

- Vittorio Giovannetti, Alexander Holevo, Giacomo Mari and Reinhard Werner, *Quantum Entropy Power Inequalities*, for the quantum entropy power inequality.
- The entropy photon-number inequality papers of the Shapiro group (standard literature), for the conjecture and its proved cases.
- Alexander Holevo, *Information Theory for Quantum Systems*, for the Gaussian-state entropy and the capacity statements.
