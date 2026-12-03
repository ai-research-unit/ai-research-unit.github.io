# __Antilinear Structure and the Two Kinds of Mass in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/antilinear-structure-and-the-two-kinds-of-mass-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A mass term is the only term with no derivative, so it must pair the field with another field or with a conjugate, and each choice of involution is a different kind of mass: the Dirac mass is linear and pairs the two parts named by the subscript, the Majorana mass is antilinear and pairs the field with its charge conjugate, and the algebra's own real structure $\flat$ is *not* the module's charge conjugation — a confusion whose physical mark is a dispersion, since the single-field equation $\tilde\nabla_\Phi\tilde\Xi=2\pi\nu_m\tilde\Xi^{\flat}$ has nullity $0$ on the timelike shell and $4$ on the spacelike locus.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, real dimension $8$; $\natural$ quaternion conjugation (linear, reverses the vector part); $\bar{\cdot}$ complex conjugation (antilinear, negates $i$); ${}^{*}=\overline{\cdot^{\natural}}$ Hermitian conjugation; $\flat=-{}^{*}$ anti-Hermitian conjugation, the algebra's real structure with fixed space $\mathbb{B}_\Phi$; $\mathcal{C}$ the module's charge conjugation, $\mathcal{C}[\tilde\Xi]=-\vec e_y\tilde\Xi^{*}\vec e_y$; $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$ the field; $\nu_m=mc/h$; $\nu_t^{\prime},\vec\nu_\Phi$ the wave numbers; $\theta_{\mathrm{cen}}$ the central phase; $\tilde P_\Phi$ the wave-number element.

## The Load-Bearing Ideas

### 1. A mass is a pairing with a conjugate, and the involution indexes the kind

Writing the free equation as $\mathcal{D}\tilde\Xi=$ (mass term) with $\mathcal{D}$ first order, the mass term is what survives when every derivative is dropped; being non-derivative it cannot pair the field with a gradient, and being bilinear and built from one field it must pair the field with another field or with a conjugate: mass $\sim\tilde\Xi^{\bullet}\tilde\Xi$ or $\tilde\Xi\tilde\Xi^{\bullet}$, with $\bullet$ one of ${}^{\natural}$, $\bar{\cdot}$, ${}^{*}$, $\flat$.

The involutions are not interchangeable — they have different fixed spaces — so each choice is a different kind of mass, and that is the whole content of "the two kinds".

