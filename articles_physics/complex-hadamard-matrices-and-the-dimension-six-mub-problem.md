# __Complex Hadamard Matrices and the Dimension-Six MUB Problem__

----> <a href="../articles_physics_simplified/complex-hadamard-matrices-and-the-dimension-six-mub-problem_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A complex Hadamard matrix is a square matrix of unimodular entries whose rows are orthogonal. It is the transition matrix between two orthonormal bases that are as far apart as two bases can be: every entry has modulus $1/\sqrt d$. The corpus's *Mutually Unbiased Bases and the Kochen–Specker Obstruction* records the $d+1$ bound and the case $d=6$ as open; the present article supplies the matrix-side object, its equivalence relations and its classification, and writes the connection to that open case.

## The Object and the Fourier Family

A complex Hadamard matrix of order $d$ is a matrix $H\in M_d(\mathbb C)$ with
$$
\lvert H_{ij}\rvert=1\quad\text{for all }i,j,\qquad HH^{\dagger}=d\,I .
$$
The Fourier matrix $F_d$ with entries $F_{ij}=\omega^{ij}$, $\omega=e^{2\pi i/d}$, is the standard example. A family interpolating between $F_d$ and its reverse is the **Fourier family** (standard literature, cited); it is one of the known infinite families of complex Hadamard matrices.

## Equivalence and Dephasing

Two complex Hadamard matrices are **equivalent** when one is obtained from the other by permuting rows and columns, multiplying rows and columns by unimodular phases, and transposing or conjugating. The equivalence relation is the one of the bases: the permutations and phases are the changes of basis within each of the two bases, and the transpose is the interchange of the bases.

**Dephasing** identifies matrices that give the same set of diagonal projections in a fixed basis: two matrices are dephasing-equivalent when a diagonal unitary and a permutation turn one into the other (Haagerup; standard literature, cited). The dephasing class is the relevant object for the MUB problem, because a transition matrix and its dephasing equivalent produce the same mutual unbiasedness conditions.

## The Dictionary with MUBs

Two orthonormal bases $\{|a_i\rangle\}$ and $\{|b_j\rangle\}$ of $\mathbb C^d$ are mutually unbiased when
$$
\lvert\langle a_i|b_j\rangle\rvert^2=\frac1d\quad\text{for all }i,j.
$$
The transition matrix $U_{ij}=\langle a_i|b_j\rangle$ is then unitary with all entries of modulus $1/\sqrt d$; $H=\sqrt d\,U$ is a complex Hadamard matrix. A family of $m$ pairwise mutually unbiased bases gives $m-1$ complex Hadamard matrices (each the transition matrix from one fixed basis to the others) whose pairwise products, after the corresponding permutations and phases, are again complex Hadamard. A complete set of $d+1$ bases is the case $m-1=d$. This is the standard dictionary (cited); the corpus's MUB article writes the basis side.

## The State of the Dimension-Six Question

The $d+1$ bound of the MUB article gives $m\le 7$ in dimension six. The existence of a complete set of seven bases in $\mathbb C^6$, and the exact maximum, are recorded there as open; the complex-Hadamard literature agrees: the classification of the order-six complex Hadamard matrices is known only in part, and the equivalence and dephasing classes are not enumerated in full (standard literature, cited). The article states the dimension-six question as the corpus states it, open, and claims no value for the maximum.

## Summary

A complex Hadamard matrix is a unimodular matrix with orthogonal rows; it is the transition matrix between two mutually unbiased bases. Equivalence is by permutations and phases; dephasing is the finer relation relevant to MUBs. In dimension six the classification is partial and the exact maximum number of MUBs is open, as the corpus's MUB article records.

## Summary of Notation

| symbol | meaning |
|---|---|
| $H$ | complex Hadamard matrix of order $d$ |
| $F_d$ | Fourier matrix |
| $\omega$ | $d$-th root of unity |
| $U$ | unitary transition matrix between two bases |

## Further Reading

- Teiko Heinosaari, Jussi Schultz and Zbigniew Zimborás, *Complex Hadamard Matrices and Their Applications*, for the matrix theory and the dephasing classes.
- Wojciech Tadej and Karol Życzkowski, *A Concise Guide to Complex Hadamard Matrices*, Open Systems and Information Dynamics (2006), for the classification and the Fourier family.
- Uffe Haagerup, *Orthogonal Maximal Abelian *-Subalgebras of the $n\times n$ Matrices and Orthogonal Decompositions*, for the dephasing equivalence.
