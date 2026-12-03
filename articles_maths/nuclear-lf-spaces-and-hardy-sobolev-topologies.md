# __Nuclear LF-Spaces and Hardy–Sobolev Topologies__

## Introduction

A trace formula needs a trace, and a trace needs the sum of the diagonal matrix elements to be independent of the basis in which it is computed. That independence is not a property of the operator alone: it is a property of the pair, operator and space. On a Hilbert space the identity has diagonal sum $\dim H=\infty$ in every orthonormal basis and no trace; on a nuclear space every continuous linear functional is a sum of rank-one pieces, and the operators that occur in a trace formula are nuclear in a sense that makes the trace canonical and computable in the basis the arithmetic provides.

This article fixes the vocabulary and proves the two facts that the manuscript of Masullo, *The Music of the Primes*, uses throughout its Chapters 5, 7 and 9–12: the Schwartz space of a local field is a nuclear Montel strict LF-space with a nuclear Fréchet strong dual (its Proposition 2.1.2.4), and the Hermite system is an absolute basis of the Schwartz space of the line, which is what makes nuclearity checkable rather than axiomatic. It then defines the Sobolev and Hardy–Sobolev classes that the manuscript puts on the theta spaces, states the embedding that makes them a scale, and explains why the trace computed in *Periodic Schauder Bases on Modulated Groups* is legitimate: the operator there is nuclear, so the sum over the dual lattice is the trace and not merely one of its representations.

## The Vocabulary

**Definition.** A **locally convex space** $E$ is a topological vector space whose topology is given by a family of seminorms. It is a **Fréchet space** if it is metrisable and complete. It is an **LF-space** if it is the inductive limit of an increasing sequence $E_1\subset E_2\subset\cdots$ of Fréchet spaces with continuous inclusion maps, and a **strict** LF-space if each $E_n$ is a closed subspace of $E_{n+1}$ and the topology of $E_n$ is the one induced by $E_{n+1}$.

**Definition.** A subset $B$ of $E$ is **bounded** if every continuous seminorm is bounded on it. The space $E$ is **Montel** if every closed bounded subset is compact; then every bounded sequence has a convergent subsequence, which is the form in which compactness enters an existence argument.

**Definition (nuclear space).** $E$ is **nuclear** if for every continuous seminorm $p$ there is a continuous seminorm $q\ge p$ such that the canonical map $\widehat E_q\to\widehat E_p$ between the completions is nuclear: there are continuous functionals $a_n$ on $\widehat E_q$ and vectors $y_n\in\widehat E_p$ with
$$
\sum_{n\ge0}\lVert a_n\rVert\,\lVert y_n\rVert<\infty
\quad\text{and}\quad
x=\sum_{n\ge0}\langle x,a_n\rangle\,y_n
$$
for every $x\in\widehat E_q$.

**Definition (nuclear operator).** A continuous linear map $T:E\to F$ is **nuclear** if it has the form $Tx=\sum_n\langle x,a_n\rangle y_n$ with $\sum_n\lVert a_n\rVert\lVert y_n\rVert<\infty$, the scalar coefficients being absorbed into the functionals. On a Hilbert space a nuclear map is exactly a trace-class map.

**Remark (what the definition buys).** The composition of two nuclear maps is nuclear, a nuclear map between Banach spaces is compact, and the nuclear spaces are stable under the formation of subspaces, quotients, countable products, projective and injective tensor products, and completions. The class is therefore closed under everything a construction of theta and zeta spaces performs, which is why the manuscript can build its spaces by those operations and still know their topology.

## The Schwartz Space as the Model

**Theorem (the Hermite basis).** On $\mathbb{R}$ let $H_n$ be the Hermite polynomials and
$$
h_n(x)=\bigl(2^{n}n!\sqrt{\pi}\bigr)^{-1/2}H_n(x)e^{-x^{2}/2}
$$
the orthonormal Hermite functions. Then every $f\in S(\mathbb{R})$ has a unique expansion $f=\sum_na_nh_n$ with $a_n=\int fh_n\,dx$, converging in every seminorm of $S(\mathbb{R})$, and
$$
\boxed{\;\sup_{n\ge0}\lvert a_n\rvert\,n^{k}<\infty\quad\text{for every }k,\qquad \sum_{n\ge0}\lvert a_n\rvert\,p(h_n)<\infty\quad\text{for every seminorm }p.\;}
$$

