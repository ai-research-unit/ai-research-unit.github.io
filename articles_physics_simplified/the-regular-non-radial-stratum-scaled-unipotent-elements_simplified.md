# __The Regular Non-Radial Stratum: Scaled Unipotent Elements (simplified)__

----> <a href="../articles_physics/the-regular-non-radial-stratum-scaled-unipotent-elements.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** On the stratum $\Sigma_{10}=\{N\neq0,\ B^{2}=0\}$ — the spectral cone minus the null cone — invertibility and spectral separation come apart: an element is invertible, generates a flow and admits a polar word, and yet has no second eigenvalue, so the eigenbasis is the one operation that is missing.

**The potency name.** The stratum is the **scaled unipotent** class: on the scalar line the name is the rest frame, and on the Jordan face it is the exceptional point.

## The Load-Bearing Ideas

### 1. The stratum, and the split the predicates cannot see

Here $N=Q_t^{2}+B^{2}$ (the norm) survives and $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$ (the vector square) does not; on the cone the second predicate fails by hypothesis and the first reduces to the single condition $Q_t\neq0$. So an element of the stratum is an invertible element with $B^{2}=0$, a scalar times a unipotent $Q_t(e_t+\vec Q_{\mathrm{nil}})$ with $\vec Q_{\mathrm{nil}}^{2}=0$, or an invertible element whose two eigenvalues coincide at $Q_t$. The dimension drops by two from the open stratum: complex dimension three and real dimension six against four and eight, Zariski-open inside the cone, connected, a cone with its apex removed, and not simply connected. Over $196$ random elements drawn with $Q_t$ complex and $\vec Q$ a random isotropic vector, the identities $N=Q_t^{2}$ and $(\tilde Q-Q_te_t)^{2}=0$ held to $3.6\times10^{-15}$.

The stratum has two faces,

$$
\Sigma_{10}=\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}=0\}\sqcup\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}\neq0\},\qquad \Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}=0\}=\{Q_te_t\},\qquad \Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}\neq0\}=\{Q_te_t+\vec Q_{\mathrm{nil}},\ \vec Q_{\mathrm{nil}}\neq0\},
$$

| regime | dimension | minimal polynomial | centraliser | spectral idempotent |
| --- | --- | --- | --- | --- |
| the scalar line $\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}=0\}$ | $1$ complex | $X-Q_t$ | all of $\mathbb{B}$ | $e_t$, unique; its refinement is not |
| the non-scalar part $\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}\neq0\}$ | $3$ complex | $(X-Q_t)^{2}$ | the dual numbers $\mathbb{C}[\tilde Q]$ | none |

The split is invisible to the two predicates — both faces have $N\neq0$ and $B^{2}=0$, so no truth value separates them; what separates them is the *minimal polynomial*, linear on the scalar line and the square of a linear factor on the non-scalar part. The scalar line is closed in the stratum and the non-scalar part is open and dense in it: a sequence of non-scalar elements with $\vec Q_{\mathrm{nil}}\to0$ converges to a point of the scalar line, and the limit is not in the non-scalar part. A stratum is a pair of truth values and not one behaviour: this stratum contains both the element that does nothing and the element that cannot be diagonalised, and only the minimal polynomial can tell them apart.

### 2. The scalar line is the centre

The semisimple face is not a slice chosen inside the centre — it *is* the centre minus the origin:

$$
\Sigma_{10}\cap\mathbb{B}_C=\mathbb{B}_C\setminus\{0\}=\Sigma_{10}\cap\{\vec Q_{\mathrm{nil}}=0\},\qquad \mathbb{B}_C=\mathbb{C}e_t .
$$

The identification is two-sided: every non-zero central element has $B^{2}=0$ and $N=Q_t^{2}\neq0$, hence lies in the stratum, and every element of the scalar line is central; the non-scalar part is disjoint from the centre because $\vec Q_{\mathrm{nil}}\neq0$ is not central.

Left multiplication on the centre is a scalar operator: for $\tilde Q=Q_te_t$ the operator $L_{\tilde Q}$ is $Q_t$ times the identity on a four-dimensional space, so its eigenspace is the whole algebra, $L_{\tilde Q}-Q_tI$ has rank zero, and in any idempotent basis the matrix is $Q_tI$. The consequence is sharp: no basis is preferred, every two-term writing is non-unique, and the frame is not a function of the element — a rest momentum selects nothing, and the writing is a choice made from outside.

### 3. The non-scalar part: dual numbers, a flag, no eigenbasis

On the non-scalar part the centraliser is a plane, and it is the dual numbers:

$$
\mathbb{C}[\tilde Q]=\{ae_t+b\vec Q_{\mathrm{nil}}\}=\mathbb{C}[\varepsilon]/(\varepsilon^{2}),\qquad [X,\tilde Q]=0\iff\vec x\times\vec Q_{\mathrm{nil}}=0,
$$

checked over $120$ parallel tests (the commutator vanishing) and $60$ non-parallel ones (it not vanishing), the test vector part drawn at random. The plane contains two idempotents and no more: from $a^{2}=a$ and $2ab=b$ one gets $(a,b)=(0,0)$ or $(1,0)$, so $0$ and $e_t$ are the only idempotents commuting with $\tilde Q$ and no non-trivial pair summing to $e_t$ is attached to the element.

A chosen idempotent $e$ (with $f=e_t-e$) gives the corner form and one block,

$$
e\tilde Qe=Q_te,\quad e\tilde Qf=\vec Q_{\mathrm{nil}},\quad f\tilde Qe=0,\quad f\tilde Qf=Q_tf,\qquad \mathsf M_{Q}=\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}=J_2(Q_t).
$$

The $1$ is a normalisation, not an eigenvalue: it is the coefficient of $\vec Q_{\mathrm{nil}}$ in $\tilde Q=Q_te+1\cdot\vec Q_{\mathrm{nil}}+0\cdot\vec X+Q_tf$, and it can be changed by rescaling the corner generator while the element stays fixed. The form is invariant and the fixing condition is real — the pair $(e,f)$ and the corner vector $\vec X$ are not functions of $\tilde Q$, the four products above are — and over forty random conjugations by invertibles of norm one the transported corner form closed to $5.1\times10^{-14}$. The flag is the invariant and the splitting of the flag is the representative; the one-sided eigenspaces have dimension two each and their joint eigenspace is the line $\mathbb{C}\vec Q_{\mathrm{nil}}$, so no joint eigenbasis exists.

### 4. Powers, inverse, and the double pole

The power is polynomial in the parameter and linear in the defect,

$$
\tilde Q^{n}=Q_t^{n}e_t+nQ_t^{n-1}\vec Q_{\mathrm{nil}},\qquad n\geq1,
$$

the coefficient $n$ being the rung index and not an eigenvalue — it counts how many times the defect has been applied, the same $n$ that appears in a Jordan chain; checked at $n=2,3,4,7,10$ with error $8.0\times10^{-14}$ at $n=10$. Squaring keeps the stratum and doubles the coefficient, $\tilde Q^{2}=Q_t^{2}e_t+2Q_t\vec Q_{\mathrm{nil}}$ with $B^{2}(\tilde Q^{2})=0$ and $N(\tilde Q^{2})=Q_t^{4}=N(\tilde Q)^{2}$.

The inverse is a two-term formula,

$$
\tilde Q^{-1}=Q_t^{-1}e_t-Q_t^{-2}\vec Q_{\mathrm{nil}},
$$

with a diagonal term of order $Q_t^{-1}$ and a nilpotent term of order $Q_t^{-2}$: as a function of the scalar part the inverse has a *double pole* at $Q_t=0$, and the residue of the second-order term is the defect itself. It stays in the stratum, with $B^{2}(\tilde Q^{-1})=0$ and $N(\tilde Q^{-1})=Q_t^{-2}=N(\tilde Q)^{-1}$; measured, $\lvert B^{2}(\tilde Q^{-1})\rvert<3\times10^{-17}$, $\lvert N(\tilde Q^{-1})N(\tilde Q)-1\rvert=2.2\times10^{-16}$, and the formula agreed with the computed inverse to $1.1\times10^{-16}$. A single pole is what a projector gives and a double pole is what a defect gives.

