# __Relations between the N Norm and the Regular and Radial Strata: The Group of Invertibles, the Cone and the Orders (simplified)__

----> <a href="../articles_physics/relations-between-the-n-norm-and-the-regular-and-radial-strata-the-group-of-invertibles.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The algebra is the disjoint union of its group of invertibles $\mathbb{B}^{\times}=\{\langle\tilde Q\rangle_{\natural}\neq0\}$ and its zero-divisor cone $\mathcal{N}=\{\langle\tilde Q\rangle_{\natural}=0\}$, so that invertibility is the algebraic form of reversibility, the cone is the wall at which a multiplication stops being reversible, and the orders are the discrete skeletons on which the continuous group is replaced by a finite one.

## The Load-Bearing Ideas

### 1. The criterion, and the three classes

$$
\langle\tilde Q\rangle_{\natural}=\sum_{\imath\in\{t,x,y,z\}}Q_{\imath}^{2},\qquad \tilde Q^{-1}=\frac{\tilde Q^{\natural}}{\langle\tilde Q\rangle_{\natural}},\qquad \mathbb{B}=\mathbb{B}^{\times}\uplus\mathcal N,
$$

with the zero-divisor set the punctured cone $\mathcal N\setminus\{0\}$.

| Condition on $\langle\tilde Q\rangle_{\natural}$ | Condition on $\tilde Q$ | Class |
|---|---|---|
| $\neq0$ | automatically $\neq0$ | Regular; an invertible element of $\mathbb{B}^{\times}$ |
| $=0$ | $\tilde Q=0$ | Non-Regular; the origin, neither invertible nor a zero divisor |
| $=0$ | $\tilde Q\neq0$ | Non-Regular; a zero divisor, a point of $\mathcal N\setminus\{0\}$ |

An invertible element is a reversible operation: multiplication by it is a bijection with inverse multiplication by its inverse, the norm is the scale of the operation and the norm-one slice $\mathbb{B}^{\times}_{1}=\{\langle\tilde Q\rangle_{\natural}=1\}$ is its shape, a general unit being a complex scale times a norm-one element (two-to-one on the central line). A zero divisor is an operation that forgets: a nonzero $\tilde Q$ with zero norm has a nonzero annihilator $\tilde Q_2$ with $\tilde Q\tilde Q_2=0$ or $\tilde Q_2\tilde Q=0$, and in the matrix model its image has rank one, so it kills a direction. The apex is no operation: the origin is the zero map, which has no inverse, and it is excluded from the zero-divisor set by the convention that both factors of a zero product are nonzero — *the one point of the wall that is not a wall*.

The boundary of the reading: a zero divisor is not "irreversible in time" but non-invertible as a linear map; the algebra has no arrow and no dynamics.

### 2. The same cone bounds the pure states, and gives a divisibility order

On the informational sector $\mathbb{B}_\Psi$ the unit-weight slice of the positive cone is the Bloch ball, its boundary the pure states, and every pure state is a zero divisor, the pure-state idempotents satisfying $\langle\tilde Q_{\mathrm{id}}\rangle_{\natural}=0$ on the Bloch sphere; so the cone meets the positive cone in the cone over the pure states. The two readings are of one set and not of one physical object: on $\mathbb{B}_\Phi$ the cone is the light cone, on $\mathbb{B}_\Psi$ its unit-weight slice is the state boundary, and the sector cut is what decides which reading applies.

Divisibility: $a$ divides $b$ when $b=ac$; an invertible element divides every element, since $b=u(u^{-1}b)$, and one dividing every element divides $e_t$, hence is invertible; a nonzero element is a zero divisor exactly when it divides $0$ with a nonzero cofactor. So

$$
\text{units}=\{\text{divisors of every element}\},\qquad \mathcal N\setminus\{0\}=\{\text{divisors of }0\},
$$

and the apex divides only $0$ and is divided by everything. The order structure is the divisibility preorder, the invertibles its top class — a preorder, not a total order, carrying no cost, so it gives the shape of a resource theory and not the theory.

