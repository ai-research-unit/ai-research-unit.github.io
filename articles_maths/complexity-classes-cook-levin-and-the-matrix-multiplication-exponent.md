# __Complexity Classes, Cook–Levin and the Matrix-Multiplication Exponent__

## Introduction

Computability theory asks which functions can be computed by a finite procedure; complexity theory asks how many resources the procedure uses. This article introduces the decision problems and the polynomial-time classes $\mathrm P$ and $\mathrm{NP}$, the many-one reductions and the notion of an NP-complete problem, the Cook–Levin theorem that Boolean satisfiability is NP-complete, and the diagonalization technique with its time-hierarchy content and its limits. It then turns to the algebraic complexity of matrix multiplication: the tensor $\langle n,n,n\rangle$, its rank, Strassen's seven-multiplication algorithm for $2\times2$ matrices, the exponent $\omega$, the known upper and lower bounds, and the status of an $n^{9/4}$ claim. The two halves meet in Strassen's asymptotic spectrum of tensors, which is the subject of [Asymptotic Tensor Rank and the Asymptotic Spectrum](asymptotic-tensor-rank-and-the-asymptotic-spectrum.html) and its informational-sector counterpart [Asymptotic Tensor Rank on an Informational Sector](asymptotic-tensor-rank-on-an-informational-sector.html).

This article is the complexity layer beside [Computability Theory](computability-theory.html), which is recursion theory and has no complexity classes, and beside [Formal Logic and Computability](formal-logic-and-computability.html), which supplies the Turing machine and the halting problem. The decision to separate the two is deliberate: a lower bound on the asymptotic rank of a tensor is an algebraic statement about tensor rank, not a separation of $\mathrm P$ from $\mathrm{NP}$, and a diagonalization argument about time classes is not a construction of a Euclidean geometry.

## Decision Problems and Reductions

**Definition (decision problem).** A **decision problem** is a language $L\subseteq\{0,1\}^{*}$, or equivalently a subset $L\subseteq\mathbb N$ after a fixed encoding of finite strings by natural numbers. An **algorithm** decides $L$ if it accepts exactly the encodings in $L$ and halts on every input.

**Definition (polynomial-time many-one reduction).** For languages $A,B\subseteq\{0,1\}^{*}$, one writes $A\le_{m}^{p}B$ if there is a polynomial-time computable function $f$ such that
$$
x\in A\quad\Longleftrightarrow\quad f(x)\in B
$$
for all $x$. The relation $\le_{m}^{p}$ is reflexive and transitive. If $A\le_{m}^{p}B$ and $B\in\mathrm P$, then $A\in\mathrm P$; if $A\le_{m}^{p}B$ and $A$ is not in $\mathrm P$, then $B$ is not in $\mathrm P$.

**Remark (the choice of encoding).** The classes below are invariant under polynomial-time changes of encoding; the encoding of a finite object such as a graph, a formula or a matrix is fixed once and for all, and the length $n$ is the number of bits of the encoding. A polynomial in the input length is the same in the usual encodings.

## The Classes P, NP and coNP

**Definition (P).** $\mathrm P$ is the class of languages decided by a deterministic Turing machine in time polynomial in the input length:
$$
\mathrm P=\bigcup_{k\ge1}\mathrm{DTIME}(n^{k}) .
$$

**Definition (NP).** $\mathrm{NP}$ is the class of languages decided by a nondeterministic Turing machine in polynomial time:
$$
\mathrm{NP}=\bigcup_{k\ge1}\mathrm{NTIME}(n^{k}) .
$$
Equivalently, $L\in\mathrm{NP}$ if there is a polynomial-time decidable relation $R(x,w)$ and a polynomial $p$ such that
$$
x\in L\quad\Longleftrightarrow\quad \exists\,w,\ \lvert w\rvert\le p(\lvert x\rvert),\ R(x,w).
$$
The string $w$ is a **certificate** (or witness) for the membership of $x$ in $L$.

**Definition (coNP).** $\mathrm{coNP}$ is the class of complements of languages in $\mathrm{NP}$; equivalently, $L\in\mathrm{coNP}$ if there is a polynomial-time relation $R$ such that $x\in L$ iff for all certificates $w$ of polynomial length $R(x,w)$ holds.

