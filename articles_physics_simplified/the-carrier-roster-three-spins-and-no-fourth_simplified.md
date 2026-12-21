# __The Carrier Roster: Three Spins and No Fourth, Fixed Before Any Group Acts (simplified)__

----> <a href="../articles_physics/the-carrier-roster-three-spins-and-no-fourth.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion algebra carries exactly three carriers — the line $\mathbb{R}e_t$, the plane $\Sigma(\vec u)$, and the vector part $\mathfrak{k}$ — of representation-space dimensions $1$, $2$ and $3$, and that roster is complete: it is fixed by the algebra alone, no force is named in its derivation, and no group can extend it — a sector may decline to use a carrier or fail to reach one, but it cannot add a fourth.

## The Load-Bearing Ideas

### 1. Three carriers, three different actions

The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong M_2(\mathbb{C})$, and a carrier is a subspace *together with its action*; its closure is a different object.

| carrier | subspace | $\dim_{\mathbb{R}}$ | spin | action | its closure |
|---|---|---|---|---|---|
| the line | $\mathbb{R}e_t$ | $1$ | $0$ | trivial | the centre $\mathbb{B}_{C}=\mathbb{C}e_t$, dim $2$ |
| the plane | $\Sigma(\vec u)=\mathbb{C}\tilde\Pi_{\mathrm{id},++}(\vec u)$ | $2$ | $\frac12$ | left multiplication by the circle about $\vec u$ | the spinor space $S_{+}\cong\mathbb{C}^{2}$, dim $4$; then the field space, dim $8$ |
| the vector part | $\mathfrak{k}=\mathbb{R}\vec e_x\oplus\mathbb{R}\vec e_y\oplus\mathbb{R}\vec e_z$ | $3$ | $1$ | conjugation | the anti-Hermitian space $\mathbb{B}_{\Phi}$, the material sector, dim $4$ |

The actions are three different actions — trivial on the line, left multiplication on the plane ($\tilde\Xi\mapsto\tilde g\tilde\Xi$), conjugation on the vector part ($\tilde Q\mapsto\tilde g\tilde Q\tilde g^{-1}$) — and that is why the count is three and not one: counted as spaces alone the algebra is one eight-dimensional thing, counted as carriers it is three.

### 2. Carrier is not closure, and the identity $2s+1=\dim_{\mathbb{R}}$ holds on the carrier column

The carrier dimensions are $1$, $2$, $3$ and the closure dimensions are $2$, $4$, $8$, $4$, and the two lists are not one list. Every later confusion about the roster is a failure to keep the distinction: the centre is not the spin-zero carrier but where that carrier closes; the material sector is not the spin-one carrier ($\mathfrak{k}$ is, and $\mathbb{B}_{\Phi}$ is what it closes into); and $S_{+}$ is not the spin-half carrier — the *plane* is, and $S_{+}$ is the smallest real subspace containing it that is invariant under the whole rotation group. One caution belongs at the table and not in a footnote: the plane is a carrier only for the circle about its own axis, since left multiplication by a transverse axis sends $\tilde\Pi_{\mathrm{id},++}(\vec u_r)$ out of $\Sigma(\vec u_r)$; no real two-dimensional subspace is invariant under the whole rotation group, and the smallest invariant one has dimension four — which is why the closure exists, and why the axis is a frame and not a datum. The dimensions are representation-space dimensions and they are the numbers a group must match, so the representation is a function of the spin because the carrier's dimension is fixed first: the order runs from the algebra outward, and a field cannot be assigned a spin and then fitted to a representation.

### 3. The roster does not classify the derivative

The carrier fixes where a field takes its values, not where the derivative lives: Klein–Gordon, Dirac and Proca all differentiate with the same operator, $\tilde\nabla_{\Phi}$ — one operator, in the stratum $\mathbb{B}_{\Phi}$, first order, acting by left multiplication, with $\tilde\nabla_{\Phi}(\tilde\nabla_{\Phi})^{\natural}=\Box_{\Phi}$. The subscript is $\Phi$ in all three equations: the same sector, the same element, the same left action; what differs is the value space and the order of the equation in that value — Klein–Gordon applies the gradient twice to a field in the centre, Dirac applies it once to a pair in the ideals, Proca applies it to a vector part with its own auxiliary condition. So writing the spin-half row as "the derivative in the ideal" and the spin-zero row as "the derivative in the centre" is wrong twice over: the gradient lives in the material sector and multiplies on the left whatever it meets, including a field valued in the centre or the ideals — a carrier tells you what the field is, the gradient tells you what acts on it, and the two are independent. The consequence is that the three free equations are three readings of one operator on three carriers, which is how the two routes to them agree; the roster makes that agreement possible rather than following from it.

