# __The N-Regular Non-Radial Stratum: Scaled Unipotent Elements__

----> <a href="../articles_physics_simplified/the-n-regular-non-radial-stratum-scaled-unipotent-elements_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This entry reads the third of the five parts of the tenth section: the stratum on which the norm survives and the spectral splitting does not.

$$
\Sigma_{10}=\{N\neq0,\ B^{2}=0\},\qquad N=Q_t^{2}+B^{2},\qquad B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}.
$$

The predicates are the ones the partition entry named. The norm $N$ asks whether the element has an invariant magnitude. The vector square $B^{2}$ asks whether its two eigenvalues are separated. On this stratum the first answer is yes and the second is no, and the two answers do not conflict: on the cone the second predicate fails by hypothesis, and the first then reduces to the single condition $Q_t\neq0$.

**The potency name.** The stratum is the **scaled unipotent stratum** $\Sigma_{10}$: every element is $\alpha u$ with $u$ unipotent and $\alpha=Q_t$.

The first claim is that invertibility and spectral separation are independent. An element here is invertible — it has an inverse, it generates a flow, it admits a logarithm and a polar decomposition — and it has no second eigenvalue. Everything the algebra does with units it still does here; what fails is the one operation that needs two distinct eigenvalues, namely the eigenbasis.

The second claim is that this stratum has two faces and the predicates cannot see the difference. The scalar line $\tilde Q=Q_te_t$ is semisimple: the eigenvalue is repeated and the element is diagonalisable. The non-scalar part $\tilde Q=Q_te_t+\vec Q_{\mathrm{nil}}$ with $\vec Q_{\mathrm{nil}}^{2}=0$ is defective: the eigenvalue is repeated and the element is a single Jordan block. Both satisfy $N\neq0$ and $B^{2}=0$. The split is by the minimal polynomial, and it is the one place in the arrangement where a stratum's own interior matters more than its boundary.

The third claim is that the scalar line is exactly the centre of the algebra. The semisimple face of the stratum is the centre minus the origin, and not a slice chosen inside it. The consequence is sharp: on the scalar line left multiplication is a scalar operator with a four-dimensional eigenspace, so no basis is preferred, and the frame is not a function of the element. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

The fourth claim is that the non-scalar part is the exceptional point, and that its three symptoms are three theorems. The eigenvalues have coalesced, the eigenbasis has gone, and what survives in its place is a flag. The inverse has a double pole, the exponential is truncated to a term linear in the parameter, and the defect is a direction rather than a magnitude.

The fifth claim is that the material share of the stratum is one real line. The vector square is a sum of three real squares on the real slice, so it is definite, so it has no non-zero null vector: no real momentum has $B^{2}=0$ except the momentum at rest. The rest frame is material and the exceptional point is not, and the difference is a sign of a sum of squares.

The sixth claim is that the stratum has the polar word and lacks the eigenbasis, and that this is the exact complement of the massless stratum. The two mixed strata are the two ways for the two descriptions to fail, and each fails where the other holds.

The interpretation labels continue the section's sequence. The partition entry carries I.10.a to I.10.l and the mass-in-motion entry carries I.10.m to I.10.x. This entry carries I.10.y and I.10.z, and then two-letter suffixes I.10.aa onwards, so that the letters of the section are exhausted in a stated order rather than restarted in silence.

Nothing below is a model of a particle. The stratum is cut on the algebra by two equations, and each name is a reading of the part of it that matter or a complexified momentum reaches. §*The Limits* states what the readings do not carry.

## The Source Table

| Mathematical Content | Source Mathematical Article |
| --- | --- |
| the definition, the five descriptions, the geometry, the two regimes, the centraliser, the corner data, the multiplication and inversion, the relation to the two cones | [The N-Regular Non-Radial Stratum: Scaled Unipotent Elements](../articles_maths/the-n-regular-non-radial-stratum-scaled-unipotent-elements.html) |
| the Jordan basis, the canonical flag and the equation of the stratum | [The Jordan Basis of a Non-Radial Biquaternion](../articles_maths/the-jordan-basis-of-a-non-radial-biquaternion.html) |
| the characteristic polynomial, the repeated eigenvalue and the discriminant | [The Spectrum of a Biquaternion](../articles_maths/the-spectrum-of-a-biquaternion.html) |
| the two predicates, the independence of the cones and the chain of invariants | [Introduction to the Four Strata of N-Regularity and Radiality](../articles_maths/introduction-to-the-four-strata-of-n-regularity-and-radiality.html) |
| the corners, the corner rule and the off-diagonal nilpotents | [Peirce Decompositions of the Biquaternion Algebra](../articles_maths/the-peirce-decomposition-of-the-biquaternion-algebra.html) |
| the modulus, the unit factor and the polar word on the whole N-Regular ($N=\langle\tilde Q\rangle_{\natural}\neq0$) part | [The Complete Polar Decomposition of an N-Regular Biquaternion](../articles_maths/the-complete-polar-decomposition-of-an-n-regular-biquaternion.html) |
| the multiplicative norm, the group of invertibles and the N-null cone | [Introduction to the Four Strata of N-Regularity and Radiality](../articles_maths/introduction-to-the-four-strata-of-n-regularity-and-radiality.html) |
| the rank of left and right multiplication, the annihilators and the two-sided operator | [The Plain Bilinear Product](../articles_maths/the-plain-bilinear-product.html) |
| the exponential and the logarithm in the degenerate regimes | [Biquaternion Elementary Functions](../articles_maths/biquaternion-elementary-functions.html) |
| the exponential as a Fourier kernel, the root supplied by the element and the Hermitian norm of the flow | [Relations between the Biquaternion Exponential and the Fourier Kernel](../articles_maths/relations-between-the-biquaternion-exponential-and-the-fourier-kernel.html) |

The first row owns everything structural. This entry does not reprove the stratum theorems: it states them, verifies the witnesses numerically, and reads them. The remaining rows supply the four things the entry uses and does not build — the Jordan basis and its flag, the corners, the polar word, and the exponential with its Hermitian norm.

## Definition and Characterisation

### Definition and Characterisation, in Brief

The stratum is the spectral cone minus the N-null cone.

$$
\Sigma_{10}=\mathcal S\setminus\mathcal N,\qquad
\mathcal S=\{B^{2}=0\},\qquad
\mathcal N=\{N=0\}.
$$

An element of the stratum is: An invertible element with $B^{2}=0$; an element with $B^{2}=0$ and a non-zero scalar part; a scalar times a unipotent, $Q_t(e_t+\vec Q_{\mathrm{nil}})$ with $\vec Q_{\mathrm{nil}}^{2}=0$; a non-zero complex multiple of a unipotent element; and an invertible element whose two eigenvalues coincide at $Q_t$.

The dimension drops by two from the open stratum. The stratum has complex dimension three and real dimension six, against four and eight for $\Sigma_{11}$ (the apotent stratum). It is Zariski-open inside the cone $\mathcal S$, it is connected, and it is a cone with its apex removed.

Over 196 random elements, drawn with $Q_t$ complex and $\vec Q$ a random null vector, the two identities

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

Invertibility becomes a condition on the scalar part. On the cone, invertibility is the survival of the scalar part and nothing else. That is why the stratum is described by two equations rather than by three: the element is invertible exactly when the scalar part is non-zero, and the scalar part is the eigenvalue.

The discriminant of the characteristic polynomial vanishes on the stratum and nowhere else on the cone.

$$
X^{2}-2Q_tX+N,\qquad \Delta_\Phi=4Q_t^{2}-4N=-4B^{2}.
$$

**So the stratum is the locus of invertible elements with vanishing discriminant.** In the $2\times2$ matrix images of the algebra the same sentence reads: the determinant is non-zero and the discriminant is zero. The two invariants are not the same invariant, and the stratum is the proof: one of them is non-zero while the other vanishes.

The transversality is generic on the non-scalar part and undefined on the scalar line.

$$
\vec\nabla_\Phi N=2(Q_t,\vec Q),\qquad \vec\nabla_\Phi B^{2}=2(0,\vec Q).
$$

On the non-scalar part both gradients are non-zero and they are proportional only if $Q_t=0$, which cannot happen here; so the two hypersurfaces cross transversally along $\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}\neq0\}$. On the scalar line the gradient of $B^{2}$ vanishes, the cone is singular, and the question of transversality does not arise.

### Five Descriptions of One Condition

| description | statement | what it fixes |
| --- | --- | --- |
| predicate | $N\neq0$, $B^{2}=0$ | the two invariants |
| cone difference | $\mathcal S\setminus\mathcal N$ | the position among the strata |
| scalar part | $Q_t\neq0$ on $\mathcal S$ | the eigenvalue |
| unipotent form | $Q_t(e_t+\vec Q_{\mathrm{nil}})$, $\vec Q_{\mathrm{nil}}^{2}=0$ | the defect and its direction |
| unit with one eigenvalue | spectrum $\{Q_t\}$ with multiplicity two | the spectral type |

The five descriptions are equivalent and each names a different datum. The pair $(Q_t,\vec Q_{\mathrm{nil}})$ is determined by the element — the scalar part gives $Q_t$ and the vector part gives $\vec Q_{\mathrm{nil}}$ — so the unipotent form is a bijection and not a parametrisation with a kernel.

The bijection is between the stratum and a product.

$$
\mathbb{C}^{\times}\times\{\vec Q_{\mathrm{nil}}\in\mathbb{C}^{3}:\vec Q_{\mathrm{nil}}^{2}=0\}\longrightarrow\Sigma_{10},\qquad
(Q_t,\vec Q_{\mathrm{nil}})\mapsto Q_t(e_t+\vec Q_{\mathrm{nil}}).
$$

The second factor is the N-null cone in $\mathbb{C}^{3}$, of complex dimension two, and the first factor is a punctured complex line, of dimension one. The count is three, and it is the count the geometry gives.

### The Geometry: a Cone With the Apex Removed

The stratum is a complex cone of dimension three with its apex deleted.

$$
\dim_{\mathbb{C}}\Sigma_{10}=3,\qquad
\dim_{\mathbb{R}}\Sigma_{10}=6 .
$$

The cone it sits in is the cone over a conic. The set $\mathcal S=\{B^{2}=0\}$ is the cone in $\mathbb{C}^{4}$ over the smooth conic $\{Q_x^{2}+Q_y^{2}+Q_z^{2}=0\}\subset\mathbb{P}^{2}$, and its vertex is the scalar line. That line is exactly the singular locus of the cone: the gradient of $B^{2}$ vanishes there and nowhere else. The stratum contains the singular locus minus the origin, since a point of the scalar line with $Q_t\neq0$ is in the stratum.

The stratum is stable under every non-zero complex scalar and under no zero scalar. Multiplication by $0$ sends it to the origin, which is not in the stratum. So it is a cone whose apex has been removed, and the apex belongs to its closure: the closure of the stratum is the whole cone $\mathcal S$, and the part of the closure it does not contain is the nilpotent stratum $\Sigma_{00}$.

