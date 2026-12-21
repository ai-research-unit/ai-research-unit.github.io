# __The Dirac Pair and the Mass Term__

----> <a href="../articles_physics_simplified/the-dirac-pair-and-the-mass-term_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A single Weyl spinor is a spin-$\tfrac12$ field of one value. It cannot carry a mass, because a mass term pairs the field with a second field and a single spinor has no second field to pair with. The Dirac spinor is that second field added: the direct sum of the two inequivalent spinor representations, of complex dimension four, and the mass is the bilinear that couples the two halves.

This article states the two Weyl spinors and their actions, forms the Dirac pair, shows why the mass term couples the halves and why the coupling is a parity-respecting bilinear, fixes the value grading and its relation to helicity, and states the Majorana option and the sense in which it is a different pairing.

The article assumes *The Two Commuting Complex Triples* and *P, T and the Representation Labels* for the representation labels, *The $2\times2$ Matrix Model: Determinant and Trace, Two-to-One on the Group* for the algebra acting on a spinor, and the corpus's field articles for the equations. It does not restate the corpus's conventions for the spinor module, which are fixed in *The Spinor Module in Biquaternionic Form and Its Lorentz Action*; the corpus's fuller separation of the Dirac and Majorana pairings is given in *Antilinear Structure and the Two Kinds of Mass in Biquaternionic Form*.

## The Two Weyl Spinors

### The Two Inequivalent Representations

The two spinor representations of the Lorentz algebra are

$$
(\tfrac12,0)\ \text{and}\ (0,\tfrac12),
$$

both of complex dimension two, and they are **inequivalent**: no change of basis takes one to the other. They are conjugate to one another, so complex conjugation exchanges them, and that exchange is what parity does.

### The Two Actions

On the first, the generators act by left multiplication in the corpus's matrix model, $\vec e_{\imath}\mapsto-i\sigma_{\imath}$ for the rotations and $i\vec e_{\imath}\mapsto\sigma_{\imath}$ for the boosts, as *The Spinor Representation of the Lorentz Group in Biquaternionic Form* fixes them; multiplied by $\tfrac{i}{2}$ the same two read $\tfrac12\sigma_{\imath}$ and $\tfrac{i}{2}\sigma_{\imath}$, the normalisation in which the rotation generator is Hermitian and the boost generator carries the $i$. On the second the sign of the boost part is reversed relative to the rotation part. So the two spinors differ by the sign of the boost, which is the statement that they are conjugate representations and not equivalent ones. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

In the algebra, the first is the defining module $V_{1/2}=\mathbb{C}^{2}$ and the second is its conjugate $\overline{V_{1/2}}$. The algebra acts on the first by left multiplication, and the second is reached by complex conjugation. The corpus reserves the bar for complex conjugation and the star for the Hermitian conjugation built from it, and the exchange of the two values on the module is what the corpus calls charge conjugation there; this article keeps the names apart and writes "complex conjugation" when it means the bar.

### Why Two and Not One

A single Weyl spinor is a perfectly good representation. What it is not is a representation that contains its own conjugate, so a term pairing it with itself is not available without an extra structure. That is the whole reason the framework carries a **pair**: not because one spinor is insufficient to describe a massless particle, but because a mass needs two.

### The Corpus's Statement

The survey states the point in one sentence: the framework carries a Dirac pair rather than a single Weyl spinor, and the mass term couples the two values. This article is the working out of that sentence.

## The Dirac Spinor as a Pair

### The Direct Sum

$$
\Xi_{\mathrm{sp}}=\begin{pmatrix}\xi\\ \upsilon_{\mathrm{spr}}\end{pmatrix},
\qquad
\xi\in(\tfrac12,0),\quad \upsilon_{\mathrm{spr}}\in(0,\tfrac12),
$$

of complex dimension $2+2=4$. The direct sum is a representation, and it is the smallest representation that contains both values.

### The Algebra's Version

The Dirac spinor is also an element of the algebra itself:

$$
\mathbb{B}\cong M_2(\mathbb{C})\cong\mathbb{C}^{2}\otimes\mathbb{C}^{2*}\cong\mathbb{C}^{4},
$$

