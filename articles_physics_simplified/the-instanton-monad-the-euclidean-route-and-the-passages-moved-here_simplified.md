# __The Instanton Monad, the Euclidean Route, and the Passages Moved Here (simplified)__

----> <a href="../articles_physics/the-instanton-monad-the-euclidean-route-and-the-passages-moved-here.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The corpus's twistor material now lives in one place — the instanton monad on $\mathbb{CP}^{3}$, Woit's Euclidean twistor unification with its Standard-Model generation, and three removed passages — and all of it is geometry on a complex projective three-space that the biquaternion algebra does not host: the algebra supplies the quaternionic line whose projectivisation is the fibre, and nothing of the bundle, the monad or the generation count is derived from it.

**Symbols:** $S^{4}=\mathbb{HP}^{1}$ the compactified four-space, $\mathbb{CP}^{3}$ and $\mathbb{PT}$ projective twistor space, $\mathbb{CP}^{1}\cong S^{2}$ the fibre of complex structures; $E$ a holomorphic rank-two bundle, $\mathcal O(n)$ the twisting sheaves, $k$ the instanton number, $N$ the framing rank, $\alpha,\beta$ the monad maps linear in the twistor coordinate, $\mathrm{U}(k)$ the monad's quotient group; $\mathrm{Spin}(4)=\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ the Euclidean rotation group, $\theta$ the $\mathbb R^{4}$-valued one-form (vierbein), $l$ a complex line in $\mathbb C^{4}$ and $l^{\perp}$ its orthogonal complement, $S_L=\mathbb C^{2}_0$ and $S_R=\mathbb C_{-1}\oplus\mathbb C_{+1}$ the internal multiplets with $\mathrm{U}(1)$ weights; $Y$ hypercharge, $Q$ electric charge, $\xi_{\mathrm{neu}}$ the neutrino field; $\mathrm{sym}^{4}S$ the Weyl-spinor carrier, $S$ the Weyl module; $\kappa$ the instanton size in the BPST solution.

## The Load-Bearing Ideas

### 1. Why the material has a separate home

Two corpus articles developed a subject through twistor space rather than through the algebra, and a construction written on a space that is not spacetime is not a statement about a metric, a frame or a field in the algebra — so the material was moved here verbatim and left whole, with nothing edited except the headings. The three units stand in their original order of dependence: the monad, which is a geometric restatement of the ADHM data; the Euclidean route, which needs projective twistor space to make its internal groups; and the three removed passages, which record the contrast between algebra and arena.

### 2. The monad and the quaternionic geometry

The twistor space of $S^{4}$ is $\mathbb{CP}^{3}$, fibred as $\mathbb{CP}^{1}\hookrightarrow\mathbb{CP}^{3}\to S^{4}$, with fibre the space of complex structures compatible with the quaternionic structure — a point of $S^{4}$ is a quaternionic line, and the complex structures on it form a two-sphere. The Penrose–Ward correspondence states that a self-dual connection on $S^{4}$ is equivalent to a holomorphic rank-two bundle $E$ on $\mathbb{CP}^{3}$ trivial on each real line, with the instanton number the second Chern class. The monad is $0\to\mathcal O(-1)^{\oplus k}\xrightarrow{\alpha}\mathcal O^{\oplus(2k+N)}\xrightarrow{\beta}\mathcal O(1)^{\oplus k}\to0$, with $\alpha$ and $\beta$ linear in the twistor coordinate; the composite $\beta\alpha=0$ is exactly the pair of ADHM equations, and the $\mathrm{U}(k)$ quotient is the freedom in choosing the monad. Two features make the construction native to the framework's algebra: the fibre $\mathbb{CP}^{1}$ is the complex projectivisation of the quaternionic line, and the quaternionic line is the defining module $S\cong\mathbb C^{2}$.

### 3. The Euclidean route, and why twistor space is needed

Woit's "Euclidean Twistor Unification" is recorded as an external construction: nothing in it is derived by the framework. It takes the Euclidean case as fundamental, because a Euclidean quantum field theory determines its Hilbert space only after an imaginary time direction is chosen; on $\mathbb R^{4}$ the rotation group is $\mathrm{Spin}(4)=\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$, and the two factors are conditioned into different things — the $\mathrm{SU}(2)_R$ connection is the chiral spin connection, with the vierbein $\theta$ as an $\mathbb R^{4}$-valued one-form and Einstein's equations written on that pair, while the $\mathrm{SU}(2)_L$ connection is the weak interaction. The field that picks the imaginary time direction is the imaginary-time component of $\theta$, one of the vierbein's four components. Two problems block the step as it stands: the electroweak group has an extra $\mathrm{U}(1)$, and the theory must come out chiral; the resolution is to lift to projective twistor space, where a point is a complex line $l\subset\mathbb C^{4}$ together with the complex structure it defines. Because $\mathbb{PT}=\mathrm{SU}(4)/(\mathrm{U}(1)\times\mathrm{SU}(3))$, each point carries those two internal groups: the $\mathrm{SU}(3)$ acts on the quotient $l^{\perp}$ and is the strong group, and the $\mathrm{U}(1)$ is the one the resolution uses; and projective twistor space fibres over $S^{4}=\mathbb{HP}^{1}$ as $S^{2}=\mathbb{CP}^{1}\hookrightarrow\mathbb{PT}\to S^{4}$, with fibre the sphere of complex structures.

