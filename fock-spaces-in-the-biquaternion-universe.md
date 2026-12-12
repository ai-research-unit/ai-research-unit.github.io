# __Fock Spaces in the Biquaternion Universe: One Native Fermionic Mode, Imported Field Spaces, and a Declared Axis__

## Introduction

**The result, first.** The corpus contains exactly one Fock space that is native to the algebra — the Fock space of a single fermionic mode — and it is finite. $\mathbb{B}\cong M_2(\mathbb{C})$ is, exactly, the operator algebra of one fermionic mode: the ladder is a pair of nilpotent elements, the vacuum and the number operator are two complementary minimal idempotents, and the parity is the axis itself. The state space of that mode is the two-dimensional fundamental module $\mathbb{C}^2$; a module is not a subset of the algebra that acts on it. The carrier on which the module is read, $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},+}$, is a subalgebra, with a degenerate product. Every other Fock space in the corpus — scalar, Dirac, Maxwell, Proca, coupled Maxwell–Dirac — is built as the symmetric or exterior algebra of a one-particle space, and none of them is an object of $\mathbb{B}$.

**What this article is.** A map, not a construction. The corpus's Fock material sits in the ladder's articles and in the uses built on them, and each states its piece against its own parents. This article states the pieces once, in one notation, and gives the reading order: the standard construction, the reason the biquaternion question is sharp, the algebraic setting, the one-mode core, the axis doctrine, the imported field spaces, the bosonic obstruction, the gradings and the vacuum, the GNS route, the uses, the map of the corpus, and the ledger of what is established, imported and open. Every statement is proved here, recomputed here, or attributed to the article that owns it.

**Depends on.** The maths articles *The Particular Spatial Direction: From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences* and *The Peirce Basis of the Biquaternion Algebra*; the physics articles *The Biquaternion Vacuum as a Minimal Idempotent*, *Fock Space and Creation/Annihilation Operators in Biquaternionic Form*, *The Grading, Fermion Parity and the Two Sectors*, and *The Hermitian GNS Construction*. The survey is self-contained in the weak sense: every identity it relies on is stated in full below, and all of them are recomputed in the algebra's own coordinates.

**The strongest objection.** If the field Fock spaces are imported, the word biquaternion adds nothing. The objection is right about the construction and wrong about the input. The algebra supplies the one-particle module, the one mode, the vacuum, the parity and the one-mode canonical group. It supplies neither the infinite tensor algebra, nor the canonical brackets, nor the quotient that removes the unphysical photon states. The corpus records both halves, and the split is the subject of this survey.

**The second objection, and the one that costs most.** The algebra is isotropic, so the axis of a ladder is a convention, and any choice is as good as any other. The premise is true: a rotation of the algebra carries one unit pure element to any other, and every identity below survives it. The conclusion does not follow. Isotropy says the algebra selects no direction; it does not say the physics selects none. A Stern–Gerlach magnet has an axis, a beam has a momentum, a condensate has an order parameter. And a convention that is not written is not a convention but an unmarked datum: a reader cannot rotate a page that does not say what it is written against. So the axis is declared, in one sentence, with the reason for it.

**The order.** The standard construction is fixed first. The reason the question is sharp follows. The algebraic setting comes next, then the one-mode core with its four subsections. The axis doctrine follows, then the imported field spaces, the bosonic obstruction, the gradings and the vacuum, the GNS route, the uses, the map of the corpus, and the ledger.

## The Standard Construction, Fixed Once

A one-particle space $\mathcal H_1$ is a complex vector space with a Hermitian form, positive definite in the standard case; for a field it is the space of positive-frequency solutions of the one-particle equation. The **Fock space** is the direct sum of the tensor powers of $\mathcal H_1$, projected onto the symmetry type selected by the statistics:

$$
\mathcal F=\bigoplus_{n\ge0}\bigl(\mathcal H_1^{\otimes n}\bigr)_{\pm},
$$

with the antisymmetric projection for fermions and the symmetric projection for bosons. The vacuum $|0\rangle$ spans the $n=0$ term, which is one-dimensional. The **creation and annihilation operators** raise and lower the degree, with the canonical brackets

$$
\{a_{\mathrm{fop},i},a_{\mathrm{fop},j}^{\dagger}\}=\delta_{ij},
\qquad
[a_{\mathrm{fop},i},a_{\mathrm{fop},j}^{\dagger}]=\delta_{ij},
$$

for fermions and bosons respectively, all other brackets vanishing. The **number operator** is

$$
N=\sum_i a_{\mathrm{fop},i}^{\dagger}a_{\mathrm{fop},i},
$$

with $[N,a_{\mathrm{fop},i}^{\dagger}]=+a_{\mathrm{fop},i}^{\dagger}$ and $[N,a_{\mathrm{fop},i}]=-a_{\mathrm{fop},i}$ in both cases. The occupation basis $|n_1,n_2,\dots\rangle$ diagonalizes $N$. The fermionic occupations are restricted to $n_i\in\{0,1\}$ because $(a_{\mathrm{fop},i}^{\dagger})^2=0$, which is Pauli exclusion written as an algebraic identity.

**Two features govern everything below.** First, the statistics is carried by the bracket and not by the Fock space: the symmetric and antisymmetric projections are consequences of the commutator or the anticommutator. Second, the operator algebra is generated by the modes, and the Fock space is a *module* for that algebra. Both facts are standard. The second is what makes the biquaternion question sharp, because $\mathbb{B}$ is finite-dimensional and the algebra generated by the modes of a field is not.

## Why the Question Is Sharp

**Two dimensions, and they cannot be the same object.** The algebra is four-dimensional over $\mathbb{C}$. The Fock space of a field is infinite-dimensional. So "the biquaternion Fock space" cannot name one object; it must name a construction that starts from the algebra and leaves it.

**The one module the algebra has.** $\mathbb{B}\cong M_2(\mathbb{C})$ has, up to equivalence, one nontrivial irreducible module: the two-dimensional complex **spinor module**, on which the algebra acts by matrix multiplication. The isomorphism $\mathbb{B}\cong\mathrm{End}(\mathbb{C}^2)$ is the statement that the algebra is the endomorphism algebra of that module. Every one-particle space in the corpus is built from this module, from a polarisation space, or from both.

**Three uses of the name, and a fourth that is not a space.** They must be separated before anything is compared.

