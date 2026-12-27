# __Many-Electron Atoms and Molecules in Biquaternionic Form__

----> <a href="../articles_physics_simplified/many-electron-atoms-and-molecules-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

*The Hydrogen Atom in Biquaternionic Form: The Non-Relativistic Case* supplies one electron and its spectrum, and its *What the Framework Does Not Supply* records the many-electron problem as outside its range. *Atoms Before Qubits: The Single-Occupancy Constraint of the Multi-Qubit Register* supplies the antisymmetric register, and the exterior powers of *Exterior Powers* and the registers of *Registers: Tensor Products, Partial Trace and Entanglement* (the biquaternion register article) the antisymmetric sector. This article writes the $N$-electron Coulomb system: the Hamiltonian, the Thomas–Fermi functional as the large-$N$ limit, the ground-state energy and its differences, the size of an atom, the binding of excess charge and the density as the primary variable. No hardness statement and no certified eigenvalue accuracy is claimed; the Thomas–Fermi and ionisation vocabulary is the standard literature's.

## The Antisymmetric $N$-Electron Sector

For $N$ electrons the state space is the antisymmetric sector
$$
\mathcal H_N=\bigwedge^{N}\mathcal H_1,\qquad \mathcal H_1=L^2(\mathbb R^3;\mathbb C^2),
$$
the exterior power of the one-electron space (spin included). The corpus's register of *Registers: Tensor Products, Partial Trace and Entanglement* and its biquaternion form (*Biquaternion Registers: Tensor Products, Partial Trace and Entanglement*) is the finite-dimensional model of the same construction; *Atoms Before Qubits: The Single-Occupancy Constraint of the Multi-Qubit Register* is the occupancy constraint on the register. The antisymmetric sector is the sector of *Exterior Powers*; a state is a Slater determinant of one-electron orbitals, and the general state is a sum of such determinants.

## The Coulomb Hamiltonian

The non-relativistic $N$-electron Hamiltonian for nuclei of charges $Z_\alpha$ at positions $R_\alpha$ is
$$
H_N=\sum_{i=1}^N\Bigl(-\frac{1}{2}\nabla_i^2-\sum_\alpha\frac{Z_\alpha}{|x_i-R_\alpha|}\Bigr)+\sum_{1\le i<j\le N}\frac{1}{|x_i-x_j|},
$$
in atomic units, acting on $\mathcal H_N$. The one-electron part is the Coulomb Hamiltonian of *The Hydrogen Atom in Biquaternionic Form: The Non-Relativistic Case* (with charge $Z_\alpha$); the two-electron term $|x_i-x_j|^{-1}$ is the coupling that makes the problem many-body. The path-integral reading of the Coulomb problem is *The Coulomb Path Integral and the Duru–Kleinert Transformation in Biquaternionic Form*; the direct variational method is *Nonsmooth and Variational Analysis*.

## The Ground-State Energy and Its Differences

The ground-state energy is
$$
E(N,Z)=\inf\bigl\{\langle\Psi,H_N\Psi\rangle:\ \Psi\in\mathcal H_N,\ \|\Psi\|=1\bigr\}.
$$
The **ionisation energy** is $I(N)=E(N-1,Z)-E(N,Z)$: the energy to remove one electron. The **electron affinity** is $E(N,Z)-E(N+1,Z)$ when it is positive. The minimisation is the variational principle of *Nonsmooth and Variational Analysis*; the existence of a ground state of $H_N$ for a neutral or positively charged atom is a standard theorem (the HVZ-type theorem; standard literature, cited). The exact values of $E(N,Z)$ for $N\ge2$ are not known in closed form: the helium atom has no closed-form ground-state energy (standard literature, cited); the article records the standard statement and no numerical claim.

## The Thomas–Fermi Functional as the Large-$N$ Limit

The **Thomas–Fermi functional** of an electron density $\rho\ge0$ is
$$
\mathcal E_{\mathrm{TF}}(\rho)=\frac{3}{10}(3\pi^2)^{2/3}\int\rho^{5/3}+\int V\,\rho+\frac12\iint\frac{\rho(x)\rho(y)}{|x-y|},
$$
with $V$ the nuclear potential; the **Thomas–Fermi energy** is its infimum over $\int\rho=N$ (standard literature, cited). The functional is the large-$N$ (large-$Z$) limit of the quantum energy: the kinetic term is the local-density approximation, and the limit
$$
\lim_{Z\to\infty}\frac{E(N,Z)}{Z^{7/3}}=\mathcal E_{\mathrm{TF}}^{\mathrm{scaled}}
$$
for $N/Z$ fixed is the standard **Thomas–Fermi limit** (Lieb–Simon; standard literature, cited). The functional is imported; the corpus's screening articles and *Thirteen Refusals, Thirteen Counts* name the limit and its refusal, not the functional. The leading term of the energy in the large-$N$ limit is the Thomas–Fermi value; the next term (the Scott correction) is the standard literature's (cited).

