# __The Electroweak Symmetry Group and the Hypercharge Assignment: The Group and the Derived $Y$ (simplified)__

----> <a href="../articles_physics/the-electroweak-symmetry-group-and-the-hypercharge-assignment.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The hypercharges of the fifteen fields of one generation are not chosen one by one: they are the solution of four anomaly conditions, which constrain five numbers to exactly three rays, and one of those rays is the observed assignment while one is excluded.

The standing. The group and the assignment are standard theory, nothing here is derived from the biquaternion algebra, and what the article supplies is the computation in full, in exact arithmetic, in the corpus's notation.

Three loose statements made precise. The hypercharges are not arbitrary; four conditions on five numbers leave three rays. They are not fixed by anomaly cancellation alone: anomaly freedom leaves a continuous freedom, and the discrete choice among the rays is made by the measured electric charges. And they do not follow from the symmetry group, which is silent on which field is a doublet and silent on the charges.

The strongest objection, named at the start: a computation reproducing a known table proves nothing about the framework, and the article does not claim otherwise — its value is that it removes a false freedom, showing how much the model really leaves open: two continuous parameters and one discrete choice, not five independent numbers.

The frame: above $M_{\mathrm{VR}}$ the group is $\mathrm{SU}(4)$ alone, of rank three and dimension fifteen; below the first breaking it is $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}\times\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ of rank five, and there the hypercharge is derived rather than imported, $Y=T_{3R}+\tfrac12(B-L)$, a combination of two of that group's Cartans; every hypercharge value below is unchanged and none is a free input.

## The Load-Bearing Ideas

### 1. The group and its two couplings

The electroweak factor is the product $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ of a compact simple group and a compact abelian group, carrying two independent couplings $g$ and $g_{\mathrm{Y}}$ with no relation supplied by the model; the ratio $g_{\mathrm{Y}}/g$ is the Weinberg angle, measured rather than computed.

The framework has the first factor as the group $\mathrm{SU}(2)=S^3$ and the second as the central phase $S^1=\{\xi e_t:|\xi|=1\}$, but the two share the two points $\pm e_t$ — the rotor $-e_t$ is the same rotation as $+e_t$ and also the phase of angle $\pi$ — so the symmetry group of the construction is the quotient

$$
\bigl(\mathrm{SU}(2)\times S^1\bigr)/\{\pm e_t\},
$$

which is $\mathrm{U}(2)$ and not $\mathrm{SU}(2)\times\mathrm{U}(1)$. Two consequences follow: the parity lock, $q\equiv2j\pmod2$, is the kernel of the exponential read on the two factors; and the hypercharge assignment is not supplied by the glue at all, being a choice of which circle inside the quotient carries which charge.

The $L$ subscript matters: the $\mathrm{SU}(2)$ factor acts on left-handed fields and not on right-handed ones, every left-handed doublet has $T=\tfrac12$ and every right-handed field is a singlet — the asymmetry that makes a chiral theory have anomalies at all. The abelian factor is chiral too: for the electron $Y_L=-\tfrac12$ and $Y_R=-1$, whereas a vector-like factor would assign the same charge to both, which is what the corpus's own central phase does. The algebra is $\mathfrak{su}(2)\oplus\mathfrak{u}(1)$, a direct sum, so the algebra alone cannot distinguish $\mathrm{SU}(2)\times\mathrm{U}(1)$ from $\mathrm{U}(2)$; they differ in global structure and in the charge assignment, exactly what the anomaly conditions constrain. The covariant derivative carries both factors,

$$
D_{\imath}\Xi_{\mathrm{wfn}}=\frac{\partial\Xi_{\mathrm{wfn}}}{\partial R_{\imath}}+i\,g\sum_a\tau_aW_{a,\imath}\Xi_{\mathrm{wfn}}+i\,g_{\mathrm{Y}}YB_{\imath}\Xi_{\mathrm{wfn}},
$$

and it is the product $g_{\mathrm{Y}}Y$ that appears, which is why the overall scale of $Y$ is not a physical quantity: the canonical normalisation with unit kinetic terms splits the product into coupling and charge, and the split is a convention.

### 2. Three labels, one computed charge, and the unit $\tfrac16$

