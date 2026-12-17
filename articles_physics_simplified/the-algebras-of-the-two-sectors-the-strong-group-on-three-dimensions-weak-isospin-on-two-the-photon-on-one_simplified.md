# __The Algebras of the Two Sectors: The Strong Group on Three Dimensions, Weak Isospin on Two, the Photon on One (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-algebras-of-the-two-sectors-the-strong-group-on-three-dimensions-weak-isospin-on-two-the-photon-on-one.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Each sector is a pair — an algebra and a module — so $\mathfrak{su}(3)$ of dimension $8$ acts on $\mathbb{C}^3$, $\mathfrak{su}(2)_L\oplus\mathfrak{su}(2)_R$ of dimension $3+3$ acts on $\mathbb{C}^2\oplus\mathbb{C}^2$, and $\mathfrak{u}(1)_{B-L}$ of dimension $1$ acts on the singlet line, with $9+3+3=15\to9+3=12\to9$ and the two derived abelian factors $\mathfrak{u}(1)_Y=\langle T_{3R}+\tfrac12(B-L)\rangle$ and $\mathfrak{u}(1)_{\mathrm{em}}=\langle T_{3L}+Y\rangle$.

The single idea: the algebra alone does not name the sector, because $\mathfrak{su}(2)_L$ and $\mathfrak{su}(2)_R$ are the same algebra and what distinguishes them is which doublet they act on. And of the two non-abelian factors only the weak ones come from the biquaternion algebra — the rotors are a copy of $\mathrm{SU}(2)$ — while the strong algebra is posited as an algebra on three of the carrier's four dimensions.

What the article does not establish: no coupling, no dynamics, no spectrum. And the ceiling: the biquaternion algebra has three imaginary units and its rotors form $\mathrm{SU}(2)$, it has no eight-dimensional compact real form, so the strong algebra is an input.

## The Load-Bearing Ideas

### 1. The inventory: two sectors, six algebras, three of them at the bottom

| sector | algebra | dimension | module | where it comes from |
| --- | --- | --- | --- | --- |
| strong | $\mathfrak{su}(3)$ | $8$ | $\mathbb{C}^3\subset\mathbb{C}^4$ | posited on the triplet |
| strong, abelian | $\mathfrak{u}(1)_{B-L}$ | $1$ | the singlet line | the surviving $\mathrm{SU}(4)$ Cartan |
| electroweak, left | $\mathfrak{su}(2)_L$ | $3$ | $\mathbb{C}^2_L$ | the rotor algebra |
| electroweak, right | $\mathfrak{su}(2)_R$ | $3$ | $\mathbb{C}^2_R$ | the rotor algebra |
| electroweak, hypercharge | $\mathfrak{u}(1)_Y$ | $1$ | the whole generation | derived: $T_{3R}+\tfrac12(B-L)$ |
| electromagnetic | $\mathfrak{u}(1)_{\mathrm{em}}$ | $1$ | one dimension per charge | derived: $T_{3L}+Y$ |

The reading: the strong sector is $\mathfrak{su}(3)\oplus\mathfrak{u}(1)_{B-L}$ at $M_{\mathrm{VR}}$ and $\mathfrak{su}(3)$ alone at the bottom, because $B-L$ is absorbed into hypercharge by the same restructuring that broke it; the electroweak sector is $\mathfrak{su}(2)_L\oplus\mathfrak{su}(2)_R\oplus\mathfrak{u}(1)_{B-L}$ at $M_{\mathrm{VR}}$ and $\mathfrak{su}(2)_L\oplus\mathfrak{u}(1)_Y$ at the bottom; the electromagnetic sector is one $\mathfrak{u}(1)$.

### 2. The strong group: $\mathfrak{su}(3)$ on three dimensions

Eight generators, one module, and a statement about what they can see. The algebra acts on $\mathbb{C}^3$, the triplet left by the split $\mathbf{4}\to\mathbf{3}\oplus\mathbf{1}$; its eight generators are the two diagonal ($\lambda_3$, $\lambda_8$) and six off-diagonal Gell-Mann directions, and they annihilate the singlet line:

