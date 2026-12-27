# __The Twelve Spin Coefficients in the Null Tetrad (simplified)__

----> <a href="../articles_physics/the-twelve-spin-coefficients-in-the-null-tetrad.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A metric-compatible connection in the null tetrad has twenty-four real coefficients $\Gamma_{abc}=(\nabla_ae_b)\cdot e_c$ antisymmetric in the last two indices — six per tetrad direction, hence twelve complex spin coefficients — and the algebra supplies their home, their reading frame, their directional derivatives and their weights, but not the connection itself, the field equations, or the Goldberg–Sachs implication written in them.

**Symbols:** $\vec\nabla_\Phi$ the linear connection on the material sector, $\nabla_a=\nabla_{e_a}$ the derivative along the tetrad leg $e_a$; $e_a=(l,n,m,\bar m)$ the null tetrad legs, $\Gamma_{abc}$ the connection coefficients, $\cdot$ the bilinear form $\langle\cdot,\cdot\rangle_{\natural}$, antisymmetric in the last two indices by metric compatibility $\nabla_a(e_b\cdot e_c)=0$; $\kappa,\sigma,\rho,\tau$ and $\pi,\varsigma_{\mathrm{nps}},\mu,\jmath$ and $\varepsilon,\gamma,\beta,\alpha$ the twelve complex spin coefficients; $D=\sum_al_a\nabla_a$, $\mathcal N_{\mathrm{NP}}=\sum_an_a\nabla_a$, $\delta=\sum_am_a\nabla_a$, $\bar\delta=\sum_a\bar m_a\nabla_a$ the four directional derivatives; $A$ the real boost scale, $\theta_{\mathrm{cen}}$ the real spin phase; $\tilde\Pi_{\mathrm{id},++}$ the primitive idempotent, $x,y$ the off-diagonal units; $\mathbb B$ the biquaternion algebra, its six-real-dimensional bivector subspace.

## The Load-Bearing Ideas

### 1. The count: twenty-four real, twelve complex

In a frame the connection appears as its coefficients, $\Gamma_{abc}=(\nabla_ae_b)\cdot e_c$; metric compatibility gives $\Gamma_{abc}+\Gamma_{acb}=0$, so the coefficients are antisymmetric in the last two tetrad indices, and for each $a$ that is a $4\times4$ antisymmetric matrix with six independent entries. Four directions times six gives twenty-four real numbers, which is twelve complex — the spin coefficients, grouped as $\kappa,\sigma,\rho,\tau$; $\pi,\varsigma_{\mathrm{nps}},\mu,\jmath$; and $\varepsilon,\gamma,\beta,\alpha$. The first four are the contractions of $\vec\nabla_\Phi l$ with the tetrad legs, $\kappa=\sum_am_aDl_a$, $\sigma=\sum_am_a\delta l_a$, $\rho=\sum_am_a\bar\delta l_a$, $\tau=\sum_am_a\delta l_a$; the second four are the analogous contractions of $\vec\nabla_\Phi n$, and the last four of $\vec\nabla_\Phi m$ and $\vec\nabla_\Phi\bar m$.

### 2. The four directional derivatives are not a coordinate basis

The four operators $D=\sum_al_a\nabla_a$, $\mathcal N_{\mathrm{NP}}=\sum_an_a\nabla_a$, $\delta=\sum_am_a\nabla_a$, $\bar\delta=\sum_a\bar m_a\nabla_a$ are the four legs of a complex null frame, and six commutators among them are the complete statement that the frame does not integrate to coordinates; each commutator is again a directional derivative. The algebra adds a remark about itself rather than about the coefficients: the four legs are the matrix units, so $D$ is the derivative along $\tilde\Pi_{\mathrm{id},++}$, $\delta$ along $x$, $\bar\delta$ along $y$.

### 3. The weight rule is counted, not memorised

Each coefficient is a contraction of one gradient with two legs; assign the gradient the weight of the leg it differentiates — $\nabla l\sim(1,0)$, $\nabla n\sim(-1,0)$, $\nabla m\sim(0,1)$, $\nabla\bar m\sim(0,-1)$ — and each leg its own scaling weight under $l\mapsto Al$, $n\mapsto A^{-1}n$, $m\mapsto e^{i\theta_{\mathrm{cen}}}m$: $l\sim(1,0)$, $n\sim(-1,0)$, $m\sim(0,1)$, $\bar m\sim(0,-1)$, first entry for the boost $A$, second for the spin $e^{i\theta_{\mathrm{cen}}}$. The coefficient's weight is the sum of the three.

| Coefficient | Contraction | Weights summed | Boost, spin |
| --- | --- | --- | --- |
| $\kappa$ | $\nabla l$, $m$, $l$ | $(1,0)+(0,1)+(1,0)$ | $2,\,1$ |
| $\sigma$ | $\nabla l$, $m$, $m$ | $(1,0)+(0,1)+(0,1)$ | $1,\,2$ |
| $\rho$ | $\nabla l$, $m$, $\bar m$ | $(1,0)+(0,1)+(0,-1)$ | $1,\,0$ |
| $\tau$ | $\nabla l$, $m$, $n$ | $(1,0)+(0,1)+(-1,0)$ | $0,\,1$ |

