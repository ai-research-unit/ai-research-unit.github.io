# __The Spectrum and the Two Modes (simplified)__

----> <a href="../articles_physics/the-spectrum-and-the-two-modes.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** An element $\tilde Q=Q_te_t+\vec Q$ (scalar part $Q_t$, vector part $\vec Q$) has the spectrum $\eta_{\pm}=Q_t\pm iB$ with $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$, decided by one equation with no matrix — $\eta$ is an eigenvalue exactly when $\tilde Q-\eta e_t$ is not invertible, that is when $(\eta-Q_t)^{2}+B^{2}=0$ — and the single condition $B^{2}\neq0$ is simultaneously distinct eigenvalues, semisimplicity and the existence of an eigenbasis; on $B^{2}=0$, the non-radial cone, the modes coalesce and no basis exists.

**The potency names.** The four classes are the four spectrum shapes: **apotent**, **scaled idempotent**, **scaled unipotent**, **nilpotent**.

## The Load-Bearing Ideas

### 1. The criterion, and the polynomial it produces

$$
\eta\ \text{is an eigenvalue of}\ \tilde Q\iff\tilde Q-\eta e_t\ \text{is not invertible}\iff(\eta-Q_t)^2+B^2=0 .
$$

The proof uses no matrix: if $\tilde Q-\eta e_t$ is invertible the left ideal it generates is the algebra, and if it generates the algebra, injectivity of left multiplication in finite dimension gives a two-sided inverse; the unit condition is decided by the conjugate product $(\tilde Q-\eta e_t)(\tilde Q-\eta e_t)^{\natural}=\bigl((\eta-Q_t)^{2}+B^{2}\bigr)e_t$, a scalar non-zero exactly off the two roots. Hence

$$
p_{\tilde Q}(X)=X^2-2Q_tX+(Q_t^2+B^2),\qquad \eta_{\pm}=Q_t\pm iB,\qquad \eta_{+}+\eta_{-}=2Q_t,\qquad \eta_{+}\eta_{-}=Q_t^2+B^2,
$$

with $X$ the spectral variable; Cayley–Hamilton is the same identity and gives the inverse, $\tilde Q^{-1}=\tilde Q^{\natural}/(Q_t^{2}+B^{2})$ when $Q_t^{2}+B^{2}\neq0$. Eigenspaces are right ideals: for a non-scalar element and an eigenvalue $\eta$, the eigenvectors form $\operatorname{Ann}_\ell(\tilde Q-\eta e_t)$, a non-zero proper right ideal of complex dimension two. Left and right eigenvalues agree, because scalars are central.

### 2. Two branches, four minimal polynomials, and the failure of multiplicativity

| Case | Condition | Spectrum | Spectral decomposition | Eigenbasis |
|---|---|---|---|---|
| regular | $B^{2}\neq0$ | $\{\eta_{+},\eta_{-}\}$ distinct | two terms, unique | exists |
| degenerate | $B^{2}=0$ | $\{Q_t\}$ | one term iff $\vec Q=0$ | every basis iff $\vec Q=0$, else none |

$$
B^2\neq0\iff\eta_{+}\neq\eta_{-}\iff\tilde Q\ \text{semisimple}\iff L_{\tilde Q}\ \text{diagonalisable}.
$$

The condition is not multiplicative, and the two witnesses are $(\vec e_x+i\vec e_y)(\vec e_x-i\vec e_y)=-2i\vec e_z$, taking two cone elements off the cone, and $(e_t+\vec e_x)(e_t-\vec e_x)=2e_t$, taking two regular elements onto it. The regular case is therefore not a subgroup, and the spectral condition is preserved by multiplication in neither direction.

The characteristic polynomial has two coefficients; the minimal polynomial separates what it cannot. The distinct-spectrum and defective cases share $p=(X-Q_t)^{2}+B^{2}$ versus $(X-Q_t)^{2}$, separated only by $m$; the defective and nilpotent rows share $m=(X-Q_t)^{2}$ versus $X^{2}$ up to the scalar shift, separated only by the scalar part. No single invariant does both jobs. On the operators the same discriminant decides between a complex structure and a nilpotent:

$$
L_{\vec Q}^{\,2}=R_{\vec Q}^{\,2}=-B^2\,\mathrm{id},\qquad
m_{L_{\vec Q}}=m_{R_{\vec Q}}=\begin{cases}X^2+B^2,&B^2\neq0,\\ X^2,&B^2=0,\ \vec Q\neq0,\\ X,&\vec Q=0,\end{cases}
$$

so off the cone $J=L_{\vec Q}/B$ satisfies $J^{2}=-\mathrm{id}$ with eigenvalues $\pm iB$, and on the cone the directional part is nilpotent of index two; in commutator form $\mathrm{ad}_{\vec Q}^{\,3}=-4B^{2}\mathrm{ad}_{\vec Q}$, nilpotent exactly on $\mathcal{S}$ (the cone).