$$
\mathfrak{su}(3)=\{X\in\mathfrak{su}(4):\ Xe_t=0\}.
$$

The module is the triplet: every quark field is a vector in it, every gluon is an endomorphism of it, and no strong-sector object carries an index outside it. What the strong group cannot see: it is blind to the lepton line and blind to both weak factors, and that blindness is not an accident of the embedding but the content of $Xe_t=0$, which says the algebra annihilates the fourth direction — every statement about the block's blindness reduces to that equation.

Why the algebra is posited: the biquaternion algebra has three imaginary units and its rotors form $\mathrm{SU}(2)$, it has no eight-dimensional compact real form, so no amount of reading the algebra produces $\mathfrak{su}(3)$ acting on three complex dimensions — the strong algebra is an input, the model declares a $\mathfrak{su}(3)$ on the triplet, and everything downstream is consistent with that declaration rather than derived from it.

### 3. Weak isospin: two copies, two modules, one algebra

The isomorphism is not the physics — this is the distinction the sector lives or dies by. The algebra: $\mathfrak{su}(2)$ is spanned by three generators obeying $[T_a,T_b]=i\varepsilon_{abc}T_c$, and the model has two copies, one per weak factor; as abstract algebras they are isomorphic, and as subalgebras of $\mathfrak{su}(4)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(2)$ they are different subspaces.

The two modules: the left copy acts on $\mathbb{C}^2_L$ and the right on $\mathbb{C}^2_R$, and the carrier sees neither, since both weak factors are external to the $\mathbf{4}$ and act on the two-index structure $(\mathbf{2},\mathbf{1})$ and $(\mathbf{1},\mathbf{2})$ — so the copies are told apart by their modules and by nothing else.

The rotor identification: each copy is the rotor algebra of the biquaternion algebra — a unit quaternion rotates, three imaginary units span the rotation algebra, and the group is $\mathrm{SU}(2)$; this is the one place where the two sectors differ in provenance, since the weak algebras are read off the algebra and the strong one is not.

The parity exchange: the two copies are exchanged by the $L\leftrightarrow R$ swap, which is parity in this frame — a model with one copy has parity violated explicitly, a model with two and a vacuum that treats them unequally has it violated spontaneously, and that distinction is what makes the left–right model a different claim from the Standard Model.

### 4. The abelian factors: two of the three are derived, the third is a limit

$B-L$, a Cartan direction: not a factor of the top group but the diagonal of $\mathfrak{su}(4)$ orthogonal to $\mathfrak{su}(3)$,

$$
\mathfrak{u}(1)_{B-L}=\bigl\langle \operatorname{diag}(-1,\tfrac13,\tfrac13,\tfrac13)\bigr\rangle,
$$

which becomes a factor only after the first breaking.

$Y$, a diagonal subgroup of two factors: hypercharge is the span of $T_{3R}+\tfrac12(B-L)$, so $\mathfrak{u}(1)_Y$ is a one-dimensional subspace of $\mathfrak{su}(2)_R\oplus\mathfrak{u}(1)_{B-L}$ and not a factor of anything. Geometrically it is the diagonal subgroup along which the two phases turn together, with the $B-L$ parameter at half the rate of the $T_{3R}$ one, and the weight $\tfrac12$ is not a second parameter but one number written on two normalisations of one direction — which is why $g_Y$ is not independent at the breaking scale, being fixed by $g_R$ and $g_{B-L}$ through the normalisation of the combination.

The counting, which is the sharp form of the same statement: four generators survive to the Standard Model and they draw on five raw directions.

| Standard Model generator | count | drawn from |
| --- | --- | --- |
| $W_{L,1},W_{L,2},W_{L,3}$ | $3$ | $\mathrm{SU}(2)_L$, as a factor |
| $Y$ | $1$ | one direction of $\mathrm{SU}(2)_R$ and one of $\mathrm{SU}(4)$, mixed |