The monoid of processes: left multiplication $L_{\tilde Q}$ is injective in $\tilde Q$ and composes by $L_{\tilde Q_1}\circ L_{\tilde Q_2}=L_{\tilde Q_1\tilde Q_2}$, so the left multiplications form a monoid whose units are exactly the off-cone elements and whose non-invertibles are the zero divisors together with zero. Which of the two products is the physical composition is open: associativity is order-blind, the commutator $[\tilde Q_1,\tilde Q_2]$ measures order sensitivity, and the algebra supplies both orders and selects neither.

### 3. The shape of the reversible region

$\mathbb{B}^{\times}$ is open and dense, connected, of real dimension eight, with $\partial\mathbb{B}^{\times}=\partial\mathcal N=\mathcal N$; under the matrix model it is $GL_2(\mathbb{C})$ and the norm is the determinant:

$$
1\longrightarrow\mathbb{B}^{\times}_{1}\cong SL_2(\mathbb{C})\longrightarrow\mathbb{B}^{\times}\cong GL_2(\mathbb{C})\xrightarrow{\det}\mathbb{C}^{\times}\longrightarrow1,
$$

the centre $\mathbb{C}^{\times}e_t$ of real dimension two, on which the determinant is the squaring map. The polar decomposition gives strong deformation retractions

$$
\mathbb{B}^{\times}\longrightarrow\mathrm{U}(\mathbb{B})\cong\mathrm{U}(2),\qquad \mathbb{B}^{\times}_{1}\longrightarrow S^{3},\qquad \mathbb{B}^{\times}\simeq S^{1}\times S^{3},\qquad \mathbb{B}^{\times}_{1}\simeq S^{3},
$$

with $\pi_1\cong\mathbb{Z}$, $\pi_2=0$, $\pi_3\cong\mathbb{Z}$ and universal cover homotopy equivalent to $\mathbb{R}\times S^{3}$. The kernel of the exponential is not discrete: it meets the diagonal part in the parity-matched lattice $L=\pi im\,e_t+\pi n\vec U$ with $m\equiv n\pmod 2$, but the full kernel also contains continuous families of logarithms, so it is not a covering group and its lattice part is not the fundamental group.

The topology is carried by the compact form: every unit deforms to a $*$-unitary one and every norm-one unit to a unit quaternion, so the boosts and dilations are a contractible thickening and add no loops or components — a deformation, not a physical relaxation. The norm-one slice is the shape of a frame: $\mathbb{B}^{\times}_{1}/\{\pm e_t\}\cong SO_{+}(1,3)$, the proper orthochronous Lorentz group, so a norm-one unit is a spin frame, an algebraic frame and not a laboratory.

The two loops: the complement of the cone in $\mathbb{C}^{4}$ has fundamental group $\mathbb{Z}$ generated by a loop linking the cone, which in the matrix picture is a loop along which the determinant winds once; the central phase circle $Ae_t$ with $\lvert A\rvert=1$ has determinant $A^{2}$ and is therefore twice the generator, not the generator itself; the universal cover replaces the loop direction by a real line. The third homotopy group is generated by the unit quaternions. The fibre of the logarithm is a lattice coset, not $\pi_1$: for an invertible element with $B\neq0$ the logarithms differ by the parity-matched lattice $\pi im\,e_t+\pi n\vec U$ with $\vec U=\vec Q/B$; a loop is a map out of $S^{1}$ while a kernel element is a period of the exponential.

### 4. The cone and its link

The cone is the zero set of one polynomial, smooth away from its apex, and contractible; its only topological invariant is its link

$$
L=\mathcal N\cap S^{7}_{E},
$$

the intersection with the Euclidean unit sphere: a closed connected real five-manifold, an $S^{1}$-bundle over $\mathbb{P}(\mathcal N)\cong S^{2}\times S^{2}$, nontrivial (first Chern class nonzero, the sum of the two hyperplane classes up to sign), with $L\cong S^{2}\times S^{3}$, $\pi_1(L)=0$ and $\pi_2(L)\cong\mathbb{Z}$. It is not $S^{5}$, so the apex is a genuine singularity of the cone — a wall without holes, the holes living in its link, so the radial extent of the light cone carries no topology and the directions carry it.