A field is placed by its strong representation, its weak representation and its hypercharge; the first two are discrete, the third real, and the electric charge is not a fourth label but the combination

$$
\varrho=Y+T_3
$$

in units of the elementary charge, with $T_3=\pm\tfrac12$ in a doublet and $0$ in a singlet.

| Field | $\mathrm{SU}(3)_c$ | $\mathrm{SU}(2)_L$ | $T_3$ | $Y$ | $\varrho$ | $Y_W=2Y$ |
|---|---|---|---|---|---|---|
| $u_L$ | $3$ | $2$ | $+1/2$ | $1/6$ | $2/3$ | $1/3$ |
| $d_L$ | $3$ | $2$ | $-1/2$ | $1/6$ | $-1/3$ | $1/3$ |
| $u_R$ | $3$ | $1$ | $0$ | $2/3$ | $2/3$ | $4/3$ |
| $d_R$ | $3$ | $1$ | $0$ | $-1/3$ | $-1/3$ | $-2/3$ |
| $\xi_{\mathrm{neu},L}$ | $1$ | $2$ | $+1/2$ | $-1/2$ | $0$ | $-1$ |
| $e_L$ | $1$ | $2$ | $-1/2$ | $-1/2$ | $-1$ | $-1$ |
| $e_R$ | $1$ | $1$ | $0$ | $-1$ | $-1$ | $-2$ |

Five independent numbers, not fifteen: the seven rows carry five distinct hypercharges, the two members of a doublet sharing one, and those five are the unknowns of the next step. Every hypercharge is an integer multiple of $\tfrac16$, and $\tfrac16$ is the smallest multiple that occurs — not a coincidence of fractions but what an embedding into a simple group would supply, since inside a simple group the hypercharge is one generator among the others and its eigenvalues sit on a rational lattice with a common denominator; $\mathrm{SU}(5)$ gives exactly the sixths, with $g_1=\sqrt{5/3}\,g_{\mathrm{Y}}$.

### 3. The four anomaly conditions

A local symmetry whose left- and right-handed couplings differ can be broken by the quantum measure, the failure being the triangle diagram with three currents and its coefficient a sum over left-handed Weyl fields minus the same sum over right-handed ones:

$$
A_{abc}(R)=\operatorname{Tr}_R\bigl[T_a\{T_b,T_c\}\bigr],\qquad \sum_{\text{left}}A_{abc}(R)-\sum_{\text{right}}A_{abc}(R)=0.
$$

Three lemmas remove most of the conditions: $\mathrm{SU}(2)_L^3$ vanishes identically because $\{T_b,T_c\}=\tfrac12\delta_{bc}\mathrm{I}$ makes each term a multiple of a traceless generator, and every $\mathrm{SU}(2)$ representation is real or pseudoreal; any condition with at most one non-abelian generator vanishes because it factorises a single trace, $Y^2\operatorname{Tr}[T_a]$ or $Y\operatorname{Tr}[T_{a,c}]\operatorname{Tr}[T_{b,L}]$; and the triplet cubic cancels because the triplet content is vector-like, $2A(3)-A(3)-A(3)=0$ with $A(3)=1$ and $A(\bar{3})=-1$.

Four survive, three linear and one cubic, with $Y_u$, $Y_d$, $Y_e$ the singlet values:

$$
\underbrace{2Y_Q-Y_u-Y_d=0}_{\mathrm{SU}(3)_c^2\,\mathrm{U}(1)_Y},\qquad \underbrace{3Y_Q+Y_L=0}_{\mathrm{SU}(2)_L^2\,\mathrm{U}(1)_Y},
$$

$$
\underbrace{6Y_Q-3Y_u-3Y_d+2Y_L-Y_e=0}_{\text{gravitational}},\qquad \underbrace{6Y_Q^3-3Y_u^3-3Y_d^3+2Y_L^3-Y_e^3=0}_{\mathrm{U}(1)_Y^3},
$$

the coefficients being the multiplicities: the quark doublet six states, each quark singlet three, the lepton doublet two, the charged-lepton singlet one. In the left-handed writing, where each right-handed hypercharge is reversed, every minus sign becomes a plus sign and the same conditions hold.

