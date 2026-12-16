# __The N-Regular, Spectrally Degenerate Sector: Scaled Unipotent Elements (the rest frame and the exceptional point)__

----> <a href="../articles_physics_simplified/the-n-regular-spectrally-degenerate-sector-scaled-unipotent-elements_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This entry reads the third of the five parts of the tenth section: the stratum on which the norm survives and the spectral splitting does not.

$$
\Sigma_{10}=\{N\neq0,\ B^{2}=0\},\qquad N=Q_t^{2}+B^{2},\qquad B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}.
$$

The predicates are the ones the partition entry named. The norm $N$ asks whether the element has an invariant magnitude. The vector square $B^{2}$ asks whether its two eigenvalues are separated. On this stratum the first answer is yes and the second is no, and the two answers do not conflict: on the cone the second predicate fails by hypothesis, and the first then reduces to the single condition $Q_t\neq0$.

**The potency name.** The stratum is the **scaled unipotent sector** $\Sigma_{10}$: every element is $\digamma_{\mathrm{scl}}u$ with $u$ unipotent and $\digamma_{\mathrm{scl}}=Q_t$.

The first claim is that invertibility and spectral separation are independent. An element here is invertible — it has an inverse, it generates a flow, it admits a logarithm and a polar decomposition — and it has no second eigenvalue. Everything the algebra does with units it still does here; what fails is the one operation that needs two distinct eigenvalues, namely the eigenbasis.

The second claim is that this stratum has two faces and the predicates cannot see the difference. The scalar line $\tilde Q=Q_te_t$ is semisimple: the eigenvalue is repeated and the element is diagonalisable. The Jordan part $\tilde Q=Q_te_t+\vec\Pi_{\mathrm{nil}}$ with $\vec\Pi_{\mathrm{nil}}^{2}=0$ is defective: the eigenvalue is repeated and the element is a single Jordan block. Both satisfy $N\neq0$ and $B^{2}=0$. The split is by the minimal polynomial, and it is the one place in the arrangement where a sector's own interior matters more than its boundary.

The third claim is that the scalar line is exactly the centre of the algebra. The semisimple face of the stratum is the centre minus the origin, and not a slice chosen inside it. The consequence is sharp: on the scalar line left multiplication is a scalar operator with a four-dimensional eigenspace, so no basis is preferred, and the frame is not a function of the element. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

The fourth claim is that the Jordan part is the exceptional point, and that its three symptoms are three theorems. The eigenvalues have coalesced, the eigenbasis has gone, and what survives in its place is a flag. The inverse has a double pole, the exponential is truncated to a term linear in the parameter, and the defect is a direction rather than a magnitude.

The fifth claim is that the material share of the stratum is one real line. The vector square is a sum of three real squares on the real slice, so it is definite, so it has no non-zero isotropic vector: no real momentum has $B^{2}=0$ except the momentum at rest. The rest frame is material and the exceptional point is not, and the difference is a sign of a sum of squares.

The sixth claim is that the stratum has the polar word and lacks the eigenbasis, and that this is the exact complement of the massless stratum. The two mixed strata are the two ways for the two descriptions to fail, and each fails where the other holds.

The interpretation labels continue the section's sequence. The partition entry carries I.10.a to I.10.l and the mass-in-motion entry carries I.10.m to I.10.x. This entry carries I.10.y and I.10.z, and then two-letter suffixes I.10.aa onwards, so that the letters of the section are exhausted in a stated order rather than restarted in silence.

Nothing below is a model of a particle. The stratum is cut on the algebra by two equations, and each name is a reading of the part of it that matter or a complexified momentum reaches. §*The Limits* states what the readings do not carry.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the definition, the five descriptions, the geometry, the two regimes, the centraliser, the corner data, the multiplication and inversion, the relation to the two cones | [The N-Regular, Spectrally Degenerate Sector: Scaled Unipotent Elements](../articles_maths/the-n-regular-spectrally-degenerate-sector-scaled-unipotent-elements.html) |
| the Jordan basis, the canonical flag and the equation of the sector | [The Jordan Basis of a Spectrally Degenerate Biquaternion](../articles_maths/the-jordan-basis-of-a-spectrally-degenerate-biquaternion.html) |
| the characteristic polynomial, the repeated eigenvalue and the discriminant | [The Spectrum](../articles_maths/the-spectrum-of-a-biquaternion.html) |
| the two predicates, the independence of the cones and the chain of invariants | [Relations between the N Norm and Spectral Regularity and Degeneracy](../articles_maths/relations-between-the-n-norm-and-spectral-regularity-and-degeneracy.html) |
| the corners, the corner rule and the off-diagonal nilpotents | [Peirce Decompositions of the Biquaternion Algebra](../articles_maths/the-peirce-decomposition-of-the-biquaternion-algebra.html) |
| the modulus, the unit factor and the polar word on the whole N-regular part | [The Complete Polar Decomposition of an N-Regular Biquaternion](../articles_maths/the-complete-polar-decomposition-of-an-n-regular-biquaternion.html) |
| the multiplicative norm, the group of invertibles and the null cone | [N-Regularity and N-Degeneracy in the Biquaternion Algebra](../articles_maths/n-regularity-and-n-degeneracy-in-the-biquaternion-algebra.html) |
| the rank of left and right multiplication, the annihilators and the two-sided operator | [The Four General Products and Their Relations over the Biquaternion Algebra](../articles_maths/the-four-general-products-and-their-relations-over-the-biquaternion-algebra.html) |
| the exponential and the logarithm in the degenerate regimes | [Biquaternion Elementary Functions](../articles_maths/biquaternion-elementary-functions.html) |
| the exponential as a Fourier kernel, the root supplied by the element and the Hermitian norm of the flow | [Relations between the Biquaternion Exponential and the Fourier Kernel](../articles_maths/relations-between-the-biquaternion-exponential-and-the-fourier-kernel.html) |

The first row owns everything structural. This entry does not reprove the sector theorems: it states them, verifies the witnesses numerically, and reads them. The remaining rows supply the four things the entry uses and does not build — the Jordan basis and its flag, the corners, the polar word, and the exponential with its Hermitian norm.

## Definition and Characterisation

### Definition and Characterisation, in Brief

The stratum is the spectral cone minus the null cone.

$$
\Sigma_{10}=\mathcal S\setminus\mathcal N,\qquad
\mathcal S=\{B^{2}=0\},\qquad
\mathcal N=\{N=0\}.
$$

An element of the stratum is: An invertible element with $B^{2}=0$; an element with $B^{2}=0$ and a non-zero scalar part; a scalar times a unipotent, $Q_t(e_t+\vec\Pi_{\mathrm{nil}})$ with $\vec\Pi_{\mathrm{nil}}^{2}=0$; a non-zero complex multiple of a unipotent element; and an invertible element whose two eigenvalues coincide at $Q_t$.

The dimension drops by two from the open stratum. The stratum has complex dimension three and real dimension six, against four and eight for $\Sigma_{11}$ (the apotent sector). It is Zariski-open inside the cone $\mathcal S$, it is connected, and it is a cone with its apex removed.

Over 196 random elements, drawn with $Q_t$ complex and $\vec Q$ a random isotropic vector, the two identities

$$
N=Q_t^{2},\qquad (\tilde Q-Q_te_t)^{2}=0
$$

held to $3.6\times10^{-15}$.


The potency name is the **scaled unipotent** one: every element of $\Sigma_{10}$ is $Q_tu$ with $u$ unipotent, and the scalar line $u=e_t$ is the rest frame proper, the trivial unipotent whose potency is $1/Q_t$. The Jordan face $u\neq e_t$ is complex and lies on neither real slice.

### Two Predicates That Coincide

The two conditions are not independent here, and this is the point of the stratum.

$$
B^{2}=0\ \Longrightarrow\ N=Q_t^{2},
\qquad
\text{so on }\mathcal S:\quad N\neq0\iff Q_t\neq0 .
$$

Norm-regularity becomes a condition on the scalar part. On the cone, invertibility is the survival of the scalar part and nothing else. That is why the stratum is described by two equations rather than by three: the element is invertible exactly when the scalar part is non-zero, and the scalar part is the eigenvalue.

The discriminant of the characteristic polynomial vanishes on the stratum and nowhere else on the cone.

$$
X^{2}-2Q_tX+N,\qquad \Delta_\Phi=4Q_t^{2}-4N=-4B^{2}.
$$

**So the stratum is the locus of invertible elements with vanishing discriminant.** In the $2\times2$ matrix images of the algebra the same sentence reads: the determinant is non-zero and the discriminant is zero. The two invariants are not the same invariant, and the stratum is the proof: one of them is non-zero while the other vanishes.

The transversality is generic on the Jordan part and undefined on the scalar line.

$$
\vec\nabla_\Phi N=2(Q_t,\vec Q),\qquad \vec\nabla_\Phi B^{2}=2(0,\vec Q).
$$

On the Jordan part both gradients are non-zero and they are proportional only if $Q_t=0$, which cannot happen here; so the two hypersurfaces cross transversally along $\Sigma_{\mathrm{J},10}$. On the scalar line the gradient of $B^{2}$ vanishes, the cone is singular, and the question of transversality does not arise.

### Five Descriptions of One Condition

| description | statement | what it fixes |
| --- | --- | --- |
| predicate | $N\neq0$, $B^{2}=0$ | the two invariants |
| cone difference | $\mathcal S\setminus\mathcal N$ | the position among the strata |
| scalar part | $Q_t\neq0$ on $\mathcal S$ | the eigenvalue |
| unipotent form | $Q_t(e_t+\vec\Pi_{\mathrm{nil}})$, $\vec\Pi_{\mathrm{nil}}^{2}=0$ | the defect and its direction |
| unit with one eigenvalue | spectrum $\{Q_t\}$ with multiplicity two | the spectral type |

