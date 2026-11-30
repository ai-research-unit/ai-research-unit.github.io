# __The Classical Coulomb Problem and Its Hidden SO(4) Symmetry in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-classical-coulomb-problem-and-its-hidden-so4-symmetry-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The classical Coulomb problem is the motion of a charged particle in the inverse-square electrostatic field of a fixed charge. Its force law,

$$
\vec F = \frac{ϙ_1ϙ_2}{4\pi\epsilon_0}\frac{\vec u_r}{r^2},
$$

is the same inverse-square form as the Kepler force, with the coupling $\kappa = -ϙ_1ϙ_2/(4\pi\epsilon_0)$ replacing $GMm$; for opposite charges the coupling is attractive and the problem is the Kepler problem with a different constant. The orbits are the conic sections derived in the preceding article of this subcategory, and the present article does not repeat them. Its subject is the symmetry that the $1/r$ potential conceals.

The inverse-square force conserves not only the angular momentum $\vec L = \vec r\times\vec p$ but also the **Runge–Lenz vector** $\vec A = \vec p\times\vec L - m\kappa\vec u_r$. Together these six quantities close under the Poisson bracket into a Lie algebra, and for bound orbits the algebra is $\mathrm{SO}(4)$, the six-dimensional rotation algebra of four-dimensional space. The symmetry is **hidden** in the sense that it is not a symmetry of space; it is a symmetry of the phase space that mixes the conserved orbital vectors. It is the classical origin of the $n^2$ degeneracy of the non-relativistic hydrogen spectrum, and the quantization of the same algebra is how Pauli obtained the Balmer formula before the Schrödinger equation existed.

The article develops the symmetry in the framework's notation and states plainly what the framework does and does not supply. The generators $\vec L$ and $\vec A$ are real vectors, $\vec L$ is the vector part of the quaternion product $\vec r\vec p$, the clock is $t'=r'_t/c$ with the material coordinate carrying the length $r'_t$, and every rate is written against $t'$ so that $\vec p=m\,d\vec r/dt'$, and the brackets are computed with the Poisson bracket of the companion article *Similitudes Between the Poisson Bracket and the Quantum Commutator*. What the framework does **not** supply is the compact algebra $\mathrm{SO}(4)$ itself: the biquaternion algebra is finite-dimensional, and its largest compact subalgebra is the material sector $\mathbb{B}_{\Phi} \cong \mathrm{U}(2)$, of real dimension four, so a compact six-dimensional algebra does not embed in it. The six-dimensional algebra it does carry is its scalar-free part, the Lorentz algebra $\mathrm{SL}(2,\mathbb{C}) \cong \mathrm{SO}(3,1)$ of rotations and boosts — the split real form of the very same complexification as $\mathrm{SO}(4)$, and the symmetry type of the unbound case below. The extra generators of the bound-state symmetry live in the phase space of the particle, not in $\mathbb{B}$, and the article is explicit about that boundary. The non-relativistic hydrogen article records the same boundary from the quantum side, as an open question about the algebraic origin of the degeneracy; the present article supplies the classical symmetry algebra, locates it correctly, and fixes how far the algebra's own structure reaches towards it.

## The Classical Coulomb Problem

### The Force and the Potential

Two point charges at separation $r$ interact with the Coulomb force. For a light charge $ϙ_1$ moving in the field of a fixed heavy charge $ϙ_2$ the force is central and inverse-square,

$$
V(r) = \frac{ϙ_1ϙ_2}{4\pi\epsilon_0}\frac{1}{r} , \qquad \vec F = \frac{ϙ_1ϙ_2}{4\pi\epsilon_0}\frac{\vec u_r}{r^2} .
$$

Writing $\kappa = -ϙ_1ϙ_2/(4\pi\epsilon_0)$ puts the force in the Kepler form $\vec F = -\kappa\vec u_r/r^2$: for opposite charges $ϙ_1ϙ_2 < 0$ so $\kappa > 0$ and the force is attractive, while for like charges $\kappa < 0$ and the force is repulsive. The potential $\tilde{Ξ} = V(r)e_t$ is a central scalar in $\mathbb{B}_{\Psi}$, the force is a real vector in $\mathbb{B}_{\Phi}$ commuting with the position, $[\vec r,\vec F] = 0$, and the whole central-scalar machinery of the preceding articles applies without change.

The two-body problem reduces to the one-body form by separating the centre of mass, exactly as in the gravitational case, with $m$ the reduced mass and $\vec r$ the relative coordinate. In the atomic case the heavy charge is a nucleus and the reduced mass is close to the electron mass.

### The Absence of Intrinsic Magnetism

The subcategory in which this article sits is that of effects **without intrinsic magnetism**, and the Coulomb problem is the archetype. The particle is structureless: it carries charge and mass and nothing else. It has no magnetic moment, because a magnetic moment requires either an internal current distribution or an intrinsic spin, and neither is present. Its motion in the electrostatic field produces a magnetic field by Ampère's law — a uniformly moving charge is a current — but that field is the field of the particle's orbital motion, not of an intrinsic magnetic moment, and it does not react back on the particle in the electrostatic problem. The spin-dependent couplings that would make an intrinsic moment visible, the spin-orbit coupling and the Zeeman and Stern–Gerlach interactions, are absent here and belong to the sibling subcategories on intrinsic magnetism and on higher multipoles.

This is worth stating because the conserved Runge–Lenz vector is sometimes mistaken for an internal vector. It is not. It is a function of the orbital variables $(\vec r,\vec p)$, it lives in the same real three-space as the position and momentum, and it would exist for a charged structureless particle with no magnetic moment whatever. It is a property of the orbit, not of the particle.

