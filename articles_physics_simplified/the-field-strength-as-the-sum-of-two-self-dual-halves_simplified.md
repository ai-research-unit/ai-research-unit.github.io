# __The Field Strength as the Sum of Two Self-Dual Halves: $(1,0)\oplus(0,1)$ (simplified)__

----> <a href="../articles_physics/the-field-strength-as-the-sum-of-two-self-dual-halves.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A field strength is a two-form — six real components, the same six the Lorentz algebra has in its adjoint — and the Hodge dual, squaring to $-1$, is a complex structure whose $\pm i$ eigenspaces split it into two self-dual halves of three complex components each, the two three-dimensional complex representations $(1,0)$ and $(0,1)$, which are the two helicities.

## The Load-Bearing Ideas

### 1. Six components that are the Lie algebra

The two-form is

$$
F=\tfrac12\sum_{\imath,\jmath}F_{\imath\jmath}\,dR_{\imath}\wedge dR_{\jmath},\qquad F_{\imath\jmath}=\frac{\partial A_{\jmath}}{\partial R_{\imath}}-\frac{\partial A_{\imath}}{\partial R_{\jmath}},
$$

with the six independent components organised into electric and magnetic three-vectors, $F_{0k}=E_{\imath}$ and $F_{k\chi}=-\epsilon_{k\chi\kappa}cB_\kappa$ — so the split into $\vec E$ and $\vec B$ is a choice of observer's frame. The bivector space is the vector part of $\mathbb{B}$: the six-dimensional real space spanned by the products $\vec e_{\imath}\vec e_\chi$, equivalently the scalar-free part, equivalently the Lorentz Lie algebra itself; the corpus's field-strength biquaternion

$$
\tilde F=i\vec E-c\vec B
$$

is an element of that space, with the components of $F$. Since the bivector space *is* $\mathfrak{so}(1,3)$, the field strength is a Lie-algebra-valued field and the identification is not an analogy — one fact that decides the transformation law below.

The six are not a four-vector and not a pair of three-vectors glued together by hand: a four-vector has four components, a pair of three-vectors six arbitrary ones, and the six of a two-form are the *antisymmetric* six, transforming into one another under boosts so that electric and magnetic components mix. That mixing is the physical content of "a moving charge's electric field has a magnetic field".

### 2. The dual is a complex structure

In four dimensions the Hodge dual of a two-form is a two-form,

$$
\star F_{\imath\jmath}=\tfrac12\sum_{\rho\sigma}\varepsilon_\rho\varepsilon_\sigma\,\epsilon_{\imath\jmath\rho\sigma}F_{\rho\sigma},\qquad \star:(\vec E,\vec B)\longmapsto\bigl(c\vec B,\,-\vec E/c\bigr),
$$

a quarter turn in each of the three planes spanned by $(E_{\imath},cB_{\imath})$, and

$$
\star^{2}=-1 .
$$

So the dual is a complex structure on the six-dimensional bivector space with eigenvalues $\pm i$; the minus sign is the Lorentzian sign pattern's, since in four Euclidean dimensions the dual's square would be $+1$ and the split $\pm1$ rather than $\pm i$. In the algebra the dual is multiplication by a scalar imaginary,

$$
\star\tilde F=-i\,\tilde F,
$$

the identity the corpus's split article proves — so the two halves are the eigenspaces of *left multiplication* by $i$ on the complexified vector part, and the split is an algebraic operation on the element, not a tensor operation on the components. The two descriptions agree because the bivector basis is real and the dual's action on it is multiplication by $i$ up to the orientation convention.

### 3. The split, the naming, and the reality condition

$$
\mathcal{F}_{+}=\tfrac12\bigl(F+i\star F\bigr),\qquad \mathcal{F}_{-}=\tfrac12\bigl(F-i\star F\bigr),\qquad \star\mathcal{F}_{\pm}=\mp i\,\mathcal{F}_{\pm},\qquad F=\mathcal{F}_{+}+\mathcal{F}_{-},
$$

