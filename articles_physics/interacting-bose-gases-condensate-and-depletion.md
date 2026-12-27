# __Interacting Bose Gases: Condensate and Depletion__

----> <a href="../articles_physics_simplified/interacting-bose-gases-condensate-and-depletion_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

*Superfluids and BECs: The Gross–Pitaevskii Equation as the Nonlinear Reverse Map* solves the nonlinear equation exactly; it does not derive the equation from a microscopic Hamiltonian. *Bogoliubov Transformations in Biquaternionic Form* writes the transformation as an algebraic object; it attaches no condensate and no occupation number to it. This article supplies the step between the two: the second-quantised Hamiltonian of a dilute repulsive Bose gas, the quadratic (Bogoliubov) approximation as an imported step, and the condensate fraction, the depletion and the momentum distribution that follow. The approximation is marked as imported at every point at which it enters.

## The Microscopic Hamiltonian

On the Fock space of *Fock Space and Creation/Annihilation Operators in Biquaternionic Form*, the second-quantised Hamiltonian of $N$ identical bosons with a pairwise potential $v$ is
$$
H=\int\!d^3x\ \psi^\dagger(x)\Bigl(-\frac{\nabla^2}{2m}\Bigr)\psi(x)+\frac{1}{2}\int\!d^3x\,d^3y\ \psi^\dagger(x)\psi^\dagger(y)\,v(x-y)\,\psi(y)\psi(x),
$$
with $[\psi(x),\psi^\dagger(y)]=\delta(x-y)$ and the field expanded in one-particle modes $\psi(x)=\sum_k a_k\,\varphi_k(x)/\sqrt{V}$. For the **dilute repulsive gas** the potential is a hard sphere of diameter $a$; at low energy it is replaced by the contact interaction $v\to g\,\delta(x-y)$ with
$$
g=\frac{4\pi a}{m}
$$
(the **scattering length** $a$ is the zero-energy scattering length of the true potential, $a$ for the hard sphere of diameter $a$ — standard literature, cited). The replacement is the first imported step.

## The Quadratic Approximation

The **Bogoliubov approximation** separates the $k=0$ mode, writes $a_0=\sqrt{N_0}$ and keeps the terms of the Hamiltonian to second order in the operators $a_k$, $k\ne0$:
$$
H\approx \frac{g}{2V}N_0^2+\sum_{k\ne0}\Bigl(\varepsilon_k+\frac{gN_0}{V}\Bigr)a_k^\dagger a_k+\frac{gN_0}{2V}\sum_{k\ne0}\bigl(a_k^\dagger a_{-k}^\dagger+a_k a_{-k}\bigr),\qquad \varepsilon_k=\frac{k^2}{2m}.
$$
The quadratic form is diagonalised by the Bogoliubov transformation of *Bogoliubov Transformations in Biquaternionic Form*: with
$$
b_k=u_k a_k+v_k a_{-k}^\dagger,\qquad
u_k^2-v_k^2=1,\quad
u_k^2=\frac12\Bigl(\frac{\varepsilon_k+\mu}{E_k}+1\Bigr),
$$
the Hamiltonian becomes $\sum_{k\ne0}E_k b_k^\dagger b_k$ plus a constant, with the **Bogoliubov dispersion**
$$
E_k=\sqrt{\varepsilon_k\bigl(\varepsilon_k+2\mu\bigr)},\qquad \mu=\frac{gN_0}{V}=gn ,
$$
which is linear in $k$ at small $k$ ($E_k\approx c\,k$, $c=\sqrt{gn/m}$) and quadratic at large $k$ ($E_k\approx \varepsilon_k$). The approximation drops the cubic and quartic terms in $a_k$, $k\ne0$; it is the imported step, and it is the standard step of the literature (cited).

## The Condensate Fraction

