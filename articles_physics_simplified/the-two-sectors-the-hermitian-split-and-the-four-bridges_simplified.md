# __The Two Sectors: The Hermitian Split and the Four Bridges (simplified)__

----> <a href="../articles_physics/the-two-sectors-the-hermitian-split-and-the-four-bridges.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion algebra splits into the eigenspaces of Hermitian conjugation — the informational sector $\mathbb{B}_\Psi$ (Hermitian) and the material sector $\mathbb{B}_\Phi$ (anti-Hermitian) — the split is a real-structure decomposition and not an ideal decomposition, every conjugation and every congruence preserves it, and exactly four operations bridge it: a map, a bijection, an action and a pairing.

## The Load-Bearing Ideas

### 1. The split, and the two properties that make it a real structure

$$
\tilde Q=\tilde Q_\Psi+\tilde Q_\Phi,\qquad \tilde Q_\Psi=\tfrac12(\tilde Q+\tilde Q^{*})\in\mathbb{B}_\Psi,\qquad \tilde Q_\Phi=\tfrac12(\tilde Q-\tilde Q^{*})\in\mathbb{B}_\Phi,
$$

with ${}^{*}$ Hermitian conjugation ($\vec e_{\imath}^{*}=-\vec e_{\imath}$, $i^{*}=-i$). Writing $\tilde Q=z_0e_t+z_1\vec e_x+z_2\vec e_y+z_3\vec e_z$, the condition $\tilde Q^{*}=\tilde Q$ reads $z_0=\bar z_0$ and $z_{\imath}=-\bar z_{\imath}$: a real scalar and three imaginary vector coefficients, so $\mathbb{B}_\Psi$ has the real basis $\{e_t,i\vec e_x,i\vec e_y,i\vec e_z\}$ and $\mathbb{B}_\Phi$ the basis $\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$, each of real dimension four.

It is a real subspace, not a complex one: $i\vec e_x$ is Hermitian while $i(i\vec e_x)=-\vec e_x$ is anti-Hermitian, so multiplication by $i$ exchanges the sectors and no nontrivial complex subspace lies inside one of them. It is not an ideal decomposition: for material elements $\tilde R_{\Phi,k}=ir'_{t,k}e_t+\vec v_k$ with real $r'_{t,k}$ and real $\vec v_k$,

$$
\tilde R_{\Phi,1}\tilde R_{\Phi,2}=\bigl(-r'_{t,1}r'_{t,2}-(\vec v_1,\vec v_2)\bigr)e_t+i\bigl(r'_{t,1}\vec v_2+r'_{t,2}\vec v_1\bigr)+\vec v_1\times\vec v_2,
$$

the first two terms Hermitian and the last anti-Hermitian, so a product lies in a sector only when one part vanishes and in general in neither. That is why the coupling question exists: were the sectors ideals, every product would stay in its sector and there would be nothing to catalogue.

The centre gives no central decomposition: a central element $ze_t$ is Hermitian for real $z$ and anti-Hermitian for imaginary $z$, so only the real centre splits ($\mathbb{R}e_t\subset\mathbb{B}_\Psi$, $i\mathbb{R}e_t\subset\mathbb{B}_\Phi$) and the complex centre straddles the split, supplying no complex central projection — the algebraic fact behind the superselection reading.

### 2. The computational split is not the physical split

The algebra also carries the computational split into real and imaginary halves, $\tilde Q=q+iq'$ with $q,q'\in\mathbb{H}$, and the product respects parity (even times even even, even times odd odd, odd times odd even): a $\mathbb{Z}_2$ grading. The sector split is the eigenspace decomposition of the involution ${}^{*}$ and is not a grading — the product of two material elements is not material. The two cannot be aligned: a sector would have to be homogeneous under the grading, but $\mathbb{B}_\Psi$ contains the even $e_t$ and the odd $i\vec e_x$, and $\mathbb{B}_\Phi$ the even $\vec e_x$ and the odd $ie_t$; multiplication by $i$ is odd for the grading and exchanges the sectors, relating the two structures without making them one, and the four intersections (real scalar line, real vector subspace, imaginary vector subspace, imaginary scalar line) are all nonzero, so neither split refines the other. A computation may use real and imaginary parts, but the physical statement must use the sector split.

### 3. The conjugations preserve the split — and that check is narrow

