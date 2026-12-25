# __Electroweak Theory in the Biquaternion Framework: The U(2) Reach and the Chiral Wall (simplified)__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/electroweak-theory-in-the-biquaternion-framework-the-u2-reach-and-the-chiral-wall.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The framework reaches the *algebra* of electroweak theory — $\mathbb{B}_\Phi=\mathbb{R}(ie_t)\oplus\mathrm{SU}(2)$ gives the compact algebra $\mathrm{U}(2)$ of real dimension $4$, exactly the dimension count of $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ — and its own carrier does not reach the *theory*, because its non-abelian action is vector-like and nothing in the algebra derives weak hypercharge. The electroweak sector is constructed elsewhere in the corpus, by the primordial model: one gauge group $\mathrm{SU}(4)$, one coupling, one declaration above $M_{\mathrm{VR}}$, with the Standard Model recovered below $M_{\mathrm{VR}}$ — the breaking gives $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}$, the weak factors arrive — $\mathrm{SU}(2)_R$ on the right index of the stage doublet, $\mathrm{SU}(2)_L$ by the separate chiral assumption — and hypercharge $Y=T_{3R}+\tfrac12(B-L)$ leaves $\mathrm{SU}(3)_c\times\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ in the interval, and the electroweak vacuum at $v$ leaves rank three (rank chain $3\to5\to4\to3$).

The discipline this forces: an article that quietly assumes hypercharge or chirality has fabricated its own premise, so both are carried as open items throughout and never as working assumptions — wherever a standard statement is written (the group, the hypercharge values, the Weinberg angle, the Higgs doublet, the $W$ and $Z$ masses) it is flagged as standard input, not as a framework result.

## The Load-Bearing Ideas

### 1. The three-way classification, and what it is for

Every item is sorted into one of three categories, and the distinction is the point of the article: established, meaning recomputed in the series and inherited here; obstacle with a known route, meaning the object does not exist but the computation that would produce it is identifiable; and obstacle with no route yet, meaning no mechanism has been proposed, since naming an object is not the same as having a route to it.

| Obstacle | Status | What would settle it |
|---|---|---|
| Chiral non-abelian action ($\mathrm{SU}(2)_L$ doublets and singlets) | Known route, outside the $\mathbb{B}$-valued construction | A declared carrier with $\mathrm{SU}(2)$-module structure, a two-slot connection, verified covariance |
| Weak hypercharge values $Y$ | No route yet | A derivation, e.g. anomaly cancellation on the framework's spectrum, or a no-go forcing $Y$ to be adjoined |
| Scalar sector: doublet, potential, expectation value, kinetic term | Known route, blocked | A connection-charged scalar with declared representation and a non-trivial invariant minimum |
| Fixing the representative | No route yet | A biquaternionic fixing functional, or a proof that physical content is orbit-invariant |

"Blocked" is stronger than "known route": the scalar needs the chiral action and the hypercharge assignments first, so the obstacles are not independent.

### 2. What the framework already reaches

The abelian minimal coupling is established: the centre is $\mathbb{B}_C=\mathrm{span}_{\mathbb{R}}\{e_t,ie_t\}$, whose $*$-unitary part is $\mathrm{U}(1)=\{\exp(i\theta_{\mathrm{cen}})\}$ with $\theta_{\mathrm{cen}}$ the central phase; localising it forces a connection with

$$
\tilde{A}_{\Phi,2}=\tilde{A}_{\Phi}-\tilde\nabla_\Phi\Gamma,
$$

where $\theta_{\mathrm{cph}}:=q\,2\pi\Gamma$ is the connection angle, $q$ the charge and $\Gamma$ the phase function, both real, so the link is a phase of modulus one. Two inherited facts matter: the symmetry group is canonically attached, being the $*$-unitary part of the centre, with no choice made in selecting it; and the mass term is linear and passes the continuous central phase, so the vector $\mathrm{U}(1)$ is conserved for the massive field. The negative fact is also inherited: the framework cannot fix the representative — treated here as an obstacle in its own right, because every statement about a massive vector spectrum is normally a statement in a fixed representative.

The non-abelian construction is established too: the vector part closes under the commutator,

