# __The Gauge Structure of the Free Layer: Invariance Without a Vertex__


----> <a href="../articles_physics_simplified/the-free-gauge-structure-invariance-without-a-vertex_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The display's gauge structure is the local symmetry that produces the vertices. The free layer has
deleted the vertices, so what remains of the structure? The answer has two halves: the massless sector keeps the
invariance and has no vertex to produce; the massive sector loses the invariance and keeps the mass.

**The answer.**

$$
\boxed{\;
\text{massless: }A_{\imath}\to A_{\imath}+\partial_{\imath}\alpha,\ \text{no vertex};\qquad
\text{massive: no invariance, the mass}.\;}
$$

The free layer's gauge structure is the massless sector's invariance, present and unused, and the massive sector's
absence, present and exact. The two halves are the two rows of the gauge ledger.

**Where the result sits.**
This is the thirteenth rung. [The Effective
rung](the-free-effective-theory-the-leading-term-and-the-interaction-sized-error.html) places the free layer in
the tower; this rung states the symmetry that survives the surgery. The gauge rung is the free layer's symmetry
content.

**What the article does not do.** It does not gauge a generator; there is no vertex. It does not add a Stueckelberg
field to the density; the Stueckelberg form is a rewriting. It states the massless invariance, the massive absence
and the anomaly's zero.

## The Massless Sector

The massless vectors are the photon and the gluons. Their density is

$$
-\tfrac14F_{\imath\jmath}F_{\imath\jmath}-\tfrac14G_{a,\imath\jmath}G_{a,\imath\jmath}.
$$

The density is invariant under the gauge transformation

$$
A_{\imath}\to A_{\imath}+\partial_{\imath}\alpha,
\qquad
G_{a,\imath}\to G_{a,\imath}+\partial_{\imath}\alpha_a+f_{abc}\alpha_bG_{c,\imath}.
$$

The invariance is present. It is the display's invariance, restricted to the kinetic term.

The invariance has no vertex to produce. In the display the same invariance requires the gauge field to couple to
the matter current; in the free layer there is no matter current, because the vertex is deleted. The invariance is
therefore unused: it acts on the vector and on nothing else.

## The Massive Sector

The massive vectors are the $W_{\pm}$ and the $Z$. Their density is

$$
-\tfrac12W_{+,\imath\jmath}W_{-,\imath\jmath}+M_W^2W_{+,\imath} W_{-,\imath}
-\tfrac14Z_{\imath\jmath}Z_{\imath\jmath}+\tfrac12M_Z^2Z_{\imath} Z_{\imath} .
$$

The mass term breaks the gauge invariance:

$$
M^2A_{\imath} A_{\imath}\to M^2A_{\imath} A_{\imath}+2M^2A_{\imath}\partial_{\imath}\alpha+\cdots,
$$

and the transformed density is not invariant. The breaking is exact, not spontaneous: the free layer has no scalar
whose expectation value could restore the invariance.

The massive sector's gauge structure is therefore absent. The vector has three polarisations, and the third is the
longitudinal mode that the mass adds. The mode is not a Goldstone in the free layer; it is the mass's direction.

## The Stueckelberg Form

The massive vector's density can be rewritten as a gauge theory with an extra scalar:

$$
-\tfrac14F_{\imath\jmath}F_{\imath\jmath}
+\tfrac12m^2\left(A_{\imath}-\frac{1}{m}\partial_{\imath}\pi\right)^2 .
$$

The field $\pi$ is the Stueckelberg field. The rewritten density is invariant under

$$
A_{\imath}\to A_{\imath}+\partial_{\imath}\alpha,
\qquad
\pi\to\pi+m\alpha .
$$

The invariance is restored by the extra field. The field is not a physical degree of freedom; it is the longitudinal
polarisation, written as a scalar.

The Stueckelberg form is a rewriting, not an addition. The free layer's density has no $\pi$; the form introduces it
to exhibit the invariance. The physical content is the same: three polarisations and one mass.

## The BRST

The BRST symmetry is the gauge invariance's ghost version. In the massless sector the BRST transformation is

$$
sA_{\imath}=\partial_{\imath} c,
\qquad
sc=0,
\qquad
s\bar c=B,
\qquad
sB=0 .
$$

In the free layer the transformation is nilpotent, $s^2=0$, and the physical states are the cohomology of $s$. The
cohomology is the two transverse polarisations.

