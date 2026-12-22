# __The Hamiltonian and the Constraints of Electrodynamics: Gauss's Law as a First-Class Constraint (simplified)__

----> <a href="../articles_physics/the-hamiltonian-and-the-constraints-of-electrodynamics-gauss-law-as-a-first-class-constraint.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** $A_0$ has no canonical momentum, so $\mathsf{P}_0\approx0$ is primary; Gauss's law $G\equiv\partial_i\mathsf{P}_i-j_0\approx0$ is secondary, forced by preserving $\mathsf{P}_0$; both are first class, so each removes two phase-space directions and $\mathrm{DOF}=\tfrac12(2\cdot4-2\cdot2)=2$ — the two transverse polarisations.

## The Load-Bearing Ideas

### 1. The momenta and the Legendre transform

With $\mathcal L=-\tfrac14F^{2}+\bar\psi(i\mathbf{g}_{\imath} D_{\imath}-m)\psi$ and the unit metric,
$$
\mathsf{P}_{\imath}=\frac{\partial\mathcal L}{\partial(\partial_0A_{\imath})}=-F_{0\imath},
$$
so $\mathsf{P}_i=E_i$. For the temporal component $\mathsf{P}_0=0$, because $\partial_0A_0$ appears nowhere: $F_{00}=0$ and $F_{0i}$ contains only spatial derivatives of $A_0$. The vanishing is not a gauge choice; it says the density does not depend on the velocity of $A_0$, so $A_0$ is not a dynamical variable at all. The physical reading is that $A_0$ is a Lagrange multiplier whose equation is Gauss's law, and Gauss's law says the electric field's divergence is fixed by the charge distribution at the same instant, so the field has two radiative degrees of freedom and one constrained one, the Coulomb field, which is not a wave. The Legendre transform gives
$$
\mathcal H=\mathsf{P}_{\imath}\partial_0A_{\imath}-\mathcal L=\tfrac12(\mathsf{P}_i\mathsf{P}_i+B_iB_i)-A_0(\partial_i\mathsf{P}_i-j_0),
$$
and $A_0$ multiplies $G$ and appears nowhere else, so varying with respect to it returns $G=0$. For the Dirac field $\mathsf{P}_\psi=i\psi^{\dagger}$ is not independent of the field: that is a primary second-class constraint, solved by the Dirac bracket, which is the anticommutator. The second-class structure is why the fermion's anticommutator is not the naive Poisson bracket of a second-order theory, and why the count of its components has to be done separately from the vector's.

### 2. The constraint chain

Primary: $\mathsf{P}_0\approx0$, where $\approx$ means "vanishes on the constraint surface"; the distinction from $=$ is the whole of the Dirac–Bergmann algorithm, and it is why the secondary constraint is derived rather than postulated. Secondary: preserving it in time gives
$$
\dot{\mathsf{P}}_0=\{\mathsf{P}_0,H\}=\partial_i\mathsf{P}_i-j_0=G\approx0,
$$
so Gauss's law is forced, not inserted by hand; this is the precise sense in which the equation of motion of $A_0$ is Gauss's law, since $A_0$'s equation is the statement that the primary constraint is preserved. Tertiary: checking $\dot G$,
$$
\dot G=\partial_i\dot{\mathsf{P}}_i-\dot j_0=\partial_i(\partial_jF_{ji}+j_i)-\dot j_0=-\partial_ij_i-\partial_0j_0=0,
$$
using the spatial field equation and then current conservation. The chain therefore terminates, and it is current conservation that closes it — the same identity the Noether article derived. The termination is not automatic: a theory with a non-conserved current would produce a third constraint or an inconsistency, so the closure is a statement about this content and not a general property of constrained systems.

### 3. First class and the count

The brackets of $C_1=\mathsf{P}_0$, $C_2=G$ vanish on the surface, $\{\mathsf{P}_0,\mathsf{P}_0\}=\{\mathsf{P}_0,G\}=\{G,G\}=0$, because $G$ contains no $A_0$ and depends on $A_i$ only through $\mathsf{P}_i$, which commutes with itself. First-class constraints generate gauge transformations, which is why the theory has a gauge freedom rather than variables removed physically. Four components of $A_{\imath}$, each with a momentum, give eight phase-space dimensions; each first-class constraint removes two, one for the constraint and one for the gauge direction it generates, so
$$
\mathrm{DOF}=\tfrac12(2\cdot4-2\cdot2)=\tfrac12(8-4)=2.
$$
The same number is the promotion's mode count, and the agreement is the check that the two constructions describe one theory. The count is not "four minus two": the subtraction is of constraint pairs, and a second-class constraint removes one, where the naive subtraction fails. A Dirac field has four complex components, eight real, halved by the first-order structure to four — two spin states for the particle and two for the antiparticle — and the second-class constraint does the halving.

### 4. What the constraints generate

