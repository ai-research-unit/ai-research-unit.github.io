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

The **entropy photon-number inequality** (EPNI) is the conjectured quantum analogue of the entropy power inequality: for the beam splitter of transmissivity $\eta$ acting on two modes in independent states $\rho$, $\sigma$, the output $\rho_c$ satisfies
$$
N(\rho_c)\ge\eta\,N(\rho)+(1-\eta)\,N(\sigma),
$$
where $N(\rho)=g^{-1}(S(\rho))$ is the entropy photon-number, $g(x)=(x+1)\ln(x+1)-x\ln x$ the entropy of a thermal state of mean photon number $x$, and $S$ the von Neumann entropy (Guha–Erkmen–Shapiro; standard literature, cited). It is equivalent to the statement that the output entropy is at least that of a thermal state of mean photon number $\eta N(\rho)+(1-\eta)N(\sigma)$. The inequality is a conjecture in general; the literature records the regimes in which it is proved, and this article states it as a question and cites the standard references (cited) for the proved cases.

## The Entropy Power Inequality

The **entropy power inequality** is the classical inequality
$$
\exp(2h(X+Y))\ge\exp(2h(X))+\exp(2h(Y))
$$
for independent continuous random variables $X,Y$ with the differential entropy $h$. The quantum versions replace the differential entropy by the von Neumann entropy: the quantum entropy power inequality (qEPI) bounds the output entropy linearly, $S(\rho_c)\ge\eta S(\rho)+(1-\eta)S(\sigma)$, and the entropy photon-number inequality above strengthens it through the concave function $g$ (König–Smith; Giovannetti–Holevo–Mari–Werner; standard literature, cited). The quantum statement is the one relevant to the corpus: the output entropy of the beam splitter is bounded below in terms of the input entropies, and the inequality is the standard route to the capacities of bosonic Gaussian channels.

## Finite Energy and the Convexity Route

The inequalities are stated for states of finite energy: $\operatorname{tr}(\rho N)<\infty$. The finite-energy hypothesis is needed for the entropies to be finite and for the Gaussian optimiser to exist; the standard literature states the finite-energy condition with the inequalities (cited). The **convexity** reading goes through the relative entropy: the data-processing inequality of *Quantum Relative Entropy and Data Processing in the Biquaternion Framework* makes $D(\Phi(\rho)\|\Phi(\sigma))\le D(\rho\|\sigma)$. The proved cases of the entropy photon-number inequality are deduced in the literature from the minimum-output-entropy statements for gauge-covariant channels (standard literature, cited); this article does not reprove them.

## What the Corpus's Channel Family Covers

The corpus's qubit channels are the finite-dimensional spin-$\tfrac12$ channels; they do not contain the bosonic mode, because the beam splitter acts on the Fock space and not on $\mathbb C^2$. The bosonic mode is the Fock-space article's; the present article joins the two families by the entropy inequalities and records which statement belongs to each.

## Summary

The entropy photon-number inequality and the entropy power inequality bound the output entropy of a beam splitter below in terms of the input entropies and mean photon numbers. The classical entropy power inequality and its quantum linear form (qEPI) are theorems; the entropy photon-number inequality is a question in general and a theorem in the regimes the literature records. Both are stated for finite-energy states; the convexity reading goes through the relative entropy.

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