**Basic inclusions.** $\mathrm P\subseteq\mathrm{NP}\subseteq\mathrm{PSPACE}\subseteq\mathrm{EXPTIME}$. The class $\mathrm P$ is closed under complement, and $\mathrm{NP}\cap\mathrm{coNP}$ contains the languages for which both a certificate and a certificate of non-membership exist; integer factorisation (the decision problem "does $n$ have a factor at most $k$") is a standard example of a problem in $\mathrm{NP}\cap\mathrm{coNP}$ not known to lie in $\mathrm P$. Whether $\mathrm P=\mathrm{NP}$ is open; whether $\mathrm{NP}=\mathrm{coNP}$ is open, and $\mathrm P=\mathrm{NP}$ would imply $\mathrm{NP}=\mathrm{coNP}$, but the converse is not known. The time hierarchy gives $\mathrm P\subsetneq\mathrm{EXPTIME}$, so at least one of the inclusions $\mathrm P\subseteq\mathrm{NP}$, $\mathrm{NP}\subseteq\mathrm{PSPACE}$, $\mathrm{PSPACE}\subseteq\mathrm{EXPTIME}$ is strict; none of the three individual inclusions is known to be strict.

**Definition (NP-hard and NP-complete).** A language $L$ is **NP-hard** if $A\le_{m}^{p}L$ for every $A\in\mathrm{NP}$; it is **NP-complete** if it is NP-hard and $L\in\mathrm{NP}$. If an NP-complete problem lies in $\mathrm P$, then $\mathrm P=\mathrm{NP}$; if one NP-complete problem is not in $\mathrm P$, then $\mathrm P\ne\mathrm{NP}$.

## The Cook–Levin Theorem

**Theorem (Cook–Levin).** The language
$$
\mathrm{SAT}=\{F:F\text{ is a Boolean formula in conjunctive normal form that is satisfiable}\}
$$
is NP-complete.

The result is due to Cook (1971) and, independently, Levin (1973). The proof is the encoding of the accepting computation of a nondeterministic polynomial-time machine as a Boolean formula.

**Proof idea.** Let $L\in\mathrm{NP}$ and let $M$ be a nondeterministic Turing machine deciding $L$ in time $T(n)\le n^k$. On an input $x$ of length $n$, introduce Boolean variables for the state, the tape contents and the head position of $M$ at each time $0\le t\le T(n)$ and each tape cell $0\le j\le T(n)$. The deterministic local rules of $M$, the initial configuration (the input $x$ plus blank tape), the unique accepting state at time $T(n)$, and the consistency of the head position are each expressed by clauses of size $O(T(n))$; the nondeterministic choices are the branch variables. The resulting formula $F_x$ has size polynomial in $n$ and is satisfiable if and only if $M$ has an accepting computation on $x$. The construction is uniform and can be computed in time polynomial in $n$, so $L\le_{m}^{p}\mathrm{SAT}$. Since SAT is in NP (guess the satisfying assignment and evaluate), SAT is NP-complete. $\square$

**Corollaries.** 3-SAT is NP-complete: reduce each clause of a CNF formula to a conjunction of clauses of size at most $3$ by introducing auxiliary variables (the standard Tseitin transformation). The independent set, clique, vertex cover, Hamiltonian cycle and subset-sum problems are NP-complete by polynomial-time reductions from 3-SAT. Each is in NP and no polynomial-time algorithm is known for any of them.

**What the theorem does and does not say.** Cook–Levin identifies a single language whose polynomial-time decidability is equivalent to $\mathrm P=\mathrm{NP}$; it does not prove $\mathrm P\ne\mathrm{NP}$. The theorem is a completeness statement, not a lower bound. The reductions it uses are polynomial-time many-one reductions; under weaker reductions (for example exponential-time reductions) the completeness notions change.

## Diagonalization and Its Limits

**Theorem (time hierarchy).** For every time-constructible function $t$ and every $k\ge1$, there is a language in $\mathrm{DTIME}(t(n)^{k+1})$ that is not in $\mathrm{DTIME}(t(n)^{k})$; in particular,
$$
\mathrm{DTIME}(n^{k})\subsetneq\mathrm{DTIME}(n^{k+1}),
\qquad
\mathrm P\subsetneq\mathrm{EXPTIME}.
$$
The nondeterministic time hierarchy theorem gives the analogous strict inclusions for $\mathrm{NTIME}$; the space hierarchy theorem gives the strict inclusions for $\mathrm{DSPACE}$ and $\mathrm{NSPACE}$.

**Proof idea.** The diagonal machine simulates the machines of the smaller class on their own encodings and reverses the answer; the simulation is carried out in the larger time bound, and the diagonal language differs from every machine of the smaller class on its own input. The time-constructibility of $t$ is used to reserve the time to carry out the simulation. $\square$

