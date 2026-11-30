# __The Spin–Charge Hilbert Space and the SU(3) Supermultiplets in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-spin-charge-hilbert-space-and-the-su3-supermultiplets-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The spin–charge Hilbert space is $\mathcal{H}_S\otimes\mathcal{H}_Q\otimes\mathcal{H}_\infty$, and of its three factors the framework owns exactly one — the spin factor $\mathcal{H}_S$ is its own spinor structure, the charge factor $\mathcal{H}_Q$ with its $\mathrm{SU}(3)$ is an addition, and the infinite-dimensional factor $\mathcal{H}_\infty$ is not constructed at all.

The construction: Wigner makes an elementary particle an irreducible $*$-unitary representation of the Poincaré group in an abstract Hilbert space $\mathcal{H}_\infty$; Pauli's doubling for spin replaces it by $\mathcal{H}_S^{2s+1}\otimes\mathcal{H}_\infty$; Heisenberg's proton–neutron doubling, and Kemmer's three-charge generalisation, replace it by $\mathcal{H}_Q\otimes\mathcal{H}_\infty$; the two combine into the boxed space, on which the internal groups $\mathrm{SU}(2),\mathrm{SU}(3),\dots$ act by a central extension, and the supermultiplets of the eightfold way are the orbits.

## The Load-Bearing Ideas

### 1. The abstract Hilbert space

The starting point is von Neumann's abstract Hilbert space: vectors $|\tilde\Xi\rangle$ of a complex Hilbert space on which a representation $U(g)$ of the Lorentz group acts, subject to the von Neumann condition

$$
\int_{\mathrm{SL}(2,\mathbb{C})}\bigl|\langle\tilde\Xi\,|\,U(g)\,|\,\tilde\Xi\rangle\bigr|\,dg<\infty,
$$

with $dg$ a Haar measure — the condition that makes the representation integrable on the group and gives the space a group-averaged inner product. An infinite sequence spans the space in the sense of convergence in average,

$$
\bigl\||\tilde\Xi\rangle-|s_n\rangle\bigr\|=\int_{\mathrm{SL}(2,\mathbb{C})}\bigl||\tilde\Xi\rangle-|s_n\rangle\bigr|^2dg\longrightarrow0\quad(n\to\infty),
$$

with $|s_n\rangle=\sum_{j=1}^nc_j|\tilde\Xi_j\rangle$, and Gram–Schmidt makes the sequence orthonormal. A space satisfying both conditions is the abstract Hilbert space $\mathcal{H}_\infty$ — the arena in which the spin and charge spaces are placed, the whole construction being a statement about how finite-dimensional factors tensor onto it.

### 2. Spin multiplets

Pauli's spin is a doubling of the space of wave functions, realised by the tensor product $\mathcal{H}_S^2\otimes\mathcal{H}_\infty$ with basis vectors $|\vec e_x\rangle,|\vec e_y\rangle$ and general vector $\tilde\Xi_S=\sum_j|x_j\rangle\otimes|\tilde\Xi_j\rangle$ — the tensor product being the adequate description of the space of wave functions with spin.

The spin doublet is

$$
\tau^{\frac12,0}\ (\text{spin }\tfrac12)\qquad\text{and}\qquad\tau^{0,\frac12}\ (\text{spin }-\tfrac12),
$$

the fundamental doublet and the Dirac equation's content; the same construction at the next interlocking place gives $\tau^{1,\frac12}\oplus\tau^{\frac12,1}$, and so on, so there are infinitely many spin doublets, each a pair of states $\pm\frac12$ on the spin-$\frac12$ line and its dual.

The spin triplet, built within $\mathcal{H}_S^3\otimes\mathcal{H}_\infty$, has fundamental members

$$
\tau^{1,0}\ (\text{spin }1),\qquad\tau^{\frac12,\frac12}\ (\text{spin }0),\qquad\tau^{0,1}\ (\text{spin }-1),
$$

the two outer states on the spin-$1$ line and its dual, the middle on the spin-$0$ line. The general multiplet is $\mathcal{H}_S^{2s+1}\otimes\mathcal{H}_\infty$ for $s=0,\tfrac12,1,\tfrac32,\dots$, whose $2s+1$ states are the projections $-s,-s+1,\dots,s$ distributed over the spin lines; the multiplets are fermionic for half-integer $s$ and bosonic for integer $s$, every one has an antiparticle multiplet reached by the dual lines, and every such space is infinite-dimensional because of the $\mathcal{H}_\infty$ factor — a property of the construction, not a defect.

### 3. Charge multiplets, and the charge trichotomy

Heisenberg's proton–neutron doubling is formally the same, with the charge space in place of the spin space:

$$
\mathcal{H}_Q^2\otimes\mathcal{H}_\infty,\qquad \mathcal{H}_Q^3\otimes\mathcal{H}_\infty,
$$

