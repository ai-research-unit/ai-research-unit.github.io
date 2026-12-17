# __The Electroweak Pair in the Biquaternion Framework: The Quotient and the Parity Lock (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-electroweak-pair-in-the-biquaternion-framework-the-quotient-and-the-parity-lock.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The framework shares the *algebra* of the electroweak pair and not its *group*: the pair's algebra $\mathfrak{su}(2)\oplus\mathfrak{u}(1)$ of real dimension $3+1=4$ is exactly the anti-Hermitian sector of $\mathbb{B}$, while the framework's compact group is the $\mathbb{Z}_2$ quotient $\mathrm{U}(2)$, not the product $\mathrm{SU}(2)\times\mathrm{U}(1)$.

Why the pair is worth an article: because the error it guards against is the most natural one in the corpus — "the algebra is $\mathfrak{su}(2)\oplus\mathfrak{u}(1)$, the electroweak algebra is $\mathfrak{su}(2)\oplus\mathfrak{u}(1)$, therefore the framework contains the electroweak group" writes itself and is false at the group level, since the quotient quantises and locks the abelian charge in a way the product does not, and the dimension count cannot see the difference.

## The Load-Bearing Ideas

### 1. The algebra is the pair's algebra

$$
\mathbb{B}_\Phi=\mathbb{R}(ie_t)\oplus\mathrm{SU}(2),\qquad [e_a,e_b]=2\,\varepsilon_{abc}e_c,\quad T_a=\tfrac12e_a,\quad [T_a,T_b]=\varepsilon_{abc}T_c,
$$

of real dimension $1+3=4$: that is $\mathfrak{u}(1)\oplus\mathfrak{su}(2)=\mathfrak{u}(2)$, the algebra of the electroweak pair and of $\mathrm{U}(2)$. The match is exact and stops at the algebra: both factors are ideals, so each carries its own coupling and kinetic term — two coupling constants, $\kappa$ on the compact factor and $\varrho$ on the centre, each free and neither fixed by the algebra — and a direct sum of ideals with two independent coefficients is exactly the two-parameter connection theory the pair needs.

What the algebra does not carry is the representation: the abelian factor acts by left multiplication by a central element, hence as a scalar on every element, hence with one charge for all components; the compact factor acts by left multiplication by a unit quaternion, hence identically on the two values of the chirality — both are vector-like.

### 2. The group is not the pair's group

The intrinsic group is the $*$-unitary slice,

$$
U=\{\tilde Q:\tilde Q\tilde Q^{*}=e_t\}\cong\mathrm{U}(2)=\frac{\mathrm{SU}(2)\times\mathrm{U}(1)}{\mathbb{Z}_2},\qquad \mathbb{Z}_2=\{(\tilde e_t,1),\,(-\tilde e_t,-1)\},
$$

so the pair $(\tilde U,e^{i\theta})$ and its negative name the same group element. The Standard Model's symmetry group has no such identification: $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ is the product, and $(-1,-1)$ is a distinct element there. The framework's group is a quotient of the pair's group, not the pair's group, and the electroweak theory of the Standard Model is a product theory — the statement the dimension count hides.

### 3. The parity lock, read off the kernel

The kernel of the exponential on the diagonal part is the parity-matched lattice

$$
L=\pi i m\,e_t+\pi n\,\vec U,\qquad m\equiv n\pmod2,
$$

which says the two factors are not independent at the level of the exponent; read on representations it is a selection rule. A multiplet of spin $j$ and central charge $q$ is a representation of $U$ only if it is trivial on $L$: on the half-turn $\pi\vec U$ it acts as $(-1)^{2j}$ and on the half-phase $\pi i\,e_t$ as $(-1)^{q}$, so triviality on the odd-odd element requires

$$
q\equiv2j\pmod2,
$$

while the even-even elements are automatically trivial; integrality of $q$ alone says the phase is a circle, and the parity is the quotient.

What the product allows and the quotient forbids: in the product the abelian charge of a multiplet is a free label — once the period of the circle is chosen, a doublet may carry any $Y$ on the resulting lattice, fixed only by anomaly cancellation together with the observed charges — whereas in the quotient the charge of a doublet must be odd and that of a singlet even, so a framework multiplet cannot be given a charge independent of its spin.

