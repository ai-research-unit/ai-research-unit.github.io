# __The Primordial Model: Four Lines, Fifteen Generators, One Declaration (simplified)__

----> <a href="../articles_physics/the-primordial-model-four-lines-fifteen-generators-one-declaration.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The model is one simple group — $G=\mathrm{SU}(4)$, $\dim_{\mathbb R}\mathfrak{g}=15$, $\operatorname{rank}\mathfrak{g}=3$, one coupling $g_4$ — built as twelve planes and three diagonals, acting on a formal copy of the four-line carrier, with one thing the algebra does not say: which of the four lines is the lepton. This one-group model recovers the Standard Model below $M_{\mathrm{VR}}$: the breaking $\mathrm{SU}(4)\to\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$ reaches the octet and $B-L$, the weak factors arrive at $M_{\mathrm{VR}}$ — the right triplet on the stage doublet's right index, the left triplet by the separate chiral assumption — and hypercharge $Y=T_{3R}+\tfrac12(B-L)$ leaves the Standard Model in the interval, and the electroweak vacuum at $v$ leaves rank three (rank chain $3\to5\to4\to3$).

$$
\underbrace{15}_{16-1}=\underbrace{12}_{\text{six pairs}\times2}+\underbrace{3}_{\text{diagonals}}
$$

## The Load-Bearing Ideas

### 1. Fifteen, and why no factor exists

Six pairs, two arrays per pair, three diagonals: there are $\binom42=6$ pairs of the four indices, each pair carries a real plane $A_{jk}$ and an imaginary plane $iS_{jk}$ (twelve arrays), and the four diagonal cells lose the trace and leave three generators $iM_x,iM_y,iM_z$ — so $16=1+15$. A product of factors would need one grid per factor and a trace to remove from each; one group needs one grid, and one trace removed from its sixteen cells gives the fifteen.

$\mathfrak{su}(4)$ is simple: close any single generator under brackets with the whole algebra and the closure is all fifteen — so no proper ideal, no invariant subspace, no splitting to split along, and no factor. The fifteen are one adjoint. The octet is not a piece of them: it is the algebra of the rung below, $\mathrm{SU}(3)=\mathrm{Stab}_{\mathrm{SU}(4)}(\mathbb C e_t)$, which the vacuum supplies at $M_{\mathrm{VR}}$ by fixing a line and deleting the seven directions that move it.

### 2. The matter content: eight Weyl fields, four Dirac fermions, and an anomaly that cancels by pairing

$$
\mathbf4\oplus\bar{\mathbf4},\qquad 4+4=8 .
$$

**The quartet and its conjugate, and nothing else.** Four states in the quartet, four in the conjugate, eight Weyl fields — and pairing each $\mathbf4$ with a $\bar{\mathbf4}$ gives **four Dirac fermions**. There is no second index, no multiplicity, no label on the matter beyond the four lines: the group supplies one quartet, its conjugate, and no further slot.

**Why the conjugate is not optional.** The cubic index is $+1$ on the $\mathbf4$ and $-1$ on the $\bar{\mathbf4}$, so a single quartet is anomalous and there is nothing to cancel it with: $1(+1)+1(-1)=0$. Consistency forces the pair, and the pair is also where the antiparticles live — $\bar{\mathbf4}$ is a different module from $\mathbf4$, with its own indices and charges.

**What the count is not.** One generation's worth of content, with nothing said about how many generations there are. And not a doubling: the four in the conjugate are the antiparticles of the four, not a second copy of them.

**A larger content is possible and is not this one.** $2\cdot\mathbf4\oplus2\cdot\bar{\mathbf4}$, sixteen states, also cancels its anomaly term by term. That is a declaration about what the matter contains, and this article does not make it; what follows from the group and from consistency is eight.

**The anomaly.** The cubic coefficient is $1(+1)+1(-1)=0$, zero by pairing and not by numerical accident, and every mixed coefficient vanishes too because there is one factor and nothing to mix with. No trace is computed, because none is needed.

### 3. One covariant derivative, one coupling, and the mass table

$$
D_{\imath}=\partial_{\imath}-ig_4\sum_{a=1}^{15}A_{a,\imath}t_a ,
$$

