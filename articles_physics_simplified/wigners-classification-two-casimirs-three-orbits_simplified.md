# __Wigner's Classification: Two Casimirs, Three Orbits (simplified)__

----> <a href="../articles_physics/wigners-classification-two-casimirs-three-orbits.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A relativistic particle is an irreducible unitary representation of the Poincaré group, and Wigner's classification reduces it to two data — an orbit of momentum space, classified by the first Casimir $C_1=-N$ ($N$ the invariant norm of the momentum), and an irreducible unitary representation of the stabiliser of a point on that orbit, whose labels are the second Casimir $C_2$ where it distinguishes anything and the little group where it does not.

## The Load-Bearing Ideas

### 1. Irreducibility forces a single orbit

Momentum space is the dual of the translation space: four real components $p_{\imath}$, with norm $N=-\sum_{\imath}\varepsilon_{\imath}p_{\imath}p_{\imath}$; the Poincaré group acts by $p\mapsto\Lambda p$ ($\Lambda$ the Lorentz part), the translations acting trivially on momentum. So the orbit structure is the orbit structure of the Lorentz group on $\mathbb{R}^{4}$, and the translation part is invisible.

A unitary representation of the Poincaré group is determined by how the translations act: their joint spectrum is a set of characters $p\mapsto e^{ip\cdot x}$, and irreducibility forces that set to be a single orbit. Hence the orbit is the momentum content, the fibre over a point is the little group's representation, and the induced representation assembles the two — Mackey's orbit method, of which Wigner's 1939 paper is the first and most important application.

The Lorentz group preserves $N$ and nothing else continuous: the orbit of a point is the connected component of the level set of $N$, together with the sign of $p_0$ (the energy component) when $N\leq0$. So the orbit is labelled by $(N,\operatorname{sign}p_0)$ — one continuous and one discrete label.

### 2. Three orbits, by the sign of the invariant

Timelike. $N=-m^{2}<0$ with $p_0>0$: the future hyperboloid, a three-dimensional sheet, the momentum space of a massive particle, labelled by the mass:

$$
\mathcal{O}_{m}=\{p:N=-m^{2},\ p_0>0\}\cong\mathbb{H}^{3}.
$$

Null. $N=0$ with $p_0>0$: the future cone minus its vertex, three-dimensional, whose rays are the sky; a point of the orbit is a ray plus a positive scale, so the orbit is a principal $\mathbb{R}_{>0}$-bundle over $S^{2}$:

$$
\mathcal{O}_{0}=\{p:N=0,\ p_0>0\}\cong\mathbb{R}_{>0}\times S^{2}.
$$

Spacelike. $N=\mu^{2}>0$: the one-sheeted hyperboloid, again three-dimensional — with $p_0=\mu\sinh\theta_{\mathrm{rap}}$ and $\lvert\vec p\rvert=\mu\cosh\theta_{\mathrm{rap}}$ — $s$ is the orbit's rapidity — it is $S^{2}\times\mathbb{R}$ — not the momentum space of a physical particle, but a perfectly good orbit, used for tachyons, for spacelike separations in Euclidean field theory, and as a mathematical object:

$$
\mathcal{O}_{\imath}=\{p:N=\mu^{2}\}\cong S^{2}\times\mathbb{R}.
$$

"Three orbits" means "three kinds", and the kinds are the three signs; the degenerate vertex $p=0$ is treated separately below.

### 3. The two Casimirs label different things

$C_1=-N$ takes the same value everywhere on an orbit and different values on different orbits, so it classifies the orbit up to the discrete sign of $p_0$ and up to the vertex. $C_2=-\sum_{\imath}\varepsilon_{\imath}W_{\imath}W_{\imath}$ ($W$ the Pauli–Lubanski vector) is also constant on an orbit, being a Casimir, but it does not distinguish orbits from one another: it is constant on the orbit *and* on the fibre, and its value depends on which little-group representation sits over the orbit. The correct statement is

$$
C_1\ \text{labels the orbit};\qquad C_2\ \text{labels the fibre};\qquad (C_1,C_2)\ \text{labels the representation}.
$$

The common shorthand "the two Casimirs label the orbit" compresses this and is misleading in exactly one case: the null orbit, where $C_2$ vanishes for every representation and cannot label the fibre.

