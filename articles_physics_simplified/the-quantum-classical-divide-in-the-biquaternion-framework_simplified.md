# __The Quantum–Classical Divide in the Biquaternion Framework (simplified)__

----> <a href="../articles_physics/the-quantum-classical-divide-in-the-biquaternion-framework.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The operational criterion of Korolkova, Sánchez-Soto and Leuchs — count the projective measurements available on the two partitions — is exactly the biquaternion framework's dichotomy between idempotents and $*$-unitary elements, quantum being $\tilde\Pi_{\mathrm{id},A}\otimes\tilde\Pi_{\mathrm{id},B}$ and classical $\tilde Q_A\otimes\tilde\Pi_{\mathrm{id},B}$, and the framework adds a structural reason for the count (a fundamental state versus a derived coherence matrix) without yet predicting anything the criterion does not.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ with Hermitian sector $\mathbb B_\Psi$ and anti-Hermitian sector $\mathbb B_\Phi$; $\tilde\varpi_\Psi$ a bipartite non-separable state on $\mathcal H_A\otimes\mathcal H_B$; $\tilde Q$ a $*$-unitary element with $\tilde Q\tilde Q^{*}=e_t$; $\tilde\Pi_{\mathrm{id}}$ an idempotent with $\tilde\Pi_{\mathrm{id}}^{2}=\tilde\Pi_{\mathrm{id}}$; $p(i,j)$ joint outcome probability; $p(j\mid k)$ conditional probability given filter setting $k$; $W_{ij}=\langle E_i^{*}E_j\rangle$ the coherence matrix of a classical field with components $E_i$; $\vec a,\vec b$ unit measurement directions; $L\nu_\Phi$ the count of wavelengths across the apparatus.

The boost factor is the rotor of the rapidity, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$.

## The Load-Bearing Ideas

### 1. The criterion, and what it is not

For a bipartite non-separable state, ask what operations the two partitions support: quantum entanglement is the case where both support projective measurements, whose outcomes are statistically correlated and require an ensemble; classical non-separability is the case where only one supports a projective measurement while the other supports a $*$-unitary filtering, sorting or basis-choice operation, the correlation between filter setting and single outcome being deterministic. The criterion commits to nothing about what the objects are, whether the partitions are spatially separated, or whether the state is "really" non-separable; only the operations are classified. Five things are explicitly not the criterion: non-locality (neither necessary nor sufficient); the number of particles (one photon at a beam splitter is quantum, one mass on two springs is quantum); mathematical non-separability (a vector light beam with mode-and-polarization structure is classical); wave phenomena (the wave equation, superposition, interference and diffraction are shared, and classical non-separability has simulated Bell violations); and enhanced metrology (a classically non-separable beam has demonstrated enhancement). A wavelength cannot mark the boundary either, and it fails in both directions: classicality is the count of wavelengths across the apparatus, $L\nu_\Phi$, which belongs to the preparation — two equal masses, one at rest and one moving, differ in it by an infinity — so no property of the mass can fix it.

### 2. The algebra's two kinds of acting element

$*$-unitary elements satisfy $\tilde Q\tilde Q^{*}=e_t$ and act by rotor conjugation, $\tilde\varpi_\Psi\mapsto\tilde U\tilde\varpi_\Psi\tilde U^{*}$, a reversible action that is the algebraic form of a basis change, mode rotation, filter or sorter. Idempotents satisfy $\tilde\Pi_{\mathrm{id}}^{2}=\tilde\Pi_{\mathrm{id}}$ and act by the two-sided operator $\tilde\varpi_\Psi\mapsto\tilde\Pi_{\mathrm{id}}\tilde\varpi_\Psi\tilde\Pi_{\mathrm{id}}$, an irreversible action that is the algebraic form of a projective measurement. The reversible/irreversible distinction is read off from the algebra rather than postulated, and it is the criterion in native vocabulary: quantum is two idempotents, $p(i,j)=\operatorname{Tr}((\tilde\Pi_{\mathrm{id},A}^{(i)}\otimes\tilde\Pi_{\mathrm{id},B}^{(j)})\circ\tilde\varpi_\Psi)$, the normalised Hermitian form with a product of two idempotents; classical is one idempotent and one $*$-unitary, $p(j\mid k)=\operatorname{Tr}((e_t\otimes\tilde\Pi_{\mathrm{id},B}^{(j)})\circ(\tilde Q_A^{(k)}\otimes e_t)\circ\tilde\varpi_\Psi\circ(\tilde Q_A^{(k)*}\otimes e_t))$, a single pairing preceded by conjugation. For the classical states of interest, where the excitation is attached to neither partition, the trace over $A$ collapses to $p(j\mid k)=\operatorname{Tr}_{\mathbb B}(\tilde\Pi_{\mathrm{id},B}^{(j)}\tilde\varpi_{\Psi,B})$ with $\tilde\varpi_{\Psi,B}=\operatorname{Tr}_A\tilde\varpi_\Psi$: the conditional probability is independent of the filter setting $k$, and equals $1$ only when the reduced state is pure, which makes the state separable.

### 3. The four subsets