The five descriptions are equivalent and each names a different datum. The pair $(Q_t,\vec\Pi_{\mathrm{nil}})$ is determined by the element — the scalar part gives $Q_t$ and the vector part gives $\vec\Pi_{\mathrm{nil}}$ — so the unipotent form is a bijection and not a parametrisation with a kernel.

The bijection is between the stratum and a product.

$$
\mathbb{C}^{\times}\times\{\vec\Pi_{\mathrm{nil}}\in\mathbb{C}^{3}:\vec\Pi_{\mathrm{nil}}^{2}=0\}\longrightarrow\Sigma_{10},\qquad
(Q_t,\vec\Pi_{\mathrm{nil}})\mapsto Q_t(e_t+\vec\Pi_{\mathrm{nil}}).
$$

The second factor is the isotropic cone in $\mathbb{C}^{3}$, of complex dimension two, and the first factor is a punctured complex line, of dimension one. The count is three, and it is the count the geometry gives.

### The Geometry: a Cone With the Apex Removed

The stratum is a complex cone of dimension three with its apex deleted.

$$
\dim_{\mathbb{C}}\Sigma_{10}=3,\qquad
\dim_{\mathbb{R}}\Sigma_{10}=6 .
$$

The cone it sits in is the cone over a conic. The set $\mathcal S=\{B^{2}=0\}$ is the cone in $\mathbb{C}^{4}$ over the smooth conic $\{Q_x^{2}+Q_y^{2}+Q_z^{2}=0\}\subset\mathbb{P}^{2}$, and its vertex is the scalar line. That line is exactly the singular locus of the cone: the gradient of $B^{2}$ vanishes there and nowhere else. The stratum contains the singular locus minus the origin, since a point of the scalar line with $Q_t\neq0$ is in the stratum.

The stratum is stable under every non-zero complex scalar and under no zero scalar. Multiplication by $0$ sends it to the origin, which is not in the stratum. So it is a cone whose apex has been removed, and the apex belongs to its closure: the closure of the stratum is the whole cone $\mathcal S$, and the part of the closure it does not contain is the nilpotent stratum $\Sigma_{00}$.

This is where the split in §*The Two Regimes* comes from. The scalar line is the vertex of the cone and the Jordan part is the smooth part. A stratum whose interior contains a singularity has two behaviours, and this one does: the semisimple face is the vertex and the defective face is the smooth part.

### The Split the Predicates Cannot See

A sector is a pair of truth values, and a truth value is not an interior.

$$
\Sigma_{10}=\underbrace{\Sigma_{\mathrm{s},10}}_{\text{semisimple}}\ \sqcup\ \underbrace{\Sigma_{\mathrm{J},10}}_{\text{defective}},
\qquad
\text{both with }N\neq0,\ B^{2}=0 .
$$

The two faces are separated by the minimal polynomial and by nothing else.

| question | the scalar line | the Jordan part |
| --- | --- | --- |
| minimal polynomial | $X-Q_t$ | $(X-Q_t)^{2}$ |
| diagonalisable | yes | no |
| idempotents in the centraliser | all of them | $0$ and $e_t$ only |
| diagonal matrix | $Q_tI$ | $J_2(Q_t)$ |
| what survives instead | every idempotent pair | one flag |
| dimension | $1$ complex | $3$ complex, open dense |

The pair of numbers $(N\neq0,\,B^{2}=0)$ is the same in both columns. The chain of invariants runs from the element to its spectrum and stops: the predicates see the eigenvalue and not the multiplicity of the minimal polynomial. This is the sharpest sense in which the partition entry's four names are coarse: the fourth name in the table is not one behaviour but two.

$\tilde Q=e_t$ has $Q_t=1$, a repeated eigenvalue, and no defect at all. So the degenerate sector contains the element that does nothing, and it contains it in its semisimple face. Any claim of the form *spectrally degenerate means non-diagonalisable* is refuted by one element.

### Connected, and the Phase Loop

The stratum is connected. It is $\mathbb{C}^{\times}$ times the punctured isotropic cone, and both factors are connected. The whole stratum is therefore one piece, in contrast with the four names, which are four pieces.

It is not simply connected, and the loop that shows it is the phase of the scalar part.

$$
\tilde Q(s)=e^{2\pi is}\,Q,\qquad 0\le s\le 1,\qquad Q\in\Sigma_{10}\ \text{fixed}.
$$

Along the loop the norm is

$$
N(\tilde Q(s))=e^{4\pi is}N(Q),
$$

which is non-zero for every $s$, so the loop lies in the stratum. Its image under $N$ winds twice around the origin; a loop of non-zero winding in $\mathbb{C}^{\times}$ is not null-homotopic; hence the loop in the stratum is not null-homotopic either.

The reading is that the only loop in the stratum is a phase, and that the norm sees it doubled. The scalar part is a circle, the norm is its square, and a full turn of the element is two turns of the invariant. The stratum has one circular direction and nothing else that the fundamental group can see; the open stratum $\Sigma_{11}$ had the same doubling, produced by the vector part instead of the scalar part.

## Geometry

### The Centre Is the Scalar Line

The semisimple face of the stratum is the first carrier.

$$
\Sigma_{10}\cap\mathbb{B}_{C}=\mathbb{B}_{C}\setminus\{0\}=\Sigma_{\mathrm{s},10},\qquad
\mathbb{B}_{C}=\mathbb{C}e_t .
$$

The identification is two-sided. Every non-zero central element has $B^{2}=0$ and $N=Q_t^{2}\neq0$, so every one of them is in the stratum; and every element of the scalar line is central. The Jordan part is disjoint from the centre because $\vec\Pi_{\mathrm{nil}}\neq0$ is not central. So the stratum's two faces separate along the carrier, and the carrier holds the semisimple face and none of the defective one.

Left multiplication on the centre is a scalar operator. For $\tilde Q=Q_te_t$ the operator $L_{\tilde Q}$ is $Q_t$ times the identity on a four-dimensional space, so its eigenspace is the whole algebra. In any idempotent basis the matrix is $Q_tI$, so $L_{\tilde Q}-Q_tI$ has rank zero and its kernel is the whole algebra.


### The Two Regimes

The stratum splits by the vector part.

$$
\Sigma_{10}=\Sigma_{\mathrm{s},10}\sqcup\Sigma_{\mathrm{J},10},\qquad
\Sigma_{\mathrm{s},10}=\{Q_te_t\},\qquad
\Sigma_{\mathrm{J},10}=\{Q_te_t+\vec\Pi_{\mathrm{nil}},\ \vec\Pi_{\mathrm{nil}}\neq0\}.
$$

| regime | dimension | minimal polynomial | centraliser | spectral idempotent |
| --- | --- | --- | --- | --- |
| the scalar line $\Sigma_{\mathrm{s},10}$ | $1$ complex | $X-Q_t$ | all of $\mathbb{B}$ | $e_t$, unique; its refinement is not |
| the Jordan part $\Sigma_{\mathrm{J},10}$ | $3$ complex | $(X-Q_t)^{2}$ | the dual numbers $\mathbb{C}[\tilde Q]$ | none |

**The split is invisible to the two predicates.** Both faces have $N\neq0$ and $B^{2}=0$, so no truth value separates them. What separates them is the minimal polynomial: for the scalar line it is linear, for the Jordan part it is the square of a linear factor.

The scalar line is closed in the stratum and the Jordan part is open and dense in it. A sequence of Jordan elements with $\vec\Pi_{\mathrm{nil}}\to0$ converges to a point of the scalar line, and the limit is not in the Jordan part.


### The Element and What Commutes With It

On the scalar line the element is central and semisimple.

$$
\tilde Q=Q_te_t,\qquad
\tilde Q\tilde X=\tilde X\tilde Q\ \text{for every }\tilde X,\qquad
p_{\tilde Q}(X)=X-Q_t .
$$

Everything commutes with it, so its centraliser is the whole algebra. The scalar line is the centre minus the origin, and the centre is a carrier of the algebra: it is invariant and irreducible under inner conjugation, and the action on it is trivial.

The element and its inverse are on the line, and so is every power.

$$
\tilde Q^{n}=Q_t^{n}e_t,\qquad
\tilde Q^{-1}=Q_t^{-1}e_t,
$$

so the line is closed under multiplication and inversion, and it is a subgroup of the group of invertibles isomorphic to $\mathbb{C}^{\times}$. It is the only part of the stratum that is.

### The Two-Term Writing Is Not Unique

Every complete pair of idempotents gives a two-term writing with equal coefficients.

$$
\tilde Q=Q_t\tilde\Pi_{\mathrm{id},+}+Q_{t}\tilde\Pi_{\mathrm{id},-},\qquad
\tilde\Pi_{\mathrm{id},+}+\tilde\Pi_{\mathrm{id},-}=e_t,\qquad
\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},-}=0,
$$

and the pair is not determined by $\tilde Q$. The canonical corner decomposition attached to the element has one term, $\tilde Q=Q_te_t$; every two-term refinement is a choice.

This is the sharpest warning in the arrangement. On the open stratum the two-term writing is unique; on the massless stratum it is unique with one coefficient zero. Here it exists, it is not unique, and both coefficients are the same number. The non-uniqueness is not a defect of the construction: it is what a repeated coefficient means.

A random idempotent $e$, its complement $f=e_t-e$, and the sum $Q_t(e+f)=Q_te_t$ agree to machine precision; the diagonal matrix of $L_{\tilde Q}$ in the basis $(e,\vec X,\vec Y,f)$ is $Q_tI$ with zero remainder, and the rank of $L_{\tilde Q}-Q_tI$ is zero.

### The Operator Is a Scalar

