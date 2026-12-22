# __Asymptotic Entropy of Random Walks and Amenability__

## Introduction

For a random walk on a countable group or a graph, the asymptotic entropy measures the exponential growth rate of the number of a typical sample path, and the asymptotic entropy rate is the quantity $\frac1nH(S_n)$ for the position $S_n$. Avez's formula identifies the asymptotic entropy with the growth rate of the random walk, and the theorems of Kesten, Guivarc'h and Varopoulos relate the spectral radius of the transition operator, the growth of the group and return probabilities to amenability. This article states these results; the group-action ergodic theory is in *Ergodic Theory of Group Actions*, and the entropy of a dynamical system is in *Entropy Rates and the Shannon–McMillan–Breiman Theorem*.

## Entropy and the asymptotic entropy

Let $\mu$ be a probability measure on a countable group $\Gamma$, and let $(S_n)$ be the random walk with increments distributed as $\mu$, so that $S_n=g_1\cdots g_n$ for i.i.d. $g_{\imath}\sim\mu$. Denote by $p_n$ the law of $S_n$.

**Definition.** The **Shannon entropy** of the walk at time $n$ is $H(p_n)=-\sum_gp_n(g)\log p_n(g)$. The **asymptotic entropy** is

$$
h(\mu)=\lim_{n\to\infty}\frac1nH(p_n),
$$

the limit existing by subadditivity of the entropy of the increments: $H(S_{n+m})\le H(S_n)+H(S_m)$ because $S_{n+m}=S_n\cdot(S_n^{-1}S_{n+m})$ and the two factors are independent.

**Proposition (Avez's formula).** If $\mu$ is finitely supported and generates $\Gamma$, then

$$
h(\mu)=\lim_{n\to\infty}-\frac1n\log p_n(S_n)
$$

almost surely, and the two limits agree. Thus the asymptotic entropy equals the exponential decay rate of the probability of the typical path, the random-walk analogue of the Shannon–McMillan–Breiman theorem.

**Example (free group).** For the simple random walk on the free group $F_d$ with $d$ generators, the typical distance grows at speed $(d-1)/d$, and the entropy rate is $h(\mu)=\frac{d-1}{d}\log(2d-1)$ (for $d=1$ this is $0$). The support grows like $(2d-1)^n$, but the distribution is concentrated on the typical sphere, not uniform on the full support. For a symmetric random walk on $\mathbb Z^d$ the entropy grows like $\frac d2\log n$, so the asymptotic entropy is $0$; the growth is polynomial.

## Spectral radius, growth and amenability

Let $P$ be the transition operator of the random walk on $\ell^2(\Gamma)$, $Pf(g)=\sum_h\mu(h)f(gh)$, and let $\rho=\|P\|_{\ell^2\to\ell^2}$ be its norm (the spectral radius when the walk is symmetric).

**Theorem (Kesten).** For a symmetric probability measure $\mu$ on a countable group $\Gamma$ whose support generates $\Gamma$, $\rho=1$ if and only if $\Gamma$ is amenable. If $\Gamma$ is nonamenable, $\rho<1$ and the spectral radius is the $L^2$-decay rate of the return probabilities.

**Theorem (Guivarc'h).** For a finitely generated group and a symmetric random walk whose support generates it, with $v_n=|\operatorname{supp}\mu^{*n}|$, the growth $\limsup v_n^{1/n}$ equals the exponential growth rate of $\Gamma$ with respect to the word metric, and the volume growth is independent of the generating set. In particular, for a free group of rank $d$ the exponential growth is $2d-1$.

**Theorem (Varopoulos).** On a finitely generated group of polynomial growth of degree $D$ (or more generally with the doubling property), the return probabilities satisfy

$$
p_n(e)\asymp n^{-D/2}.
$$

Thus for $\mathbb Z^d$ the return probability decays like $n^{-d/2}$, the same exponent as the local limit theorem.

**Proposition (entropy and spectral radius).** For a symmetric random walk with finite support, $h(\mu)\ge-2\log\rho(\mu)$. For the simple random walk on the free group $F_d$, $\rho=\sqrt{2d-1}/d$ and $h(\mu)=\frac{d-1}{d}\log(2d-1)$, so the inequality is strict for $d\ge2$. The inequality is the entropy analogue of Kesten's theorem: small spectral radius means exponential decay of return probabilities, which forces positive asymptotic entropy.

**Theorem (amenability and entropy).** A finitely generated group is amenable if and only if the asymptotic entropy of some (equivalently every) finitely supported symmetric generating walk is zero. The proof uses the Følner condition: on an amenable group, almost invariant finite sets and the Furstenberg–Kesten formula force the asymptotic entropy to vanish (Avez–Kaimanovich–Vershik); on a nonamenable group, exponential growth and Kesten's theorem force positive entropy.

## Summary

The asymptotic entropy $h(\mu)=\lim\frac1nH(p_n)$ is the exponential rate of the typical path's probability (Avez). For a symmetric random walk, Kesten's theorem identifies amenability with spectral radius $1$; Guivarc'h's theorem identifies the exponential growth of the walk with the volume growth of the group; Varopoulos's theorem gives the polynomial decay $n^{-D/2}$ in polynomial growth; and amenability is equivalent to vanishing asymptotic entropy.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mu$ | Random-walk increment law |
| $p_n$ | Law of $S_n$ |
| $h(\mu)$ | Asymptotic entropy |
| $P$ | Transition operator |
| $\rho$ | Spectral radius/norm of $P$ |
| Følner set | Finite set with small boundary |
| amenable | Existence of Følner sets |

## Further Reading

- André Avez, "Entropies des groupes de type fini", *Comptes Rendus de l'Académie des Sciences* 268 (1969), A28–A31.
- Harry Kesten, "Symmetric random walks on groups", *Transactions of the American Mathematical Society* 92 (1959), 336–354.
- Yves Guivarc'h, "Croissance polynomiale et périodes des fonctions harmoniques", *Bulletin de la Société Mathématique de France* 101 (1973), 333–379.
- Nicholas Th. Varopoulos, "Théorie du potentiel sur des groupes et des variétés", *Comptes Rendus de l'Académie des Sciences* 302 (1986), 203–205.
- The corpus article *Ergodic Theory of Group Actions*.