### The Bound and Unbound Orbits

The effective potential and the orbit classification are those of the Kepler problem, with $\kappa$ carrying the sign of the interaction:

$$
V_{\text{eff}}(r) = \frac{ϙ_1ϙ_2}{4\pi\epsilon_0}\frac{1}{r} + \frac{L^2}{2mr^2} = -\frac{\kappa}{r} + \frac{L^2}{2mr^2} .
$$

For the attractive case $\kappa > 0$: the energy is negative for bound orbits and the orbit is an ellipse with the focus at the fixed charge,

$$
r(\theta) = \frac{p}{1 + e\cos(\theta-\theta_0)}, \qquad p = \frac{L^2}{m\kappa}, \qquad e = \sqrt{1 + \frac{2EL^2}{m\kappa^2}} ,
$$

with semi-major axis $a = -\kappa/(2E)$; for $E \geq 0$ the orbit is a parabola or a hyperbola. For the repulsive case $\kappa < 0$ the effective potential is monotonically decreasing, every orbit is unbound, and the orbit is one branch of a hyperbola. The repulsive case is the Rutherford scattering configuration; its deflection is treated in the standard literature and is not needed for the symmetry algebra, which concerns the bound and unbound cases through the sign of the energy.

### The Repulsive Case and Rutherford Scattering

The repulsive orbit is worth one line because it is the experimental face of the classical Coulomb problem. With $\kappa < 0$, and writing the asymptotic speed as $v_\infty$ so that $E = \tfrac12 mv_\infty^2$ and $L = mv_\infty b$ with $b$ the impact parameter, the eccentricity is $e = \sqrt{1 + 2EL^2/(m\kappa^2)} > 1$ and the orbit is a hyperbola. The deflection angle $\Theta$ between the incoming and outgoing asymptotes satisfies

$$
\tan\frac{\Theta}{2} = \frac{|\kappa|}{mv_\infty^2 b} ,
$$

so that the deflection grows without bound as the impact parameter decreases, and it is toward the force centre for attraction and away from it for repulsion. The classical differential cross section that follows is the Rutherford formula,

$$
\frac{d\sigma}{d\Omega} = \left(\frac{|\kappa|}{2mv_\infty^2}\right)^2\frac{1}{\sin^4(\Theta/2)} = \left(\frac{|ϙ_1ϙ_2|}{16\pi\epsilon_0 E}\right)^2\frac{1}{\sin^4(\Theta/2)} ,
$$

whose agreement with experiment established the nuclear model of the atom. The formula uses only the classical orbit; no spin, no magnetic moment and no quantum state enters. The particle is the structureless charged point of the central-scalar limit, and the scattering is its purely electrostatic response.

## The Six Conserved Quantities

### Angular Momentum

The centrality of the force conserves the angular momentum,

$$
\vec L = \vec r\times\vec p = \tfrac12[\vec r,\vec p], \qquad \{L_{\mathrm{orb},i}, H\} = 0 ,
$$

with $H = p^2/(2m) - \kappa/r$ the Hamiltonian. The conservation was derived in the preceding article as $d\vec L/dt' = \tfrac12[\vec r,\vec F] = 0$, and it holds for every central force.

### The Runge–Lenz Vector

The extra conserved vector is

$$
\vec A = \vec p\times\vec L - m\kappa\,\vec u_r , \qquad \{A_i, H\} = 0 ,
$$

whose conservation, direction and magnitude were established in the preceding article:

$$
\vec A\cdot\vec L = 0, \qquad |\vec A| = m|\kappa| e, \qquad |\vec A|^2 = m^2\kappa^2 + 2mEL^2 .
$$

The conservation is special to the inverse-square law. Its physical meaning is that the apsidal line of the orbit is fixed: the vector points from the force centre to the perihelion, and its constancy is the statement that the ellipse does not precess. A force law that differs from $1/r^2$ by any radial power produces a precessing orbit, and the precession rate measures the deviation. The closure of the Kepler and Coulomb orbits is therefore the visible consequence of the hidden symmetry.

### Counting and Independence

The six quantities $\vec L$ and $\vec A$ are not independent functions on the four-dimensional bound phase space; the constraints are

$$
\vec L\cdot\vec A = 0, \qquad |\vec A|^2 = m^2\kappa^2 + 2mEL^2 ,
$$

and on a fixed energy shell $E$ the second is a relation among the squares. The number of independent conserved quantities for the three-dimensional bound problem is five (the three components of $\vec L$, the energy, and the angle that fixes the direction of $\vec A$ in the plane perpendicular to $\vec L$), which is the maximal number for a three-dimensional system and makes the problem maximally superintegrable. The algebra below is the algebraic expression of that maximality.

## The Symmetry Algebra

### The Brackets

The Poisson brackets of the six generators close on themselves:

$$
\boxed{\;\{L_{\mathrm{orb},i}, L_{\mathrm{orb},j}\} = \epsilon_{\imath\jmath\ell}L_{\mathrm{orb},k}, \qquad \{L_{\mathrm{orb},i}, A_j\} = \epsilon_{\imath\jmath\ell}A_{\imath}, \qquad \{A_i, A_j\} = -2mE\,\epsilon_{\imath\jmath\ell}L_{\mathrm{orb},k}\;}.
$$

The first is the angular-momentum algebra; the second says that $\vec A$ transforms as a vector under rotations; the third is the new relation, and its coefficient depends on the energy. All three were verified by numerical differentiation of the phase-space functions at several representative bound phase-space points, with the maximum deviation from the stated right-hand sides of order $10^{-11}$.

The appearance of $E$ in the third bracket is the reason the algebra has different forms in the bound and unbound cases.