The surplus is not an error in the count: the two neutral raw directions span a plane, $Y$ is one direction in it, and the orthogonal direction is a physical state, the $Z_R$, which becomes massive at $M_{\mathrm{VR}}$ — so the step $5\to4$ is the step in which one connection acquires a mass, entirely inside that plane.

And the vacuum is a vector, not a line: $T_{3R}$ gives $+\tfrac12$ on $v_Ce_\uparrow$ and $B-L$ gives $-1$, so neither annihilates it and the kernel is the single combination $Y$. The line count and the generator count disagree and both are right: a doublet has one line up to phase, so the line stabiliser is $\mathrm{U}(1)_R$ and the step reads $3\to1$; the generator that survives is one of the four directions of $\mathfrak{su}(2)_R\oplus\mathfrak{u}(1)_{B-L}$, so the step reads $4\to1$ — a stabiliser of a vector is smaller than the stabiliser of its line, and a scalar vacuum is a vector.

$Q$, a combination of a combination: the electric charge is the span of

$$
T_{3L}+Y=T_{3L}+T_{3R}+\tfrac12(B-L),
$$

the unique direction annihilated by both vacuum lines, which is why it survives — the two conditions $Q\Xi_0=0$ and $QH_0=0$ leave exactly one dimension among the five Cartan directions of $B-L$, $T_{3L}$ and $T_{3R}$.

The rank budget, read as an algebra statement: $3\to5\to4\to3$, the Cartan rank of the residual algebra, computed as the dimension of the maximal torus that survives. The first step adds two directions, because the two weak $\mathrm{SU}(2)$ factors arrive at $M_{\mathrm{VR}}$ — the right with the doublet index, the left by the separate chiral assumption — and bring their Cartans, while the sextet that leaves is off-diagonal and removes no torus direction. The second removal is in the same vacuum as the first: the right factor is broken by the doublet index of the same field, so the rank is five at $M_{\mathrm{VR}}$ and four immediately below it. The third removes $T_{3L}$ and $Y$ and keeps their sum, at $v$.

### 5. The photon on one dimension

The module of the last algebra is one-dimensional, and that is what *on one* means: a $\mathrm{U}(1)$ acts on a one-dimensional complex space by a phase $e^{i\alpha Q}$, so the module of $\mathfrak{u}(1)_{\mathrm{em}}$ is one complex dimension for each value of $Q$, and the algebra is a single number times the identity on it.

Why this is not a triviality: it fixes what the photon can and cannot do — it cannot change a charge, so it cannot connect two different species; it cannot change the triplet index, so it commutes with $\mathfrak{su}(3)$; and it cannot change the generation, so it is diagonal in flavour; every selection rule of electromagnetism is the one-dimensionality of the module written out.

The photon as a direction in a three-dimensional space: the algebra is one-dimensional, but the field that realises it is a particular vector in the three-dimensional neutral space spanned by $W_{L,3}$, $W_{R,3}$ and $B$ — the one dimension is the algebra's, the three-dimensional space is the neutral block's, and the map between them is the mixing, which is why *the photon is a mixture* and *the photon's algebra is one-dimensional* are both true and do not contradict. One statement is about the module, the other about the basis.

### 6. What the reduction loses

Six dimensions at the first step, six at the second and third, and the losses are not all of a kind.

The first loss, triplet–lepton mixing: the six leptoquark directions of $\mathfrak{su}(4)/(\mathfrak{su}(3)\oplus\mathfrak{u}(1))$ are the endomorphisms that map the lepton line to the triplet and back; they carry a triplet index, they carry $B-L=\pm\tfrac43$, and no residual algebra contains them — their module structure under the residual group is a non-singlet pair, which is why they can be integrated out covariantly rather than dropped. The second loss, the right-handed charged pair: $\mathfrak{su}(2)_R/\mathfrak{u}(1)_R$ is two-dimensional and carries $T_{3R}=\pm1$ in the adjoint, so below $M_{\mathrm{VR}}$ no operator rotates the members of a right doublet into each other, no mass term can be forbidden by that symmetry, and the observed splitting is allowed. The third loss, the left-handed charged pair and the neutral mixing: $(\mathfrak{su}(2)_L\oplus\mathfrak{u}(1)_Y)/\mathfrak{u}(1)_{\mathrm{em}}$ is four-dimensional — the two $W_\pm$ and the two directions that become $Z$ and the photon — and the one that survives is the combination annihilating both vevs.