That vanishing is forced by the orbit's geometry, not by a choice of representation: $\tilde W\cdot\tilde P=0$ identically, and on the cone $\tilde P$ is null and orthogonal to itself, so $\tilde W$ is orthogonal to a null vector and is either proportional to it or spacelike; in the physical case $W=hP$, and then $C_2=h^{2}P^{2}=0$.

| orbit | $C_1$ | $C_2$ | representative momentum | little group (dimension) | labels |
|---|---|---|---|---|---|
| timelike | $m^{2}$ | $m^{2}j(j+1)$, $j$ the spin | $(m,\vec 0)$ | $SU(2)$, rotations ($3$) | $(m,j)$ |
| null | $0$ | $0$ for all physical representations | $(\omega,0,0,\omega)$ | $E(2)$, double covered ($3$) | $(0,h)$ |
| spacelike | $-\mu^{2}$ | takes both signs | $(0,0,0,\mu)$ | $SU(1,1)$ ($3$) | none physical |

On the massless orbit the two Casimirs are not independent, and the label distinguishing helicities must come from the little group directly. All three little groups are three-dimensional, as they must be: the orbit is three-dimensional and the group is six-dimensional.

### 4. The stabiliser is the fibre

The little group is $G_p=\{\Lambda:\Lambda p=p\}$: for each orbit a different group, and it is the group that acts on the fibre. Once the orbit and a fibre representation are fixed the induced representation is determined, so two data classify a particle — the orbit and an irreducible unitary representation of $G_p$ — and the second is where spin, helicity and the continuous-spin parameter live; that is why the labels are $(m,j)$ and $(0,h)$, first entry the orbit, second the fibre.

For the timelike orbit the little group is compact, so its irreducible unitary representations are finite-dimensional and labelled by a half-integer $j$ with $2j+1$ states. For the null orbit it is not compact, so its irreducible unitary representations are either one-dimensional (the helicity) or infinite-dimensional (the continuous spin). That structural difference, and not any dynamical input, is why a massless particle has two helicity states rather than $2j+1$.

### 5. The induced representation, and the Wigner rotation as its cocycle

Choose a measurable section $s:\mathcal{O}\to G$ with $s(p)\,p_{0}=p$, and let $\sigma$ be a representation of $G_{p_0}$ on a Hilbert space $V$. The induced module is the space of functions on $G$ taking values in $V$, with the equivariance $\digamma_{\mathrm{rep}}(g\,b)=\sigma(b)^{-1}\digamma_{\mathrm{rep}}(g)$ for $b\in G_{p_0}$, and the inner product integrated over the orbit; the Poincaré group acts by left multiplication, and the result is irreducible when $\sigma$ is.

The orbit carries a Lorentz-invariant measure — induced by the invariant measure on the hyperboloid or the cone — and its existence is why the construction produces a *unitary* representation rather than merely a representation. The module is a space of $V$-valued sections over the orbit, of infinite dimension for every orbit because the orbit is a continuum; the finite-dimensional label $2j+1$ is the fibre's dimension, not the module's. This is worth stating because a reader who has just met the finite-dimensional Lorentz representations will expect a finite-dimensional module: there is none, since the Poincaré group, like the Lorentz group, has no nontrivial finite-dimensional unitary representation.

In the momentum basis a state is $|p,\sigma\rangle$ with $p$ on the orbit and $\sigma$ a fibre label, and

$$
U(\Lambda)|p,\sigma\rangle=\sum_{\sigma'}D_{\sigma\sigma'}\bigl(W(\Lambda,p)\bigr)|\Lambda p,\sigma'\rangle,
$$

with $W(\Lambda,p)=s(\Lambda p)^{-1}\Lambda s(p)$ the *Wigner rotation* — the element of the little group that the transformation produces. That element is exactly the Thomas–Wigner rotation of the boosts, and here it is the cocycle that makes the representation work.

### 6. The physical labels and what is not physical

Massive: $(m,j)$ with $m>0$ and $j\in\{0,\tfrac12,1,\dots\}$, with $2j+1$ states per momentum, the spin projections in the rest frame. Massless: $(0,h)$ with $h\in\{0,\pm\tfrac12,\pm1,\dots\}$, one state per momentum per helicity, both signs present in a parity-invariant theory; the helicity is the eigenvalue of the $M$-part of the little group, and the two null rotations of $E(2)$ act trivially in the physical representations.

Not physical: the spacelike orbits, whose representations describe tachyons or Euclidean continuations; the continuous-spin representations, whose fibre is infinite-dimensional and whose spectrum has a continuum of helicities; and the vertex $p=0$, whose little group is the whole Lorentz group and whose representations are the Lorentz modules themselves.

