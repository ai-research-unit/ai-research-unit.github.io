# __The Carrier Roster: Three Spins and No Fourth, Fixed Before Any Group Acts__

----> <a href="../articles_physics_simplified/the-carrier-roster-three-spins-and-no-fourth_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The biquaternion algebra carries exactly three carriers — the line $\mathbb{R}e_t$, the plane $\Sigma(\vec u)$, and the vector part $\mathfrak{k}$ — and their representation-space dimensions are $1$, $2$ and $3$. That roster is complete, and it is fixed by the algebra alone. No force is named in its derivation, and no group can extend it. A sector may decline to use a carrier, and a sector may fail to reach one; neither can add a fourth.

The names are not this article's, and they are not negotiable. They are the ones *Biquaternion Universe Algebra* uses, in the block *The Sectors and the Carriers*, and this article inherits them: [the survey of the block](rotor-spin-pair-and-carrier-a-survey-of-the-closure-block.html), and the three introductions to the [spin-zero](the-spin-zero-centre-subspace.html), [spin-half](the-spin-half-spaces.html) and [spin-one](the-spin-one-anti-hermitian-subspace.html) subspaces. Each of those articles defines one carrier and its closure, and the distinction it draws — carrier versus closure — is the one this article's table must preserve. Where the two vocabularies could drift, this article follows the earlier category, because the earlier category is where the objects are defined and this section only puts them to work.

Why the roster comes before the groups. A reader who meets the carrier list inside a sector — where the sector's own indices are already doing work — has to accept it as a fact about that sector. It is not. It is a fact about $\mathbb{B}$, and it is what makes the phrase *this force has no scalar* or *this force has no spinor* a statement with content: the roster says what is available, and the sector's group says what it can accept. Those are two different filters, and the corpus has been running them as one.

What this article does, and what it does not. It states the roster at no rung, states why it is complete, and states the sense in which the completion is a boundary of the algebra rather than a gap in the corpus. It does not classify the particles — that is [the determination of the possible spins](particle-spins-in-the-biquaternion-algebra-three-carriers-their-meaning-and-their-order.html) — and it does not derive the tensor-product closure, which is higher spin from tensor products. It does not re-derive the carriers either: the definitions are *Algebra*'s, and this article cites them. **The division of labour is deliberate**: those articles sit inside *Biquaternion Universe Algebra* and *Biquaternion Universe Quantum Physics*, where the objects are built and the roster is stated at that rung. This one states it as the first filter on any integrand, before any rung exists, and the only thing it adds is the filter's job.

## The Three Carriers

The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong M_2(\mathbb{C})$, and it carries three subspaces, each with the action that makes it a carrier. The naming is the corpus's own, taken from *From the Spin to the Carriers and the Closures* in the mathematics category and read physically in *Rotor, Spin, Pair and Carrier*: a carrier is a subspace together with its action, and its closure is a different object.

| carrier | subspace | $\dim_\mathbb{R}$ | spin | action | its closure |
|---|---|---|---|---|---|
| the line | $\mathbb{R}e_t$ | $1$ | $0$ | trivial | the centre $\mathbb{B}_C=\mathbb{C}e_t$, dim $2$ |
| the plane | $\Sigma(\vec u)=\mathbb{C}\tilde\Pi_{\mathrm{id},++}(\vec u)$ | $2$ | $\tfrac12$ | left multiplication by the circle about $\vec u$ | the spinor space $S_+\cong\mathbb{C}^2$, dim $4$; then the eight-real space, dim $8$ |
| the vector part | $\mathfrak{k}=\mathbb{R}\vec e_x\oplus\mathbb{R}\vec e_y\oplus\mathbb{R}\vec e_z$ | $3$ | $1$ | conjugation | the anti-Hermitian space $\mathbb{B}_\Phi$, the material sector, dim $4$ |

The first column names the carrier and the last names its closure, and the two lists are not one list. The carrier dimensions are $1$, $2$, $3$ and the closure dimensions are $2$, $4$, $8$, $4$; the identity $2s+1=\dim_\mathbb{R}$ holds on the **carrier** column. The corpus states the distinction in one sentence and every later confusion about the roster is a failure to keep it: "a statement about a carrier and a statement about its closure are different statements." The centre is not the spin-zero carrier — it is where that carrier closes. The material sector is not the spin-one carrier — $\mathfrak{k}$ is, and $\mathbb{B}_\Phi$ is what it closes into. And $S_+$ is not the spin-half carrier; the **plane** is, and $S_+$ is the smallest real subspace containing it that is invariant under the whole rotation group.

