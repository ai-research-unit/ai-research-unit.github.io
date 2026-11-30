# __The Four Forms and the Four Norms (simplified)__

----> <a href="../articles_physics/the-four-forms-and-the-four-norms.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The scalar part of a product is a form of a pair, and the four products give exactly four forms and, read at two equal arguments, four norms — plain, quaternionic, Hermitian, Krein — of inertias $(4,4)$, $(4,4)$, $(8,0)$ and $(2,6)$; only the quaternionic norm is multiplicative and only the Hermitian one is definite, and no function on the algebra is both, because the zero divisors make $z_+z_-=0$ for the non-zero pair $z_\pm=e_t\pm i\vec e_x$.

## The Load-Bearing Ideas

### 1. A form is a scalar part, and there are four of them

The form of an operation $f$ is the function $(\tilde Q_1,\tilde Q_2)\mapsto\mathrm{Sc}\,f(\tilde Q_1,\tilde Q_2)$, with $\mathrm{Sc}$ the scalar part; it is bilinear when the second slot is read without the star and sesquilinear when read with it. A bilinear form is symmetric because the commutator is purely vector, $[\tilde Q_1,\tilde Q_2]=2\vec Q_1\times\vec Q_2$, and the scalar part kills it; a sesquilinear form is conjugate-symmetric, which is what makes its algebraic norm real. The four antisymmetric operations carry the identically zero form, and a zero form is not counted as a fifth form.

### 2. The four forms, and the two-by-two grid that generates them

| Product | Form | Coordinates | On the basis ($\mathrm E=\operatorname{diag}(1,-1,-1,-1)$, $\mathrm I_4$ the identity) | Inertia over $\mathbb{R}$ | Null set | Values land in |
|---|---|---|---|---|---|---|
| plain bilinear | $P$ | $Q_{1t}Q_{2t}-(\vec Q_1,\vec Q_2)$ | $\mathrm E$ | $(4,4)$ | the complex cone of real dimension six | $\mathbb{C}$ |
| quaternionic bilinear | $N$ | $Q_{1t}Q_{2t}+(\vec Q_1,\vec Q_2)$ | $\mathrm I_4$ | $(4,4)$ | $\mathcal N$, the zero-divisor cone, real dimension six | $\mathbb{C}$ |
| plain sesquilinear | $H$ | $Q_{1t}\overline{Q_{2t}}+(\vec Q_1,\overline{\vec Q_2})$ | $\mathrm I_4$ | $(8,0)$ | $\{0\}$ | $\mathbb{R}$ |
| quaternionic sesquilinear | $\mathrm{Kr}$ | $Q_{1t}\overline{Q_{2t}}-(\vec Q_1,\overline{\vec Q_2})$ | $\mathrm E$ | $(2,6)$ | $\mathcal K$, the Krein cone $\{\lvert Q_t\rvert=\lvert\vec Q\rvert\}$, real dimension seven | $\mathbb{R}$ |

The grid is the whole of the subject: the first factor is read either as it stands or through the quaternion conjugation ${}^{\natural}$, the second either as it stands or through the star ${}^{*}$. The second slot decides composition versus pairing — bilinear and iterable, or sesquilinear and merely evaluable — and it is what makes an algebraic norm real. The first slot decides the signs on the basis and the inertia, since ${}^{\natural}$ multiplies the vector part by $-1$ and turns $\mathrm E$ into $\mathrm I_4$.

The eight remaining operations add no form. A symmetric part keeps the scalar part of its parent and an antisymmetric part kills it — for the bilinear families because the scalar part is symmetric, for the sesquilinear ones because the exchanged value has the same scalar part — so the twelve operations carry exactly four non-zero forms, each shared by a parent and by the symmetric part of its family. The four are distinct functions of a pair: at $\tilde Q_1=\vec e_x$, $\tilde Q_2=\vec e_x+i\vec e_x$ they take $-(1+i)$, $1+i$, $1-i$, $-(1-i)$.

Isometry groups. The operators preserving a form give $\mathrm{Isom}(P)=O_4(\mathbb{C})$, $\mathrm{Isom}(N)=O_4(\mathbb{C})$, $\mathrm{Isom}(H)=\mathrm{U}(4)$, $\mathrm{Isom}(\mathrm{Kr})=\mathrm{U}(1,3)$, of real dimensions $12$, $12$, $16$, $16$: the substitution $\vec Q\mapsto i\vec Q$ carries $P$ to $N$, so the two bilinear groups are one group in two coordinate systems, while the Hermitian pair cannot be conjugated into each other because $\mathrm{E}$ has inertia $(1,3)$ and $\mathrm{I}_4$ has $(4,0)$. The quaternion conjugation lies in all four groups, so the fundamental symmetry of the indefinite structure is a symmetry of every measure, not of the Krein form alone.

