# __Representation Is a Function of Spin (simplified)__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics/representation-is-a-function-of-spin.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In this framework the symmetry group *is* the spin group, and therefore the representation a field carries is fixed by its spin: the two cannot be chosen independently, and no amount of further construction will separate them.

Why it matters: the Standard Model needs the two independent — it assigns a spin-zero field to a doublet, a spin-half field to a doublet on one value only, and a spin-one field to the adjoint — and in a framework where representation is a function of spin, each of those assignments is either forced or forbidden, with nothing in between.

What the article is not: it is not an argument that the framework is wrong, but a statement of what a framework with this group can and cannot carry, and the record of the one row where the model's need and the algebra's supply coincide.

## The Load-Bearing Ideas

### 1. The identity, and the three carriers

The compact algebra available in the biquaternions is $\mathfrak{su}(2)\oplus\mathfrak{u}(1)$, of real dimension four; the non-abelian factor is the algebra of the rotation group, $\mathrm{Spin}(3)$, and the abelian factor is the central phase $\mathrm{U}(1)$. The algebra $\mathbb{B}\cong M_2(\mathbb{C})$ acts on itself, and the fields of the three spins are carried by three different subspaces:

- spin zero: the scalar is the central field $\xi\,e_t$, an element of the line $\mathbb{R}e_t$;
- spin half: the field's values lie in a minimal left ideal $S_+\cong\mathbb{C}^2$, the closure of the spin-half plane;
- spin one: the connection is valued in the adjoint, the vector part of the algebra, of real dimension three.

Why this is an identity and not a theorem: a field's spin is the label of its carrier under the rotation group, and the framework's symmetry group *is* the rotation group, $\mathrm{SU}(2)=\mathrm{Spin}(3)$ — the same group, not one isomorphic to it — so "the gauge representation is fixed by the spin" is not a constraint the algebra happens to satisfy but the sentence "the carrier is classified by the group that acts on it". Each carrier is the one its spin allows: the dimensions are $1$, $2$ and $3$, the dimensions of the trivial, spinor and adjoint representations of $\mathrm{Spin}(3)$.

### 2. The operators, the dagger, and the half angle

The compact factor is $\mathrm{SU}(2)=\{\tilde q\in\mathbb{H}:\langle\tilde q\rangle_{\natural}=1\}=S^3=\mathrm{Spin}(3)=\mathrm{Sp}(1)$ — the unit real quaternions, that is the rotors of the spatial rotations — of real dimension three. Its matrix display marks an axis, and the mark is a choice of complex structure; the display is not the object.

The dagger is $X^{*}=\overline{X^{\natural}}=q^{\natural}-i\,p^{\natural}$ on $X=q+ip$ with $q$ and $p$ real quaternions, conjugate-linear and order-reversing with $(XY)^{*}=Y^{*}X^{*}$; the unitary elements $XX^{*}=e_t$ form the compact group $\mathrm{U}(\mathbb{B})$. It is the only one of the algebra's involutions whose unitarity condition cuts out a compact group, and therefore the only one that can tie the two slots of a two-sided operator without leaving the unitary slice. Its fixed and anti-fixed loci are $\mathbb{B}_\Psi=\{X:X^{*}=X\}$ and $\mathbb{B}_\Phi=\{X:X^{*}=-X\}$, of real dimension four each, a census of $4+4=8$.

Four operator families act, and the tie decides which subspace survives: left $L_{\tilde Q}(X)=\tilde QX$ and right $R_{\tilde Q}(X)=X\tilde Q$ with no tie; two-sided $L_{\tilde Q_4}R_{\tilde Q_2}(X)=\tilde Q_4X\tilde Q_2$ with two unrelated parameters; and the Hermitian pair $\mathrm{Sd}_{\tilde Q}(X)=\tilde QX\tilde Q^{*}$, whose two slots are tied by the dagger. Which can act on a sector: $L_{\tilde A}$ maps a sector into itself only when $\tilde A$ is a real scalar — for $X$ anti-fixed, $(AX)^{*}=X^{*}A^{*}=-XA^{*}$, so $AX$ is anti-fixed only if $A$ commutes with the whole sector, which forces $A$ real (verified at random: $0$ of $200$ parameters preserve, and a real scalar does). $\mathrm{Sd}_{\tilde Q}$ maps each sector into itself for every $\tilde Q$, because the dagger appears once in each slot, $(\tilde QX\tilde Q^{*})^{*}=\tilde QX^{*}\tilde Q^{*}$ (verified: $0$ of $200$ failures in either sector), and it is multiplicative, $\mathrm{Sd}_a\mathrm{Sd}_b=\mathrm{Sd}_{ab}$, being an algebra automorphism exactly when $\tilde Q\tilde Q^{*}=e_t$, the exact defect being $\mathrm{Sd}_{\tilde Q}(XY)-\mathrm{Sd}_{\tilde Q}(X)\mathrm{Sd}_{\tilde Q}(Y)=\tilde QX(e_t-\tilde Q^{*}\tilde Q)Y\tilde Q^{*}$, which vanishes on the unitary slice and only there.