The three actions are three different actions, and that is why the count is three and not one. Trivial on the line, left multiplication on the plane ($\tilde\Xi\mapsto\tilde g\tilde\Xi$), conjugation on the vector part ($\tilde Q\mapsto\tilde g\tilde Q\tilde g^{-1}$). Counted as spaces alone the algebra is one eight-dimensional thing; counted as carriers it is three. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

**The $8$ in the second row is the whole algebra, and the entry is read as a set.** The second closure of the spin-half carrier adds no subspace: it is $\mathbb{B}$ read through a idempotent pair, so a field valued in it is a general element, four complex coefficients and eight real, with no constraint beyond the equation it satisfies. The dimension is listed beside $2$ and $4$ because the closure column names the space a field takes values in; the carrier column is the one that obeys $2s+1$, and the $8$ is the algebra's dimension rather than a fourth carrier.

One caution that belongs at the table and not in a footnote: the plane is a carrier only for the circle about its own axis. Left multiplication by a transverse axis sends $\tilde\Pi_{\mathrm{id},++}(\vec u_r)$ out of $\Sigma(\vec u_r)$, so no real two-dimensional subspace is invariant under the whole rotation group, and the smallest invariant one has dimension four. That is precisely why the closure exists, and it is why the entry describing the ideals says that the axis is a frame and not a datum. The transverse direction is the ideal's own frame — $\{\tilde\Pi_{\mathrm{id},++},\ \vec u_2\tilde\Pi_{\mathrm{id},++}\}$ — and that frame is what the closure adds, not what the carrier is.

The dimensions are representation-space dimensions, and they are the numbers a group must match. $1$ for the scalar, $2$ for the spinor, $3$ for the vector. This is the whole content of the sentence *the representation is a function of the spin*: the carrier's dimension is fixed by the algebra, so the spin is fixed by the carrier, so a field cannot be assigned a spin and then fitted to a representation. The order runs from the algebra outward.

## What the Roster Does Not Classify: The Derivative

The carrier fixes where a field takes its values, and it does not fix where the derivative lives. This one sentence settles a confusion the roster invites, and the corpus's three free equations are the evidence: Klein–Gordon, Dirac and Proca all differentiate with the same operator, the gradient $\tilde\nabla_\Phi$.

$$
\tilde\nabla_\Phi \ \text{is one operator, in the sector } \mathbb{B}_\Phi,\ \text{first order, acting by left multiplication, and } \tilde\nabla_\Phi(\tilde\nabla_\Phi)^\natural=\Box_\Phi .
$$

**Read the subscript.** It is $\Phi$ in all three equations — the same sector, the same element, the same left action. What differs between the three is the **value space** the field takes and the order of the equation in that value: Klein–Gordon applies the gradient twice to a field in the centre, Dirac applies it once to a pair in the ideals, Proca applies it to a vector part with its own auxiliary condition. The operator is shared; the carrier is what is chosen.

Why this matters for the roster, and where the temptation to get it wrong comes from. It is tempting to write the spin-half row as *the derivative in the ideal* and the spin-zero row as *the derivative in the centre*. Both are wrong, and the corpus's own wording says so: the gradient is an element of $\mathbb{B}$, it lives in the material sector, and it multiplies on the left whatever it meets — including a field whose values are in the centre or in the ideals. A carrier tells you what the field is; the gradient tells you what acts on it, and the two are independent. Assuming they are not is the error that makes the roster look like a table of equations rather than a table of objects.

One consequence worth stating, because it is the sense in which the three spins are one theory and not three. Since the derivative is shared and only the value space differs, the three free equations are three readings of one operator on three carriers — which is exactly how *Rotor, Spin, Pair and Carrier* reaches them: the Klein–Gordon, Dirac and Proca operators select the same three spaces the representation theory produces, and the two routes agree. The roster is what makes that agreement possible; it is not a consequence of it.

## Why There Is No Fourth

Three arguments, and they close on the same boundary.

First, the closure of the tensor products. The corpus's tensor-product article takes the three carriers and forms their products: $\tfrac12\otimes\tfrac12=0\oplus1$, $1\otimes1=0\oplus1\oplus2$, and so on. The products return the three carriers and, beyond them, only the symmetric square of the vector carrier — which is where a spin-$2$ object would live. Nothing else appears, and the products of the composites stay inside the same list. **Spin $\tfrac32$ is not in it**, and the corpus's own Rarita–Schwinger article states the consequence: the spin-$\tfrac32$ field is written in the literature's notation and named, not derived, because the algebra does not carry it.