Each of the four conjugations $1,\bar{\cdot},{}^{\natural},{}^{*}$ and the real structure $\flat=-{}^{*}$ maps each sector into itself, because a sector is defined by the sign of the adjoint and every conjugation commutes with ${}^{*}$: the four form the Klein four-group with ${}^{*}={}^{\natural}\circ\bar{\cdot}$, and for $c$ in that group and $\tilde Q\in\mathbb{B}_\Phi$, $c(\tilde Q)^{*}=c(\tilde Q^{*})=c(-\tilde Q)=-c(\tilde Q)$.

But the check says only that no operation built from the conjugations crosses the split. A numerical witness of the narrowness: $\tilde R_\Phi=2ie_t+3\vec e_x$ has adjoint $-\tilde R_\Phi$ and every conjugation of it stays anti-Hermitian, yet $\tilde R_\Phi^{2}=-4e_t-9e_t+12i\vec e_x=-13e_t+12i\vec e_x$ is Hermitian and $i\tilde R_\Phi=-2e_t+3i\vec e_x$ is Hermitian too. Neither operation is a conjugation, and both cross.

### 4. The four bridges

| Operation | Kind | Source and target | Boundary |
|---|---|---|---|
| Norm square | map | $\mathbb{B}_\Phi\to\mathbb{B}_\Psi$, image $\mathbb{R}e_t$ | a map, not an evolution; the product of two material elements is not informational in general |
| Central multiplication | bijection | $\mathbb{B}_\Phi\leftrightarrow\mathbb{B}_\Psi$ | invertible, order four; no arrow |
| Rotor action | action | $\mathbb{B}_\Psi$ acts on $\mathbb{B}_\Phi$ and preserves it | unit-norm rotors only; off the slice the congruence rescales the interval |
| Off-sector scalar | pairing | $\mathbb{B}_\Phi\times\mathbb{B}_\Psi\to i\mathbb{R}$ | produces a scalar, does not compose |

The map is the norm square, $\tilde R_\Phi\mapsto\tilde R_\Phi^{\natural}\tilde R_\Phi=\langle\tilde R_\Phi\rangle_{\natural}e_t$, from $\tilde R_\Phi^{\natural}\tilde R_\Phi=\langle\tilde Q\rangle_{\natural}e_t$ with $\langle\tilde Q\rangle_{\natural}=\sum_{\imath}Q_{\imath}^{2}$; for $\tilde R_\Phi=ir'_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$ the value is $-r_t'^{2}+r_x^{2}+r_y^{2}+r_z^{2}$, real and hence informational. It is the interval, and the interval is a value of the informational sector — the minimal bridge the product supplies, sending a process to the scalar that measures it: $2ie_t+3\vec e_x$ goes to $5e_t$, and a lightlike element to $0$, so the zero-divisor cone lies in the kernel. It is not an evolution, and the bare product of two material elements does not share the property; applied to an informational element the same formula returns $h_t^{2}-\lvert\vec h_\Psi\rvert^{2}$, the determinant of the state's matrix and not a probability. The map lands in the informational sector because its value is a scalar, not because every value is a weight.

The bijection is multiplication by the central $i$: since $(i\tilde Q)^{*}=\tilde Q^{*}i^{*}=-i\tilde Q^{*}$, $i\mathbb{B}_\Psi=\mathbb{B}_\Phi$ and $i\mathbb{B}_\Phi=\mathbb{B}_\Psi$, of order four, reversing the norm, $\langle i\tilde Q\rangle_{\natural}=-\langle\tilde Q\rangle_{\natural}$. It is the relational clock: the two sectors carry the two times, the real and imaginary parts of one central coordinate, the quarter turn is the tick and each sector is the other's clock — invertible and periodic, supplying no arrow by itself, since an arrow needs a non-invertible operation and those live in the acting monoid.

