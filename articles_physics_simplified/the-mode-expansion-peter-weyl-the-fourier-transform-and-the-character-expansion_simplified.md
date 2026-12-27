# __The Mode Expansion: Peter–Weyl, the Fourier Transform and the Character Expansion (simplified)__

----> <a href="../articles_physics/the-mode-expansion-peter-weyl-the-fourier-transform-and-the-character-expansion.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Fourier transform and the character expansion are one operation — expansion in the characters of the group the field is a function on, whose general form is the Peter–Weyl theorem — with the Fourier transform the case where every irreducible representation is one-dimensional and the character expansion the case where the function depends on the group element only through its conjugacy class; neither is a special case of the other, and both are special cases of the theorem.

## The Load-Bearing Ideas

### 1. Two groups act on every field, and a mode is labelled by one character of each

The argument of the field $F_{\mathrm{fn}}:\mathbb{R}^{4}\to\mathbb{B}$ is a spacetime point, on which translations act, $F_{\mathrm{fn}}(x)\mapsto F_{\mathrm{fn}}(x+a)$; the value lies in a carrier, on which the carrier's group $G$ acts, $F_{\mathrm{fn}}(x)\mapsto g\cdot F_{\mathrm{fn}}(x)$; the two actions commute, and a mode is a function of both variables. The reason the product matters is one theorem about duals: for compact $K_{1},K_{2}$, $\operatorname{Irr}(K_{1}\times K_{2})=\operatorname{Irr}(K_{1})\times\operatorname{Irr}(K_{2})$, $d_{\pi_{1}\boxtimes\pi_{2}}=d_{\pi_{1}}d_{\pi_{2}}$, $\chi_{\pi_{1}\boxtimes\pi_{2}}=\chi_{\pi_{1}}\chi_{\pi_{2}}$, so an irreducible of the product is a pair and its character is a product — which is why a mode of the electroweak carrier is labelled by $(j,n)$ and not by a single number. The translation group is abelian in every band, whatever the gauge group is, so a momentum label always survives; the carrier's group varies — trivial at the free layer, $\mathrm{U}(1)$ at electromagnetism, $\mathrm{SU}(2)\times\mathrm{U}(1)$ at the electroweak force, $\mathrm{SU}(3)$ at the strong force, $\mathrm{SU}(4)$ at the primordial — and with it varies the second label: none, an integer, a pair, or a triple. A $\mathrm{U}(1)$ factor behaves exactly as the translation group does: its dual is $\mathbb{Z}$, its characters are $\chi_{n}(\theta)=e^{2\pi in\theta}$, and its labels add under multiplication.

### 2. The theorem, and the three features that govern everything after

Peter–Weyl, for $K$ compact Hausdorff with $\operatorname{Irr}(K)$ the irreducible continuous unitary representations, each of finite dimension $d_{\pi}$: the matrix coefficients $k\mapsto\langle\pi(k)u,v\rangle$ span a dense subspace of $C(K)$ and of $L^{p}(K)$ for $1\le p<\infty$; the orthogonality relation

$$
\int_{K}\pi_{ij}(k)\overline{\sigma_{lm}(k)}\,dk=\frac{1}{d_{\pi}}\,\delta_{\pi\sigma}\delta_{il}\delta_{jm}
$$

makes $\sqrt{d_{\pi}}\,\pi_{ij}$ an orthonormal basis of $L^{2}(K)$ with $L^{2}(K)\cong\bigoplus_{\pi}(\mathcal{H}_{\pi}\otimes\mathcal{H}_{\pi}^{*})$, each irreducible occurring with multiplicity $d_{\pi}$; every continuous unitary representation is a direct sum of finite-dimensional irreducibles; and the characters $\chi_{\pi}(k)=\operatorname{tr}\pi(k)$ form an orthonormal basis of the class functions $L^{2}(K)^{K}$. The transform is the coefficient map $(\mathcal Ff)(\pi)=\int_{K}f(k)\pi(k)\,dk\in\operatorname{End}(\mathcal{H}_{\pi})$, a unitary equivalence of $L^{2}(K)$ with the direct sum of matrix algebras — Plancherel in the compact case — with the algebra property $\widehat{f*g}(\pi)=(\mathcal Ff)(\pi)(\mathcal Fg)(\pi)$, proved by the substitution $x=yz$ and Haar invariance. Three features govern everything below: the output is an operator, not a number; the index is a set, not a group; and the diagonalisation is of the convolution algebra, not of a differential operator — the differential operator enters only after the translation factor is separated.

