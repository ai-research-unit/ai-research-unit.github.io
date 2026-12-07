# __The Collapse of the Fock Space: One History in Place of a Superposition__

----> <a href="../articles_physics/the-collapse-of-the-fock-space-one-history-in-place-of-a-superposition.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** At $\varepsilon_{\mathrm{cls}}\to0$ the mode amplitudes become $c$-numbers and the number operator's commutator vanishes. With it vanishes the antisymmetric part of the two-point function, which is the transition amplitude. What survives is the symmetric part, a Green's function of the classical equation. That is why the propagator can be read on both sides of the corner and the cross section cannot.

$$
\boxed{\;G_2=\underbrace{\tfrac12\langle\{\phi(x),\phi(y)\}\rangle}_{\text{survives}}
+\underbrace{\tfrac12\langle[\phi(x),\phi(y)]\rangle}_{\text{vanishes with}\ \frac{1}{2\pi}}.\;}
$$

## The Load-Bearing Ideas

### 1. The quantum content sits in one commutator

$$
\phi(x)=\int\frac{\mathrm d^{3}p}{(2\pi)^{3}}\frac{1}{\sqrt{2E_p}}
\left(a_p e^{-ip\cdot x}+a^{\dagger}_p e^{ip\cdot x}\right),
\qquad
[a_p,a_q^{\dagger}]=\frac{1}{2\pi}(2\pi)^{3}\delta^{3}(\mathbf p-\mathbf q).
$$

At $\varepsilon_{\mathrm{cls}}=0$ the amplitudes commute and can be diagonalised together. The tower of $n$-particle states becomes one representation in which every mode has a definite amplitude: one history.

### 2. It is not decoherence

Decoherence selects one branch and hands the others to an environment. The corner removes the algebra that made the branches distinct, so a superposition of one particle and two is not suppressed — it ceases to be expressible.

### 3. The split of the two-point function

$$
\langle\phi\phi\rangle=\tfrac12\langle\{\phi,\phi\}\rangle+\tfrac12\langle[\phi,\phi]\rangle .
$$

The antisymmetric part is

$$
[\phi(x),\phi(y)]=\frac{1}{2\pi}\int\frac{\mathrm d^{3}p}{(2\pi)^{3}}\frac{1}{2E_p}
\left(e^{-ip\cdot(x-y)}-e^{ip\cdot(x-y)}\right),
$$

which is $\frac{1}{2\pi}$ times a fixed distribution. The symmetric part's response piece is the inverse of the classical operator.

### 4. What survives is an inverse

$$
G(x-y)=\int\frac{\mathrm d^{4}p}{(2\pi)^{4}}\frac{e^{-ip\cdot(x-y)}}{p^{2}-m^{2}+i\epsilon},
\qquad
G(x)=\frac{1}{4\pi^{2}(x^{2}-i\epsilon)}\ \ (m=0).
$$

No $\frac{1}{2\pi}$ appears. The retarded, advanced and Feynman versions differ by solutions of the homogeneous equation — a choice of boundary condition, not of vacuum.

### 5. The propagator against the cross section

| object | what it is | at the corner |
|---|---|---|
| propagator | an inverse $K^{-1}$ | survives unchanged |
| cross section | a squared overlap | $0/0$, undefined |
| optical theorem | imaginary part against total rate | $0=0$, useless |

A propagator is an inverse, and an inverse does not need an amplitude. A cross section is a squared overlap, and the overlap has gone with the algebra.

### 6. What is lost

The particle interpretation. A solution is not a state with $n$ quanta; its energy is the integral of the stress tensor, not the sum of $\frac{1}{2\pi}\omega$ over occupied modes. The two agree in the mean and differ in the fluctuation, and the difference is the corner.

### 7. The count per mode

$$
\operatorname{span}\{|0\rangle,|1\rangle,\dots\}\ \longrightarrow\ \mathbb{R}^{2}=\{(q,p)\},
\qquad \infty\to2 .
$$

Nothing is truncated: every Fock state is a superposition of two coherent labels, and the corner keeps the labels.
Ehrenfest's theorem is exact for the free field, so the mean obeys the classical equation with no correction, and the
only thing a general state adds is a spread about that mean.

The algebra of $N$ survives intact; what vanishes is $N$'s commutator with a bilinear, and a bilinear is what builds
a transition amplitude.

## What the Article Does Not Claim

- It does not claim the propagator changes; it claims the propagator was never the quantum part.
- It does not claim the cross section is zero; it is undefined, a ratio of zero to zero.
- It does not claim decoherence; the corner removes branches rather than selecting one.
- It does not re-derive the empty diagram; it states what the corner does to its two ingredients.

## Five-Sentence Summary

1. The promotion puts all the quantum content into the mode commutator, which is proportional to $\frac{1}{2\pi}$.
2. Sending $\varepsilon_{\mathrm{cls}}\to0$ makes the amplitudes commute and collapses the Fock space to one history.
3. The two-point function splits into a symmetric Green's function and an antisymmetric transition amplitude.
4. The antisymmetric part vanishes with $\frac{1}{2\pi}$; the symmetric part survives and is $\frac{1}{2\pi}$-free.
5. So the propagator is readable on both sides and the cross section is not.

## One-Sentence Version

The classical limit of the Fock space is one history rather than a superposition, because the only thing that vanishes is the antisymmetric part of the two-point function, which is the amplitude, while the symmetric part, which is the propagator, was never quantum.

## What This Simplification Omits

- The conventions preamble, the coherent-state reading, the explicit commutator function, the boundary-condition discussion, the full neighbouring-objects section, the six checks, the notation table and the further reading.

Kept: the mode algebra; the difference from decoherence; the split of the two-point function; the surviving inverse; the table of propagator against cross section; what is lost.