so the four complex dimensions of the algebra are the four of the Dirac spinor. In that reading $\xi$ is the column index and $\upsilon_{\mathrm{spr}}$ the row index, and the two values are the two tensor factors' transformations. That is why the algebra's regular representation is Dirac and not Weyl.

### The Matrix Realisation

This section is the article's one definitional display: it writes the $4\times4$ representatives of the basis operators, which is the only place the arrays are needed. In the chiral basis the four representatives, written $\mathbf{g}_{\imath}$ for the representative of $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$, are built from the two off-diagonal blocks,

$$
\mathbf{g}_{0}=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
\mathbf{g}_{\imath}=\begin{pmatrix}0&\sigma_{\imath}\\-\sigma_{\imath}&0\end{pmatrix},
$$

with the $2\times2$ blocks acting on the two spinors and $\sigma_{\imath}$ the Pauli pair that represents left multiplication by $\vec e_{\imath}$. The grading is an involution — $\Xi_{\mathrm{sp}}^{2}=1$ and $\{\Xi_{\mathrm{sp}},\mathbf{g}_{\imath}\}=0$ — so it splits the four-dimensional space into its two eigenspaces, and those two eigenspaces *are* the two halves. A basis assembled from them displays the grading as a diagonal sign pattern; that is what the chiral basis is, and it is the basis adapted to the pair, not a datum the algebra supplies. Everywhere else in the corpus the operators themselves are used and the arrays never appear.

### The Verification

The chiral algebra is checked directly: $\{\Xi_{\mathrm{sp}},\mathbf{g}_{\imath}\}=0$ for all four $\mu$, $\Xi_{\mathrm{sp}}^{2}=1$, and $\Xi_{\mathrm{sp}}$ is diagonal with eigenvalues $(-1,-1,+1,+1)$ — the upper block carrying $-1$ and the lower block $+1$ in the convention of this article. All three statements hold exactly in the $4\times4$ realisation.

## The Mass Term

### The Coupling

$$
m\,\Xi_{\mathrm{sp}}^{\dagger}\mathbf{g}_{0}\Xi_{\mathrm{sp}}
=m\bigl(\xi^{\dagger}\upsilon_{\mathrm{spr}}+\upsilon_{\mathrm{spr}}^{\dagger}\xi\bigr)
=2m\,\mathrm{Re}\bigl(\xi^{\dagger}\upsilon_{\mathrm{spr}}\bigr).
$$

The bilinear pairs the two values: it pairs $\xi$ with $\upsilon_{\mathrm{spr}}$ and $\upsilon_{\mathrm{spr}}$ with $\xi$, and it never pairs a half with itself. The verification: with $\xi=(1,0)$ and $\upsilon_{\mathrm{spr}}=(0.3+0.2i,0.5)$ the bilinear $\Xi_{\mathrm{sp}}^{\dagger}\mathbf{g}_{0}\Xi_{\mathrm{sp}}$ is $0.600000000$, and $2\mathrm{Re}(\xi^{\dagger}\upsilon_{\mathrm{spr}})$ is $0.600000000$.

So the mass is a **coupling** and not a self-energy, and the statement needs no array. The norm vanishes on each half — every element of a minimal ideal is a zero divisor, $N(\tilde\Xi_+)=0$ for $\tilde\Xi_+\in S_+$ and likewise for $S_-$ — and the polarisation identity

$$
N(\tilde\Xi_++\tilde\Xi_-)=2B(\tilde\Xi_+,\tilde\Xi_-)
$$

says that the norm of a general element is exactly the cross-term between the halves: the restriction of the form to either half is identically zero, in every basis, and all of the mass sits in the pairing. Read in the chiral display this is the empty diagonal block of $\Xi_{\mathrm{sp}}^{\dagger}\mathbf{g}_{0}$ — the reading, not the statement. Two checks, with $q_\pm\in\mathbb{C}$ and $\tilde\Xi_\pm=q_{\pm}P_\pm$: $N(q_{\pm}P_{\pm})=0$ exactly, and $N(\tilde\Xi_++\tilde\Xi_-)=2B(\tilde\Xi_+,\tilde\Xi_-)$ to $10^{-16}$, the value being carried by $q_+q_-$ alone.

