# __The Bowen–Ruelle Measure and Equilibrium States__

## Introduction

For a hyperbolic diffeomorphism the unstable directions expand and the stable directions contract, and there is a distinguished invariant measure whose conditional measures along the unstable manifolds are absolutely continuous: the Bowen–Ruelle or SRB measure. It is the equilibrium state of the geometric potential $-\log|\det(Df|_{E^u})|$, is approximated by the corresponding weighted periodic-orbit measures, and satisfies Pesin's entropy formula. The hyperbolic and symbolic structure remains in *Hyperbolic Dynamics and Anosov Systems*; this article isolates the Bowen–Ruelle subsection as the hyperbolic specialisation of thermodynamic formalism.

Throughout, $f$ is a $C^{1+\alpha}$ topologically transitive Anosov diffeomorphism of a compact manifold, or its restriction to a basic set of an Axiom A diffeomorphism.

## The Bowen–Ruelle Measure

**Theorem (Bowen–Ruelle; Sinai, Ruelle, Bowen).** Let $f$ be a $C^{1+\alpha}$ topologically transitive Anosov diffeomorphism of a compact manifold, or the restriction to a basic set of an Axiom A diffeomorphism. Then $f$ has a unique **SRB measure** (the Bowen–Ruelle measure): an $f$-invariant probability measure $\mu$ whose conditional measures on the unstable manifolds are absolutely continuous with respect to the Riemannian volume. The measure $\mu$ is ergodic, and it is mixing when $f|_\Lambda$ is topologically mixing; it satisfies Pesin's formula $h_\mu(f)=\int\lambda^+\,d\mu$, and it is the measure of maximal entropy exactly when the potential $-\log|\det(Df|_{E^u})|$ is cohomologous to a constant, in which case $h_\mu(f)=h_{\mathrm{tpl}}(f)=\log\rho(A)$ for the transition matrix $A$ of a Markov partition; for a general Anosov system the measure of maximal entropy is a different equilibrium state. Moreover the measure is the equilibrium state of the potential $-\log|\det(Df|_{E^u})|$, that is, the unique Gibbs state of the topological pressure of that potential, and the corresponding weighted periodic-orbit measures converge to it; this is the content of the **thermodynamic formalism** of Bowen and Ruelle.

*Proof (sketch).* The measure is constructed in the thermodynamic formalism from the Ruelle transfer operator $\mathcal L u(x)=\sum_{y \in f^{-1}(x)}\exp(\digamma_{\mathrm{map}}(y))u(y)$ with the potential $\digamma_{\mathrm{map}}=-\log|\det(Df|_{E^u})|$; the Gibbs property is the pair of equations $\mathcal L u^*=\exp(P(\digamma_{\mathrm{map}}))u^*$ for a positive Hölder eigenfunction and $\mathcal L^*\mu=\exp(P(\digamma_{\mathrm{map}}))\mu$ for the eigenmeasure, and the existence and uniqueness are obtained from the Perron–Frobenius theory of $\mathcal L$ on the space of Hölder functions, where $\mathcal L$ is quasi-compact because the inverse branches are uniform contractions. The ergodicity and mixing are those of the Gibbs measure for a Hölder potential on a hyperbolic set, and Pesin's formula is the identification of the entropy with the pressure. The details are the standard theory of Sinai, Ruelle and Bowen, cited below.

**Corollary (equidistribution and equilibrium states).** For a topologically mixing Anosov diffeomorphism, the equal-weight measures equidistributed on the periodic orbits converge to the measure of maximal entropy, while the periodic-orbit measures weighted by the geometric potential converge to the Bowen–Ruelle measure, and

$$
h_{\mathrm{tpl}}(f)=\lim_{n\to\infty}\frac1n\log\#\operatorname{Fix}(f^n)=\log\rho(A), \qquad h_\mu(f)=\int\lambda^+\,d\mu ,
$$

with $\rho(A)$ the spectral radius of the transition matrix of a Markov partition; the two displayed numbers agree exactly when the Bowen–Ruelle measure is the measure of maximal entropy, which is the case for the linear automorphisms of the torus but not for a general Anosov diffeomorphism. In the transitive case the same statements hold for the iterate on each mixing piece of the spectral decomposition. The corresponding statements for Anosov flows hold with the Liouville-type measure replaced by the Bowen–Ruelle measure of the flow, normalised so that the entropy of the time-one map is the sum of the positive exponents per unit time; the geodesic flow of a negatively curved manifold is the classical case, and its ergodicity, mixing and entropy are treated in *Ergodic Theory*.

**Example (the linear Anosov diffeomorphism).** For the torus automorphism induced by $A=\begin{pmatrix}2&1\\1&1\end{pmatrix}$ the Bowen–Ruelle measure, the measure of maximal entropy and the normalised area are the same measure — the Haar measure of the torus — because the map is an affine automorphism; the entropy is $\log\frac{3+\sqrt5}{2}$, the sum of the positive Lyapunov exponents is the logarithm of the larger eigenvalue, and Pesin's formula reduces to the identity between them. This is the exceptional case in which the three measures coincide; for a general Anosov diffeomorphism the Bowen–Ruelle measure is the smooth measure only in this homogeneous situation.


## Summary

The Bowen–Ruelle measure is the unique invariant measure whose conditional measures on unstable manifolds are absolutely continuous. It is ergodic, is mixing when the system is topologically mixing, satisfies Pesin's formula $h_\mu(f)=\int\lambda^+\,d\mu$, is the equilibrium state of $-\log|\det(Df|_{E^u})|$, and is approximated by the corresponding weighted periodic-orbit measures. It is the measure of maximal entropy only when the geometric potential is cohomologous to a constant; equal-weight periodic-orbit measures converge to the measure of maximal entropy.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $f$ | $C^{1+\alpha}$ hyperbolic diffeomorphism |
| $E^s$, $E^u$ | Stable and unstable subbundles |
| $\mu$ | Bowen–Ruelle measure |
| $\lambda^+(x)$ | Sum of positive Lyapunov exponents |
| $\digamma_{\mathrm{map}}$ | Potential $-\log|\det(Df|_{E^u})|$ |
| $P(\digamma_{\mathrm{map}})$ | Topological pressure |
| $\mathcal L$ | Ruelle transfer operator |
| SRB | Sinai–Ruelle–Bowen measure |

## Further Reading

- Rufus Bowen, *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms* (Springer, 1975).
- David Ruelle, *Thermodynamic Formalism* (Addison-Wesley, 1978).
- Ya. G. Sinai, "Gibbs measures in ergodic theory", *Russian Mathematical Surveys* 27 (1972), 21–69.
- Lai-Sang Young, "What are SRB measures, and which dynamical systems have them?", *Journal of Statistical Physics* 108 (2002), 733–754.