This is where the split in §*The Two Regimes* comes from. The scalar line is the vertex of the cone and the non-scalar part is the smooth part. A stratum whose interior contains a singularity has two behaviours, and this one does: the semisimple face is the vertex and the defective face is the smooth part.

### The Split the Predicates Cannot See

A stratum is a pair of truth values, and a truth value is not an interior.

$$
\Sigma_{10}=\underbrace{\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}=0\}}_{\text{semisimple}}\ \sqcup\ \underbrace{\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}\neq0\}}_{\text{defective}},
\qquad
\text{both with }N\neq0,\ B^{2}=0 .
$$

The two faces are separated by the minimal polynomial and by nothing else.

| question | the scalar line | the non-scalar part |
| --- | --- | --- |
| minimal polynomial | $X-Q_t$ | $(X-Q_t)^{2}$ |
| diagonalisable | yes | no |
| idempotents in the centraliser | all of them | $0$ and $e_t$ only |
| diagonal matrix | $Q_tI$ | $J_2(Q_t)$ |
| what survives instead | every idempotent pair | one flag |
| dimension | $1$ complex | $3$ complex, open dense |

The pair of numbers $(N\neq0,\,B^{2}=0)$ is the same in both columns. The chain of invariants runs from the element to its spectrum and stops: the predicates see the eigenvalue and not the multiplicity of the minimal polynomial. This is the sharpest sense in which the partition entry's four names are coarse: the fourth name in the table is not one behaviour but two.

$\tilde Q=e_t$ has $Q_t=1$, a repeated eigenvalue, and no defect at all. So the degenerate stratum contains the element that does nothing, and it contains it in its semisimple face. Any claim of the form *Non-Radial means non-diagonalisable* is refuted by one element.

### Connected, and the Phase Loop

The stratum is connected. It is $\mathbb{C}^{\times}$ times the punctured N-null cone, and both factors are connected. The whole stratum is therefore one piece, in contrast with the four names, which are four pieces.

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
\Sigma_{10}\cap\mathbb{B}_{C}=\mathbb{B}_{C}\setminus\{0\}=\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}=0\},\qquad
\mathbb{B}_{C}=\mathbb{C}e_t .
$$

The identification is two-sided. Every non-zero central element has $B^{2}=0$ and $N=Q_t^{2}\neq0$, so every one of them is in the stratum; and every element of the scalar line is central. The non-scalar part is disjoint from the centre because $\vec Q_{\mathrm{nil}}\neq0$ is not central. So the stratum's two faces separate along the carrier, and the carrier holds the semisimple face and none of the defective one.

Left multiplication on the centre is a scalar operator. For $\tilde Q=Q_te_t$ the operator $L_{\tilde Q}$ is $Q_t$ times the identity on a four-dimensional space, so its eigenspace is the whole algebra. In any idempotent basis the matrix is $Q_tI$, so $L_{\tilde Q}-Q_tI$ has rank zero and its kernel is the whole algebra.


### The Two Regimes

The stratum splits by the vector part.

$$
\Sigma_{10}=\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}=0\}\sqcup\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}\neq0\},\qquad
\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}=0\}=\{Q_te_t\},\qquad
\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}\neq0\}=\{Q_te_t+\vec Q_{\mathrm{nil}},\ \vec Q_{\mathrm{nil}}\neq0\}.
$$

| regime | dimension | minimal polynomial | centraliser | spectral idempotent |
| --- | --- | --- | --- | --- |
| the scalar line $\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}=0\}$ | $1$ complex | $X-Q_t$ | all of $\mathbb{B}$ | $e_t$, unique; its refinement is not |
| the non-scalar part $\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}\neq0\}$ | $3$ complex | $(X-Q_t)^{2}$ | the dual numbers $\mathbb{C}[\tilde Q]$ | none |

**The split is invisible to the two predicates.** Both faces have $N\neq0$ and $B^{2}=0$, so no truth value separates them. What separates them is the minimal polynomial: for the scalar line it is linear, for the non-scalar part it is the square of a linear factor.

The scalar line is closed in the stratum and the non-scalar part is open and dense in it. A sequence of non-scalar elements with $\vec Q_{\mathrm{nil}}\to0$ converges to a point of the scalar line, and the limit is not in the non-scalar part.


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
\tilde Q=Q_t\tilde\Pi_{\mathrm{id},++}+Q_{t}\tilde\Pi_{\mathrm{id},--},\qquad
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t,\qquad
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0,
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
e\tilde Qf=\vec Q_{\mathrm{nil}},\qquad
f\tilde Qe=0,\qquad
f\tilde Qf=Q_tf,\qquad f=e_t-e,
$$

so in the corner coordinates of the pair the element is

$$
\mathsf M_{Q}=\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}=J_2(Q_t).
$$

The $1$ is a normalisation, not an eigenvalue. It is the coefficient of $\vec Q_{\mathrm{nil}}$ in the sum $\tilde Q=Q_te+1\cdot\vec Q_{\mathrm{nil}}+0\cdot\vec X+Q_tf$, and it can be changed by rescaling the corner generator while the element stays fixed.

The form is invariant and the fixing condition is real. The pair $(e,f)$ and the corner vector $\vec X$ are not functions of $\tilde Q$; the four products above are. Over forty random conjugations by invertibles of norm one, the transported diagonal form closed to $5.1\times10^{-14}$.


### The Centraliser Is the Dual Numbers

On the non-scalar part the centraliser is a plane, and it is the dual numbers.

$$
\mathbb{C}[\tilde Q]=\{ae_t+b\vec Q_{\mathrm{nil}}\}=\mathbb{C}[\varepsilon]/(\varepsilon^{2}),\qquad
[X,\tilde Q]=0\iff \vec x\times\vec Q_{\mathrm{nil}}=0 .
$$

The plane contains two idempotents and no more. From $a^{2}=a$ and $2ab=b$ one gets $(a,b)=(0,0)$ or $(1,0)$. So $0$ and $e_t$ are the only idempotents commuting with $\tilde Q$, and no non-trivial pair summing to $e_t$ is attached to the element.

Over 120 parallel tests the commutator vanished and over 60 non-parallel tests it did not, the vector part of the test element being drawn at random.


### The Element and the Defect

Off the scalar line the element is defective.

$$
\tilde Q=Q_te_t+\vec Q_{\mathrm{nil}},\qquad
\vec Q_{\mathrm{nil}}^{2}=0,\qquad
\vec Q_{\mathrm{nil}}\neq0,\qquad
p_{\tilde Q}(X)=(X-Q_t)^{2}.
$$

The minimal polynomial is the square of a linear factor and the element is not that factor. So the element is a single Jordan block of size two: one eigenvalue, one eigendirection, and no diagonal form.

**The defect is a direction and not a magnitude.** Whether the element is defective depends on one thing only, namely whether $\vec Q_{\mathrm{nil}}$ vanishes; the size of $\vec Q_{\mathrm{nil}}$ is a datum of the element and not of its type. Two elements with the same scalar part and different defects are different elements of the same spectral type, and the type is decided by a vanishing. A quantity whose type is decided by whether it vanishes is a direction: the algebra distinguishes the line and does not distinguish the points along it.

The defect is not visible to the norm. $N=Q_t^{2}$ does not depend on $\vec Q_{\mathrm{nil}}$ at all. An element of the non-scalar part and the scalar element with the same scalar part have the same norm, the same eigenvalue, the same inverse's norm, and different minimal polynomials.

### What Commutes With It: the Dual Numbers

The centraliser is the plane spanned by the element and the unit, and it is the dual numbers.

$$
\mathbb{C}[\tilde Q]=\{ae_t+b\vec Q_{\mathrm{nil}}\}\cong\mathbb{C}[\varepsilon]/(\varepsilon^{2}),\qquad
\varepsilon^{2}=0 .
$$

The computation is one cross product. For $X=x_0e_t+\vec x$,

$$
[X,\tilde Q]=2\,\vec x\times\vec Q_{\mathrm{nil}},
$$

so $X$ commutes with $\tilde Q$ exactly when $\vec x$ is a multiple of $\vec Q_{\mathrm{nil}}$. The centraliser is two-dimensional over $\mathbb{C}$ instead of four.

A dual-number algebra has two idempotents. Solving $a^{2}=a$ and $2ab=b$ gives $(0,0)$ and $(1,0)$: the zero and the unit. There is no non-trivial idempotent in the centraliser, so there is no non-trivial corner decomposition attached to the element, and there is no spectral decomposition. This is the failure, stated exactly: the decomposition needs two idempotents that commute with the element, and the supply is exhausted by $0$ and $e_t$.

The nilpotent is carried by the vector part, and the vector part is what the stratum constrains. $\vec Q_{\mathrm{nil}}$ is a pure vector with $\vec Q_{\mathrm{nil}}^{2}=0$, so it is a nilpotent of index two; its direction is a point of the punctured N-null cone, which is the second factor of the parameter space in §*Five Descriptions of One Condition*.

### The Corner Form and the Block

A corner decomposition still exists; it is only not attached to the element.

$$
e\tilde Qe=Q_te,\qquad
e\tilde Qf=\vec Q_{\mathrm{nil}},\qquad
f\tilde Qe=0,\qquad
f\tilde Qf=Q_tf,
$$

with $e$ an idempotent satisfying $\vec Q_{\mathrm{nil}}=e\vec Q_{\mathrm{nil}} f$ and $f=e_t-e$. In these coordinates

$$
\mathsf M_{Q}=\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}=J_2(Q_t).
$$

The semisimple part is diagonal and the nilpotent part sits in one mixed corner. Compare the open stratum, where the element is $\operatorname{diag}(\eta_{+},\eta_{-})$ and both mixed corners are filled by the corner nilpotents: here one corner holds the defect and the other holds zero. The asymmetry is the defect.

The block is the same for every admissible choice of $e$. The pair is a representative and the block is the invariant; the only thing the representative moves is the scale of the corner generator, and that is the $1$ in the corner. Over forty random conjugations the four products of the transported pair agreed with the transported defect to $5.1\times10^{-14}$.

The standard representative makes the choice concrete at the particular spatial direction $\vec u_{\mathrm r}=\vec e_z$ — the worked example, since every other non-zero null direction is this one transported by a unit of norm one.

$$
\tilde Q=Q_te_t+(\vec e_x+i\vec e_y),\qquad
e=\frac{1}{2}(e_t+i\vec e_z),\qquad
f=\frac{1}{2}(e_t-i\vec e_z),\qquad
\vec X=\frac{1}{2}(\vec e_x-i\vec e_y),
$$

and the four products close to zero remainder. Every other non-zero null direction is this one transported by a unit of norm one, which is what the conjugation check confirms; the size of $\vec Q_{\mathrm{nil}}$ travels with the element and not with the direction.

### The Flag, Not the Basis

What survives when the eigenbasis fails is a flag.

$$
\{0\}\subset\mathbb{C}\vec Q_{\mathrm{nil}}\subset\ker L_{\vec Q_{\mathrm{nil}}}\subset\mathbb{B},
$$

with $\vec Q_{\mathrm{nil}}$ spanning the line and the kernel a plane. The line is invariant under the flow, the plane is invariant, and there is no canonical complement of the line inside the plane.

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