### The Bound Case: $\mathrm{SO}(4)$

For $E < 0$ define the rescaled vector

$$
\vec D = \frac{\vec A}{\sqrt{-2mE}} ,
$$

so that $\{D_i, D_j\} = \epsilon_{\imath\jmath\ell}L_{\mathrm{orb},k}$ and $\{L_{\mathrm{orb},i}, D_j\} = \epsilon_{\imath\jmath\ell}D_{\imath}$. The six generators $\vec L, \vec D$ then form two commuting copies of $\mathrm{SU}(2)$. Define

$$
\vec S_{\pm,\mathrm{tot}} = \frac{1}{2}\left(\vec L \pm \vec D\right) .
$$

Using the brackets,

$$
\boxed{\;\{\tilde S_{\Psi,\mathrm{tot},i}^{+}, \tilde S_{\Psi,\mathrm{tot},j}^{+}\} = \epsilon_{\imath\jmath\ell}\tilde S_{\Psi,\mathrm{tot},k}^{+}, \qquad \{\tilde S_{\Psi,\mathrm{tot},i}^{-}, \tilde S_{\Psi,\mathrm{tot},j}^{-}\} = \epsilon_{\imath\jmath\ell}\tilde S_{\Psi,\mathrm{tot},k}^{-}, \qquad \{\tilde S_{\Psi,\mathrm{tot},i}^{+}, \tilde S_{\Psi,\mathrm{tot},j}^{-}\} = 0\;},
$$

so that $\mathrm{SO}(4) \cong \mathrm{SU}(2)\oplus\mathrm{SU}(2)$ with generators $\vec S_{+,\mathrm{tot}}$ and $\vec S_{-,\mathrm{tot}}$. The numerical check confirms all three relations, and the two Casimirs are equal:

$$
\boxed{\;\left(\vec S_{+,\mathrm{tot}}\right)^2 = \left(\vec S_{-,\mathrm{tot}}\right)^2 = \frac{1}{4}\left(L^2 + D^2\right) = \frac{1}{4}\left(L^2 + \frac{|\vec A|^2}{-2mE}\right) = \frac{m\kappa^2}{8|E|}\;},
$$

where the last equality uses $|\vec A|^2 = m^2\kappa^2 + 2mEL^2$. For the representative bound point used in the check, both Casimirs evaluate to $0.27982080$ while $m\kappa^2/(8|E|)$ evaluates to the same value to eight decimal places. The equality of the two Casimirs is what makes the bound-state representations balanced, and it is the algebraic statement that fixes the degeneracy.

### The Unbound and Threshold Cases

For $E > 0$ the third bracket changes sign. Defining $\vec D = \vec A/\sqrt{2mE}$ gives

$$
\{D_i, D_j\} = -\epsilon_{\imath\jmath\ell}L_{\mathrm{orb},k}, \qquad \{L_{\mathrm{orb},i}, D_j\} = \epsilon_{\imath\jmath\ell}D_{\imath} ,
$$

which is the algebra $\mathrm{SO}(3,1)$ of the Lorentz group in three space dimensions. Its Casimirs are $\vec L\cdot\vec D$ and $L^2 - D^2$, and the representations are the infinite-dimensional ones of the non-compact group; this is the algebraic reflection of the fact that the unbound orbits are hyperbolas with a continuous family of scattering angles.

At the threshold $E = 0$ the coefficient in the third bracket vanishes, $\{A_i,A_j\} = 0$, and with $\vec D = \vec A$ the brackets become $\{D_i,D_j\}=0$ and $\{L_{\mathrm{orb},i},D_j\} = \epsilon_{\imath\jmath\ell}D_{\imath}$. This is the algebra of the Euclidean group $E(3)$: the $\vec L$ generate rotations and the $\vec A$ generate translations. The three cases are collected below.

| Energy | Rescaled vector | Algebra | Group |
|---|---|---|---|
| $E < 0$ | $\vec D = \vec A/\sqrt{-2mE}$ | $\{D,D\}=\epsilon L$, $\{L,D\}=\epsilon D$ | $\mathrm{SO}(4)\cong\mathrm{SU}(2)\oplus\mathrm{SU}(2)$ |
| $E = 0$ | $\vec D = \vec A$ | $\{D,D\}=0$, $\{L,D\}=\epsilon D$ | $\mathrm{E}(3)$ |
| $E > 0$ | $\vec D = \vec A/\sqrt{2mE}$ | $\{D,D\}=-\epsilon L$, $\{L,D\}=\epsilon D$ | $\mathrm{SO}(3,1)$ |

The bound case is the one that bears on the hydrogen spectrum, and it is the case developed below.

### Numerical Checks

The bracket algebra was verified by central-difference evaluation of the Poisson brackets of the six generators at several representative bound phase-space points; the figures quoted are for the point with $Gm=\kappa$, in units of $Gm$, and $E = -0.446714$, and the identities reproduce at every bound point tested. The brackets $\{L_{\mathrm{orb},i},L_{\mathrm{orb},j}\} = \epsilon_{\imath\jmath\ell}L_{\mathrm{orb},k}$, $\{L_{\mathrm{orb},i},A_j\} = \epsilon_{\imath\jmath\ell}A_{\imath}$ and $\{A_i,A_j\} = -2mE\,\epsilon_{\imath\jmath\ell}L_{\mathrm{orb},k}$ were all confirmed to a maximum deviation of order $10^{-11}$; the rescaled bracket $\{D_i,D_j\} = \epsilon_{\imath\jmath\ell}L_{\mathrm{orb},k}$ was confirmed to the same accuracy; and the two $\mathrm{SU}(2)$ relations $\{\tilde S_{\Psi,\mathrm{tot},i,\pm},\tilde S_{\Psi,\mathrm{tot},j,\pm}\} = \epsilon_{\imath\jmath\ell}\tilde S_{\Psi,\mathrm{tot},k,\pm}$ and $\{\tilde S_{\Psi,\mathrm{tot},i}^{+},\tilde S_{\Psi,\mathrm{tot},j}^{-}\} = 0$ were confirmed to order $10^{-11}$. The two Casimirs were found equal to eight decimal places, both equal to $0.27982080$, in agreement with $m\kappa^2/(8|E|)$; and the identities $\vec L\cdot\vec A = 0$ and $|\vec A|^2 = m^2\kappa^2 + 2mEL^2$ were confirmed to machine precision.