Subset I, two objects (two electrons in a singlet, two photons in orthogonal polarizations), has two idempotents, one per particle, and is quantum; the singlet is $\tilde\Pi_{\mathrm{id,singlet}}=\frac14(e_t\otimes e_t+\vec e_x\otimes\vec e_x+\vec e_y\otimes\vec e_y+\vec e_z\otimes\vec e_z)$, measured with $\tilde\Pi_{\mathrm{id},A}(\vec a)\otimes\tilde\Pi_{\mathrm{id},B}(\vec b)$. Subset IIa, one excitation split by a beam splitter (one photon, two output modes individually measurable by homodyne detection), has two idempotents, one per output mode, and is quantum. Subset IIb, one excitation in two degrees of freedom (a 2D oscillator, or a trapped ion's internal and motional states), has two idempotents, one per degree of freedom, and is quantum — the case of local entanglement, where non-locality is not required. Subset III, non-separable mode functions without attached excitations (a vector light beam), has only one idempotent: polarization carries the excitation and supports $\tilde\Pi_{\mathrm{id},B}^{(H)}$ or $\tilde\Pi_{\mathrm{id},B}^{(V)}$, while the spatial mode carries none and supports only a $*$-unitary filter, making it classical. The paper's key move is to treat the excitation as decisive: a mode function is a frame for an excitation, not an excitation, so two excitations, one excitation across two measurable output modes, or one excitation in two internal degrees of freedom give two idempotents.

### 4. Fundamental versus derived: why the count works

In the quantum case the non-separable joint state $\tilde\varpi_\Psi$ is a fundamental element of $\mathbb B_\Psi^{(A)}\otimes\mathbb B_\Psi^{(B)}$: it is the state, measurements act on it, and there is no deeper description of the joint system. In the classical case the non-separable object — say the coherence matrix $W_{ij}=\langle E_i^{*}E_j\rangle$ of a vector light beam — is a derived element of $\mathbb B_\Psi^{\otimes2}$, a second-order correlation of a classical field configuration that lives elsewhere in the algebra (a complex 3-vector decomposing into a real part in $\mathbb B_\Phi$ and an imaginary part in $\mathbb B_\Psi$). That is why only one idempotent is available: the classical field configuration is not itself a state of $\mathbb B_\Psi$ in the same sense, so its excitation is attached to no partition; the partitions are mode decompositions of a derived object. So the operational criterion says count the idempotents, and the structural refinement says the count reflects whether the non-separable element is a fundamental state or a derived coherence matrix — two faces of the same distinction, the second not required by the paper and the framework's way of explaining why the first holds.

### 5. What is added, and what is open

The framework adds a natural algebraic home for the criterion, a structural reason for it, and a candidate reading of "excitation" versus "mode function" as elements of $\mathbb B_\Psi$ versus elements of the general algebra $\mathbb B$. What remains open: the admissible class of classical fields is unspecified (linear electrodynamics? monochromatic paraxial beams? Maxwell solutions with given boundary conditions?); no dynamics couples the material to the informational sector beyond the standard Lorentz coupling by rotor conjugation; there is no empirical contact — nothing is predicted that the operational criterion does not already predict, so the framework is a refinement, not a replacement; and the question whether the number of available idempotents could itself be dynamical is sharper in the framework but unanswered. Not claimed: the framework does not settle the two-decade dispute on its own, and it does not turn classical non-separability into entanglement or the reverse.

## Five-Sentence Summary

1. The operational criterion classifies non-separability by counting projective measurements: two is quantum, one plus a $*$-unitary filter is classical.
2. That count is the algebra's idempotent-versus-$*$-unitary dichotomy, quantum being $\tilde\Pi_{\mathrm{id},A}\otimes\tilde\Pi_{\mathrm{id},B}$ and classical $\tilde Q_A\otimes\tilde\Pi_{\mathrm{id},B}$.
3. In the classical case the conditional probability collapses to $\operatorname{Tr}_{\mathbb B}(\tilde\Pi_{\mathrm{id},B}\tilde\varpi_{\Psi,B})$ and is independent of the filter setting.
4. The four subsets — two objects, one excitation split, one excitation in two degrees of freedom, mode functions alone — are classified by whether each partition carries an excitation and hence an idempotent.
5. The framework explains the count as fundamental state versus derived coherence matrix, but adds no prediction and leaves the field class, the cross-sector dynamics and empirical contact open.

## One-Sentence Version

The biquaternion framework gives the quantum–classical divide an exact algebraic form — two idempotents versus one idempotent and one $*$-unitary — and a structural explanation in terms of fundamental versus derived elements, but so far no new prediction.

## What This Simplification Omits

- The introduction's account of the two-decade dispute; the paper's five consequences in full detail; the analysis of the 2004 debate; the open-questions list expanded; the notation table and further reading.

Kept: the claim; the symbol list; the criterion and its five non-criteria; the two acting elements and the two probability formulas; the four subsets; the fundamental/derived refinement; and the added/open ledger.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis the classical limit is read along, and the projection read is the commutator's order.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},\pm}=\tfrac12(i\vec u_{\mathrm r1}\mp\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},\pm}^{2}=0$ and $\vec\Pi_{\mathrm{nil},\pm}\vec\Pi_{\mathrm{nil},\mp}=\tilde\Pi_{\mathrm{id},\pm}$, and $\{\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}\}=\tilde\Pi_{\mathrm{id},+}+\tilde\Pi_{\mathrm{id},-}=e_t$ is the sum of the two products; they cut the ideals $S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},+}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