### 3. The spectral decomposition, and what the eigenbasis belongs to

Off the cone the root exists, and it is the vector part rescaled to square one:

$$
\vec Z=-\frac{i\vec Q}{B},\qquad \vec Z^2=e_t,\qquad \tilde Q=Q_te_t+iB\vec Z .
$$

The spectral idempotents are the Lagrange idempotents and are unique:

$$
\tilde\Pi_{\mathrm{id},++}=\frac{e_t+\vec Z}{2}=\frac{\tilde Q-\eta_- e_t}{\eta_{+}-\eta_-},\qquad
\tilde\Pi_{\mathrm{id},++}^2=\tilde\Pi_{\mathrm{id},++},\qquad \tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0,\qquad \tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t,\qquad
\tilde Q=\eta_{+}\tilde\Pi_{\mathrm{id},++}+\eta_{-}\tilde\Pi_{\mathrm{id},--}.
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\frac{e_t-\vec Z}{2}=\frac{\tilde Q-\eta_+ e_t}{\eta_{-}-\eta_+},\qquad
\tilde\Pi_{\mathrm{id},--}^2=\tilde\Pi_{\mathrm{id},--},\qquad \tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0,\qquad \tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t,\qquad
\tilde Q=\eta_{+}\tilde\Pi_{\mathrm{id},++}+\eta_{-}\tilde\Pi_{\mathrm{id},--}.
$$

The eigenspaces of $L_{\tilde Q}$ are the right ideals $\ker(L_{\tilde Q}-\eta_{+})=\tilde\Pi_{\mathrm{id},++}\mathbb{B},\quad \ker(L_{\tilde Q}-\eta_{-})=\tilde\Pi_{\mathrm{id},--}\mathbb{B}$, of complex dimension two, and an eigenbasis is one vector in each corner, in which both actions are diagonal: $L_{\tilde Q}=\operatorname{diag}(\eta_{+},\eta_{+},\eta_{-},\eta_{-})$ and $R_{\tilde Q}=\operatorname{diag}(\eta_{+},\eta_{-},\eta_{+},\eta_{-})$. The pair of nilpotents is fixed only up to a reciprocal rescaling $(\mu\vec\Pi_{\mathrm{nil},+-},\mu^{-1}\vec\Pi_{\mathrm{nil},-+})$.

The basis is attached to the direction, not to the element: for $\tilde Q'=a\tilde Q+be_t$ one has $\vec Z'=\vec Z$, $\mathcal{B}(\tilde Q')=\mathcal{B}(\tilde Q)$, $\eta_{\pm}'=a\eta_{\pm}+b$ — the element projects to $[\vec Q]$, and on the fibre $\{a\tilde Q+be_t\}$ the basis is constant while the spectrum is affine. Only the pencil $\operatorname{span}\{e_t,\tilde Q\}$ is diagonalised by that basis.

### 4. The centraliser and the unique semisimple–nilpotent split

The centraliser — the elements commuting with $\tilde Q$ — has three cases: $C(\tilde Q)=\mathbb{C}[\tilde Q]\cong\mathbb{C}\times\mathbb{C}$ of complex dimension two off the cone; the whole algebra $\mathbb{B}$ at a scalar $Q_te_t$; and the dual numbers $\mathbb{C}[\varepsilon]/(\varepsilon^{2})$ for a cone element with $\vec Q\neq0$. The equality $C(\tilde Q)=\mathbb{C}[\tilde Q]$ says the element is nonderogatory, and it fails only at the centre, where the minimal polynomial has degree one and the centraliser has dimension four; the double centraliser returns the subalgebra, except at the centre where $C(\mathbb{B})=\mathbb{C}e_t$.

Every element splits uniquely as a semisimple part plus a commuting nilpotent part, both polynomials in the element:

$$
\tilde Q=\tilde Q_s+\vec Q_{\mathrm{nil}},\qquad \tilde Q_s\vec Q_{\mathrm{nil}}=\vec Q_{\mathrm{nil}}\tilde Q_s,\qquad \tilde Q_s,\vec Q_{\mathrm{nil}}\in\mathbb{C}[\tilde Q],
$$

and the four spectral types are the four positions of the pair.

### 5. The cone: one equation read three ways

$$
\mathcal S=\{B^2=0\}=\{\vec Q^2=0\}=\{\operatorname{disc}p_{\tilde Q}=0\}
$$

— the vector part isotropic, algebraically square-zero, spectrally the two eigenvalues coalesced. It is a cone, not a subspace, and its singular locus is the whole central line: $\mathcal S=\mathbb{C}e_t\times\{\vec Q:\vec Q^{2}=0\}$, of complex dimension $3$ and real dimension $6$, with disjoint exhaustive conditions — $\vec Q=0$, $\vec Q\neq0$ with $Q_t=0$, and $\vec Q\neq0$ with $Q_t\neq0$.

The cone contains units: on it the quaternionic norm is the square of the scalar part, $\langle\tilde Q\rangle_{\natural}=Q_t^{2}$, with $\tilde Q^{-1}=Q_t^{-1}(e_t-\vec Q/Q_t)$ when $Q_t\neq0$. The isotropic line admits no canonical complement; it flags the space instead, $0\subset\mathbb{C}\vec Q\subset\ker L_{\vec Q}=\operatorname{im}L_{\vec Q}\subset\mathbb{B}$ and $0\subset\mathbb{C}\vec Q\subset\vec Q^{\perp}\subset\mathbb{C}^{3}$; a frame adapted to the element splits the flag and the definite Hermitian form selects one such frame, which is a choice of metric and not a consequence of the algebra. The Jordan basis is a pair of blocks, $L_{\tilde Q}=\operatorname{diag}(J_2(Q_t),J_2(Q_t))$ with $J_2(Q_t)=\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}$, and the exponential truncates so there is no frequency: $e^{\theta\tilde Q}=e^{\theta Q_t}(e_t+\theta\vec Q)$, the exponential of every cone element lying in the unit half $\Sigma_{10}$.