The operator reading is the strongest statement available on the line.

$$
L_{\tilde Q}=Q_t\,\mathrm{id},\qquad
\ker(L_{\tilde Q}-Q_t\,\mathrm{id})=\mathbb{B},\qquad
\dim_{\mathbb{C}}\ker=4 .
$$

A four-dimensional eigenspace for a repeated eigenvalue means the operator is a scalar. It is not merely diagonalisable: it is blind to every basis. Every vector is an eigenvector, every basis is an eigenbasis, and no direction is selected.

The same holds on the right, and for the same reason. $R_{\tilde Q}=Q_t\,\mathrm{id}$, so the two-sided reading gives nothing beyond the scalar. The stratum's semisimple face is the one place where the two one-sided operators both collapse to one number, and that is what makes it the carrier rather than a point of the stratum.

### The Frame Is Not a Function of the Momentum

A rest momentum is the scalar line at an imaginary point.

$$
\tilde P_\Phi=iE e_t=i\,m\,e_t,\qquad
\vec p_\Phi=0,\qquad
B^{2}=0,\qquad
N=-m^{2},\qquad
Q_t=im .
$$

The two light-cone frequencies coincide.

$$
\eta_{+}=\eta_{-}=i\,m .
$$

What survives is a scale and a phase, and neither carries an orientation. The scale is $m$, the mass; the phase is the causal label, fixed to $i$ on the positive-energy timelike slice. The element acts as one number on every module, so a state module is multiplied by that number uniformly: the rest frame carries the rest frequency and no direction.

**The frame is therefore not a function of the momentum.** A momentum at rest does not select a frame; every frame is equally available, and the two-term writing is a choice made from outside. This is stronger than the statement that the writing is not unique: the operator has no preferred basis at all, because it has all of them.

The limit is continuous in the element and discontinuous in the frame. As $\vec p\to0$ the element tends to the scalar line and the two eigenvalues coalesce. The eigenbasis does not tend anywhere: on the open stratum it is built from the root $\vec Q/B$, and $B\to0$ makes the root diverge. There is a limit of elements and no limit of bases.

## Peirce Data

### The Corner Form Is One Block

A chosen idempotent gives a diagonal form and a block.

$$
e\tilde Qe=Q_te,\qquad
e\tilde Qf=\vec\Pi_{\mathrm{nil}},\qquad
f\tilde Qe=0,\qquad
f\tilde Qf=Q_tf,\qquad f=e_t-e,
$$

so in the corner coordinates of the pair the element is

$$
\mathsf M_{Q}=\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}=J_2(Q_t).
$$

The $1$ is a normalisation, not an eigenvalue. It is the coefficient of $\vec\Pi_{\mathrm{nil}}$ in the sum $\tilde Q=Q_te+1\cdot\vec\Pi_{\mathrm{nil}}+0\cdot\vec X+Q_tf$, and it can be changed by rescaling the corner generator while the element stays fixed.

The form is invariant and the fixing condition is real. The pair $(e,f)$ and the corner vector $\vec X$ are not functions of $\tilde Q$; the four products above are. Over forty random conjugations by invertibles of norm one, the transported diagonal form closed to $5.1\times10^{-14}$.


### The Centraliser Is the Dual Numbers

On the Jordan part the centraliser is a plane, and it is the dual numbers.

$$
\mathbb{C}[\tilde Q]=\{ae_t+b\vec\Pi_{\mathrm{nil}}\}=\mathbb{C}[\varepsilon]/(\varepsilon^{2}),\qquad
[X,\tilde Q]=0\iff \vec x\times\vec\Pi_{\mathrm{nil}}=0 .
$$

The plane contains two idempotents and no more. From $a^{2}=a$ and $2ab=b$ one gets $(a,b)=(0,0)$ or $(1,0)$. So $0$ and $e_t$ are the only idempotents commuting with $\tilde Q$, and no non-trivial pair summing to $e_t$ is attached to the element.

Over 120 parallel tests the commutator vanished and over 60 non-parallel tests it did not, the vector part of the test element being drawn at random.


### The Element and the Defect

Off the scalar line the element is defective.

$$
\tilde Q=Q_te_t+\vec\Pi_{\mathrm{nil}},\qquad
\vec\Pi_{\mathrm{nil}}^{2}=0,\qquad
\vec\Pi_{\mathrm{nil}}\neq0,\qquad
p_{\tilde Q}(X)=(X-Q_t)^{2}.
$$

The minimal polynomial is the square of a linear factor and the element is not that factor. So the element is a single Jordan block of size two: one eigenvalue, one eigendirection, and no diagonal form.

**The defect is a direction and not a magnitude.** Whether the element is defective depends on one thing only, namely whether $\vec\Pi_{\mathrm{nil}}$ vanishes; the size of $\vec\Pi_{\mathrm{nil}}$ is a datum of the element and not of its type. Two elements with the same scalar part and different defects are different elements of the same spectral type, and the type is decided by a vanishing. A quantity whose type is decided by whether it vanishes is a direction: the algebra distinguishes the line and does not distinguish the points along it.

The defect is not visible to the norm. $N=Q_t^{2}$ does not depend on $\vec\Pi_{\mathrm{nil}}$ at all. An element of the Jordan part and the scalar element with the same scalar part have the same norm, the same eigenvalue, the same inverse's norm, and different minimal polynomials.

### What Commutes With It: the Dual Numbers

The centraliser is the plane spanned by the element and the unit, and it is the dual numbers.

$$
\mathbb{C}[\tilde Q]=\{ae_t+b\vec\Pi_{\mathrm{nil}}\}\cong\mathbb{C}[\varepsilon]/(\varepsilon^{2}),\qquad
\varepsilon^{2}=0 .
$$

The computation is one cross product. For $X=x_0e_t+\vec x$,

$$
[X,\tilde Q]=2\,\vec x\times\vec\Pi_{\mathrm{nil}},
$$

so $X$ commutes with $\tilde Q$ exactly when $\vec x$ is a multiple of $\vec\Pi_{\mathrm{nil}}$. The centraliser is two-dimensional over $\mathbb{C}$ instead of four.

A dual-number algebra has two idempotents. Solving $a^{2}=a$ and $2ab=b$ gives $(0,0)$ and $(1,0)$: the zero and the unit. There is no non-trivial idempotent in the centraliser, so there is no non-trivial corner decomposition attached to the element, and there is no spectral decomposition. This is the failure, stated exactly: the decomposition needs two idempotents that commute with the element, and the supply is exhausted by $0$ and $e_t$.

The nilpotent is carried by the vector part, and the vector part is what the stratum constrains. $\vec\Pi_{\mathrm{nil}}$ is a pure vector with $\vec\Pi_{\mathrm{nil}}^{2}=0$, so it is a nilpotent of index two; its direction is a point of the punctured isotropic cone, which is the second factor of the parameter space in §*Five Descriptions of One Condition*.

### The Corner Form and the Block

A corner decomposition still exists; it is only not attached to the element.

$$
e\tilde Qe=Q_te,\qquad
e\tilde Qf=\vec\Pi_{\mathrm{nil}},\qquad
f\tilde Qe=0,\qquad
f\tilde Qf=Q_tf,
$$

with $e$ an idempotent satisfying $\vec\Pi_{\mathrm{nil}}=e\vec\Pi_{\mathrm{nil}} f$ and $f=e_t-e$. In these coordinates

$$
\mathsf M_{Q}=\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}=J_2(Q_t).
$$

The semisimple part is diagonal and the nilpotent part sits in one mixed corner. Compare the open stratum, where the element is $\operatorname{diag}(\eta_{+},\eta_{-})$ and both mixed corners are filled by the corner nilpotents: here one corner holds the defect and the other holds zero. The asymmetry is the defect.

The block is the same for every admissible choice of $e$. The pair is a representative and the block is the invariant; the only thing the representative moves is the scale of the corner generator, and that is the $1$ in the corner. Over forty random conjugations the four products of the transported pair agreed with the transported defect to $5.1\times10^{-14}$.

The standard representative makes the choice concrete at the particular spatial direction $\vec u_{\mathrm r}=\vec e_z$ — the worked example, since every other non-zero isotropic direction is this one transported by a unit of norm one.

$$
\tilde Q=Q_te_t+(\vec e_x+i\vec e_y),\qquad
e=\frac{1}{2}(e_t+i\vec e_z),\qquad
f=\frac{1}{2}(e_t-i\vec e_z),\qquad
\vec X=\frac{1}{2}(\vec e_x-i\vec e_y),
$$

and the four products close to zero remainder. Every other non-zero isotropic direction is this one transported by a unit of norm one, which is what the conjugation check confirms; the size of $\vec\Pi_{\mathrm{nil}}$ travels with the element and not with the direction.

### The Flag, Not the Basis

What survives when the eigenbasis fails is a flag.

$$
\{0\}\subset\mathbb{C}\vec\Pi_{\mathrm{nil}}\subset\ker L_{\vec\Pi_{\mathrm{nil}}}\subset\mathbb{B},
$$

with $\vec\Pi_{\mathrm{nil}}$ spanning the line and the kernel a plane. The line is invariant under the flow, the plane is invariant, and there is no canonical complement of the line inside the plane.

The flag is the invariant and the splitting of the flag is a choice. A idempotent pair $(e,f)$ chooses a complement of the line, and a change of pair changes the complement; the flag itself does not depend on the choice. This is the exact replacement for the eigenbasis: one nested pair of subspaces instead of four independent eigenvectors.

The reading is that a defective element retains a nested structure and loses an unordered one. An eigenbasis is a set; a flag is a chain. A set can be permuted and a chain cannot, and the loss of the permutation is the loss of the second eigenvalue.

### The Exchange That Has Nothing to Exchange