Two carriers, one angle: for a unit rotor $\tilde u=\cos\tfrac{\omicron_{\mathrm{ang}}}{2}+\sin\tfrac{\omicron_{\mathrm{ang}}}{2}\vec u$ the same parameter acts differently on the two spin carriers, by a factor two. On the vector part $\mathfrak{k}$, $\mathrm{Sd}_{\tilde u}(\vec v)=\tilde u\vec v\tilde u^{*}$ rotates $\vec v$ about $\vec u$ by the full angle $\omicron_{\mathrm{ang}}$; on the left ideal $S_+$, left multiplication is a complex phase in the idempotent basis, $L_{\tilde u}|_{S_+}=\operatorname{diag}(e^{-i\omicron_{\mathrm{ang}}/2},e^{+i\omicron_{\mathrm{ang}}/2})$, the half angle, of determinant one. Left multiplication does not rotate the vector part: $L_{\tilde u}$ does not map $\mathfrak{k}$ into itself unless $\tilde u$ is real. The ideal is a family — $S_+(\vec u_{\mathrm r})=\mathbb{B}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}),\quad S_-(\vec u_{\mathrm r})=\mathbb{B}\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})$ with $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$, one for every point of $S^2$ — but all minimal left ideals of $M_2(\mathbb{C})$ are isomorphic as left modules, so no result depends on the member. The generators are $T_a=\tfrac12\vec e_a$ with $[\vec e_a,\vec e_b]=2\varepsilon_{abc}\vec e_c$, hence $f_{abc}=2\varepsilon_{abc}$ in the $\vec e_a$ basis: the factor two is the half angle above, and it is the constant of the three-boson vertex.

### 3. The table: one row out of three matches

| Spin | Carrier in the algebra | Representation of $\mathrm{Spin}(3)$ | What the model needs |
|---|---|---|---|
| $0$ | the line $\mathbb{R}e_t$ | trivial | a doublet |
| $\tfrac12$ | the plane $\Sigma(\vec u)$, closure $S_+\cong\mathbb{C}^2$ | spinor, both letters alike | a doublet on one value only |
| $1$ | the vector part $\mathfrak{k}$ | adjoint | adjoint |

The third column is not an extra assumption: it is read from the carrier, and the carrier is read from the spin — a reader who wants a different representation for a given spin is asking for a different algebra. The vector row is the adjoint, which is what a Yang–Mills field needs, and that is why the free kinematics and self-couplings of $W$, $Z$ and $W_R$ come out right and why the non-abelian construction can be written without an extra hypothesis.

### 4. The scalar row: why there is no doublet

The carrier is the line $\mathbb{R}e_t$, and the line is the centre; every element proportional to the identity is fixed by every inner automorphism, so $\tilde Q(\xi e_t)\tilde Q^{-1}=\xi e_t$ for every unit $\tilde Q$ and the scalar carries the trivial representation. A trivial representation cannot break the group: a scalar invariant under the whole non-abelian factor cannot select a direction in it, so its vacuum expectation value breaks nothing there. What survives is the abelian mechanism, untouched, since a central field can carry a $\mathrm{U}(1)$ charge — so the framework has a working abelian Higgs mechanism and no non-abelian one.

### 5. The fermion row: why there is no chiral action

The carrier is a plane whose first closure is the ideal $S_+$, and it is one module, not two: the two chiral halves are the values of one operator — $L$ and $R$ are the two values of right multiplication by $\vec e_z$, not two separate spaces. The connection action is left multiplication, which does not read the letter: $(aQ)\vec e_z=a(Q\vec e_z)$ keeps the letter of its argument and applies the same element to both values, so a non-abelian local transformation acts on $L$ and $R$ with the same matrix — the definition of a vector-like coupling.

