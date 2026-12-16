# __$\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$: Two Sides, Six Generators, One Group (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/su2l-times-su2r-two-sides-six-generators-one-group.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The frame's doubled $\mathrm{SU}(2)$ is the algebra's own product at the element level, for free — $L(\mathfrak{k})\oplus R(\mathfrak{k})=\mathfrak{so}(4)$, dimension $3+3=6$, rank $2$, and $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R=\mathrm{Spin}(4)$ — with its two factors the self-dual and anti-self-dual halves of $\mathfrak{so}(4)$, distinguished by the sign of one bracket, and the same group acting on two different modules, of which only the second is a group factor.

What the article does not claim: that the algebra supplies a chiral connection theory — it does not, since one-sided multiplication is vector-like and the tie between an operator side and a spinor letter is not in the algebra; that failure is the *chiral wall*. And the question of why the low-energy group has one weak factor and not two belongs to hypercharge and the multiplet assignment, not to this article.

One word, five jobs: *left* and *right* name, in this corpus, the slot an operator acts on, the label of an element, the helicity of a field, the multiplication side in a product, and a group factor — so this article says *side* for the multiplication, *letter* for the chirality slot, and *factor* for the symmetry group.

## The Load-Bearing Ideas

### 1. The group, and its invariants

Complexified, the algebra is two commuting simple ideals,

$$
\mathfrak{sl}(2,\mathbb{C})\oplus\mathfrak{sl}(2,\mathbb{C}),\qquad \dim_{\mathbb{C}}=6,\qquad \operatorname{rank}=2,
$$

not simple — a semisimple group with a two-dimensional Cartan split into halves that cannot reach each other through the bracket. The compact real form is $\mathfrak{su}(2)\oplus\mathfrak{su}(2)$, of real dimension six, whose group is the double cover of $\mathrm{SO}(4)$:

$$
1\longrightarrow\mathbb{Z}_2\longrightarrow\mathrm{SU}(2)\times\mathrm{SU}(2)\xrightarrow{\ \rho\ }\mathrm{SO}(4)\longrightarrow1,
$$

built in this corpus from a pair of rotors acting on two sides, with $\ker\rho=\{\pm(\mathrm{I}_4,\mathrm{I}_4)\}$ and each factor carrying $s=\tfrac12$, whose addition rule gives $0$ and $1$ and nothing else.

The diagonal is the Lorentz group: $X\mapsto(X,X)$ is $\mathfrak{sl}(2,\mathbb{C})$, whose group covers the proper orthochronous Lorentz group. So the left–right group and the Lorentz group are the untied and the tied versions of one object, and the corpus builds the tie with the involution $*$.

### 2. The two sides in the algebra

With $\mathfrak{k}=\operatorname{span}_{\mathbb{R}}(\vec e_x,\vec e_y,\vec e_z)$, the rotor group enters the endomorphisms at three places:

$$
L(\mathfrak{k})=\operatorname{span}\{L_{\vec e_x},L_{\vec e_y},L_{\vec e_z}\},\quad R(\mathfrak{k})=\operatorname{span}\{R_{\vec e_x},R_{\vec e_y},R_{\vec e_z}\},\quad \mathrm{ad}(\mathfrak{k})=\operatorname{span}\{L_{\vec e_k}-R_{\vec e_k}\},
$$

$$
L(\mathfrak{k})\oplus R(\mathfrak{k})=\mathfrak{so}(4),\qquad \mathrm{ad}(\mathfrak{k})=\mathfrak{su}(3)\cap\mathfrak{so}(4).
$$

The group of the article is the first two together, at the element level, inside $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$:

$$
\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R=\exp\bigl(L(\mathfrak{k})\bigr)\times\exp\bigl(R(\mathfrak{k})\bigr)=\mathrm{Spin}(4),
$$

with no operator layer, no Clifford algebra and no imported object: the two factors are the two ends of one multiplication. They commute — $L_a$ and $R_b$ act on the two ends of the argument — so the group is a product and not a quotient, which is exactly what a left–right symmetric theory needs.