On the open stratum the element carried an involution of its labelling. Replacing the chosen square root $B$ by $-B$ sent $\vec{Ζ}$ to $-\vec{Ζ}$, exchanged the two idempotents and exchanged the two eigenvalues; the element was unchanged and the two names for its spectrum were swapped.

Here the involution has no fixed content to act on.

$$
B^{2}=0\ \Longrightarrow\ B=0\ \Longrightarrow\
\vec{Ζ}\ \text{is undefined},\qquad
\eta_{+}=\eta_{-}=Q_t .
$$

What survives is the sign of the defect, and the two signs are two elements rather than one element in two names. $Q_t(e_t+\vec\Pi_{\mathrm{nil}})$ and $Q_t(e_t-\vec\Pi_{\mathrm{nil}})$ differ; neither is a relabelling of the other, each has its own adapted pair, and each has the block $J_2(Q_t)$ relative to that pair. So the freedom that the open stratum spent on exchanging two labels is spent here on nothing, and the sign that remains is the sign of a direction on a line.

The reading is that a parity needs two eigenvalues and a direction needs only one. The exchange of labels is a symmetry of a two-term writing; when the writing collapses to one term the symmetry has no object, and the object that replaces it is the sign of the nilpotent, which is a direction on a line and not a permutation of two lines.

### The Two Annihilators

The element is invertible, so neither multiplication has a kernel as an operator on the algebra.

$$
\ker L_{\tilde Q}=\ker R_{\tilde Q}=\{0\},\qquad
\operatorname{rank}L_{\tilde Q}=\operatorname{rank}R_{\tilde Q}=4 .
$$

The defect is in the eigenvalue and not in the invertibility. This is the point that ideal theory cannot see: an ideal-theoretic statement about left multiplication can detect a zero divisor and cannot detect a repeated eigenvalue. On $\Sigma_{10}$ and on $\Sigma_{11}$ alike both multiplications are bijections.

The nilpotent part, by contrast, does have a kernel.

$$
\ker L_{\vec\Pi_{\mathrm{nil}}}=\{X:\vec\Pi_{\mathrm{nil}} X=0\},\qquad
\dim_{\mathbb{C}}\ker L_{\vec\Pi_{\mathrm{nil}}}=2,\qquad
L_{\vec\Pi_{\mathrm{nil}}}^{2}=0,
$$

and the same holds on the right. So $L_{\tilde Q}=Q_t\mathrm{id}+L_{\vec\Pi_{\mathrm{nil}}}$ is a scalar plus a square-zero map of rank two: one eigenvalue, four-dimensional space, two Jordan blocks of size two.

### No Joint Eigenbasis

The eigenbasis of the open stratum is a joint eigenbasis of the two one-sided actions, and it is exactly what fails here.

$$
L_{\tilde Q}\big|_{\text{basis}}=\operatorname{diag}(\eta_{+},\eta_{+},\eta_{-},\eta_{-}),\qquad
R_{\tilde Q}\big|_{\text{basis}}=\operatorname{diag}(\eta_{+},\eta_{-},\eta_{+},\eta_{-}).
$$

On the Jordan part the eigenvalue is one number, so both operators are $Q_t$ on their common eigenspace, and that common eigenspace is one line:

$$
\dim_{\mathbb{C}}\bigl(\ker(L_{\vec\Pi_{\mathrm{nil}}})\cap\ker(R_{\vec\Pi_{\mathrm{nil}}})\bigr)=1,
\qquad
\ker L_{\vec\Pi_{\mathrm{nil}}}\cap\ker R_{\vec\Pi_{\mathrm{nil}}}=\mathbb{C}\vec\Pi_{\mathrm{nil}} .
$$

A basis of four joint eigenvectors does not exist, because there is one joint eigenvector. The eigenspaces have dimension two each and their intersection has dimension one; four independent vectors cannot be found in a plane, and the joint condition cuts the plane to a line. The numerical check gives the two dimensions as $2$ and $2$ and the intersection as $1$.

The reading is precise: the two-sided structure is a spectrum with a frame, and the frame is the part that a joint basis expresses. When the two eigenvalues separate, left multiplication carries both and right multiplication carries one on each ideal, and a basis exhibits both at once. When they coincide, the two readings of the basis agree on one line and disagree elsewhere, and no basis exhibits both.

## Multiplication and Inversion

### The Powers, the Inverse and the Flow

The power is a two-term formula with a coefficient that counts.

$$
\tilde Q^{n}=Q_t^{n}e_t+nQ_t^{n-1}\vec\Pi_{\mathrm{nil}},\qquad
\tilde Q^{-1}=\frac{1}{Q_t}e_t-\frac{1}{Q_t^{2}}\vec\Pi_{\mathrm{nil}} .
$$

The inverse stays in the stratum and the power stays in the stratum. The inverse has the same nilpotent direction and the reciprocal scalar part; the $n$-th power has the same direction and coefficient $n$. Checked to $8.0\times10^{-14}$ at $n=10$ for the power and to $5.6\times10^{-17}$ for the inverse.

The flow stays and the product leaves. The exponential is the truncated kernel

$$
e^{\theta\tilde Q}=e^{\theta Q_t}\left(e_t+\theta\vec\Pi_{\mathrm{nil}}\right),
$$

which is in the stratum for every $\theta$; but a product of two elements of the Jordan part with different nilpotent directions is generically in $\Sigma_{11}$.


### The Ladder in the Power

The powers are polynomial in the power and linear in the defect.

$$
\tilde Q^{n}=Q_t^{n}e_t+nQ_t^{n-1}\vec\Pi_{\mathrm{nil}},\qquad n\ge1 .
$$

The coefficient $n$ is the rung index and not an eigenvalue. It counts how many times the defect has been applied, and it is the same $n$ that appears in a Jordan chain. Checked at $n=2,3,4,7,10$; the error at $n=10$ was $8.0\times10^{-14}$.

Squaring keeps the stratum and doubles the coefficient.

$$
\tilde Q^{2}=Q_t^{2}e_t+2Q_t\vec\Pi_{\mathrm{nil}},\qquad
B^{2}(\tilde Q^{2})=0,\qquad
N(\tilde Q^{2})=Q_t^{4}=N(\tilde Q)^{2}.
$$

The stratum is closed under powers and under the flow, and it is not closed under products. The powers of an element keep its nilpotent direction; a product of two elements with different directions does not.

### The Inverse and the Double Pole

The inverse is a two-term formula with a second-order coefficient.

$$
\tilde Q^{-1}=Q_t^{-1}e_t-Q_t^{-2}\vec\Pi_{\mathrm{nil}} .
$$

The two terms have different orders in the scalar part. The diagonal term is of order $Q_t^{-1}$ and the nilpotent term of order $Q_t^{-2}$, so as a function of the scalar part the inverse has a double pole at $Q_t=0$, and the residue of the second-order term is the defect itself.

The inverse is in the stratum and it is checked.

$$
B^{2}(\tilde Q^{-1})=0,\qquad
N(\tilde Q^{-1})=Q_t^{-2}=N(\tilde Q)^{-1},
$$

with $\lvert B^{2}(\tilde Q^{-1})\rvert<3\times10^{-17}$, $\lvert N(\tilde Q^{-1})N(\tilde Q)-1\rvert=2.2\times10^{-16}$, and the formula agreeing with the computed inverse to $1.1\times10^{-16}$.

**A single pole is what a projector gives and a double pole is what a defect gives.** That sentence is the whole of §*I.10.af — The Double Pole Is the Defective Response* below, and it is the reason the inverse is stated here rather than with the powers.

### Squaring and Products

Two elements with the same nilpotent direction multiply inside the stratum.