The algebra statements of the closing section were checked at the same time on the elements themselves. The material sector was confirmed closed under the commutator, with $[\mathbb{B}_{\Psi},\mathbb{B}_{\Psi}] \subseteq \mathbb{B}_{\Phi}$ and every element of $[\mathbb{B}_{\Phi},\mathbb{B}_{\Phi}]$ again anti-Hermitian; the scalar-free part was confirmed to close exactly on

$$
\left[\tfrac{\vec e_{\imath}}{2},\tfrac{\vec e_{\jmath}}{2}\right] = \epsilon_{\imath\jmath k}\tfrac{\vec e_{\imath}}{2}, \qquad
\left[\tfrac{\vec e_{\imath}}{2},\tfrac{i\vec e_{\jmath}}{2}\right] = \epsilon_{\imath\jmath k}\tfrac{i\vec e_{\imath}}{2}, \qquad
\left[\tfrac{i\vec e_{\imath}}{2},\tfrac{i\vec e_{\jmath}}{2}\right] = -\epsilon_{\imath\jmath k}\tfrac{\vec e_{\imath}}{2} ;
$$

The six maps $q\mapsto\vec e_{\imath} q$ and $q\mapsto q\vec e_{\imath}$ of left and right multiplication were confirmed antisymmetric on $\mathbb{H}$. The commutator of two left maps is $2\epsilon_{\imath\jmath\ell}$ times the third left map, the commutator of two right maps is $-2\epsilon_{\imath\jmath\ell}$ times the third right map, and a left map commutes with a right map. Applying the three left maps in turn and summing sends every element of $\mathbb{H}$ to $-3$ times itself, and the same holds for the three right maps. The last identity is the statement of equal Casimirs, and its value divided by the square of the generator normalization gives $\tfrac34$, that is $s(s+1)$ at $s = \tfrac12$.

## The Classical Origin of the Degeneracy

### Balanced Representations

The group $SO(4)$ generated by $\vec S_{+,\mathrm{tot}}$ and $\vec S_{-,\mathrm{tot}}$ has double cover $SU(2)\times SU(2)$, and its irreducible representations are the tensor products $\mathcal{D}^{s_+}\otimes\mathcal{D}^{s_-}$ of dimensions $(2s_+ + 1)(2s_- + 1)$. A conserved quantity that commutes with the Hamiltonian is a function of the Casimirs, so the energy is a function of $(\vec S_{+,\mathrm{tot}})^2$ and $(\vec S_{-,\mathrm{tot}})^2$; and since the two Casimirs are **equal** for the Coulomb problem, the representations that occur have $s_+ = s_- = s$, with dimension

$$
\boxed{\;\dim = (2s+1)^2\;}.
$$

The degeneracy of an energy level is therefore a **perfect square**, and the quantum number that labels it is $2s+1$. This is the group-theoretic origin of the $n^2$ degeneracy: the levels of the non-relativistic hydrogen atom carry the balanced representations of the hidden $SO(4)$, and a balanced representation has square dimension.

### The Energy–Casimir Relation and the Quantum Multiplicity

The value of the Casimir is fixed by the energy through

$$
\left(\vec S_{\pm,\mathrm{tot}}\right)^2 = \frac{m\kappa^2}{8|E|} ,
$$

so that specifying $E$ specifies $s$, and the level's orbital degeneracy is $(2s+1)^2$. When the classical functions are replaced by operators and the algebra is quantized, the Casimir takes the values $\frac{h^{2}\,(n^2-1)}{16\pi^{2}}$ for the hydrogen levels $n = 1, 2, 3, \dots$, so that $s = (n-1)/2$ and

$$
2s + 1 = n, \qquad \dim = n^2 .
$$

The Balmer formula $E_n = -m\kappa^2/(2\,\frac{h^{2}}{4\pi^{2}}\,n^{2})$ is recovered by inverting the Casimir relation, which is how Pauli obtained the spectrum in 1926 from the commutation relations of $\vec L$ and $\vec A$ alone, before the Schrödinger equation was written down. Fock's later reformulation identified the symmetry group geometrically as $SO(4)$ acting on the momentum sphere. These are standard results of the quantum theory, imported here as the quantum counterparts of the classical brackets; the present article is the classical symmetry and the brackets are the classical ones.

### What This Says About the Biquaternion Framework

The quantum companion article *The Hydrogen Atom in Biquaternionic Form: The Non-Relativistic Case* records the $n^2$ degeneracy and states that the framework does not account for it, and poses the $SO(4)$ origin as an open question. The present article answers half of the question and sharpens the other half.

**What is answered.** The degeneracy's square form is the dimension of a balanced representation of $\mathrm{SO}(4)$, and the symmetry that produces it is generated by the angular momentum and the Runge–Lenz vector. This is the origin of the degeneracy, it is classical, and the classical generators are $\vec L$ and $\vec A$ as written above. The degeneracy is not a coincidence of the Coulomb potential; it is the representation theory of the hidden symmetry.