The self-dual split names the sides: on the six-dimensional space of two-forms, $\mathfrak{so}(4)=\Lambda^2_+\oplus\Lambda^2_-$ with $\star^2=\mathrm{id}$, and

$$
L(\vec e_x)=-\omega_1,\ L(\vec e_y)=-\omega_2,\ L(\vec e_z)=-\omega_3\in\Lambda^2_+,\qquad R(\vec e_x)=-\tau_1,\ R(\vec e_y)=-\tau_2,\ R(\vec e_z)=-\tau_3\in\Lambda^2_-,
$$

with brackets

$$
[L(\vec e_x),L(\vec e_y)]=2L(\vec e_z),\qquad [R(\vec e_x),R(\vec e_y)]=-2R(\vec e_z).
$$

The sign difference is the mirror: the two triples obey the same table with opposite sign, so the two factors are mirror images and not relabellings; the left factor rotates the self-dual planes, the right the anti-self-dual ones, and the Hodge star exchanges them. So the group means this in the algebra: the rotation group of the four-dimensional carrier, split into the half acting on self-dual planes and the half on anti-self-dual ones — the two angles of a four-dimensional rotation made into two groups.

### 3. The sandwich, and the tie that gives the Lorentz group

On an element the two sides act by

$$
\tilde Q\longmapsto g_L\,\tilde Q\,g_R^{*},\qquad g_L,g_R\in\mathbb{H}^1,
$$

and a central value is invariant under the diagonal $g_L=g_R$. Setting $g_R=g_L^{*}$ instead is the tie, which the corpus's Hermitian pair supplies:

$$
\mathrm{Hp}_{\tilde Q}=L_{\tilde Q}R_{\tilde Q^{*}},\qquad\text{unit-norm slice: } \mathrm{SL}(2,\mathbb{C})\longrightarrow\mathrm{SO}_{+}(1,3)\ \text{twofold}.
$$

So the corpus contains both groups and the difference between them is one involution: untie the two sides and the group is $\mathrm{SU}(2)\times\mathrm{SU}(2)$ — $\mathrm{Spin}(4)$, Euclidean, two parameters modulo the rescaling $\tilde Q\to\digamma_{\mathrm{cfm}}\tilde Q$, $\tilde Q_2\to\digamma_{\mathrm{cfm}}^{-1}\tilde Q_2$; tie them by Hermitian conjugation and it is the Lorentz group, one parameter on the unit slice. Physics uses the tied version for spacetime and the untied version for internal symmetry, and the arithmetic is the same in both.

### 4. One group, two modules

A group is not a physical symmetry until a module is named, and this group acts on two modules that are not the same physics. The first is the carrier: $\mathbb{B}$ itself, real dimension eight, with the vector part $\mathfrak{k}$ of dimension three carrying the adjoint action, where the group is $\mathrm{Spin}(4)_E$ on the four-dimensional real carrier — a spacetime group whose indices are spacetime indices. The second is the operator algebra $\mathcal{E}_{\mathbb{C}}=\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}$, of complex dimension sixteen, where the two tensor factors are the two sides,

$$
\mathbb{B}_L=\{\mathrm{I}_2\otimes A\},\qquad \mathbb{B}_R=\{B^{\mathsf{T}}\otimes\mathrm{I}_2\},\qquad \mathbb{B}_L\cap\mathbb{B}_R=\mathbb{C}\,\mathrm{I}_4,
$$

and an $\mathrm{SU}(2)$ on the first factor with an $\mathrm{SU}(2)$ on the second are internal factors acting on a sixteen-dimensional multiplet of states, not on a coordinate — the module the frame uses.