What survives is the sign of the defect, and the two signs are two elements rather than one element in two names. $Q_t(e_t+\vec Q_{\mathrm{nil}})$ and $Q_t(e_t-\vec Q_{\mathrm{nil}})$ differ; neither is a relabelling of the other, each has its own adapted pair, and each has the block $J_2(Q_t)$ relative to that pair. So the freedom that the open stratum spent on exchanging two labels is spent here on nothing, and the sign that remains is the sign of a direction on a line.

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
\ker L_{\vec Q_{\mathrm{nil}}}=\{X:\vec Q_{\mathrm{nil}} X=0\},\qquad
\dim_{\mathbb{C}}\ker L_{\vec Q_{\mathrm{nil}}}=2,\qquad
L_{\vec Q_{\mathrm{nil}}}^{2}=0,
$$

and the same holds on the right. So $L_{\tilde Q}=Q_t\mathrm{id}+L_{\vec Q_{\mathrm{nil}}}$ is a scalar plus a square-zero map of rank two: one eigenvalue, four-dimensional space, two Jordan blocks of size two.

### No Joint Eigenbasis

The eigenbasis of the open stratum is a joint eigenbasis of the two one-sided actions, and it is exactly what fails here.

$$
L_{\tilde Q}\big|_{\text{basis}}=\operatorname{diag}(\eta_{+},\eta_{+},\eta_{-},\eta_{-}),\qquad
R_{\tilde Q}\big|_{\text{basis}}=\operatorname{diag}(\eta_{+},\eta_{-},\eta_{+},\eta_{-}).
$$

On the non-scalar part the eigenvalue is one number, so both operators are $Q_t$ on their common eigenspace, and that common eigenspace is one line:

$$
\dim_{\mathbb{C}}\bigl(\ker(L_{\vec Q_{\mathrm{nil}}})\cap\ker(R_{\vec Q_{\mathrm{nil}}})\bigr)=1,
\qquad
\ker L_{\vec Q_{\mathrm{nil}}}\cap\ker R_{\vec Q_{\mathrm{nil}}}=\mathbb{C}\vec Q_{\mathrm{nil}} .
$$

A basis of four joint eigenvectors does not exist, because there is one joint eigenvector. The eigenspaces have dimension two each and their intersection has dimension one; four independent vectors cannot be found in a plane, and the joint condition cuts the plane to a line. The numerical check gives the two dimensions as $2$ and $2$ and the intersection as $1$.

The reading is precise: the two-sided structure is a spectrum with a frame, and the frame is the part that a joint basis expresses. When the two eigenvalues separate, left multiplication carries both and right multiplication carries one on each ideal, and a basis exhibits both at once. When they coincide, the two readings of the basis agree on one line and disagree elsewhere, and no basis exhibits both.

## Multiplication and Inversion

### The Powers, the Inverse and the Flow

The power is a two-term formula with a coefficient that counts.

$$
\tilde Q^{n}=Q_t^{n}e_t+nQ_t^{n-1}\vec Q_{\mathrm{nil}},\qquad
\tilde Q^{-1}=\frac{1}{Q_t}e_t-\frac{1}{Q_t^{2}}\vec Q_{\mathrm{nil}} .
$$

The inverse stays in the stratum and the power stays in the stratum. The inverse has the same nilpotent direction and the reciprocal scalar part; the $n$-th power has the same direction and coefficient $n$. Checked to $8.0\times10^{-14}$ at $n=10$ for the power and to $5.6\times10^{-17}$ for the inverse.

The flow stays and the product leaves. The exponential is the truncated kernel

$$
e^{\theta\tilde Q}=e^{\theta Q_t}\left(e_t+\theta\vec Q_{\mathrm{nil}}\right),
$$

which is in the stratum for every $\theta$; but a product of two elements of the non-scalar part with different nilpotent directions is generically in $\Sigma_{11}$.


### The Ladder in the Power

The powers are polynomial in the power and linear in the defect.

$$
\tilde Q^{n}=Q_t^{n}e_t+nQ_t^{n-1}\vec Q_{\mathrm{nil}},\qquad n\ge1 .
$$

The coefficient $n$ is the rung index and not an eigenvalue. It counts how many times the defect has been applied, and it is the same $n$ that appears in a Jordan chain. Checked at $n=2,3,4,7,10$; the error at $n=10$ was $8.0\times10^{-14}$.

Squaring keeps the stratum and doubles the coefficient.

$$
\tilde Q^{2}=Q_t^{2}e_t+2Q_t\vec Q_{\mathrm{nil}},\qquad
B^{2}(\tilde Q^{2})=0,\qquad
N(\tilde Q^{2})=Q_t^{4}=N(\tilde Q)^{2}.
$$

The stratum is closed under powers and under the flow, and it is not closed under products. The powers of an element keep its nilpotent direction; a product of two elements with different directions does not.

### The Inverse and the Double Pole

The inverse is a two-term formula with a second-order coefficient.