the two being the self-dual and anti-self-dual halves. The naming is fixed by the sign convention of that display: the $\star$-eigenvalue $-i$ half is the self-dual one, and it is the half the Riemann–Silberstein combination $\vec N=\vec E+ic\vec B$ represents, $F+i\star F\leftrightarrow2\vec N$. The opposite naming is used in some of the literature, and reversing the orientation density exchanges the names and changes nothing else — so a reader must check the convention before comparing two sources, and this article uses the corpus's.

Each half is a three-dimensional *complex* space carrying one of the two three-dimensional complex representations of the Lorentz algebra — the two $\mathfrak{sl}_2$ summands of the complexification, written $(1,0)$ and $(0,1)$ in the labelling by a pair of half-integers:

$$
\mathcal{F}_{+}\in(1,0),\qquad \mathcal{F}_{-}\in(0,1).
$$

So the split of the field strength is the split *The Two Commuting Complex Triples* performs on the algebra.

For a *real* field the halves are complex conjugates, $\overline{\mathcal{F}_{+}}=\mathcal{F}_{-}$, so the anti-self-dual half carries no data beyond the self-dual one and $\vec N$ alone contains the six real components of $(\vec E,\vec B)$. On the complexified field space the two halves are independent, and only there do the pair of triples act independently. That is the precise content of the title: the sum is a sum of conjugate halves for a real field and a sum of independent halves for a complexified one.

### 4. The Riemann–Silberstein vector collapses Maxwell's equations

With

$$
\vec N=\vec E+ic\vec B,\qquad \tilde F=i\vec N,
$$

a complex vector whose real part is the electric field and whose imaginary part is the magnetic induction in units of $c$ — six real components packed into three complex ones — the sourceless Maxwell equations

$$
\vec\nabla_\Phi\cdot\vec E=0,\quad \vec\nabla_\Phi\cdot\vec B=0,\quad \vec\nabla_\Phi\times\vec E=-\partial_t\vec B,\quad \vec\nabla_\Phi\times\vec B=\frac{1}{c^{2}}\partial_t\vec E
$$

collapse pairwise into two complex equations:

$$
\vec\nabla_\Phi\cdot\vec N=0,\qquad \vec\nabla_\Phi\times\vec N=\frac{i}{c}\,\partial_t\vec N .
$$

The first combines Gauss's law with the absence of magnetic charge, the second Faraday's law with Ampère's law. The collapse is checked on a plane wave: with $2\pi\vec\nu_\Phi=\omega\vec u_z/c$, a right-handed triad $\vec B=\vec u_k\times\vec E/c$ and $\vec N=\vec E+ic\vec B$, the divergence vanishes identically and the curl equation holds for one circular polarisation with the eigenvalue $2\pi\vec\nu_\Phi\times\vec N=-i\omega\vec N/c$, reproducing $\vec\nabla_\Phi\times\vec N=\tfrac ic\partial_t\vec N$ under $\partial_t\to-i\omega$ and $\vec\nabla_\Phi\to2\pi i\vec\nu_\Phi$. For the opposite circular polarisation the same convention gives $\vec N=0$: that mode is purely anti-self-dual in this naming, and the vanishing of $\vec N$ is the statement that its self-dual half is zero.

So the two circular polarisations are the two eigenfields — one annihilated by the self-dual projector, the other by the anti-self-dual one — and the two nonzero halves are the two helicities $\pm1$. That is why the split is called a helicity decomposition, and why the field's two degrees of freedom are the two halves and not the six components.

### 5. The transformation law is the adjoint, not the congruence

Because the field strength is Lie-algebra-valued, the Lorentz group acts on it by the adjoint,

$$
\tilde F\longmapsto\mathrm{Ad}_{\tilde U}(\tilde F)=\tilde U\tilde F\tilde U^{-1},
$$

