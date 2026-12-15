# __The Lagrangian and the Scalar Matrix: One Field, One Commutator, Four Quartics (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-scalar-matrix-one-field-one-commutator-four-quartics.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The scalar piece of the $\mathrm{SU}(4)$ action is

$$
\mathcal{L}_{\Phi}=\operatorname{tr}\bigl(D_{\imath}\Xi\bigr)^{\dagger}\bigl(D_{\imath}\Xi\bigr)-V(\Xi),\qquad D_{\imath}\Xi=\partial_{\imath}\Xi-ig_4\sum_{a=1}^{15}A_{a,\imath}\bigl[t_a,\Xi\bigr],
$$

one field, one commutator, four quartics — the commutator being what a matrix index forces, two quartics being what a matrix admits in its traceless part where a vector admits only one, the trace adding two more quartics and a second quadratic, and the one coupling the same $g_4$ that multiplies the curvature.

**Model coupling normalization.** The primordial and left–right model couplings $g_4$, $g_L$ and $g_R$ are rationalized amplitude gauge couplings, with $\alpha_i=g_i^{2}/(4\pi)$ (the same convention as QCD's $\alpha_s=g_s^{2}/(4\pi)$). They are distinct from the corpus unrationalized electromagnetic charge symbols $e,g,g_{\mathrm Y}$ and therefore do not take the hat used in the Standard Model amplitude conversion; every mass display using $g_4$, $g_L$ or $g_R$ is already in this model amplitude normalization.

## The Load-Bearing Ideas

### 1. Why each symbol is there

The covariant derivative acts by commutation because $\Xi$ carries one index of each kind: $\Xi\mapsto U\Xi U^{\dagger}$ gives $D_{\imath}\Xi=\partial_{\imath}\Xi-ig_4A_{a,\imath}(t_a\Xi-\Xi t_a)$. The pair (Hermitian $t_a$, coupling $-ig_4$) is the one that keeps the three-point vertex nonzero — with an anti-Hermitian generator and the same $i$ the two orderings of the cross term have equal trace and cancel, and the cubic term vanishes identically — and that is the one place where a change of basis silently deletes an interaction.

A field in the fundamental would have $t_a\Xi$ and no second term; the second term is the price of the matrix index, and the matrix index is what the mass operator needs, since $\bar\xi\Xi\xi$ is a singlet only for $\Xi\in\bar{\mathbf{4}}\otimes\mathbf{4}=\mathbf{15}\oplus\mathbf{1}$, while $\mathbf{4}\otimes\mathbf{4}=\mathbf{6}\oplus\mathbf{10}$ has no $\bar{\mathbf{4}}$.

The trace is the canonical invariant of degree two, and it is not the only one: $(\operatorname{tr}\Xi)^2$ is a second and independent invariant, which is why the potential needs two quadratics. In the kinetic term the second is removable — writing $\Xi=h+\tfrac{t}{4}\mathbb{1}$ with $h$ traceless gives $\operatorname{tr}(\partial\Xi)^2=\operatorname{tr}(\partial h)^2+\tfrac14(\partial t)^2$, so $b\,(\partial\operatorname{tr}\Xi)^2$ is absorbed by rescaling the singlet — but that is a field redefinition and not an absence: the same rescaling moves $\mu_s\to\mu_s/(1+4b)$, $\lambda_3\to\lambda_3/(1+4b)$ and $\lambda_4\to\lambda_4/(1+4b)^2$, so the six coefficients are quoted in the basis where the kinetic term is canonical.

No factor of $\tfrac12$ appears, unlike the curvature's $\tfrac14$: the curvature is an algebra element squared and its trace supplies a $\tfrac12$, while the scalar bilinear is a trace of two fields and supplies none.

### 2. The potential, and the two channels

$$
V(\Xi)=\mu_{\Xi}\operatorname{tr}\Xi^2+\mu_s(\operatorname{tr}\Xi)^2+\underbrace{\lambda_1\operatorname{tr}\Xi^4+\lambda_2(\operatorname{tr}\Xi^2)^2}_{\text{traceless channel}}+\underbrace{\lambda_3(\operatorname{tr}\Xi)^2\operatorname{tr}\Xi^2+\lambda_4(\operatorname{tr}\Xi)^4}_{\text{trace channel}} .
$$

Two quadratics and four quartics, six coefficients in all. The traceless pair is the one the commutator and the field equation can tell apart, since $\lambda_1$ multiplies a matrix product and $\lambda_2$ a number times the field; the trace pair multiplies only scalars, so it shifts the equation without rotating the field in triplet space — that is the part of the potential that never rotates the field.

### 3. The expansion, and the count of vertices

$$
\operatorname{tr}\bigl(D_{\imath}\Xi\bigr)^{\dagger}\bigl(D_{\imath}\Xi\bigr)=\operatorname{tr}\partial_{\imath}\Xi^{\dagger}\partial_{\imath}\Xi-2ig_4A_{a,\imath}\operatorname{tr}\bigl(\partial_{\imath}\Xi\,[t_a,\Xi]\bigr)+g_4^2A_{a,\imath}A_{b,\imath}\operatorname{tr}\bigl([t_a,\Xi]^{\dagger}[t_b,\Xi]\bigr),
$$

| term | what it is | how many distinct vertices |
|---|---|---|
| $\Xi^{\dagger}\Xi\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}\partial_{\imath}$ | the propagator | $1$ |
| $A\,\Xi^{\dagger}\partial\Xi$ | one generator per vertex | $15$ |
| $AA\,\Xi^{\dagger}\Xi$ | a symmetric pair $(a,b)$ per vertex | $\tfrac{15\cdot16}{2}=120$ |
| $V(\Xi)$ | two quadratics, four quartics | $6$ |

