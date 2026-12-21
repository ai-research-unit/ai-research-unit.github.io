# __The Dirac Pair and the Mass Term (simplified)__

----> <a href="../articles_physics/the-dirac-pair-and-the-mass-term.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A single Weyl spinor is a spin-$\tfrac12$ field of one value and cannot carry a mass, because a mass term pairs a field with a *second* field; the Dirac spinor is that second field added — the direct sum of the two inequivalent spinor representations, of complex dimension four — and the mass is the bilinear that couples the two halves.

## The Load-Bearing Ideas

### 1. Two inequivalent spinor representations, conjugate to one another

The two spinor representations of the Lorentz algebra are $(\tfrac12,0)$ and $(0,\tfrac12)$, both of complex dimension two, and they are *inequivalent*: no change of basis takes one to the other. They are conjugate to one another, so complex conjugation exchanges them, and that exchange is what parity does. On the first, the generators act by left multiplication in the matrix model — $\vec e_{\imath}\mapsto-i\sigma_{\imath}$ for rotations and $i\vec e_{\imath}\mapsto\sigma_{\imath}$ for boosts — which multiplied by $\tfrac i2$ read $\tfrac12\sigma_{\imath}$ and $\tfrac i2\sigma_{\imath}$, the normalisation in which the rotation generator is Hermitian and the boost generator carries the $i$; on the second the sign of the boost part is reversed relative to the rotation part. So the two spinors differ by the *sign of the boost*, which is the statement that they are conjugate and not equivalent.

In the algebra, the first is the defining module $V_{1/2}=\mathbb{C}^{2}$ and the second its conjugate $\overline{V_{1/2}}$; the algebra acts on the first by left multiplication and the second is reached by complex conjugation. A single Weyl spinor is a perfectly good representation — what it is not is a representation containing its own conjugate, so a term pairing it with itself is unavailable without an extra structure. That is the whole reason the framework carries a *pair*: not because one spinor is insufficient to describe a massless particle, but because a mass needs two.

### 2. The Dirac spinor is the direct sum, and it is the algebra itself

$$
\Xi_{\mathrm{sp}}=\begin{pmatrix}\xi\\ \upsilon_{\mathrm{spr}}\end{pmatrix},\qquad \xi\in(\tfrac12,0),\quad \upsilon_{\mathrm{spr}}\in(0,\tfrac12),
$$

of complex dimension $2+2=4$ — a representation, and the smallest one containing both values. The Dirac spinor is also an element of the algebra itself,

$$
\mathbb{B}\cong M_2(\mathbb{C})\cong\mathbb{C}^{2}\otimes\mathbb{C}^{2*}\cong\mathbb{C}^{4},
$$

so the four complex dimensions of the algebra are the four of the Dirac spinor; in that reading $\xi$ is the column index and $\upsilon_{\mathrm{spr}}$ the row index, and the two values are the two tensor factors' transformations — which is why the algebra's regular representation is Dirac and not Weyl. In the chiral basis — the one in which the grading is diagonal, the basis adapted to the pair — the matrices are built from the two off-diagonal blocks,

$$
\mathbf{g}_{0}=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad \mathbf{g}_{\imath}=\begin{pmatrix}0&\sigma_{\imath}\\-\sigma_{\imath}&0\end{pmatrix},
$$

with the $2\times2$ blocks acting on the two spinors. The chiral algebra is checked directly: $\{\mathsf{V}_{\mathrm{vol}},\mathbf{g}_{\imath}\}=0$ for all four $\mu$, $\mathsf{V}_{\mathrm{vol}}^{2}=1$, and $\mathsf{V}_{\mathrm{vol}}$ is diagonal with eigenvalues $(-1,-1,+1,+1)$ — the upper block of $\Xi_{\mathrm{sp}}$ carrying $-1$ and the lower block $+1$ in this convention — all three statements holding exactly in the $4\times4$ realisation.

### 3. The mass couples the two values

$$
m\,\Xi_{\mathrm{sp}}^{\dagger}\mathbf{g}_{0}\Xi_{\mathrm{sp}}=m\bigl(\xi^{\dagger}\upsilon_{\mathrm{spr}}+\upsilon_{\mathrm{spr}}^{\dagger}\xi\bigr)=2m\,\mathrm{Re}\bigl(\xi^{\dagger}\upsilon_{\mathrm{spr}}\bigr).
$$