and not by the congruence $\tilde U\tilde F\tilde U^{*}$ that acts on momenta and on four-vectors. The congruence is an isometry of the norm and not an automorphism of the algebra, so it does not preserve the bivector space as a Lie algebra: applied to a field strength it gives the right answer for rotations — where the two actions coincide — and the wrong answer for boosts. So a computation using the congruence on $\tilde F$ passes every rotation test and fails on every boost, which is the worst failure mode and why the warning is stated twice in the corpus.

The adjoint preserves the split, because it preserves the complex structure, $\mathrm{Ad}_{\tilde U}(\star\tilde F)=\star\,\mathrm{Ad}_{\tilde U}(\tilde F)$ — both being built from the same invariant tensors — and on each half it acts through the corresponding $\mathfrak{sl}_2$ summand: the $(1,0)$ action on $\mathcal{F}_{+}$ and the $(0,1)$ action on $\mathcal{F}_{-}$. Over $\mathbb{C}$ the two actions are independent, and that is the sense in which the field strength is a sum of two independent halves; over $\mathbb{R}$ they are tied by the reality condition, which is why a real field's two halves are not separately observable — the split is a change of basis in the field space and not a decomposition into two physical fields.

### 6. The potential, the phase shift, and one complex equation

The field strength is not fundamental: it is the exterior derivative of a potential one-form $A$, $F=dA$, and under the Lorentz group a one-form transforms as a vector, so its carrier is $(\tfrac12,\tfrac12)$ — the same carrier as the momentum and the coordinate — while the two-form has the carrier $(1,0)\oplus(0,1)$.

The potential is not unique: for any function $\chi$, $A\mapsto A+d\chi$ gives the same $F$, because $d(A+d\chi)=dA+d^{2}\chi=dA$ and $d^{2}=0$ is the statement that mixed partial derivatives commute. So the shift is a symmetry of the theory and not of the potential, and the physical content is the equivalence class. A one-form assigns to each direction of a curve a rate, $A(\dot x)$ — what a connection does — and the field strength is its curvature, $F_{\imath\jmath}=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}$; in the abelian case the field tensor is invariant, and the absence of a commutator $[A_{\imath},A_{\jmath}]$ is why the carrier is the bivector and not a tensor product of two vector carriers.

The shift moves the potential *within its own carrier*, so $(\tfrac12,\tfrac12)$ is not invariant under the shift as a space of fields — infinitely many potentials describe one field, and the shift is the redundancy — while $(1,0)\oplus(0,1)$ is untouched, because $d$ of the exact part is zero. So the field strength's carrier carries a representation and nothing more, and the potential's carries one only after the exact one-forms are quotiented out; that quotient is why the potential's longitudinal and scalar parts are not physical, and it is the representation-theoretic form of the statement that the photon has two helicities and not four.

With $F=dA$, $dF=0$ is automatic (the Bianchi identity, equivalent to the two homogeneous Maxwell equations), and the vacuum field equation is $d\star F=0$ (equivalent to the two inhomogeneous equations with zero sources): two equations for one object, of the same differential order and the same form. Letting $\mathcal{F}=F+i\star F$, one has $d\mathcal{F}=dF+i\,d\star F$, so

$$
d\mathcal{F}=0\iff dF=0\ \text{and}\ d\star F=0 :
$$

the real part is the Bianchi identity and the imaginary part the field equation — the title in one line. It is not a trick: $d\mathcal{F}=0$ is four complex equations on three complex components, not independent because $d^{2}=0$ gives one relation among them, so the system imposes exactly three complex conditions on three complex unknowns — $6$ real conditions on $6$ real components, the same count as the four real Maxwell equations of a free field. With sources the field equation becomes $d\star F=\star j$ and the complex equation acquires an inhomogeneous right-hand side, $d\mathcal{F}=\star j$ with $j$ the current one-form, while the Bianchi identity remains automatic — one complex inhomogeneous equation and one identity.