Second, the dimension count at the algebra's size. $\mathbb{B}\cong M_2(\mathbb{C})$ acts on a two-dimensional complex module. The carriers are the pieces of the algebra's action on that module and its conjugate, so the available dimensions are those of the irreducible pieces of $M_2(\mathbb{C})$ under the two actions: $1$, $2$ and $3$. A carrier of dimension $4$ would need a module the algebra does not have, and the corpus's own $4=4$ count is a count of the four real dimensions of one ideal read two ways, not a fourth carrier.

Third, the boundary is the algebra's and not the corpus's. The distinction matters for how the absence is reported. The corpus does not lack a spin-$\tfrac32$ article because nobody wrote one; it lacks a spin-$\tfrac32$ carrier, and the article it does have says so. That is the difference between a ceiling of reach and a ceiling of the object — the same distinction the sector hub draws between the sectors that differ by what the algebra carries and the one that differs by what the method reaches.

One caution about the word **no fourth.** The absence is of a **fundamental carrier**. A spin-$2$ object exists as the symmetric square of the vector carrier, and that is where the corpus's linearised graviton sits: a composite, written on the frame and not on an element. A composite is not a carrier, and the roster is a list of carriers. The graviton's presence in the corpus is therefore not a counter-example to the count; it is the count being used correctly.

## Why the Roster Is the First Filter

Because it is the only filter that can be applied before a group is chosen. Three consequences, and each is a sentence the sectors currently write for themselves.

- A sector cannot carry what the algebra does not have. No sector can be a spin-$\tfrac32$ theory, whatever its group. That is a stronger statement than any group-theoretic obstruction, and it is what makes the corpus's use of a *named* Rarita–Schwinger action consistent rather than lazy.
- Every sector draws from the same three, and the differences between sectors are in the acceptance and not the roster. The primordial, strong, electroweak and electromagnetic sectors all have access to $1$, $2$ and $3$. Where they differ is which of the three they can put a field on — [the next article](what-a-group-can-accept-a-carrier-must-transform-in-a-representation.html).
- The roster is why the phrase *fixed by the spin* is not circular. The representation is a function of the spin because the carrier is fixed first, and the spin is read off the carrier's dimension. A field does not have a spin and then a representation; it has a carrier, and both follow.

The order of the two filters is not a matter of exposition. If the roster is applied first, the question *which spins can this force carry* has a finite answer set — three — and the sector's answer is a subset. If the group is applied first, the question has no bound and a sector can look as though it might carry anything. The bound is what makes the sector table in [what a group can accept](what-a-group-can-accept-a-carrier-must-transform-in-a-representation.html) a table and not a list.

## What the Roster Does Not Decide

It fixes availability and nothing else. Four statements it does not make.

- *It does not fix which of the three a given force uses.* That is the group's business, and a group may fail to accept a carrier the algebra offers — the electromagnetic sector's roster is spin $1$ alone, and the reason is its group and not the roster.
- *It does not fix the action.* A carrier of dimension $3$ can be a Proca field, a Maxwell field or a connection; the roster says *vector*, not *which vector action*.
- *It does not fix a mass.* Whether a carrier's field is massive is a question about which terms are admitted, and the admitting is done by invariance.
- *It does not fix a coupling.* A carrier is a carrier whether or not it is gauged, and the free actions of [the relativistic quantum theory](../physics.html) are the roster used without a group.

What it does fix, and this is the article's one claim about the corpus's structure. The roster is the reason the spin bands of the sector categories can exist as bands at all. A band is a slot for a carrier, and there are three of them because there are three carriers — which is why the sectors' menus run spin $1$, spin $\tfrac12$, spin $0$ and then stop. A field above spin one, where a block builds one, is filed under *Spin 1*: its carrier is a tensor product of that carrier with another, and no band stands behind it.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit, and reversing the pair is the only discrete freedom. Here the declared axis is the axis of the measurement that separates the three carriers, and the projection read is the spin weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The biquaternion algebra carries exactly three carriers, and the names are the corpus's own: the line $\mathbb{R}e_t$, dimension $1$, spin $0$, trivial action; the plane $\Sigma(\vec u)$, dimension $2$, spin $\tfrac12$, left multiplication about its own axis; the vector part $\mathfrak{k}$, dimension $3$, spin $1$, conjugation. Their closures are different objects and a different list — the centre (dim $2$), the spinor space then the eight-real space (dim $4$, then $8$), and the anti-Hermitian space $\mathbb{B}_\Phi$ (dim $4$). The identity $2s+1=\dim_\mathbb{R}$ holds on the carrier column, and only there.