With $y=(Y_Q,Y_u,Y_d,Y_L,Y_e)^{\mathsf T}$ the linear part is $My=0$ with

$$
M=\begin{pmatrix}2&-1&-1&0&0\\3&0&0&1&0\\6&-3&-3&2&-1\end{pmatrix},
$$

whose rows are independent, so the rank is three and the solution space two-dimensional — the whole reason a continuous freedom survives. The gravitational condition is not a consequence of the other two: rows one and two fix $Y_u+Y_d$ and $Y_L$, and row three then fixes $Y_e$ independently; removing it would leave $Y_e$ free, which is not what the model has.

### 4. The solution space, the cubic, and the three rays

The null space is spanned by

$$
\mathbf{p}=(1,1,1,-3,-6),\qquad \mathbf{q}=(0,1,-1,0,0),
$$

so that $y=p\,\mathbf{p}+q\,\mathbf{q}$ gives

$$
Y_Q=p,\qquad Y_u=p+q,\qquad Y_d=p-q,\qquad Y_L=-3p,\qquad Y_e=-6p.
$$

$p$ sets the scale of the doublet hypercharges and everything tied to them; $q$ splits the two quark singlets and nothing else — the lepton sector has no $q$, its doublet hypercharge fixed by the weak condition and the charged-lepton one by the gravitational condition, both in $p$ alone. The observed assignment is $p=\tfrac16$, $q=\tfrac12$, giving $(\tfrac16,\tfrac23,-\tfrac13,-\tfrac12,-1)$, the table above.

On the solution space the cubic becomes a function of the two parameters, 

$$
6Y_Q^3-3Y_u^3-3Y_d^3+2Y_L^3-Y_e^3=18\,p\bigl(9p^2-q^2\bigr),
$$

verified in exact rational arithmetic on a grid of values with denominator six and with no discrepancy — the mixed terms cancelling between $Y_u^3$ and $Y_d^3$, the remainder $162p^3-18pq^2$. So it factors completely,

$$
18\,p\,(3p-q)\,(3p+q)=0,
$$

and the solution set is the union of three lines through the origin:

- $q=3p$, giving $(\tfrac16,\tfrac23,-\tfrac13,-\tfrac12,-1)$ — the observed assignment.
- $q=-3p$, giving $(\tfrac16,-\tfrac13,\tfrac23,-\tfrac12,-1)$ — the observed assignment with $u$ and $d$ interchanged, hence not a separate solution but a relabelling of two fields.
- $p=0$, giving $(0,q,-q,0,0)$ — excluded.

The third ray is excluded by measurement and not by consistency: on it $Y_Q=0$, so the quark doublet carries charge $\varrho=T_3=\pm\tfrac12$ and the lepton doublet likewise, whatever $q$ is, whereas the observed quark charges are $\tfrac23$ and $-\tfrac13$; the ray is anomaly-free and would give a consistent theory of the wrong charges. So the assignment is determined by the anomaly conditions together with the measured charges, up to the overall scale — the precise content of "the hypercharges are not arbitrary".

### 5. What the conditions do not fix

The overall scale: the system is homogeneous, so it fixes rays and not points, and on the first ray the assignment is $Y=p\,(1,4,-2,-3,-6)$ with $p=\tfrac16$ in the table. The scale is not physical, since physics depends on $Y$ only through $g_{\mathrm{Y}}Y$, so $Y\mapsto\digamma_{\mathrm{cfm}}Y$ with $g_{\mathrm{Y}}\mapsto g_{\mathrm{Y}}/\digamma_{\mathrm{cfm}}$ is a field redefinition that changes nothing; the standard convention sets $Y=-\tfrac12$ for the lepton doublet, equivalently $Y=-1$ for $e_R$.

The number of generations: the conditions hold generation by generation, each a complete copy, so they say nothing about how many copies there are, and the three is accommodated and not derived. Anomaly freedom is necessary and not sufficient: adding a vector-like pair of fields with opposite hypercharges preserves all four conditions and changes the content, so the conditions constrain the content and the measurement selects it. Quantisation is not forced either: the conditions do not make the hypercharges rational, let alone multiples of $\tfrac16$ — the sixths are a consequence of the standard normalisation convention together with the measured charges, and the anomaly system alone would admit irrational solutions on each ray. And the absence of kinetic mixing between $B_{\imath}$ and a second abelian factor is a property of the content rather than a derived fact.