| use | object | home |
|---|---|---|
| the one-mode Fock space | the two-dimensional module $\mathbb{C}^2$ | native: the module of $\mathbb{B}$ |
| the field Fock space | $\bigoplus_n(\mathcal H_1^{\otimes n})_\pm$, infinite-dimensional | built on the module, outside $\mathbb{B}$ |
| the Fock representation | the irreducible representation of the canonical algebra with a vacuum and positive energy | on the mode algebra, infinite-dimensional |
| the Gibbs trace | $\mathrm{Tr}\,e^{-H/T}$ over a field Fock space | not a space at all |

The three constructions are related by construction and not by identity, and the fourth is not a space at all. A computation that substitutes one for another is answering a different question, and the substitution is the commonest error in reading this literature.

## The Algebraic Setting

**The algebra and its coordinates.** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t=1$ and $\vec e_x,\vec e_y,\vec e_z$, where $\vec e_{\imath}^2=-e_t$ and $\vec e_x\vec e_y=\vec e_z$ cyclically. The central $i$ commutes with the quaternion units and satisfies $i^2=-1$. An element is eight real numbers, a product is quaternion multiplication on the two halves, and the trace of the scalar part is written $\mathrm{Sc}$. The conjugation is the antilinear map

$$
\overline{a+\sum_k a_k\vec e_k}=\bar a-\sum_k\bar a_k\vec e_k,
\qquad
\bar i=-i,
$$

so $\overline{\vec e_k}=-\vec e_k$ and $\overline{i\vec e_k}=i\vec e_k$. The Hermitian conjugation is written ${}^{*}$, and the two sectors are its eigenspaces: $\mathbb{B}_{\Psi}$ for $+1$, the informational sector, and $\mathbb{B}_{\Phi}$ for $-1$, the material sector.

**The isomorphism, stated as one.** $\mathbb{B}\cong\mathrm{Cl}(2)\cong M_2(\mathbb{C})$, with $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$ and $\mathsf M_2(i)=iI_2$. The relation is an isomorphism of algebras and not an arithmetic match of dimensions. It is this isomorphism that makes the one-mode identification below exact rather than suggestive.

**Idempotents and corners.** For a unit pure element $\vec u$ — a real unit vector written in the quaternion units — the element

$$
\tilde\Pi_{\mathrm{id},\pm}=\tfrac12\bigl(e_t\pm i\vec u\bigr)
$$

is a Hermitian idempotent: $\tilde\Pi_{\mathrm{id},\pm}^2=\tilde\Pi_{\mathrm{id},\pm}$, $\tilde\Pi_{\mathrm{id},\pm}^{*}=\tilde\Pi_{\mathrm{id},\pm}$, $\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},-}=0$, and $\tilde\Pi_{\mathrm{id},+}+\tilde\Pi_{\mathrm{id},-}=e_t$. The two are the diagonal projectors of the Peirce decomposition, and the four corners $\mathbb{B}_{\varsigma\varsigma'}=\tilde\Pi_{\mathrm{id},\varsigma}\mathbb{B}\tilde\Pi_{\mathrm{id},\varsigma'}$ are each one-dimensional over $\mathbb{C}$. That count is used twice below: for the carrier and for the bosonic obstruction.

## The One-Mode Core

### The Algebra Is the Whole One-Mode Operator Algebra

A fermionic mode is a pair $a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}$ satisfying

$$
\{a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}\}=e_t,
\qquad
(a_{\mathrm{fop}})^2=0,
\qquad
(a_{\mathrm{fop}}^{\dagger})^2=0.
$$

By nilpotence the only monomials are $e_t$, $a_{\mathrm{fop}}$, $a_{\mathrm{fop}}^{\dagger}$ and $a_{\mathrm{fop}}^{\dagger}a_{\mathrm{fop}}$. A nonzero realization therefore generates a four-dimensional simple algebra, which is $M_2(\mathbb{C})$, and $\dim_{\mathbb C}\mathbb{B}=4$. So the one-mode algebra is all of $\mathbb{B}$, up to automorphism. Conversely, $m$ independent modes generate $\mathrm{Cl}(2m)\cong M_{2^m}(\mathbb{C})$, of complex dimension $4^{m}$, which leaves the algebra at $m=1$.

### The Ladder at a Declared Axis

The axis is one real unit pure element $\vec u_{\mathrm r}$, supplied by the situation, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ such that $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. The axis is the direction; the ordered pair is the orientation bit. In these terms the ladder is

$$
\vec\Pi_{\mathrm{nil},+}=\tfrac12\bigl(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}\bigr),
\qquad
\vec\Pi_{\mathrm{nil},-}=\tfrac12\bigl(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2}\bigr),
$$

with signs and no coordinates in the subscripts: $\vec\Pi_{\mathrm{nil},+}$ is the annihilator and $\vec\Pi_{\mathrm{nil},-}$ the creator. Direct computation gives

$$
\vec\Pi_{\mathrm{nil},+}^{2}=0,
\qquad
\vec\Pi_{\mathrm{nil},-}^{2}=0,
\qquad
\{\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}\}=e_t,
\qquad
[\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}]=i\vec u_{\mathrm r},
$$

and the two products are the two rungs,

$$
\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},+},
\qquad
\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},-},
$$

so that $\tilde\Pi_{\mathrm{id},-}=\tfrac12(e_t-i\vec u_{\mathrm r})$ is the number operator, an idempotent with spectrum $\{0,1\}$, and $\tilde\Pi_{\mathrm{id},+}$ is the vacuum projector. The star exchanges the pair, $\vec\Pi_{\mathrm{nil},\pm}^{*}=\vec\Pi_{\mathrm{nil},\mp}$, which is why the creator is the adjoint of the annihilator at the declared axis. The commutator is $i\vec u_{\mathrm r}$ and not $e_t$: read as a bosonic truncation the pair fails, and that reading is correct. Asked the fermionic question, the same pair answers exactly.

**The parity.** The parity is the difference of the two rungs,

$$
(-1)^F=\tilde\Pi_{\mathrm{id},+}-\tilde\Pi_{\mathrm{id},-}=i\vec u_{\mathrm r},
$$

which is Hermitian, lies in $\mathbb{B}_{\Psi}$, squares to $e_t$ because $(i\vec u_{\mathrm r})^2=i^2\vec u_{\mathrm r}^{\,2}=(-1)(-e_t)=e_t$, and conjugates each ladder element to its negative:

$$
(-1)^F\vec\Pi_{\mathrm{nil},\pm}(-1)^F=-\vec\Pi_{\mathrm{nil},\pm}.
$$

The parity is the axis. That is not a coincidence of notation: the two rungs are the spectral projectors of the axis element, so the operator that measures fermion parity is the direction the mode was prepared on.

**The reason clause.** What selects $\vec u_{\mathrm r}$ is never the algebra; it is the problem. Three selectors cover the corpus: the analysing apparatus (a Stern–Gerlach magnet, a polariser), for which the axis is the analyser direction; the state itself, for which the axis is the Bloch vector of a rank-one projector; and the momentum of a beam or of a mode of definite momentum, for which helicity is the projection on $\vec p/|\vec p|$. A fourth case, the boost axis $\vec u_{\mathrm b}$ of a thermal or moving frame, uses its own letter; a fifth, a background field or a lattice direction, uses $\vec u_{\mathrm r}$. The declaration is one sentence at the head of the section that uses the axis, in the fixed literal of §*The Axis Is a Datum of the Problem*.

### The State Space and Its Carrier

**The module.** The single-mode Fock space is $\mathbb{C}^2$, on which $\mathbb{B}=\mathrm{End}(\mathbb{C}^2)$ acts irreducibly. The vacuum and the occupied state are its two rays, with idempotents $\tilde\Pi_{\mathrm{id},+}$ and $\tilde\Pi_{\mathrm{id},-}$. The operator algebra is $\mathbb{B}$; the state space is the module. "The Fock space is in $\mathbb{B}$" can only mean that the operators lie in the algebra and the state space is its fundamental module.

**The carrier, which is a subalgebra.** The module is read on the left ideal

$$
S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},+}=\mathbb{C}\{\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},-}\},
$$

and $S_+$ is closed under the product, by the corner rule and the nilpotence:

$$
\tilde\Pi_{\mathrm{id},+}^{2}=\tilde\Pi_{\mathrm{id},+},
\qquad
\tilde\Pi_{\mathrm{id},+}\vec\Pi_{\mathrm{nil},-}=0,
\qquad
\vec\Pi_{\mathrm{nil},-}\tilde\Pi_{\mathrm{id},+}=\vec\Pi_{\mathrm{nil},-},
\qquad
\vec\Pi_{\mathrm{nil},-}^{2}=0.
$$

So it is a subalgebra. It has no unit, $e_t\notin S_+$; it has a right identity and not a left one, which is the content of the second and third lines. It is not closed under the star: $\vec\Pi_{\mathrm{nil},-}^{*}=\vec\Pi_{\mathrm{nil},+}\notin S_+$, since $\vec\Pi_{\mathrm{nil},+}\tilde\Pi_{\mathrm{id},+}=0$ while $\vec\Pi_{\mathrm{nil},+}\neq0$. Adjoining the annihilator returns the whole algebra, $e_t=\tilde\Pi_{\mathrm{id},+}+\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}$, and with the unit the truncation is gone.

**The one failure that matters.** As a vector space $S_+$ is two-dimensional, hence isomorphic to the one-mode Fock space $\Lambda^{\bullet}\mathbb{C}$. The isomorphism is not multiplicative: in the exterior algebra $1\wedge\varepsilon=\varepsilon$, while in $S_+$ the corresponding product is $\tilde\Pi_{\mathrm{id},+}\vec\Pi_{\mathrm{nil},-}=0$. **That single failure is the whole content of the phrase "a Fock space is not an algebra."** The correct statement is therefore not "the Fock space is not a subalgebra" — true of the module and false of the carrier — but *which object is meant*: the Fock space is the module $\mathbb{C}^2$; its carrier is a subalgebra with a degenerate product, no unit and no star; and the Fock degree is not the algebra's product.

### The Capacity: Two Counts That Are Not the Same Count

**The operator algebra's count.** The dimension argument, $4^{m}\le4\Rightarrow m\le1$, is a count on the operator algebra $\mathrm{Cl}(2m)$. It is exact and it settles the algebra.

**The state space's count.** The state space allows one more step before it fails. The one-mode state space is $S_+$, which fits. The **two**-mode Fock space $\Lambda^{\bullet}\mathbb{C}^{2}$ has complex dimension four, exactly $\dim_{\mathbb C}\mathbb{B}$, so dimension alone does not exclude it. What excludes it is structure: a four-dimensional subalgebra of $M_2(\mathbb{C})$ is $M_2(\mathbb{C})$, and the exterior algebra on two generators is not simple, so no algebra isomorphism can match them. The two are isomorphic as vector spaces and not as algebras.

**What the second count buys.** It locates the obstruction precisely: one mode fits as a state space, and two modes fail not by dimension but by non-simplicity. **Non-multiplicativity, not the dimension, is why a Fock space is never an algebra.** The dimension coincidence that does exist — $\dim_{\mathbb C}\mathbb{B}=4=\dim_{\mathbb C}\Lambda^{\bullet}\mathbb{C}^{2}$ — belongs to the two-mode state space, and it fails for the structural reason just given.

## The Axis Is a Datum of the Problem

**A count of a glyph is not a count of a defect.** The coordinate vector $\vec e_z$ plays four roles in the corpus, and only one of them is wrong.

| role | example | status |
|---|---|---|
| basis and product table | $\vec e_x\vec e_y=\vec e_z$; $e_t,\vec e_x,\vec e_y,\vec e_z$ in a notation table | legal: the algebra's own multiplication, no direction claimed |
| matrix model | $\mathsf M_2(i\vec e_z)=\sigma_3$, $\operatorname{diag}(1,-1)$ | legal as a display, and it must be marked as one |
| worked example | *take the axis $\vec u_{\mathrm r}=\vec e_z$* | legal only when labelled |
| axis of an idempotent, a ladder, a parity, a mode or a helicity frame | $\tilde\Pi_{\mathrm{id},+}=\tfrac12(e_t+i\vec e_z)$; $(-1)^F=i\vec e_z$ | **the defect class** |

**The test is the rotation, not the count.** Rotate the frame by a versor $s$ and conjugate, $X\mapsto sXs^{-1}$. That map is an automorphism: it preserves the product, the star and the trace. A sentence survives the rotation if it is still true and still the same sentence with the symbol carried along. Two consequences follow.