$$
[e_a,e_b]=2\,\varepsilon_{abc}e_c,\qquad T_a=\tfrac12e_a,\quad [T_a,T_b]=\varepsilon_{abc}T_c,\quad 2\,\mathrm{Sc}(T_aT_b)=-\tfrac12\delta_{ab},
$$

with the decomposition and the dimension count boxed as one statement:

$$
\mathbb{B}_\Phi=\mathbb{R}(ie_t)\oplus\mathrm{SU}(2),\qquad\text{so the compact algebra available is } \mathrm{U}(2)=\mathrm{U}(1)\oplus\mathrm{SU}(2),\ \dim_{\mathbb{R}}=4.
$$

The compact factor is the unit real quaternions, $\mathrm{SU}(2)=\{\tilde u\in\mathbb{H}:\langle\tilde u\rangle_{\natural}=1\}=S^3=\mathrm{Spin}(3)$, of real dimension three — what it looks like once a complex structure on $\mathbb{H}$ has been chosen, and that choice is a choice of axis. Two things follow and the whole chiral wall is in them: a rotor can turn a frame, which is the Hermitian pair $\mathrm{Sd}_{\tilde u}(\vec v)=\tilde u\vec v\tilde u^{*}$ on the vector part, or carry a module, which is left multiplication $L_{\tilde u}$; a matter field is carried and not turned, so its carrier is a left module and the action is $L$ alone. And left multiplication gives both chiral letters the same rotor: the letter is a right-multiplication eigenvalue, left and right multiplications commute, so $(a\tilde\Xi)_L=a\tilde\Xi_L$ and $(a\tilde\Xi)_R=a\tilde\Xi_R$ — a group that cannot read the letter cannot be told to act on one letter only.

The connection, curvature and density are constructed on this algebra, with the adjoint law, the Bianchi identity and the invariant density $-\tfrac12\mathrm{tr}(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath})$ — a plain sum, since the metric is carried by the index positions and the reality classes of the components. Two gaps are inherited: the matter representation is not specified and the non-abelian chiral charge operator is not constructed; and no single Hermitian-conjugation eigenspace is invariant across all four components of the connection. So the construction is the general machinery of a Yang–Mills theory on $\mathrm{U}(2)$, and the match of dimensions is a coincidence of counting, not an identification.

### 3. The chiral-fermion obstacle: an algebra is not a chiral connection theory

Electroweak theory is chiral, and this is not a detail of its matter content but the reason its masses need a scalar. What the framework has: the algebra $\mathrm{SU}(2)$ present in the material sector by the decomposition; the non-abelian connection, curvature, adjoint law, Bianchi identity and invariant density on it; and a chiral abelian structure with two independent charges on the field — so both a non-abelian algebra and a chiral charge operator exist in the series, but not in the same construction.

Why they do not meet: the non-abelian construction couples the symmetry group to matter by left multiplication with a $\mathbb{B}$-valued connection, and a left multiplication keeps the letter, so the two parts of the field receive the *same* element $\tilde U$ and no choice of $\tilde U$ charges them differently.

The second, representation-theoretic statement of the same thing: $\mathbb{B}\cong M_2(\mathbb{C})$ is simple and Artinian, so every $\mathbb{B}$-module is a direct sum of copies of its unique simple module $\mathbb{C}^2$ and has complex dimension $2k$; a one-dimensional $\mathbb{B}$-module would therefore be trivial, and $\mathbb{B}$ has no nontrivial one-dimensional module — a right-handed singlet is not a structure the left-multiplication construction can express, since every nonzero $\mathbb{B}$-submodule is a sum of copies of $\mathbb{C}^2$, on which $\mathrm{SU}(2)$ acts nontrivially, so there is no sub-object on which that action is trivial.

What a chiral non-abelian structure would require: a connection whose generators act on one letter only, schematically $\tilde\Xi\mapsto T_a\tilde\Xi_L$, with $T_a$ the $\mathrm{SU}(2)$ generators multiplying on the left and the subscript selecting the part, so that the generator has two slots. The settling object is a declared carrier with an $\mathrm{SU}(2)$-module structure in which the $L$ part transforms in the doublet and the $R$ part in the singlet, a connection valued in that structure's two-sided actions, and a verification of covariance and of the resulting mass selection rule — the computation is standard, but naming the carrier is a decision the framework has not taken.