**What diagonalization does not give.** The hierarchy theorems separate time and space classes, but they do not separate $\mathrm P$ from $\mathrm{NP}$: the diagonal machine for $\mathrm P$ runs in time slightly above the polynomial bound of each fixed $\mathrm{DTIME}(n^k)$ and therefore does not land in $\mathrm{NP}$ by the argument. The limits of diagonalization are formalised by relativisation: there are oracles $A$ and $B$ with $\mathrm P^{A}=\mathrm{NP}^{A}$ and $\mathrm P^{B}\ne\mathrm{NP}^{B}$ (Baker–Gill–Solovay, 1975), so no argument that is invariant under adjoining an arbitrary oracle can settle $\mathrm P$ versus $\mathrm{NP}$. Circuit lower bounds face the further barrier of natural proofs (Razborov–Rudich); the diagonal method is a tool of the hierarchy theorems, not a proof of $\mathrm P\ne\mathrm{NP}$.

**Remark (the word "diagonalization" in the tensor context).** Diagonalization in the sense above is a technique of computability and complexity; it is not a construction of a geometric object. If a separate argument uses the word for an argument about tensor spectra, it must be checked against the definitions of this article and of [Asymptotic Tensor Rank and the Asymptotic Spectrum](asymptotic-tensor-rank-and-the-asymptotic-spectrum.html). No theorem of the standard complexity theory says that diagonalization produces an emergent Euclidean geometry.

## Matrix Multiplication and the Exponent $\omega$

**The matrix multiplication tensor.** Over a field $F$, the multiplication of $n\times n$ matrices is the bilinear map $(A,B)\mapsto AB$, and the associated tensor is
$$
\langle n,n,n\rangle=\sum_{i,j,k=1}^{n}E_{ik}\otimes E_{kj}\otimes E_{ji}\in M_n(F)\otimes M_n(F)\otimes M_n(F),
$$
where $E_{ab}$ are the matrix units; the trilinear form reads $\sum_{i,j,k}a_{ik}b_{kj}c_{ij}=\operatorname{tr}(C^{\mathsf T}AB)$ on $C=(c_{ij})$. The **tensor rank** $R(\langle n,n,n\rangle)$ is the least number $r$ such that the tensor is a sum of $r$ simple tensors; it equals the least number of scalar multiplications in a bilinear algorithm computing the product of two $n\times n$ matrices, the additions being free. The **exponent of matrix multiplication** is
$$
\omega=\inf\bigl\{\tau\in\mathbb R:\text{for every }\epsilon>0\text{ there is an algorithm in }O(n^{\tau+\epsilon})\bigr\}
=\inf\{\tau:R(\langle n,n,n\rangle)\le n^{\tau+o(1)}\}.
$$

**Strassen's algorithm and the $2\times2$ case.** Strassen (1969) showed
$$
R(\langle 2,2,2\rangle)\le7,
$$
by the seven-product decomposition of $2\times2$ matrix multiplication, giving $\omega\le\log_2 7\approx2.807355$. The rank of $\langle 2,2,2\rangle$ is exactly $7$: the Alder–Strassen bound gives
$$
R(\langle n,n,n\rangle)\ge2n^{2}-1,
$$
which at $n=2$ is $7$ and matches Strassen's algorithm; the bound also implies $\omega\ge2$. The Alder–Strassen bound is the standard general lower bound on the tensor rank of matrix multiplication and is sharp for $n=2$.

**Known bounds.** The upper bound has been improved in a long sequence: Strassen $2.807355$ (1969), Pan $2.795$ (1978), Bini–Capovani–Lotti–Romani $2.779$ (1979), Schönhage $2.522$ (1981), Coppersmith–Winograd $2.376$ (1990), Williams $2.3727$ (2012), Le Gall $2.37286$ (2014), and the best published bound known to the corpus is $\omega<2.371552$ (Vassilevska Williams–Xu–Xu–Zhou, 2024). The lower bound is $\omega\ge2$; the statement $\omega=2$ is open, and no lower bound strictly above $2$ is known. The gap is the central open problem of algebraic complexity.

| year | bound | source |
|---|---|---|
| 1969 | $\omega\le\log_2 7\approx2.807355$ | Strassen |
| 1978 | $\omega\le2.795$ | Pan |
| 1979 | $\omega\le2.779$ | Bini–Capovani–Lotti–Romani |
| 1981 | $\omega\le2.522$ | Schönhage |
| 1990 | $\omega\le2.376$ | Coppersmith–Winograd |
| 2012 | $\omega\le2.3727$ | Williams |
| 2014 | $\omega\le2.37286$ | Le Gall |
| 2024 | $\omega\le2.371552$ | Vassilevska Williams–Xu–Xu–Zhou |
| — | $\omega\ge2$ | Alder–Strassen |

**The status of an $n^{9/4}$ claim.** Since $9/4=2.25$, an explicit algorithm computing $n\times n$ matrix products in $O(n^{9/4})$ arithmetic operations would improve the best known upper bound $2.371552$ by a wide margin and would be a major result in algebraic complexity. No such algorithm is known in the standard bilinear model; the claim of an $n^{9/4}$ bound is not a theorem of the standard literature. The corpus records the claim as unverified and does not use it. An exponent $9/4$ would still leave $\omega=2$ open.