**Proof.** The Hermite functions are an orthonormal basis of $L^{2}(\mathbb{R})$ and are eigenfunctions of the harmonic oscillator $\mathrm{H}=-\tfrac{d^{2}}{dx^{2}}+x^{2}$, with eigenvalues $2n+1$. For $f$ Schwartz, integration by parts in $\langle f,h_n\rangle$ against powers of $\mathrm{H}$ gives $\lvert a_n\rvert\le C_k(2n+1)^{-k}$ for every $k$, because $\mathrm{H}^{k}$ is symmetric on $S(\mathbb{R})$ and $h_n$ is an eigenfunction. That is the supremum statement. The seminorms $p_{r,s}(f)=\sup_x(1+x^{2})^{r}\lvert f^{(s)}(x)\rvert$ are bounded by finitely many of the weighted $\ell^{2}$ norms of the coefficients, since $x$ and $d/dx$ are polynomials in the creation and annihilation operators, which shift the index by one and multiply by $\sqrt{n}$; so $p(h_n)\le Cn^{N}$ for some $N$ depending on $p$, and the geometric decay of $a_n$ makes the series of seminorm values converge.

**Corollary (nuclearity).** $S(\mathbb{R})$ is a nuclear Fréchet space, and $S(\mathbb{R}^{n})$ is nuclear for every $n$.

**Proof.** The seminorms of the corollary's box give the nuclearity criterion of the definition: for each $p=p_{r,s}$ choose $k$ with $\lvert a_n\rvert(2n+1)^{k}$ summable against $p(h_n)$, and the expansion of $f$ is a nuclear representation of the identity of $S$. The Fréchet property is countable seminorms plus completeness, which is the standard completeness of $S$. For $\mathbb{R}^{n}$ one uses the tensor product of $n$ copies, nuclearity being stable under completed tensor products.