### 4. Weak hypercharge: nothing derives it

Nothing in the series derives weak hypercharge, its values, or even its character; no article assigns hypercharges of its own. Three separate facts make the gap precise: first, the framework's own abelian factor is vector-like, since a central element acts as a scalar on $M_2(\mathbb{C})$ and gives every component the same charge, whereas $Y(\tilde\Xi_L)\neq Y(\tilde\Xi_R)$ for the electron. Second, the chiral abelian structure that does exist leaves its charges free: the charge is the right multiplication $\tilde\Xi\mapsto\tilde\Xi b$ with $b$ built from $q_L$ and $q_R$, and the mass selection rule is $q_L=q_R$ — exactly the room a chiral abelian factor needs, two independent charges, but both are parameters and nothing fixes them. Third, even the character of the framework's abelian factor is undecided: under the Lorentz-conjugate interpretation a central phase acts axially rather than vector-like, so the framework does not yet say whether its own $\mathrm{U}(1)$ is vector-like or axial, and a fortiori whether it can play the role of hypercharge.

A fourth related gap is the relative normalisation of the two couplings: 

$$
\tan\theta_W=\frac{g_{\mathrm{Y}}}{g},\qquad e=g\sin\theta_W=g_{\mathrm{Y}}\cos\theta_W,\qquad Q_{\mathrm{em}}=T_3+Y,
$$

in the normalisation in which the scalar doublet carries $Y=\tfrac12$; the framework supplies two couplings, $\kappa$ non-abelian and $q$ abelian, as free parameters and no embedding, so neither the mixing angle nor the electric-charge relation is derived. What would settle it: the standard route is not an assumption but a computation — anomaly freedom together with the observed electric-charge spectrum fixes the assignments up to normalisation — so the object is a biquaternion anomaly computation on the framework's spectrum, which would either reproduce the standard conditions, making $Y$ a framework object, or fail to.

### 5. The scalar sector, and why it is contingent

The need is established on the framework's own terms: the mass selection rule says a bare Dirac mass is invariant if and only if $q_L=q_R$, so a genuinely chiral fermion has no invariant mass, and its mass must wait for a field carrying $q_L-q_R$ — which is what the Standard Model's Higgs supplies. What the framework has is a scalar *field type* but not a scalar *sector*: a complex scalar biquaternion field $\tilde\Xi=\xi_{\mathrm{scl}}e_t$ obeying a massive Klein–Gordon equation, whose mass term is linear, so the central phase survives the mass — a scalar carrying the central $\mathrm{U}(1)$, which is exactly the vector-like abelian factor that hypercharge is not.

Three dependencies make this structural: it needs the chiral action, since a scalar compensating a chiral fermion must carry the same non-abelian representation structure the chiral obstacle leaves unbuilt, and without a chiral $\mathrm{SU}(2)_L$ there is no doublet for the scalar to be; it needs hypercharge, since the Standard Model's scalar is an $\mathrm{SU}(2)_L$ doublet of hypercharge $\tfrac12$ and both the doublet and the $\tfrac12$ are missing objects; and it is contingent on the mass interpretation, because if the framework deploys a Majorana-type coupling on the real structure, the field that carries it must be neutral or in a real representation and the Higgs story is replaced.

### 6. The dependency chain

Two items are upstream of everything else. A chiral matter representation, and a decision about its carrier: either the framework supplies an object on which $\mathrm{SU}(2)_L$ acts with inequivalent left and right representations — which by the pseudoreality argument cannot be the left action of $\mathbb{B}$ and must be a two-slot or otherwise enlarged structure — or it is shown that the chiral sector must be adjoined as an independent representation. And a weak hypercharge assignment, derived or refused: either hypercharge comes out of an internal principle, the anomaly route being the standard candidate, or it is shown that the framework's abelian factor cannot carry two independent charges and that $Y$ must be adjoined; as with chirality, the honest alternatives are a derivation and a no-go, and an assumption is neither. A third item is a condition on all physical statements: a principle fixing the representative, or an invariant formulation, without which the framework can compute curvature components but cannot say what the massive spectrum is, because it cannot connect an orbit to an observation. With those settled the rest is ordinary work — build the scalar doublet, expand its kinetic term, read off the vector masses, write the Yukawa coupling, compute the anomaly — and the framework would inherit the empirical equivalence the corpus records unless it makes a prediction standard electroweak theory does not.