### 3. The abelian degeneration is the Fourier transform, and the biquaternion kernel is its $\mathbb{R}^{4}$ case

If $K$ is abelian, every irreducible is one-dimensional, $d_{\pi}=1$, $(\mathcal Ff)(\pi)$ is a scalar, and $\operatorname{Irr}(K)=K^{\vee}$ acquires a group structure: the product of two characters is a character and the label adds. The transform is then $f_{\mathrm{trf}}(\chi)=\int_{K}f\overline{\chi}\,dk$, and Peter–Weyl reads: the characters are an orthonormal basis of $L^{2}(K)$ — which is all of Fourier analysis, the four standard cases (torus, circle, finite abelian group, $\mathbb{R}^{n}$) being one theorem. The biquaternion transform is the case $K=\mathbb{R}^{4}$, with the kernel built from an element whose square is the unit and a complex scalar beside it,

$$
W(t,\omega)=\exp(-2\pi i\,\tilde Z\,\omega t),\qquad \tilde Z^{2}=e_{t},
$$

which is the character pairing of the additive group with the wave-number element, the direction supplied by a root of one — and the root is not decoration: the halving map sends it to the idempotent pair $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_{t}+\tilde Z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_{t}-\tilde Z)$, so the kernel factors as

$$
W(t,\omega)=e^{-2\pi i\omega t}\,\tilde\Pi_{\mathrm{id},++}+e^{+2\pi i\omega t}\,\tilde\Pi_{\mathrm{id},--},
$$

and the transform of an algebra-valued function is a pair of ordinary complex transforms on the two ideals — the abelian case of Peter–Weyl read in the root's own coordinates: one character per one-dimensional summand, two summands, two scalars. Differentiation becomes multiplication by a biquaternion, $\mathcal F[\partial_{t}F_{\mathrm{fn}}](\omega)=2\pi i\tilde Z\omega\,\mathcal F[F_{\mathrm{fn}}](\omega)$ and $\tilde\nabla_{\Phi}\mapsto2\pi i\tilde\Upsilon_{\Phi}$ with $\tilde\Upsilon_{\Phi}=i\nu'_{t}e_{t}+\vec\nu_{\Phi}$; the symbol of the d'Alembertian is a scalar whose zero set distinguishes the operators — $-(2\pi)^{2}(\omega_{0}^{2}+\omega_{1}^{2}+\omega_{2}^{2}+\omega_{3}^{2})$ vanishes only at the origin, so the elliptic operator has no propagating mode, while $-4\pi^{2}(\omega_{0}^{2}-\omega_{1}^{2}-\omega_{2}^{2}-\omega_{3}^{2})$ vanishes on the N-null cone and the transform of a solution is supported there — and for a carrier of mass wave number $\nu_{m}$ the polynomial is $-\nu'^{2}_{t}+\nu_{\Phi}^{2}=-\nu_{m}^{2}$, the level set of the central quaternion norm $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}$. The algebra enters only in the multiplication: the transform is that of the additive group, which is $\mathbb{R}^{4}$ for the quaternions and $\mathbb{R}^{8}$ for the biquaternions, so one transform serves the real, complex, split-complex, dual-number, quaternion and biquaternion rows alike.

### 4. The class-function degeneration is the character expansion

The general transform is operator-valued, so "a mode has a scalar amplitude" is false in general; it becomes true under one hypothesis, and that hypothesis is what a gauge theory supplies: for a class function $f(xkx^{-1})=f(k)$,

$$
(\mathcal Ff)(\pi)=\lambda_{\pi}(f)\,I,\qquad \lambda_{\pi}(f)=\frac{1}{d_{\pi}}\int_{K}f(k)\overline{\chi_{\pi}(k)}\,dk,
$$