The roster is fixed by the algebra before any force is named, it is complete, and no group can extend it. What it does not fix is the derivative: Klein–Gordon, Dirac and Proca all use the one gradient $\tilde\nabla_\Phi$, in the material sector and acting on the left, so the carrier chooses the field's value space and not the operator that acts on it.

The completion is argued three ways: the tensor products close on the three plus the symmetric square of the vector; the dimension count at $M_2(\mathbb{C})$ offers no fourth irreducible piece; and the boundary is the object's and not the method's — the corpus has a *named* Rarita–Schwinger action because there is no spin-$\tfrac32$ carrier, not because no one derived one.

The absence is of a fundamental carrier. A composite such as the symmetric square is not a carrier, which is why the linearised graviton does not violate the count.

The roster is the first filter on an integrand because it is the only one that can be applied before a group is chosen. It fixes availability, not use, not action, not mass and not coupling; and it is the reason the sector menus are bands with three filled slots and a named-only fourth.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ | The biquaternion algebra, $\cong M_2(\mathbb C)$ |
| $\mathbb{R}e_t$ | The spin-zero carrier: the line, dimension $1$, trivial action |
| $\Sigma(\vec u)$ | The spin-half carrier: the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}(\vec u)$, dimension $2$, left multiplication about $\vec u$ |
| $\mathfrak{k}$ | The spin-one carrier: the vector part, dimension $3$, conjugation |
| $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ | The idempotents of an axis, $\tfrac12(e_t\pm i\vec u)$; the idempotent pair of the plane |
| $\mathbb{B}_C$ | The closure of the line: the centre, $\mathbb{C}e_t$, dimension $2$ |
| $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ | The closure of the plane: the spinor space, dimension $4$; the eight-real space is its second step, dimension $8$ |
| $\mathbb{B}_\Psi$ | The informational sector, $\{X^*=X\}$, the pair of left ideals |
| $\mathbb{B}_\Phi$ | The material sector, anti-Hermitian, dimension $4$; the closure of $\mathfrak{k}$ |
| $\tilde\nabla_\Phi$ | The gradient: one operator, in $\mathbb{B}_\Phi$, first order, left multiplication; shared by Klein–Gordon, Dirac and Proca |
| $\tilde g$ | A unit element acting by conjugation or by left multiplication |
| $e_t$ | The identity of $\mathbb{B}$ |
| $\tilde g$ | A unit element acting by conjugation or by left multiplication |

## Further Reading

The defining articles. *Biquaternion Universe Algebra* carries the carriers as objects, one article per spin, and this section inherits its names and its dimensions rather than restating them.

- [Rotor, Spin, Pair and Carrier: A Survey of the Closure Block](rotor-spin-pair-and-carrier-a-survey-of-the-closure-block.html) — the survey of the block, and the source of the three carrier names, the $1,2,3$ dimensions and the *carrier versus closure* distinction used here.
- [Introduction to the Spin-Zero Centre Subspace](the-spin-zero-centre-subspace.html) — the line $\mathbb{R}e_t$ and its closure, the centre.
- [Introduction to the Spin-Half Field Spaces](the-spin-half-spaces.html) — the plane, the two ideals as the two values, and "the axis is a frame and not a datum".
- [Introduction to the Spin-One Anti-Hermitian Subspace](the-spin-one-anti-hermitian-subspace.html) — the vector part $\mathfrak{k}$ and its closure, the material sector.

The roster at this section's level, and the filters that follow.

- [The Determination of the Possible Spins in Biquaternionic Form](particle-spins-in-the-biquaternion-algebra-three-carriers-their-meaning-and-their-order.html) — the same roster read as the scalar, the spinor and the vector, inside *Biquaternion Universe Generic Model*.
- [Particle Spins in the Biquaternion Algebra: Three Carriers, Their Meaning and Their Order](particle-spins-in-the-biquaternion-algebra-three-carriers-their-meaning-and-their-order.html) — the criterion of cost and the $4=4$ count.
- [What a Group Can Accept: A Carrier Must Transform in a Representation](what-a-group-can-accept-a-carrier-must-transform-in-a-representation.html) — the second filter.
- [The Invariant Density: Which Pairing the Action Can Integrate](the-invariant-density-which-pairing-the-action-can-integrate.html) — the third filter, and the section's hub.

The sector readings. [The Carriers, the Operators and the Zero-Divisor Cone in the Material Sector](the-carriers-the-operators-and-the-zero-divisor-cone-in-the-material-sector.html) and [The Carriers, the Operators and the Zero-Divisor Cone in the Informational Sector](the-carriers-the-operators-and-the-zero-divisor-cone-in-the-informational-sector.html) read the carrier roster on the two slices.