## Five-Sentence Summary

1. The framework reaches $\mathrm{U}(2)=\mathrm{U}(1)\oplus\mathrm{SU}(2)$, of real dimension four, as the compact algebra of $\mathbb{B}_\Phi=\mathbb{R}(ie_t)\oplus\mathrm{SU}(2)$, with a canonical abelian minimal coupling and a full non-abelian connection, curvature, Bianchi identity and invariant density.
2. That dimension match is a coincidence of counting and not an identification, because the non-abelian action is left multiplication, which gives both chiral letters the same rotor and is therefore vector-like.
3. The chiral obstacle is known-route but outside the $\mathbb{B}$-valued construction: it needs a two-slot action $\tilde\Xi\mapsto T_a\tilde\Xi_L$ on a declared carrier, since $\mathbb{B}\cong M_2(\mathbb{C})$ has only modules of complex dimension $2k$.
4. Weak hypercharge has no route yet: the centre is scalar and so vector-like, the chiral charges $q_L$, $q_R$ are free parameters with selection rule $q_L=q_R$, the factor's character is undecided, and the two couplings fix no angle $\tan\theta_W=g_{\mathrm{Y}}/g$.
5. The scalar sector is known-route but blocked behind the value split and hypercharge, and the representative-fixing problem has no route, so the framework's own algebra has the algebra of the electroweak theory and not the theory — while the primordial $\mathrm{SU}(4)$ model recovers the electroweak sector below $M_{\mathrm{VR}}$ by the arrival of the right triplet on the stage doublet's right index and the left triplet by the separate chiral assumption.

## One-Sentence Version

The framework owns the electroweak algebra — $\mathrm{U}(2)$ of real dimension four, with canonical abelian and non-abelian constructions — but its left multiplication is vector-like and its centre is scalar, so the chiral action, the hypercharge values, the scalar sector and the fixing of the representative remain obstacles, two of them with no route yet.

## What This Simplification Omits

- The summary, notation table, further reading, the chirality operator convention details and the unit laws, the mass-bilinear and real-structure discussion, the section "Choice of Representative and the Physical Content of an Orbit", the full eighteen-row ledger, and the empirical-status caution.

Kept: the claim; the discipline about fabricated premises and flagged standard input; the three-way classification with the full four-row obstacle table and the meaning of "blocked"; the centre, $\theta_{\mathrm{cen}}$, the connection transformation law with $\theta_{\mathrm{cph}}=q\,2\pi\Gamma$, the canonical attachment and the linear mass term; the non-fixing of the representative as an obstacle; the commutator display with $2\mathrm{Sc}(T_aT_b)=-\tfrac12\delta_{ab}$; the boxed $\mathbb{B}_\Phi$ decomposition with dimension four; $\mathrm{SU}(2)=S^3=\mathrm{Spin}(3)$ and the complex-structure choice; the turn-versus-carry distinction with $\mathrm{Sd}_{\tilde u}$; the letter-preserving computation $(a\tilde\Xi)_L=a\tilde\Xi_L$; the curvature, adjoint law, Bianchi identity and invariant density; the two inherited gaps; the counting-not-identification qualification; the chiral obstacle in both forms with the $2k$ module argument; the two-slot requirement and the settling object; the three hypercharge facts with $Y(\tilde\Xi_L)\neq Y(\tilde\Xi_R)$ and the selection rule $q_L=q_R$; the angle display and $Y=\tfrac12$; the anomaly route; the scalar field type with $\xi_{\mathrm{scl}}e_t$ and the linear mass; the three dependencies including the Majorana contingency; the dependency chain with derivation-or-no-go for both upstream items; the representative as a condition on all statements; the ordinary-work list; and the empirical-equivalence caution.