1. "$\sigma_3$ is diagonal" does not survive. After the rotation it is a different array in a different frame, and the page supplies no place to put the new name. That is a defect of a display.
2. $\tilde\Pi_{\mathrm{id},+}=\tfrac12(e_t+i\vec u_{\mathrm r})$ survives, and so does $(-1)^F=i\vec u_{\mathrm r}$. **The formula was never wrong; the name was.** The improvement is the promotion of the axis to the spine of the argument and the demotion of $\vec e_z$ to one labelled example.

**The labelled example.** Where a frame form is wanted, it is introduced by the fixed literal: *Take the axis $\vec u_{\mathrm r}=\vec e_z$, the third vector of the coordinate frame, with $\vec u_{\mathrm r1}=\vec e_x$ and $\vec u_{\mathrm r2}=\vec e_y$; nothing above depends on the choice, since a rotation of $\vec u_{\mathrm r}$ is an automorphism.* At that point, and only there, the ladder prints as $\tfrac12(i\vec e_x\mp\vec e_y)$ and the rungs as $\tfrac12(e_t\pm i\vec e_z)$.

**Why $\vec e_z$ is the most deceptive of the three coordinate vectors.** It is not worse algebraically — the three are one orbit — but it is worse editorially, because $\vec e_z$ is the vector of the display in which the algebra is usually computed, so it looks canonical. The display is a function of the frame, and the frame is a datum. That appearance is the defect.

**Why a parenthesis is not a fix.** The arbitrariness is usually noticed and then confined to a parenthesis: the ladder is said to be written at a direction chosen for convenience. A parenthesis admits the choice and leaves the reader unable to rotate, because the axis the convention was chosen against is still unnamed. The migration promoted the parenthesis into the head of every mode section: the axis is declared, the example is labelled, and the parity is $i\vec u_{\mathrm r}$. Measured on this tree, the axis glyph $\vec u_{\mathrm r}$ appears in $208$ of the $1087$ physics files, and this survey is the map of what that buys and what it cannot.

## The Field Spaces, Imported

**The construction is uniform and standard.** A one-particle space is built from the spinor module, from a polarisation space, or from a tensor product; the field Fock space is its symmetric or exterior algebra. The corpus contributes the carrier and the notation; the tensor algebra and the brackets are imported.

| carrier | one-particle space | statistic | physical modes | Fock algebra |
|---|---|---|---|---|
| real scalar | one mode per momentum, positive norm | Bose | one | symmetric |
| complex scalar | two real components, particle and antiparticle | Bose | one mode, two species | symmetric |
| Dirac | two-dimensional spinor module, plus the antiparticle copy | Fermi | two spin states, four species | exterior |
| Maxwell | four-dimensional polarisation space, indefinite form $\sigma_{\mathrm{met}}=(-1,+1,+1,+1)$ | Bose | two transverse after the quotient | symmetric, then Gupta–Bleuler |
| Proca | three-dimensional polarisation space | Bose | three | symmetric |
| Maxwell–Dirac | tensor product of the two spaces | both | two photon plus four fermion per species | tensor product |
| Faddeev–Popov ghost | free anticommuting scalar | Fermi | none as external states | measure record |

**Modes are not components, and species are not modes.** The promotion's free model has six on-shell modes — two photon, two fermion, two scalar — carried by ten real components. The arithmetic is $2+2+2$, and it is what survives the constraints and the free equations. The Dirac field's two modes carry four species because the negative-frequency branch becomes the antiparticle's creation operators.

**The Dirac case has no sea.** The one-particle space is the spinor module at each momentum, the many-particle space is its exterior algebra, and the vacuum is the state annihilated by every annihilator. Nothing is filled, because the antiparticle is a second branch of the one-particle space and not a hole in a filled one.

**The Maxwell case is indefinite before the quotient.** The symmetric algebra on all four polarisations has indefinite norm; the subsidiary condition selects a positive-semidefinite subspace; on the quotient by its zero-norm states the inner product is positive definite and carries exactly two transverse polarisations. The two is a consequence of the local symmetry, not of the number of components of the potential. The Proca field's third, longitudinal polarisation is physical because the mass removes the gauge redundancy.

**The coupled system and the ghosts.** The photon's and the fermion's modes act on one Fock space, the tensor product of the two factors, and the interaction couples the factors without changing either. The abelian ghost decouples: its equation is free, its correlators are trivial, and it is never an external state. In a non-abelian theory the ghost propagates inside loops only.

## The Bosonic Obstruction, in Two Proofs

**A bosonic mode would need**