one sum, fifteen fields, one coupling — three factors would bring three sums and three couplings, and here there is one of each and no ratio to fix. The canonical generators $t_a$ are Hermitian with $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$, and the printed fifteen are not yet that set: they are Gaussian-integer arrays of norm two, orthogonal on every pair except the three of the diagonal frame, where $\operatorname{tr}(M_jM_k)=2\delta_{jk}+(1-\delta_{jk})$; the orthogonal frame is one integer rotation away, $A_j=\sum_kM_k-2M_j$, of norm $4$ with $\operatorname{tr}(A_jA_k)=4\delta_{jk}$ — so the passage to the $t_a$ is a factor $i$, one rotation of the three diagonal directions and a rescaling, and a rescaling alone cannot remove those three $+1$ entries. Every index is low, the quartet metric being $\delta_{\imath\jmath}=(1,1,1,1)$; the label $a$ is a name and not a frame slot; and the spacetime index never mixes with it.

Masses by array, with $M^{2}=2v^{2}[D,[D,\cdot\,]]$ and the condensate $iD=\operatorname{diag}(-3i,i,i,i)$:

| the arrays | count | above $M_{\mathrm{VR}}$ | below $M_{\mathrm{VR}}$ |
|---|---|---|---|
| $A_{ta}$, $iS_{ta}$, $a=x,y,z$ | $6$ | $0$ | $32v^{2}$ |
| $A_{bc}$, $iS_{bc}$, $b<c$ in $x,y,z$ | $6$ | $0$ | $0$ |
| $iM_x,iM_y,iM_z$ | $3$ | $0$ | $0$ |

The table is by array and not by block, because the blocks are a choice: above $M_{\mathrm{VR}}$ all fifteen are massless, since no vacuum has formed and $M^2$ has nothing to act with; below it six are heavy and nine massless, and the six are the ones that touch the lepton line. A reader who sorts the fifteen into three blocks before reading this table has made the choice $D$ makes, one section early. No $W$, no $Z$, no photon in this list: those need the weak factors, which arrive at $M_{\mathrm{VR}}$, and the four decades between the strong and electroweak scales are what one $g_4$ runs into — the matching becomes a prediction rather than a fit.

### 4. The real $\mathfrak{so}(4)$ inside the fifteen, and why it is not the weak sector

Left and right multiplication by the imaginary units give two commuting triples, $\mathfrak{k}_L=\{L_{\vec e_a}\}$, $\mathfrak{k}_R=\{R_{\vec e_a}\}$, with $[L_{\vec e_a},R_{\vec e_b}]=0$; each is three real dimensions, together six, and that six is exactly the span of the six real antisymmetric plane arrays — with $T_{L,x}=-\tfrac12(A_{tx}+A_{yz})$ and $T_{R,x}=-\tfrac12(A_{tx}-A_{yz})$, cyclic, so the two descriptions are one subspace written twice. It is a real subalgebra with $\dim_{\mathbb R}=6$ and rank $2$, and not a second factor: a factor is a group multiplying the fields, and this is a subspace of the algebra — the difference between rank three and rank five. The condensate makes it straddle the restructuring: three of its six planes are heavy at $32v^2$ and three are massless, so a half of it — being half of one plane and half of the other — is a sum of a heavy and a massless vector, a coherence and not a particle. That single fact is why the six arrays could never be the weak bosons. Three different sixes, and only the first two are even inside the fifteen: the six planes close; the six that move $e_t$ do not close, since $[A_{tx},A_{ty}]=-A_{xy}$ lies outside them; and the six weak generators close by assumption, not by arithmetic. The match is a match of number and nothing else — and the honest sentence is that the fifteen contains a six-dimensional real subalgebra that looks like a weak sector and behaves like one under every operation except the three that matter: it does not close on the mixed six, its charges are thirds rather than integral, and its directions are half heavy.

### 5. The carrier is a copy, and here is the theorem

The objection: if $\mathrm{SU}(4)$ acts on the same four dimensions as the Lorentz action, the two must commute, and the internal factor would have to sit in the commutant where there is no room.