What is not lost: $\mathfrak{su}(3)$ and $\mathfrak{u}(1)_{\mathrm{em}}$ are subalgebras at every stage, and $B-L$ is a factor at $M_{\mathrm{VR}}$, absorbed into hypercharge by the same vacuum, so it survives no interval of its own — the claim that the strong group is a stabiliser at every scale is exactly $\mathfrak{su}(3)\subset\mathfrak{h}_i$ for all three $\mathfrak{h}_i$.

## Five-Sentence Summary

1. A sector is an algebra plus a module, so the inventory runs $\mathfrak{su}(3)$ of dimension $8$ on $\mathbb{C}^3$, two $\mathfrak{su}(2)$ of dimension $3$ each on $\mathbb{C}^2_L$ and $\mathbb{C}^2_R$, and three $\mathfrak{u}(1)$ of dimension $1$.
2. The strong algebra is posited, since the rotors give only $\mathrm{SU}(2)$ and $\mathfrak{su}(3)=\{X\in\mathfrak{su}(4):Xe_t=0\}$ is a declaration; the weak algebras are read off the rotors.
3. The two weak copies are told apart by their modules alone, since they are the same algebra, and their $L\leftrightarrow R$ exchange is parity.
4. $B-L$ is a Cartan direction that becomes a factor only after the first breaking, $Y=T_{3R}+\tfrac12(B-L)$ is a diagonal subspace of two factors, and $Q=T_{3L}+Y$ is the one direction annihilated by both vacuum lines.
5. The dimension falls $15\to12\to9$ with losses at each step — the sextet at $\pm\tfrac43$, the right-handed pair, and the left-handed pair with the neutral mixing — while $\mathfrak{su}(3)$ and $\mathfrak{u}(1)_{\mathrm{em}}$ survive throughout.

## One-Sentence Version

Each sector is an algebra and a module: $\mathfrak{su}(3)$ posited on three dimensions, two rotor-derived $\mathfrak{su}(2)$s on two copies told apart only by their modules, and derived $\mathfrak{u}(1)$s down to a photon whose algebra is one-dimensional while its field is a direction in a three-dimensional neutral space.

## What This Simplification Omits

- The checks table, the summary of notation, further reading and the distinctions section; the details of the compact-sector argument that rules out $\mathfrak{su}(3)$ among the biquaternion operators; the connection article's derivation of $g_Y$; and the $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ article's treatment of the parity exchange.

Kept: the claim with all six dimensions and the two derived factors; the algebra-versus-module single idea; the no-coupling/no-dynamics qualification and the compact-sector ceiling; the six-row inventory table; the reading of the table at $M_{\mathrm{VR}}$ and at the bottom; the $\mathfrak{su}(3)$ definition with $\lambda_3$ and $\lambda_8$; the module statement; the blindness equation $Xe_t=0$; the posited-algebra argument from the rotors; the $[T_a,T_b]=i\varepsilon_{abc}T_c$ statement; the two modules with $(\mathbf{2},\mathbf{1})$ and $(\mathbf{1},\mathbf{2})$; the rotor identification; the parity exchange and the explicit/spontaneous distinction; the $B-L$ diagonal display; the $Y$ span with the half-rate remark and the $g_Y$ relation; the four-of-five counting table; the $Z_R$ and the $5\to4$ step; the vector-versus-line stabiliser with $+\tfrac12$, $-1$, $3\to1$ and $4\to1$; the $Q$ display and the five Cartan directions; the $3\to5\to4\to3$ rank budget with all three steps; the $\mathrm{U}(1)$ phase action; the three selection rules; the photon-as-direction paragraph; all three losses with the dimensions six, two and four and the $\pm\tfrac43$ sextet; and the not-lost statement with $\mathfrak{su}(3)\subset\mathfrak{h}_i$.