$$
[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=e_t.
$$

**The trace proof.** A canonical commutator would have to be central, $[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=c\,e_t$. But the scalar part of every commutator vanishes, since $\mathrm{Sc}([X,Y])=\mathrm{Sc}(XY)-\mathrm{Sc}(YX)=0$; and $2\,\mathrm{Sc}(e_t)=2$. Hence

$$
0=2\,\mathrm{Sc}\bigl([a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]\bigr)=2c,
$$

so $c=0$. The centre of $M_2(\mathbb{C})$ is the complex span of $e_t$, so there is no other candidate. The obstruction is not a detail of $\mathbb{B}$: no finite-dimensional algebra admits a Heisenberg pair.

**The Peirce proof.** The four corners $\mathbb{B}_{\varsigma\varsigma'}$ sum to a four-dimensional algebra over $\mathbb{C}$, so each corner is one-dimensional. A corner of dimension one holds one rung. A ladder that climbs needs a corner of unbounded dimension, and the algebra has none. The same fact, read from the corner rule instead of from a trace identity, and it ties the obstruction to the structure that also caps the fermionic ladder at one rung.

**The two statistics side by side.**

| | fermionic | bosonic |
|---|---|---|
| canonical bracket | $\{a,a^{\dagger}\}=e_t$ | $[a,a^{\dagger}]=e_t$ |
| realizable in $\mathbb{B}$ | yes, exactly one mode | no, not one mode |
| mode operator algebra | $\mathrm{Cl}(2)\cong M_2(\mathbb{C})=\mathbb{B}$ | Weyl algebra, infinite-dimensional |
| single-mode Fock space | the module $\mathbb{C}^2$ | $\ell^2(\mathbb{N})$ |
| field Fock space | exterior algebra of the one-particle space | symmetric algebra of the one-particle space |
| number operator | idempotent for one mode, spectrum $\{0,1\}$ | unbounded spectrum, not in $\mathbb{B}$ |
| what $\mathbb{B}$ supplies | the whole one-mode algebra | the carrier, and no ladder |

The asymmetry is not a preference for fermions. It is the finite dimension of the algebra, acting once through a dimension count and once through a trace identity.

## Three Gradings, the Vacuum, and the Field Parity

**Three structures carry the word, and they are not the same.**

| grading | operator | what it grades | where it lives |
|---|---|---|---|
| number | $N$ | non-negative particle number | the Fock space, never the algebra |
| parity | $(-1)^F$ | the operator algebra, into even and odd parts | the operator algebra |
| sector splitting | ${}^{*}$ | $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ as a real vector space | the algebra, and it grades only the symmetrized product |

**The sector splitting is not an associative grading.** The product of two Hermitian elements need not be Hermitian; the smallest counterexample is $(i\vec e_x)(i\vec e_y)=i^2\vec e_x\vec e_y=-\vec e_z\in\mathbb{B}_{\Phi}$, a basis product and not a direction claim. What the splitting grades is the symmetrized product: the anticommutator of two Hermitian elements is Hermitian, of two anti-Hermitian elements is Hermitian, and of one of each is anti-Hermitian. So the algebra is $\mathbb{Z}/2$-graded as a Jordan algebra and not as an associative one.

**The field parity is a product over modes, and the axis has to be written into it.** For one mode the parity is $i\vec u_{\mathrm r}$, an element of $\mathbb{B}$. For a field it is

$$
\Gamma(-I)=(-1)^{N_{\mathrm{fop}}}=\prod_{\mathrm{modes}}i\vec u_{\mathrm r,mode},
$$

one factor per mode, each at that mode's own axis, each in that mode's own tensor factor. For $m\ge2$ the product lives in $M_{2^{m}}$ and not in $\mathbb{B}$. The subscript and the axis are both load-bearing, and dropping either gives a wrong operator. Read as one glyph it gives $(i\vec e_z)^{2}=e_t$, the identity, which is $+1$ on every state, while the parity on the two-mode space is $\operatorname{diag}(1,-1,-1,1)$. Read with distinct axes as an algebra product it gives $(i\vec u_1)(i\vec u_2)=-\vec u_1\vec u_2$, a unit pure element, which is not the parity either. The parity of a field is external to the algebra, and this is the sharpest single place where a fixed axis deletes the physics.

**Three senses of vacuum.** The algebraic vacuum is the minimal idempotent $\tilde\Pi_{\mathrm{id},+}$. The state is the same element read as a density matrix through the pairing $\omega(\tilde Q)=2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},+}\tilde Q)$. The vector is the cyclic vector of the GNS representation, the class of $e_t$ in $\mathbb{B}\tilde\Pi_{\mathrm{id},+}$. The field vacuum is none of these: it is a state on the infinite-dimensional mode algebra, and $\mathbb{B}$ enters through the one-mode truncation only.

**The vacuum carries a direction, and the direction is part of the state's definition.** A pure state is a rank-one projector; the family of such projectors is the two-sphere $S^2$, the Bloch sphere of the state space; the axis of the idempotent *is* the state's Bloch vector. So the vacuum carries a direction as part of its definition. What the algebra does not do is single out one point of the sphere. Each state carries one, and the page declares which.

## The GNS Route

**A state is a positive normalized functional, and the GNS construction turns it back into a representation.** For a state $\omega$ on an algebra $\mathcal A$ it builds a Hilbert space $\mathcal H_\omega$, a representation $\pi_\omega$ and a cyclic vector $\Omega_\omega$ with

$$
\omega(\tilde Q_3)=\bigl\langle\Omega_\omega\bigr|\pi_\omega(\tilde Q_3)\bigl|\Omega_\omega\bigr\rangle .
$$

**The construction is explicit for $\mathbb{B}$.** For a density matrix $\tilde\varrho_{\Psi}\in\mathbb{B}_{\Psi}$ with $2\,\mathrm{Sc}(\tilde\varrho_{\Psi})=1$ the GNS space is the quotient of $\mathbb{B}$ by the radical of the form, and the representation is left multiplication:

$$
\mathcal H_{\tilde\varrho_{\Psi}}=\mathbb{B}\big/\mathcal N_{\tilde\varrho_{\Psi}},
\qquad
\langle\tilde Q_3,\tilde Q_1\rangle_{\tilde\varrho_{\Psi}}
=2\,\mathrm{Sc}\bigl(\tilde\varrho_{\Psi}\tilde Q_3^{*}\tilde Q_1\bigr).
$$

Its dimension is fixed by the rank of the state: $\dim_{\mathbb C}\mathcal H_{\tilde\varrho_{\Psi}}=2\,\mathrm{rank}\,\tilde\varrho_{\Psi}$. For a pure state the dimension is two and the GNS space is the carrier $S_+$, which is the one-particle module; the representation is irreducible. For a full-rank state the dimension is four and the representation is the regular one, reducible. The jump is exactly on the pure boundary, and it is the same two-versus-four that the capacity count turns on.

**The sign of the left action.** Because the representation multiplies on the left, it inherits the double cover: the rotor that returns a frame after a full turn is $-e_t$ on a state multiplied on the left, so a frame returns after $2\pi$ and a one-mode state after $4\pi$. A right action would not show this, and that is why the left action is the one the corpus uses.

**The Fock representation is the GNS representation of the vacuum.** For the vacuum state the GNS space is two-dimensional and native. For a field it is infinite-dimensional and imported, because the state lives on the CAR or CCR algebra generated by the modes and $\mathbb{B}$ enters only through the truncation. The one-mode GNS space is therefore not a model of the field GNS space; it is its first rung.

## The Uses

### The Asymptotic Space

The S-matrix and the LSZ reduction are written on the field Fock space: the external legs are one-particle states labelled by on-shell momenta and by the internal spin label, and neither the operator nor the reduction theorem is an element of $\mathbb{B}$. The one-mode shadow is exact, and it is the only part the algebra owns: the S-matrix of a single fermionic mode is star-unitary, $\tilde{\mathcal S}_{\Psi}\tilde{\mathcal S}_{\Psi}^{*}=e_t$, with $Z=1$ exactly, because a truncated space has no continuum to renormalize into. The algebra supplies the mass-shell symbol, the plane waves and the spin amplitudes. It does not supply the reduction.