$$
\mathfrak{su}(4)\cap\{X:[X,L_{\vec e_a}]=0\}=\operatorname{span}\{R_{\vec e_x},R_{\vec e_y},R_{\vec e_z}\}\cong\mathfrak{su}(2),\qquad\dim_{\mathbb R}=3 .
$$

Three counts: first, by Schur's lemma the commutant of $L(\mathbb B)\cong M_2(\mathbb{C})$ on $\mathbb{C}^2\otimes\mathbb{C}^2$ is $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^2)$, real dimension eight, and it is exactly $R(\mathbb B)$; second, of those eight, four are anti-Hermitian ($R_{\vec e_a}$ with $R_i=i\,\mathrm{I}_4$); third, $\operatorname{tr}R_i=4i\ne0$, so $R_i$ is excluded by tracelessness, leaving three real dimensions — $\mathfrak{su}(2)$. So the ceiling is $\mathrm{SU}(2)$, attained by $\mathfrak{k}_R$, and a ceiling of dimension three forces the tensor product: $(\text{internal }\mathbf{4})\otimes(\text{spinor})$ with $\mathbf{4}_{\mathrm{int}}\cong\mathbb{C}e_t\oplus B_V$. The internal quartet is a formal copy of the carrier: it inherits the split, because the split is canonical, and it does not inherit the Lorentz action, because it must not — $M_4(\mathbb{C})$ cannot host two large commuting compact groups, a fact about dimension. And the consequence is negative: the vacuum does not preserve the commutant's $\mathfrak{su}(2)$ — on $D=\operatorname{diag}(-3,1,1,1)$, $[D,T_{R,x}]=2(E_{tx}+E_{xt})\ne0$ — so it is broken at $M_{\mathrm{VR}}$ and its three directions are not mass eigenstates either: the commutant supplies a distinguished $\mathfrak{su}(2)$ and not a weak factor.

### 6. The chiral wall, now a theorem, and what is derived versus declared

A chiral connection theory needs an action of the group on a module and not on its conjugate; what this model has is one coupling multiplying the fifteen and a content that is a module beside its own conjugate, $\mathbf4\oplus\bar{\mathbf4}$. Such a sector has no chiral connection coupling at all, so the model is not chiral where the symmetry acts: not a caveat about a representation but a property of the model, proved by the same pairing that makes its anomaly vanish. Nothing has to be declared to make that true and nothing can be declared to make it false. What would count as the algebra supplying chirality — a one-sided action of the algebra on a chiral spinor module — remains the corpus's open problem, unchanged.

| item | where it comes from | status |
|---|---|---|
| $\mathrm{SU}(4)$ | the unitary group of the carrier | derived, given the carrier |
| the split $\mathbf4=\mathbf1\oplus\mathbf3$ | $\mathbb{C}e_t\oplus B_V$ | derived, and the only canonical one |
| the identification with the quark–lepton quartet | — | declared (A) |
| the eight | $\mathbf4\oplus\bar{\mathbf4}$, forced by the cubic anomaly | derived, given that the fermions are in the quartet |
| the four Dirac fields | each $\mathbf4$ paired with a $\bar{\mathbf4}$ | derived, given the eight |

The declaration is one thing — which of the four lines is the lepton — and it adds no block to the fifteen and moves no eigenvalue. The old legitimacy test, that a group is legitimate only if its generators are elements of $\mathbb{B}$, is wrong and must go: a generator is an element of $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$, the sixteen words $e_{\imath}[\,]e_{\jmath}=L_{e_{\imath}}R_{e_{\jmath}}$ are a basis of it, and the length of a generator is the rank of its coefficient array, bounded by four; only the central phase is in the algebra, and the rest are endomorphisms at length one to four. What selects the group is the module: the algebra supplies one four-dimensional complex module, and the largest compact simple group acting faithfully on it is $\mathrm{SU}(4)$ — $\mathrm{SU}(5)$ needs five dimensions and $\mathrm{SO}(10)$ sixteen, and the algebra supplies neither; maximality is not a principle of physics, so what this fixes is the menu and not the choice. $\mathrm{SU}(5)$ is refused (its $\mathbf{10}+\bar{\mathbf5}$ has no right-handed neutrino and no carrier in the algebra); $\mathrm{SO}(10)$ is refused (its spinor sixteen comes from a Clifford algebra the corpus does not use, and containment is not derivation); the four-factor group is the group *at* $M_{\mathrm{VR}}$, a step of the restructuring and not a rival.