The link is the space of complex null directions: a nonzero null element is a rank-one matrix $\mathsf{M}_2(\tilde Q)=uv^{\mathsf T}$ with $u=(\alpha,\beta)$, $v=(\gamma,\delta)$, determined up to $(u,v)\mapsto(\alpha u,\alpha^{-1}v)$, so the link is $S^{3}\times S^{3}$ by the circle acting that way — two projective spinors and a relative phase, the two $S^{2}$ factors the two celestial spheres and the $S^{1}$ fibre the little-group phase. On the real material sector the two spinors are conjugate and the pair collapses to one projective spinor, so the link becomes the ordinary $S^{2}$ of null directions. The apex is not a direction: the link of a manifold point is a sphere, the link of the apex is not, so the zero four-vector is neither a direction nor a state; the singularity is topological, not curvature.

### 5. The orders: the discrete skeleton of the real sector

An order is a subring that is a free abelian group of rank four and whose $\mathbb{Q}$-span is the algebra:

$$
\mathcal L=\mathbb{Z}e_t\oplus\mathbb{Z}\vec e_x\oplus\mathbb{Z}\vec e_y\oplus\mathbb{Z}\vec e_z,\qquad \mathcal L_{\mathrm H}=\mathcal L\oplus\mathbb{Z}\omega,\qquad \omega=\tfrac12(e_t+\vec e_x+\vec e_y+\vec e_z),
$$

the Lipschitz order and the Hurwitz order, the second containing the first with index two and maximal. Their groups of invertibles are finite:

$$
\mathcal L^{\times}\cong Q_8,\qquad (\mathcal L_{\mathrm H})^{\times}\cong 2T,
$$

the quaternion group of order eight and the binary tetrahedral group of order twenty-four — unit-group index three although the lattice index is two. The finite subgroups of $Sp(1)=S^{3}$ are the cyclic groups, the binary dihedral groups and the binary polyhedral groups $2T$, $2O$, $2I$ of orders $24$, $48$, $120$; the twenty-four Hurwitz units are the vertices of the regular $24$-cell in $\mathbb{B}_H\cong\mathbb{R}^{4}$, whose symmetry group is the Weyl group $F_4$ of order $1152$, containing $B_4$ of order $384$, both strictly larger than the group of invertibles — the figure has more symmetries than the units supply. The twenty-four units give twelve distinct rotations $\tilde Q_1\mapsto v\tilde Q_1v^{*}$ of the real slice, with $2T/\{\pm e_t\}\cong A_4$, and the five families of finite subgroups are the five simply laced Dynkin types, the McKay correspondence.

The finite group has no phase: it is discrete and lies in the real slice, while the continuous phase comes from the centre $\mathbb{C}^{\times}e_t$ — a finite symmetry has no clock. The Hurwitz units are the tetrahedral half of the Clifford lift: $2O$ of order $48$ lifts the one-qubit Clifford group (projective image the octahedral group of order $24$), and $2T$ of order $24$ is its index-two half, so the identification of the Hurwitz units with the single-qubit Clifford group is wrong by the index two. The complex order sees the light cone: the integral biquaternions $\mathbb{Z}[i]\otimes_{\mathbb{Z}}\mathcal L_{\mathrm H}$ have an infinite group of invertibles, since a pure null element with Gaussian-integer coefficients such as $P=\vec e_x+i\vec e_y$ ($P^{2}=0$) generates $(e_t+P)^{n}=e_t+nP$ with $\langle e_t+P\rangle_{\natural}=1$ for $n\in\mathbb{Z}$ — the real orders have finite groups because the real sector is definite and has no null direction.

## What the Article Does Not Claim