**What remains open.** The generators $\vec L$ and $\vec A$ are functions on the phase space, not elements of $\mathbb{B}$, and the algebra $\mathrm{SO}(4)$ is six-dimensional. Why the algebra cannot host it is worth stating exactly, because the exact statement is sharper than the count of dimensions. Under the commutator the material sector is closed, $[\mathbb{B}_{\Phi},\mathbb{B}_{\Phi}] \subseteq \mathbb{B}_{\Phi}$ and $[\mathbb{B}_{\Psi},\mathbb{B}_{\Psi}] \subseteq \mathbb{B}_{\Phi}$, and $\mathbb{B}_{\Phi}$ is the algebra $\mathrm{U}(2) \cong \mathrm{U}(1)\oplus\mathrm{SU}(2)$ of real dimension four, whose scalar-free part $\operatorname{span}\{\vec e_x,\vec e_y,\vec e_z\}$ is the $\mathrm{SU}(2)$ of rotations. Since the maximal compact subalgebra of $\mathrm{GL}(2,\mathbb{C})$ is $\mathrm{U}(2)$, of dimension four, no compact subalgebra of dimension six lies in $\mathbb{B}$: the compact algebra $\mathrm{SO}(4) \cong \mathrm{SU}(2)\oplus\mathrm{SU}(2)$ is not a commutator subalgebra of the biquaternions, and that is the reason, rather than a count of rotation generators.

What $\mathbb{B}$ does contain at dimension six is its scalar-free part, which is $\mathrm{SL}(2,\mathbb{C})$ as a real Lie algebra, spanned by the rotations $\vec e_{\imath}/2$ — the vector directions of the material sector — together with the boosts $i\vec e_{\imath}/2$ — the vector directions of the informational sector:

$$
\left[\tfrac{\vec e_{\imath}}{2},\tfrac{\vec e_{\jmath}}{2}\right] = \epsilon_{\imath\jmath k}\tfrac{\vec e_{\imath}}{2}, \qquad
\left[\tfrac{\vec e_{\imath}}{2},\tfrac{i\vec e_{\jmath}}{2}\right] = \epsilon_{\imath\jmath k}\tfrac{i\vec e_{\imath}}{2}, \qquad
\left[\tfrac{i\vec e_{\imath}}{2},\tfrac{i\vec e_{\jmath}}{2}\right] = -\epsilon_{\imath\jmath k}\tfrac{\vec e_{\imath}}{2} .
$$

This is the Lorentz algebra of the corpus's rotors, and it is $\mathrm{SO}(3,1)$: the split real form of the same complexification whose compact real form is $\mathrm{SO}(4)$. The algebra therefore carries a six-dimensional symmetry algebra of exactly the right complexification, and the real form it carries is the one belonging to the **unbound** case of the brackets above; the bound case's compact $\mathrm{SO}(4)$ is its compact form. An algebraic account of the bound-state degeneracy **inside $\mathbb{B}$** is still not available, and the open question of the hydrogen article is not resolved by the present article. What is established is that the symmetry is classical, that it lives in the phase space, and that the algebra's own six-dimensional structure is the continuation of the bound-state symmetry to the other sign of the energy.

## The Reach and the Limits of the Algebra

### What the Algebra Contains

The biquaternion algebra contains the following objects of the Coulomb problem.

**The real three-space.** The vectors $\vec r, \vec p, \vec L, \vec A$ all lie in $\operatorname{span}\{\vec e_x,\vec e_y,\vec e_z\} \subset \mathbb{B}_{\Phi}$, which is the configuration three-space. The angular momentum is the vector part of the product $\vec r\vec p$, $\vec L = \operatorname{Vect}(\vec r\vec p)$, and its conservation is the vanishing of the commutator $[\vec r,\vec F]$.

**The rotation group.** The unit real quaternions $\tilde u$, for which $\tilde u^{*}=\tilde u^{-1}$, act by the Hermitian pair $\tilde u(\cdot)\tilde u^{*}$ and rotate all six generators as vectors: $\tilde u\vec L\tilde u^{*}$ is the rotated angular momentum, and the same for $\vec A$. The algebra carries the $\mathrm{SU}(2)$ of spatial rotations in its own commutator, $[\vec e_{\imath},\vec e_{\jmath}] = 2\epsilon_{\imath\jmath k}\vec e_{\imath}$.

**The central scalars.** The energy, the potential and the coupling are real multiples of $e_t$; the Casimir value $m\kappa^2/(8|E|)$ and the energy–eccentricity relation are scalar statements.

**The Lorentz algebra.** The scalar-free part of $\mathbb{B}$ is closed under the commutator and is six-dimensional; generated by the rotations $\vec e_{\imath}/2$ and the boosts $i\vec e_{\imath}/2$, it is $\mathrm{SO}(3,1) \cong \mathrm{SL}(2,\mathbb{C})$, the Lorentz algebra of the corpus's rotors. It is the compact form $\mathrm{SO}(4)$ that is absent, not the six-dimensional complexification.

### The Symmetry of the Algebra on Itself

There is one place where a six-dimensional rotation algebra arises from the algebra alone, and recording it fixes the boundary exactly. The left and right multiplications by a unit real quaternion are isometries of $\mathbb{H} \cong \mathbb{R}^4$: the three maps $q \mapsto \vec e_{\imath} q$ and the three maps $q \mapsto q\vec e_{\imath}$ are antisymmetric there. The commutator of two left maps is $2\epsilon_{\imath\jmath\ell}$ times the third left map, the commutator of two right maps is $-2\epsilon_{\imath\jmath\ell}$ times the third right map, and a left map commutes with a right map. The six maps therefore span a six-dimensional space, and as a Lie algebra it is $\mathrm{SU}(2)\oplus\mathrm{SU}(2) \cong \mathrm{SO}(4)$: the rotations of the four-dimensional space on which the algebra acts. This is the sense in which the algebra does carry an $\mathrm{SO}(4)$ — as the symmetry of its own module structure. It is not a commutator subalgebra, and it acts on the algebra rather than on the phase space, so it does not supply the hidden symmetry of the Coulomb problem.