$$
\tilde Q^{-1}=Q_t^{-1}e_t-Q_t^{-2}\vec Q_{\mathrm{nil}} .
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
(Q_te_t+\vec Q_{\mathrm{nil}})(Q'_te_t+\vec Q_{\mathrm{nil}})=QQ'_te_t+(Q_t+Q'_t)\vec Q_{\mathrm{nil}} .
$$

Two elements with different directions do not.

$$
\Sigma_{10}\cdot\Sigma_{10}\subseteq\Sigma_{10}\cup\Sigma_{11},
$$

and both alternatives occur. Over 500 random pairs of non-scalar elements with independently drawn null directions, 480 left the stratum and landed in $\Sigma_{11}$; over 200 pairs sharing a direction, none left. A pair sharing a direction produces the scalar line exactly when $Q_t+Q'_t=0$, which is the case in which the coefficient of the defect vanishes.

$$
\tilde Q_2=e_t+\vec e_x+i\vec e_y,\qquad
\tilde Q=e_t+i\vec e_x+\vec e_y,\qquad
\tilde Q_2\tilde Q=(1-2i)e_t+(1+i)\vec e_x+(1+i)\vec e_y+2\vec e_z,
$$

with $B^{2}(\tilde Q_2)=B^{2}(\tilde Q)=0$, $N(\tilde Q_2)=N(\tilde Q)=1$, and $B^{2}(\tilde Q_2\tilde Q)=4+4i$, $N=1$. Both factors are defective, their product is invertible with two distinct eigenvalues, and the norm is preserved throughout — the product never approaches the N-null cone.

### Relation to the Two Cones Stays and the Product Leaves

The exponential of an element of the stratum is in the stratum for every parameter.

$$
e^{\theta\tilde Q}=e^{\theta Q_t}\left(e_t+\theta\vec Q_{\mathrm{nil}}\right),\qquad
B^{2}\bigl(e^{\theta\tilde Q}\bigr)=0,\qquad
N\bigl(e^{\theta\tilde Q}\bigr)=e^{2\theta Q_t}\neq0 .
$$

At $\theta=0.3$, $1$, $5$ the computed norm was $2.181472$, $13.463738$ and $442413.392$, and each equalled $e^{2\theta Q_t}$ to the printed digits, with $B^{2}$ at machine zero throughout.

So the stratum is flow-invariant and not product-invariant. A one-parameter group generated by a member stays inside; two different members composed do not. The distinction is the difference between iterating one defect and composing two.

## The Product of Two Unipotent Elements and Their Spectrum

### The Norm-One Slice and the Unipotent Elements

**The spectral criterion on the slice.** For a general element $\tilde Q=Q_te_t+\vec Q$ the characteristic polynomial is

$$
p_{\tilde Q}(X)=X^2-2Q_tX+N(\tilde Q),
$$

with discriminant $-4B^2$ and eigenvalues $Q_t\pm iB$. On the norm-one slice $N=1$ the constant term is one, so

$$
p_{\tilde Q}(X)=X^2-2Q_tX+1,\qquad \Delta=4(Q_t^2-1)=-4B^2.
$$

The element is defective exactly when $B^2=0$ and $\vec Q\neq0$. On the slice this forces $Q_t^2=1$, hence $Q_t=\pm1$. The part $Q_t=1$ consists of the unipotents $e_t+\vec Q_{\mathrm{nil}}$, and the part $Q_t=-1$ consists of their negatives, $-e_t+\vec Q_{\mathrm{nil}}=-(e_t-\vec Q_{\mathrm{nil}})$.

The table lists the $B^2=0$ part of the norm-one slice; in the last two rows $\vec Q_{\mathrm{nil}}$ is a non-zero pure nilpotent.

| element | $Q_t$ | $B^2$ | spectrum | minimal polynomial |
|---|---|---|---|---|
| $e_t$ | $1$ | $0$ | $\{1\}$ | $X-1$ |
| $e_t+\vec Q_{\mathrm{nil}}$ | $1$ | $0$ | $\{1\}$ | $(X-1)^2$ |
| $-e_t$ | $-1$ | $0$ | $\{-1\}$ | $X+1$ |
| $-e_t+\vec Q_{\mathrm{nil}}$ | $-1$ | $0$ | $\{-1\}$ | $(X+1)^2$ |

The two signs are exchanged by the central element $-e_t$, which multiplies the spectrum by $-1$ and leaves the defectivity unchanged; the classification of a single element is therefore the same on the two parts. The products computed below are products of two elements of the $Q_t=1$ part; the image theorem covers the rest of the group. The product of two non-trivial unipotents is again in the norm-one group, and the rest of the article computes its spectrum.

### The Product and Its Characteristic Polynomial

**Theorem (the product).** Let $\vec Q_{\mathrm{nil},1},\vec Q_{\mathrm{nil},2}$ be non-zero pure nilpotents, $U_i=e_t+\vec Q_{\mathrm{nil},i}$, $T=U_1U_2$, and $t=2\operatorname{Sc}(\vec Q_{\mathrm{nil},1}\vec Q_{\mathrm{nil},2})$. Then

(i) $T=e_t+\vec Q_{\mathrm{nil},1}+\vec Q_{\mathrm{nil},2}+\vec Q_{\mathrm{nil},1}\vec Q_{\mathrm{nil},2}$;

(ii) $2\operatorname{Sc}T=2+t$ and $\det\mathsf{M}_2(T)=1$;

(iii) the characteristic polynomial is

$$
p_T(\lambda)=\lambda^2-(2+t)\lambda+1,
$$

with discriminant $\Delta=t(t+4)$;

(iv) the scalar part and the vector square are

$$
Q_t=1+\frac t2,\qquad B^2(T)=-\frac{t(t+4)}4;
$$

(v) with $s=\vec Q_{\mathrm{nil},1}\cdot\vec Q_{\mathrm{nil},2}$, one has $t=-2s$ and

$$
B^2(T)=s(2-s).
$$

*Proof.* The expansion is the product. Since $\vec Q_{\mathrm{nil},i}$ is a pure vector, $2\operatorname{Sc}\vec Q_{\mathrm{nil},i}=0$, and since $\vec Q_{\mathrm{nil},i}^2=0$, $\det\mathsf{M}_2(U_i)=N(U_i)=1$. Hence

$$
2\operatorname{Sc}T=2\operatorname{Sc}(e_t)+2\operatorname{Sc}(\vec Q_{\mathrm{nil},1})+2\operatorname{Sc}(\vec Q_{\mathrm{nil},2})+2\operatorname{Sc}(\vec Q_{\mathrm{nil},1}\vec Q_{\mathrm{nil},2})=2+t,
\qquad
\det\mathsf{M}_2(T)=\det\mathsf{M}_2(U_1)\det\mathsf{M}_2(U_2)=1.
$$

The characteristic polynomial of the $2\times2$ image is $\lambda^2-2\operatorname{Sc}T\,\lambda+\det T$, which gives (iii), and its discriminant is $(2+t)^2-4=t(t+4)$. The scalar part is $Q_t=1+t/2$. The product is a unit of norm one, because the norm is multiplicative and $N(U_i)=1$; hence $B^2(T)=N(T)-Q_t^2=1-Q_t^2=-t(t+4)/4$. Finally, $\operatorname{Sc}(\vec Q_{\mathrm{nil},1}\vec Q_{\mathrm{nil},2})=-\vec Q_{\mathrm{nil},1}\cdot\vec Q_{\mathrm{nil},2}$ gives $t=2\operatorname{Sc}(\vec Q_{\mathrm{nil},1}\vec Q_{\mathrm{nil},2})=-2s$, and substitution gives $B^2(T)=s(2-s)$.

**Remark (the product law on the sector).** For $\tilde Q_i=Q_{ti}(e_t+\vec Q_{\mathrm{nil},i})$, *The Complete Polar Decomposition of an N-Regular Biquaternion*, §*The Group Law*, proves

$$
B^2(\tilde Q_1\tilde Q_2)=Q_{t1}^2Q_{t2}^2\,s(2-s),\qquad s=\vec Q_{\mathrm{nil},1}\cdot\vec Q_{\mathrm{nil},2}.
$$

On the norm-one slice $Q_{t1}=Q_{t2}=1$, and $t=-2s$; the two formulas agree. The sector's criterion that the product stays on the non-radial cone exactly when $s=0$ or $s=2$ is the present criterion $t=0$ or $t=-4$.

### The Criterion

**Theorem (defective or N-regular).** With $T=U_1U_2$ and $t=2\operatorname{Sc}(\vec Q_{\mathrm{nil},1}\vec Q_{\mathrm{nil},2})$:

(i) if $t\notin\{0,-4\}$, then $T$ is N-regular, with two distinct eigenvalues;

(ii) if $t=0$, then $T$ has the single eigenvalue $1$; it is $e_t$ exactly when $\vec Q_{\mathrm{nil},2}=-\vec Q_{\mathrm{nil},1}$, and otherwise it is a non-trivial unipotent, hence defective;

(iii) if $t=-4$, then $T$ has the single eigenvalue $-1$; it is $-e_t$ times a non-trivial unipotent, hence defective, and $T=-e_t$ is impossible.

*Proof.* (i) The discriminant $t(t+4)$ is non-zero, so the two roots of $p_T$ are distinct; a $2\times2$ matrix with distinct eigenvalues is diagonalisable, hence semisimple.

(ii) For $t=0$, $p_T(\lambda)=(\lambda-1)^2$. A semisimple element with this spectrum is $e_t$: a diagonalisable matrix with both eigenvalues $1$ is the identity. If $T=e_t$, then $U_2=U_1^{-1}=e_t-\vec Q_{\mathrm{nil},1}$, so $\vec Q_{\mathrm{nil},2}=-\vec Q_{\mathrm{nil},1}$; conversely this choice gives $T=e_t$. If $T\neq e_t$, the minimal polynomial is $(X-1)^2$, so $T-e_t$ is a non-zero nilpotent and $T$ is a non-trivial unipotent.

(iii) For $t=-4$, $p_T(\lambda)=(\lambda+1)^2$. A semisimple element with this spectrum is $-e_t$. If $T=-e_t$, then $U_2=-U_1^{-1}=-e_t+\vec Q_{\mathrm{nil},1}$, whose scalar part is $-1$, but $U_2=e_t+\vec Q_{\mathrm{nil},2}$ has scalar part $1$; contradiction. Hence $T\neq-e_t$, the minimal polynomial is $(X+1)^2$, and $T=-e_t+M$ with $M^2=0$, $M\neq0$, that is $T=-(e_t-M)$ with $e_t-M$ unipotent.

The two roots therefore carry different exceptions.

| $t$ | $p_T(\lambda)$ | $T$ | type |
|---|---|---|---|
| $t\notin\{0,-4\}$ | two distinct roots | N-regular | semisimple |
| $t=0$, $\vec Q_{\mathrm{nil},2}=-\vec Q_{\mathrm{nil},1}$ | $(\lambda-1)^2$ | $e_t$ | scalar |
| $t=0$, $\vec Q_{\mathrm{nil},2}\neq-\vec Q_{\mathrm{nil},1}$ | $(\lambda-1)^2$ | non-trivial unipotent | defective |
| $t=-4$ | $(\lambda+1)^2$ | $-e_t$ times a non-trivial unipotent | defective |

### The Three N-Regular Types

**Theorem (the N-regular spectrum).** Let $t\notin\{0,-4\}$. The eigenvalues of $T$ are

$$
\lambda_\pm=1+\frac t2\pm\frac12\sqrt{t(t+4)},\qquad \lambda_+\lambda_-=1.
$$

(i) If $t$ is real and $-4<t<0$, the eigenvalues are non-real conjugates on the unit circle, $\lambda_-=\bar\lambda_+=\lambda_+^{-1}$; this is the **unit-circle type**.

(ii) If $t$ is real and $t>0$ or $t<-4$, the eigenvalues are real and reciprocal; they are both positive for $t>0$ and both negative for $t<-4$; this is the **real type**.

(iii) If $t$ is not real, the eigenvalues are non-real and reciprocal, with $\lvert\lambda_\pm\rvert\neq1$; this is the **non-real type**.

*Proof.* The formula is the quadratic formula for $p_T$, and the product of the roots is the constant term, one.

(i) For real $t$ in $(-4,0)$, $\Delta=t(t+4)<0$, so the roots are non-real conjugates; a conjugate pair with product one has modulus one.

(ii) For real $t$ outside $[-4,0]$, $\Delta>0$, so the roots are real and distinct; their product is one, so they are reciprocal. For $t>0$, $Q_t=1+t/2>1$ and both roots $Q_t\pm\sqrt{Q_t^2-1}$ are positive; for $t<-4$, $Q_t<-1$ and both are negative.

(iii) If $t$ is not real, the roots cannot be real, since their sum $2+t=2Q_t$ would then be real. They are reciprocal because the product is one. If $\lvert\lambda\rvert=1$, then $1/\lambda=\bar\lambda$, so the two roots are $\lambda$ and $\bar\lambda$, and their sum $2Q_t$ is real, which forces $t$ real; contradiction. Hence $\lvert\lambda\rvert\neq1$.

| $t$ | $Q_t$ | spectrum | type |
|---|---|---|---|
| real, $-4<t<0$ | $-1<Q_t<1$ | $Q_t\pm iB$, $\lvert\lambda\rvert=1$ | unit circle |
| real, $t>0$ | $Q_t>1$ | real, reciprocal, positive | real |
| real, $t<-4$ | $Q_t<-1$ | real, reciprocal, negative | real |
| not real | not real | non-real, reciprocal, $\lvert\lambda\rvert\neq1$ | non-real |

**Remark (the special line $t=-2+ib$).** On this line, $Q_t=ib/2$ is purely imaginary and $B^2=1+b^2/4>0$ is real positive, but the eigenvalues are $i(b/2\pm\sqrt{1+b^2/4})$, purely imaginary and reciprocal. They are not on the unit circle unless $b=0$. Thus $B^2>0$ alone does not imply the unit-circle type; the reality of $Q_t$ is also needed. For the product, $Q_t$ is real exactly when $t$ is real.

### The Sign of the Pairing

The invariant $t$ is twice the scalar part of the product of the two nilpotent parts; the invariant $s=\vec Q_{\mathrm{nil},1}\cdot\vec Q_{\mathrm{nil},2}=-t/2$ is their pairing, the one used in the product law on the sector. In terms of $s$, the criterion reads as follows.

| $s$ | $t=-2s$ | spectrum | type |
|---|---|---|---|
| real, $s<0$ | $t>0$ | real, reciprocal, positive | real, positive |
| real, $0<s<2$ | $-4<t<0$ | unit circle | unit circle |
| real, $s>2$ | $t<-4$ | real, reciprocal, negative | real, negative |
| not real | not real | non-real, reciprocal | non-real |
| $s=0$ | $t=0$ | $\{1\}$ | trivial or non-trivial unipotent |
| $s=2$ | $t=-4$ | $\{-1\}$ | $-e_t$ times a non-trivial unipotent |

The sign of $s$ alone does not decide the type. It is positive on $(0,2)$ and on $(2,\infty)$, which give the unit-circle and the real types respectively; it is negative on $(-\infty,0)$, which gives the real type. The type is fixed by whether $s$ lies in $(0,2)$ or outside it, equivalently by the sign of $s(2-s)$ when $s$ is real; the sign of $s$ then separates the two real branches. Since $B^2(T)=s(2-s)$, the type is read off the sign of $B^2(T)$ on the real line away from the two roots.

In particular, the statement that a positive pairing gives a real spectrum and a negative pairing a unit-circle spectrum is false as stated: the positive interval $(0,2)$ gives the unit-circle type, and the positive interval $(2,\infty)$ gives the real type. The correct statement is that the unit-circle type is the interval $0<s<2$, the real type is $s<0$ or $s>2$, and the two endpoints are the scalar and defective roots.

### Two Examples

### A Unit-Circle Product

Take

$$
\vec Q_{\mathrm{nil},1}=\frac i2\vec e_x-\frac12\vec e_y,\qquad
\vec Q_{\mathrm{nil},2}=-\frac i2\vec e_x-\frac12\vec e_y.
$$

Both are pure nilpotents: each has $B^2=(i/2)^2+(-1/2)^2=0$, so $\vec Q_{\mathrm{nil},i}^2=0$. Their pairing is

$$
s=\vec Q_{\mathrm{nil},1}\cdot\vec Q_{\mathrm{nil},2}=\frac i2\left(-\frac i2\right)+\left(-\frac12\right)\left(-\frac12\right)=\frac12,
$$

hence $t=-1$. The unipotents are

$$
U_1=e_t+\frac i2\vec e_x-\frac12\vec e_y,\qquad
U_2=e_t-\frac i2\vec e_x-\frac12\vec e_y,
$$

with matrix images

$$
\mathsf{M}_2(U_1)=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
\mathsf{M}_2(U_2)=\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
$$

The product is

$$
T=U_1U_2=\frac12e_t-\vec e_y-\frac i2\vec e_z,\qquad
\mathsf{M}_2(T)=\begin{pmatrix}0&1\\-1&1\end{pmatrix}.
$$

Its invariants are $Q_t=1/2$, $B^2(T)=3/4$, $N(T)=1$, and its characteristic polynomial is

$$
p_T(\lambda)=\lambda^2-\lambda+1,
$$

with eigenvalues $\lambda_\pm=(1\pm i\sqrt3)/2=e^{\pm i\pi/3}$. The product is N-regular and of unit-circle type.

### A Real Product

Keep $\vec Q_{\mathrm{nil},1}$ and replace the second nilpotent by

$$
\vec Q_{\mathrm{nil},3}=\frac i2\vec e_x+\frac12\vec e_y=-\vec Q_{\mathrm{nil},2}.
$$

It is a pure nilpotent, and

$$
s=\vec Q_{\mathrm{nil},1}\cdot\vec Q_{\mathrm{nil},3}=\frac i2\cdot\frac i2+\left(-\frac12\right)\frac12=-\frac12,
$$

hence $t=1$. The unipotent is

$$
U_3=e_t+\frac i2\vec e_x+\frac12\vec e_y,\qquad
\mathsf{M}_2(U_3)=\begin{pmatrix}1&0\\1&1\end{pmatrix},
$$

and the product is

$$
T_3=U_1U_3=\frac32e_t+i\vec e_x+\frac i2\vec e_z,\qquad
\mathsf{M}_2(T_3)=\begin{pmatrix}2&1\\1&1\end{pmatrix}.
$$

Its invariants are $Q_t=3/2$, $B^2(T_3)=-5/4$, $N(T_3)=1$, and its characteristic polynomial is

$$
p_{T_3}(\lambda)=\lambda^2-3\lambda+1,
$$

with eigenvalues $(3\pm\sqrt5)/2$. The product is N-regular and of real type.

| data | unit-circle example | real example |
|---|---|---|
| second nilpotent | $\vec Q_{\mathrm{nil},2}=-\frac i2\vec e_x-\frac12\vec e_y$ | $\vec Q_{\mathrm{nil},3}=\frac i2\vec e_x+\frac12\vec e_y$ |
| $s$ | $1/2$ | $-1/2$ |
| $t$ | $-1$ | $1$ |
| product | $\frac12e_t-\vec e_y-\frac i2\vec e_z$ | $\frac32e_t+i\vec e_x+\frac i2\vec e_z$ |
| $p_T$ | $\lambda^2-\lambda+1$ | $\lambda^2-3\lambda+1$ |
| spectrum | $e^{\pm i\pi/3}$ | $(3\pm\sqrt5)/2$ |
| type | unit circle | real |

### The Two Roots

### The Identity at $t=0$

At $t=0$ the product is $e_t$ or a non-trivial unipotent. Both occur, and the difference is the inverse:

- with $U_2=U_1^{-1}=e_t-\vec Q_{\mathrm{nil},1}$, the product is $T=e_t$;
- with $U_2=U_1$, the product is $T=e_t+2\vec Q_{\mathrm{nil},1}$, a non-trivial unipotent.

Both have $s=0$, characteristic polynomial $(\lambda-1)^2$, norm one and scalar part one; they differ in the minimal polynomial, $X-1$ against $(X-1)^2$. The root $t=0$ is therefore not a defective locus without exception: it is the coalescence of the scalar $e_t$ and the unipotent Jordan block.

### The Second Root at $t=-4$

A witness is

$$
\vec Q_{\mathrm{nil},1}=\frac i2\vec e_x-\frac12\vec e_y,\qquad
\vec Q_{\mathrm{nil},4}=-\frac32i\vec e_x-\frac52\vec e_y+2i\vec e_z.
$$

The second is a pure nilpotent, because

$$
\left(-\frac32i\right)^2+\left(-\frac52\right)^2+(2i)^2=-\frac94+\frac{25}4-4=0,
$$

and its pairing with $\vec Q_{\mathrm{nil},1}$ is

$$
s=\frac i2\left(-\frac32i\right)+\left(-\frac12\right)\left(-\frac52\right)=\frac34+\frac54=2,
$$

hence $t=-4$. The product is

$$
T_4=U_1U_4=-e_t-2i\vec e_x-2\vec e_y=-\bigl(e_t+2i\vec e_x+2\vec e_y\bigr),
$$

and the bracket is unipotent, since the square of its vector part is zero. So $T_4$ is $-e_t$ times a non-trivial unipotent. The scalar $-e_t$ itself is not a product: if $U_1U_2=-e_t$, then $U_2=-U_1^{-1}=-e_t+\vec Q_{\mathrm{nil},1}$, whose scalar part is $-1$, not $1$.

### The Image of the Product Map

**Theorem (the image).** Every element of the norm-one group except $-e_t$ is a product of two non-trivial unipotent elements. The element $-e_t$ is not.

*Proof.* Work in $M_2(\mathbb{C})$, with $I=\mathrm I_2$. If $g=-I$, suppose $g=U_1U_2$ with $U_i=I+K_i$, $K_i^2=0$. Then $U_2=-U_1^{-1}=-I+K_1$, whose trace is $-2$, while $U_2$ has trace $2$; contradiction. If $g=I$, take any non-zero nilpotent $K$ and write $I=(I+K)(I-K)$. If $g$ is unipotent and $g\neq I$, put $K=g-I$; then $K^2=0$, $K\neq0$, and $g=(I+K/2)^2$. Otherwise $g$ is neither scalar nor unipotent, so $\operatorname{tr}g\neq2$ and $g$ is not scalar. The linear form $\digamma_{\mathrm{map}}(K)=\operatorname{tr}(Kg)$ is non-zero on $\mathfrak{sl}_2$, because the trace pairing is non-degenerate and $g$ is not scalar. Since the nilpotent cone spans $\mathfrak{sl}_2$ (the remark below), $\digamma_{\mathrm{map}}$ is non-zero at some nilpotent $K_0$; the cone is closed under scaling, so $K=\lambda K_0$ with $\lambda=(\operatorname{tr}g-2)/\digamma_{\mathrm{map}}(K_0)$ is a non-zero nilpotent with $\digamma_{\mathrm{map}}(K)=\operatorname{tr}g-2$. Put $U_1=I+K$ and $X=U_1^{-1}g=(I-K)g$. Then $\operatorname{tr}X=\operatorname{tr}g-\operatorname{tr}(Kg)=2$ and $\det X=1$. If $X=I$, then $g=I+K$ is unipotent, contrary to the case; so $X\neq I$, and a non-scalar element of trace $2$ and determinant $1$ is unipotent. Hence $g=U_1X$ is a product of two unipotent elements. In each construction the two factors are non-trivial: the nilpotent $K$ is chosen non-zero, and in the last case $X\neq I$.

**Remark (the spanning of $\mathfrak{sl}_2$).** The matrices

$$
A_+=\begin{pmatrix}-1&1\\-1&1\end{pmatrix},\qquad
A_-=\begin{pmatrix}1&1\\-1&-1\end{pmatrix}
$$

are nilpotent, and $A_- - A_+ = 2\operatorname{diag}(1,-1)$. Together with $E_{12}=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ and $E_{21}=\begin{pmatrix}0&0\\1&0\end{pmatrix}$, which are also nilpotent, they span $\mathfrak{sl}_2$. Hence the nilpotent cone spans $\mathfrak{sl}_2$.

**Corollary.** The product map from pairs of non-trivial unipotent elements to the norm-one group is surjective onto $\mathbb{B}^{\times}_1\setminus\{-e_t\}$. In particular, every N-regular element and every defective element of the norm-one group occurs; the only element missed is the scalar $-e_t$.

### Scaling and the General Group of Invertibles

The restriction to the norm-one slice loses nothing for defective elements. Every defective element of the group of invertibles is of the form

$$
\tilde Q_2=c\,U,\qquad c\in\mathbb{C}^{\times},\quad U=e_t+\vec Q_{\mathrm{nil}},\quad \vec Q_{\mathrm{nil}}^2=0,\quad\vec Q_{\mathrm{nil}}\neq0,
$$

by *The N-Regular Non-Radial Stratum: Scaled Unipotent Elements*, §*Definition and Characterisation*. For two such elements $\tilde Q_{2,i}=c_iU_i$,

$$
\tilde Q_{2,1}\tilde Q_{2,2}=c_1c_2\,T,
$$

with $T=U_1U_2$ the product on the norm-one slice. The characteristic polynomial is

$$
p(\lambda)=\lambda^2-c_1c_2(2+t)\lambda+(c_1c_2)^2,
$$

the discriminant is $(c_1c_2)^2t(t+4)$, and the norm is $(c_1c_2)^2$. The discriminant vanishes exactly when $t(t+4)=0$, so the product is scalar or defective exactly at the two roots; the scalar exception at $t=0$ is scaled to $c_1c_2e_t$. The spectrum is scaled by the central factor $c_1c_2$: the modulus is multiplied by $\lvert c_1c_2\rvert$ and the argument is shifted by $\arg(c_1c_2)$. The unit-circle type is preserved only when $\lvert c_1c_2\rvert=1$, and the real/non-real dichotomy is preserved by a real scale but not in general by a non-real one. The three types are properties of the norm-one slice, and that is why the classification is stated there.

### The Two Unipotent Motions in the Physics Reading

A unipotent is $U=e_t+\vec Q_{\mathrm{nil}}$ with $\vec Q_{\mathrm{nil}}$ a non-zero pure nilpotent: a unit of norm one, with the double eigenvalue $1$ and no eigenbasis. It is the shear of the algebra, and it lies in one of the two strata of the spectral wall.

The product of two of them stays in the norm-one slice and leaves the wall.

$$
T=U_+U_-=e_t+\vec\Pi_{\mathrm{nil},+-}+\vec\Pi_{\mathrm{nil},-+}+\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+},\qquad \operatorname{tr}T=2+t,\qquad \det T=1,
$$

$$
p_T(\eta)=\eta^{2}-(2+t)\eta+1,\qquad t=2\,\mathrm{Sc}(\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+})=-2s,\qquad s=\vec\Pi_{\mathrm{nil},+-}\cdot\vec\Pi_{\mathrm{nil},-+} .
$$