### 3. The four norms and the impossible pair

| Norm | Letter | Coordinates | Inertia | Null set | Multiplicative | Definite |
|---|---|---|---|---|---|---|
| plain | $P(\tilde Q)=\mathrm{Sc}(\tilde Q^{2})$ | $Q_t^{2}-Q_x^{2}-Q_y^{2}-Q_z^{2}$ | $(4,4)$ | complex cone | no | no |
| quaternionic | $\langle\tilde Q\rangle_{\natural}=\mathrm{Sc}(\tilde Q^{\natural}\tilde Q)$ | $Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$ | $(4,4)$ | $\mathcal N$ | yes | no |
| Hermitian | $H(\tilde Q)=\mathrm{Sc}(\tilde Q\tilde Q^{*})$ | $\lvert Q_t\rvert^{2}+\lvert Q_x\rvert^{2}+\lvert Q_y\rvert^{2}+\lvert Q_z\rvert^{2}$ | $(8,0)$ | $\{0\}$ | no | yes |
| Krein | $\mathrm{Kr}(\tilde Q)=\mathrm{Sc}(\tilde Q^{\natural}\tilde Q^{*})$ | $\lvert Q_t\rvert^{2}-\lvert\vec Q\rvert^{2}$ | $(2,6)$ | $\mathcal K$ | no | no |

The quaternionic norm is multiplicative: $\langle\tilde Q_1\tilde Q_2\rangle_{\natural}=\langle\tilde Q_1\rangle_{\natural}\langle\tilde Q_2\rangle_{\natural}$, because the cross terms $(v_2,v_1\times v_2)$ and $(v_1,v_1\times v_2)$ vanish and Lagrange's identity $(v_1\times v_2,v_1\times v_2)=(v_1,v_1)(v_2,v_2)-(v_1,v_2)^{2}$ cancels the mixed term; it gives $\tilde Q\tilde Q^{\natural}=\langle\tilde Q\rangle_{\natural}e_t$, the inverse $\tilde Q^{-1}=\tilde Q^{\natural}/\langle\tilde Q\rangle_{\natural}$, and the criterion an element is invertible exactly when its quaternionic norm is non-zero, with $\langle\cdot\rangle_{\natural}=1$ the group of invertibles.

No function is both definite and multiplicative. If $g(0)=0$ were both, then with $z_+z_-=0$ and $z_\pm\neq0$ one would have $g(z_+)g(z_-)=g(0)=0$ while definiteness makes both values non-zero. The obstruction is the zero divisor and not the failure of commutativity: the quaternions are not commutative and $q\mapsto q\bar q$ is definite and multiplicative because they have no zero divisors, while the commutative dual numbers $\mathbb{C}[\varepsilon]/(\varepsilon^{2})$ admit no definite multiplicative function, since $g(\varepsilon)^{2}=g(0)$ forces $g(\varepsilon)=0$ on a non-zero element. Each of the other three norms fails multiplicativity at one substitution: $P(\vec e_x\vec e_y)=-1$ against $P(\vec e_x)P(\vec e_y)=1$; $H(\vec e_x+i\vec e_y)=2$ while $(\vec e_x+i\vec e_y)^{2}=0$; $\mathrm{Kr}(e_t+\vec e_x)=0$ while $(e_t+\vec e_x)^{2}=2\vec e_x$ has value $-4$.

| | Definite | Not definite |
|---|---|---|
| Multiplicative | empty | $N$ |
| Not multiplicative | $H$ | $P$ and $\mathrm{Kr}$ |

The empty cell is the proposition. The Hurwitz comparison: in $\mathbb{R}$, $\mathbb{C}$, $\mathbb{H}$, $\mathbb{O}$ the norm form is definite and multiplicative at once because there are no zero divisors, and the two senses of *norm* coincide; in $\mathbb{B}$ the complexification creates zero divisors, $N$ keeps multiplicativity and loses definiteness, and $H$ keeps definiteness and loses multiplicativity. The split is the failure of $\mathbb{B}$ to be a normed division algebra.

Two senses of norm are kept apart: the algebraic norm maps into the ring ($\mathbb{C}$ for the bilinear forms, $\mathbb{R}$ for the sesquilinear ones); the topological norm is the single positive square root $\lVert\tilde Q\rVert=H(\tilde Q)^{1/2}$, which alone gives distances, balls, convergence, bounded operators and completion.

### 4. On the two sectors, and on the real part