### The Thermal Trace

The thermal state is the Gibbs trace over the promoted Fock space, $Z=\mathrm{Tr}\,e^{-H/T}$, and every thermal expectation is $\mathrm{Tr}(\rho\,\mathcal O)$ over the same space. The two statistics enter through the trace's basis, the bosonic modes counting with $+$ and the fermionic ones with $-$. The space knows the spin, because the spin label is in the mode set, and the closure does not price it: there is no spin potential conjugate to the polarisation. The gap is not an artefact of the classical description; it survives the quantisation that supplies the label.

### The Classical Collapse

The classical limit removes the commutator and with it the tower. The mode amplitudes become $c$-numbers, the commutator vanishes, and the Fock space becomes a single representation in which every mode has a definite amplitude: one history in place of a superposition of occupations. The two-point function splits,

$$
G_2=\tfrac12\langle\{\xi(x),\xi(y)\}\rangle+\tfrac12\langle[\xi(x),\xi(y)]\rangle,
$$

and the corner deletes the second term, the antisymmetric commutator function. What survives is the symmetric Hadamard part, whose source-response piece is the Green's function of the classical equation. That is why a propagator can be read on both sides of the corner and a cross section cannot: a propagator is an inverse, and an inverse does not need an amplitude; a cross section is a squared overlap, and the overlap has gone with the algebra. The collapse is not decoherence. Decoherence selects one branch and leaves the others as environment; the corner removes the others, because it removes the algebra that made them distinct.

### The One-Mode Bogoliubov Group

Bogoliubov transformations are the canonical transformations that mix creation and annihilation operators and change the vacuum. For $n$ modes the group is $O(2n)$ on the Majorana operators, the Fock-structure-preserving subgroup is $\mathrm{U}(n)$, and the squeezing directions are the coset $O(2n)/\mathrm{U}(n)$, of dimension $n(n-1)$.

Inside $\mathbb{B}$ the one-mode group is

$$
O(2)=\mathrm{U}(1)\rtimes\mathbb{Z}_2,
$$

with $\mathrm{U}(1)$ the phases and $\mathbb{Z}_2$ the particle–hole exchange. The preserving subgroup is $\mathrm{U}(1)$ alone, so the coset $O(2)/\mathrm{U}(1)$ is the two-point set of the identity and the exchange, of dimension zero. There is no continuous one-mode squeezing inside the algebra. A squeezing with continuously variable parameter needs two modes, and the algebra holds one. The bosonic case is transcribed with $Sp(2n,\mathbb{R})$ in place of $O(2n)$, and the coset $Sp(2n,\mathbb{R})/\mathrm{U}(n)$ has dimension $n(n+1)$; the algebra supplies no bosonic ladder, so that case is imported. The thermal Bogoliubov transformation is where the Unruh and Hawking states enter, and the failure of unitary implementability in the field case is what gives those states their thermal character.

## The Map of the Corpus

**One row per article, in reading order.** The slot column is the role the article plays in the promotion: the basis, the postulate's ledger, the state, the ladder, the state space, the uses.

| # | article | contributes | slot |
|---|---|---|---|
| 1 | [The Mode Expansion](articles_physics/the-mode-expansion-peter-weyl-the-fourier-transform-and-the-character-expansion.html) | the plane-wave basis the mode algebra is written in | the basis |
| 2 | [The Lagrangian and the Second Quantisation](articles_physics/the-lagrangian-and-the-second-quantisation.html) | the four steps of a second quantisation, and which of them the corpus performs | the postulate's ledger |
| 3 | [The Quantisation Hub](articles_physics/the-quantisation-hub-the-sixteen-articles-that-import-the-promotion.html) | the index of the sixteen | the index |
| 4 | [The Biquaternion Vacuum as a Minimal Idempotent](articles_physics/the-biquaternion-vacuum-as-a-minimal-idempotent.html) | the vacuum as a zero divisor, the minimal ideal as the module, the vacuum manifold | the state |
| 5 | [Fock Space and Creation/Annihilation Operators](articles_physics/fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html) | the one-particle spaces, the field expansions, the one mode inside the algebra, the carrier, the two counts | the ladder |
| 6 | [The Grading, Fermion Parity and the Two Sectors](articles_physics/the-grading-fermion-parity-and-the-two-sectors-in-biquaternionic-form.html) | the ambient Clifford algebra, the parity, the twist, the many-mode product | the ladder |
| 7 | [The Superalgebra Reading and the Odd Extension](articles_physics/the-superalgebra-reading-and-the-odd-extension-in-biquaternionic-form.html) | the graded bracket, the adjoint up to the parity sign, the supercharge | the ladder |
| 8 | [The Hermitian GNS Construction](articles_physics/the-hermitian-gns-construction-in-the-biquaternion-framework.html) | the state-to-representation route, the rank-two dimension law, the modular structure | the state space |
| 9 | [Bogoliubov Transformations](articles_physics/bogoliubov-transformations-in-biquaternionic-form.html) | the one-mode group inside the algebra, the many-mode coset, the thermal connection | the ladder |
| 10 | [The Reeh–Schlieder Theorem](articles_physics/the-reeh-schlieder-theorem-under-the-biquaternion-framework.html) | cyclicity and separating vectors, the finite model of the hypothesis | the state space |
| 11 | [The Functional Integral](articles_physics/the-functional-integral-in-biquaternionic-form.html) | the measure, the Gaussian evaluation, the sector factorisation | the uses |
| 12 | [The Spin–Statistics Theorem](articles_physics/the-spin-statistics-theorem-in-biquaternionic-form.html) | the sign of the two-$\pi$ rotation as the engine, the two classes the algebra hosts, and what is transcribed rather than derived | the ladder |
| 13 | [The Promotion of the Free Fields](articles_physics/the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html) | the six canonical quantisations and the two statistics | upstream of all rows |
| 14 | [The Promotion of the Coupled Maxwell–Dirac System](articles_physics/the-promotion-of-the-coupled-maxwell-dirac-system-one-substitution-two-statistics-and-the-fock-space.html) | the tensor-product space and the six on-shell modes | downstream of row 5 |
| 15 | [The Fock Space of Electrodynamics](articles_physics/the-fock-space-of-electrodynamics-two-statistics-and-two-transverse-polarisations.html) | the indefinite space and the Gupta–Bleuler quotient | downstream of row 5 |
| 16 | [The Electrodynamic Thermodynamics](articles_physics/the-electrodynamic-thermodynamics-the-photon-gas-the-pair-plasma-and-the-fock-space-trace.html) | the Gibbs trace, the photon gas, the pair plasma | downstream of row 5 |
| 17 | [The Collapse of the Fock Space](articles_physics/the-collapse-of-the-fock-space-one-history-in-place-of-a-superposition.html) | the classical corner and the split two-point function | downstream of row 5 |
| 18 | [The S-Matrix](articles_physics/the-s-matrix-in-biquaternionic-form.html) and [The LSZ Reduction Formula](articles_physics/the-lsz-reduction-formula-in-biquaternionic-form.html) | the asymptotic space and the one-mode shadow | downstream of row 5 |