## The Size of an Atom

The **size** of an atom is the radius containing all but a fixed fraction of the charge. In the Thomas–Fermi scaling the neutral atom has radius $R\sim N^{1/3}$ (the density is supported on a ball of that radius, fixed by the Thomas–Fermi equation) — standard literature, cited for the leading scaling. The precise law for the radius of a neutral atom (the exact power and constant, and the radius of the outermost electron) is a question; the standard results give bounds of the same order (cited). The article states the scaling and the question.

## Binding of Excess Charge

The question is how much charge an atom binds: whether $N$ electrons bind to a nucleus of charge $Z$ for $N>Z$, and how many extra. Lieb's theorem (standard literature, cited) bounds the excess charge uniformly: a nucleus of charge $Z$ binds at most $N<Z+C$ electrons for a constant $C$ independent of $Z$, and the sharp statement $N\le Z+1$ is the **ionisation conjecture**, open in quantum mechanics (proved in Hartree–Fock theory and in reduced models; standard literature, cited). The quantitative threshold for a short-range or screened excess charge and the exact binding energy of the anions are further questions; the article states the bound and the conjecture.

## The Density as Primary Variable

The **Hohenberg–Kohn** statement is that the ground-state density determines the external potential and hence the ground state (standard literature, cited). The **Kohn–Sham** construction writes the interacting energy as the kinetic energy of an auxiliary non-interacting system of the same density plus an exchange-correlation term; the existence of the potential that reproduces a given density is the **representability** problem, and the exchange-correlation functional is not known in closed form (standard literature, cited). Whether every density from an interacting ground state is a non-interacting ground-state density ($v$-representability) is a question in the exact sense; the article states the question and the standard vocabulary.

## What the Framework Supplies and What It Imports

The corpus supplies: the one-electron Coulomb spectrum, the antisymmetric register, the variational and nonsmooth-analysis tools, and the biquaternion reading of the registers. It imports: the Coulomb interaction, the variational ground-state energy, the Thomas–Fermi functional, the large-$N$ limit, the Hohenberg–Kohn and Kohn–Sham statements and the ionisation vocabulary. The article records the boundary; it claims no hardness statement, no certified eigenvalue accuracy, and no result beyond the standard literature.

## Summary

The $N$-electron Coulomb Hamiltonian acts on the antisymmetric sector $\bigwedge^N L^2(\mathbb R^3;\mathbb C^2)$; its ground-state energy exists and its differences are the ionisation energies, with no closed form for $N\ge2$. The Thomas–Fermi functional is the large-$N$ limit of the energy; the size of a neutral atom scales as $N^{1/3}$ and its precise law is a question; Lieb's theorem bounds the excess charge uniformly and the sharp $N\le Z+1$ is the ionisation conjecture (open); the threshold is a question; the density as primary variable is the Hohenberg–Kohn and Kohn–Sham vocabulary, with representability a question.

## Summary of Notation

| symbol | meaning |
|---|---|
| $N$, $Z$ | number of electrons, nuclear charge |
| $H_N$ | $N$-electron Coulomb Hamiltonian |
| $E(N,Z)$ | ground-state energy |
| $I(N)$ | ionisation energy |
| $\rho$ | electron density |
| $\mathcal E_{\mathrm{TF}}$ | Thomas–Fermi functional |

## Further Reading

- Elliott H. Lieb and Barry Simon, *The Thomas–Fermi Theory of Atoms, Molecules and Solids*, Advances in Mathematics (1977), for the Thomas–Fermi limit and the energy asymptotics.
- Elliott H. Lieb, *Bound on the Maximum Negative Ionization of Atoms and Molecules*, for the excess-charge theorem.
- Pierre Hohenberg and Walter Kohn, *Inhomogeneous Electron Gas*, and Walter Kohn and Lu Jeu Sham, *Self-Consistent Equations Including Exchange and Correlation Effects*, for the density functional vocabulary.
- Elliott H. Lieb, *Thomas–Fermi and Related Theories of Atoms and Molecules*, Reviews of Modern Physics (1981), for the review.