Under this action $\mathbb{B}$ is a single balanced representation. The two Casimirs are equal: applying the three left maps in turn and summing sends every element of $\mathbb{H}$ to $-3$ times itself, and the same holds for the three right maps — the balance condition that the bound-state multiplicity requires. The complex dimension is four, the value of $n^2$ at $n = 2$. The lowest shell of the degeneracy therefore has an image in the algebra, as the balanced $(\tfrac12,\tfrac12)$; the shells $n \geq 3$, of dimensions $9, 16, \dots$, have none, because the self-action of a four-dimensional algebra carries only one balanced representation. The boundary is consequently sharper than a dimension count: the algebra is not foreign to the symmetry — it carries the symmetry's lowest carrier, with the balance the multiplicity needs — but it cannot carry the tower, and it does not derive the dynamics that selects the inverse-square force. Whether the matching at $n = 2$ has dynamical content is not established here, and the degeneracy's algebraic origin remains the open question it was.

### What the Algebra Does Not Contain

**The reciprocal length.** The Runge–Lenz vector contains $\vec u_r = \vec r/|\vec r|$, and $|\vec r|^{-1}$ is not a polynomial in the components of $\vec r$. Normalization is a nonlinear operation, and the finite-dimensional algebra does not implement it. The same obstruction applies to the potential $-\kappa/r$, which is a central scalar function but not an element built from $\vec r$ by algebra operations; it is a function on the configuration space, inserted as data.

**The phase space.** The six generators and their brackets are functions on the six-dimensional space of pairs $(\vec r,\vec p)$. That space is not a module over $\mathbb{B}$: the algebra is finite-dimensional and the space of functions on the phase space is infinite-dimensional. The hidden symmetry is a symmetry of the phase space.

**The six-dimensional algebra.** The biquaternion algebra has real dimension eight. Its largest compact subalgebra is the material sector $\mathbb{B}_{\Phi}$, of real dimension four, which contains the $\mathrm{SU}(2)$ of spatial rotations; a compact six-dimensional algebra such as $\mathrm{SO}(4)$ therefore does not embed, and the extra generators of the hidden symmetry require the phase-space structure that the algebra does not carry. The six-dimensional subalgebra the algebra does possess is its scalar-free part, the Lorentz algebra $\mathrm{SL}(2,\mathbb{C}) \cong \mathrm{SO}(3,1)$ generated by the rotations and the boosts — the non-compact real form of the same complexification as $\mathrm{SO}(4)$, and the symmetry type of the unbound case. This is the structural boundary between the framework's algebra and the hidden symmetry, and it is the same boundary that the quantum hydrogen article reports.

## The Legacy Pauli Gamma Formulation

The Pauli and gamma formulation is legacy: the reasons are explained in the article *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*. The generators carry no frame label: $\gamma_{\imath}$ is one set of matrices, and the frame is named on the coordinate.

The gammas are a frame of $\mathrm{Cl}_{1,3}(\mathbb{C})=M_4(\mathbb{C})$, not a different algebra. The five generators are basis operators, each a pure tensor, and the six multipliers of the symmetry section are read in the same frame:

$$
\begin{aligned}
&\gamma_0=iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x},\quad \gamma_1=iL_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y},\quad \gamma_2=iL_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y},\quad \gamma_3=iL_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y},\quad \gamma_5=-iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z},\\
&L_{\mathrm{pau},\vec e_x}=\gamma_2\gamma_3,\quad L_{\mathrm{pau},\vec e_y}=\gamma_3\gamma_1,\quad L_{\mathrm{pau},\vec e_z}=\gamma_1\gamma_2,\quad R_{\mathrm{pau},\vec e_x}=-i\gamma_0,\quad R_{\mathrm{pau},\vec e_y}=i\gamma_1\gamma_2\gamma_3,\quad R_{\mathrm{pau},\vec e_z}=-\gamma_0\gamma_1\gamma_2\gamma_3 .
\end{aligned}
$$

The same in the axis-free display:

$$
\begin{aligned}
&\gamma_0=iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_x},\quad \gamma_1=iL_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y},\quad \gamma_2=iL_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_y},\quad \gamma_3=iL_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_y},\quad \gamma_5=-iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z},\\
&L_{\mathrm{axf},\vec e_x}=\gamma_2\gamma_3,\quad L_{\mathrm{axf},\vec e_y}=\gamma_3\gamma_1,\quad L_{\mathrm{axf},\vec e_z}=\gamma_1\gamma_2,\quad R_{\mathrm{axf},\vec e_x}=-i\gamma_0,\quad R_{\mathrm{axf},\vec e_y}=i\gamma_1\gamma_2\gamma_3,\quad R_{\mathrm{axf},\vec e_z}=-\gamma_0\gamma_1\gamma_2\gamma_3 .
\end{aligned}
$$