### 4. Why there is no fourth

First, the tensor products: $\frac12\otimes\frac12=0\oplus1$, $1\otimes1=0\oplus1\oplus2$, and so on — the products return the three carriers and, beyond them, only the symmetric square of the vector carrier, where a spin-$2$ object would live; spin $\frac32$ is not in the list, and the corpus's Rarita–Schwinger article states the consequence, that the spin-$\frac32$ field is written in the literature's notation and named, not derived, because the algebra does not carry it. Second, the dimension count at the algebra's size: $\mathbb{B}\cong M_{2}(\mathbb{C})$ acts on a two-dimensional complex module, the carriers are the pieces of that action on the module and its conjugate, so the available dimensions are $1$, $2$ and $3$; a carrier of dimension $4$ would need a module the algebra does not have, and the corpus's $4=4$ count is the four real dimensions of one ideal read two ways, not a fourth carrier. Third, the boundary is the algebra's and not the corpus's: the corpus does not lack a spin-$\frac32$ article because nobody wrote one, it lacks a spin-$\frac32$ carrier and the article it has says so — a ceiling of reach versus a ceiling of the object. One caution about "no fourth": the absence is of a *fundamental* carrier; a spin-$2$ object exists as the symmetric square of the vector carrier, which is where the corpus's linearised graviton sits — a composite written on the frame and not on an element, and a composite is not a carrier, so the graviton is the count being used correctly and not a counter-example.

### 5. The roster is the first filter, because it can be applied before a group is chosen

A sector cannot carry what the algebra does not have: no sector can be a spin-$\frac32$ theory whatever its group, which is stronger than any group-theoretic obstruction and is what makes the corpus's use of a *named* Rarita–Schwinger action consistent rather than lazy. Every sector draws from the same three, and the differences between sectors lie in acceptance and not in the roster — the primordial, strong, electroweak and electromagnetic sectors all have access to $1$, $2$ and $3$, differing only in which of the three they can put a field on. And the roster is why "fixed by the spin" is not circular: a field does not have a spin and then a representation; it has a carrier, and both follow. The order of the filters is not a matter of exposition: roster first, and the question "which spins can this force carry" has the finite answer set of three, of which any sector's answer is a subset; group first, and the question has no bound and a sector can look as though it might carry anything.

## What the Article Does Not Claim

- The roster decides availability and nothing else: not which of the three a given force uses (that is the group's business, and the electromagnetic sector's roster is spin $1$ alone for reasons of its group), not the action (a dimension-$3$ carrier can be a Proca field, a Maxwell field or a connection), not a mass (a question about which terms invariance admits), and not a coupling (a carrier is a carrier whether or not it is gauged).
- It does not classify the particles, does not derive the tensor-product closure, and does not re-derive the carriers, whose definitions are the *Relativity* block's.
- "No fourth" is not a gap in the corpus but a boundary of the algebra; and it concerns fundamental carriers only, since a spin-$2$ composite exists.

## Five-Sentence Summary

1. The algebra carries exactly three carriers — the line, the plane and the vector part, of dimensions $1$, $2$ and $3$ — each with its own action, and their closures are a different list of dimensions $2$, $4$, $8$, $4$.
2. The identity $2s+1=\dim_{\mathbb{R}}$ holds on the carrier column, and the plane is a carrier only for the circle about its own axis, which is why its invariant closure has dimension four.
3. The roster does not classify the derivative: one gradient in $\mathbb{B}_{\Phi}$ acts on all three value spaces, so the three free equations are three readings of one operator.
4. There is no fourth carrier by three arguments — the tensor products return only the three carriers plus the symmetric square, the algebra's action on a two-dimensional module yields only dimensions $1$, $2$ and $3$, and the boundary is the algebra's own; the spin-$2$ graviton is a composite, not a carrier.
5. Because it can be applied before any group, the roster is the first filter, bounding every sector's spin content to a subset of three.

## One-Sentence Version

The algebra's three carriers — line, plane and vector part, of dimensions $1$, $2$ and $3$ with three distinct actions — are the complete roster fixed before any group acts, and no sector can add a fourth.

## What This Simplification Omits

- The references to the *Relativity* block, the survey and the three spin-subspace articles, the fuller discussion of carrier versus closure vocabulary, the account of the three free equations' two derivations, the section on where the roster sits among the filters, the summary of notation, the summary, and the further reading.

Kept: the full roster table with actions and closures, the three-actions count, the carrier/closure distinction with all three examples, the torus-of-axis caution and the dimension reading; the shared gradient with the $\Box_\Phi$ identity and the two wrong wordings; all three no-fourth arguments with the tensor-product examples, the $4=4$ remark and the graviton caveat; the three first-filter consequences and the argument for the order of filters; and all disclaimers.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
