# __The Finite-Dimensional Representations and Their Unitarity Defect (simplified)__

----> <a href="../articles_physics/the-finite-dimensional-representations-and-their-unitarity-defect.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The finite-dimensional representations of the Lorentz algebra are labelled $(\tfrac{j_1}{2},\tfrac{j_2}{2})$ with dimension $(j_1+1)(j_2+1)$, and none except the trivial one is unitary — the failure is measured by a single number, the unitarity defect, the largest eigenvalue of a boost generator, which is $\tfrac12(j_1+j_2)$ and grows without bound along any direction in the representation.

## The Load-Bearing Ideas

### 1. The label, the dimension, the trace

A finite-dimensional representation of $\mathfrak{so}(1,3)_{\mathbb{C}}\cong\mathfrak{sl}_2\oplus\mathfrak{sl}_2$ is a tensor product of one representation of each summand, labelled $(m,n)=(\tfrac{j_1}{2},\tfrac{j_2}{2})$ with $2m=j_1$ and $2n=j_2$ non-negative integers — integral because a finite-dimensional representation of $\mathfrak{sl}_2$ has integral or half-integral highest weight and the two summands here are each $\mathfrak{sl}_2$. The dimension is $\dim(m,n)=(2m+1)(2n+1)=(j_1+1)(j_2+1)$: $(0,0)$ the scalar of dimension $1$, $(1,0)$ and $(0,1)$ the self-dual and anti-self-dual spinors of dimension $2$, $(2,0)$ the self-dual two-form of dimension $3$, $(1,1)$ the four-vector of dimension $4$, $(2,2)$ the symmetric traceless two-tensor of dimension $9$.

The trace is the character, and on the maximal torus — a rotation by $\theta_{\mathrm{axr}}$ about an axis and a boost of rapidity $\theta_{\mathrm{rpd}}$ along it — it factorises:

$$
\chi_{j_1,j_2}(\theta_{\mathrm{axr}},\theta_{\mathrm{rpd}})=\frac{\sin\bigl((j_1+1)(\theta_{\mathrm{axr}}-i\theta_{\mathrm{rpd}})/2\bigr)}{\sin\bigl((\theta_{\mathrm{axr}}-i\theta_{\mathrm{rpd}})/2\bigr)}\cdot\frac{\sin\bigl((j_2+1)(\theta_{\mathrm{axr}}+i\theta_{\mathrm{rpd}})/2\bigr)}{\sin\bigl((\theta_{\mathrm{axr}}+i\theta_{\mathrm{rpd}})/2\bigr)},
$$

the two factors the same function of the two conjugate complex parameters $\theta_{\mathrm{axr}}\mp i\theta_{\mathrm{rpd}}$, one per $\mathfrak{sl}_2$ summand. At $\theta_{\mathrm{rpd}}=0$ both reduce to the bounded, periodic $SU(2)$ character $\sin((j_i+1)\theta_{\mathrm{axr}}/2)/\sin(\theta_{\mathrm{axr}}/2)$; at $\theta_{\mathrm{axr}}=0$ both become hyperbolic, $\sinh((j_i+1)\theta_{\mathrm{rpd}}/2)/\sinh(\theta_{\mathrm{rpd}}/2)$, and *unbounded* in $\theta_{\mathrm{rpd}}$ — that unboundedness is the whole content of what follows. Writing the formula as a compact factor of argument $\theta_{\mathrm{axr}}$ times a hyperbolic factor of argument $\theta_{\mathrm{rpd}}$ — a common shortcut — is wrong for a mixed rotation-and-boost element: it gives the right answer only when one of the two angles vanishes.

### 2. The weights, and why the boost is not like the rotation

The representation is the tensor product of the spin-$m$ and spin-$n$ representations; the rotation generators act diagonally, $J_{\imath}=J^{(m)}_{\imath}\otimes I+I\otimes J^{(n)}_{\imath}$, and the boost generators act with opposite signs, $K_{\imath}=J^{(m)}_{\imath}\otimes I-I\otimes J^{(n)}_{\imath}$ — that sign being the reason the complexified algebra splits into two commuting triples while the real form does not. On the Cartan the weights are pairs $(w_1,w_2)$ with $w_1\in\{-m,\dots,m\}$ and $w_2\in\{-n,\dots,n\}$; the compact generator $J_z$ has eigenvalues $w_1+w_2$, which are imaginary, and the non-compact $K_z$ has eigenvalues $w_1-w_2$, which are *real*, running over $\{-(m+n),\dots,m+n\}$. Hence

$$
\max\operatorname{spec}K_z=m+n=\tfrac12(j_1+j_2),
$$

and this single number is the defect — everything about the non-unitarity follows from it.