The BRST is trivial in the free layer, because there is no vertex to complicate it. The massless sector's BRST is the
display's BRST restricted to the kinetic term; the massive sector's is absent, because the mass breaks the
invariance.

## The Anomaly

The anomaly is the failure of a classical symmetry at the quantum level. It is computed from the triangle diagram,
and the triangle diagram needs a vertex.

The free layer has no triangle diagram, so the anomaly is zero:

$$
\mathcal A=0 .
$$

The zero is exact, like the coefficient's. The statement is the gauge rung's version of the no-vertex theorem: no
vertex, no triangle, no anomaly.

## The Gauge Ledger

| column | the massless sector | the massive sector |
|---|---|---|
| invariance | present | absent |
| vertex | none | none |
| polarisations | two | three |
| longitudinal mode | none | the mass's direction |
| BRST | trivial | absent |
| anomaly | zero | zero |

The ledger is the case's symmetry content. The massless sector keeps the invariance and loses the vertex; the massive
sector loses both and keeps the mass.

## The Case Tree

The gauge structure is one branch of the case tree, and its position is fixed by the mass.

**The parent.** The display's gauge structure is the local symmetry with the vertices; the free layer's is the same
symmetry without the vertices.

**The children.** The massless leaves (Maxwell, the gluons) keep the invariance; the massive leaves (Proca, the $Z$)
lose it. The Dirac and Klein–Gordon leaves have no gauge structure of their own; they carry the labels.

**The siblings.** The interacting cases have the vertex and the anomaly; the free case has neither. The difference is
the vertex.

## The Radius

The gauge structure's radius is the vertex.

**Inside the radius.** The invariance of the massless sector, the polarisation count and the mass of the massive
sector. These are exact.

**Outside the radius.** The vertex, the anomaly, the BRST cohomology of an interacting theory and the gauge boson's
self-energy. These need a vertex.

**The boundary.** The boundary is the vertex. A statement that needs a vertex is outside; a statement about the
kinetic term is inside.

## Five Checks

**The massless check.** The photon and gluon densities are gauge invariant. The check is the transformation.

**The massive check.** The Proca mass breaks the invariance. The check is the transformed mass term.

**The Stueckelberg check.** The massive density can be rewritten as a gauge theory with a Stueckelberg field. The check
is the rewriting.

**The anomaly check.** The triangle diagram is absent, so the anomaly is zero. The check is the diagram.

**The BRST check.** The massless BRST is nilpotent and trivial; the massive one is absent. The check is the
transformation.

## The Unused Invariance

The massless sector's invariance is present and unused, and the phrase is precise. The invariance acts on the vector;
it does not act on a matter current, because the current is deleted. The invariance is therefore a symmetry of the
density with no charged object to transform.

The unused invariance is still an invariance. It removes the longitudinal polarisation, and it makes the photon and
gluon have two polarisations. The removal is the invariance's only effect in the free layer.

## The Gauge Ledger, Read

The gauge ledger has two rows and one column of zeros. The two rows are the massless and the massive sectors; the
zero column is the vertex. The ledger is the case's symmetry content, and it is the same content as the Fields rung's
polarisation count.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the BRST grading, and the projection read is the ghost number.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The free layer's gauge structure is the massless sector's invariance, present and unused, and the massive sector's
absence, present and exact. The Stueckelberg form rewrites the massive vector as a gauge theory with an extra scalar;
the BRST is trivial; the anomaly is zero. The vertex is the one object the structure lacks.

## Summary of Notation

| symbol | meaning |
|---|---|
| $A_{\imath}$ | the massless vector |
| $W_{\pm,\imath},Z_{\imath}$ | the massive vectors |
| $\alpha$ | the gauge parameter |
| $\pi$ | the Stueckelberg field |
| $s$ | the BRST operator |
| $\mathcal A$ | the anomaly |

## Further Reading

- Steven Weinberg, *The Quantum Theory of Fields*, vol. II (Cambridge University Press, 1996), for the Stueckelberg form and the massive vector.
- Carlo Becchi, Alain Rouet and Raymond Stora, “Renormalization of Gauge Theories,” *Annals of Physics* 98 (1976), for the BRST symmetry.
- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the anomaly and the triangle diagram.
- The internal note *Reducing the Complete Standard Model Density to Its Cases*, for the free-layer gauge content.