$$
(Q_te_t+\vec\Pi_{\mathrm{nil}})(Q'_te_t+\vec\Pi_{\mathrm{nil}})=QQ'_te_t+(Q_t+Q'_t)\vec\Pi_{\mathrm{nil}} .
$$

Two elements with different directions do not.

$$
\Sigma_{10}\cdot\Sigma_{10}\subseteq\Sigma_{10}\cup\Sigma_{11},
$$

and both alternatives occur. Over 500 random pairs of Jordan elements with independently drawn isotropic directions, 480 left the stratum and landed in $\Sigma_{11}$; over 200 pairs sharing a direction, none left. A pair sharing a direction produces the scalar line exactly when $Q_t+Q'_t=0$, which is the case in which the coefficient of the defect vanishes.

$$
\tilde Q_2=e_t+\vec e_x+i\vec e_y,\qquad
\tilde Q=e_t+i\vec e_x+\vec e_y,\qquad
\tilde Q_2\tilde Q=(1-2i)e_t+(1+i)\vec e_x+(1+i)\vec e_y+2\vec e_z,
$$

with $B^{2}(\tilde Q_2)=B^{2}(\tilde Q)=0$, $N(\tilde Q_2)=N(\tilde Q)=1$, and $B^{2}(\tilde Q_2\tilde Q)=4+4i$, $N=1$. Both factors are defective, their product is invertible with two distinct eigenvalues, and the norm is preserved throughout — the product never approaches the null cone.

### Relation to the Two Cones Stays and the Product Leaves

The exponential of an element of the stratum is in the stratum for every parameter.

$$
e^{\theta\tilde Q}=e^{\theta Q_t}\left(e_t+\theta\vec\Pi_{\mathrm{nil}}\right),\qquad
B^{2}\bigl(e^{\theta\tilde Q}\bigr)=0,\qquad
N\bigl(e^{\theta\tilde Q}\bigr)=e^{2\theta Q_t}\neq0 .
$$

At $\theta=0.3$, $1$, $5$ the computed norm was $2.181472$, $13.463738$ and $442413.392$, and each equalled $e^{2\theta Q_t}$ to the printed digits, with $B^{2}$ at machine zero throughout.

So the stratum is flow-invariant and not product-invariant. A one-parameter group generated by a member stays inside; two different members composed do not. The distinction is the difference between iterating one defect and composing two.

## Relation to the Two Cones

### The Truncated Exponential

There is no root on the stratum, and the exponential says so.

$$
e^{\theta\tilde Q}=e^{\theta Q_t}\left(e_t+\theta\vec\Pi_{\mathrm{nil}}\right)
=e^{\theta Q_t}e_t+\theta e^{\theta Q_t}\vec\Pi_{\mathrm{nil}} .
$$

The kernel is not oscillatory. On the open stratum the root $\vec U=\vec Q/B$ exists and the exponential is a rotation by the angle $B\theta$ about that axis. Here $B=0$, the root is undefined, the axis is undefined, and the second term grows linearly in $\theta$ instead of turning.

The two terms are a rate and a shear. The first term is the scalar part transported; the second is the defect transported and multiplied by the elapsed parameter. There is no frequency, because there is no second eigenvalue to differ from the first and produce one.

The Fourier reading degenerates with the root. A Fourier basis attached to an element is a basis of eigenvectors of $L_{\tilde Q}$ with oscillatory characters. There is no such basis here, so the transform exists and its characters do not oscillate in the defective direction.

### The Hermitian Norm Is Polynomial

**The Hermitian norm of the flow is quadratic in the parameter.**

$$
\bigl\langle e^{\theta\tilde Q}\bigr\rangle_{*}
=\lvert e^{\theta Q_t}\rvert^{2}\left(1+\lvert\theta\rvert^{2}\lVert\vec\Pi_{\mathrm{nil}}\rVert^{2}\right),
\qquad
\lVert\vec\Pi_{\mathrm{nil}}\rVert^{2}=\sum_{\imath\in\{x,y,z\}}\lvert\Pi_{\mathrm{nil},k}\rvert^{2}\ge0 .
$$

The parenthesis is exact and its form is the statement. With $Q_t=2i$ and $\vec\Pi_{\mathrm{nil}}=\vec e_x+i\vec e_y$, so that $\lVert\vec\Pi_{\mathrm{nil}}\rVert^{2}=2$, the computed values at $\theta=0.5,1,2,4,8$ were $1.5$, $3$, $9$, $33$, $129$, and the formula $1+2\theta^{2}$ reproduces each of them exactly. For a complex scalar part the same parenthesis multiplies $\lvert e^{\theta Q_t}\rvert^{2}$, and the agreement held to $10^{-13}$ at $\theta=8$ where the norm is $1.4\times10^{11}$.

The growth is polynomial, and it is polynomial even when the scalar part is imaginary. For $Q_t=2i$ the first factor is a pure phase of modulus one and the norm still grows as $1+2\theta^{2}$: the defect alone is a source of growth, and it needs no real part and no non-normality.

On a material element the growth cannot occur. A material element has $B^{2}=\lvert\vec p\rvert^{2}$, which is zero only at $\vec p=0$, and there $\vec\Pi_{\mathrm{nil}}=0$ and the parenthesis is $1$. So the polynomial growth is a property of complexified elements only.

### Two Sources of Non-Unitarity

The open stratum and this one fail unitarity for different reasons.

| stratum | source of growth | form of the growth |
| --- | --- | --- |
| $\Sigma_{11}$, complex eigenvalue | non-normality, $\lVert\vec U\rVert^{2}>1$ | exponential in the parameter |
| $\Sigma_{10}$, Jordan part | defect, $\vec\Pi_{\mathrm{nil}}\neq0$ | polynomial, quadratic in the parameter |

The first is a tilted axis and the second is a coalesced one. On the open stratum the growth comes from the axis of the element not being aligned with its Hermitian adjoint's; the exponent is $\lVert\vec U\rVert^{2}$ and it is strictly greater than one. Here the axis does not exist and the growth comes from a term that is linear in the parameter, so the norm is a polynomial of degree two in $\theta$ and never exponential.

A reader who knows only the first kind will misread the second. A growing norm is usually taken as evidence of a complex eigenvalue; on the Jordan part the eigenvalue may be pure imaginary and the norm still grows. What distinguishes the two is the shape of the growth in the parameter, not its presence.

## The Polar Word and the Missing Eigenbasis

The stratum has the polar word and lacks the eigenbasis.

$$
\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\tilde Q_1,\qquad
\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt{N}\neq0,\qquad
N(\tilde Q_1)=1,
$$

so the modulus exists and the word continues into a phase, a Hermitian factor and a real rotor, exactly as on the open stratum.

What fails is the spectral word.

| description | $\Sigma_{11}$, apotent | $\Sigma_{10}$, scaled unipotent | $\Sigma_{01}$, scaled idempotent |
| --- | --- | --- | --- |
| modulus $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt N$ | exists | exists | does not exist |
| two-term spectral writing | unique | one term, non-unique refinement; none on the Jordan part | unique, with a zero coefficient |
| eigenbasis | exists | does not exist | exists |
| canonical corner decomposition attached to $\tilde Q$ | exists | does not exist off the scalar line | exists |

**The two mixed strata are the two ways for a description to fail, and they fail in opposite descriptions.** The massless stratum has the eigenbasis and not the modulus; this stratum has the modulus and not the eigenbasis. Neither failure is a subset of the other, which is the independence of the two predicates at the level of the descriptions rather than at the level of the element.

So the stratum is the boundary of the two-mode picture in exactly one respect and not in another. It is where the two-term writing loses its uniqueness and then its existence; it is not where the algebra stops being decomposable, because the polar word survives intact.

## The Two Regimes

$\Sigma_{10}$ has two regimes: the scalar line $\tilde Q=q_t e_t$, spectrally the repeated real eigenvalue, and the non-scalar Jordan part, where $B^2=0$ and the element is unipotent up to scale. The material slice meets only the scalar line.

## Comparison with the Other Three Sectors

$\Sigma_{10}$ has real dimension $6$, against $8$ for $\Sigma_{11}$ and $4$ for $\Sigma_{00}$. It shares with $\Sigma_{11}$ the non-vanishing of $N$ and with $\Sigma_{00}$ the spectral degeneracy; it is the only sector on which the spectral decomposition exists while the polar word fails.

## Consequences

An element of $\Sigma_{10}$ is invertible with a single repeated non-zero eigenvalue; it has no eigenbasis in the generic case, its powers grow polynomially, and its inverse exists by the truncated geometric series.

## The Generators, the Eigenvalues, and the Element

The operators on the sector are the scalar generators plus the nilpotent Jordan part; the eigenvalues are the repeated scalar, and the Jordan coefficient is the second datum of the element.

## The Hermitian Sector

In $\mathbb{B}_{\Psi}$ the element has the form

$$
\tilde Q=q_t e_t+i\vec q,\qquad q_t\in\mathbb{R},\quad \vec q\in\mathbb{R}^3,
$$

so $B^2=-|\vec q|^2$ and $N=q_t^2-|\vec q|^2$. The conditions $B^2=0$ and $N\neq0$ give $\vec q=0$ and $q_t\neq0$. Hence

$$
\Sigma_{10}\cap\mathbb{B}_{\Psi}=\mathbb{R}^{\times}e_t.
$$

A parametrisation is

$$
\tilde Q=q_t e_t,\qquad q_t\in\mathbb{R}^{\times}.
$$

The unipotent shape is $u=e_t$, the coefficient is $Q_t=q_t$, the spectrum is the repeated real eigenvalue $\{q_t\}$, and $N=q_t^2>0$.

Multiplication by $i$ gives $q_t e_t\mapsto i q_t e_t$. Since

$$
N(i\tilde Q)=-N(\tilde Q),\qquad B^2(i\tilde Q)=-B^2(\tilde Q),
$$

the vanishing and non-vanishing of both invariants is unchanged. Multiplication by $i$ therefore preserves $\Sigma_{10}$ as a set and swaps its Hermitian and anti-Hermitian halves; it does not permute the four sectors. The inverse move is multiplication by $-i$, since $i^2=-1$.

## The Anti-Hermitian Sector

In $\mathbb{B}_{\Phi}$ the element has the form

$$
\tilde Q=i r_t e_t+\vec r,\qquad r_t\in\mathbb{R},\quad \vec r\in\mathbb{R}^3,
$$

so $B^2=|\vec r|^2$ and $N=|\vec r|^2-r_t^2$. The conditions $B^2=0$ and $N\neq0$ give $\vec r=0$ and $r_t\neq0$. Hence

$$
\Sigma_{10}\cap\mathbb{B}_{\Phi}=i\mathbb{R}^{\times}e_t.
$$

A parametrisation is

$$
\tilde Q=i r_t e_t,\qquad r_t\in\mathbb{R}^{\times}.
$$

The unipotent shape is $u=e_t$, the coefficient is $Q_t=ir_t$, the spectrum is the repeated eigenvalue $\{ir_t\}$, and $N=-r_t^2<0$. Multiplication by $-i$ returns $i r_t e_t\mapsto r_t e_t$.

The two identities $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$ again show that the sector is preserved and its two halves are swapped, not that the four sectors are permuted. The inverse move is multiplication by $-i$, since $i^2=-1$.

The non-scalar Jordan part of the sector has $\vec Q\neq0$ and $B^2=0$; it needs at least one real and one imaginary vector component and is therefore not in either pure sector. The two pure intersections are the real and imaginary punctured scalar axes; the remaining points of the scalar line $\mathbb{C}^{\times}e_t$, with both a real and an imaginary scalar part, are mixed.


## The Material Slice

### The Material Slice Is a Line

The real slice meets the stratum on the scalar line only.

$$
\Sigma_{10}\cap\mathbb{B}_{\Phi}=\left\{i\,q'_te_t\ :\ q'_t\in\mathbb{R}^{\times}\right\},
\qquad
B^{2}=\lvert\vec p\rvert^{2}\ \text{on the real slice}.
$$

The reason is a sign. The vector square on a real vector part is a sum of three real squares, so it is a definite form, and a definite form has no non-zero isotropic vector. The Jordan part needs a complex isotropic vector, and no real momentum is one.

Over 2000 random real momenta no element had $B^{2}=0$ other than those with $\vec p=0$, which the sample did not contain.


### The Vector Square Is Definite on Real Vectors

On the material sector the vector square is a sum of three real squares.

$$
\tilde P_\Phi=iE e_t+\vec p_\Phi,\qquad
E\in\mathbb{R},\ \vec p_\Phi\in\mathbb{R}^{3},\qquad
B^{2}=\lvert\vec p_\Phi\rvert^{2}\ge0 .
$$

A definite form has no non-zero isotropic vector. So $B^{2}=0$ forces $\vec p=0$, and the intersection of the stratum with the material sector is

$$
\Sigma_{10}\cap\mathbb{B}_{\Phi}=\{i\,q'_te_t\ :\ q'_t\in\mathbb{R}^{\times}\},
$$

of real dimension one inside a stratum of real dimension six.

The mass shell meets it in two points.

$$
N=-m^{2}\ \Longrightarrow\ Q_t^{2}=-m^{2}\ \Longrightarrow\ Q_t=\pm i\,m,
$$

so the timelike mass shell touches the stratum at $\pm im\,e_t$: the positive-energy and negative-energy rest frames, and nothing else.

The stratum loses five of its six real dimensions when the element is required to be material. Four of them are the direction of the isotropic vector, which has no real representative, and one is the phase of the scalar part, which is fixed to the two mass-shell points.

### The Rest Frame Is the Vertex of the Mass Shell

The timelike branch of the open stratum is a hyperboloid and its vertex is on this stratum.

$$
\overline{\bigl\{\tilde P_\Phi\in\Sigma_{11}:\ \lvert\vec p_\Phi\rvert<\lvert E\rvert\bigr\}}\cap\Sigma_{10}
=\bigl\{\pm im\,e_t\bigr\}.
$$

The boost that removes the motion lands exactly here. On the open stratum the rapidity $\theta_{\mathrm{rap}}=\operatorname{artanh}(\lvert\vec p\rvert/E)$ is the unique parameter at which the vector part vanishes; the element it produces is $ime_t$, which is a point of this stratum. So the rest frame is not a separate object: it is the endpoint of the boost, and the boost is a path in the algebra that leaves the open stratum at exactly one parameter value.

The vertex is fixed by every rotation and reached by exactly one boost from every timelike momentum. Rotations act on the vector part, which is zero, so they fix the whole line. A boost carries a timelike momentum into the line at the single rapidity $\theta_{\mathrm{rap}}$ and out of it at every other value. So the material part of the stratum is at once the fixed set of the rotation group and the endpoint of the boost orbit of every timelike momentum.

### Why the Exceptional Point Needs a Complex Momentum

The Jordan part has no real representative, and the reason is the isotropy condition.

$$
\vec\Pi_{\mathrm{nil}}^{2}=0,\qquad \vec\Pi_{\mathrm{nil}}\neq0,\qquad
\vec\Pi_{\mathrm{nil}}=\vec p\ \text{real}\ \Longrightarrow\ \lvert\vec p\rvert^{2}=0\ \Longrightarrow\ \vec p=0 .
$$

**So a defective element is a complexified momentum whose spatial part is non-zero and has vanishing square.** In the four-momentum chart that is a momentum whose spatial square vanishes while the spatial vector does not: the mass-shell equation, solved off the real slice.

What that means physically is stated in §*The Limits* and not here. The algebraic statement is exact: the exceptional point is reached by complexifying the momentum and not by boosting a real one. A real momentum is a point of the open stratum or of the rest line, and never of the Jordan part.

The consequence for the reader is a discipline. Any physics that is claimed to sit on the Jordan part must exhibit a complex momentum, a complex wave vector or a complex parameter; a construction that keeps every quantity real cannot land here, however it is tuned. That is a theorem about the algebra and not a hypothesis about the world.

## The Informational Slice

In $\mathbb{B}_{\Psi}$ the element is $\tilde Q=q_t e_t$, $q_t\in\mathbb{R}^{\times}$: the informational slice meets $\Sigma_{10}$ along the real scalar line only. The spectrum is the repeated real eigenvalue $\{q_t\}$, $N=q_t^2>0$ and $B^2=0$: the informational reading is the scalar clock, a state with one eigenvalue and no second mode. No non-scalar Jordan part lies in the Hermitian slice; it needs both a real and an imaginary vector component and is mixed.

Multiplication by $i$ gives $i q_t e_t\in\mathbb{B}_{\Phi}$, with $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$, so the sector is preserved and the halves are exchanged.

## The Reach of the Three Carriers

The three carriers meet the stratum in three different ways.

| carrier | dimension | invariant on it | intersection with $\Sigma_{10}$ |
| --- | --- | --- | --- |
| the centre $\mathbb{C}e_t$ | $2$ real | $B^{2}=0$ everywhere, $N=Q_t^{2}$ | the whole punctured line $\mathbb{C}^{\times}e_t$ |
| the ideals $S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm}$ | $4$ real | $N=0$ everywhere | empty |
| the material sector $\mathbb{B}_{\Phi}$ | $4$ real | both vary | the real line $\{i\,q'_te_t\}$ |

The centre is the semisimple face and not a part of it. The identification is exact in both directions, and it is the only one of the three intersections that is a whole carrier.

**The ideals are empty, and the reason is the norm.** Every member of $S_\pm$ has $N=0$, and the stratum requires $N\neq0$; the norm is multiplicative and vanishes on every member, so no product or sum inside the carrier repairs it. So no value of a spinor is at rest: a massive spinor at rest has a rest frame, and the frame belongs to the sum $S_++S_-=\mathbb{B}$ and to neither summand.

The material sector contributes one real line out of six real dimensions. The rest frame is a line in the material sector, and the exceptional point is not in the material sector at all. This is the sharpest form of the split in §*The Two Regimes*: the two faces of the stratum are separated by the predicate *material*, which is not one of the two predicates that cut the algebra.

## The Interpretations

### I.10.y — The Two Frequencies Coincide: the Beat Stops and the Rate Remains

Read: the spectrum $\{Q_t\}$ of multiplicity two, against the pair $\{\eta_{+},\eta_{-}\}$ of the open stratum.

A beat needs two frequencies and a rate needs one. On the open stratum the two eigenvalues differ by $2iB$, and their difference is the frequency of the interference between the two modes. Here $B=0$, the difference vanishes, and the beat period is infinite. What remains is the common value $Q_t$, which is the frequency of the global phase.

The reading is that the stratum is one clock and not two. A single element generating a one-parameter group has one rate; two modes with different rates produce a modulation and one mode does not. The algebra states the difference as a vanishing of $B^{2}$ and not as a vanishing of $N$, so the clock survives and the modulation does not.

The material case makes the reading exact. At rest the two light-cone frequencies are equal to $m$, and their difference — which is proportional to the momentum — is zero. The beat stops because the momentum stops, and the rate continues because the mass does not.

The boundary. The identification uses the material chart for the frequency reading. In the full algebra $Q_t$ is a complex number with no frequency reading.

### I.10.z — The Rest Frame Is a Scalar Operator: the Frame Is Not a Function of the Momentum

Read: $L_{\tilde P_\Phi}=im\,\mathrm{id}$ with a four-dimensional eigenspace.

A rest momentum does not select a frame. The operator is a scalar, so every basis diagonalises it, and the eigenbasis is not a datum of the momentum but a choice made from outside. A motion selects a direction; rest does not.

The reading is stronger than the non-uniqueness of the two-term writing and it implies it. If the operator is a scalar then every pair of complementary idempotents gives the same element, because both coefficients are the same number. So the non-uniqueness is a corollary, and the scalar operator is the cause.

Read forwards, the same statement is about rotations and boosts. A rotation acts on the vector part and a boost moves it; at rest there is no vector part, so every rotation fixes the element and no rotation is distinguished, while a boost leaves the line at every non-zero rapidity. The rest frame is the only material momentum on which the rotation group acts trivially.

The boundary. The reading is of the element and not of a state. A state at rest still has a spin label; the algebra's rest frames form a line, and a spin label is a datum of the module and not of the algebra.

### I.10.aa — The Rest Frame Is the Centre of the Algebra

Read: $\Sigma_{10}\cap\mathbb{B}_{C}=\mathbb{B}_{C}\setminus\{0\}$, with the identification exact in both directions.

The semisimple face of the stratum is a carrier and not a slice. So the rest frame is a property of the algebra's centre, and the centre's defining property is that it commutes with everything. An element that commutes with everything acts as one number on every module and multiplies every component of a state by the same factor.

The reading is that rest is a global phase and a scale, and that both are unobservable in a single element. The scale is $m$; the phase is the causal label; a uniform phase on a state module is not observable on a ray. So the content of a rest frame is the mass and the sign of the energy, and nothing else.

The centre also collects the whole singular locus of the spectral cone. The vertex of the cone is where the two eigenvalues meet and where the gradient of $B^{2}$ vanishes; that vertex is this carrier. So the stratum's only singularity and its semisimple face are the same set, which is why the split into two regimes is geometric and not arithmetic.

The boundary. *Rest frame* names a point of the centre only after the material chart identifies $Q_t$ with $im$; off the two real lines of the centre the element has a complex scalar part and no mass.

### I.10.ab — One Mode Is Not Two Particles of Equal Mass

Read: a repeated eigenvalue $Q_t$ of multiplicity two, with one eigendirection on the Jordan part.

Counting eigenvalues counts modes of one element. On the open stratum the two eigenvalues are two null components of one element and not two objects; here there is one eigenvalue and one mode, and a count of two would require two independent data.

The algebraic test is the number of coefficients, not the multiplicity of the root. The open stratum has two coefficients, tied by the trace and the norm; the scalar line has a one-term writing with a non-unique refinement; the Jordan part has none. Multiplicity counts the root, not the writing.

The reading is a warning about a common inference. A degenerate spectrum looks like two states at the same energy, and the algebra says the opposite: one state, one direction, and a defect. A degeneracy of eigenvalues in this algebra is a coalescence of eigendirections, and the number of eigendirections has gone down while the number of eigenvalues stayed at one.

The boundary. The statement is about the element. A module can carry a two-dimensional degenerate subspace; the algebra constrains the operator and not the dimension of a state space.

### I.10.ac — The Exceptional Point Is Where the Eigenbasis Disappears

Read: $\vec\Pi_{\mathrm{nil}}^{2}=0$, $\vec\Pi_{\mathrm{nil}}\neq0$, and the eigenspaces $\ker L_{\vec\Pi_{\mathrm{nil}}}$ of dimension two with a one-dimensional intersection.

The minimal polynomial is a square; the centraliser is the dual numbers; the two eigenspaces of the one-sided actions have dimension two each and intersect in one line; the diagonal matrix is a single block.

The operational mark is the splitting law.

$$
\Delta_\Phi=\eta_{+}-\eta_{-}=2i\sqrt{B^{2}},\qquad
B^{2}(\tilde Q+\varepsilon\tilde X)=2\varepsilon\,\tilde X\cdot\vec\Pi_{\mathrm{nil}}+\varepsilon^{2}B^{2}(\tilde X),
$$

where $\tilde X\cdot\vec\Pi_{\mathrm{nil}}=\sum_{\imath\in\{x,y,z\}}X_{\imath}\Pi_{\mathrm{nil},k}$ is the bilinear form. So the splitting is the square root of a linear function of the parameter, and it is linear only for a perturbation with $\tilde X\cdot\vec\Pi_{\mathrm{nil}}=0$, that is one tangent to the isotropic cone. Computed on $\tilde Q=1.3e_t+\vec e_x+i\vec e_y$: the generic perturbation $\varepsilon\vec e_x$ gave splittings $2.836\times10^{-1}$, $2.828\times10^{-2}$, $2.828\times10^{-3}$ at $\varepsilon=10^{-2},10^{-4},10^{-6}$, against the predicted $2\sqrt{2\varepsilon+\varepsilon^{2}}$; the tangential perturbation $\varepsilon\vec e_z$ gave $2.000\times10^{-2}$, $2.000\times10^{-4}$, $2.000\times10^{-6}$, against $2\varepsilon$.

The reading is that the exceptional point is a property of the spectrum and not of the size of anything. The square-root law is a consequence of the eigenvalue map being a square root of $B^{2}$, and it is the same statement as the loss of the eigenbasis. A quantity that responds to the square root of a perturbation is responding to a defect.

The boundary. The reading identifies a defective element with the object usually called an exceptional point. It is not a claim that a physical Hamiltonian is defective; it is a claim about what defectiveness costs structurally.

### I.10.ad — The Defect Is a Shear, and the Unipotent Is a Null Rotation

Read: $\tilde Q=Q_t(e_t+\vec\Pi_{\mathrm{nil}}/Q_t)$ with $(\vec\Pi_{\mathrm{nil}}/Q_t)^{2}=0$.

The element is a scale times a unipotent. The unipotent preserves the flag and moves along it: it fixes the line $\mathbb{C}\vec\Pi_{\mathrm{nil}}$ and the plane containing it, and it translates inside the plane. That is a null rotation and not a rotation.

The reading is a rate with a shear. A rotation has an axis and an angle; a null rotation has a flag and a magnitude of translation. So a defective element does not say *turn this much about that direction*; it says *push along this direction, and preserve the direction while pushing*.

The exponential shows the shear directly. $e^{\theta\tilde Q}=e^{\theta Q_t}(e_t+\theta\vec\Pi_{\mathrm{nil}})$: the scalar part is transported and the defect is transported and displaced by $\theta$. There is no angle anywhere in the formula, and the displacement is unbounded.

The boundary. The word *shear* is a reading of the unipotent factor. No metric is used, and no deformation of a material body is implied.

### I.10.ae — The Repeated Eigenvalue Is the Critical Damping

Read: $e^{\theta\tilde Q}=e^{\theta Q_t}(e_t+\theta\vec\Pi_{\mathrm{nil}})$, a rate times a factor linear in the parameter.

The form $(a+b\theta)e^{\digamma_{\mathrm{prm}}\theta}$ is the solution of a critically damped equation. A second-order linear equation with a repeated characteristic root produces exactly this: an exponential multiplied by a linear function, and the linear term is what distinguishes the critical case from the underdamped and overdamped ones.

The algebra produces the form and not the equation. What the stratum supplies is that the generator has a repeated eigenvalue and a nilpotent part; the form of the exponential follows from that and from nothing else. So a generator in this stratum produces the critical form by construction, and the coefficient of the linear term is the defect.

The reading is that criticality is a spectral type and not a tuning. The usual statement is that critical damping is one value of a parameter. Here it is a stratum: an open set of elements has a repeated eigenvalue and a defect, and the whole set has the same response form. A parameter tuned to criticality lands in a stratum with real dimension six, not on a point.

The boundary. The reading is of the form of the exponential. It supplies no equation of motion, no inertia, no damping constant and no identification of the parameter with time.

### I.10.af — The Double Pole Is the Defective Response

Read: $\tilde Q^{-1}=Q_t^{-1}e_t-Q_t^{-2}\vec\Pi_{\mathrm{nil}}$.

The two orders are the two halves of the element. The scalar part inverts to first order and the defect to second; as a function of the scalar part the inverse has a double pole, and the coefficient of the second-order term is the defect itself.

The reading is that a resolvent inherits the defect. In a response function the pole structure is the spectrum: a simple pole belongs to a mode and its residue is a projector; a double pole belongs to a defective mode and its residue is a projector plus a nilpotent. So the defect is visible in the derivative of the response and invisible in its value.

The same statement is the powers formula read backwards. $\tilde Q^{n}$ carries the coefficient $n$, so a sum over $n$ of $\tilde Q^{n}$ produces a term with a factor linear in the summation index, and the linear factor is the double pole in the transformed variable.

The boundary. The reading is algebraic. It says what the pole structure of a rational function of a defective element is, and it does not assert that a physical propagator is such a function.

### I.10.ag — Growth Without a Real Part: the Defect Is a Second Source of Non-Unitarity

Read: $\langle e^{\theta\tilde Q}\rangle_{*}=\lvert e^{\theta Q_t}\rvert^{2}(1+\lvert\theta\rvert^{2}\lVert\vec\Pi_{\mathrm{nil}}\rVert^{2})$.

Two strata, two mechanisms, two shapes. On $\Sigma_{11}$ the growth is exponential in the parameter, and its rate is set by the misalignment of the axis with its Hermitian adjoint, measured by $\lVert\vec U\rVert^{2}>1$. On $\Sigma_{10}$ the growth is $1+\lvert\theta\rvert^{2}\lVert\vec\Pi_{\mathrm{nil}}\rVert^{2}$, quadratic, with no exponential in it anywhere.

The first is a tilted axis and the second is a coalesced one. On the open stratum the growth is exponential in the parameter and its rate is set by the misalignment of the axis and its Hermitian adjoint; here there is no axis, the growth is quadratic, and its rate is set by the size of the defect.

**The reading is that a norm that grows is not evidence of a complex eigenvalue.** The measured sequence $1.5,3,9,33,129$ at $\theta=0.5,1,2,4,8$ for a purely imaginary scalar part has no exponential in it at all, and a reader who interprets growth as amplification by a complex rate would misread every term of it.

On matter the mechanism is absent. A material element has $B^{2}=\lvert\vec p\rvert^{2}>0$ unless it is at rest, and at rest the defect is zero, so the parenthesis is one and the flow is unitary. The polynomial growth belongs to complexified elements.

The boundary. The Hermitian norm is a norm on the algebra and not a probability. The reading is about the size of a flow on the algebra and says nothing about the size of a state.

### I.10.ah — The Defect Is a Direction and Not a Charge

Read: $480$ of $500$ random pairs leave the stratum; $200$ of $200$ pairs sharing a direction stay; the flow of any member stays.

The defect is carried by a line and composition does not add lines. Two elements with the same nilpotent direction compose inside the stratum; two with different directions compose into a generic element. So the defect is not a quantity that is conserved by multiplication: it is a direction, and two directions either agree or they do not.

The reading is that defect is not additive and not conserved. A charge would be a number attached to an element and added under composition; there is no such number here, because $B^{2}=0$ on every member and the norm does not see the defect at all. What is preserved is the direction under powers and under the flow, and nothing under products.

The consequence is that two defects can cancel. Two defective elements with different directions produce an element with two distinct eigenvalues: the two defects have cancelled and the pair is generic. Nothing in the algebra counts how many defective factors entered.

The boundary. The reading is about the composition of elements. It does not say that a physical exceptional point cannot be counted, only that the algebra supplies no count.

## The Limits

The rest-frame reading needs the material chart. *Rest frame* is the name of a four-momentum with vanishing spatial part, and a four-momentum is a point of the material sector. In the full algebra the scalar line is the centre minus the origin, and calling it a rest frame is an identification.

The exceptional-point reading is conditional on the operator reading. It says what happens to $L_{\tilde Q}$ and $R_{\tilde Q}$ when the eigenvalues coalesce. It is not a claim that a physical generator is defective, and it supplies no perturbation theory beyond the splitting law.

The Jordan part is not material. A real four-momentum with $B^{2}=0$ has $\vec p=0$ and lies on the scalar line; the Jordan part needs a complex isotropic spatial vector. So the exceptional point is a complexified regime, and a construction that keeps every quantity real cannot reach it.

The repeated eigenvalue is not a degeneracy of a state space. A repeated eigenvalue is one element with one eigenvalue and, off the scalar line, one eigendirection. It says nothing about the dimension of a module or about how many states share an energy.

The growth is not amplification of a signal. The Hermitian norm is a norm on the algebra. Its polynomial growth is a statement about the size of the flow of one element, and it is not a statement about the growth of a probability, an amplitude or an instability.

**The identity is in the stratum, so the stratum is not the locus of the defective.** The element that does nothing has a repeated eigenvalue, no defect, and sits in this stratum. Any reading of *degenerate* as *pathological* is refuted by $e_t$.

No dynamics is supplied. The entry describes one element at an instant, the two operators attached to it, its inverse, its powers and its flow. It gives no evolution equation, no rate and no count.

The numerical checks are checks of identities, not of the reading. Every identity above was verified on at most a few hundred elements; the readings are arguments from the identities and stand or fall with them.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the rest frame's own time direction, and the projection read is the value the exceptional point pairs.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},\pm}=\tfrac12(i\vec u_{\mathrm r1}\mp\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},\pm}^{2}=0$ and $\vec\Pi_{\mathrm{nil},\pm}\vec\Pi_{\mathrm{nil},\mp}=\tilde\Pi_{\mathrm{id},\pm}$, and $\{\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}\}=\tilde\Pi_{\mathrm{id},+}+\tilde\Pi_{\mathrm{id},-}=e_t$ is the sum of the two products; they cut the ideals $S_\pm=\mathbb{B}\tilde\Pi_{\mathrm{id},\pm}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},+}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

- $\Sigma_{10}=\{N\neq0,\ B^{2}=0\}$ is the spectral cone minus the null cone: connected, of complex dimension three and real dimension six, a cone with its apex removed, not simply connected.
- Its elements are exactly the invertibles with a repeated eigenvalue $Q_t$, and on the cone $N=Q_t^{2}$, $\Delta_\Phi=-4B^{2}$.
- The stratum splits into the semisimple scalar line $\Sigma_{\mathrm{s},10}$ and the defective Jordan part $\Sigma_{\mathrm{J},10}$; the split is by the minimal polynomial and is invisible to the two predicates.
- The scalar line is exactly the centre minus the origin: $L_{\tilde Q}=R_{\tilde Q}=Q_t\mathrm{id}$, the eigenspace is the whole algebra, and every two-term writing is non-unique.
- On the Jordan part the centraliser is the dual numbers, its only idempotents are $0$ and $e_t$, and no non-trivial corner decomposition is attached to the element.
- A chosen idempotent gives the corner block $J_2(Q_t)$; the flag is the invariant and the splitting of the flag is the representative.
- The one-sided eigenspaces have dimension two each and their joint eigenspace is the line $\mathbb{C}\vec\Pi_{\mathrm{nil}}$: no joint eigenbasis exists.
- The powers are $Q_t^{n}e_t+nQ_t^{n-1}\vec\Pi_{\mathrm{nil}}$, the inverse is $Q_t^{-1}e_t-Q_t^{-2}\vec\Pi_{\mathrm{nil}}$, and the inverse has a double pole in the scalar part.
- The flow stays in the stratum for every parameter and is $e^{\theta Q_t}(e_t+\theta\vec\Pi_{\mathrm{nil}})$; the Hermitian norm is $\lvert e^{\theta Q_t}\rvert^{2}(1+\lvert\theta\rvert^{2}\lVert\vec\Pi_{\mathrm{nil}}\rVert^{2})$.
- The stratum is closed under powers and under the flow, and not under products: $480$ of $500$ random pairs left it, and pairs sharing a direction never did.
- The material part of the stratum is the punctured real scalar line; the mass shell meets it at $\pm im\,e_t$, and the exceptional point has no material representative.
- The stratum has the polar word and lacks the eigenbasis, which is the exact complement of the massless stratum.

### What the Reader Should Retain

Invertibility and spectral separation are independent. An element can be an invertible element, generate a flow, admit a polar word, and have no second eigenvalue. The eigenbasis is the one operation that needs two.

A sector is a pair of truth values and not one behaviour. This stratum contains both the element that does nothing and the element that cannot be diagonalised, and the two predicates cannot tell them apart. Only the minimal polynomial can.

The rest frame is a scalar operator, so the frame is not a function of the momentum. A rest momentum selects nothing: every basis is an eigenbasis, and the two-term writing is a choice made from outside.

**The exceptional point is a coalescence of eigendirections, and it is complexified.** Its symptoms are a square minimal polynomial, a dual-number centraliser, a flag instead of a basis, a double pole and a polynomial flow; its home is a complex isotropic momentum and not a real one.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Sigma_{10}=\{N\neq0,\ B^{2}=0\}$ | the stratum, the third of the five parts of the section |
| $\Sigma_{\mathrm{s},10}=\mathbb{C}^{\times}e_t$ | the scalar line, the semisimple face |
| $\Sigma_{\mathrm{J},10}$ | the Jordan part, $\vec\Pi_{\mathrm{nil}}^{2}=0$, $\vec\Pi_{\mathrm{nil}}\neq0$ |
| $Q_t$ | the scalar part, the repeated eigenvalue |
| $\vec\Pi_{\mathrm{nil}}=\vec Q$ | the defect, a pure nilpotent |
| $u=e_t+\vec\Pi_{\mathrm{nil}}$ | the unipotent element, $(u-e_t)^{2}=0$ |
| $N=Q_t^{2}$ | the norm on the stratum |
| $\Delta_\Phi=-4B^{2}$ | the discriminant of the characteristic polynomial |
| $e,f=e_t-e$ | a idempotent pair adapted to the defect |
| $\mathsf M_{Q}=J_2(Q_t)$ | the corner block of the element |
| $\mathbb{C}[\tilde Q]\cong\mathbb{C}[\varepsilon]/(\varepsilon^{2})$ | the dual-number centraliser |
| $\tilde Q^{n}=Q_t^{n}e_t+nQ_t^{n-1}\vec\Pi_{\mathrm{nil}}$ | the powers |
| $\tilde Q^{-1}=Q_t^{-1}e_t-Q_t^{-2}\vec\Pi_{\mathrm{nil}}$ | the inverse, with a double pole |
| $\langle\tilde X\rangle_{*}=\operatorname{S}(\tilde X\tilde X^{*})$ | the Hermitian norm |
| $\lVert\vec\Pi_{\mathrm{nil}}\rVert^{2}=\sum_{\imath\in\{x,y,z\}}\lvert\Pi_{\mathrm{nil},k}\rvert^{2}$ | the size of the defect in the Hermitian norm |
| $\tilde P_\Phi=iE e_t+\vec p_\Phi$ | a material four-momentum, $B^{2}=\lvert\vec p\rvert^{2}$ |
| $i\,m\,e_t$ | the rest frame, $Q_t=\pm im$ on the mass shell |

## Further Reading

In this category. [Relations between the N Norm and Spectral Regularity and Degeneracy: The Partition and the Four Regimes](relations-between-the-n-norm-and-spectral-regularity-and-degeneracy.html) is the parent entry and states the two predicates and the four strata. [The N-Regular, Spectrally Regular Sector: Apotent Elements (mass in motion)](the-n-regular-spectrally-regular-sector-apotent-elements.html) reads the open stratum, whose boundary at $B^{2}=0$ is this entry; the boost that removes the motion lands here, and the two-mode picture stops here. [The N-Degenerate, Spectrally Regular Sector: Scaled Idempotent Elements (the massless regime)](the-n-degenerate-spectrally-regular-sector-scaled-idempotent-elements.html) reads the other mixed stratum, which fails in the opposite description: there the eigenbasis exists and the polar word does not. *The Vacuum and the Nilpotent Ladder* reads the intersection of the two cones, which is the part of the closure that this stratum does not contain and whose nilpotents its inverse and its flow resemble. Both are the entries that follow this one in the menu.

Mathematics. [The N-Regular, Spectrally Degenerate Sector: Scaled Unipotent Elements](../articles_maths/the-n-regular-spectrally-degenerate-sector-scaled-unipotent-elements.html) is the source; [The Jordan Basis of a Spectrally Degenerate Biquaternion](../articles_maths/the-jordan-basis-of-a-spectrally-degenerate-biquaternion.html) owns the flag and the Jordan basis, and [The Spectrum](../articles_maths/the-spectrum-of-a-biquaternion.html) owns the discriminant and the repeated eigenvalue.

The sources of this entry. [Four-Vectors and the Interval](four-vectors-and-the-interval.html) owns the four-momentum chart and the frequency pair. [Rotor, Spin, Pair and Carrier: A Survey of the Closure Block](rotor-spin-pair-and-carrier-a-survey-of-the-closure-block.html) owns the reach of the three carriers, which §*The Reach of the Three Carriers* summarises. [The Exponential and Its Three Pairings](the-exponential-and-its-three-pairings.html) owns the polar word that survives here, together with the exponential and its degenerate boundary. The Rotations, the Boosts and the Groups owns the boost rotor used in §*The Rest Frame Is the Vertex of the Mass Shell*. [Norm and Pairing Conventions](norm-and-pairing-conventions.html) fixes the letters and the inertias.