So the product is described by one complex number, and the criterion is one equation.

$$
Q_t(T)=1+\frac{t}{2}=1-s,\qquad B^{2}(T)=-\frac{t(t+4)}{4}=s(2-s).
$$

The product is N-regular exactly when $s\notin\{0,2\}$. At $s=0$ the single eigenvalue is $1$: the product is $e_t$ when $\vec\Pi_{\mathrm{nil},-+}=-\vec\Pi_{\mathrm{nil},+-}$ and a non-trivial unipotent otherwise. At $s=2$ the single eigenvalue is $-1$ and the product is $-e_t$ times a non-trivial unipotent. The element $-e_t$ itself cannot occur, because a unipotent has scalar part one.

On the N-regular set the type is decided by the interval and not by the sign.

| $s$ | spectrum | type | name |
| --- | --- | --- | --- |
| $0<s<2$, real | non-real conjugates on the unit circle | elliptic | a rotation |
| $s<0$ or $s>2$, real | real and reciprocal; positive for $s<0$, negative for $s>2$ | hyperbolic | a boost, with a central $-1$ in the second case |
| $s$ not real | non-real and reciprocal, moduli not one | neither | a complex motion |
| $s=0$ | $\{1\}$ | degenerate | the identity or a shear |
| $s=2$ | $\{-1\}$ | degenerate | minus a shear |

