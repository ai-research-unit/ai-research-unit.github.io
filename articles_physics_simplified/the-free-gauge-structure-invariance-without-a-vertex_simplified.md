# __The Gauge Structure of the Free Layer: Invariance Without a Vertex (simplified)__

----> <a href="../articles_physics/the-free-gauge-structure-invariance-without-a-vertex.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The massless sector keeps the gauge invariance and has no vertex to produce; the massive sector loses the
invariance and keeps the mass.

## The Load-Bearing Ideas

### 1. The massless invariance

$$
A_{\imath}\to A_{\imath}+\partial_{\imath}\alpha .
$$

The photon and gluon densities are invariant. The invariance is present and unused, because there is no matter
current.

### 2. The massive absence

$$
M^2A_{\imath} A_{\imath}\to M^2A_{\imath} A_{\imath}+2M^2A_{\imath}\partial_{\imath}\alpha+\cdots .
$$

The Proca mass breaks the invariance. The breaking is exact, not spontaneous.

### 3. The polarisation count

The massless vector has two polarisations; the massive vector has three. The third is the mass's direction.

### 4. The Stueckelberg form

$$
-\tfrac14F_{\imath\jmath}F_{\imath\jmath}
+\tfrac12m^2\left(A_{\imath}-\frac{1}{m}\partial_{\imath}\pi\right)^2 .
$$

The massive vector is rewritten as a gauge theory with an extra scalar. The rewriting changes no physics.

### 5. The BRST

The massless BRST is nilpotent and trivial; the massive one is absent, because the mass breaks the invariance.

### 6. The anomaly

The triangle diagram needs a vertex, so the free layer's anomaly is zero:

$$
\mathcal A=0 .
$$

### 7. The ledger

| column | massless | massive |
|---|---|---|
| invariance | present | absent |
| vertex | none | none |
| polarisations | two | three |
| anomaly | zero | zero |

### 8. The radius

Inside the radius are the invariance and the mass; outside are the vertex and the anomaly.

## What the Article Does Not Do

It does not gauge a generator; there is no vertex. It does not add a Stueckelberg field to the density.

## The Checks

The massless check: invariant. The massive check: broken. The Stueckelberg check: the rewriting. The anomaly check:
zero. The BRST check: trivial.


The two rows of the gauge ledger are the two halves of the free layer's symmetry content.

## The Bottom Line

Invariance without a vertex, a mass without an invariance, and a zero anomaly.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the BRST grading, and the projection read is the ghost number.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