### 6. Object and reading: norm and spectrum are independent

The four strata of the two conditions make the independence explicit, with $\langle\cdot\rangle_{\natural}$ the quaternionic norm:

| Sector | $\langle\cdot\rangle_{\natural}$ | $B^{2}$ | Description |
|---|---|---|---|
| $\Sigma_{11}$ | $\neq0$ | $\neq0$ | the generic unit, distinct non-zero eigenvalues |
| $\Sigma_{10}$ | $\neq0$ | $=0$ | the unit of the cone: central elements and scaled unipotents |
| $\Sigma_{01}$ | $=0$ | $\neq0$ | a zero divisor with distinct eigenvalues, one of them zero |
| $\Sigma_{00}$ | $=0$ | $=0$ | the nilpotents, with the origin |

Reversibility and a mode basis are independent: the generic element has both, a massless element has a mode basis without being invertible, a unipotent element is invertible without a mode basis, a nilpotent has neither. The mass is a norm condition, the mode basis a spectral condition, and neither implies the other.

Reality of the spectrum is a property of the sector, not of the algebra. The eigenvalues are $Q_t\pm iB$ and the sign of $B^{2}$ is fixed by the sector: on $\mathbb{B}_{H}$ (quaternion) $B^{2}=q_x^{2}+q_y^{2}+q_z^{2}$ real $\ge0$, so $B$ is real or imaginary and never complex; on $\mathbb{B}_{\Psi}$ (Hermitian) $B^{2}=-(a_x^{2}+a_y^{2}+a_z^{2})$ with real $a_{\imath}$, so $B=i\lvert\vec a\rvert$ and the eigenvalues $Q_t\mp\lvert\vec a\rvert$ are real; on $\mathbb{B}_{\Phi}$ (anti-Hermitian) $B=\lvert\vec a\rvert$ and the eigenvalues are purely imaginary, $i(E\pm\lvert\vec p\rvert)$. Neither sentence uses a matrix or a Hermiticity axiom — each is the sign of a sum of three squares in a real basis. An element that is neither Hermitian nor anti-Hermitian has a complex $B$ and a genuinely complex pair, and no reality statement applies.

Degeneracy is not non-invertibility, and the Hermitian sector meets the cone only on the central line, since $B^{2}=0$ there forces $\vec Q=0$. So a Hermitian element admits only the diabolic degeneracy — minimal polynomial $X-Q_t$, every vector an eigenvector, every complete pair of idempotents, centraliser all of $\mathbb{B}$ — while the exceptional one, with $m=(X-Q_t)^{2}$, one eigenvector, no spectral idempotents and the dual-numbers centraliser, needs a non-Hermitian element. The observable mark is the square-root law alone: $B(\epsilon)=\sqrt{2\epsilon(\vec Q_0,\vec Q_1)}\,(1+O(\epsilon))$, so a linear perturbation gives a square-root response in the eigenvalues; the coefficient depends on the direction, and a direction orthogonal to $\vec Q_0$ gives a higher order.

What the spectrum cannot see. It fixes the trace and the norm and nothing else — the axis $\vec Z$ carries two free complex angles, four real parameters, on which the eigenvalues are silent. Off the cone the similarity class is the unordered spectrum, so the spectrum is complete up to a change of frame and incomplete as an invariant of the element; on the cone the singleton $\{Q_t\}$ carries no information beyond the scalar part, and exactly two classes share it (the central and the non-semisimple class). And the spectrum is copy-blind: $L_{\tilde Q}$ acts on each spinor space with the same two eigenvalues, so knowing a component's frequency says nothing about its copy and knowing the copy says nothing about the frequency — no spectral reading can produce a value label, because the value index is a right eigenvalue.