Two kinds are realised: one needs no involution at all (the Dirac mass, pairing $\tilde\Xi_L$ with $\tilde\Xi_R$, two independent parts of one field, linear), and the other is the conjugation (the Majorana mass, pairing $\tilde\Xi$ with $\tilde\Xi^{\bullet}$, requiring a reality condition that halves the field's independent components). The count is decisive before any dynamics: the Dirac field has $8$ real components and the Majorana field $4$, the fixed space of an antilinear involution being half, so the Majorana field is a carrier of half the size singled out by an antilinear structure rather than by a linear constraint bolted on.

The transform gives the halving its reason: complex conjugation in position space becomes reflection in the wave number, $\mathcal{F}[\bar f](\nu_\Phi)=\overline{\mathcal{F}[f](-\nu_\Phi)}$, so an antilinear reality condition pairs $\nu_\Phi$ with $-\nu_\Phi$ and never a label with itself — a pair $\{\nu_\Phi,-\nu_\Phi\}$ carries two real numbers where an unconstrained pair carries four.

### 2. The two masses side by side

In biquaternionic form the Dirac mass is two equations, one per value read by the test: $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$ and $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$, the second the quaternion conjugate of the first; the massless case is the pair, not either member. Applying $\tilde\nabla_\Phi$ from the left to the second and substituting the first gives $\Box_\Phi\tilde\Xi_L=4\pi^2\nu_m^2\tilde\Xi_L$, and likewise for $\tilde\Xi_R$, so the pair sits on the physical mass shell — the order matters, and both gradients acting from the left is exactly what one-sided means.

The Majorana term is $\mathcal{L}_{\text{Majorana}}=-\frac12m_M\mathrm{Sc}(\tilde\Xi_L\vec e_x\tilde\Xi_L)+\text{h.c.}$: the part stands in both slots, the only structure between them the unit on the right, and the multiplier squares to minus the identity because $\vec e_x^2=-e_t$, so the bracket is a transposition pairing rather than a scalar product — which is why the term needs its h.c. to be real.

The contrasts: the Dirac mass pairs $\tilde\Xi_L$ with $\tilde\Xi_R$ on the identity, conserves fermion number and is invariant under the continuous phase; the Majorana mass pairs $\tilde\Xi$ with $\tilde\Xi_c$ on the antilinear $\mathcal{C}$, violates fermion number by $2$, is not invariant under that phase, and needs the reality condition $\tilde\Xi_c=\tilde\Xi$. Both are masses and neither is a mistake: both are non-derivative bilinears.

### 3. Two real structures, on two different spaces

The framework calls $\flat$ the algebra's real structure and the neutrino companion calls $\mathcal{C}$ a real structure too; both are antilinear, both are involutions, both have fixed spaces of real dimension $4$ — and they are different.

$\flat$ acts on the algebra, is defined on the generators by $e_t\mapsto-e_t$, $\vec e_\imath\mapsto\vec e_\imath$, $i\mapsto i$, has fixed space $\mathbb{B}_\Phi$, and is *not* respected by the kinetic operator. $\mathcal{C}$ acts on the module $\mathcal{S}_{\mathrm{rep}}=S\oplus\bar{S}$, is $\mathcal{C}[\tilde\Xi]=-\vec e_y\tilde\Xi^{*}\vec e_y$ with $\mathcal{C}^2=+1$, has the Majorana space as fixed space, and *is* respected by the kinetic operator — the CPT companion verifies on the free equation that $\mathcal{C}$ carries solutions to solutions.

The dimension count does not identify them: the algebras and the modules have parallel vocabularies — conjugation, real structure, sectors, chirality — and the parallel is not an identity.

### 4. The algebra-level self-pairing fails on the dispersion

Form the single antilinear equation $\tilde\nabla_\Phi\tilde\Xi=2\pi\nu_m\tilde\Xi^{\flat}$; it is well formed, and what disqualifies it is its solutions. With the central-phase ansatz the antilinear map conjugates the phase, so the minimal ansatz is the two-frequency superposition $\tilde\Xi=\tilde\Xi_0e^{i\theta_{\mathrm{cen}}}+\tilde\Xi_1e^{-i\theta_{\mathrm{cen}}}$, and matching exponentials gives $i\tilde P_\Phi\tilde\Xi_0+m\tilde\Xi_1^{*}=0$ and $i\tilde P_\Phi\tilde\Xi_1-m\tilde\Xi_0^{*}=0$ — $16$ real equations in $16$ real unknowns.

| locus | shell condition | nullity |
|---|---|---|
| timelike | $4\pi^2\nu_t^{\prime2}=4\pi^2\nu_\Phi^2+m^2$ | $0$ |
| spacelike | $4\pi^2\nu_\Phi^2=4\pi^2\nu_t^{\prime2}+m^2$ | $4$ |
| elsewhere | — | $0$ |

The nullity, computed by exact elimination over the integers and independent of the momentum within each row, vanishes on the physical shell and jumps to four on the spacelike locus: the equation has no timelike solutions and a four-real-dimensional family of spacelike ones, so its propagating modes are spacelike at any $m\neq0$.

The failure does not show that antilinear equations are unphysical — a Majorana mass is antilinear and physical — nor that the equation is a notation error. The sharp statement: the framework had two real structures and used one where the other was meant, and the dispersion is the physical mark of the substitution. A Majorana mass pairs the field with a conjugate defined on the same space as the field, and its kinetic operator acts consistently on the reduced real form; the algebra-level equation pairs the field with the algebra's $\flat$, which the field's own kinetic operator does not respect, since left multiplication by a spatial generator carries $\mathbb{B}_\Phi$ out of itself.

The four involutions make the diagnosis exact — the same gradient and the same mass for each $J$ in $\tilde\nabla_\Phi\tilde\Xi=m\,J(\tilde\Xi)$:

| involution | type | fixed space | nullity, timelike | nullity, spacelike |
|---|---|---|---|---|
| ${}^{\natural}$ | linear | $\mathbb{B}_C$, dim $2$ | $2$ | $0$ |
| $\bar{\cdot}$ | antilinear | $\mathbb{B}_H$, dim $4$ | $0$ | $8$ |
| ${}^{*}$ | antilinear | $\mathbb{B}_\Psi$, dim $4$ | $0$ | $4$ |
| $\flat=-{}^{*}$ | antilinear | $\mathbb{B}_\Phi$, dim $4$ | $0$ | $4$ |

The failure is not a property of $\flat$ alone nor of one choice among the three antilinear involutions: it is a property of every antilinear self-pairing of the algebra.

### 5. The three charge classes are the three division rings

The trichotomy charged / neutral / truly neutral is usually a list of examples and is a theorem: there are exactly three real division algebras (Frobenius), so there are exactly three classes. $\mathbb{R}$: conjugation does nothing, the field is its own antiparticle — **truly neutral** ($\gamma$, $Z$, $\pi_0$). $\mathbb{C}$: a nontrivial involution with two eigenspaces — **charged**, two distinct states $\pm1$. $\mathbb{H}$: fixes a real line and reverses three units — **neutral**, same charge, distinct state, its own name for the antiparticle.

**'Neutral' is not the absence of charge but a conjugation with a fixed line and no fixed phase** — a fact about the carrier, not a measurement. And **no fourth class can exist**, because it would need a fourth division algebra: the exhaustiveness is Frobenius's, not the particle list's.

### 6. What the antilinear structure is for

The algebra's real structure is retained, and used in four ways, none a Dirac mass: the $\mathbb{B}_\Psi/\mathbb{B}_\Phi$ split itself, whose sectors are the fixed spaces of $\flat$ and ${}^{*}$; the invariant bilinear pairings and the trace, where $\mathrm{Re}\,\mathrm{Sc}(\tilde Q^{\flat}\tilde P_\Phi)$ is the negative of the Euclidean inner product of $\mathbb{R}^8$ and $\mathrm{Re}\,\mathrm{Sc}(\tilde Q^{*}\tilde P_\Phi)$ is that inner product itself; Kramers degeneracy, which an antiunitary operator commuting with the Hamiltonian and squaring to $-1$ forces; and the discrete symmetries, charge conjugation and time reversal, whose antilinearity the CPT companion shows is forced.

In every one of these uses the pairing is a constraint or a symmetry, not the mass of the Dirac equation — the pattern the algebra-level equation violates.

What the framework does not do: it does not derive the values of either mass and does not decide which kind a given fermion carries; that is empirical input, and the framework supplies only the algebraic distinction and the reality structure each kind is built on.

## Five-Sentence Summary

1. A mass term carries no derivative, so it must pair the field with another field or a conjugate, and the involution chosen indexes the kind of mass.
2. The Dirac mass is linear, pairs $\tilde\Xi_L$ with $\tilde\Xi_R$, keeps $8$ real components and conserves fermion number; the Majorana mass is antilinear, pairs the field with its charge conjugate, keeps $4$ components and violates fermion number by $2$.
3. The algebra's $\flat$ and the module's $\mathcal{C}$ are both antilinear involutions with four-dimensional fixed spaces, but only $\mathcal{C}$ is respected by the kinetic operator.
4. The single-field equation built on $\flat$ has nullity $0$ on the timelike shell and $4$ on the spacelike locus — spacelike propagating modes — and the four-involution table shows this holds for every antilinear self-pairing.
5. The antilinear structure remains in use for the sector split, the bilinear pairings, Kramers degeneracy and the discrete symmetries, while the mass values themselves stay empirical.

## One-Sentence Version

A mass is a pairing with a conjugate and the involution chosen is the kind of mass, so the Dirac mass is linear and the Majorana mass antilinear — and the algebra's real structure $\flat$ is not the module's charge conjugation, a substitution whose mark is a dispersion with nullity $0$ on the timelike shell and $4$ on the spacelike locus.

## What This Simplification Omits

- The full involution table in the opening section, the section on why the Dirac mass is not a self-pairing, the four levels of the name "charge conjugation", the legacy Pauli gamma formulation, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the mass-as-pairing argument; the involution list; the Dirac/Majorana component counts $8$ and $4$; the transform's reflection reading; the two Dirac equations with their Klein–Gordon consequence; the Majorana Lagrangian with the $\vec e_x^2=-e_t$ reason for the h.c.; the two-mass contrasts; the two-real-structures comparison including kinetic respect; the $\mathcal{C}$ formula and its involutivity; the algebra-level equation, its two-frequency ansatz and its two $16$-real-equation displays; both nullity tables; the two misreadings and the corrected diagnosis; the four uses of the antilinear structure; and the empirical gap.