### 4. The observed table passes the check

Take the central charge to be $q=6Y$, the least step on which every observed hypercharge is an integer:

| multiplet | $T_3$ | $Y$ | $Q=T_3+Y$ | $q=6Y$ | $2j$ | $q\equiv2j$ |
|---|---|---|---|---|---|---|
| $u_L$ | $+\tfrac12$ | $+\tfrac16$ | $+\tfrac23$ | $+1$ | $1$ | yes |
| $d_L$ | $-\tfrac12$ | $+\tfrac16$ | $-\tfrac13$ | $+1$ | $1$ | yes |
| $u_R$ | $0$ | $+\tfrac23$ | $+\tfrac23$ | $+4$ | $0$ | yes |
| $d_R$ | $0$ | $-\tfrac13$ | $-\tfrac13$ | $-2$ | $0$ | yes |
| $\jmath_L$ | $+\tfrac12$ | $-\tfrac12$ | $0$ | $-3$ | $1$ | yes |
| $e_L$ | $-\tfrac12$ | $-\tfrac12$ | $-1$ | $-3$ | $1$ | yes |
| $e_R$ | $0$ | $-1$ | $-1$ | $-6$ | $0$ | yes |

The check had to pass: on a doublet $6Y=6Q-6T_3=6Q\mp3$, odd exactly when $6Q$ is even; on a singlet $6Y=6Q$, even exactly when $6Q$ is even — so read on the table the lock is the statement that electric charge is quantised in thirds, $3Q\in\mathbb{Z}$, given the $T_3$ assignment. Every observed fermion satisfies it, and so does every fermion of any completion that keeps charge in thirds; the lock does not exclude the observed content but says something sharper — it constrains any consistent multiplet rather than the model.

What the check does not do: it does not derive the values. The step six is chosen to make the table integral and the seven rows are the model's; the lock fixes the parity of the abelian charge against the spin and says nothing about which charge a multiplet carries — and this must be kept apart, because it is the one place in the sector where a framework computation touches the table without importing it, and it would be easy to read more into it than it holds.

### 5. Two couplings and the missing angle

The algebra gives each factor its own coefficient, $\kappa$ on the compact factor and $\varrho$ on the centre, both free, with no relation between them — and a relation is what a mixing angle is: 

$$
\tan\theta_W=\frac{g_{\mathrm{Y}}}{g},\qquad e=g\sin\theta_W=g_{\mathrm{Y}}\cos\theta_W,\qquad Q_{\mathrm{em}}=T_3+Y,
$$

the angle being a derived quantity of a theory that supplies both couplings and their embedding. The framework supplies neither the values nor a principle relating them, so the angle it could at best compute is the ratio of two free parameters, which is not a prediction; and $Q_{\mathrm{em}}=T_3+Y$ is the same statement from the charge side, needing the $T_3$ and the $Y$ of one doublet to come from one normalisation — the framework has one normalisation only if the lock is used, and the lock fixes parity and not scale.

What would settle it: a principle fixing the relative normalisation of the two factors on the framework's own carrier — a unification condition, an anomaly condition tying the two, or a derivation of the embedding of the centre in $\mathrm{U}(2)$ that the quotient already suggests. The standard route fails on the same ceiling, because a group large enough to fix the ratio is not available; the row is blocked behind the same wall as hypercharge.

One reading, stated and not adopted: that the parity lock be read as the framework's version of charge quantisation, with the two couplings the two halves of one normalisation, is a reading the algebra permits and does not require — it would make $\theta_W$ a framework number, nothing in the corpus computes it, and this article does not supply the computation.

### 6. The pair's ledger