### 6. The Witten condition

Besides the perturbative triangle anomaly there is a global obstruction: an $\mathrm{SU}(2)$ connection theory with an odd number of left-handed doublets is inconsistent, because the fermion determinant changes sign under a large local transformation — not a triangle coefficient, and not found by the computation above. Each generation supplies four weak doublets, three from the triplet of $Q_L$ and one from $L_L$; four is even, and with three generations the count is twelve, also even. The check is satisfied and not automatic: a model with one generation of a single non-singlet quark doublet and no lepton doublet would violate it; the parity here is that of $N_c+1$ per generation, even for $N_c=3$ — the one place where the count of spatial lines enters a consistency condition rather than a coupling.

### 7. The scalar's hypercharge, and the chain

The doublet $\omicron_{\mathrm{hgs}}$ is a boson, so it contributes to no triangle coefficient; its hypercharge is fixed by requiring the Yukawa couplings to be invariant. For the charged-lepton mass the term $\bar L_L\omicron_{\mathrm{hgs}}e_R$ must have vanishing total hypercharge, and a barred field carries the negative, so

$$
-Y_{L_L}+Y_{\mathrm{hch}}+Y_{e_R}=0,\qquad Y_{\mathrm{hch}}=Y_{L_L}-Y_{e_R}=-\tfrac12-(-1)=+\tfrac12 .
$$

The conjugate $\tilde\omicron_{\mathrm{hgs}}$ carries $-\tfrac12$: it is the object with the opposite hypercharge, not a second field, and it is what repairs the up-type term, which with $\omicron_{\mathrm{hgs}}$ alone would carry $-\tfrac16+\tfrac12+\tfrac23=+1$. The chain, stated once: the group and representation content give the five unknowns; the four anomaly conditions give three rays; the measured charges give the ray, and the scale by convention; and the invariance of the Yukawa terms gives $Y_{\mathrm{hch}}=\tfrac12$, $Y_{\tilde\omicron_{\mathrm{hgs}}}=-\tfrac12$. With $Y_{\mathrm{hch}}=\tfrac12$ the neutral component has $T_3=-\tfrac12$ and $\varrho=0$, so the vacuum expectation value can sit there and leave the photon massless, and the tree-level relation $\rho=1$ follows from the doublet being a doublet. The neutrino's neutrality is a consequence of the assignment, not an input: with $Y_L=-\tfrac12$ and $T_3=+\tfrac12$ it comes out neutral.

### 8. Why the assignment is not derivable here

The framework's abelian factor is the central phase, which supplies the $*$-unitary part of the centre, $\mathrm{U}(1)$, and a charge parameter that multiplies every coefficient of a state by the same phase; because the phase acts as a scalar, a state and its partner of the opposite value carry the same charge, so the cubic sum is $\varrho^3-\varrho^3=0$ identically — the framework's abelian factor cannot be weak hypercharge. And the compact factor is $\mathrm{SU}(2)$ and not $\mathrm{SU}(3)$: the intrinsic compact algebra is $\mathfrak{su}(2)\oplus\mathfrak{u}(1)$, of real dimension four, and no module of $\mathbb{B}$ carries a triplet.

So the framework reaches the algebra of the electroweak group and not the assignment, for two separated reasons: it has one abelian charge where the model needs two per field, since the chiral assignment requires $Y_L\neq Y_R$ for one species; and it has no representation content, since which field is a doublet is not an algebraic fact about $\mathbb{B}$. What a derivation would need is not a larger algebra or a different group but a structure assigning different charges to the two sides of an element — an abelian generator whose left and right actions differ; the corpus's operator chirality is a slot, and a slot is the kind of object that could carry two charges, but the non-central case remains the open question and is not settled here. The assignment is therefore imported whole, and the computation is about the model the framework inherits, not about the framework — still worth doing because a boundary statement that says "hypercharge is imported, and it is two continuous parameters and one discrete choice, fixed by four conditions and three measured charges" is what the ledger can use.