the first with $\mathcal{H}_Q^2$ on the fundamental representation of $\mathrm{SU}(2)$ — the charge doublet — and the second with Kemmer's three charge states $+1,0,-1$ on the triplet (adjoint) representation — the charge triplet; both are ordinary $\mathrm{SU}(2)$ isospin multiplets assembled exactly as the spin ones, and the pattern extends to $\mathcal{H}_Q^N\otimes\mathcal{H}_\infty$ for the higher internal groups, which is the sense in which the Standard Model's particle classification becomes a statement about tensor factors.

The charge takes the three values $\{-1,0,\bar0\}$: $\pm1$ the charged particles, carried by the complex representations; $0$ the neutral particle with a distinct antiparticle, carried by the real representations of the quaternionic division ring; and $\bar0$ the truly neutral particle, carried by the real representations of the real division ring.

### 4. The spin–charge space and its vector

$$
\mathcal{H}_S\otimes\mathcal{H}_Q\otimes\mathcal{H}_\infty,
$$

with a state vector written

$$
|A\rangle=\bigl(\tau^{l\bar l},\ \mathrm{sym}^{(k,r)},\ \mathrm{Cl}_{n,m},\ S_{(n+m)/2},\ C^{a,b,c,d,e,f,g},\ \dots\bigr),
$$

the entries being the Lorentz representation $\tau^{l\bar l}$ fixing the spin $s=|l-\bar l|$, the symmetric representation space $\mathrm{sym}^{(k,r)}$ of degree $(k+1)(r+1)=(2l+1)(2\bar l+1)$, the Clifford algebra $\mathrm{Cl}_{n,m}$ associated with the representation, its spin space $S_{(n+m)/2}$, and the $\mathbb{Z}_2\times\mathbb{Z}_2\times\mathbb{Z}_2$ group of the discrete operations of the CPT article. The main object defining a vector is the representation $\tau^{l\bar l}$; the Clifford algebra, the spin space and the discrete group belong to the spinor structure.

### 5. Superselection, rays, and the central extension

Not every superposition is realisable: Wigner, Wightman and Wick showed in 1952 that superselection is tied to the unmeasurability of the relative phase of a superposition — certain linear combinations are not physical, and the space decomposes into coherent subspaces within which superpositions are allowed. The programme reads spin and charge as two such rules, so coherent subspaces are labelled by spin and charge.

A physical state is a ray — a unit vector up to phase — and a symmetry maps rays to rays preserving transition probabilities; by Wigner's theorem the map is $*$-unitary or antiunitary, and both possibilities are available exactly over $\mathbb{C}$, since the complex field has exactly two absolute-value-preserving automorphisms, the identity and complex conjugation, while over $\mathbb{R}$ only $*$-unitary maps occur. Because only rays are physical, the multiplication law is a ray (projective) representation,

$$
T_{gh}=\omega(g,h)\,T_g\,T_h,\qquad\omega(g,h)\in\mathrm{U}(1),
$$

and when $\omega\neq1$ the ordinary theory of group representations does not apply. The remedy is the central extension: $G$ is enlarged to $E$ whose ordinary representations reproduce all the ray representations of $G$, and a symmetry group is represented by the $*$-unitary or antiunitary maps of $\mathcal{H}_S\otimes\mathcal{H}_Q\otimes\mathcal{H}_\infty$ that lift the ray representation; the internal groups $\mathrm{SU}(2),\mathrm{SU}(3),\dots$ act in this way, and the eightfold way's supermultiplets are the orbit structure.

### 6. The biquaternion reading, factor by factor

The relation is a relation of one of the three factors. The spin factor $\mathcal{H}_S$ is exactly the framework's own spinor structure: the Lorentz representations $\tau^{l\bar l}$, the spin lines and the spin spaces $S_{(n+m)/2}$ are the corpus's objects, and the finite-dimensional spin space of a state is the module of the biquaternion algebra or of its tensor powers, with the mass formula $m^{(s)}=\mu_0(l+\tfrac12)(\bar l+\tfrac12)$ fixing the degree on each spin line.

The charge factor is a different matter: the internal groups act there by central extension, and the algebra's own compact structure reaches $\mathrm{SU}(2)$ and stops, so the $\mathrm{SU}(3)$ of the charge triplet's further generalisation is not an algebra of $\mathbb{B}$ — the spin–charge space is something the framework can state and lay out but not something it contains.

The infinite-dimensional factor $\mathcal{H}_\infty$ is the third point: it is where the mass-shell orbit lives and what makes the spaces infinite-dimensional. The corpus's fields are functions on spacetime, sections of a bundle whose fibre is a finite-dimensional module, and the programme's $\mathcal{H}_\infty$ is a different object whose correspondence with the corpus's description is not constructed — the honest limit of the identification.

### 7. What is established, transcribed, and missing