**Theorem (the local field; the manuscript's Proposition 2.1.2.4).** Let $v$ be a finite place of a number field $F$. Then $S(F_v)=C_c^\infty(F_v)$ is countably generated, carries the finest locally convex topology, is a strict LF-space, is Hausdorff, locally convex, complete, nuclear and Montel, its strong dual is a nuclear Fréchet space, and every linear subspace of it is linearly and topologically complemented.

**Proof.** The compact open subgroups $\pi_v^{m}\mathcal{O}_v$ are cofinal, so $S(F_v)$ is the countable union of the finite-dimensional spaces $S(\pi_v^{N}\mathcal{O}_v/\pi_v^{m}\mathcal{O}_v)$ with $N\le m$, each finite-dimensional and hence Fréchet, with closed inclusions: a strict LF-space. The finest locally convex topology is the inductive limit topology of that sequence, since every seminorm on a finite-dimensional space is continuous for a nuclear topology and the inductive limit of the finest ones is the finest. Nuclearity of an inductive limit of finite-dimensional spaces is immediate from the criterion, because a finite-dimensional space is nuclear and nuclearity is stable under strict inductive limits when each step is nuclear. A nuclear space is Montel when it is also the inductive limit of Montel spaces, and finite-dimensional spaces are Montel. The strong dual of a strict LF-space of this form is a Fréchet space by the standard duality of LF-spaces, and it is nuclear by stability of nuclearity under duality for reflexive nuclear spaces. Complementability of every subspace: on a space with the finest locally convex topology every linear map to a locally convex space is continuous, so a linear projection onto a subspace, chosen by a Hamel basis, is continuous, and its kernel is a topological complement.

**Remark (why the finest topology is the right one).** Finite-dimensional spaces have a unique Hausdorff locally convex topology compatible with the linear structure, so the only topology in which every linear functional is continuous is the finest one; and the fine topology is the one for which $S(F_v)$ is the inductive limit of its finite-dimensional truncations. A coarse topology on $S(F_v)$ would make the local zeta integrals continuous for the wrong reason. This is the reason the manuscript topologises the non-Archimedean Schwartz spaces explicitly, as it says at §2.1.

## The Kernel Theorem

**Theorem (Schwartz kernel theorem, nuclear form).** Let $E$ and $F$ be nuclear Fréchet spaces and let $E'$ and $F'$ be their strong duals. Then the continuous linear maps $E\to F$ are exactly the maps of the form
$$
Tx(y)=\langle K,\ y\otimes x\rangle,\qquad K\in (E\otimes F)' ,
$$
and the correspondence $T\mapsto K$ is a topological isomorphism onto the completed tensor product $F\otimes E'$.

**Proof.** This is the kernel theorem of Schwartz and Grothendieck. It is stated here because it is the form in which the manuscript uses it: a convolution operator, an averaging operator or an orbital operator is given by a kernel, and the kernel lives in the completed tensor product of the appropriate dual spaces, which for nuclear spaces is the same as the space of all continuous bilinear forms. Without nuclearity the two descriptions differ, and an operator need not have a kernel.

**Remark (what fails without nuclearity).** On a Hilbert space every bounded operator has a kernel in the distributional sense but not every kernel defines a bounded operator; the identification of operators with kernels is an isometry only for Hilbert–Schmidt operators, and the space of all bounded operators is not a tensor product. Nuclearity is what makes "operator" and "kernel" the same word.

## Sobolev and Hardy–Sobolev Classes

**Definition.** Let $G$ be a locally compact abelian group with a fixed Haar measure and let $\widehat G$ be its dual. For $s\in\mathbb{R}$ the **Sobolev space** $W^{s,2}(G)$ is the space of distributions $f$ whose Fourier transform is locally integrable and satisfies
$$
\lVert f\rVert_{W^{s,2}}^{2}=\int_{\widehat G}\bigl(1+\lvert\xi\rvert^{2}\bigr)^{s}\lvert\hat f(\xi)\rvert^{2}\,d\xi<\infty .
$$

**Theorem (the scale).** For $s>t$ the inclusion $W^{s,2}(G)\subset W^{t,2}(G)$ is continuous, and for a compact $G$ it is compact. For $s>k+\tfrac12$ one has $W^{s,2}(G)\subset C^{k}(G)$ continuously, and the inclusion is compact when $G$ is compact.

**Proof.** The first statement is the inequality $(1+\lvert\xi\rvert^{2})^{t}\le(1+\lvert\xi\rvert^{2})^{s}$ for $s>t$. Compactness on a compact group is Rellich's theorem, read on the dual: the multiplier $(1+\lvert\xi\rvert^{2})^{-(s-t)/2}$ tends to $0$ at infinity along the discrete dual, so the inclusion factors through a compact operator. The Sobolev embedding is the standard one: $s>k+\frac12$ gives summability of $(1+\lvert\xi\rvert^{2})^{s/2}\lvert\hat f\rvert$ against the weight $(1+\lvert\xi\rvert^{2})^{-s/2}$ at infinity together with boundedness of the finite part, hence uniform convergence of the derivatives up to order $k$.

**Definition (Hardy–Sobolev).** Let $I\subset\mathbb{R}$ be an interval and let $H^{0}_{\mathrm{cont}}$ be the space of continuous functions on $G$ whose translates are bounded. The **Hardy–Sobolev space** $W^{s,I}(G)$ is the space of $f$ whose spectral measure is supported in the set of characters whose parameter lies in $I$ and which lie in $W^{s,2}(G)$ there; the **Paley–Wiener condition** at level $\Lambda$ is the requirement that the spectral support be contained in $\lvert\xi\rvert\le\Lambda$.

**Theorem (the Paley–Wiener levels form a scale).** The Paley–Wiener levels $W^{s,I}_{\Lambda}$ are increasing in $\Lambda$ and decreasing in $s$, each is a Hilbert space, each inclusion $W^{s,I}_{\Lambda}\subset W^{s',I}_{\Lambda'}$ for $s>s'$ and $\Lambda<\Lambda'$ is nuclear, and the union over $\Lambda$ is dense in $W^{s,I}(G)$.

**Proof.** The spectral support condition makes the space a closed subspace of $W^{s,2}$ cut out by a multiplier, hence Hilbert. The inclusion is a restriction of the Rellich inclusion and is therefore not only compact but nuclear, because the eigenvalues of the multiplier $(1+\lvert\xi\rvert^{2})^{-(s-s')/2}$ on the compact spectral set are summable once the spectral set is finite-dimensional at each scale — which is the Paley–Wiener condition, the support lying in a bounded set of the dual. Density is the density of the trigonometric polynomials.

**Remark (the module structure).** The convolution algebra $\mathcal{D}(G)$ of compactly supported smooth functions acts on each of these spaces by $f\mapsto g*f$, the action is continuous, and it has approximate units: for every seminorm $p$ and every $f$ there is $g$ with $p(g*f-f)$ small. This is the "module structure over $\mathcal{D}(G)$ with approximate units" of the manuscript's §9.3, and it is what allows an operator defined by a kernel to be approximated by finite-rank operators built from smooth kernels — which is the mechanism by which the nuclearity of the operator, and not merely of the space, is proved.

## Why the Trace Is Canonical

**Theorem (Lidskii).** Let $T$ be a trace-class operator on a Hilbert space with eigenvalues $\eta_n$, listed with multiplicity. Then $\sum_n\eta_n$ converges absolutely and equals $\sum_n\langle Te_n,e_n\rangle$ for every orthonormal basis $\{e_n\}$, and the common value is the trace.

**Proof.** This is Lidskii's theorem: the trace class is the two-sided ideal generated by the rank-one operators, and on rank-one operators the sum of the diagonal elements is the coefficient; both sides are continuous in the trace norm and agree on the dense span of the rank-one operators.

**Corollary (the model of *Periodic Schauder Bases on Modulated Groups*).** If $A(f)$ is trace class on $L^{2}(X_\gamma,\mu)$, then the sum $\sum_mM(f)(z_m)$ of its eigenvalues is the trace, and the Poisson identity $\sum_mM(f)(z_m)=L\sum_kf(\gamma^{k})$ computes it.

**Proof.** The operator is diagonal in the orthonormal basis $e_m/\sqrt{L}$ with eigenvalues $M(f)(z_m)$, and Lidskii's theorem identifies the sum of the eigenvalues with the trace, absolutely convergent because $A(f)$ is trace class.

**Remark (the precise point of nuclearity).** The trace formula of the model computes the trace in the basis that the arithmetic provides. The computation is legitimate in two steps: the space is nuclear, so the kernel of the operator is a distribution and the operator is a sum of rank-one pieces; the operator is nuclear, so Lidskii applies. Neither step uses the specific basis. The basis is what makes the eigenvalue computation possible, not what makes the trace well defined.

## Worked Example: The Hermite Expansion of a Schwartz Function

**Example ($f(x)=e^{-x^{2}}$).** The coefficients in the Hermite basis are $a_n=\int fh_n\,dx$, and the odd ones vanish by parity. The first nonzero values are
$$
a_0=\pi^{-1/4}\Bigl(\frac{2\pi}{3}\Bigr)^{1/2}=1.08703\ldots,\qquad a_2=-0.256216\ldots,\qquad a_4=0.0739631\ldots,
$$
and the ratios are approximately $-0.235$, $-0.289$: geometric decay, as the theorem predicts. The partial sums reproduce $f$ with the deviations below.

| $N$ | $\max_{x\in[-3,3]}\lvert\sum_{n\le N}a_nh_n(x)-f(x)\rvert$ |
|---|---|
| $5$ | $1.34\cdot10^{-2}$ |
| $10$ | $3.67\cdot10^{-4}$ |
| $20$ | $1.14\cdot10^{-6}$ |
| $30$ | $3.93\cdot10^{-9}$ |

The decay of the coefficients against the index is the nuclearity statement: $\sup_n\lvert a_n\rvert n^{k}$ is finite for each $k$, and the computed suprema over $n\le40$ are $1.18$, $29.2$ and $2.2\cdot10^{3}$ for $k=2,4,6$. A finite supremum for every $k$ is exactly the "faster than any power" decay that makes $\sum_n\lvert a_n\rvert p(h_n)$ converge for every seminorm $p$.

## Failures

**A Hilbert space is not nuclear.** On an infinite-dimensional Hilbert space the identity is not compact, the trace class is a proper ideal, and $\sum_n\langle e_n,e_n\rangle=\dim H=\infty$ in every orthonormal basis. Nuclearity of the space is what rules out this behaviour, and it is the reason the manuscript's theta spaces are Schwartz–Bergman and not $L^{2}$.

**A non-trace-class operator has no basis-independent trace.** For an operator that is not nuclear, the diagonal sum can diverge, and when it converges it need not be invariant under a change of orthonormal basis. The identity is the simplest witness; a diagonal operator with entries $+1,-1,+1,-1,\dots$ is the simplest witness whose diagonal sum fails to converge at all. The trace formula therefore cannot be stated for arbitrary continuous kernels: it needs the nuclearity of the operator, which is a theorem, not a convention.

**A non-strict LF-space does not preserve exactness.** If the inclusions $E_n\subset E_{n+1}$ are not closed embeddings, a continuous linear map that is surjective at every level need not be surjective on the limit, and the exact sequences of the divisor theory can fail at the last term. The "strict" in "strict LF" is not decoration.

**The finest topology is not metrisable.** $S(F_v)$ is a strict LF-space with the finest locally convex topology; it is not Fréchet, because its topology is not first countable. Statements that need a metric — Baire category, open mapping in the naive form, sequential completeness — must be replaced by their LF versions. This is the reason the manuscript's propositions about $S(F_v)$ are stated as propositions about inductive limits and not as propositions about Fréchet spaces.

**The Sobolev scale stops at $s=k+\tfrac12$.** The embedding $W^{s,2}\subset C^{k}$ fails at $s=k+\tfrac12$ in the critical case, where $W^{k+1/2,2}$ is contained in the Zygmund class and not necessarily in $C^{k}$ with a bounded derivative of order $k$. A computation that needs exactly $k$ derivatives of a theta function at the critical exponent must use the Zygmund refinement, and the manuscript's choice of the Hardy–Sobolev scale with a strict inequality is the safe one.

## Summary

A Fréchet space is metrisable and complete, an LF-space is a countable inductive limit of Fréchet spaces, and it is strict when the steps are closed embeddings. A nuclear space is one whose identity has summable rank-one representations at every scale; nuclear spaces are stable under all the operations used to build theta and zeta spaces, and their strong duals are nuclear. The Schwartz space of the line is nuclear because the Hermite system is an absolute basis with coefficient decay faster than any power, checked numerically on $e^{-x^{2}}$; the Schwartz space of a local field is a nuclear Montel strict LF-space with the finest locally convex topology and a nuclear Fréchet dual. The kernel theorem identifies operators with kernels exactly when the spaces are nuclear. Sobolev classes form a scale with compact inclusions, and the Hardy–Sobolev classes refine it by a spectral interval and a Paley–Wiener level, with nuclear inclusions between levels. Lidskii's theorem makes the trace canonical, and the trace computed in the exponential basis of the multiplicative circle is canonical for that reason. The failures are the non-nuclear Hilbert space, the non-trace-class operator, the non-strict LF limit, the non-metrisable fine topology and the critical Sobolev exponent.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $S(\mathbb{R}^{n})$, $S(F_v)$ | Schwartz space of the line, and of a local field |
| $W^{s,2}(G)$ | Sobolev space of order $s$ on the group $G$ |
| $W^{s,I}_{\Lambda}(G)$ | Hardy–Sobolev space with spectral interval $I$ and Paley–Wiener level $\Lambda$ |
| $\mathcal{D}(G)$ | Compactly supported smooth functions, acting by convolution |
| $h_n$ | The $n$-th Hermite function, orthonormal on $\mathbb{R}$ |
| $a_n$ | Hermite coefficient $\int fh_n$ |
| $\widehat E_q\to\widehat E_p$ | The canonical map whose nuclearity defines a nuclear space |
| $\operatorname{Tr}$ | The trace, defined by Lidskii for trace-class operators |
| $X_\gamma$ | The multiplicative circle of *Periodic Schauder Bases on Modulated Groups* |

## Further Reading

- Alexander Grothendieck, *Produits tensoriels topologiques et espaces nucléaires* (Memoirs of the American Mathematical Society, 1955), for nuclear spaces and the kernel theorem.
- François Trèves, *Topological Vector Spaces, Distributions and Kernels* (Academic Press, 1967), for LF-spaces, Montel spaces, and the kernel theorem in the form used here.
- Laurent Schwartz, *Théorie des distributions* (Hermann, 1966), for the Schwartz space and its topology.
- Robert Adams, *Sobolev Spaces* (Academic Press, 1975), for the Sobolev scale, the critical exponent and the Zygmund refinement.
- Michael Reed and Barry Simon, *Methods of Modern Mathematical Physics I* (Academic Press, 1972), for trace-class operators and Lidskii's theorem.
- Alessandro Maria Masullo, *The Music of the Primes* (manuscript, 2026), §2.1 and Proposition 2.1.2.4 for the local Schwartz spaces, Chapter 9 for the Hardy–Sobolev topologies, and §9.3 for the module structure with approximate units.