Established: the algebra $\mathfrak{u}(2)=\mathbb{R}(ie_t)\oplus\mathfrak{su}(2)$ of dimension $3+1=4$; the abelian and adjoint connection constructions with their curvatures, Bianchi identities and invariant densities; the group $\mathrm{U}(2)$ as a quotient and not a product; and the parity lock read off the kernel lattice. Checked here: the lock against the observed table with $q=6Y$, equivalent to $3Q\in\mathbb{Z}$ — falsified by a state of charge outside $\tfrac13\mathbb{Z}$ or a framework multiplet failing the lock. No route yet: a chiral action of the compact factor, $\mathrm{SU}(2)_L$ and not the vector-like $\mathrm{SU}(2)$, which needs a non-central action under which the two letters transform inequivalently; and the hypercharge values themselves, which need a derivation of the table or a no-go forcing it to be adjoined, the lock constraining parity only. Blocked: the relative coupling and the angle, needing a principle fixing the ratio on the framework's carrier; and the scalar of the pair with its potential and expectation value, needing a connection-charged scalar with a non-trivial invariant minimum.

## Five-Sentence Summary

1. The material sector splits as $\mathbb{R}(ie_t)\oplus\mathrm{SU}(2)$ of real dimension $1+3=4$, which is $\mathfrak{u}(2)$ — the electroweak algebra — with two ideals carrying the two free couplings $\kappa$ and $\varrho$.
2. The group is not the algebra's product but the $*$-unitary slice $\mathrm{U}(2)=(\mathrm{SU}(2)\times\mathrm{U}(1))/\mathbb{Z}_2$, where $(\tilde e_t,1)$ and $(-\tilde e_t,-1)$ are identified, whereas the Standard Model's product keeps $(-1,-1)$ distinct.
3. The kernel $L=\pi im\,e_t+\pi n\vec U$ with $m\equiv n\pmod2$ makes the quotient a selection rule, $q\equiv2j\pmod2$, so a doublet's charge must be odd and a singlet's even.
4. With $q=6Y$ the seven observed multiplets all satisfy the lock, which is equivalent to charge quantisation in thirds, $3Q\in\mathbb{Z}$ — but the lock fixes parity and not the values, and it constrains multiplet consistency rather than deriving the table.
5. The two couplings are unrelated, so the angle $\tan\theta_W=g_{\mathrm{Y}}/g$ is not a prediction, and the ledger leaves the chiral action and the hypercharge values as *no route yet* and the angle and the scalar as *blocked*.

## One-Sentence Version

The framework owns the electroweak algebra and only the quotient of its group, so the parity lock $q\equiv2j\pmod2$ comes out of the kernel lattice and the observed hypercharge table passes it as the statement $3Q\in\mathbb{Z}$ — while the charge values, the chiral action, the mixing angle and the scalar remain outside. This concerns the framework's own carrier alone; in the primordial model — one $\mathrm{SU}(4)$, one coupling, one declaration above $M_{\mathrm{VR}}$ — the electroweak factors are recovered below $M_{\mathrm{VR}}$: the breaking gives $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$, the weak factors arrive at $M_{\mathrm{VR}}$ — the right triplet on the stage doublet's right index, the left triplet by the separate chiral assumption — and hypercharge $Y=T_{3R}+\tfrac12(B-L)$ leaves the Standard Model in the interval.

## What This Simplification Omits

- The summary, notation table, further reading, the section "What the Article Refuses", the family placement of the article within the SMEFT and compact-sector audits, and the machinery references for the non-abelian connection.

Kept: the claim and the natural-error paragraph; the decomposition display with $[e_a,e_b]=2\varepsilon_{abc}e_c$ and $T_a=\tfrac12e_a$; dimension $1+3=4$ and the two couplings $\kappa$, $\varrho$; the vector-like representation paragraph; the $*$-unitary slice display with the $\mathbb{Z}_2$; the $(-1,-1)$ distinction; the kernel lattice with $m\equiv n\pmod2$; the selection-rule derivation with $(-1)^{2j}$ and $(-1)^{q}$; the boxed lock; the product-versus-quotient contrast; the full seven-row table with $q=6Y$ and $2j$; the doublet and singlet parity computation; the $3Q\in\mathbb{Z}$ equivalence; the "check had to pass" and "what the check does not do" qualifications with the step six being chosen; the $\tan\theta_W$ display with $e$ and $Q_{\mathrm{em}}$; the no-relation argument; the settlement conditions and the ceiling; the permitted-but-not-adopted reading; and the full four-tier ledger.