The adjoint ${}^{*}$ is an involution, so its $\pm1$ eigenspaces are the sectors: the material sector $\mathbb{B}_{\Phi}$ is anti-Hermitian, $\tilde R_\Phi=iq'_te_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z$ with real $q'$'s, and the informational sector $\mathbb{B}_{\Psi}$ is Hermitian, $\tilde H_\Psi=q_te_t+i(q'_x\vec e_x+q'_y\vec e_y+q'_z\vec e_z)$. On each sector the four forms coincide in pairs with a sign:

$$
P=-H,\quad \mathrm{Kr}=-N\ \text{on}\ \mathbb{B}_\Phi;\qquad P=H,\quad \mathrm{Kr}=N\ \text{on}\ \mathbb{B}_\Psi,
$$

because on $\mathbb{B}_\Phi$ the coefficients satisfy $\overline{Q_{\imath}}=-\varepsilon_{\imath}Q_{\imath}$ and on $\mathbb{B}_\Psi$ the relation $\overline{Q_{\imath}}=\varepsilon_{\imath}Q_{\imath}$. These are identities of forms and not agreements of products. The restricted inertias follow:

| Sector | $P$ | $N$ | $H$ | $\mathrm{Kr}$ |
|---|---|---|---|---|
| $\mathbb{B}_\Phi$ (material) | $(0,4)$ | $(3,1)$ | $(4,0)$ | $(1,3)$ |
| $\mathbb{B}_\Psi$ (informational) | $(4,0)$ | $(1,3)$ | $(4,0)$ | $(1,3)$ |

On real elements the four collapse to two: coefficientwise conjugation is the identity, so $P=\mathrm{Kr}$ and $N=H$, and a computation restricted to real coefficients sees two and hides the other two.

### 5. Object and reading: what each of the four can and cannot be

The plain form is a sector flag, not a metric. $P(\tilde R_\Phi)=-(q_t^{\prime\,2}+q_x^{2}+q_y^{2}+q_z^{2})<0$ and $P(\tilde H_\Psi)=q_t^{2}+q_x^{\prime\,2}+q_y^{\prime\,2}+q_z^{\prime\,2}>0$: its sign is the sector and its modulus the Hermitian norm, so it measures neither half. The decisive comparison: $P(e_t+\vec e_x)=0$ on an invertible element while $P(e_t+i\vec e_x)=2$ on a zero divisor — a function that vanishes on an invertible and not on a non-invertible decides no invertibility and cannot measure reversible operations. The complex cone is neither the light cone nor the zero-divisor cone.

The Hermitian norm is the only measure that can be normalised. Probability needs a positive number dividable by its total, a state needs a sphere, a limit needs a topology — one requirement, met only here, since its square root gives distance, balls, convergence and completion. It is blind to the sector: the same sum of four squared moduli on both, so a material and an informational element of equal moduli weigh the same, and their difference is a difference of a bilinear form and not of a measure. It supplies the weight, not the state; and that the definite Hermitian form is physical probability is the hypothesis of the informational sector, not a theorem of the algebra.

The quaternionic norm is the only measure that survives a product, and multiplicativity has immediate consequences: the value of a composite is the product of the values, the invertibles, zero divisors and null set are closed under multiplication, and $N=1$ is a group with inverse $\tilde Q^{\natural}/N(\tilde Q)$ — the conjugation supplies the direction and the norm the scale, and a norm-zero element has no scale to divide by. On the material sector the same number is the interval, $N(\tilde R_\Phi)=-q_t^{\prime\,2}+q_x^{2}+q_y^{2}+q_z^{2}$, of inertia $(3,1)$, with the null cone as zero set and the hyperboloids $N=-m^{2}c^{2}$ as level sets; one function, two readings.

The Krein norm is a signed content, the difference of the temporal and spatial contents, with the balance surface $\mathcal K=\{\lvert Q_t\rvert=\lvert\vec Q\rvert\}$ of real dimension seven. Its level sets are not spheres but hyperboloids of different topology, $\{\mathrm{Kr}=1\}\cong S^{1}\times\mathbb{R}^{6}$ and $\{\mathrm{Kr}=-1\}\cong\mathbb{R}^{2}\times S^{5}$, so no level set is a sphere; and $\mathrm{Kr}(\tilde Q_1,\tilde Q_2)=H(\tilde Q_1^{\natural},\tilde Q_2)$ — an indefinite geometry is a definite one with a chosen conjugation, and the conjugation is ${}^{\natural}$ and not multiplication by the central $i$, which has order four.

The mass shell is a level set. The spectrum's two values multiply to the norm, $(Q_t+iB)(Q_t-iB)=Q_t^{2}+B^{2}=N(\tilde Q)$, so the shell $N=-m^{2}c^{2}$ is a level set of a symmetric function of the two spectral values and not a third object; on the material sector $m=\sqrt{-N}/c$. It fixes no mass value, no spin, no charge, no multiplicity.