Established and recomputed: the spin multiplet is $\mathcal{H}_S^{2s+1}\otimes\mathcal{H}_\infty$ and the charge multiplet $\mathcal{H}_Q^m\otimes\mathcal{H}_\infty$; the spin triplet's members are $\tau^{1,0}$, $\tau^{1/2,1/2}$, $\tau^{0,1}$ with spins $+1,0,-1$, and the doublet's is $\tau^{1/2,0}\oplus\tau^{0,1/2}$ with spins $\pm\frac12$ — tensor-product decompositions checkable in the corpus's representation ring; the degree $\dim\mathrm{sym}^{(k,r)}=(k+1)(r+1)$ equals $(2l+1)(2\bar l+1)$ for $\tau^{l\bar l}$ with $k=2l$, $r=2\bar l$, so the vector label's two entries carry the same number; and a symmetry of rays is $*$-unitary or antiunitary, with both possible exactly over $\mathbb{C}$.

Transcribed, not derived: the whole construction of the space, the von Neumann and convergence conditions, and the superselection interpretation; the central-extension treatment of the internal symmetries and the identification of $\mathrm{SU}(2)$ and $\mathrm{SU}(3)$ as the acting groups; and the particle content — which supermultiplets exist and which charge multiplets they reduce to.

Gaps left visible: no derivation of the internal symmetry group, the framework reaching $\mathrm{SU}(2)$ and not $\mathrm{SU}(3)$, so the charge factor with its $\mathrm{SU}(3)$ is an addition; no derivation of the $\mathcal{H}_\infty$ factor and no map between the programme's Hilbert space and the corpus's field-valued-in-a-module description; and no dynamical statement, since the space classifies states and the superselection structure constrains superpositions, but neither is derived from a Lagrangian the framework supplies.

## Five-Sentence Summary

1. The construction tensors a finite spin space, a finite charge space and von Neumann's abstract Hilbert space into $\mathcal{H}_S\otimes\mathcal{H}_Q\otimes\mathcal{H}_\infty$, the last built with the von Neumann and convergence conditions.
2. Spin multiplets are $\mathcal{H}_S^{2s+1}\otimes\mathcal{H}_\infty$ with the doublet $\tau^{1/2,0}\oplus\tau^{0,1/2}$ and the triplet $\tau^{1,0}$, $\tau^{1/2,1/2}$, $\tau^{0,1}$, all infinite-dimensional because of the $\mathcal{H}_\infty$ factor.
3. Charge multiplets are $\mathcal{H}_Q^2$ (fundamental) and $\mathcal{H}_Q^3$ (Kemmer's $+1,0,-1$), the charge taking the values $\{-1,0,\bar0\}$ according to the division ring carrying the representation.
4. Superselection gives coherent subspaces, and Wigner's theorem forces symmetries to be $*$-unitary or antiunitary, so the multiplication law is a ray representation $T_{gh}=\omega(g,h)T_gT_h$ whose remedy is a central extension.
5. Of the three factors the framework owns only $\mathcal{H}_S$; $\mathcal{H}_Q$ with its $\mathrm{SU}(3)$ is added and $\mathcal{H}_\infty$ is not constructed, which is the exact limit of the identification.

## One-Sentence Version

The spin–charge Hilbert space is a transcribed three-factor construction of which the framework supplies only the spin factor, the $\mathrm{SU}(3)$ charge factor being an addition and the infinite-dimensional factor left without a map to the corpus's fields.

## What This Simplification Omits

- The summary, the notation table, further reading and the external-literature note; the open-questions section; and the extended discussion of coherent subspaces and of the incomplete enumeration of superselection rules.

Kept: the claim and the construction paragraph naming Wigner, Pauli, Heisenberg and Kemmer; the von Neumann condition with the Haar measure and the convergence condition; the doubling with $\mathcal{H}_S^2\otimes\mathcal{H}_\infty$ and $\tilde\Xi_S$; the doublet and its infinite chain with $\tau^{1,1/2}\oplus\tau^{1/2,1}$; the triplet display with spins $+1,0,-1$; the general $2s+1$ multiplet, the fermionic/bosonic split, the antiparticle multiplets and the infinite-dimensional property; the charge displays with fundamental and adjoint labels and the $+1,0,-1$ states; the $\mathcal{H}_Q^N$ extension; the $\{-1,0,\bar0\}$ trichotomy with its three division rings; the boxed space and the full vector display with $(k+1)(r+1)=(2l+1)(2\bar l+1)$ and the $\mathbb{Z}_2^3$ group; the 1952 superselection result and the coherent-subspace reading; Wigner's theorem with the field-automorphism argument; the ray-representation display; the central extension; the factor-by-factor reading with the mass formula $m^{(s)}=\mu_0(l+\tfrac12)(\bar l+\tfrac12)$; the $\mathrm{SU}(2)$-not-$\mathrm{SU}(3)$ limit; the $\mathcal{H}_\infty$ bundle remark; and the three-part established/transcribed/gap ledger.
