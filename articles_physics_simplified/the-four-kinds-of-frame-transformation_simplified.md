# __The Four Kinds of Frame Transformation (simplified)__

----> <a href="../articles_physics/the-four-kinds-of-frame-transformation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Frames can be rotated, boosted, sheared, or screwed, and the four words name the four conjugacy classes of the Lorentz group, sorted by one number: the trace $\tau=\operatorname{tr}\mathsf M_2(\tilde U)=2Q_t$ — the four classes being the four ways $Q_t$ can sit relative to the real line and the interval $[-1,1]$.

## The Load-Bearing Ideas

### 1. The classifier is the trace

The trace is invariant under conjugation by any element of $GL_2(\mathbb{C})$, so $\tau$ is a conjugacy invariant — and it is the only continuous invariant of a two-by-two matrix apart from the determinant, which is fixed at one. The eigenvalues are the roots of $\eta^{2}-\tau\eta+1=0$, so $\eta_{\pm}=\tfrac12(\tau\pm\sqrt{\tau^{2}-4})$ and $\tau^{2}-4=(\eta_{+}-\eta_{-})^{2}$: the discriminant decides whether the eigenvalues are equal, real and distinct, or a complex pair, and that trichotomy plus the position of $\tau$ gives the four classes.

| condition on $\tau=2Q_t$ | class |
|---|---|
| $\tau$ real, $\lvert\tau\rvert<2$ | elliptic |
| $\tau$ real, $\lvert\tau\rvert>2$ | hyperbolic |
| $\tau=\pm2$ exactly | parabolic, unless the element is central |
| $\tau$ not real | loxodromic |

The four names are the classical names of the four kinds of Möbius transformation, and the corpus's names for the four kinds of frame transformation.

### 2. Elliptic: conjugate to a rotation

$\tau$ real with $\lvert\tau\rvert<2$ gives $\tau^{2}-4<0$ and eigenvalues $\eta_{\pm}=e^{\pm i\theta_{\mathrm{axr}}/2}$ with $\tau=2\cos\tfrac{\theta_{\mathrm{axr}}}{2}$, $\theta_{\mathrm{axr}}\in(0,2\pi)$. The element is conjugate to a rotation; the whole rotation subgroup is elliptic, and conversely every elliptic element is a rotation in some frame. It fixes the two null directions along its axis and moves every other null direction around the axis, so it has two fixed points on the celestial sphere, and the sphere is rotated about them.

### 3. Hyperbolic: conjugate to a boost

$\tau$ real with $\lvert\tau\rvert>2$ gives $\tau^{2}-4>0$ and real distinct eigenvalues of product one, $\eta_{\pm}=\pm e^{\pm\theta_{\mathrm{rpd}}/2}$ with $\lvert\tau\rvert=2\cosh\tfrac{\theta_{\mathrm{rpd}}}{2}$, $\theta_{\mathrm{rpd}}>0$, the sign $+$ when $\tau>2$ and $-$ when $\tau<-2$. The element is conjugate to a boost, and every boost is hyperbolic. It stretches along the boost direction and squeezes the time axis, leaving the two null directions along the axis fixed; on the celestial sphere it flows from the repelling fixed point to the attracting one — two fixed points again, but the action between them is a flow and not a rotation, and its orbits are the curves of constant aberration.

### 4. Parabolic: the unipotent case

$\tau=\pm2$ exactly makes the discriminant vanish and the eigenvalues coincide at $\pm1$. An element with a double eigenvalue is either a multiple of the identity — and the only such elements in $G$ are $\pm e_t$ — or it is not diagonalisable, in which case it is conjugate to $\pm\begin{pmatrix}1&1\\0&1\end{pmatrix}$, a *unipotent* element: the exponential of a null generator. This is the class the exponential chart reaches only in the limit and the class the chart's cut locus separates. It fixes exactly one null direction and shears transversally to it: in the algebra $e_t+\tilde X$ with $\tilde X$ nilpotent, the exponential series terminating after two terms; it is the case in which the two fixed points have coalesced, which is why the two-dimensional family of frames collapses to a one-dimensional family of shears. It is not a measure-zero accident: each of $\tau=2$ and $\tau=-2$ is a two-dimensional submanifold of the six-dimensional group — thin but not negligible — and the physical interpretation is a light-like boost, a boost whose rapidity has gone to infinity conjugated into a finite shear.

