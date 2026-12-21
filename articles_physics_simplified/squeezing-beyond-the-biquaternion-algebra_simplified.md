# __Squeezing Beyond the Biquaternion Algebra (simplified)__

----> <a href="../articles_physics/squeezing-beyond-the-biquaternion-algebra.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** Squeezing inside the algebra is central — $S(\zeta)=\exp[\frac12(\bar\zeta a^{2}-\zeta a^{\dagger 2})]$ is a $*$-unitary central element acting on a module element as $S\otimes I_2$ — so it squeezes the envelope and cannot squeeze the module; contraction, deformation, enlargement and completion all take the operation outside $\mathbb{B}$. Three boundaries, each a different kind of "beyond".

**Symbols:** $m$ the mass; $\omega$ the frequency; $a$, $a^{\dagger}$ the central ladder operators with $[a,a^{\dagger}]=e_t$; $\zeta=r\exp(i\theta_{\mathrm{sqz}})$ the squeeze parameter, $r$ the squeeze rapidity and $\theta_{\mathrm{sqz}}$ the squeeze angle; $\delta x^{2}$, $\delta p^{2}$ the quadrature variances; $\mathsf{M}_2$ the matrix isomorphism with $\mathsf{M}_2(i\vec e_{\imath})=-i\sigma_{\imath}$; $E_1,E_2,E_3$ the rescaled generators; $\epsilon$ the contraction parameter; $q$ the deformation parameter; $\theta_{\mathrm{rat}}$ the rotation angle.

## The Load-Bearing Ideas

### 1. The squeeze is central, hence blind to the module

Both $x$ and $p=-i\frac{1}{2\pi}\partial/\partial r_x$ are central, so $a$ and $a^{\dagger}$ are central and $S(\zeta)=\exp[\frac12(\bar\zeta a^{2}-\zeta a^{\dagger 2})]$, with $\zeta=r\exp(i\theta_{\mathrm{sqz}})$, is a central element whose generator is anti-Hermitian; $SS^{*}=e_t$, so it is a central $*$-unitary, not a unit-norm rotor. It acts as $\tilde\Xi\mapsto S\tilde\Xi=S\otimes I_2\tilde\Xi$: it changes the envelope and leaves the module orientation exactly as it was, as a global phase.

### 2. The Bogoliubov transformation and the minimum-uncertainty product

The central algebra gives the boxed Bogoliubov transformation $S^{*}aS=a\cosh r-\exp(i\theta_{\mathrm{sqz}})\sinh r\,a^{\dagger}$ and its conjugate; for real $\zeta$ it reduces to the pure dilation $S^{*}xS=\exp(-r)x$, $S^{*}pS=\exp(r)p$, and for $\theta_{\mathrm{sqz}}=\pi/2$ to a rotation–dilation mixing $x$ and $p$. The squeezed vacuum is the Gaussian $\tilde\Xi_r(x)=(2m\omega)^{1/4}\exp(r/2)\exp[-\pi m\omega\exp(2r)x^{2}]$ up to a phase, with $\delta x^{2}=\frac{1}{4\pi\omega m}\exp(-2r)$, $\delta p^{2}=\frac{m\omega}{4\pi}\exp(2r)$, and $\delta x\,\delta p=\frac{1}{4\pi}$: a minimum-uncertainty state at every $r$, since squeezing redistributes uncertainty but cannot reduce the product. Verified numerically by direct quadrature: at $r=0.5$, $\delta x^{2}=0.02927492$, $\delta p^{2}=0.21631399$, $\delta x\delta p=0.07957747$; at $r=0.7$, $0.01962356$, $0.32270256$, $0.07957747$ — the closed forms to eight decimals. Squeezes compose by adding rapidities in the same direction, $S(r_1\vec u)S(r_2\vec u)=S((r_1+r_2)\vec u)$, and the two-mode operator $S_{12}(\zeta)=\exp[\bar\zeta a_1a_2-\zeta a_1^{\dagger}a_2^{\dagger}]$ has a central generator and creates the standard entangled two-mode state: it is the strongest central correlation available.

### 3. Module squeezing needs a non-central generator