The one hundred and twenty is the number a quartet reading gives differently, and the difference is an index count and not a structure constant: a quartet's quadrilinear term is diagonal in $(a,b)$ and gives fifteen vertices and not one hundred and twenty, while the matrix's term is not diagonal because $[t_a,\Xi]$ and $[t_b,\Xi]$ are independent anti-Hermitian matrices for $a\ne b$. The structure constants enter the value of a matrix vertex once $\Xi$ is expanded in generators; they do not enter the count, which is the count of symmetric $15\times15$ pairs, $15\cdot16/2=120$, fixed by the group alone.

### 4. The field equation, whose derivative is a matrix

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}D_{\imath}\Xi+\frac{\partial V}{\partial\Xi^{\dagger}}=0,\qquad \frac{\partial V}{\partial\Xi^{\dagger}}=\Bigl(\mu_{\Xi}+2\lambda_2\operatorname{tr}\Xi^2+\lambda_3(\operatorname{tr}\Xi)^2\Bigr)\Xi+2\lambda_1\Xi\Xi^{\dagger}\Xi+\Bigl(\mu_s\operatorname{tr}\Xi+\lambda_3\operatorname{tr}\Xi\operatorname{tr}\Xi^2+2\lambda_4(\operatorname{tr}\Xi)^3\Bigr)\mathbb{1}.
$$

The derivative of the potential is a matrix and not a number, and that is the difference between this field and a quartet: $\partial V/\partial\Xi^{\dagger}$ carries the same two indices as $\Xi$, so the equation holds entry by entry. The trace terms shift the equation and never rotate it — the unpaired $\operatorname{tr}\Xi$ pieces give multiples of $\mathbb{1}$, and the others rescale the matrix part without rotating it in triplet space, so the trace channel changes masses and never the breaking pattern, a shift of $\Xi$ by $\,\mathbb{1}$ commuting with all fifteen generators. The two traceless quartics produce two different cubic terms: $\Xi\Xi^{\dagger}\Xi$ is a matrix product of three factors and $(\operatorname{tr}\Xi^{\dagger}\Xi)\Xi$ is a number times the field — a potential with one quartic would have only the second kind, and the difference is what makes the vacuum shape a dynamical question.

### 5. The constraint, and the current's two factors

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,t\imath}=j_{\Xi,a,t},\qquad j_{\Xi,a,t}=-2ig_4\operatorname{tr}\Bigl(\bigl(D_t\Xi\bigr)\bigl[t_a,\Xi\bigr]\Bigr).
$$

The current here carries its own power of $g_4$, so the equation has none on the left; the parent article factors the same $g_4$ out — one convention or the other and never both, and the two displays disagree in sign only because they disagree in index order, since $F_{a,t\imath}=-F_{a,\imath t}$. The factor $2$ is the commutator's two orderings and the $i$ is the one in the covariant derivative: the two cross terms are equal and add rather than cancel because $(D_t\Xi)^{\dagger}=D_t\Xi$, and the product is purely imaginary since $D_t\Xi$ is Hermitian and $[t_a,\Xi]$ anti-Hermitian, so the current is real and a current written with one $i$, one $g_4$ and no $2$ is off by a factor two on every emission.

The scalar current is quadratic in $\Xi$ above $M_{\mathrm{VR}}$ and linear below it, because only below the restructuring is there a $\langle\Xi\rangle$ to split off — and that shift is the whole mechanism of the vector masses, since a piece linear in the fluctuation is what a mass term is. The current is conserved covariantly and not ordinarily, so no symmetry charge exists above $M_{\mathrm{VR}}$.

### 6. Sixteen components, sixteen equations, and the Gram matrix