The statements are checked against explicit matrices. For $(1,1)$ — the four-vector built as the congruence action on Hermitian matrices — a boost of rapidity $1.1$ has eigenvalues $e^{1.1}$, $e^{-1.1}$, $1$, $1$ and trace $2+2\cosh1.1=5.337037$, against the character formula's $5.337037$; with a rotation of $0.7$ about the same axis added the trace is $2\cos0.7+2\cosh1.1=4.866721$, matched to ten digits. For $(2,0)$, the symmetric square of the defining representation, the boost eigenvalues are $e^{1.1}$, $1$, $e^{-1.1}$ and the character is $1+2\cosh1.1=4.337037$; for $(1,0)$, the character is $2\cosh0.55=2.310203$. The rotation characters agree with $1+2\cos\theta_{\mathrm{axr}}$ and $2\cos(\theta_{\mathrm{axr}}/2)$.

### 3. Why unitarity fails

A representation is unitary when the module carries a positive-definite Hermitian form $\langle\cdot,\cdot\rangle$ with $\langle\rho(\tilde U)u,\rho(\tilde U)v\rangle=\langle u,v\rangle$ for every group element — for the algebra, every generator anti-Hermitian. The theorem: a finite-dimensional unitary representation of a non-compact semisimple group is trivial; the Lorentz group is non-compact semisimple, so the only unitary finite-dimensional representation is the scalar.

The mechanism: if a representation of dimension greater than one were unitary, then for every real $\theta_{\mathrm{rpd}}$ the operator $\rho(\exp(\theta_{\mathrm{rpd}}K_z))$ would be unitary, hence of operator norm exactly one with all eigenvalues of modulus one — but the eigenvalues are $e^{w\theta_{\mathrm{rpd}}}$ with $w$ over the real differences of weights, and the extreme one is $e^{(m+n)\theta_{\mathrm{rpd}}}$, of modulus $e^{(m+n)\theta_{\mathrm{rpd}}}$, which for $\theta_{\mathrm{rpd}}\neq0$ and $m+n>0$ is not one. So the failure is not a technicality of the inner product's choice: the spectrum itself forbids it — a representation is unitarisable only if its boost eigenvalues are purely imaginary, and here they are real.

The compact contrast: restricted to $SU(2)$ every finite-dimensional representation is unitary, because the rotation eigenvalues are $e^{i(\cdot)}$ and lie on the unit circle; the defect is exactly the measure of how far the boost is from that situation — the boost's spectrum sits on the real axis where the rotation's sits on the circle. And the failure is not the absence of an invariant bilinear form — such forms exist for many of these representations, the Minkowski form on the four-vector being one — but the absence of a *positive-definite* one, a statement about the signs in the inertia and not about existence.

### 4. The Hermitian forms that do exist

An invariant Hermitian form on $(m,n)$ is a $G$-equivariant antilinear map from the module to its dual; since conjugation exchanges the labels, $\overline{(m,n)}\cong(n,m)$, such a form exists exactly when the representation is self-conjugate, that is when $m=n$. So $(m,m)$ has an invariant Hermitian form, indefinite for $m>0$, and $(m,n)$ with $m\neq n$ has none. $(1,1)$, the four-vector, carries the Minkowski form of inertia $(1,3)$ or $(3,1)$; $(1,0)$ carries none, its invariant bilinear form being the antisymmetric $\epsilon$ on its two components.

The inertia is the obstruction: a positive-definite invariant form would make the representation unitary, and no such representation exists beyond the scalar, so the number of negative signs is a property of the representation and cannot be adjusted by a basis choice. The four-vector is the cleanest case: the invariant form is the Minkowski interval, one sign different from the other three, and that one sign is why the representation is not unitary and why the group acting on it is the Lorentz group rather than a rotation group. The indefinite form is not a defect of the formalism; it is the geometry — $(1,1)$ *is* spacetime, and spacetime's invariant form has a sign. A unitary structure on it would force the time direction to behave like the space directions, which is precisely what the Lorentz group does not do.

### 5. The defect itself

$$
d(m,n):=\max\operatorname{spec}\bigl(\rho(K_z)\bigr)=m+n=\tfrac12(j_1+j_2),
$$

the growth rate of the representation under a boost, $\lVert\rho(\exp(\theta_{\mathrm{rpd}}K_z))\rVert\sim e^{d\theta_{\mathrm{rpd}}}$ as $\theta_{\mathrm{rpd}}\to\infty$:

| $(j_1,j_2)$ | $d$ | growth of the norm |
|---|---|---|
| $(0,0)$ | $0$ | bounded |
| $(1,0)$, $(0,1)$ | $\tfrac12$ | $e^{\theta_{\mathrm{rpd}}/2}$ |
| $(1,1)$ | $1$ | $e^{\theta_{\mathrm{rpd}}}$ |
| $(2,0)$ | $1$ | $e^{\theta_{\mathrm{rpd}}}$ |
| $(2,2)$ | $2$ | $e^{2\theta_{\mathrm{rpd}}}$ |