The warning is worth a sentence of its own. A positive pairing does not mean the elliptic type: $s\in(0,2)$ is elliptic and $s\in(2,\infty)$ is hyperbolic, and both are positive. The criterion is the sign of $s(2-s)$, which is the sign of the vector square of the product on the real line.

### The Two Worked Cases

Two pairings of the same nilpotent give the two N-regular types.

$$
\vec\Pi_{\mathrm{nil},+-}=\frac{i}{2}\vec e_x-\frac{1}{2}\vec e_y,\qquad
\vec\Pi_{\mathrm{nil},-+}=-\frac{i}{2}\vec e_x-\frac{1}{2}\vec e_y,\qquad s=\frac{1}{2} .
$$

Both are pure nilpotents, the pairing is one half, and the product is

$$
T=\frac{1}{2}e_t-\vec e_y-\frac{i}{2}\vec e_z,\qquad Q_t=\frac{1}{2},\qquad B^{2}=\frac{3}{4},\qquad \eta_{\pm}=e^{\pm i\pi/3},
$$

which is elliptic: the eigenvalues are the sixth roots of unity.

Replacing the second nilpotent by its negative gives the other type.

$$
\vec\Pi_{\mathrm{nil},-+}\mapsto-\vec\Pi_{\mathrm{nil},-+},\qquad s=-\frac{1}{2},\qquad Q_t=\frac{3}{2},\qquad B^{2}=-\frac{5}{4},\qquad \eta_{\pm}=\frac{3\pm\sqrt{5}}{2},
$$

which is hyperbolic: real, reciprocal and positive. The two products differ only in the pairing of the two nilpotent parts, and that difference is the difference between a rotation and a boost.

### The Image Theorem

Every element of the norm-one group except $-e_t$ is a product of two non-trivial unipotents, and every invertible element is a central scalar times an element of the norm-one slice.

The mechanism is visible in the invariants. On the slice $B^{2}=1-Q_t^{2}$, so the two invariants of a norm-one element are not independent: prescribing $Q_t$ prescribes $B^{2}$. The product law has $Q_t=1-s$ and $B^{2}=s(2-s)$, which is the same relation, so $s=1-Q_t$ reproduces both invariants. The single value that fails is $s=2$, that is $Q_t=-1$, and it fails because $B^{2}=0$ there and the product is defective.

So the shear set generates the group except at one point. The exception is the element that squares to $-e_t$: the central element that represents the full turn in the double cover.

## Relation to the Two Cones

### The Truncated Exponential

There is no root on the stratum, and the exponential says so.

$$
e^{\theta\tilde Q}=e^{\theta Q_t}\left(e_t+\theta\vec Q_{\mathrm{nil}}\right)
=e^{\theta Q_t}e_t+\theta e^{\theta Q_t}\vec Q_{\mathrm{nil}} .
$$

The kernel is not oscillatory. On the open stratum the root $\vec U=\vec Q/B$ exists and the exponential is a rotation by the angle $B\theta$ about that axis. Here $B=0$, the root is undefined, the axis is undefined, and the second term grows linearly in $\theta$ instead of turning.

The two terms are a rate and a shear. The first term is the scalar part transported; the second is the defect transported and multiplied by the elapsed parameter. There is no frequency, because there is no second eigenvalue to differ from the first and produce one.

The Fourier reading degenerates with the root. A Fourier basis attached to an element is a basis of eigenvectors of $L_{\tilde Q}$ with oscillatory characters. There is no such basis here, so the transform exists and its characters do not oscillate in the defective direction.

### The Hermitian Norm Is Polynomial

**The Hermitian norm of the flow is quadratic in the parameter.**

$$
\bigl\langle e^{\theta\tilde Q}\bigr\rangle_{*}
=\lvert e^{\theta Q_t}\rvert^{2}\left(1+\lvert\theta\rvert^{2}\lVert\vec Q_{\mathrm{nil}}\rVert^{2}\right),
\qquad
\lVert\vec Q_{\mathrm{nil}}\rVert^{2}=\sum_{\imath\in\{x,y,z\}}\lvert\Pi_{\mathrm{nil},k}\rvert^{2}\ge0 .
$$

The parenthesis is exact and its form is the statement. With $Q_t=2i$ and $\vec Q_{\mathrm{nil}}=\vec e_x+i\vec e_y$, so that $\lVert\vec Q_{\mathrm{nil}}\rVert^{2}=2$, the computed values at $\theta=0.5,1,2,4,8$ were $1.5$, $3$, $9$, $33$, $129$, and the formula $1+2\theta^{2}$ reproduces each of them exactly. For a complex scalar part the same parenthesis multiplies $\lvert e^{\theta Q_t}\rvert^{2}$, and the agreement held to $10^{-13}$ at $\theta=8$ where the norm is $1.4\times10^{11}$.

The growth is polynomial, and it is polynomial even when the scalar part is imaginary. For $Q_t=2i$ the first factor is a pure phase of modulus one and the norm still grows as $1+2\theta^{2}$: the defect alone is a source of growth, and it needs no real part and no non-normality.

On a material element the growth cannot occur. A material element has $B^{2}=\lvert\vec p\rvert^{2}$, which is zero only at $\vec p=0$, and there $\vec Q_{\mathrm{nil}}=0$ and the parenthesis is $1$. So the polynomial growth is a property of complexified elements only.

### Two Sources of Non-Unitarity

The open stratum and this one fail unitarity for different reasons.

| stratum | source of growth | form of the growth |
| --- | --- | --- |
| $\Sigma_{11}$, complex eigenvalue | non-normality, $\lVert\vec U\rVert^{2}>1$ | exponential in the parameter |
| $\Sigma_{10}$, non-scalar part | defect, $\vec Q_{\mathrm{nil}}\neq0$ | polynomial, quadratic in the parameter |

The first is a tilted axis and the second is a coalesced one. On the open stratum the growth comes from the axis of the element not being aligned with its Hermitian adjoint's; the exponent is $\lVert\vec U\rVert^{2}$ and it is strictly greater than one. Here the axis does not exist and the growth comes from a term that is linear in the parameter, so the norm is a polynomial of degree two in $\theta$ and never exponential.

A reader who knows only the first kind will misread the second. A growing norm is usually taken as evidence of a complex eigenvalue; on the non-scalar part the eigenvalue may be pure imaginary and the norm still grows. What distinguishes the two is the shape of the growth in the parameter, not its presence.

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
| two-term spectral writing | unique | one term, non-unique refinement; none on the non-scalar part | unique, with a zero coefficient |
| eigenbasis | exists | does not exist | exists |
| canonical corner decomposition attached to $\tilde Q$ | exists | does not exist off the scalar line | exists |

**The two mixed strata are the two ways for a description to fail, and they fail in opposite descriptions.** The massless stratum has the eigenbasis and not the modulus; this stratum has the modulus and not the eigenbasis. Neither failure is a subset of the other, which is the independence of the two predicates at the level of the descriptions rather than at the level of the element.

So the stratum is the boundary of the two-mode picture in exactly one respect and not in another. It is where the two-term writing loses its uniqueness and then its existence; it is not where the algebra stops being decomposable, because the polar word survives intact.

## The Two Regimes

$\Sigma_{10}$ has two regimes: the scalar line $\tilde Q=q_t e_t$, spectrally the repeated real eigenvalue, and the non-scalar non-scalar part, where $B^2=0$ and the element is unipotent up to scale. The material slice meets only the scalar line.

## Comparison with the Other three strata

$\Sigma_{10}$ has real dimension $6$, against $8$ for $\Sigma_{11}$ and $4$ for $\Sigma_{00}$. It shares with $\Sigma_{11}$ the non-vanishing of $N$ and with $\Sigma_{00}$ the Non-Radiality; it is the only stratum on which the spectral decomposition exists while the polar word fails.

## Consequences

An element of $\Sigma_{10}$ is invertible with a single repeated non-zero eigenvalue; it has no eigenbasis in the generic case, its powers grow polynomially, and its inverse exists by the truncated geometric series.

## The Generators, the Eigenvalues, and the Element

The operators on the stratum are the scalar generators plus the nilpotent non-scalar part; the eigenvalues are the repeated scalar, and the Jordan coefficient is the second datum of the element.

## The Hermitian Subspace

In $\mathbb{B}_{\Psi}$ the element has the form

$$
\tilde Q=q_t e_t+i\vec q',\qquad q_t\in\mathbb{R},\quad \vec q'\in\mathbb{R}^3,
$$

so $B^2=-|\vec q'|^2$ and $N=q_t^2-|\vec q'|^2$. The conditions $B^2=0$ and $N\neq0$ give $\vec q'=0$ and $q_t\neq0$. Hence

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

the vanishing and non-vanishing of both invariants is unchanged. Multiplication by $i$ therefore preserves $\Sigma_{10}$ as a set and swaps its Hermitian and anti-Hermitian halves; it does not permute the four strata. The inverse move is multiplication by $-i$, since $i^2=-1$.

## The Anti-Hermitian Subspace

In $\mathbb{B}_{\Phi}$ the element has the form

$$
\tilde Q=i q'_t e_t+\vec q,\qquad q'_t\in\mathbb{R},\quad \vec q\in\mathbb{R}^3,
$$

so $B^2=|\vec q|^2$ and $N=|\vec q|^2-q'_t{}^2$. The conditions $B^2=0$ and $N\neq0$ give $\vec q=0$ and $q'_t\neq0$. Hence

$$
\Sigma_{10}\cap\mathbb{B}_{\Phi}=i\mathbb{R}^{\times}e_t.
$$

A parametrisation is

$$
\tilde Q=i q'_t e_t,\qquad q'_t\in\mathbb{R}^{\times}.
$$

The unipotent shape is $u=e_t$, the coefficient is $Q_t=iq'_t$, the spectrum is the repeated eigenvalue $\{iq'_t\}$, and $N=-q'_t{}^2<0$. Multiplication by $-i$ returns $i q'_t e_t\mapsto q'_t e_t$.

The two identities $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$ again show that the stratum is preserved and its two halves are swapped, not that the four strata are permuted. The inverse move is multiplication by $-i$, since $i^2=-1$.

The non-scalar non-scalar part of the stratum has $\vec Q\neq0$ and $B^2=0$; it needs at least one real and one imaginary vector component and is therefore not in either pure stratum. The two pure intersections are the real and imaginary punctured scalar axes; the remaining points of the scalar line $\mathbb{C}^{\times}e_t$, with both a real and an imaginary scalar part, are mixed.


## The Material Slice

The material part of this stratum is read in [The N-Regular Non-Radial Stratum in the Material Sector: Mass at Rest](the-n-regular-non-radial-stratum-in-the-material-sector-mass-at-rest.html).

## The Informational Slice