## What the Article Does Not Claim

- The six components are not a four-vector and not an arbitrary pair of three-vectors; they are the antisymmetric six.
- The split is not a decomposition into two physical fields for a real field: over $\mathbb{R}$ the halves are conjugate and only their combination is observable.
- The naming of self-dual versus anti-self-dual is convention, exchanged by reversing the orientation density.
- The congruence is not the field strength's transformation law; it passes rotation tests and fails on boosts.
- The complex equation is not a trick: the equation counts match.

## Five-Sentence Summary

1. A field strength is a two-form with six real components and is an element of the Lorentz Lie algebra, with electric and magnetic three-vectors as its frame-dependent split.
2. The Hodge dual squares to $-1$, so it is a complex structure whose $\pm i$ eigenspaces split the complexified field into self-dual and anti-self-dual halves of three complex components each, the representations $(1,0)$ and $(0,1)$.
3. The self-dual half is the Riemann–Silberstein vector $\vec N=\vec E+ic\vec B$, in which the four vacuum Maxwell equations collapse into two complex ones, the two circular polarisations being the two helicities $\pm1$.
4. The Lorentz group acts by the adjoint and not the congruence, preserving each half, while the reality condition ties the halves together over $\mathbb{R}$.
5. The field is the curvature $F=dA$ of a potential whose carrier $(\tfrac12,\tfrac12)$ is quotiented by the exact forms, and the pair of Maxwell equations is the single complex equation $d\mathcal{F}=0$ with $\mathcal{F}=F+i\star F$.

## One-Sentence Version

Because the Hodge dual is a complex structure on the six-dimensional bivector space, the field strength is one complex three-component field whose real and imaginary parts carry the Bianchi identity and the field equation, and whose two halves are the two helicities.

## What This Simplification Omits

- The cross-references to the field-strength biquaternion, self-dual split, duality-rotation exercise and Maxwell-formulation articles, the detailed derivation of the dual on the algebra's vector part, and the Summary of Notation and Further Reading.

Kept: the two-form with its component formula; the electric and magnetic identifications with $F_{0k}$ and $F_{k\chi}$; the bivector space as the vector part, the scalar-free part and $\mathfrak{so}(1,3)$; $\tilde F=i\vec E-c\vec B$; the not-a-four-vector argument with the boost mixing; the dual's definition and action on $(\vec E,\vec B)$ with the quarter-turn reading; $\star^{2}=-1$ with the Euclidean contrast; $\star\tilde F=-i\tilde F$ and the left-multiplication statement; the two eigenfields with both eigenvalues and the sum; the naming convention with $F+i\star F\leftrightarrow2\vec N$ and the orientation warning; $(1,0)$ and $(0,1)$ with the $\mathfrak{sl}_2$ summands; the reality condition, the conjugate halves and the complexified independence; $\vec N$ with $\tilde F=i\vec N$; all four Maxwell equations and both collapsed complex equations with their pairings; the plane-wave verification with $2\pi\vec\nu_\Phi$, the right-handed triad, the eigenvalue and the substitution rules; the vanishing $\vec N$ on the opposite polarisation; the helicities $\pm1$; the adjoint action with $\tilde U\tilde F\tilde U^{-1}$; the congruence's failure on boosts and the rotation coincidence; the split's preservation with the commuting identity and the two restricted actions; the independence over $\mathbb{C}$ and the tie over $\mathbb{R}$; $F=dA$ with the $(\tfrac12,\tfrac12)$ carrier; the shift with $d^{2}=0$; the connection and curvature reading with the abelian and non-abelian cases; the carrier behaviour under the shift with the quotient and the two-helicities remark; $dF=0$, $d\star F=0$, $\mathcal{F}=F+i\star F$ and the real/imaginary decomposition; the equation count $6$ real on $6$ real; the sourced form $d\mathcal{F}=\star j$; and all five disclaimers.