With $C[\alpha,\beta]=\int\mathrm d^{3}r\,(\alpha\mathsf{P}_0+\beta G)$,
$$
\delta A_0=\{A_0,C\}=\alpha,\qquad \delta A_i=\{A_i,C\}=\partial_i\beta,\qquad \delta\mathsf{P}_i=0.
$$
So $\mathsf{P}_0$ shifts $A_0$ and $G$ shifts $\vec A$ by a gradient. On shell the two are one transformation, with $\Lambda=\beta$ and $\dot\Lambda=\alpha$; off shell they are two functions, the Hamiltonian's way of saying the gauge symmetry has one arbitrary function and one arbitrary time derivative. $G$ generates the time-independent gauge transformations, and its vanishing is the statement that the state is invariant under them — a condition on the state rather than a failure to be projected out. In the quantum theory this is the Dirac condition
$$
(\partial_i\mathsf{P}_i-j_0)\lvert\text{phys}\rangle=0:
$$
a physical state is one on which Gauss's law holds, not one on which it fails and is then projected.

### 5. The Coulomb gauge and the instantaneous potential

The gauge $\partial_iA_i=0$ solves $G$ for $A_0$: taking the divergence of $\vec E=-\nabla A_0-\partial_0\vec A$ and using Gauss's law,
$$
\nabla^{2}A_0=-j_0\quad\Longrightarrow\quad A_0(\vec r)=\int\mathrm d^{3}r'\,\frac{j_0(\vec r')}{4\pi\lvert\vec r-\vec r'\rvert},
$$
the instantaneous Coulomb potential. It is not a propagating degree of freedom but the solution of a constraint, a functional of the constrained $j_0$, so its instantaneity violates no causality: $A_0$ carries no independent information, and its value at a point is fixed by the charge everywhere at that instant. A residual time-independent gauge survives and $G$ removes it; $\vec A$ has two transverse components and $A_0$ is determined. Substituting $A_0$ back gives
$$
H=\int\mathrm d^{3}r\,\tfrac12(\vec{\mathsf{P}}^{2}+\vec B^{2})+\frac12\int\mathrm d^{3}r\,\mathrm d^{3}r'\,\frac{j_0(\vec r)j_0(\vec r')}{4\pi\lvert\vec r-\vec r'\rvert},
$$
the transverse radiation Hamiltonian plus the instantaneous Coulomb energy, and on the constraint surface $\mathcal H=T_{00}$ once $\mathsf{P}_i=E_i$. The identification is not a coincidence: the Legendre transform of a density with no explicit time dependence produces the conserved energy, and the Noether procedure produces the same object from time-translation invariance, so the equality is the statement that the Hamiltonian generates time translations. It also buys the positivity, since $\tfrac12(\vec E^{2}+\vec B^{2})\ge0$ termwise, and that is why the density carries $-\tfrac14F^{2}$ and not $+\tfrac14F^{2}$: the wrong sign gives a Hamiltonian unbounded below. That second term is the constraint's price: eliminating a constraint puts its solution back as an interaction, and a bookkeeping that dropped it would get the hydrogen spectrum wrong by the Coulomb splitting.

## What the Article Does Not Claim

- It does not quantise the constrained system; it states the physical-state condition quantisation must satisfy.
- It does not solve the constraints; it counts them.
- It does not treat the fermion's second-class structure beyond the one line it needs.
- It does not fix the gauge: a first-class constraint leaves a gauge freedom, and the fixing is a further choice.

## Five-Sentence Summary

1. $A_0$ has no canonical momentum, so $\mathsf{P}_0\approx0$ is a primary constraint, and $A_0$ is a Lagrange multiplier whose equation is Gauss's law.
2. Requiring $\mathsf{P}_0$ to be preserved gives the secondary constraint $G=\partial_i\mathsf{P}_i-j_0\approx0$, and current conservation terminates the chain with no tertiary.
3. Both constraints are first class, so the count is $\mathrm{DOF}=\tfrac12(2\cdot4-2\cdot2)=2$, the two transverse polarisations.
4. The constraints generate the gauge transformations, and Gauss's law becomes the Dirac condition $(\partial_i\mathsf{P}_i-j_0)\lvert\text{phys}\rangle=0$.
5. In the Coulomb gauge $A_0$ is the instantaneous potential, and eliminating the constraint returns its energy as the Coulomb interaction in the Hamiltonian.

## One-Sentence Version

$A_0$'s missing momentum is a primary first-class constraint and Gauss's law is its secondary partner, so four components minus two constraint pairs leave two transverse modes, with Gauss's law becoming a condition on physical states and its Coulomb solution an instantaneous interaction.

## What This Simplification Omits

- The fuller conventions, the fermionic sector's algebra, the termination's non-automatic character, the Coulomb-gauge Hamiltonian's derivation, the fourteen checks, the summary of notation, the summary, and the further reading.

Kept: the momenta with $\mathsf{P}_i=E_i$ and $\mathsf{P}_0=0$; the Legendre transform with $A_0$ as multiplier; the primary-secondary-tertiary chain closed by current conservation; the first-class brackets and the $\mathrm{DOF}$ count with its warning against "four minus two"; the generators, the Dirac condition and the Coulomb gauge with its instantaneous energy.