### Why Parity Allows It

Parity exchanges the two values, so a bilinear that pairs them is parity-invariant, while a bilinear that paired one with itself would not be. That is the group-theoretic reason a Dirac mass is allowed: the term is a singlet of the full Lorentz group including parity, and it is built from one field of each value.

The converse is the reason a *single* Weyl spinor cannot have a Dirac mass: there is no second value in the field content to pair with, and the only available self-pairing is the antilinear one of the Majorana option.

### The Coupled Pair

The mass is the term that converts one value into the other: an equation for one value carries the other value on its right-hand side, and the coefficient is the same in both lines. The two values decouple exactly when that coefficient vanishes, which is the massless case.

The two first-order lines that express this, with the gradient acting on each half and the mass multiplying the other, are written in *The Free Dirac Equation in Biquaternionic Form*, where the coefficient is fixed. This article states the pairing, which is algebraic, and leaves the equation, which is dynamics, to the free layer.

### The Mass as a Coefficient

The mass is not a coupling constant in the usual sense but the *coefficient that ties the values*: a massless field's two values are independent, and a massive field's two values are locked to each other, with the coefficient fixed by the mass and by nothing else in the algebra. In the massless limit the coefficient vanishes and the two values decouple.

### What the Mass Is Not

It is not a deformation of either half and it is not a fifth component. It is a bilinear in the pair, and its value is empirical: the framework does not derive it, as the corpus's article on the two kinds of mass states plainly.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$. Here the two values are the two halves of the Dirac pair, and the display shows the mass sitting off the diagonal between them.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the equation above is an operator array and the mass is the off-diagonal entry that couples the two values. The pair's two halves are the two eigenspaces of $-iR_{\vec u_{\mathrm r}}$, and the mass entry is what couples them.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## The Value

### The Projectors

$$
P_{\pm}=\tfrac12\bigl(1\pm\Xi_{\mathrm{sp}}\bigr),
\qquad
P_{\pm}^{2}=P_{\pm},\quad P_{+}P_{-}=0,\quad P_{+}+P_{-}=1,
$$

and

$$
P_{+}\Xi_{\mathrm{sp}}=\begin{pmatrix}0\\ \upsilon_{\mathrm{spr}}\end{pmatrix},
\qquad
P_{-}\Xi_{\mathrm{sp}}=\begin{pmatrix}\xi\\ 0\end{pmatrix}
$$

in the convention above. The projectors are the eigenspace projectors of the chirality operator; $\pm1$ are its two eigenvalues, and the chirality is the side on which it multiplies.

### Chirality and Helicity

Chirality is a property of the representation; helicity is the projection of the spin on the momentum. For a **massless** particle they coincide, because the momentum is null and the little group's rotation is the same as the chirality's generator. For a **massive** particle they do not: a boost can overtake the spin, and the helicity flips while the chirality does not.

That is why the two words must not be used interchangeably, and why the block's statement "the mass couples the two values" is stronger than "the mass couples the two helicities".

### The Massless Limit

As $m\to0$ the two members of the pair decouple, and each half is separately a good field. So the Weyl spinors are the massless limit of the pair, and the pair is the massive completion. The limit is continuous in the equations and discontinuous in the particle content: a massless particle has one helicity, a massive one has two.

### The Particle Content

A Dirac field describes two spin states of a particle and two of its antiparticle, and the mass does not change that count. What the mass changes is the *identity* of the states: a massive particle's spin can be oriented either way about its momentum, while a massless one's cannot be flipped without changing its value. So the count of states is the same at every mass and the labels of the states are not.

## The Majorana Option

### The Antilinear Condition

A Majorana spinor is one that equals its own charge conjugate:

$$
\Xi_{\mathrm{sp}}=\Xi_{\mathrm{sp},c},
$$

which is a **reality condition** and therefore antilinear. It reduces the four complex components to four real ones, and it is available only when the conjugation is an involution on the field's space and commutes with the equation.

### What It Buys