### 5. Loxodromic: the screw

$\tau$ not real gives a complex pair $\mu,\mu^{-1}$ with $\mu$ neither real nor of unit modulus, $\mu=re^{i\theta_{\mathrm{axr}}/2}$ with $r>0$, $r\neq1$, $\theta_{\mathrm{axr}}\notin\{0,2\pi\}$. The element is conjugate to a boost times a rotation about the *same* axis, with both parameters nonzero — the normal element in its non-degenerate case, and the classical name for a screw motion. It fixes the same two null directions as a boost along its axis and spirals about them: the frame is boosted along the axis and rotated about it at the same time, and the two do not interfere because they share the axis.

Why there are exactly four: a conjugacy class of $SL_2(\mathbb{C})$ is determined by its eigenvalues, which are determined by $\tau$ up to the discrete choice of which is which, and the four boxes exhaust the possible positions of a pair $\{\mu,\mu^{-1}\}$ — on the unit circle, on the real axis, at the double point $\pm1$, or elsewhere in the complex plane. So the classification is a partition and not a list of examples.

The count of fixed null directions is the invariant that survives the abstraction: $2$ for elliptic, $2$ for hyperbolic, $1$ for parabolic, $2$ for loxodromic, with the third case the degenerate one. Read the eigenvalues as data about the frame: a phase means rotation, a real scale means boost, a double eigenvalue means the two eigenspaces have collapsed so the frame has lost a direction, a spiral means both at once about one axis.

### 6. The word and the generator, and the warning about the name

In the Cartan word $\tilde U=\tilde U_\Psi\tilde u_{\mathrm r}$: elliptic means $\tilde U_\Psi=e_t$, the boost factor the identity; hyperbolic means $\tilde u_{\mathrm r}=e_t$, the rotation factor the identity; parabolic means neither factor is the identity and the scalar part is $\pm1$; loxodromic means both factors are nontrivial and their axes coincide. In generators: a rotation generator with real coefficients; a boost generator with imaginary coefficients; a *null* combination, $\tilde X$ scalar-free and nilpotent; and a sum of a rotation and a boost generator about the same axis. Only the last needs two generators, and only the third needs a generator outside the six: the six are a basis, but a null combination of them is not one of the six. The fourth kind is not a new phenomenon: $\exp(K+\tfrac12\theta_{\mathrm{axr}}J)$ with $[K,J]=0$ gives a screw, and for non-commuting generators the exponential is hyperbolic, elliptic or parabolic according to its trace, so the loxodromic examples are all normal.

A warning about the word: the class is a conjugacy-class label, not a label of the word. A product of a boost and a rotation about *different* axes can be hyperbolic: $\tilde B_x\tilde R_z$ with rapidity $0.9$ and angle $0.7$ has $\tau=2.072$, real, so it is hyperbolic, and its eigenvalues are real and positive, $1.3072$ and $0.7650$ — it is not a boost in the frame it was written in, and it is one in another frame. "Hyperbolic" means "conjugate to a boost", not "a boost".

### 7. The exceptional cases

The central elements: $\tau=\pm2$ with the element central means $\tilde U=\pm e_t$; these are diagonalisable, being scalar matrices, and are neither parabolic nor any of the other three — the degenerate members of all four classes at once, excluded by hand with the condition "not a multiple of the identity". This is the one place the trace classifier needs a patch, the same patch the exponential chart needs: $\pm e_t$ are the two elements on which every description degenerates.