the proof being two lines — conjugating the integral by $\pi(x)$ leaves it unchanged since $f$ and $dk$ are both invariant, so the operator commutes with every $\pi(x)$ and Schur's lemma makes it a scalar, whose trace computes the displayed integral. Read side by side, the class-function coefficient is the Fourier coefficient with $d_{\pi}$ left in: set $d_{\pi}=1$ and it is exactly $\int f\overline{\chi_{\pi}}\,dk$ — so the two are the two ways the operator can collapse to a number, one because the representation is one-dimensional, the other because the function cannot see the non-commutativity. A class function arrives as a gauge-invariant functional of a connection on a lattice, which depends on the link variable only through its conjugacy class because the local transformation conjugates at each end; the simplest such functional is the trace, the character, and the Wilson action $S_{W}=\beta\sum(1-\tfrac{2}{N}\operatorname{Re}\operatorname{Sc}\tilde U_{\imath\jmath})$ is built from it, with $\operatorname{Sc}\tilde U$ equal to $d_{\pi}^{-1}$ times the defining-representation character at the plaquette, since the corpus's trace is twice the real scalar part and the unit-quaternion group's defining representation has dimension two — so the strong-coupling expansion of the lattice path integral is the character expansion, with coefficients $\lambda_{\pi}$ indexed by highest weights. The single structural difference from the abelian case is that the product of two characters is not a character: $\chi_{\pi}\chi_{\sigma}=\sum_{\tau}m_{\tau,\pi\sigma}\chi_{\tau}$ with $m_{\tau,\pi\sigma}=\int\chi_{\pi}\chi_{\sigma}\overline{\chi_{\tau}}\,dk$ and finitely many nonzero coefficients — abelianly $m_{\tau,\pi\sigma}=\delta_{\tau,\pi\sigma}$ and the labels add, which is momentum conservation; non-abelianly they fuse, and the coefficients are the structure constants of the representation ring, which is why the strong-coupling expansion is a tiling expansion and why the identity separating the groups is an integral over two fundamentals that vanishes for $N\ge3$ and not for $N=2$.

### 5. The obstruction is that the abelian index does not exist

A character into the circle is a homomorphism and so is constant on the commutator subgroup; for a perfect group that subgroup is everything, so $\operatorname{Hom}(\mathrm{SU}(N),S^{1})=\{1\}$ for every $N\ge2$ and the class-function part of the dual is a single point — there is no family $\exp(ik\cdot g)$ to expand in. The obstruction is not that the transform is hard; it is that the object the abelian transform is indexed by does not exist. The characters of the group are not the characters of its representations: the homomorphisms $G\to S^{1}$ number one, while the functions $\chi_{\pi}=\operatorname{tr}\pi$ exist one per irreducible and are what Peter–Weyl makes an orthonormal basis of the class functions — the corpus's $\mathrm{SU}(N)$ bands use the second. What survives is the other factor: translations are abelian whatever the carrier's group is, so a mode of an $\mathrm{SU}(4)$ field still carries a wave number; what it does not carry is a group-valued plane wave.

### 6. The labels, and how they restrict

| carrier's group | dual | mode label | expansion |
|---|---|---|---|
| $\mathrm{SU}(1)=\{e\}$ | one point | none | translation only |
| $\mathrm{U}(1)$ | $\mathbb{Z}$ | $n$ | Fourier, labels add |
| $\mathrm{SU}(2)$ | $s\in\tfrac12\mathbb{Z}_{\ge0}$ | $2s+1$ weights, Wigner $D^{s}_{mn}$ | character, $d_{s}=2s+1$ |
| $\mathrm{SU}(2)\times\mathrm{U}(1)$ | $(s,n)$ | $(m_{s},n)$ | product of the two |
| $\mathrm{SU}(3)$ | $(p,q)\in\mathbb{Z}_{\ge0}^{2}$ | weights of $(p,q)$ | character, $d=\tfrac{(p+1)(q+1)(p+q+2)}{2}$ |
| $\mathrm{SU}(4)$ | $(p,q,r)\in\mathbb{Z}_{\ge0}^{3}$ | weights of $(p,q,r)$ | character, $d=\tfrac{(p+1)(q+1)(r+1)(p+q+2)(q+r+2)(p+q+r+3)}{12}$ |
| $\mathbb{R}^{4}$ (translations) | $\mathbb{R}^{4}$ | $\nu'_{t},\vec\nu_{\Phi}$ | biquaternion kernel |
| full Standard Model product | the product of the three | $(p,q;\,s;\,n)$ | product of the three |