A module squeeze would need the generators that produce the spin structure, since $\mathsf{M}_2(i\vec e_{\imath})=-i\sigma_{\imath}$ and $\exp(i\theta_{\mathrm{rat}}\vec e_{\imath})$ acts as a spin rotation. In the matrix image a central $*$-unitary is $\exp(i\theta_{\mathrm{pha}})I_2$, which sends the column with entries $1$ and $0$ to $\exp(i\theta_{\mathrm{pha}})$ times itself, preserving the component weights, while $\exp(i\theta_{\mathrm{rat}}\sigma_1/2)$ transfers weight from the first component to the second. So the central squeeze cannot change the module orientation or the relative weights; a squeeze built on a non-central generator is spin squeezing, and it lives in the sibling spin subcategories, not here.

### 4. Contraction degenerates the norm along with the algebra

Rescaling $E_1=\vec e_x$, $E_2=\epsilon\vec e_y$, $E_3=\epsilon\vec e_z$ gives $[E_2,E_3]=2\epsilon^{2}E_1$, which vanishes as $\epsilon\to0$, while $[E_1,E_2]=2E_3$ and $[E_1,E_3]=-2E_2$ survive: the imaginary span contracts from $\mathfrak{so}(3)$ to the Euclidean algebra $\mathfrak{e}(2)$. The essential point is that the biquaternion norm degenerates with the algebra: for $\epsilon>0$ the norm on that real span is positive definite and every nonzero element is invertible, and in the limit it is not. Contracting in the timelike direction gives a split structure with $I^{2}=-1$, $J^{2}=+1$, $IJ=K$, and the boxed zero divisors $(1+J)(1-J)=0$, $(1+K)(1-K)=0$, verified exactly in $I=i\sigma_z$, $J=\sigma_x$.

### 5. Deformation, enlargement, completion: each leaves the class

A q-deformation replaces commutators by q-commutators, $[J_3,J_\pm]=\pm J_\pm$, $[J_+,J_-]=\frac{q^{2J_3}-q^{-2J_3}}{q-q^{-1}}$, reducing to $\mathrm{SU}(2)$ as $q\to1$; at $J_3=1$ the bracket takes $2.0333$, $2.0001$, $2.000001$ for $q=1.2$, $1.01$, $1.001$. It lies beyond in a definite sense: it is a Hopf algebra, not a unital associative algebra, with no invariant quadratic form of the framework's kind. Clifford enlargements change the module and trace reading of the Hermitian form; octonionic doubling, obtained by Cayley–Dickson doubling of $\mathbb{H}$, is non-associative, $(xy)z\ne x(yz)$ for some elements, and the framework uses associativity in the module action, the trace, the conjugation identities and the central factorisation $\tilde H_\Psi=h_te_t$. Field-theoretic and dissipative algebras fail for a different reason: no finite trace and non-$*$-unitary evolution, exactly what fails when the central Hermitian generator's $*$-unitary flow $\exp(-i\theta_{\mathrm{evo}})$ is unavailable.

## The Boundaries at a Glance

| Operation | Inside $\mathbb{B}$? | Why |
| --- | --- | --- |
| Envelope squeezing, quadratures | Yes | central generator, central $*$-unitary, module spectator |
| Module squeezing, spin squeezing | No | requires a non-central generator |
| Contraction | Limiting case | the limit is a degenerate algebra with zero divisors |
| q-deformation | No | no invariant quadratic form of the framework's kind |
| Clifford enlargement | No | module and trace reading change dimension and structure |
| Octonionic doubling | No | non-associativity destroys module action and trace |
| Field-theoretic or dissipative algebra | No | no finite trace, non-$*$-unitary evolution |

## Five-Sentence Summary

1. The squeeze operator is central, so it dilates the envelope and leaves the module as a global phase.
2. It gives the Bogoliubov transformation and a minimum-uncertainty state with product $\frac{1}{4\pi}$ at every rapidity.
3. Module squeezing would need a non-central generator and is therefore spin squeezing, not available here.
4. Contraction degenerates the algebra and the biquaternion norm together, producing zero divisors.
5. Deformation, enlargement and completion each leave the class where the norm, sectors and trace are defined.

## One-Sentence Version

Squeezing is central and therefore envelope-only, and every operation that deforms, contracts, enlarges or completes the algebra leaves the biquaternion class.

## What This Simplification Omits

- The detailed quadrature algebra; the quantum quaternion spheres; the Virasoro and Kac–Moody discussion; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the centrality of the squeeze; the Bogoliubov transformation and both numerical variance rows; the module contrast in the matrix image; the contraction to $\mathfrak{e}(2)$ and the split zero divisors; the q-deformation numerics and the three enlargement failures; and the boundary table.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the squeezing, and the projection read is the quadrature that is squeezed — a direction outside the algebra, which is why the operation leaves it.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