- The partition is algebraic, not temporal: no arrow, no dynamics, and the physical arrow requires a process and a law.
- The two readings of the cone are not unified by the algebra: it is a light cone only after the material sector is cut out and a state boundary only after the unit-weight slice is taken.
- The horizon reading — where a process loses information — supplies the common set, not the thermodynamics; the area law, temperature and second law belong elsewhere, and the cone is a horizon in the sense of a boundary at which the map stops being reversible, not a metric horizon with a temperature.
- No resource theory in the strict sense is constructed: the algebra supplies a preorder and a composition, not a complete set of monotones.
- Which product is the physical composition is open; a composition law is not a dynamics.
- The orders are arithmetic: no lattice spacing, no dynamics, no spectrum; the infinite unit family $e_t+kP$ is not a spacetime translation, since it is invertible in the complex order and is not an element of the material sector.
- The winding is a property of the group, not a quantisation of a physical charge; the algebra does not say that the phase is compact in nature.
- The retraction is a deformation, not a physical relaxation.
- The McKay classification exhibits no orbifold of the algebra and no action of the finite groups on the fields.

## Five-Sentence Summary

1. The algebra splits into the invertibles $\{\langle\tilde Q\rangle_{\natural}\neq0\}$ and the zero-divisor cone, with the origin the only element of neither class, and the split reads as reversible versus forgetful operations, as the boundary of the pure states on the informational sector, and as the divisibility preorder.
2. The group is open, dense, connected, of real dimension eight, isomorphic to $GL_2(\mathbb{C})$, retracting onto $\mathrm{U}(2)$ so that it is homotopy equivalent to $S^{1}\times S^{3}$ with $\pi_1\cong\mathbb{Z}$, $\pi_2=0$, $\pi_3\cong\mathbb{Z}$, its norm-one slice modulo the central sign being $SO_{+}(1,3)$.
3. The fundamental group is generated by a loop linking the cone, the central phase circle being twice that generator, and the parity-matched lattice of logarithm periods is a fibre of the exponential and not the fundamental group.
4. The cone is contractible, smooth off its apex, and its link is an $S^{1}$-bundle over $S^{2}\times S^{2}$ homeomorphic to $S^{2}\times S^{3}$ with $\pi_1=0$ and $\pi_2\cong\mathbb{Z}$ — not $S^{5}$, hence the apex is a genuine singularity.
5. The orders are the Lipschitz and Hurwitz lattices with groups of invertibles $Q_8$ and $2T$, the twenty-four Hurwitz units being the vertices of the $24$-cell whose $F_4$ symmetry group of order $1152$ is far larger than the units, and the complex order has an infinite group of invertibles because it contains a null direction.

## One-Sentence Version

Invertibility is reversibility, the zero-divisor cone is the wall where a map forgets a direction and its contractible body carries only a nontrivial link, and the orders are the finite arithmetic skeletons of the real sector.

## What This Simplification Omits

- The three pairings' domains table and its witnesses, the section on which composition is physical, the readings' boundaries in full, the Summary of Notation and Further Reading.

Kept: the criterion, the inverse formula and the three-class table; the reversible-operation, zero-divisor and apex readings with the temporal caveat; the Bloch-ball reading and the sector warning; the divisibility characterisation with the apex's position; the monoid, the order-sensitivity and the open question of composition; the openness, density, connectedness, dimension, the determinant sequence, the centre and the squaring map; the retraction, the homotopy equivalence, all four homotopy statements, the universal cover, the non-discrete kernel with the parity-matched lattice and the frame identification; the two loops, the determinant-$A^{2}$ double winding, the universal cover picture, the $\pi_3$ generator and the log-fibre distinction; the cone's contractibility, the link's bundle, its nontriviality, its homeomorphism type, its two homotopy groups, the not-$S^{5}$ conclusion and the spinor parametrisation with its material collapse; the apex discussion; both orders with $\omega$, the index, the maximality, $Q_8$ and $2T$, the unit-group index three, the finite subgroup list with orders $24,48,120$, the $24$-cell with $1152$ and $384$, the twelve rotations, $A_4$, McKay, the no-phase remark, the Clifford index-two correction, and the infinite complex-order family.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the cone's own generator, which is null, and the projection read is the order. The two future rays along that axis are the null elements $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r})$, with vanishing natural norm; the generator is the ray $\tilde{\mathcal L}_{\Phi,\mp}$ up to scale, and the order is the arithmetic that contains it: the complex order contains such a null element and its group of invertibles is infinite, while a real order contains no null direction and its group is finite. The identity is derived in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names_simplified.html).

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