The negative hyperbolic trace: $\tau<-2$ is hyperbolic with both eigenvalues negative; its square has positive eigenvalues, so on the projective group it is a boost and on the group a boost times $-e_t$ — a reader who classifies the projective transformation sees only $\lvert\tau\rvert$, which is why the sign of the trace is presentational in the projective group and real in the group.

The boundary: $\lvert\tau\rvert\to2$ from below is a rotation whose angle tends to $0$ or $2\pi$; from above is a boost whose rapidity tends to $0$ with the sign of trace fixed by the sheet — so the same boundary is approached from two sides by two different one-parameter families, and the boundary point itself is unipotent and belongs to neither. Infinite rapidity is *not* on this boundary: a boost of rapidity $\theta_{\mathrm{rpd}}$ has $\lvert\tau\rvert=2\cosh(\theta_{\mathrm{rpd}}/2)$, which runs to infinity, so the light-like limit is at infinity and not at $\lvert\tau\rvert=2$.

### 8. A frame freezes the description, not the data

In a frozen frame two of the eight parameters belong to the frame, giving the **two-and-two** count; **releasing the frame restores them with no equation re-solved**. A **central field takes no constraint from a frame** at all, since a central element commutes with every generator.

## What the Article Does Not Claim

- The class name is not the word's name: hyperbolic means conjugate to a boost, not a boost in the frame written.
- The parabolic class is not negligible, and it is not reached by the exponential chart except in the limit.
- Infinite rapidity is not a boundary at $\lvert\tau\rvert=2$; that limit is at infinity.
- The central elements are in none of the four classes, so the classifier needs the exclusion "not a multiple of the identity".

## Five-Sentence Summary

1. The trace $\tau=2Q_t$ is the only continuous conjugacy invariant besides the fixed determinant, and its position relative to the real line and the interval $[-1,1]$ sorts the group into four classes.
2. Elliptic elements ($\lvert\tau\rvert<2$) are rotations, hyperbolic ($\lvert\tau\rvert>2$) are boosts, parabolic ($\tau=\pm2$) are unipotent shears along one null direction, and loxodromic ($\tau$ not real) are screws.
3. Fixing two null directions distinguishes elliptic, hyperbolic and loxodromic from parabolic, which fixes only one, and that count is the classification's geometric content.
4. In the Cartan word and in generators the four cases correspond to one factor trivial, the other factor trivial, a null generator outside the six, and two commuting generators.
5. The exceptions are the central elements $\pm e_t$, the negative hyperbolic trace, and the boundary at $\lvert\tau\rvert=2$, which is approached from two sides and is not where infinite rapidity lives.

## One-Sentence Version

One complex number, the trace, sorts every frame transformation into rotation, boost, shear or screw — and the sort is a statement about conjugacy, not about the word the element happens to be written in.

## What This Simplification Omits

- The derivation of the discriminant trichotomy, the discussion of why the fourth kind needs the product in more detail, the reference list, and the Summary of Notation and Further Reading.

Kept: the trace definition and its invariance; the eigenvalue equation with both roots and the discriminant identity; the four-row classifier table; all four classes with their $\tau$ conditions, eigenvalue forms, parameter ranges, signs, fixed-point counts and frame actions; the unipotent matrix, the null generator, the terminating series and the coalescence reading; the two-dimensional submanifold statement and the light-like-boost reading; the exhaustion argument; the four counts; the phase/scale/double/spiral readings; the word table and the generator table contents; the commutator example with $\exp(K+\tfrac12\theta_{\mathrm{axr}}J)$; the $\tilde B_x\tilde R_z$ warning with $\tau=2.072$, $1.3072$ and $0.7650$; the central-element patch; the $\tau<-2$ projective reading; the two-sided boundary approach; and the infinite-rapidity correction with $2\cosh(\theta_{\mathrm{rpd}}/2)$.