Real components: $16$; independent real equations: $16$; on-shell real degrees of freedom: $16$ before any eating. There is nothing to halve because the field is Hermitian: varying with respect to $\Xi$ and with respect to $\Xi^{\dagger}$ gives the same equation and not a conjugate pair, so the sixteen equations are sixteen and not half of thirty-two. Below $M_{\mathrm{VR}}$ six components become the longitudinal modes of six vectors and the count of physical scalars falls to ten — the same field counted in two phases.

At a vacuum $\Xi_0=v_CD$ the quadrilinear term is the only one that survives, and it is a Gram matrix:

$$
M^2_{ab}=g_4^2\operatorname{tr}\Bigl(\bigl[t_a,v_CD\bigr]^{\dagger}\bigl[t_b,v_CD\bigr]\Bigr)=g_4^2v_C^2\,\bigl\langle[t_a,D],[t_b,D]\bigr\rangle ,
$$

with the pairing $\langle X,Y\rangle=\operatorname{tr}(X^{\dagger}Y)=-\operatorname{tr}(XY)$ on anti-Hermitian matrices, positive definite because $\operatorname{tr}(X^{\dagger}X)$ is a sum of absolute squares. The matrix is the Gram matrix of fifteen vectors in a fifteen-dimensional space, so its rank is the dimension of the span of $\{[t_a,D]\}$ — the number of generators that do not commute with $D$. Fifteen generators, nine commuting with $D$, so six vectors span: $\operatorname{rank}M^2=6$ and $\ker M^2$ has dimension $15-6=9$ — the nine zero eigenvalues are the nine massless vectors and the six nonzero ones the leptoquarks, derived from the scalar kinetic term and from nothing else. The kernel is a subalgebra, since $[D,X]=[D,Y]=0$ implies $[D,[X,Y]]=0$ by Jacobi, which is why the nine massless vectors form the group they do and the residual group is $\mathrm{U}(3)$ rather than an arbitrary nine-dimensional subspace. The nonzero eigenvalues are equal, $M_X^2=16g_4^2v_C^2$, and the ratio to the right-handed vector's mass is $\sqrt2$ times a coupling ratio: the Gram matrix gives equality and the $\sqrt2$ is the group's.

### 7. Five absences

No mass term — $\mu_{\Xi}$ is a coefficient of the potential, and a mass for the fifteen is forbidden by local invariance. No second scale — the piece has $g_4$ and no other coupling, $v_C$ being the potential's. No Yukawa — the fermion–scalar vertex $y\bar\xi\Xi\xi$ is a separate piece and a separate matrix. No second kinetic structure — $(\partial_{\imath}\operatorname{tr}\Xi)^2$ is absorbed by one rescaling of the singlet, so the kinetic term has one coefficient while the potential's two quadratics are independent. And no loop: the piece is classical.

## Five-Sentence Summary

1. One commutator, forced by the matrix index and written with Hermitian $t_a$ so that the three-point vertex does not cancel, and one trace, which admits a second independent invariant and hence two quadratics.
2. The potential has two quadratics and four quartics in two channels, the traceless pair distinguishable in the equation and the trace pair shifting without rotating.
3. The expansion gives one propagator, fifteen trilinear and $15\cdot16/2=120$ quadrilinear vertices, the count being an index count that a quartet would read as fifteen.
4. The field equation's derivative is a matrix, the constraint's current is $-2ig_4\operatorname{tr}((D_t\Xi)[t_a,\Xi])$ and is conserved covariantly but not ordinarily, and the sixteen components match sixteen equations because the field is Hermitian.
5. The vector mass matrix is the Gram matrix of $[t_a,D]$, of rank six with a nine-dimensional kernel that is a subalgebra, giving nine massless vectors, six leptoquarks and $M_X^2=16g_4^2v_C^2$.

## One-Sentence Version

One Hermitian matrix field, one commutator and four quartics give fifteen trilinear and $120$ quadrilinear vertices, sixteen equations for sixteen components, and a rank-six Gram matrix whose nine-dimensional kernel is the residual $\mathrm{U}(3)$.

## What This Simplification Omits

- The discussion of the third normalisation $t_{c_3}=i(d_2-d_3)/\sqrt{12}$ and the printed-array norms, the checks list, the summary, the notation table and further reading.

Kept: the boxed piece; the commutation argument and the cancelled-vertex warning; the $\mathbf{15}\oplus\mathbf{1}$ versus $\mathbf{6}\oplus\mathbf{10}$ point; both invariants of degree two and the rescaling with its three coefficient shifts; the no-$\tfrac12$ remark; the full potential with both channels; the expansion with all four vertex counts and the quartet contrast; the field equation with the matrix-derivative and trace-shift readings; the constraint with the $2$ and the $i$; the $16$-$16$-$16$ count; the Gram matrix with rank six, kernel nine, the Jacobi subalgebra argument and $M_X^2=16g_4^2v_C^2$; and the five absences.