The **condensate fraction** is $n_0/n=N_0/N$, the fraction of particles in the $k=0$ mode. In the Bogoliubov ground state the total number is
$$
N=N_0+\sum_{k\ne0}\langle a_k^\dagger a_k\rangle=N_0+\sum_{k\ne0}v_k^2,
$$
with
$$
v_k^2=\frac12\Bigl(\frac{\varepsilon_k+\mu}{E_k}-1\Bigr)\sim\frac{\mu^2}{4\varepsilon_k^2}\quad(k\to\infty),
$$
so the sum over $k$ converges in three dimensions. The **depletion** at leading order is
$$
\frac{N-N_0}{N}=\frac{1}{V}\int\frac{d^3k}{(2\pi)^3}v_k^2=\frac{8}{3\sqrt\pi}\sqrt{n a^3}
$$
(standard literature, Bogoliubov; cited), so the condensate fraction is $1-O(\sqrt{na^3})$: the depletion is small when the gas is dilute. The exact value of the condensate fraction at finite $na^3$ is a question; the Bogoliubov formula is the leading-order prediction and not an exact statement.

## The Momentum Distribution

The same ground state gives the one-body momentum distribution
$$
n(k)=\langle a_k^\dagger a_k\rangle=v_k^2=\frac12\Bigl(\frac{\varepsilon_k+\mu}{E_k}-1\Bigr),
$$
with the $k^{-4}$ tail at large $k$ (standard literature, cited). The tail is the signature of the contact interaction: the $k^{-4}$ decay is the standard short-distance behaviour produced by the pseudopotential, and the contact $a^2$ sets its coefficient (the Tan relation — standard literature, cited). The article states the distribution at the Bogoliubov level; the exact momentum distribution of the interacting gas is a question.

## The Hard-Sphere Model and What the Algebra Supplies

The hard-sphere gas is the model in which the contact coupling is fixed by the diameter; the scattering length of a hard sphere of diameter $a$ is $a$, and the dilute parameter is $\sqrt{na^3}$. The perturbation series in $\sqrt{na^3}$ has a non-analytic term $\frac{128}{15\sqrt\pi}(na^3)^{3/2}$ in the energy (Lee–Huang–Yang; standard literature, cited); the series at higher orders is known only in part (question).

What the biquaternion algebra supplies is the transformation: the Bogoliubov transformation is an element of the algebra in the corpus's reading, and the mode mixing $a_k\mapsto u_k a_k+v_k a_{-k}^\dagger$ is its action. What the algebra imports is the Hamiltonian, the quadratic approximation, the contact coupling and the scattering length. The translation between the two is the content of *Bogoliubov Transformations in Biquaternionic Form*; the article records the boundary between them.

## Summary

The microscopic Hamiltonian of a dilute repulsive Bose gas, in contact form with $g=4\pi a/m$, is approximated quadratically around the condensate; the Bogoliubov transformation diagonalises the quadratic part with dispersion $E_k=\sqrt{\varepsilon_k(\varepsilon_k+2\mu)}$. The depletion is $\frac{8}{3\sqrt\pi}\sqrt{na^3}$ at leading order and the momentum distribution is $v_k^2$ with its $k^{-4}$ tail. The condensate fraction at finite density and the exact momentum distribution are questions.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\psi,\psi^\dagger$ | bosonic field operators |
| $a_k$ | annihilation operator of mode $k$ |
| $n$, $n_0$ | total and condensate density |
| $a$ | scattering length (hard-sphere diameter) |
| $g=4\pi a/m$ | contact coupling |
| $\mu=gn$ | chemical potential of the condensate |
| $E_k$ | Bogoliubov dispersion |

## Further Reading

- Nikolay Bogoliubov, *On the Theory of Superfluidity*, for the transformation and the depletion.
- Elliott H. Lieb, Robert Seiringer, Jan Philip Solovej and Jakob Yngvason, *The Mathematics of the Bose Gas and Its Condensation* (Birkhäuser, 2005), for the rigorous dilute-gas results.
- Tsung-Dao Lee, Chen-Ning Yang and Kerson Huang, *Eigenvalues and Eigenfunctions of a Bose System of Hard Spheres and Its Low-Temperature Properties*, for the hard-sphere expansion.
- Shina Tan, *Energetics of a Strongly Correlated Fermi System*, for the contact relations.