The informational part of this stratum is read in [The N-Regular Non-Radial Stratum in the Informational Sector: The Maximally Mixed State](the-n-regular-non-radial-stratum-in-the-informational-sector-the-maximally-mixed-state.html).

## The Reach of the Three Carriers

The three carriers meet the stratum in three different ways.

| carrier | dimension | invariant on it | intersection with $\Sigma_{10}$ |
| --- | --- | --- | --- |
| the centre $\mathbb{C}e_t$ | $2$ real | $B^{2}=0$ everywhere, $N=Q_t^{2}$ | the whole punctured line $\mathbb{C}^{\times}e_t$ |
| the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ | $4$ real | $N=0$ everywhere | empty |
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

Read: a repeated eigenvalue $Q_t$ of multiplicity two, with one eigendirection on the non-scalar part.

Counting eigenvalues counts modes of one element. On the open stratum the two eigenvalues are two null components of one element and not two objects; here there is one eigenvalue and one mode, and a count of two would require two independent data.

The algebraic test is the number of coefficients, not the multiplicity of the root. The open stratum has two coefficients, tied by the trace and the norm; the scalar line has a one-term writing with a non-unique refinement; the non-scalar part has none. Multiplicity counts the root, not the writing.

The reading is a warning about a common inference. A degenerate spectrum looks like two states at the same energy, and the algebra says the opposite: one state, one direction, and a defect. A degeneracy of eigenvalues in this algebra is a coalescence of eigendirections, and the number of eigendirections has gone down while the number of eigenvalues stayed at one.

The boundary. The statement is about the element. A module can carry a two-dimensional degenerate subspace; the algebra constrains the operator and not the dimension of a state space.

### I.10.ac — The Exceptional Point Is Where the Eigenbasis Disappears

Read: $\vec Q_{\mathrm{nil}}^{2}=0$, $\vec Q_{\mathrm{nil}}\neq0$, and the eigenspaces $\ker L_{\vec Q_{\mathrm{nil}}}$ of dimension two with a one-dimensional intersection.

The minimal polynomial is a square; the centraliser is the dual numbers; the two eigenspaces of the one-sided actions have dimension two each and intersect in one line; the diagonal matrix is a single block.

The operational mark is the splitting law.

$$
\Delta_\Phi=\eta_{+}-\eta_{-}=2i\sqrt{B^{2}},\qquad
B^{2}(\tilde Q+\varepsilon\tilde X)=2\varepsilon\,\tilde X\cdot\vec Q_{\mathrm{nil}}+\varepsilon^{2}B^{2}(\tilde X),
$$

where $\tilde X\cdot\vec Q_{\mathrm{nil}}=\sum_{\imath\in\{x,y,z\}}X_{\imath}\Pi_{\mathrm{nil},k}$ is the bilinear form. So the splitting is the square root of a linear function of the parameter, and it is linear only for a perturbation with $\tilde X\cdot\vec Q_{\mathrm{nil}}=0$, that is one tangent to the N-null cone. Computed on $\tilde Q=1.3e_t+\vec e_x+i\vec e_y$: the generic perturbation $\varepsilon\vec e_x$ gave splittings $2.836\times10^{-1}$, $2.828\times10^{-2}$, $2.828\times10^{-3}$ at $\varepsilon=10^{-2},10^{-4},10^{-6}$, against the predicted $2\sqrt{2\varepsilon+\varepsilon^{2}}$; the tangential perturbation $\varepsilon\vec e_z$ gave $2.000\times10^{-2}$, $2.000\times10^{-4}$, $2.000\times10^{-6}$, against $2\varepsilon$.

The reading is that the exceptional point is a property of the spectrum and not of the size of anything. The square-root law is a consequence of the eigenvalue map being a square root of $B^{2}$, and it is the same statement as the loss of the eigenbasis. A quantity that responds to the square root of a perturbation is responding to a defect.

The boundary. The reading identifies a defective element with the object usually called an exceptional point. It is not a claim that a physical Hamiltonian is defective; it is a claim about what defectiveness costs structurally.

### I.10.ad — The Defect Is a Shear, and the Unipotent Is a Null Rotation

Read: $\tilde Q=Q_t(e_t+\vec Q_{\mathrm{nil}}/Q_t)$ with $(\vec Q_{\mathrm{nil}}/Q_t)^{2}=0$.

The element is a scale times a unipotent. The unipotent preserves the flag and moves along it: it fixes the line $\mathbb{C}\vec Q_{\mathrm{nil}}$ and the plane containing it, and it translates inside the plane. That is a null rotation and not a rotation.

The reading is a rate with a shear. A rotation has an axis and an angle; a null rotation has a flag and a magnitude of translation. So a defective element does not say *turn this much about that direction*; it says *push along this direction, and preserve the direction while pushing*.

The exponential shows the shear directly. $e^{\theta\tilde Q}=e^{\theta Q_t}(e_t+\theta\vec Q_{\mathrm{nil}})$: the scalar part is transported and the defect is transported and displaced by $\theta$. There is no angle anywhere in the formula, and the displacement is unbounded.

The boundary. The word *shear* is a reading of the unipotent factor. No metric is used, and no deformation of a material body is implied.

### I.10.ae — The Repeated Eigenvalue Is the Critical Damping

Read: $e^{\theta\tilde Q}=e^{\theta Q_t}(e_t+\theta\vec Q_{\mathrm{nil}})$, a rate times a factor linear in the parameter.

The form $(a+b\theta)e^{\digamma_{\mathrm{prm}}\theta}$ is the solution of a critically damped equation. A second-order linear equation with a repeated characteristic root produces exactly this: an exponential multiplied by a linear function, and the linear term is what distinguishes the critical case from the underdamped and overdamped ones.

The algebra produces the form and not the equation. What the stratum supplies is that the generator has a repeated eigenvalue and a nilpotent part; the form of the exponential follows from that and from nothing else. So a generator in this stratum produces the critical form by construction, and the coefficient of the linear term is the defect.

The reading is that criticality is a spectral type and not a tuning. The usual statement is that critical damping is one value of a parameter. Here it is a stratum: an open set of elements has a repeated eigenvalue and a defect, and the whole set has the same response form. A parameter tuned to criticality lands in a stratum with real dimension six, not on a point.

The boundary. The reading is of the form of the exponential. It supplies no equation of motion, no inertia, no damping constant and no identification of the parameter with time.

### I.10.af — The Double Pole Is the Defective Response

Read: $\tilde Q^{-1}=Q_t^{-1}e_t-Q_t^{-2}\vec Q_{\mathrm{nil}}$.

The two orders are the two halves of the element. The scalar part inverts to first order and the defect to second; as a function of the scalar part the inverse has a double pole, and the coefficient of the second-order term is the defect itself.

The reading is that a resolvent inherits the defect. In a response function the pole structure is the spectrum: a simple pole belongs to a mode and its residue is a projector; a double pole belongs to a defective mode and its residue is a projector plus a nilpotent. So the defect is visible in the derivative of the response and invisible in its value.

The same statement is the powers formula read backwards. $\tilde Q^{n}$ carries the coefficient $n$, so a sum over $n$ of $\tilde Q^{n}$ produces a term with a factor linear in the summation index, and the linear factor is the double pole in the transformed variable.

The boundary. The reading is algebraic. It says what the pole structure of a rational function of a defective element is, and it does not assert that a physical propagator is such a function.

### I.10.ag — Growth Without a Real Part: the Defect Is a Second Source of Non-Unitarity

Read: $\langle e^{\theta\tilde Q}\rangle_{*}=\lvert e^{\theta Q_t}\rvert^{2}(1+\lvert\theta\rvert^{2}\lVert\vec Q_{\mathrm{nil}}\rVert^{2})$.

Two strata, two mechanisms, two shapes. On $\Sigma_{11}$ the growth is exponential in the parameter, and its rate is set by the misalignment of the axis with its Hermitian adjoint, measured by $\lVert\vec U\rVert^{2}>1$. On $\Sigma_{10}$ the growth is $1+\lvert\theta\rvert^{2}\lVert\vec Q_{\mathrm{nil}}\rVert^{2}$, quadratic, with no exponential in it anywhere.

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

### I.10.ai — Two Shears Compose into a Rotation, a Boost or a Complex Motion

The product of two unipotents is the one theorem that moves between the regimes. Its type is decided by one number, the pairing $s$ of the two nilpotent parts, and not by a sign of a mass; the elliptic and the hyperbolic types are both positive pairings. The two worked cases give the sixth roots of unity for $s=\tfrac12$ and the two real reciprocal eigenvalues for $s=-\tfrac12$. A rotation and a boost are the same composition of two shears read on two different intervals of the pairing; the sign of the pairing alone does not separate them.

## The Limits

The rest-frame reading needs the material chart. *Rest frame* is the name of a four-momentum with vanishing spatial part, and a four-momentum is a point of the material sector. In the full algebra the scalar line is the centre minus the origin, and calling it a rest frame is an identification.

The exceptional-point reading is conditional on the operator reading. It says what happens to $L_{\tilde Q}$ and $R_{\tilde Q}$ when the eigenvalues coalesce. It is not a claim that a physical generator is defective, and it supplies no perturbation theory beyond the splitting law.

The non-scalar part is not material. A real four-momentum with $B^{2}=0$ has $\vec p=0$ and lies on the scalar line; the non-scalar part needs a complex null spatial vector. So the exceptional point is a complexified regime, and a construction that keeps every quantity real cannot reach it.

The repeated eigenvalue is not a degeneracy of a state space. A repeated eigenvalue is one element with one eigenvalue and, off the scalar line, one eigendirection. It says nothing about the dimension of a module or about how many states share an energy.

The growth is not amplification of a signal. The Hermitian norm is a norm on the algebra. Its polynomial growth is a statement about the size of the flow of one element, and it is not a statement about the growth of a probability, an amplitude or an instability.

**The identity is in the stratum, so the stratum is not the locus of the defective.** The element that does nothing has a repeated eigenvalue, no defect, and sits in this stratum. Any reading of *degenerate* as *pathological* is refuted by $e_t$.

No dynamics is supplied. The entry describes one element at an instant, the two operators attached to it, its inverse, its powers and its flow. It gives no evolution equation, no rate and no count.

The numerical checks are checks of identities, not of the reading. Every identity above was verified on at most a few hundred elements; the readings are arguments from the identities and stand or fall with them.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the rest frame's own time direction, and the projection read is the value the exceptional point pairs.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian subspace; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