The interval is a pair of counts and the alphabet a convention: on a slice with one imaginary coordinate the quaternionic norm counts one minus and three pluses; on the real grade the plain form's sign data does the same job ($P=t^{2}-q_x^{2}-q_y^{2}-q_z^{2}$); and multiplication by the central $i$ exchanges the sectors and reverses the two bilinear norms, $P(i\tilde Q)=-P(\tilde Q)$, $N(i\tilde Q)=-N(\tilde Q)$, $H(i\tilde Q)=H(\tilde Q)$, $\mathrm{Kr}(i\tilde Q)=\mathrm{Kr}(\tilde Q)$ — the imaginary unit flips the two complex measures and is invisible to the two real ones.

## What the Article Does Not Claim

- The four words are a naming and not a theorem: the algebra proves that four forms exist, are distinct, have inertias $(4,4)$, $(4,4)$, $(8,0)$, $(2,6)$, that one is multiplicative and another definite, and that no function is both; not that these are the four quantities a physical theory evaluates.
- Three levels of inertia are kept apart: the values on a basis, the realified inertia, and the restricted inertia of a sector.
- A norm is not a distance until positivity is declared; the algebraic and topological senses differ.
- The sector coincidences $P=\pm H$, $\mathrm{Kr}=\pm N$ are identities of forms and do not make the four products agree, the Krein form a probability or the plain form an interval.
- The entry states no dynamics, no mass value, no symmetry group and no state space: the mass shell is a level set, the interval a metric and not an equation of motion, the volume a signed content and not a field.
- The four cuts are four and not one: a degenerate biquaternion is not the same object as a zero divisor for any letter, and only the quaternionic cut coincides with the non-invertibles, and only off the origin.
- On the whole algebra over $\mathbb{C}$ both bilinear forms are neutral, of inertia $(4,4)$; the interval of a sector is a restriction.

## Five-Sentence Summary

1. A form is the scalar part of a product, and the two slots — the quaternion conjugation in the first, the star in the second — generate exactly four: plain, quaternionic, Hermitian and Krein, of inertias $(4,4)$, $(4,4)$, $(8,0)$ and $(2,6)$ with null sets the complex cone, the zero-divisor cone, the origin and the Krein cone.
2. The eight remaining operations add no fifth form, because symmetrisation keeps the scalar part and antisymmetrisation kills it, and the four isometry groups are $O_4(\mathbb{C})$ twice, $\mathrm{U}(4)$ and $\mathrm{U}(1,3)$.
3. Read at two equal arguments the forms give four norms, of which only the quaternionic is multiplicative — giving the interval, the inverse and the invertibility criterion — and only the Hermitian is definite, giving the weight and the topological norm.
4. No function is both definite and multiplicative, since $z_+z_-=0$ for non-zero $z_\pm=e_t\pm i\vec e_x$, so the obstruction is the zero divisor and not non-commutativity.
5. On the material sector the quaternionic norm is the interval and the level set $N=-m^{2}c^{2}$ the mass shell, on the informational sector the definite form is the weight, and the Krein norm is a signed content whose fundamental symmetry is the quaternion conjugation.

## One-Sentence Version

Four forms and four norms come from one grid of two dials, and the algebra's own theorem — that the zero divisors forbid any function being both definite and multiplicative — fixes which of them can be a probability and which an interval.

## What This Simplification Omits

- The proofs of multiplicativity's cancellation and of the multiplicativity failures in full, the qualified regular and degenerate pairs, the six-subspace restriction list, the alternating companion of the sesquilinear forms, the readings I.7.a, I.7.e's full double-bookkeeping discussion and I.7.h to I.7.l, the Summary of Notation and Further Reading.

Kept: the definition of a form with both symmetries and the zero-form exclusion; the four-form table with basis values, inertias, null sets and landing rings; the grid and what each slot decides; the four-values witness; the isometry groups with dimensions and the all-four symmetry; the four-norm table with multiplicativity and definiteness columns; the multiplicativity proof's key identity and the inverse; the invertibility criterion; the impossibility proof with $z_\pm$; the quaternion-versus-dual-numbers comparison; all three failure substitutions; the two-by-two table with the empty cell; the Hurwitz comparison; both senses of norm; the sector forms and both inertia rows; the real-part collapse; the plain form's sector sign with both evaluations; the Hermitian form's sector blindness and Born-rule caveat; the interval reading with the group and inverse; the Krein topology $S^{1}\times\mathbb{R}^{6}$ and $\mathbb{R}^{2}\times S^{5}$ and the fundamental symmetry; the mass-shell equation and $m=\sqrt{-N}/c$; and the $i$-multiplication table.