Two elements with the same nilpotent direction multiply inside the stratum, $(Q_te_t+\vec Q_{\mathrm{nil}})(Q'_te_t+\vec Q_{\mathrm{nil}})=QQ'_te_t+(Q_t+Q'_t)\vec Q_{\mathrm{nil}}$, and two with different directions do not, $\Sigma_{10}\cdot\Sigma_{10}\subseteq\Sigma_{10}\cup\Sigma_{11}$, with both alternatives occurring: of $500$ random pairs with independently drawn isotropic directions, $480$ left the stratum for $\Sigma_{11}$ (the apotent stratum), while of $200$ pairs sharing a direction, none left; a shared-direction pair produces the scalar line exactly when $Q_t+Q'_t=0$.

### 5. The truncated exponential and the polynomial growth

The exponential is the truncated kernel, because there is no root and the exponential says so:

$$
e^{\theta\tilde Q}=e^{\theta Q_t}\bigl(e_t+\theta\vec Q_{\mathrm{nil}}\bigr)=e^{\theta Q_t}e_t+\theta e^{\theta Q_t}\vec Q_{\mathrm{nil}},
$$

which is in the stratum for every $\theta$. The kernel is not oscillatory: on the open stratum the root $\vec U=\vec Q/B$ exists and the exponential is a rotation by $B\theta$ about that axis, whereas here $B=0$, the root and the axis are undefined, and the second term grows linearly in $\theta$ instead of turning — the two terms being a rate (the scalar part transported) and a shear (the defect transported and multiplied by the elapsed parameter). There is no frequency, because there is no second eigenvalue to differ from the first and produce one; and the Fourier reading degenerates with the root, the transform existing while its characters do not oscillate in the defective direction.

The Hermitian norm of the flow is quadratic in the parameter,

$$
\bigl\langle e^{\theta\tilde Q}\bigr\rangle_{*}=\lvert e^{\theta Q_t}\rvert^{2}\bigl(1+\lvert\theta\rvert^{2}\lVert\vec Q_{\mathrm{nil}}\rVert^{2}\bigr),\qquad \lVert\vec Q_{\mathrm{nil}}\rVert^{2}=\sum_{\imath\in\{x,y,z\}}\lvert\Pi_{\mathrm{nil},\imath}\rvert^{2}\geq0 .
$$

With $Q_t=2i$ and $\vec Q_{\mathrm{nil}}=\vec e_x+i\vec e_y$, so that $\lVert\vec Q_{\mathrm{nil}}\rVert^{2}=2$, the computed values at $\theta=0.5,1,2,4,8$ were $1.5$, $3$, $9$, $33$, $129$, and $1+2\theta^{2}$ reproduces each exactly; for a complex scalar part the same parenthesis multiplies $\lvert e^{\theta Q_t}\rvert^{2}$, with agreement to $10^{-13}$ at $\theta=8$ where the norm is $1.4\times10^{11}$. The growth is polynomial even when the scalar part is imaginary: for $Q_t=2i$ the first factor is a pure phase of modulus one and the norm still grows as $1+2\theta^{2}$ — the defect alone is a source of growth, needing no real part and no non-normality. On a material element it cannot occur, because there $B^{2}=\lvert\vec p\rvert^{2}$ vanishes only at $\vec p=0$, where $\vec Q_{\mathrm{nil}}=0$ and the parenthesis is $1$.

| stratum | source of growth | form of the growth |
| --- | --- | --- |
| $\Sigma_{11}$, complex eigenvalue | non-normality, $\lVert\vec U\rVert^{2}>1$ | exponential in the parameter |
| $\Sigma_{10}$, non-scalar part | defect, $\vec Q_{\mathrm{nil}}\neq0$ | polynomial, quadratic in the parameter |

The first is a tilted axis and the second a coalesced one; a reader who knows only the first will misread the second, since a growing norm is usually taken as evidence of a complex eigenvalue and here the eigenvalue may be pure imaginary while the norm still grows. What distinguishes them is the *shape* of the growth in the parameter, not its presence.

### 6. The material part is one real line

The material case is *the rest frame and the exceptional point*: the rest frame is the material point and the exceptional point needs a complex momentum.

On the material sector the vector square is a sum of three real squares, $B^{2}=\lvert\vec p\rvert^{2}\geq0$, and a definite form has no non-zero isotropic vector, so $B^{2}=0$ forces $\vec p=0$:

$$
\Sigma_{10}\cap\mathbb{B}_\Phi=\{i\,q'_te_t:\ q'_t\in\mathbb{R}^{\times}\},
$$

of real dimension one inside a stratum of real dimension six — checked over $2000$ random real momenta, none of which had $B^{2}=0$ except those with $\vec p=0$, which the sample did not contain. The timelike mass shell meets it in two points, $N=-m^{2}\Rightarrow Q_t=\pm im$, so it touches at $\pm im\,e_t$: the positive-energy and negative-energy rest frames, and nothing else.

The stratum loses five of its six real dimensions when the element is required to be material: four are the direction of the isotropic vector, which has no real representative, and one is the phase of the scalar part, fixed to the two mass-shell points. The timelike branch of the open stratum is a hyperboloid whose vertex lies here,

$$
\overline{\bigl\{\tilde P_\Phi\in\Sigma_{11}:\ \lvert\vec p\rvert<\lvert E\rvert\bigr\}}\cap\Sigma_{10}=\bigl\{\pm im\,e_t\bigr\},
$$

and the boost that removes the motion lands exactly here: on the open stratum the rapidity $\theta_{\mathrm{rap}}=\operatorname{artanh}(\lvert\vec p\rvert/E)$ is the unique parameter at which the vector part vanishes, and the element it produces is $im\,e_t$. So the rest frame is not a separate object but the endpoint of the boost; the vertex is fixed by every rotation — rotations act on the vanishing vector part, hence fix the whole line — and is reached by exactly one boost from every timelike momentum. The material part of the stratum is at once the fixed set of the rotation group and the endpoint of the boost orbit of every timelike momentum.

The non-scalar part has no real representative:

$$
\vec Q_{\mathrm{nil}}^{2}=0,\ \vec Q_{\mathrm{nil}}\neq0,\ \vec Q_{\mathrm{nil}}=\vec p\ \text{real}\ \Longrightarrow\ \lvert\vec p\rvert^{2}=0\ \Longrightarrow\ \vec p=0,
$$

so a defective element is a complexified momentum whose spatial part is non-zero and has vanishing square — the mass-shell equation solved off the real slice. The algebraic statement is exact: the exceptional point is reached by complexifying the momentum, not by boosting a real one; a real momentum is a point of the open stratum or of the rest line and never of the non-scalar part. Hence the discipline: any physics claimed to sit on the non-scalar part must exhibit a complex momentum, a complex wave vector or a complex parameter, since a construction keeping every quantity real cannot land here however it is tuned — a theorem about the algebra, not a hypothesis about the world.

### 7. Which carriers reach the stratum

| carrier | dimension | invariant on it | intersection with $\Sigma_{10}$ |
| --- | --- | --- | --- |
| the centre $\mathbb{C}e_t$ | $2$ real | $B^{2}=0$ everywhere, $N=Q_t^{2}$ | the whole punctured line $\mathbb{C}^{\times}e_t$ |
| the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ | $4$ real | $N=0$ everywhere | empty |
| the material sector $\mathbb{B}_\Phi$ | $4$ real | both vary | the real line $\{i\,q'_te_t\}$ |

The centre is the semisimple face and not a part of it, exact in both directions, and it is the only one of the three intersections that is a whole carrier. The ideals are empty because of the norm: every member of $S_\pm$ has $N=0$ and the stratum requires $N\neq0$, and the norm is multiplicative and vanishes on every member, so no product or sum inside the carrier repairs it — no value of a spinor is at rest, and the rest frame belongs to the sum $S_++S_-=\mathbb{B}$ and to neither summand.

The stratum has the polar word and lacks the eigenbasis, the exact complement of the massless stratum: the two mixed strata are the two ways for the two descriptions to fail, and each fails where the other holds.

## The Product of Two Unipotent Elements

**Claim.** The product of two unipotents $T=U_+U_-$ leaves the norm-one wall; it is regular exactly when $s=\vec\Pi_{\mathrm{nil},+-}\cdot\vec\Pi_{\mathrm{nil},-+}\notin\{0,2\}$, and its type (elliptic, hyperbolic, complex) is decided by the sign of $s(2-s)$.

- $Q_t=1-s$ and $B^2=s(2-s)$; one number decides both invariants.
- $0<s<2$ real: elliptic, a rotation; $s<0$ or $s>2$: hyperbolic, a boost; $s$ not real: a complex motion.
- $s=0$: the identity or a shear; $s=2$: minus a shear.
- The image theorem: every element of the norm-one group except $-e_t$ is a product of two non-trivial unipotents.

| $s$ | type | physics name |
| --- | --- | --- |
| $0<s<2$ | elliptic | a rotation |
| $s<0$ or $s>2$ | hyperbolic | a boost |
| $s$ not real | neither | a complex motion |

## The Two Halves of the Stratum

**Hermitian ($\mathbb{B}_{\Psi}$).** $\tilde Q=q_t e_t$ with $q_t\neq0$: the real scalar line only, with the repeated eigenvalue $\{q_t\}$ and $N=q_t^2>0$. Informational reading: the scalar clock, one eigenvalue and no second mode.

**Anti-Hermitian ($\mathbb{B}_{\Phi}$).** $\tilde Q=i q'_t e_t$ with $q'_t\neq0$: the imaginary scalar line, with $N=-q'_t{}^2<0$. The non-scalar non-scalar part is mixed and lies in neither half.

Multiplication by $i$ swaps the halves and preserves the stratum: $N(i\tilde Q)=-N(\tilde Q)$, $B^2(i\tilde Q)=-B^2(\tilde Q)$.

**The two slices.** The material slice is the anti-Hermitian scalar line read as the rest frame; the informational slice is the Hermitian scalar line.

## What the Article Does Not Claim

- The repeated eigenvalue is not a degeneracy of a state space: one element, one eigenvalue, one eigdirection off the scalar line.
- The growth is not amplification of a signal: it is the size of the flow of one element, not of a probability, amplitude or instability.
- The identity is in the stratum, so the stratum is not the locus of the defective; any reading of *degenerate* as *pathological* is refuted by $e_t$.
- The exceptional-point reading is conditional on the operator reading and is no claim that a physical generator is defective.
- No dynamics is supplied: no evolution equation, no rate and no count; the numerical checks are checks of identities.
- The rest-frame reading needs the material chart; in the full algebra the scalar line is only identified with a rest frame.

## Five-Sentence Summary

1. The stratum $\{N\neq0,B^{2}=0\}$ holds the invertibles with a repeated eigenvalue, of complex dimension three, and it splits by the minimal polynomial into a scalar line and a non-scalar part that the two predicates cannot distinguish.
2. The scalar line is exactly the centre minus the origin, so left multiplication there is a scalar operator with the whole algebra as eigenspace and the frame is not a function of the element.
3. On the non-scalar part the centraliser is the dual numbers, the only idempotents are $0$ and $e_t$, the corner block is $J_2(Q_t)$ with a flag but no basis, and no joint eigenbasis exists.
4. The powers are $Q_t^{n}e_t+nQ_t^{n-1}\vec Q_{\mathrm{nil}}$, the inverse has a double pole in the scalar part, the flow is the truncated exponential $e^{\theta Q_t}(e_t+\theta\vec Q_{\mathrm{nil}})$ and its Hermitian norm grows polynomially as $1+\lvert\theta\rvert^{2}\lVert\vec Q_{\mathrm{nil}}\rVert^{2}$.
5. The material part is the punctured real scalar line, met by the mass shell at $\pm im\,e_t$ — the rest frame as the vertex and the endpoint of one boost — while the exceptional point requires a complex isotropic momentum and has no real representative.

## One-Sentence Version

Where the norm survives and the splitting does not, invertibility and diagonalisability come apart: the rest frame is a scalar operator that prefers no basis, and the exceptional point is a defective complex isotropic direction with a flag instead of an eigenbasis.

## What This Simplification Omits

- The source table of mathematical articles, most of the interpretation labels I.10.y–I.10.ah, the detailed Jordan-basis and annihilator constructions, and the Summary of Notation and Further Reading.

Kept: the stratum definition with both predicates and the $Q_t\neq0$ reduction; all five descriptions; the dimension drop; the $196$-element check with $3.6\times10^{-15}$; the two-face split with the two-row table, the minimal-polynomial criterion, the closure of the scalar line and the density of the non-scalar part; the identity of the scalar line with the punctured centre in both directions; the scalar operator with the four-dimensional eigenspace and the unfixed frame; the dual-number centraliser with the commutator criterion and the $120$/$60$ checks; the two-idempotent restriction with $(a,b)=(0,0)$ or $(1,0)$; the Peirce form with all four products and $J_2(Q_t)$, the normalisation remarks, the $5.1\times10^{-14}$ conjugation check and the flag-versus-basis statement with the two-dimensional one-sided eigenspaces; the power formula with the rung index and the $8.0\times10^{-14}$ check; the squaring identities; the inverse with the double pole, the residue, all three numerical bounds and the single-versus-double pole remark; the product law with both cases and the $480$ of $500$ and $200$-pair counts plus the $Q_t+Q'_t=0$ condition; the truncated exponential with the two-term reading and the loss of the Fourier characters; the polynomial norm with $\lVert\vec Q_{\mathrm{nil}}\rVert^{2}$, the five computed values, $1+2\theta^{2}$, the $10^{-13}$ check at $1.4\times10^{11}$ and the pure-imaginary case; the two-row growth comparison and the shape criterion; the material line with the definiteness argument, the $2000$-momentum check and the $\pm im$ mass-shell points; the dimension loss with its four-plus-one accounting; the vertex as closure, as fixed set and as boost endpoint with $\theta_{\mathrm{rap}}$; the complex-isotropy computation with the discipline; the three-carrier table with the empty ideals and the $S_++S_-$ remark; the complement statement; all six disclaimers; and the product of two unipotent elements with its criterion, worked cases, image theorem and shear-to-rotation-or-boost readings.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the rest frame's own time direction, and the projection read is the value the exceptional point pairs.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian subspace; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