With the condition imposed, the mass term becomes a self-pairing: the field is paired with its own conjugate, and no second field is needed. So a Majorana mass is possible for a single Weyl spinor, and that is the option the Dirac mass does not have.

The corpus's precise statement is that the **Dirac mass is linear** and pairs no field with its own conjugate, while the **Majorana mass is antilinear** and pairs a field with its own conjugate, and that the Majorana condition's reality space is four real dimensional and preserves the mass shell. So the Majorana option is physical and not a formal curiosity.

### Why Both Options Exist

Both exist because the algebra carries more than one conjugation. The linear one gives the Dirac pairing of two values; the antilinear ones give the self-pairing. Which one a given fermion uses is empirical — the neutrino is the case where the question is open — and the framework supplies the algebraic distinction without deciding the assignment.

That is the honest boundary, and the corpus draws it explicitly: the framework does not derive the masses and does not decide which kind a given fermion carries.

### The Caution

The corpus's article on the two kinds of mass records an algebra-level equation that uses the algebra's real structure as though it were a mass on the module, and it records that the equation fails on the dispersion relation. The lesson is that the two real structures live on different spaces: the algebra's and the module's. This article therefore states the Majorana condition as a condition on the module and does not import the algebra's involution into it.

## Where the Equation Goes

This article stops at the carrier and the coupling. The equation itself — the plane-wave solutions, the spin sums, the non-relativistic reduction and the interpretation of the four components — is *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit*, which takes the pair and the mass term proved here as its starting point. The division is deliberate: what is representation theory belongs here, and what is a computation with solutions belongs there.

## Summary

A Weyl spinor is a field of one value; the Dirac spinor is the direct sum of the two inequivalent spinor representations and is, in the algebra, the algebra itself as a four-dimensional complex space. The mass term is the pairing bilinear $m\Xi_{\mathrm{sp}}^{\dagger}\mathbf{g}_{0}\Xi_{\mathrm{sp}}=2m\mathrm{Re}(\xi^{\dagger}\upsilon_{\mathrm{spr}})$, verified to vanish on the diagonal and to pair the two halves, and it is parity-allowed because parity exchanges the halves. In the field equations the mass is the coefficient at which one chirality converts into the other, and the massless limit decouples the two. Chirality is the $\Xi_{\mathrm{sp}}$ eigenvalue and coincides with helicity only for a massless particle. The Majorana option is the antilinear self-pairing, available for a single Weyl spinor and physically realised, and it is a different pairing from the Dirac one, built on a different real structure.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\xi\in(\tfrac12,0)$, $\upsilon_{\mathrm{spr}}\in(0,\tfrac12)$ | the two Weyl spinors |
| $\Xi_{\mathrm{sp}}=(\xi,\upsilon_{\mathrm{spr}})$ | the Dirac pair |
| $\Xi_{\mathrm{sp}}$ | the value grading, $\mathrm{diag}(-1,-1,+1,+1)$ |
| $P_{\pm}=\tfrac12(1\pm\Xi_{\mathrm{sp}})$ | the chirality projectors |
| $m$ | the mass, the coefficient that pairs the two values |
| $\Xi_{\mathrm{sp},c}$ | the charge conjugate |

## Further Reading

- S. Weinberg, *The Quantum Theory of Fields*, Vol. 1, Cambridge University Press, 1995, §5.4–5.5 — the Dirac and Majorana masses and their reality conditions.
- P. B. Pal, "Dirac, Majorana and Weyl fermions", *American Journal of Physics* 79 (2011) 485 — the three options and the relations between them.
- *Antilinear Structure and the Two Kinds of Mass in Biquaternionic Form* — the corpus's separation of the Dirac and Majorana pairings.
- *Charge Conjugation and the Division Ring: Charged, Neutral and Truly Neutral Particles in Biquaternionic Form* — the conjugation that the Majorana condition uses.
- *Chiral Fermions in the Biquaternion Framework* — chirality in the algebra's own terms.
- *P, T and the Representation Labels* — the exchange of the two spinor representations under parity.
- *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit* — the equation, its solutions and the non-relativistic reduction, which take this article's pair and mass term as their starting point.