The action is the rotor: a unit-norm Hermitian $\tilde U\in\mathbb{B}_\Psi$ acts by the two-sided operator, and $(\tilde U\tilde R_\Phi\tilde U^{*})^{*}=\tilde U\tilde R_\Phi^{*}\tilde U^{*}=-\tilde U\tilde R_\Phi\tilde U^{*}$, so the result is material. The congruence preserves both sectors for every invertible $\tilde U$; the restriction to the unit-norm slice is what makes it a frame change. The frame and the object each remain in their own sector: the informational sector supplies the boosts of the material sector. A rotor with an imaginary vector part, $\cosh(\upsilon_{\mathrm{rnd}}/2)+i\sinh(\upsilon_{\mathrm{rnd}}/2)\vec e_x$, is Hermitian of unit norm — the rotor's angle is $\upsilon_{\mathrm{rnd}}=\theta_{\mathrm{rap}}/2$ and the four-vector rapidity is the full $\theta_{\mathrm{rap}}=2\upsilon_{\mathrm{rnd}}$ — and its two-sided operator mixes time and space; a rotation rotor $\cos(\theta_{\mathrm{cen}}/2)+\sin(\theta_{\mathrm{cen}}/2)\vec e_z$ is a real quaternion, $*$-unitary but not Hermitian, not an element of $\mathbb{B}_\Psi$, and its operator rotates the spatial part while fixing the time axis. The distinction is the origin of the parameter, not the destination of the image: the boost's generator lies in $\mathbb{B}_\Psi$ ($\ln(\varrho\tilde U_{\Psi,\mathrm b})=\ln r\,e_t+i\tfrac{\tilde\Xi}{2}\vec u_{\mathrm b}$), the rotation's and the central phase's in $\mathbb{B}_\Phi$ ($\ln\tilde U=i\theta_{\mathrm{pha}}e_t+\tfrac{\theta_{\mathrm{cen}}}{2}\vec u_{\mathrm r}$). The split is of the logarithms and not of the factors, and a general unit-norm rotor is a boost times a rotation, so its action composes a bridge with a motion that is not one.

The pairing is the scalar part of the plain product of one element of each sector:

$$
\operatorname{Sc}(\tilde R_\Phi\tilde H_\Psi)=i\bigl(r'_th_t-(\vec v,\vec h_\Psi)\bigr),
$$

purely imaginary, hence a pairing $\mathbb{B}_\Phi\times\mathbb{B}_\Psi\to i\mathbb{R}$ that reads one element of each sector and returns a phase. It is the Minkowski pairing of $(r'_t,\vec v)$ with $(h_t,\vec h_\Psi)$, multiplied by $i$: time with time, space with space, the indefiniteness of the interval being the relative sign. The norm reads the same two pairs with the opposite spatial sign, its cross term $2i(r'_th_t+\vec v\cdot\vec h_\Psi)$: the product squares the invertibles and the norm squares the coefficients, and the sign of the spatial term is the difference. A pairing is not a product — it produces a scalar, does not compose, and is an interpretation of two objects, not an operation turning one into the other.

The excluded operation is left multiplication: $\vec e_x e_t=\vec e_x$ carries an informational element to a material one, and the module action does not preserve the split, but it is the action that builds the object on which the operations act, not an operation in the physical sense. Without the exclusion the table would list every operation of the algebra rather than the physical couplings.

### 5. The superselection statement, and the two halves read together

None of the four operations is a measurement: an observable is a Hermitian element, an expectation value is computed inside $\mathbb{B}_\Psi$, and no bridge is a process whose outcome could prepare or detect a coherence between the sectors. Precisely: the algebra is central simple, so there is no central projection splitting it into two ideals; what survives is a real-structure grading carried by $\flat=-{}^{*}$, whose eigenspaces are the sectors; no congruence carries one into the other, and the only relative phase the algebra offers is the central phase $\exp(i\theta_{\mathrm{cen}})$, which acts as a scalar on the module and is invisible on every ray.

Rigidity and coupling are two halves that quantify over different classes: "no congruence crosses" does not say "no operation crosses", and "the norm square crosses" does not say "the norm square is observable". The physics needs both — the split is sharp enough to be a superselection rule and crossed enough to carry the dictionary between process and value.

The thermal faces belong to the same split and add no fifth kind: the material and informational ledgers are exchanged by the central $i$, which reverses the norm, the temperature is the rate at which one ledger is converted into the other, and erasure is the non-invertible operation that pays in the material ledger, $T\log 2$ per bit; the arrow ordering the exchange is the split of the acting monoid into invertibles and non-invertibles, not the invertible central $i$. The thermal reading is not a Wick rotation: the Matsubara formalism complexifies the material time inside $\mathbb{B}_\Phi$, while the exchange here is thermodynamic bookkeeping of two ledgers.

### 6. Why there is no cross-sector dynamics

The catalogue is not a list of pieces from which a dynamics is still missing. The two sectors are different kinds of object, not two substances. The material sector is where the forces and the Lagrangian live: the connections live in the anti-Hermitian subspace, the fields are read at the material point, and the action integrates the four material coordinates. The informational sector is not a second set of fields to couple to; it is the sector of states, observables and the Born weight — the second sector is not a second particle. A cross-sector dynamics would be a force between the sector of fields and the sector of states, and there is no such second thing to act on: there is one dynamics, in the material sector.

What crosses the split is shared algebraic structure, not a force: the Lorentz group acts on both sectors (the congruence preserves both; a rotation rotor is a channel, a boost rotor moves the slice), the N-null cone is one locus read twice (the light cone and the pure-state locus of the zero-divisor cone), the conjugations preserve both, and the doubled scalar part and the norm give four conservation laws, two per sector. None is a vertex and none has a coupling constant. An inserted sector-mixing coupling would be a new force with an undetermined strength — a dimensionless algebra fixes no scale — so it would test the insertion, not the algebra.

## What the Article Does Not Claim

- No coupling constant: the catalogue names operations, not strengths, and the algebra has no parameter to give.
- No dynamics: every entry is a map, a bijection, an action or a pairing; none is an equation of motion, and the arrow of time is not among them. The absence is structural and not an omission: the dynamics lives in the material sector and the informational sector carries the states.
- No tensor product: composite systems are outside the scope.
- The scalar product is one of four: the off-sector pairing uses the plain product; the quaternionic product gives $i$ times the Euclidean pairing and the sesquilinear ones give $i$ times the Minkowski pairing up to sign, and the article does not compare them.
- The computational split is a grading and not the sector split; the central scalar is a $c$-number background value, not an operator, a projector or an order parameter — no Higgs mechanism, no symmetry-breaking scale, no potential.
- The central phase is a choice of representative; only a relative phase or a modulus is observable.
- Preservation by congruences does not single out the boost; the sector of the generator does.

## Five-Sentence Summary

1. The algebra splits into the Hermitian informational and anti-Hermitian material sectors, each of real dimension four, and the split is a real subspace decomposition and not an ideal one, since multiplication by $i$ exchanges the sectors and the product of two material elements has both parts.
2. The sector split is not the computational real/imaginary grading, and no conjugation crosses the split, though the product and multiplication by $i$ do.
3. The four bridges are the norm-square map onto the real scalar line, the central-$i$ bijection reversing the norm, the rotor action of the informational sector on the material one, and the off-sector scalar pairing that returns a phase.
4. Congruences preserve both sectors for every invertible parameter, so what singles out the boost is that its generator lies in the informational sector while the rotation's and the phase's lie in the material one.
5. The superselection reading and the four couplings are two halves of one statement: the split is rigid for congruences and bridged by four operations, none of which is a measurement or a dynamics.

## One-Sentence Version

The Hermitian split of the algebra is a real structure that no congruence crosses yet four operations bridge, so it is sharp enough to be a superselection rule and crossed enough to carry the dictionary between process and value.

## What This Simplification Omits

- The detailed check of the four conjugations' Klein group beyond the one-line argument, the central-scalar-as-background subsection in full, the thermal-faces subsection's detail, and the Summary of Notation and Further Reading.

Kept: the split with both bases; the real-versus-complex and ideal-versus-not properties with the product formula; the centre's non-decomposition; the computational-split contrast with the four nonzero intersections and the role of $i$; the conjugation argument with the $2ie_t+3\vec e_x$ witness, its square and its $i$-multiple; the four-bridge table with all four boundaries; the norm square with $5e_t$ and the lightlike kernel; the central $i$ with the reversed norm and the clock reading; the rotor with both generators, the logarithms' sectors and the boost-times-rotation composition; the pairing formula, the Minkowski reading and the cross-term comparison; the excluded left multiplication; the central-simple argument, $\flat$, the invisible central phase, the rigidity–coupling reconciliation, and the thermal reading with $T\log2$ and the Wick-rotation warning.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** The direction is the article's own: it is named above, supplied by nothing in the algebra, and this section reads that same direction and introduces no second axis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the Hermitian split, and the projection read is the sector.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