A chiral connection theory needs two different actions on the two values: the group acting on $L$ and differently, or not at all, on $R$. Left multiplication cannot do this, being one operator on one side on a module containing both letters; that is the whole obstruction, and it is a statement about the carrier and not about the completeness of the work. The abelian case is the exception, and it is the one the corpus has: a right multiplication *can* return two different factors on the two values, which is why the framework carries a chiral $\mathrm{U}(1)$ — the charge element $b$ with $q_L\neq q_R$ — and cannot carry a chiral $\mathrm{SU}(2)$.

### 6. The vector row, and what would break the theorem

The carrier is the vector part, and it is the adjoint: the action of the group on its own algebra is conjugation, the vector part is stable under it, the connection transforms in the adjoint as a connection must, and the covariant derivative $D_{\imath}\tilde\Xi=\partial/\partial R_{\imath}\tilde\Xi+i\kappa\,\mathcal{A}_{\imath}\tilde\Xi$ writes the coupling without a choice. That is the corpus's unusual strength and its ceiling at once: the one row where the algebra is exactly what the model needs is the row the model uses for its carriers, so the kinematics, self-couplings and algebra are correct while the matter and the scalar are not.

Two things would break the theorem, and neither is present, and neither is a matter of effort. A group that commutes with the Lorentz action: "representation is a function of spin" says the only available group is the one acting on the spinor index, an internal symmetry would need a label the Lorentz group does not see, and the algebra has no such label, since the same six Lorentz basis operators that generate the rotations generate the compact factor. And a second carrier for the same spin: if the algebra offered two inequivalent modules for spin half, one could put the doublet in one and the singlet in the other, but it does not, since the minimal left ideal is unique up to isomorphism and the commutant is a division algebra, so the module is simple.

## Five-Sentence Summary

1. The framework's symmetry group is the rotation group $\mathrm{Spin}(3)$ itself, so a field's representation is not chosen but read off its carrier, which is read off its spin.
2. The carriers are the line $\mathbb{R}e_t$ of dimension one, the spin-half plane whose closure is $S_+\cong\mathbb{C}^2$ of complex dimension two, and the vector part $\mathfrak{k}$ of real dimension three — trivial, spinor and adjoint.
3. The scalar row fails the model's need because the line is the centre and carries the trivial representation, which cannot break a non-abelian factor, though the abelian Higgs mechanism survives.
4. The fermion row fails because the connection acts by left multiplication, which keeps the letter and so applies the same matrix to both chiral values, making it vector-like; only a right multiplication can be chiral, which is why the corpus has a chiral $\mathrm{U}(1)$ and no chiral $\mathrm{SU}(2)$.
5. The vector row matches — conjugation on the vector part is the adjoint — which is why the gauge kinematics and self-couplings are right, and the theorem would break only given a group commuting with the Lorentz action or a second carrier for spin half, neither of which exists.

## One-Sentence Version

Because the framework's symmetry group is the spin group itself, each spin comes with exactly one possible representation — trivial on the line, vector-like on the ideal, adjoint on the vector part — so the scalar cannot be a doublet and the fermion cannot be chiral, while the gauge field is exactly right.

## What This Simplification Omits

- The summary, notation table, further reading, and the article's placement among the three sibling obstruction articles.

Kept: the claim, the why-it-matters paragraph and the is-not paragraph; the algebra dimension four and the two factors; the three carriers with their dimensions; the identity-not-theorem argument; the rotor description with $S^3$ and the axis choice; the dagger formula and its uniqueness among involutions; the two sectors with the $4+4=8$ census; the four-row operator table with all four formulas and ties; the three sector-preservation facts with the two $0$-of-$200$ checks and the automorphism defect; the half-angle versus full-angle contrast with the Peirce display and the $L_{\tilde u}$ caveat; the ideal family with $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ and the isomorphism remark; the generators with $f_{abc}=2\varepsilon_{abc}$; the full three-row table; the scalar-row argument with $\tilde Q(\xi e_t)\tilde Q^{-1}=\xi e_t$; the fermion-row argument with $(aQ)\vec e_z=a(Q\vec e_z)$ and the chiral-$\mathrm{U}(1)$ exception with $q_L\neq q_R$; the vector row with the covariant derivative; and the two ways the theorem could break.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