The bilinear pairs the two values: it pairs $\xi$ with $\upsilon_{\mathrm{spr}}$ and $\upsilon_{\mathrm{spr}}$ with $\xi$, and never pairs a half with itself; with $\xi=(1,0)$ and $\upsilon_{\mathrm{spr}}=(0.3+0.2i,0.5)$, both $\Xi_{\mathrm{sp}}^{\dagger}\mathbf{g}_{0}\Xi_{\mathrm{sp}}$ and $2\mathrm{Re}(\xi^{\dagger}\upsilon_{\mathrm{spr}})$ come out $0.600000000$. So the mass is a *coupling* and not a self-energy, and that needs no array. The norm vanishes on each half — every element of a minimal ideal is a zero divisor — and $N(\tilde\Xi_++\tilde\Xi_-)=2B(\tilde\Xi_+,\tilde\Xi_-)$, so the norm of a general element *is* the cross-term and the restriction of the form to either half is identically zero in every basis. In the chiral display the same fact is the empty diagonal block; that is the reading.

Parity exchanges the two values, so a bilinear pairing them is parity-invariant while one pairing a half with itself would not be. That is the group-theoretic reason a Dirac mass is allowed: the term is a singlet of the full Lorentz group including parity, built from one field of each value. The converse is the reason a single Weyl spinor cannot have a Dirac mass: there is no second chirality in the field content to pair with, and the only available self-pairing is the antilinear one of the Majorana option.

The mass is the term that converts one value into the other: an equation for one value carries the other value on its right-hand side, with the same coefficient in both lines, and the values decouple exactly when that coefficient vanishes — the massless case. It is not a coupling constant in the usual sense but the *coefficient that ties the halves*: a massless field's halves are independent, a massive field's are locked to each other, with the coefficient fixed by the mass and by nothing else in the algebra. It is not a deformation of either half and not a fifth component: it is a bilinear in the pair, and its value is empirical — the framework does not derive it.

### 4. Chirality is not helicity

$$
P_{\pm}=\tfrac12\bigl(1\pm\mathsf{V}_{\mathrm{vol}}\bigr),\qquad P_{\pm}^{2}=P_{\pm},\quad P_{+}P_{-}=0,\quad P_{+}+P_{-}=1,
$$

$$
P_{+}\Xi_{\mathrm{sp}}=\begin{pmatrix}0\\ \upsilon_{\mathrm{spr}}\end{pmatrix},\qquad P_{-}\Xi_{\mathrm{sp}}=\begin{pmatrix}\xi\\ 0\end{pmatrix},
$$

in the convention above, the projectors being the eigenspace projectors of the chirality operator and its two eigenvalues $\pm1$; the chirality operator is the side on which it multiplies. Chirality is a property of the representation; helicity is the projection of the spin on the momentum. For a *massless* particle they coincide, because the momentum is null and the little group's rotation is the same as the chirality operator's generator; for a *massive* one they do not, because a boost can overtake the spin, and the helicity flips while the chirality operator does not. That is why the two words must not be used interchangeably, and why "the mass couples the two values" is stronger than "the mass couples the two helicities".

As $m\to0$ the two members of the pair decouple and each half is separately a good field: the Weyl spinors are the massless limit of the pair and the pair is the massive completion. The limit is continuous in the equations and discontinuous in the particle content — a massless particle has one helicity, a massive one two. A Dirac field describes two spin states of a particle and two of its antiparticle, and the mass does not change that count; what it changes is the *identity* of the states, since a massive particle's spin can be oriented either way about its momentum while a massless one's cannot be flipped without changing its chirality. The count is the same at every mass; the labels are not.

### 5. The Majorana option is the other pairing

A Majorana spinor equals its own charge conjugate, $\Xi_{\mathrm{sp}}=\Xi_{\mathrm{sp},c}$ — a *reality condition* and therefore antilinear. It reduces the four complex components to four real ones, and it is available only when the conjugation is an involution on the field's space and commutes with the equation. With it imposed the mass term becomes a self-pairing: the field is paired with its own conjugate and no second field is needed — so a Majorana mass is possible for a single Weyl spinor, which the Dirac mass is not.