- $\Sigma_{10}=\{N\neq0,\ B^{2}=0\}$ is the spectral cone minus the N-null cone: connected, of complex dimension three and real dimension six, a cone with its apex removed, not simply connected.
- Its elements are exactly the invertibles with a repeated eigenvalue $Q_t$, and on the cone $N=Q_t^{2}$, $\Delta_\Phi=-4B^{2}$.
- The stratum splits into the semisimple scalar line $\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}=0\}$ and the defective non-scalar part $\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}\neq0\}$; the split is by the minimal polynomial and is invisible to the two predicates.
- The scalar line is exactly the centre minus the origin: $L_{\tilde Q}=R_{\tilde Q}=Q_t\mathrm{id}$, the eigenspace is the whole algebra, and every two-term writing is non-unique.
- On the non-scalar part the centraliser is the dual numbers, its only idempotents are $0$ and $e_t$, and no non-trivial corner decomposition is attached to the element.
- A chosen idempotent gives the corner block $J_2(Q_t)$; the flag is the invariant and the splitting of the flag is the representative.
- The one-sided eigenspaces have dimension two each and their joint eigenspace is the line $\mathbb{C}\vec Q_{\mathrm{nil}}$: no joint eigenbasis exists.
- The powers are $Q_t^{n}e_t+nQ_t^{n-1}\vec Q_{\mathrm{nil}}$, the inverse is $Q_t^{-1}e_t-Q_t^{-2}\vec Q_{\mathrm{nil}}$, and the inverse has a double pole in the scalar part.
- The flow stays in the stratum for every parameter and is $e^{\theta Q_t}(e_t+\theta\vec Q_{\mathrm{nil}})$; the Hermitian norm is $\lvert e^{\theta Q_t}\rvert^{2}(1+\lvert\theta\rvert^{2}\lVert\vec Q_{\mathrm{nil}}\rVert^{2})$.
- The stratum is closed under powers and under the flow, and not under products: $480$ of $500$ random pairs left it, and pairs sharing a direction never did.
- The material part of the stratum is the punctured real scalar line; the mass shell meets it at $\pm im\,e_t$, and the exceptional point has no material representative.
- The stratum has the polar word and lacks the eigenbasis, which is the exact complement of the massless stratum.

### What the Reader Should Retain

Invertibility and spectral separation are independent. An element can be an invertible element, generate a flow, admit a polar word, and have no second eigenvalue. The eigenbasis is the one operation that needs two.

A stratum is a pair of truth values and not one behaviour. This stratum contains both the element that does nothing and the element that cannot be diagonalised, and the two predicates cannot tell them apart. Only the minimal polynomial can.

The rest frame is a scalar operator, so the frame is not a function of the momentum. A rest momentum selects nothing: every basis is an eigenbasis, and the two-term writing is a choice made from outside.

**The exceptional point is a coalescence of eigendirections, and it is complexified.** Its symptoms are a square minimal polynomial, a dual-number centraliser, a flag instead of a basis, a double pole and a polynomial flow; its home is a complex null momentum and not a real one.

The product of two non-trivial unipotent elements is a norm-one element whose spectrum is governed by the single number $t=2\operatorname{Sc}(\vec Q_{\mathrm{nil},1}\vec Q_{\mathrm{nil},2})$. The characteristic polynomial is $\lambda^2-(2+t)\lambda+1$, the discriminant is $t(t+4)$, the scalar part is $1+t/2$, and the vector square is $-t(t+4)/4=s(2-s)$ with $s=\vec Q_{\mathrm{nil},1}\cdot\vec Q_{\mathrm{nil},2}=-t/2$.

The product is defective exactly at the two roots $t=0$ and $t=-4$, with the scalar exception $T=e_t$ at $t=0$; at $t=-4$ the product is always $-e_t$ times a non-trivial unipotent, and $-e_t$ itself never occurs. Off the roots the product is N-regular. The N-regular spectrum is on the unit circle exactly for real $t$ in $(-4,0)$, real and reciprocal for real $t$ in $(0,\infty)\cup(-\infty,-4)$, and non-real and reciprocal for non-real $t$.
## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Sigma_{10}=\{N\neq0,\ B^{2}=0\}$ | the stratum, the third of the five parts of the section |
| $\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}=0\}=\mathbb{C}^{\times}e_t$ | the scalar line, the semisimple face |
| $\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}\neq0\}$ | the non-scalar part, $\vec Q_{\mathrm{nil}}^{2}=0$, $\vec Q_{\mathrm{nil}}\neq0$ |
| $Q_t$ | the scalar part, the repeated eigenvalue |
| $\vec Q_{\mathrm{nil}}=\vec Q$ | the defect, a pure nilpotent |
| $u=e_t+\vec Q_{\mathrm{nil}}$ | the unipotent element, $(u-e_t)^{2}=0$ |
| $N=Q_t^{2}$ | the norm on the stratum |
| $\Delta_\Phi=-4B^{2}$ | the discriminant of the characteristic polynomial |
| $e,f=e_t-e$ | a idempotent pair adapted to the defect |
| $\mathsf M_{Q}=J_2(Q_t)$ | the corner block of the element |
| $\mathbb{C}[\tilde Q]\cong\mathbb{C}[\varepsilon]/(\varepsilon^{2})$ | the dual-number centraliser |
| $\tilde Q^{n}=Q_t^{n}e_t+nQ_t^{n-1}\vec Q_{\mathrm{nil}}$ | the powers |
| $\tilde Q^{-1}=Q_t^{-1}e_t-Q_t^{-2}\vec Q_{\mathrm{nil}}$ | the inverse, with a double pole |
| $\langle\tilde X\rangle_{*}=\operatorname{S}(\tilde X\tilde X^{*})$ | the Hermitian norm |
| $\lVert\vec Q_{\mathrm{nil}}\rVert^{2}=\sum_{\imath\in\{x,y,z\}}\lvert\Pi_{\mathrm{nil},k}\rvert^{2}$ | the size of the defect in the Hermitian norm |
| $\tilde P_\Phi=iE e_t+\vec p_\Phi$ | a material four-momentum, $B^{2}=\lvert\vec p\rvert^{2}$ |
| $i\,m\,e_t$ | the rest frame, $Q_t=\pm im$ on the mass shell |
| $\mathbb{B}$ | the biquaternion algebra |
| $\tilde Q=Q_te_t+\vec Q$ | a general element |
| $N(\tilde Q)=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ | the quaternionic norm |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the square of the vector part |
| $\mathbb{B}^{\times}_1=\{N=1\}$ | the norm-one group, $SL_2(\mathbb{C})$ |
| $\vec Q_{\mathrm{nil},i}$ | a non-zero pure nilpotent, $\vec Q_{\mathrm{nil},i}^2=0$ |
| $U_i=e_t+\vec Q_{\mathrm{nil},i}$ | a non-trivial unipotent element |
| $T=U_1U_2$ | the product |
| $t=2\operatorname{Sc}(\vec Q_{\mathrm{nil},1}\vec Q_{\mathrm{nil},2})$ | twice the scalar part of the product of the nilpotent parts |
| $s=\vec Q_{\mathrm{nil},1}\cdot\vec Q_{\mathrm{nil},2}=-t/2$ | the pairing of the nilpotents |
| $p_T(\lambda)=\lambda^2-(2+t)\lambda+1$ | the characteristic polynomial of $T$ |
| $\Delta=t(t+4)=-4B^2(T)$ | the discriminant |
| $Q_t=1+t/2$ | the scalar part of $T$ |
| $B^2(T)=-t(t+4)/4=s(2-s)$ | the vector square of $T$ |
| $2\operatorname{Sc}$ | the doubled scalar part, $2\operatorname{Sc}\tilde Q=2Q_t$ |

## Further Reading

In this category. [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html) is the parent entry and states the two predicates and the four strata. [The N-Regular Radial Stratum: Apotent Elements](the-n-regular-radial-stratum-apotent-elements.html) reads the open stratum, whose boundary at $B^{2}=0$ is this entry; the boost that removes the motion lands here, and the two-mode picture stops here. [The N-Null Radial Stratum: Scaled Idempotent Elements](the-n-null-radial-stratum-scaled-idempotent-elements.html) reads the other mixed stratum, which fails in the opposite description: there the eigenbasis exists and the polar word does not. *The Vacuum and the Nilpotent Ladder* reads the intersection of the two cones, which is the part of the closure that this stratum does not contain and whose nilpotents its inverse and its flow resemble. Both are the entries that follow this one in the menu.

Mathematics. [The N-Regular Non-Radial Stratum: Scaled Unipotent Elements](../articles_maths/the-n-regular-non-radial-stratum-scaled-unipotent-elements.html) is the source; [The Jordan Basis of a Non-Radial Biquaternion](../articles_maths/the-jordan-basis-of-a-non-radial-biquaternion.html) owns the flag and the Jordan basis, and [The Spectrum of a Biquaternion](../articles_maths/the-spectrum-of-a-biquaternion.html) owns the discriminant and the repeated eigenvalue.

The sources of this entry. [Four-Vectors and the Interval](four-vectors-and-the-interval.html) owns the four-momentum chart and the frequency pair. [Rotor, Spin, Pair and Carrier: A Survey of the Closure Block](rotor-spin-pair-and-carrier-a-survey-of-the-closure-block.html) owns the reach of the three carriers, which §*The Reach of the Three Carriers* summarises. [The Exponential and Its Three Pairings](the-exponential-and-its-three-pairings.html) owns the polar word that survives here, together with the exponential and its degenerate boundary. The Rotations, the Boosts and the Groups owns the boost rotor used in §*The Rest Frame Is the Vertex of the Mass Shell*. [Norm and Pairing Conventions](norm-and-pairing-conventions.html) fixes the letters and the inertias.
- [Introduction to the Four Strata of N-Regularity and Radiality](../articles_maths/introduction-to-the-four-strata-of-n-regularity-and-radiality.html), for the norm-one group, the matrix identification $\mathbb{B}^{\times}_1\cong SL_2(\mathbb{C})$ and the polar retraction.
- [Introduction to the Four Strata of N-Regularity and Radiality](../articles_maths/introduction-to-the-four-strata-of-n-regularity-and-radiality.html), for the quaternionic norm, its zero locus and the two norm cases.
- [The N-Regular Non-Radial Stratum: Scaled Unipotent Elements](the-n-regular-non-radial-stratum-scaled-unipotent-elements.html), for the unipotent elements, the scalar line and the non-scalar part.
- [The Complete Polar Decomposition of an N-Regular Biquaternion](../articles_maths/the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the group law on the sector, the product formula $B^2=Q_{t1}^2Q_{t2}^2s(2-s)$ and the two roots $s=0$ and $s=2$.
- [Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone in the Biquaternion Algebra](introduction-to-the-four-strata-of-n-regularity-and-radiality.html), for the nilpotents whose shift by $e_t$ these unipotents are, and their place in the N-null cone.
- [$M_2(\mathbb{C})$ Pauli Representation](../articles_maths/m2c-pauli-representation.html), for the matrix model, the basis images and the isomorphism $\mathbb{B}\cong M_2(\mathbb{C})$.
- [$M_4(\mathbb{C})$ Axis-Free Representation](../articles_maths/m4c-axis-free-representation.html), for $\operatorname{tr}\mathsf{M}_2(\tilde Q)=2Q_t$ and $\det\mathsf{M}_2(\tilde Q)=N(\tilde Q)$.
- [The N-Null Non-Radial Stratum: Nilpotent Elements](the-n-null-non-radial-stratum-nilpotent-elements.html), for the pure nilpotents and the nilpotent stratum.
- [The Plain Bilinear Product](../articles_maths/the-plain-bilinear-product.html), for the algebra, the conjugation and the remarkable subspaces.