Two properties: it vanishes only for the trivial representation — $d=0$ requires $m=n=0$ — so "the defect" separates the scalar from everything else exactly as unitarity does; and it is additive under tensor products, since $(m_1,n_1)\otimes(m_2,n_2)$ decomposes into labels with $m\leq m_1+m_2$ and $n\leq n_1+n_2$, so the maximum defect in the product is $d_1+d_2$ — the defect is a grading, and a theory built from these representations has a defect equal to the sum of its constituents'. The name is apt: the defect is the size of the "unphysical" part of the boost, the number that has to be removed, by passing to an infinite-dimensional representation, before a positive-definite form can exist — in the principal series the boost's spectrum becomes continuous and purely imaginary, and the defect is replaced by a continuous parameter.

### 6. The exceptional cases

$(0,0)$ has $d=0$, its invariant form is positive definite, and it is the only unitary finite-dimensional representation: a theory that demanded unitarity and finite dimension would have only scalars. $(m,m)$ with $m>0$ has an invariant Hermitian form and it is indefinite — these are the representations whose form has an inertia, the four-vector the physically important one. $(m,n)$ with $m\neq n$ has no invariant Hermitian form and its conjugate is $(n,m)$, so a real theory must use both members of the pair — which is why the self-dual and anti-self-dual two-forms come together in a real field strength.

The centre $\{\pm I\}$ of the double cover acts on $(m,n)$ as $(-1)^{j_1+j_2}$, so the parity of $j_1+j_2$ decides whether the representation is single-valued on the Lorentz group or only on its double cover: $(1,1)$ is single-valued and $(1,0)$ two-valued. The defect does not distinguish the two cases — $(1,0)$ and $(1,1)$ differ by a factor two in dimension and by a factor two in defect — so unitarity and single-valuedness are independent obstructions.

## What the Article Does Not Claim

- Invariant bilinear forms do exist for many of these representations; what fails is the existence of a *positive-definite* one.
- The failure is not a matter of the inner product's choice: the boost spectrum is real and forbids it.
- The indefinite form is not a defect of the formalism; it is the geometry of spacetime.
- The defect does not measure single-valuedness: it does not distinguish $(1,0)$ from $(1,1)$ as a spin label does.

## Five-Sentence Summary

1. Finite-dimensional representations are labelled by a pair of integers $(j_1,j_2)$, with dimension $(j_1+1)(j_2+1)$ and a character that factorises into one $\mathfrak{sl}_2$ factor per summand.
2. The compact generator has imaginary eigenvalues, the boost generator real ones, so the largest boost eigenvalue is $m+n=\tfrac12(j_1+j_2)$, verified against explicit matrices at rapidity $1.1$.
3. No non-trivial finite-dimensional representation is unitary, because unitary boosts would have eigenvalues of modulus one while these have modulus $e^{(m+n)\theta_{\mathrm{rpd}}}$.
4. Invariant Hermitian forms exist only for self-conjugate labels $m=n$, and they are indefinite whenever the representation is nontrivial, the four-vector's Minkowski form being the cleanest case.
5. The defect $d=m+n$ is the growth rate, vanishes only for the scalar, and is additive under tensor products, so it grades the finite-dimensional theory.

## One-Sentence Version

Every non-trivial finite-dimensional representation of the Lorentz algebra fails to be unitary by a measurable amount — the largest boost eigenvalue $\tfrac12(j_1+j_2)$ — which is the part of the boost that must be removed before a positive-definite form can exist.

## What This Simplification Omits

- The proof of the non-compact-semisimple theorem, the detailed inertia analysis for general $(m,m)$, and the Summary of Notation and Further Reading.

Kept: the label with its integrality reason; the dimension formula and all six named examples with their dimensions; the full factorised character with both arguments and the one-per-summand reading; both limiting forms with boundedness and unboundedness; the mixed-element warning about the shortcut; the diagonal and opposite-sign generator construction; both weight sets with imaginary and real spectra and the full eigenvalue range; the maximum boost eigenvalue; all four matrix checks with $5.337037$, $4.866721$, $4.337037$ and $2.310203$ plus the rotation characters; the unitarity definition and theorem; the norm-one and extreme-eigenvalue mechanism; the purely-imaginary criterion; the compact contrast; the bilinear-form-versus-positive-definite distinction; the equivariant-map condition and the conjugation rule with $\overline{(m,n)}\cong(n,m)$; the self-conjugacy criterion; the Minkowski inertia and the $\epsilon$ alternative; the inertia-as-obstruction argument; the spacetime reading; the defect definition and growth law; the five-row table; both properties with the tensor-product decomposition bounds; the principal-series replacement; the trivial case; the indefinite self-conjugate cases; the conjugate-pair requirement; the centre action $(-1)^{j_1+j_2}$ with both examples; and the independence of the two obstructions.