The precise statement is that the *Dirac mass is linear* and pairs no field with its own conjugate, while the *Majorana mass is antilinear* and pairs a field with its own conjugate, the Majorana condition's reality space being four real dimensional and preserving the mass shell — so the Majorana option is physical and not a formal curiosity. Both options exist because the algebra carries more than one conjugation: the linear one gives the Dirac pairing of two halves, the antilinear ones the self-pairing. Which one a given fermion uses is empirical — the neutrino is the case where the question is open — and the framework supplies the algebraic distinction without deciding the assignment; it does not derive the masses and does not decide which kind a given fermion carries.

A caution the corpus records: an algebra-level equation that uses the algebra's real structure as though it were a mass on the module fails on the dispersion relation, the lesson being that the two real structures live on different spaces — the algebra's and the module's. So the Majorana condition is stated as a condition on the module, and the algebra's involution is not imported into it.

### 6. Where the equation goes

This is representation theory and stops at the carrier and the coupling: the equation itself — the plane-wave solutions, the spin sums, the non-relativistic reduction and the interpretation of the four components — belongs to the free layer, which takes the pair and the mass term as its starting point. The division is deliberate: what is representation theory belongs here, and what is a computation with solutions belongs there.

## What the Article Does Not Claim

- The framework does not derive the masses and does not decide whether a given fermion carries a Dirac or a Majorana mass.
- Chirality and helicity are not interchangeable, except for a massless particle.
- The mass is not a deformation of either half and not a fifth component.
- The algebra's involution is not imported into the module's Majorana condition — the two real structures live on different spaces.
- The massless limit is not discontinuous in the equations, only in the particle content.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the equation is printed; the mass is the off-diagonal entry.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Five-Sentence Summary

1. The two spinor representations $(\tfrac12,0)$ and $(0,\tfrac12)$ are inequivalent and conjugate, differing by the sign of the boost, so a single Weyl spinor cannot pair with itself linearly.
2. The Dirac spinor is their direct sum, of complex dimension four, and is also the algebra itself, with the chiral basis making the grading diagonal.
3. The mass term is the pairing bilinear $2m\,\mathrm{Re}(\xi^{\dagger}\upsilon_{\mathrm{spr}})$, parity-allowed because parity exchanges the halves, and it is the coefficient at which one value converts into the other.
4. Chirality is the $\mathsf{V}_{\mathrm{vol}}$ eigenvalue and coincides with helicity only at $m=0$, where the values decouple and each is separately a good field.
5. The Majorana option is the antilinear self-pairing, available for a single Weyl spinor and physically realised, built on a different real structure and stated on the module rather than the algebra.

## One-Sentence Version

The Dirac pair is the minimal carrier holding both inequivalent chiral values, and the mass is precisely the coefficient that locks them together and vanishes when they decouple.

## What This Simplification Omits

- The cross-references to the commuting-triples, parity-label, matrix-model, spinor-module, antilinear-mass and Dirac-equation articles, and the Summary of Notation and Further Reading.

Kept: both representation labels with their dimensions and inequivalence; the conjugacy and parity exchange; the generator actions $-i\sigma_{\imath}$ and $\sigma_{\imath}$, the $\tfrac12\sigma_{\imath}$ and $\tfrac i2\sigma_{\imath}$ normalisation, and the reversed boost sign; $V_{1/2}$ and $\overline{V_{1/2}}$ with the left-multiplication and conjugation readings; the only-self-pairing argument for why two; the direct sum with its dimensions; all three algebra isomorphisms to $\mathbb{C}^{4}$ and the row/column reading; the chiral basis with both gamma matrices; the three chiral-algebra checks with the $(-1,-1,+1,+1)$ eigenvalues; the mass bilinear in both forms with the $0.600000000$ verification and the no-diagonal-part statement; the parity argument and its converse; the conversion reading, the shared coefficient and the decoupling; the mass-as-coefficient reading; the not-a-deformation and empirical disclaimers; both chirality projectors with all four properties and both block actions; the chirality-versus-helicity distinction with both cases; the strong-versus-weak coupling statement; the massless limit with the equations/content contrast; the Dirac field's state count and the label change; the Majorana reality condition and its four real dimensions; the self-pairing gain; the linear-versus-antilinear statement with the preserved mass shell; the multiple-conjugation reason and the empirical assignment with the neutrino; the all-real caution with the dispersion-relation failure and the two spaces; and the division of labour with the solutions article.