**The reach, in gamma language.** The three left multipliers are exactly the spacelike bivectors, so the rotations $\vec e_{\imath}/2$ are $\tfrac12\gamma_2\gamma_3$, $\tfrac12\gamma_3\gamma_1$, $\tfrac12\gamma_1\gamma_2$, that is $\sigma_{23}$, $\sigma_{31}$, $\sigma_{12}$, and the boosts $i\vec e_{\imath}/2$ are $i$ times them. The six generators are therefore those three and $i$ times them; their real span is six-dimensional and closed under the commutator, so as a Lie algebra it is $\mathfrak{sl}(2,\mathbb{C})$ read over $\mathbb{R}$, that is $\mathrm{so}(3,1)$. The compact form would be $\mathrm{so}(4)$; these six matrices close on the non-compact one, which is the boundary the symmetry section states.

**The boundary the gammas make plain.** The $\mathrm{SU}(2)\oplus\mathrm{SU}(2)$ of the symmetry section is the pair of multipliers, left against right, and the gamma dictionary shows that the two copies are of different kinds: the left multipliers are bivectors, and the right ones are not, $R_{\vec e_x}$ being the vector $\gamma_0$ up to $-i$, $R_{\vec e_y}$ a trivector and $R_{\vec e_z}$ the product of all four. The bivector space is six-dimensional over $\mathbb{C}$ and closed under the commutator, so the two $\mathrm{su}(2)$'s are not its self-dual and anti-self-dual halves; reading them so replaces the action of the algebra on itself by a split of the Lorentz generators, which is a different object. What the algebra reaches is the $\mathrm{so}(3,1)$ of its bivectors together with the $\mathrm{so}(4)$ of its own module structure, and the hidden symmetry of the Coulomb problem is in neither.

**The display.** Every array printed in this section is given twice: in the Peirce display first, labelled $\mathrm{pau}$, whose arrays are the ones the literature prints, and in the axis-free display after it, labelled $\mathrm{axf}$, which is the display of the body and of the corpus. The two are carried into one another by $L_{\mathrm{axf},e_{\imath}}=C_{\Pi}L_{\mathrm{pau},e_{\imath}}C_{\Pi}^{-1}$, and a conjugation by $C_{\Pi}$ changes no product, no anticommutator, no trace and no determinant, so every identity of the section holds in both. An array is a statement about one display; a basis operator named in the running text keeps the Peirce label, and its axis-free array is the conjugate. The label names the array and not the operator.

## Summary

The classical Coulomb problem is the inverse-square force with coupling $\kappa = -ϙ_1ϙ_2/(4\pi\epsilon_0)$. Its force is a central real vector in $\mathbb{B}_{\Phi}$, its potential a central scalar in $\mathbb{B}_{\Psi}$, and its orbits the conic sections. For the attractive case $\kappa > 0$, with the mass written $m$ as everywhere else in this subcategory,

$$
p = \frac{L^2}{m\kappa}, \qquad e = \sqrt{1 + \frac{2EL^2}{m\kappa^2}} , \qquad a = -\frac{\kappa}{2E} .
$$

The repulsive case $\kappa < 0$ has $p < 0$, so its polar orbit is the same expression with $|p|$ in place of $p$; the eccentricity formula and $a = -\kappa/(2E)$ hold with the signs as written.

The particle is structureless and carries no intrinsic magnetic moment; its orbital motion's magnetic field is not an intrinsic magnetism.

The inverse-square law conserves, besides the angular momentum $\vec L = \tfrac12[\vec r,\vec p]$, the Runge–Lenz vector $\vec A = \vec p\times\vec L-m\kappa\vec u_r$ with $|\vec A| = m|\kappa|e$. The six generators close under the Poisson bracket:

$$
\{L_{\mathrm{orb},i},L_{\mathrm{orb},j}\} = \epsilon_{\imath\jmath\ell}L_{\mathrm{orb},k}, \qquad \{L_{\mathrm{orb},i},A_j\} = \epsilon_{\imath\jmath\ell}A_{\imath}, \qquad \{A_i,A_j\} = -2mE\,\epsilon_{\imath\jmath\ell}L_{\mathrm{orb},k} .
$$

Rescaling by the energy produces the hidden symmetry: for $E<0$, with $\vec D = \vec A/\sqrt{-2mE}$ and $\vec S_{\pm,\mathrm{tot}} = \tfrac12(\vec L\pm\vec D)$, the generators satisfy

$$
\{\tilde S_{\Psi,\mathrm{tot},i}^{+},\tilde S_{\Psi,\mathrm{tot},j}^{+}\} = \epsilon_{\imath\jmath\ell}\tilde S_{\Psi,\mathrm{tot},k}^{+}, \qquad \{\tilde S_{\Psi,\mathrm{tot},i}^{-},\tilde S_{\Psi,\mathrm{tot},j}^{-}\} = \epsilon_{\imath\jmath\ell}\tilde S_{\Psi,\mathrm{tot},k}^{-}, \qquad \{\tilde S_{\Psi,\mathrm{tot},i}^{+},\tilde S_{\Psi,\mathrm{tot},j}^{-}\} = 0,
$$

so that the symmetry algebra is $\mathrm{SO}(4)\cong\mathrm{SU}(2)\oplus\mathrm{SU}(2)$, with equal Casimirs

$$
\left(\vec S_{+,\mathrm{tot}}\right)^2 = \left(\vec S_{-,\mathrm{tot}}\right)^2 = \frac{m\kappa^2}{8|E|} .
$$

The balanced representations of dimension $(2s+1)^2$ are the classical origin of the $n^2$ degeneracy of the hydrogen spectrum, with $2s+1 = n$ after quantization. For $E>0$ the algebra is $\mathrm{SO}(3,1)$ and for $E=0$ it is $\mathrm{E}(3)$.