The four coefficients of $\nabla n$ come out negative in the boost, as they must: $\pi$ weighs $(0,-1)$, $\mu$ weighs $(-1,0)$, $\varsigma_{\mathrm{nps}}$ weighs $(-1,-2)$ and $\jmath$ weighs $(-2,-1)$. The rule matters because it turns a table into a derivation.

### 4. Why the twelve are not six pairs

The multiplication table contains the asymmetry $lm=\sigma m$ while $ml=0$: left multiplication by $l$ keeps $m$, right multiplication kills it, and the same holds throughout — $l\bar m=0$ while $\bar ml=\sigma\bar m$, and $nm=0$ while $mn=\sigma m$. So the two real legs are not interchangeable, and that is why the boost is not an automorphism of the algebra and the twelve are not organised into six pairs: the boost preserves the form and the multiplication table's structure, but it does not exchange the roles the asymmetric products assign.

### 5. Flat space as calibration, Goldberg–Sachs, and the limit of the account

In flat spacetime with the constant tetrad every $\vec\nabla_\Phi e_a$ vanishes and all twelve coefficients are zero — the calibration: the coefficients are not intrinsic to a point, they are the failure of the frame to be covariantly constant. Three readings of that failure must be separated: the coefficients are the connection in the frame, the twenty-four real numbers $\Gamma_{abc}$; they are also the spin coefficients with the physical names, expansion and shear among them; and the third reading is where the null structure pays, since expansion and shear are properties of a family of the algebra's zero divisors, so they describe the congruence of a null direction field the algebra already carries. Goldberg–Sachs, established in 1962 and not derived here: in a spacetime satisfying the vacuum Einstein equations — more generally, in any Einstein space — a null congruence is geodesic and shear-free if and only if the leading tetrad component of the trace-free curvature vanishes in the tetrad; its two sides are both objects the algebra hosts, the hypothesis being $\kappa=0$ and $\sigma=0$. What the framework does not contribute is the implication itself, and the reason is the same everywhere in this section: the coefficients depend on a connection the algebra does not select, and the scalar depends on a curvature it does not determine. Three absences in the same way: the connection is not selected, so the twelve numbers are not produced — the algebra supplies the bivector and the tetrad, a metric gives the rest and the metric is external; the field equations are not present, so the twelve are not tied by the Bianchi identities where the physics lives; and the global structure is not present, so no statement about a congruence over a manifold follows — geodesic completeness, caustics and peeling are all limits the algebra does not reach. The accounting is the same as for the tetrad itself, one level up: the algebra hosts the vocabulary — the bivector, the tetrad, the four derivatives, the weights — and not the sentence written in it.

## What the Article Does Not Claim

It does not claim the algebra generates the coefficients: it supplies only their home, the six-real-dimensional bivector subspace. It does not claim the connection is determined: a metric gives it, and the metric is external. It does not claim the weights are memorised conventions: they are counted from the gradient and leg weights. It does not claim the twelve form six pairs: the multiplication asymmetry forbids it. It does not claim Goldberg–Sachs is derived here: it is a 1962 theorem of Newman–Penrose analysis. It does not claim field equations, Bianchi constraints, or any global or asymptotic statement.

## Five-Sentence Summary

1. A metric-compatible connection in the null tetrad has twenty-four real coefficients, twelve complex spin coefficients.
2. The four directional derivatives carry six commutators, the complete statement that the null frame is not a coordinate frame.
3. The boost and spin weights are counted from the gradient and leg weights, turning a memorised table into a rule.
4. The asymmetry $lm=\sigma m$, $ml=0$ explains why the twelve do not pair up and why the boost is not an algebra automorphism.
5. The coefficients measure the frame's failure to be covariantly constant, and Goldberg–Sachs links two hosted objects while the implication, the connection, the field equations and the global structure remain outside.

## One-Sentence Version

The twelve spin coefficients are the twenty-four real connection components read in the null tetrad, whose weights are counted from the algebra's legs, and whose connection, constraints and implications the algebra hosts but does not supply.

## What This Simplification Omits

- The full contraction definitions for the second and third quadruples; the commutator expansions; the summary of notation and further reading.

Kept: the claim; the symbol list; the count and the four definitions of the first quadruple; the four derivatives; the weight rule with the table and the negative-boost values; the asymmetry and its consequence; the flat calibration, the three readings, Goldberg–Sachs with its date, and the three absences; every non-claim.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the null direction of the tetrad, and the projection read is the spin coefficient. The two future rays along that axis are the N-null elements $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r})$, with vanishing natural norm; the flagpole is one of them, and the axis alone does not choose which, so the sign the tetrad carries is the index of the projector. The identity of the two rays with the two projectors is derived in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names_simplified.html).

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