### 4. The generation, recomputed

One generation of fermions is the space of linear maps $\mathrm{Hom}(l\oplus l^{\perp},S_R\oplus S_L)=(l\oplus l^{\perp})^{*}\otimes(S_L\oplus S_R)$, and since the two factors have complex dimensions $4$ and $4$, its dimension is $4\times4=16$ — the number of Weyl components of one Standard-Model generation with a right-handed neutrino. The six multiplet dimensions sum to $16$: $2$ for the lepton doublet, $1$ for the charged singlet, $1$ for the sterile singlet, $6$ for the quark doublet, $3$ for the down singlet and $3$ for the up singlet. The eight charges follow from the two line-bundle weights, with the traceless $\mathrm{U}(1)\subset\mathrm{S}(\mathrm{U}(1)\times\mathrm{U}(3))\subset\mathrm{U}(4)$: the lepton doublet gets $Y=-1$ and $Q=0,-1$; the charged singlet $Y=-2$, $Q=-1$; the sterile singlet $Y=0$, $Q=0$; the quark doublet $Y=\frac13$ and $Q=\frac23,-\frac13$; the down singlet $Y=-\frac23$, $Q=-\frac13$; the up singlet $Y=\frac43$, $Q=\frac23$ — exactly the eight of one generation, with one discrepancy in the source recorded rather than passed over. Two limits belong beside the count: the construction gives one generation and has no mechanism for three, since the count is a tensor-product dimension and no integer in the geometry selects $3$; and it gives no dynamics.

### 5. What moved, and what stays

| Passage | Source article | Why it moved |
| --- | --- | --- |
| the monad and Penrose–Ward correspondence | *The ADHM Construction and Biquaternion Instanton Data* | written on $\mathbb{CP}^{3}$, not on $\mathbb{B}$ |
| the Euclidean unification, in outline | *The SO(4) Route to the Euclidean Frame* | its arena is projective twistor space |
| the generation recomputed | *The SO(4) Route to the Euclidean Frame* | a check of that arena's construction |

The source articles keep their own results: the ADHM equations, the moduli-space dimension and the BPST solution. The framework's relation to all of it is unchanged and negative: the algebra hosts the quaternionic line whose projectivisation is the fibre, and hosts $\mathrm{sym}^{4}S$ the carrier of the Weyl spinor, but it hosts neither the bundle, nor the monad, nor the generation count.

### 6. The three removed passages

The removed passages are kept here rather than lost: a realization of the conformal group on twistor space $T=S\oplus\bar S\cong\mathbb C^{4}$, where the double cover $SU(2,2)$ acts linearly and the module is the algebra's vector space with a different structure; a statement of complexification as the arena, where twistor theory is built on complexified Minkowski space and the complex structure is not an add-on but the substance, with Minkowski space a real slice; and a statement of the shared generating object, where the corpus's primary field equation and the twistor's incidence structure meet. They are kept because they record the contrast between algebra and arena, not because they carry a framework result.

## What the Article Does Not Claim

It does not derive the monad, the Penrose–Ward correspondence or the Euclidean unification: they are external geometry on $\mathbb{CP}^{3}$. It does not claim the algebra hosts the bundle or the monad: it hosts the fibre's quaternionic line and $\mathrm{sym}^{4}S$ only. It does not claim three generations: the construction gives one and no mechanism for three. It does not claim dynamics: the fields "can be given exactly the dynamics of the Standard Model", which is the Standard Model's own. It does not claim the corpus makes the electroweak division the source makes: the corpus writes the diagonal as the symmetry group and the axial combination as a rotation of the value. It does not claim the moved passages contain results: they record a contrast.

## Five-Sentence Summary

1. The corpus's twistor material is collected in one article because a construction on a non-spacetime arena is not a statement about the algebra.
2. The instanton monad on $\mathbb{CP}^{3}$ reproduces the ADHM equations through $\beta\alpha=0$, with the $\mathrm{CP}^{1}$ fibre being the projectivised quaternionic line.
3. Woit's Euclidean programme conditions $\mathrm{Spin}(4)$ into a chiral spin connection and the weak interaction, and needs projective twistor space for the extra $\mathrm{U}(1)$ and the value split.
4. The generation is $\mathrm{Hom}(l\oplus l^{\perp},S_R\oplus S_L)$, of complex dimension $4\times4=16$, whose six multiplets sum to $16$ and whose eight charges are exactly one generation's.
5. The source articles keep the ADHM and BPST results, the moved passages keep the algebra-versus-arena contrast, and the framework hosts neither bundle nor generation count.

## One-Sentence Version

Twistor geometry — the instanton monad, the Euclidean unification and its sixteen-component generation — is collected in one article as external construction on $\mathbb{CP}^{3}$, which the biquaternion algebra does not host beyond the fibre's quaternionic line.

## What This Simplification Omits

- The detailed monad cohomology; the source's electroweak-breaking account; the full charge table; further reading.

Kept: the claim; the symbol list; why the material moved; the monad with its sequence; the Euclidean route, its two problems and the $\mathrm{SU}(4)/(\mathrm{U}(1)\times\mathrm{SU}(3))$ split; the dimension count $4\times4=16$ with the six multiplet sizes and eight charges; the one-generation and no-dynamics limits; the moved-passage table; the negative framework relation; every non-claim.