### 7. The exceptional cases

The vertex. $p=0$ is a fixed point of the whole Lorentz group, so its little group is $G$ itself and its representations are the Lorentz group's — the finite-dimensional ones or the principal and complementary series; physically the vertex is the vacuum, a state of zero momentum and zero energy on which the Lorentz group acts without a momentum to stabilise.

The boundary of the null orbit. The null orbit is not closed in momentum space: its closure contains the vertex, so the massless representations are the boundary of the massive ones in the orbit space — the geometric form of the statement that the massless labels are not the term-by-term limit of the massive ones.

The continuous spin. With $W$ spacelike instead of proportional to $P$, the translations of $E(2)$ act nontrivially and the fibre is infinite-dimensional: the representation is unitary and labelled by a continuous parameter. It is not realised in nature, and the reason is not known from the group theory — nothing in Wigner's classification forbids it.

The two signs of $p_0$. The timelike and null orbits each come in a future and a past sheet related by time reversal; a physical theory uses one sheet and the other describes antiparticles in the crossed channel, so the classification treats the sheets as separate orbits and the choice as an input.

## What the Article Does Not Claim

- The two Casimirs do not label the orbit as the shorthand says: $C_1$ labels the orbit, $C_2$ the fibre, and only the pair labels the representation.
- The massless labels are not the limit of the massive ones, the null orbit not being closed.
- The group theory does not exclude continuous spin; the exclusion is empirical.
- The spacelike and continuous-spin representations are not thereby meaningless, only not realised as particles.

## Five-Sentence Summary

1. A particle is an irreducible unitary representation of the Poincaré group, and irreducibility forces the translation spectrum onto a single Lorentz orbit in momentum space, labelled by $(N,\operatorname{sign}p_0)$.
2. There are three orbit kinds — timelike $\cong\mathbb{H}^{3}$, null $\cong\mathbb{R}_{>0}\times S^{2}$, spacelike $\cong S^{2}\times\mathbb{R}$ — with little groups $SU(2)$, $E(2)$ and $SU(1,1)$ respectively.
3. $C_1=-N$ labels the orbit and $C_2$ labels the fibre, so the pair labels the representation, but on the null orbit $C_2$ vanishes identically because $W=hP$ there.
4. The induced representation over the orbit with a fibre representation of the little group is what assembles the data, with the Wigner rotation as its cocycle, giving the labels $(m,j)$ with $2j+1$ states and $(0,h)$ with one state per helicity.
5. The exceptions are the vertex $p=0$ with the whole Lorentz group as stabiliser, the non-closed boundary of the null orbit, and the unphysical continuous-spin family.

## One-Sentence Version

An orbit of momentum space plus a representation of its little group is what a particle is, with $C_1$ naming the orbit, $C_2$ the fibre where it is non-zero, and the helicity supplied by the little group precisely where $C_2$ vanishes.

## What This Simplification Omits

- The cross-references to the Casimir, little-group, null-cone and series articles, the Mackey-construction detail beyond the section and measure, and the Summary of Notation and Further Reading.

Kept: the momentum-space norm with its components; the trivial action of translations; the character spectrum and the irreducibility argument; the orbit label $(N,\operatorname{sign}p_0)$; all three orbits with their defining conditions, dimensions and isomorphisms including $\mu\sinh s$ and $\mu\cosh s$; the "three kinds" clarification; $C_1=-N$; $C_2$ with $W$ and its orbit-plus-fibre constancy; the three-clause correct statement; the null-orbit vanishing with $\tilde W\cdot\tilde P=0$, the proportionality $W=hP$ and $C_2=h^2P^2=0$; the combined table's $C_1$, $C_2$, representative momenta, little groups and dimensions; the $2j+1$ versus one-state contrast and its compactness explanation; the induced module with section, $\sigma$, $V$, the equivariance and the orbit integral; the invariant measure and unitarity; the infinite-dimensional module and the no-finite-dimensional-unitary-representation statement; the momentum-basis action with $D_{\sigma\sigma'}(W(\Lambda,p))$ and $W=s(\Lambda p)^{-1}\Lambda s(p)$; the Thomas–Wigner identification; $(m,j)$ and $(0,h)$ with their ranges and the $M$-part and null-rotation remarks; the three unphysical items; the vertex, the non-closed closure, the continuous spin and the two sheets; and all four disclaimers.