The framework supplies the real three-space in which all six generators take their values, the product form $\vec L = \operatorname{Vect}(\vec r\vec p)$, and the rotation group that acts on them. It does not supply the compact six-dimensional symmetry algebra, because the largest compact subalgebra of $\mathbb{B} \cong M_2(\mathbb{C})$ is the material sector $\mathbb{B}_{\Phi} \cong \mathrm{U}(2)$, of dimension four, and because $\vec A$ contains the reciprocal length $\vec r/|\vec r|$ and lives on the phase space. What it does supply at dimension six is the Lorentz algebra $\mathrm{SO}(3,1) \cong \mathrm{SL}(2,\mathbb{C})$ — the split form of the same complexification as $\mathrm{SO}(4)$, and the symmetry type of the unbound case — together with the balanced $(\tfrac12,\tfrac12)$ self-action whose dimension is $n^2$ at $n = 2$ and which cannot carry the higher shells. The degeneracy's algebraic origin inside the framework therefore remains the open question it was; what the present article establishes is the classical symmetry algebra, the precise location of the boundary, and how far the algebra's own structure reaches towards it.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$, $\vec e_{\imath} \vec e_{\jmath} = \epsilon_{\imath\jmath k}\vec e_{\imath}$ $(\imath\neq\jmath)$ |
| $i$ | Central scalar imaginary, $i^2 = -e_t$ |
| $\mathbb{B}_{\Phi}$, $\mathbb{B}_{\Psi}$ | Material (anti-Hermitian), informational (Hermitian) sectors |
| $\vec r, \vec p$ | Position, momentum: real vectors in $\operatorname{span}\{\vec e_x,\vec e_y,\vec e_z\}$ |
| $ϙ_1, ϙ_2$, $\epsilon_0$ | Charges; vacuum permittivity |
| $\kappa = -ϙ_1ϙ_2/(4\pi\epsilon_0)$ | Coulomb coupling; $\kappa>0$ attractive |
| $V(r) = -\kappa/r$ | Coulomb potential; central scalar |
| $H = p^2/(2m) - \kappa/r$ | Hamiltonian |
| $\vec L = \vec r\times\vec p = \tfrac12[\vec r,\vec p]$ | Angular momentum; vector part of $\vec r\vec p$ |
| $\vec A = \vec p\times\vec L - m\kappa\vec u_r$ | Runge–Lenz vector |
| $|\vec A| = m|\kappa|e$; $\vec A\cdot\vec L = 0$ | Magnitude and orthogonality |
| $|\vec A|^2 = m^2\kappa^2 + 2mEL^2$ | Magnitude identity |
| $\{L_{\mathrm{orb},i},L_{\mathrm{orb},j}\}=\epsilon_{\imath\jmath\ell}L_{\mathrm{orb},k}$ | Angular-momentum bracket |
| $\{L_{\mathrm{orb},i},A_j\}=\epsilon_{\imath\jmath\ell}A_{\imath}$ | Vector transformation of $\vec A$ |
| $\{A_i,A_j\}=-2mE\,\epsilon_{\imath\jmath\ell}L_{\mathrm{orb},k}$ | Energy-dependent bracket |
| $\vec D = \vec A/\sqrt{-2mE}$ $(E<0)$ | Rescaled generator |
| $\vec S_{\pm,\mathrm{tot}} = \tfrac12(\vec L\pm\vec D)$ | $\mathrm{SU}(2)\oplus\mathrm{SU}(2)$ generators |
| $(\vec S_{\pm,\mathrm{tot}})^2 = m\kappa^2/(8|E|)$ | Equal Casimirs |
| $E<0$ / $E=0$ / $E>0$ | $\mathrm{SO}(4)$ / $\mathrm{E}(3)$ / $\mathrm{SO}(3,1)$ |
| $p = L^2/(m\kappa)$, $a = -\kappa/(2E)$ | Semi-latus rectum, semi-major axis |
| $e = \sqrt{1 + 2EL^2/(m\kappa^2)}$ | Eccentricity |

## Further Reading

- [The AXF Matrices: Axis-Free, Integer Entries](the-axf-matrices-axis-free-integer-entries.html#why-the-pauli-and-the-gamma-displays-are-refused), for the reasons the AXF matrices replace the Pauli and gamma matrices.
- W. Pauli, "Über das Wasserstoffspektrum vom Standpunkt der neuen Quantenmechanik," *Zeitschrift für Physik* **36** (1926) 336–363, for the derivation of the Balmer formula from the conserved vectors and their commutation relations.
- V. Fock, "Zur Theorie des Wasserstoffatoms," *Zeitschrift für Physik* **98** (1935) 145–154, for the geometrical identification of the hydrogen symmetry group as $SO(4)$.
- V. Bargmann, "Zur Theorie des Wasserstoffatoms: Bemerkungen zur gleichnamigen Arbeit von V. Fock," *Zeitschrift für Physik* **99** (1936) 576–582, for the representation theory of the bound-state symmetry.
- W. Lenz, "Über den Bewegungsverlauf und die Quantenzustände der gestörten Keplerbewegung," *Zeitschrift für Physik* **24** (1924) 197–207, for the conserved vector of the Kepler problem.
- Herbert Goldstein, Charles Poole and John Safko, *Classical Mechanics* (Pearson, 2002), for the Runge–Lenz vector and the symmetry algebra in the classical setting.
- M. Bander and C. Itzykson, "Group theory and the hydrogen atom (I) and (II)," *Reviews of Modern Physics* **38** (1966) 330 and 346, for the $\mathrm{SO}(4)$ and $\mathrm{SO}(4,1)$ treatments of the Coulomb problem.
- L. D. Landau and E. M. Lifshitz, *Mechanics* (Pergamon, 1976), for the classical Coulomb problem and the Rutherford scattering orbit.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the geometric-algebra treatment of the Kepler and Coulomb symmetries.