The third case decides everything: one-sided action on matter, $L(\mathfrak{k})$ alone, is internal, built, and *not chiral*. One-sided multiplication acts on both letters alike, because $L_{\tilde Q}$ carries no information about which letter of its argument it multiplies; the general statement is the chiral wall — among one-sided multiplications, those respecting a value split commute with the chirality operator, and that centraliser is abelian — so abelian and chiral is available at the centre, non-abelian and vector-like at $L(\mathfrak{k})$, and non-abelian *and* chiral is not. A left–right model asks for one non-abelian factor per value, which requires the two-sided structure and the tie *side* $\leftrightarrow$ *letter*; the corpus has the two sides and the two letters and does not exhibit the map, so the frame's chirality is put in by the assignment of multiplets — a declaration — and not by the algebra.

### 5. Four roles in physics

| role | group | status in nature | broken by | what survives |
|---|---|---|---|---|
| spacetime rotations | $\mathrm{Spin}(4)_E$, or $\mathrm{SL}(2,\mathbb{C})$ when tied | exact, local | nothing | the Lorentz group |
| chiral symmetry of the strong sector | $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ | exact in the two-flavour chiral limit | quark masses and the condensate | $\mathrm{SU}(2)_V$, the pions as Goldstones |
| custodial symmetry of the scalar sector | $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$, global and accidental | approximate | the mass splittings | $\mathrm{SU}(2)_V$, hence $\rho=1$ |
| local electroweak left–right | $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ | not observed | its own breaking scale | $\mathrm{SU}(2)_L$ |

Role one: the rotation group of four dimensions, the Euclidean partner of the Lorentz group; the weak interaction's maximal parity violation is a statement about the internal factors and has nothing to do with this role. Role two: with two light flavours the strong interaction has an approximate global symmetry of this shape, spontaneously broken to the diagonal, the pions being the three Goldstones of the broken half — carried by the corpus as the nonlinear sigma field with $\tilde Q\mapsto g_L\tilde Qg_R^{*}$. Role three: the scalar sector's accidental global symmetry, the vacuum value $(0,v)$ invariant under the diagonal, which ties the two masses,

$$
\rho=\frac{M_W^2}{M_Z^2\cos^2\theta_W}=1\quad\text{at tree level, to a part in a thousand,}
$$

recomputed in the corpus from a quaternion-valued scalar whose central vacuum is invariant under the diagonal subgroup. Role four, the only one not realised: the two sides promoted to local symmetries with their own connections — nothing in the data requires it and nothing excludes it above its breaking scale. Three of the four roles are realised, and what the table settles here is narrower and enough: the group is native, and only its use is a choice.

### 6. What the group costs, and what would settle the fourth role

The alphabet is $\mathrm{SU}(2)$ and a circle, and a factor that is a copy of the alphabet costs nothing. The element layer's compact subalgebra is $\mathfrak{u}(2)=\mathfrak{su}(2)\oplus\mathfrak{u}(1)$, dimension four — one $\mathrm{SU}(2)$ and one circle — and two sides give two $\mathrm{SU}(2)$'s because the second is the other family; with the central circle the group $\mathrm{SU}(2)^2\times\mathrm{U}(1)$ has dimension $7$ and rank $3$, still free. The spatial block costs a layer, since $\mathfrak{su}(3)$ needs dimension eight against the four available; $\mathrm{SU}(4)$ has dimension $15$ and rank $3$ at one layer up; $\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)$ has dimension $12$ and rank $4$ and is over budget, since $A_2\oplus A_1$ does not sit in $A_3$; and $\mathrm{SO}(10)$ has dimension $45$ against the $32$ of $\mathfrak{u}(4)\oplus\mathfrak{u}(4)$, so it is not available. The doubling is not an accident of naming: one factor is the self-dual half of a four-dimensional rotation and the other the anti-self-dual half, and the carrier's dimension is four, so the split is canonical.