## Five-Sentence Summary

1. The electroweak factor is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with couplings $g$ and $g_{\mathrm{Y}}$, its algebra the same as $\mathrm{U}(2)$'s, and the framework realises it only as the quotient $(\mathrm{SU}(2)\times S^1)/\{\pm e_t\}$.
2. The charge is $\varrho=Y+T_3$, so seven charges follow from five hypercharges, all integer multiples of $\tfrac16$; four anomaly conditions — $\mathrm{SU}(3)_c^2\mathrm{U}(1)_Y$, $\mathrm{SU}(2)_L^2\mathrm{U}(1)_Y$, gravitational and $\mathrm{U}(1)_Y^3$ — constrain them, with $\mathrm{SU}(2)_L^3$ and single-trace conditions vanishing identically.
3. The linear system has rank three on five unknowns, spanned by $(1,1,1,-3,-6)$ and $(0,1,-1,0,0)$, and the cubic becomes $18p(9p^2-q^2)=18p(3p-q)(3p+q)$, leaving exactly three rays.
4. The ray $q=3p$ with $p=\tfrac16$, $q=\tfrac12$ is the observed assignment, $q=-3p$ is the same with $u$ and $d$ interchanged, and $p=0$ is excluded because it makes both doublets half-integrally charged — the exclusion by measurement, the scale by convention.
5. The Witten condition requires an even number of left-handed doublets, satisfied since $N_c+1=4$, and the scalar's $Y_{\mathrm{hch}}=+\tfrac12$ follows from Yukawa invariance, while the framework supplies the algebra and not the assignment, its central phase being vector-like.

## One-Sentence Version

Four anomaly conditions on five hypercharges leave exactly three rays — the observed assignment, its up–down relabelling, and an excluded half-integer one — so hypercharge is not arbitrary, but it is imported rather than derived, since the framework's vector-like central phase cannot supply chiral charges.

## What This Simplification Omits

- The summary, the notation table, further reading, the introduction's order paragraph, and the discussion of the alternative parametrisation $a=Y_u$, $b=Y_d$ with $a^3+b^3=7(a+b)^3$ beyond a mention; and the detailed expansion check of the cubic.

Kept: the claim; the standing; the three loose statements made precise; the objection about reproducing a known table with "two continuous parameters and one discrete choice"; the four-factor frame with $Y=T_{3R}+\tfrac12(B-L)$ and rank five; the group, the two couplings, $g_{\mathrm{Y}}/g$, the $S^3$ and $S^1$ realisation, the $\pm e_t$ overlap and quotient; the parity lock; the $L$ subscript and $T=\tfrac12$; $Y_L=-\tfrac12$ versus $Y_R=-1$; the algebra direct sum and the $\mathrm{U}(2)$ ambiguity; the covariant derivative display; the $g_{\mathrm{Y}}Y$ product and the convention; $\varrho=Y+T_3$; the full seven-row field table; five hypercharges from seven rows; the $\tfrac16$ unit and the $\mathrm{SU}(5)$ remark with $g_1=\sqrt{5/3}g_{\mathrm{Y}}$; the anomaly coefficient display; the three lemmas; the four surviving conditions with their labels and multiplicities; the left-handed rewriting; the matrix $M$ with rank three; the non-redundancy of the gravitational condition; the basis vectors and the $p,q$ parametrisation; $p=\tfrac16$, $q=\tfrac12$; the cubic identity $18p(9p^2-q^2)$ with the expansion arithmetic; the factorisation and all three rays with their assignments and statuses; the exclusion by measurement; the scale as convention with $\digamma_{\mathrm{cfm}}$; $Y=p(1,4,-2,-3,-6)$; generations, vector-like pairs, quantisation and kinetic mixing; the Witten condition with $N_c+1=4$ and twelve; the scalar's $+\tfrac12$, the $\tilde\omicron_{\mathrm{hgs}}$ at $-\tfrac12$, the $+1$ total, $\varrho=0$ and $\rho=1$, the neutrino; the vector-like cubic vanishing; $\mathfrak{su}(2)\oplus\mathfrak{u}(1)$ of real dimension four and no triplet module; the two reasons and what a derivation would need; and the ledger sentence.