**The asymptotic spectrum of tensors.** Strassen's asymptotic spectrum of tensors (1988) is the compact Hausdorff space $\Delta$ of monotone multiplicative normalised functions on tensors, and Strassen's theorem identifies the asymptotic rank $R_\infty(T)$ with $\max_{\sigma\in\Delta}\sigma(T)$, a point $\sigma$ of the spectrum being a monotone multiplicative normalised function on tensors. The theory is the algebraic framework in which the upper bounds on $\omega$ are organised: the rank method, the laser method and the support-functionals of the spectrum produce upper bounds on $R_\infty(\langle n,n,n\rangle)$; the lower bound $R(\langle n,n,n\rangle)\ge2n^2-1$ is a separate, elementary rank inequality. The asymptotic spectrum of tensors is treated in [Asymptotic Tensor Rank and the Asymptotic Spectrum](asymptotic-tensor-rank-and-the-asymptotic-spectrum.html), its informational-sector version in [Asymptotic Tensor Rank on an Informational Sector](asymptotic-tensor-rank-on-an-informational-sector.html), and the spectral points in [Spectral Points and the Restriction Order](spectral-points-and-the-restriction-order.html). The spectral theory of tensors is distinct from the complexity classes of the first half of this article: a tensor-rank lower bound is not a lower bound on the running time of a Turing machine, and a class inclusion is not a statement about tensor rank.

## Summary

The classes $\mathrm P$ and $\mathrm{NP}$ are the polynomial-time deterministic and nondeterministic decision classes; $\mathrm{NP}$ has the certificate characterisation. Polynomial-time many-one reductions and NP-completeness organise the class; the Cook–Levin theorem makes $\mathrm{SAT}$ (and 3-SAT) NP-complete by encoding the computation tableau of a nondeterministic machine as a Boolean formula. Diagonalization gives the time and space hierarchy theorems ($\mathrm P\subsetneq\mathrm{EXPTIME}$), but relativisation and natural-proof barriers show that it does not settle $\mathrm P$ versus $\mathrm{NP}$. The exponent $\omega$ of matrix multiplication is the asymptotic exponent of the tensor rank of $\langle n,n,n\rangle$; Strassen's seven-multiplication algorithm gives $R(\langle2,2,2\rangle)=7$ and $\omega\le\log_2 7\approx2.807355$; the Alder–Strassen bound gives $R(\langle n,n,n\rangle)\ge2n^2-1$ and $\omega\ge2$; the best known upper bound is $\omega<2.371552$ (2024); an $n^{9/4}$ algorithm is not known.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathrm P$, $\mathrm{NP}$, $\mathrm{coNP}$ | polynomial-time deterministic, nondeterministic and complement classes |
| $\le_m^p$ | polynomial-time many-one reduction |
| $\mathrm{SAT}$, 3-SAT | Boolean satisfiability and its three-clause form |
| $\langle n,n,n\rangle$ | matrix multiplication tensor |
| $R(T)$ | tensor rank |
| $\omega$ | exponent of matrix multiplication |
| $\Delta$ | Strassen's asymptotic spectrum of tensors |
| $R_\infty(T)$ | asymptotic rank |

## Further Reading

- [Computability Theory](computability-theory.html), for recursion theory, the halting problem and the arithmetical hierarchy.
- [Formal Logic and Computability](formal-logic-and-computability.html), for Turing machines and the Church–Turing thesis.
- [Asymptotic Tensor Rank and the Asymptotic Spectrum](asymptotic-tensor-rank-and-the-asymptotic-spectrum.html), for Strassen's spectral theorem and the rank method.
- [The Modular Two-Error Bound and Cube-Exclusion Compression](the-modular-two-error-bound-and-cube-exclusion.html), for the tensor-geometric uses of the spectral points.
- Stephen A. Cook, "The complexity of theorem-proving procedures", *Proceedings of the Third Annual ACM Symposium on Theory of Computing* (1971), 151–158.
- Leonid A. Levin, "Universal sequential search problems", *Problems of Information Transmission* 9 (1973), 265–266.
- Volker Strassen, "Gaussian elimination is not optimal", *Numerische Mathematik* 13 (1969), 354–356; and "The asymptotic spectrum of tensors", *Journal für die reine und angewandte Mathematik* 384 (1988), 102–152.
- Christos H. Papadimitriou, *Computational Complexity* (Addison-Wesley, 1994), for the classes, Cook–Levin and the hierarchy theorems.
- Peter Bürgisser, Michael Clausen and M. Amin Shokrollahi, *Algebraic Complexity Theory* (Springer, 1997), for tensor rank, the exponent $\omega$ and the asymptotic spectrum.