The dimensions are the Weyl formula, checkable on the smallest cases: $(1,0)$ of $\mathrm{SU}(3)$ is the fundamental of dimension $3$ and $(1,1)$ the adjoint of dimension $8$; $(1,0,0)$ of $\mathrm{SU}(4)$ the fundamental of dimension $4$, $(0,1,0)$ the antisymmetric square of dimension $6$, $(1,0,1)$ the adjoint of dimension $15$. Labels restrict by branching: the groups are nested, $\mathrm{SU}(1)\subset\mathrm{SU}(2)\subset\mathrm{SU}(3)\subset\mathrm{SU}(4)$ with $\mathrm{SU}(3)=\mathrm{Stab}_{\mathrm{SU}(4)}(e_{t})$, so an irreducible of the larger restricts to a sum of irreducibles of the smaller and a mode's label with it — a $(p,q,r)$ becoming a set of $(p',q')$ each carrying the leftover abelian label, which is not free: the corpus's breaking is $\mathrm{SU}(4)\to\mathrm{SU}(3)_{c}\times\mathrm{U}(1)_{B-L}$, the kernel of $\operatorname{ad}(iD)$ is $\mathfrak{u}(3)=\mathfrak{su}(3)_{c}\oplus\mathfrak{u}(1)_{B-L}$, and the rank moves $3\to2+1$, so the third integer of the $(p,q,r)$ becomes the $B-L$ charge — a mode's labels are its weights, and the branching of the label set is the branching of the representation.

## What the Article Does Not Claim

- It does not derive a mass, a coupling, or the representation a physical field sits in: the expansion is defined for every representation of every group in the series, and which representation is occupied is an input it cannot supply.
- It does not quantise: the modes are a classical basis, and promoting it to a Fock space is a separate postulate.
- It does not prove Peter–Weyl, the orthogonality relations, Plancherel or the classification; those are imported.
- It does not claim a scalar transform of a simple group exists, and does not conflate the group's characters with its representations' characters.
- It does not claim the Fourier transform is a special case of the character expansion or the reverse: both are cases of the theorem, distinguished by which way the operator collapses.

## Five-Sentence Summary

1. Every field carries two group actions, translations on the argument and the carrier's group on the value, and a mode is labelled by one character of each because the dual of a product is the product of the duals.
2. Peter–Weyl expands a function on a compact group in matrix coefficients, with the transform operator-valued, the index a set rather than a group, and the diagonalisation of the convolution algebra.
3. When every irreducible is one-dimensional the operator becomes a scalar and the labels add — that is the Fourier transform, whose $\mathbb{R}^{4}$ case is the factorised biquaternion kernel on the two ideals.
4. When the function is a class function the operator becomes a scalar multiple of the identity and the coefficients are character integrals — that is the character expansion, where labels fuse by multiplicities instead of adding.
5. For a simple group the abelian index does not exist at all, so the momentum label survives and the group label becomes a weight, restricting by branching along the nested groups.

## One-Sentence Version

The Fourier transform and the character expansion are the two ways Peter–Weyl's operator-valued transform collapses to a scalar — one-dimensional representations or class functions — and for a simple carrier group only the momentum factor survives as a label of the abelian kind.

## What This Simplification Omits

- The introduction's framing of the two languages being filed in separate slots, the section on what the expansion gives a band (the diagonal symbol, the dispersion relation), the limits section, the open questions, the summary of notation, the summary, and the further reading.

Kept: the two groups and the product-of-duals theorem with the label examples and the $\mathrm{U}(1)$ characters; Peter–Weyl's four clauses, the transform, Plancherel and convolution, and the three governing features; the abelian degeneration with the four standard cases, the kernel $W$, the root and idempotent factorisation, the multiplier $2\pi i\tilde\Upsilon_{\Phi}$, both d'Alembertian symbols, the mass-shell polynomial and the $\mathbb{R}^{4}$-versus-$\mathbb{R}^{8}$ remark; the class-function proposition with its two-line proof, the side-by-side reading, the Wilson action and the multiplicity replacement; the $\operatorname{Hom}(\mathrm{SU}(N),S^{1})$ obstruction with the two senses of character; and the full label table with the small-case dimensions and the $3\to2+1$ branching.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the mode expansion, and the projection read is the mode number.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