**What the map shows.** The native objects sit in four rows. Row 4 gives the vacuum as an idempotent and the module as a minimal ideal. Row 5 gives the ladder, the carrier and the two counts. Row 6 gives the parity and its many-mode form. Row 8 gives the state-to-representation route and the rank-two law. Every other row imports: the basis, the bracket, the tensor algebra, the measure, the reduction. That distribution is the answer to the question this survey asks, and it is the reason the phrase "the biquaternion Fock space" has to be unpacked before it is used.

**The maths side of the map.** The axis doctrine is stated once, for its own sake, in [The Particular Spatial Direction](articles_maths/the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html), which carries the passage from one declared direction to the two bases and the four identities, and the corners are [The Peirce Basis of the Biquaternion Algebra](articles_maths/the-peirce-basis-of-the-biquaternion-algebra.html). The Fock articles cite both rather than re-derive them, and the field-level axis passage is [The Dirac Field in a Particular Spatial Direction](articles_physics/the-dirac-field-in-a-particular-spatial-direction.html).

## What Is Established, What Is Imported, What Is Open

**Established, and recomputed for this survey.** The list is the corpus's, in the corpus's names.

- The single fermionic mode is realized in $\mathbb{B}$ at a declared axis: $\vec\Pi_{\mathrm{nil},+}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2})$ and $\vec\Pi_{\mathrm{nil},-}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\{\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}\}=e_t$, are nilpotent, and give the rungs $\tilde\Pi_{\mathrm{id},\mp}$ as the two products.
- The number operator is the idempotent $\tilde\Pi_{\mathrm{id},-}=\tfrac12(e_t-i\vec u_{\mathrm r})$, with spectrum $\{0,1\}$; the vacuum projector is its complement.
- Fermion parity for one mode is the Hermitian involution $(-1)^F=\tilde\Pi_{\mathrm{id},+}-\tilde\Pi_{\mathrm{id},-}=i\vec u_{\mathrm r}$, and conjugation by it is the $\mathbb{Z}/2$ grading.
- The state space is the module $\mathbb{C}^2$; the carrier $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},+}$ is a subalgebra with a degenerate product, no unit and no star; the Fock degree is not the algebra's product.
- The capacity is one mode: the operator algebra's count is $4^{m}\le4$, and the state space's count fails at two modes by non-simplicity and not by dimension.
- No bosonic mode exists in $\mathbb{B}$, by the vanishing scalar part of a commutator and by the one-dimensional corners.
- The one-mode vacuum is a minimal idempotent and a zero divisor; the vacuum manifold is $S^2$, the Bloch sphere; the axis of the idempotent is the state's Bloch vector.
- The GNS space of the vacuum state is two-dimensional and equals the carrier; the GNS space of a full-rank state is four-dimensional; the dimension law is $2\,\mathrm{rank}$.
- The field Fock spaces are symmetric or exterior algebras of one-particle spaces built from $\mathbb{B}$-modules and vector carriers.
- The one-mode Bogoliubov group is $O(2)$, with no continuous squeezing.

**Imported, and stated as such.** The Fock construction, the exterior and symmetric algebras, the Dirac and Maxwell mode algebras, Pauli exclusion as $(a_{\mathrm{fop}}^{\dagger})^2=0$, the charge $N_a-N_b$, the Gupta–Bleuler condition and the two transverse polarisations, the no-ghost theorem, normal ordering, the LSZ reduction, the S-matrix, the thermal trace, and the many-mode Bogoliubov theory. None of these is rederived by the corpus, and none depends on the biquaternion structure beyond the kinematic conventions.

**Open.** Each item names what would close it.

- **A native field-level construction.** No construction is exhibited that builds a field Fock space inside or from the algebra beyond the one-mode truncation. What would close it is a map from the algebra to the mode algebra of a field that is multiplicative on the physical degrees of freedom; the corpus has none.
- **Whether a dynamical principle selects a vacuum point.** The manifold is $S^2$ and every point is a legitimate vacuum. What would close it is a functional on the sphere with a unique minimum, derived and not postulated.
- **The interacting Fock space.** The corpus builds the free representation; the interacting algebra, the Haag–Ruelle scattering and the interacting vacuum are named as outside it. What would close it is a construction of the interacting vacuum in the framework's own terms.
- **The vacuum energy and its regularization.** Whether the algebra selects a normal-ordering constant is unstated, and no prediction distinguishes the framework from standard quantum field theory on this point.
- **Spin–statistics.** The framework does not derive it. The anticommutator is imposed and then checked, and the one-mode identification is a realization and not a derivation. The two-$\pi$ rotation supplies the sign, and the dichotomy is algebraic; the bracket pairing is a choice.
- **The many-mode parity as an algebra element.** It is not one: the product lives in $M_{2^{m}}$ for $m\ge2$. Whether some other structure attached to $\mathbb{B}$ represents it is open, and the product itself is not a candidate.

**Four statements the corpus has corrected, recorded here so that they do not return.**

1. *"The Fock space is not a subalgebra."* True of the module and false of the carrier. The Fock space is the module $\mathbb{C}^2$; the carrier $S_+$ is a subalgebra with a degenerate product, and the failure is multiplicativity, not closure.
2. *"The one-mode identification is a dimension coincidence."* It is an isomorphism, $\mathbb{B}\cong\mathrm{Cl}(2)\cong M_2(\mathbb{C})$. What is a coincidence of dimensions is the two-mode state space, $\dim\Lambda^{\bullet}\mathbb{C}^{2}=4=\dim_{\mathbb C}\mathbb{B}$, and it fails by non-simplicity.
3. *"The field parity is not in $\mathbb{B}$ by the dimension count."* It is a product over modes at their own axes, each factor in its own tensor factor. The dimension count is a consequence; the load-bearing fact is the tensor factor and the axis.
4. *"The vacuum direction is arbitrary, so $\vec e_z$ will do."* The algebra singles out no point of the sphere and each state carries one. A page that prints $\vec e_z$ has fixed the apparatus silently.