What would settle role four: a resonance of the right-handed charged boson decaying to a lepton and a heavy neutral, the cleanest signal; a right-handed charged current at low energy, appearing as a $V+A$ admixture in beta and muon decay; neutrinoless double beta decay, needing the heavy Majorana neutral the group supplies; and a measured departure from $\rho=1$, breaking the custodial diagonal. The corpus's missing object is one object: a *chiral carrier*, a map tying the operator side to the spinor letter, so that one side acts on one letter and the other side on the other — with it the multiplet assignment becomes a construction instead of a declaration. What the group does not need is any new algebra, layer, exceptional structure or octonion: it is present, of dimension six, at the element level, split into self-dual and anti-self-dual halves by explicit computation, with the two factors commuting and each a copy of the algebra's own rotor group.

## Five-Sentence Summary

1. The two one-sided families of the rotor part give $L(\mathfrak{k})\oplus R(\mathfrak{k})=\mathfrak{so}(4)$ of dimension $3+3=6$ and rank $2$, so $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R=\mathrm{Spin}(4)$ sits in the algebra at the element level with no operator layer.
2. The two factors are the self-dual and anti-self-dual halves, distinguished by brackets $+2$ against $-2$ and by $\omega_{\imath}$ against $\tau_{\imath}$, so they are mirror images rather than copies.
3. Tying the sides by $g_R=g_L^{*}$ rather than the diagonal $g_L=g_R$ turns $\mathrm{Spin}(4)$ into the Lorentz group, $\mathrm{SL}(2,\mathbb{C})\to\mathrm{SO}_{+}(1,3)$ twofold, so the left–right group and the Lorentz group are one object tied or untied.
4. The group acts on two modules — the eight-real carrier, where it is spacetime, and the sixteen-complex tensor factors, where it is internal — and the one-sided action is vector-like, which is the chiral wall that keeps chirality a declared assignment.
5. Three of four physical roles are realised — spacetime rotations, the strong sector's chiral symmetry, and the custodial symmetry giving $\rho=1$ to a part in a thousand — while the local left–right symmetry is unobserved, bounded only from below.

## One-Sentence Version

The doubled $\mathrm{SU}(2)$ is $\mathrm{Spin}(4)$ realised for free as the two one-sided rotor families of the algebra, self-dual against anti-self-dual, which becomes the Lorentz group when the sides are tied, and which cannot supply a chiral gauge theory because one-sided multiplication is vector-like.

## What This Simplification Omits

- The summary, notation table, further reading, the introduction's order paragraph, the checks table in full, and the section "Distinctions That Are Easy to Lose" beyond the points absorbed above.

Kept: the claim and the three-line answer with dimension $6$ and rank $2$; the does-not-claim paragraph on the chiral wall and hypercharge; the five-jobs vocabulary of *left* and *right*; the two-ideal algebra with $\dim_{\mathbb{C}}=6$ and rank $2$; the compact form and the covering sequence with $\ker\rho=\{\pm(\mathrm{I}_4,\mathrm{I}_4)\}$; the $s=\tfrac12$ addition rule giving $0$ and $1$; the diagonal being $\mathfrak{sl}(2,\mathbb{C})$ and the Lorentz group; the three addresses with $\mathrm{ad}(\mathfrak{k})=\mathfrak{su}(3)\cap\mathfrak{so}(4)$; the boxed element-level group; the commuting argument; the self-dual split with $\star^2=\mathrm{id}$, the $\omega_{\imath}$ and $\tau_{\imath}$ assignments, and both brackets; the mirror reading; the sandwich and the $\mathrm{Hp}_{\tilde Q}$ tie with the twofold cover; the two-parameter untied case with its rescaling; the two modules with $\dim_{\mathbb{R}}8$ and $\dim_{\mathbb{C}}16$ and the $\mathbb{B}_L$, $\mathbb{B}_R$ definitions; the one-sided vector-like case and the chiral-wall argument; the module/letter tie as the missing object; the full four-role table with what breaks each and what survives; $\rho=1$ to a part in a thousand; the cost ledger with $7$/$3$, $8$ against $4$, $15$, $12$/$4$ over budget, and $45$ against $32$; the canonical self-dual justification; the four observations; the chiral-carrier requirement; and the closing "what the group does not need".