Two readings of these numbers: the eigenvalue is a complex frequency, and in the convention $e^{-i\eta t}$ one writes $\eta_{\pm}=\omega_\pm-i\gamma_\pm$ with $B=\tfrac{\gamma_--\gamma_+}{2}-\tfrac{i}{2}(\omega_+-\omega_-)$, so the half-gap is $iB$ and not $B$ — the same algebraic number has three sector names (momentum magnitude on the material sector, half-gap on the informational one, complex half-splitting generally); and two eigenvalues are two modes of one element, not two particles, since each eigenspace has multiplicity two on the algebra, the two lightlike coefficients add to twice the energy rather than to the energy, and a second particle would need a second independent element and a second mass-shell condition.

## What the Article Does Not Claim

- The frequency reading is a convention: every statement about oscillation, damping and growth depends on whether evolution is written $e^{-i\eta t}$ or $e^{+i\eta t}$, and the algebra fixes neither.
- The identification of the spectrum with a physical quantity is a sector dictionary; the entry does not claim that a spectral measurement of an arbitrary element has a physical meaning.
- The eigenbasis exists only off the cone — on $\{B^{2}\neq0\}$, open and dense but excluding exactly the loci the physics cares about: rest frames, null fields, exceptional points.
- The normalisation of the nilpotent pair is not canonical, fixed only up to reciprocal rescaling; no numerical claim about a component is invariant.
- The Jordan frame is chosen: the definite Hermitian form selects one pair, a choice of metric.
- The $\sqrt{\epsilon}$ law is generic for a family, not universal.

## Five-Sentence Summary

1. An eigenvalue is a scalar for which $\tilde Q-\eta e_t$ is not invertible, which gives $\eta_{\pm}=Q_t\pm iB$ and the quadratic characteristic polynomial whose coefficients are the trace and the norm.
2. $B^{2}\neq0$ is equivalent to distinct eigenvalues, semisimplicity and diagonalisability, while $B^{2}=0$ is the cone on which the eigenvalues coalesce; the condition is preserved by multiplication in neither direction.
3. Off the cone the root $\vec Z=-i\vec Q/B$ gives unique Lagrange idempotents and a four-corner eigenbasis diagonalising both actions, attached to the direction of the vector part rather than to the element.
4. The centraliser is $\mathbb{C}[\tilde Q]$ off the centre, the semisimple–nilpotent split is unique, and on the cone the norm is $Q_t^{2}$, the basis becomes a Jordan basis, and the exponential truncates with no frequency.
5. Norm and spectrum are independent — four strata $\Sigma_{11}$, $\Sigma_{10}$, $\Sigma_{01}$, $\Sigma_{00}$ — reality of the eigenvalues is a sector sign, and the Hermitian sector admits only diabolic degeneracies with their linear response.

## One-Sentence Version

One equation $(\eta-Q_t)^{2}+B^{2}=0$ carries the whole spectrum, and its discriminant alone separates the two modes from the single degenerate mode, while the norm that decides invertibility is a different condition entirely.

## What This Simplification Omits

- The six Radial worked cases and the five Non-Radial Jordan-basis cases, the Peirce multiplication table and the label table, the detailed similarity classification, the readings I.5.f to I.5.i as separate sections, the Summary of Notation and Further Reading.

Kept: the criterion with its matrix-free proof and conjugate product; the characteristic polynomial, eigenvalue identities, Cayley–Hamilton inverse and eigenspaces as right ideals; the two-branch table with its four equivalences and both non-multiplicativity witnesses; the minimal-polynomial separation; the operator forms with $J^{2}=-\mathrm{id}$ and $\mathrm{ad}^{3}=-4B^{2}\mathrm{ad}$; the root, the Lagrange idempotents, the eigenspace dimensions and the two diagonal forms; the reciprocal rescaling; the direction-versus-element reading with $a\tilde Q+be_t$; the centraliser trichotomy and nonderogatory statement; the semisimple–nilpotent split; the cone with all three dimensions, the conditions inside the Non-Radial strata, $N=Q_t^{2}$, the inverse, the flag, the Jordan blocks and the truncated exponential; the four-stratum table; the sector sign table with both physical cases and the complex-$B$ caveat; the diabolic/exceptional contrast with the $\sqrt{\epsilon}$ law and its direction caveat; the frame-blindness with its parameter count and two-class statement on the cone; the copy-blindness; and both readings with the $iB$ half-gap and the multiplicity-two caution.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the splitting, and the projection read is the two modes.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