## Summary

The corpus contains one Fock space native to the algebra, and it is finite. $\mathbb{B}\cong M_2(\mathbb{C})$ is the whole one-mode operator algebra: the ladder is a pair of nilpotents at a declared axis $\vec u_{\mathrm r}$, the two rungs are the complementary minimal idempotents $\tfrac12(e_t\mp i\vec u_{\mathrm r})$, and the parity is the axis, $(-1)^F=i\vec u_{\mathrm r}$. The state space is the two-dimensional module $\mathbb{C}^2$; its carrier $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},+}$ is a subalgebra with a degenerate product, no unit and no star, and the Fock degree is not the algebra's product.

The capacity is one mode, in two counts. The operator algebra's count is $4^{m}\le4$; the state space's count passes at one mode and fails at two, where the dimension is right and the algebra is not, because the exterior algebra on two generators is not simple. No bosonic mode exists, by the vanishing scalar part of a commutator and by the one-dimensional corners; the Maxwell ladder is imported.

Every field Fock space is imported: the symmetric or exterior algebra of a one-particle space built from the spinor module or a polarisation space. The Maxwell space is indefinite until the quotient; the Dirac space has no sea; the coupled space is a tensor product. The parity of a field is a product over modes at their own axes and lives outside the algebra, and that is the sharpest place where a fixed axis deletes the physics.

The axis is a datum of the problem and not of the algebra. The algebra singles out no direction; the apparatus, the state and the beam do, and the page declares which. The uses — asymptotic space, thermal trace, classical collapse, Bogoliubov — are written on the field spaces, and the algebra's share of them is the one-mode truncation, exact where it applies and finite where it ends.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | quaternion basis, $\vec e_{\imath}^2=-e_t$, $\vec e_x\vec e_y=\vec e_z$ |
| $i$ | central scalar imaginary, $i^2=-1$, $\bar i=-i$ |
| $\mathbb{B}_{\Psi},\mathbb{B}_{\Phi}$ | informational (Hermitian) and material (anti-Hermitian) sectors |
| $\mathrm{Sc}$ | scalar part, the coefficient of $e_t$ |
| $\vec u_{\mathrm r}$ | declared real unit pure axis of a mode or a spin axis |
| $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ | ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$ |
| $\vec u_{\mathrm b}$ | boost axis of a thermal or moving frame |
| $\vec\Pi_{\mathrm{nil},\pm}$ | ladder at the declared axis, $\tfrac12(i\vec u_{\mathrm r1}\mp\vec u_{\mathrm r2})$ |
| $\tilde\Pi_{\mathrm{id},\pm}$ | the rungs, $\tfrac12(e_t\pm i\vec u_{\mathrm r})$ |
| $S_+$ | carrier $\mathbb{B}\tilde\Pi_{\mathrm{id},+}$ |
| $(-1)^F$ | parity, $i\vec u_{\mathrm r}$ for one mode, a product over modes for a field |
| $\mathcal H_1,\ \mathcal F$ | one-particle space, Fock space |
| $a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}$ | annihilation and creation operators |
| $N$ | number operator |
| $\mathsf M_2$ | the isomorphism $\mathbb{B}\to M_2(\mathbb{C})$, $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$ |
| $\sigma_{\mathrm{met}}$ | Maxwell polarisation metric, $(-1,+1,+1,+1)$ |
| $\mathcal H_{\mathrm{phys}}$ | Gupta–Bleuler quotient, the physical photon space |
| $\omega(\tilde Q)=2\,\mathrm{Sc}(\tilde\varrho\tilde Q)$ | Hermitian state functional |
| $\mathcal H_{\tilde\varrho}$ | GNS space of $\tilde\varrho$, of dimension $2\,\mathrm{rank}\,\tilde\varrho$ |
| $\Gamma(-I)$ | Fock-space representation of the field parity |
| $Z=\mathrm{Tr}\,e^{-H/T}$ | Gibbs partition function over a field Fock space |

## Further Reading

- V. A. Fock, "Konfigurationsraum und zweite Quantelung," *Zeitschrift für Physik* **75** (1932) 622–647, for the occupation-number formulation of the many-particle space.
- P. Jordan and E. Wigner, "Über das Paulische Äquivalenzverbot," *Zeitschrift für Physik* **47** (1928) 631–651, for anticommuting operators and exclusion as an algebraic identity.
- F. A. Berezin, *The Method of Second Quantization* (Academic Press, 1966), for the exterior and symmetric algebras as the two Fock spaces.
- O. Bratteli and D. W. Robinson, *Operator Algebras and Quantum Statistical Mechanics* 2 (Springer, 1997), for the CAR and CCR algebras, the Fock representations and the GNS construction.
- R. Haag, *Local Quantum Physics* (Springer, 2nd ed. 1996), for the field as an operator-valued distribution and the inequivalence of representations in the infinite-volume limit.
- M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the mode expansions, the canonical brackets and the number operators.
- P. Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for $\mathrm{Cl}(2m)$ and the isomorphism $\mathrm{Cl}(2)\cong M_2(\mathbb{C})$.
- Companion articles: [The Biquaternion Vacuum as a Minimal Idempotent](articles_physics/the-biquaternion-vacuum-as-a-minimal-idempotent.html); [Fock Space and Creation/Annihilation Operators](articles_physics/fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html); [The Grading, Fermion Parity and the Two Sectors](articles_physics/the-grading-fermion-parity-and-the-two-sectors-in-biquaternionic-form.html); [The Hermitian GNS Construction](articles_physics/the-hermitian-gns-construction-in-the-biquaternion-framework.html); [Bogoliubov Transformations](articles_physics/bogoliubov-transformations-in-biquaternionic-form.html); [The Spin–Statistics Theorem](articles_physics/the-spin-statistics-theorem-in-biquaternionic-form.html); [The Quantisation Hub](articles_physics/the-quantisation-hub-the-sixteen-articles-that-import-the-promotion.html); [The Particular Spatial Direction](articles_maths/the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html).