The Boyle–Farnsworth uniqueness theorem is recorded and set aside: it forces a product $\mathcal{A}_F=J_{2,L}(\mathbb{C})\oplus J_{2,R}(\mathbb{C})\oplus J_4(\mathbb{C})$ of real dimension $4+4+16=24$ with algebra $\mathfrak{su}(2)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(4)$ of dimension $3+3+15=21$ — a theorem about a different object, neither evidence for nor against this model. What survives independently is that the Hermitian part of the corpus's operator layer is the single Jordan algebra $J_4(\mathbb{C})$ of dimension sixteen, whose derivation algebra is $\mathfrak{su}(4)$ of dimension fifteen; and that the labelling of the quartet's directions is a choice, which declaration (A) remains under any theorem.

## Five-Sentence Summary

1. The model is one group $\mathrm{SU}(4)$ with fifteen generators and rank three, built from six pairs of lines carrying two arrays each plus three trace-free diagonals, so $16=1+15$.
2. The fifteen are simple and do not split — there is no proper ideal, no invariant subspace and no factor, and the octet is the algebra of the rung below, supplied by the vacuum at $M_{\mathrm{VR}}$, rather than a piece of this one.
3. The matter is the quartet and its conjugate, eight Weyl fields and four Dirac fermions, vector-like by pairing, so the anomaly vanishes and so does every mixed coefficient; the model is therefore not chiral where the symmetry acts, and that is now a theorem about the model.
4. The fifteen contains a closed six-dimensional real $\mathfrak{so}(4)$ of rank two that straddles the restructuring — three planes heavy at $32v^2$ and three massless — and a commutant computation shows the largest internal group commuting with the Lorentz action is $\mathrm{SU}(2)$, which forces the carrier to be a formal copy.
5. What the algebra derives, given the carrier, is the group, the canonical split and the content $\mathbf4\oplus\bar{\mathbf4}$; what it declares is which line is the lepton; and it fixes no mass, no coupling value and no mixing angle.

## One-Sentence Version

The primordial model is one simple $\mathrm{SU}(4)$ acting on a formal copy of the four-line carrier — fifteen generators as twelve planes and three diagonals, a vector-like eight whose anomaly cancels by pairing, an adjoint that is simple and does not split, a rank that cannot rise, and a single declaration naming the lepton line.

## What This Simplification Omits

- The introduction's map of companion articles and where the rest of the model lives, the three-step construction from the algebra's own six arrays, the full $\mathfrak{k}_L\oplus\mathfrak{k}_R$ identification arithmetic, the nineteen-row checks table, the six "distinctions easy to lose", and the summary, notation table and further reading.

Kept: the count with both registers and the $16=1+15$ arithmetic; simplicity and the statement that the adjoint has no factor or invariant subspace, with the octet placed on the rung below; the eight as $\mathbf4\oplus\bar{\mathbf4}$ with four Dirac fermions and the anomaly by pairing; the covariant derivative with the Gram correction and the mass table; the $\mathfrak{so}(4)$ with its rank, its heavy/massless split and the three sixes; the commutant theorem with all three counts and the broken $\mathfrak{su}(2)$; the chiral wall with its content and the restructuring's postulate; the derived/declared table, the length bound, the refusals of $\mathrm{SU}(5)$ and $\mathrm{SO}(10)$, and the demoted uniqueness result.

Dropped: the diagonal-frame degeneration with the $v_t$ table, the deleted-line argument and the $S_3$ multiplicities. That material is a property of the diagonal frame and of the octet, and it now lives in [The Symmetry Group SU(3) of the Strong Force](../articles_physics/the-symmetry-group-su3-of-the-strong-force.html) and [The Symmetric Diagonal Frame of the Fifteen](../articles_physics/the-symmetric-diagonal-frame-of-the-fifteen.html), where the eight is the object under study.
