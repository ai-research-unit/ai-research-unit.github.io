# __The Eigenbasis of a Radial Biquaternion__

## Introduction

The eigenbasis of a biquaternion is a basis of the algebra that depends on the biquaternion. It exists exactly when the two eigenvalues are distinct, that is when $B^2\neq0$, and it is the coordinate system in which left multiplication by the element is diagonal. The companion article *The Spectrum of a Biquaternion* gives the eigenvalues and the eigenspaces. This article constructs it, proves that the normalised representative is unique once a normalisation is fixed, proves that every biquaternion has a unique expansion in it, and reads the spinor spaces and the corner index in it. In the Peirce reading of *The Spectral Bases as Peirce Bases*, the eigenbasis is the Peirce basis of the spectral pair of the root $\vec{Ζ}$. Off the normal locus the pair is determined up to sign by the element itself; on the normal locus a chart is required.

The construction has three steps. The root $\vec{Ζ}=-i\vec Q/B$ is a pure square root of $e_t$ and carries the two spectral idempotents $\tilde\Pi_{\mathrm{id},++}=(e_t+\vec{Ζ})/2,\quad \tilde\Pi_{\mathrm{id},--}=(e_t-\vec{Ζ})/2$. The two mixed spectral corners are complex lines, and a generator $\vec\Pi_{\mathrm{nil},-+}$ of one of them determines a generator $\vec\Pi_{\mathrm{nil},+-}$ of the other by the product condition $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$. The pair is then determined up to the reciprocal rescaling $\vec\Pi_{\mathrm{nil},-+}\mapsto\mu\vec\Pi_{\mathrm{nil},-+}$, $\vec\Pi_{\mathrm{nil},+-}\mapsto\mu^{-1}\vec\Pi_{\mathrm{nil},+-}$. A normalisation fixes $\mu$, and with the normalisation fixed the quadruple

$$
\mathcal{B}(\tilde Q)=(\tilde\Pi_{\mathrm{id},++},\ \vec\Pi_{\mathrm{nil},+-},\ \vec\Pi_{\mathrm{nil},-+},\ \tilde\Pi_{\mathrm{id},--})
$$

is unique. The construction uses only $B^2\neq0$, so it covers the whole Radial pair $\Sigma_{11}\cup\Sigma_{01}$; on $\Sigma_{01}$ one eigenvalue is zero and the basis still exists.

The pair is fixed by a **normalisation**, a rule that selects one representative of each orbit of the reciprocal rescaling. Two rules are used in this article. **The chart** is the transverse-vector construction with a fixed auxiliary vector; it is the rule of the displayed formulas, of the worked example and of every table. **The frame choice** is the antisymmetric part of the sesquilinear square,

$$
\Omega=\tfrac12\bigl(\tilde Q^*\tilde Q-\tilde Q\tilde Q^*\bigr)=\vec Q\times\overline{\vec Q},
$$

which is a nonzero pure element with $i\Omega$ real and $(\Omega,\vec Q)=0$ exactly on the complement of the normal locus. There the real unit vector $n=i\Omega/|\Omega|$ gives the pair $\vec\Pi_{\mathrm{nil},-+}=-i\,\tilde\Pi_{\mathrm{id},--} n\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},+-}=-i\,\tilde\Pi_{\mathrm{id},++} n\tilde\Pi_{\mathrm{id},--}$ with no auxiliary vector, and the only remaining freedom is the sign of $n$.

The two rules differ by a reciprocal rescaling, $\vec\Pi_{\mathrm{nil},\mathrm{chart},+-}=\mu\,\vec\Pi_{\mathrm{nil},\mathrm{frame},+-}$ and $\vec\Pi_{\mathrm{nil},\mathrm{chart},-+}=\mu^{-1}\vec\Pi_{\mathrm{nil},\mathrm{frame},-+}$. The two matrices are related by the diagonal similarity $\mathsf M_{\mathrm{chart}}=\operatorname{diag}(1,\mu^{-1})\,\mathsf M_{\mathrm{frame}}\operatorname{diag}(1,\mu)$, so the determinant, the trace and the spectrum do not depend on the rule. On the normal locus, which contains the Hermitian elements and has real codimension two, the frame choice does not exist, and the chart remains the only rule. Both statements are proved in §*The Frame Choice from the Antisymmetric Part*.

The basis has a further property that is easy to miss: it depends on $\tilde Q$ only through the complex line spanned by the vector part. The elements $\tilde Q$ and $a\tilde Q+b e_t$, with $a\neq0$, share the same eigenbasis, while their eigenvalues move affinely. The eigenbasis is therefore attached to a point of $\mathbb{P}^2$, not to a point of $\mathbb{B}$.

The second part of the article reads spinors and the corner index in this basis. The two minimal left ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ are the two spinor copies. Each has a basis made of one idempotent and one nilpotent of $\mathcal{B}(\tilde Q)$, and left multiplication by $\tilde Q$ acts on each by the same diagonal matrix $\operatorname{diag}(\lambda_+,\lambda_-)$. Chirality is a right-multiplication label, not a left eigenvalue: the two gradings are independent, and the four basis vectors are the four basis operators of their grid.

**Notation.** An element is $\tilde Q=Q_te_t+\vec Q$, with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ and $\vec Q^2=-B^2e_t$, where

$$
B^2=Q_x^2+Q_y^2+Q_z^2.
$$

The number $B$ is a fixed complex square root of $B^2$; the other root exchanges the two labels. A general element is written $\tilde Q_2=Q_{2,t}e_t+\vec Q_2$; the subscript distinguishes it from the fixed element $\tilde Q$ whose eigenbasis is constructed. The plain product is the associative product of $\mathbb{B}$, with unit $e_t$, quaternion conjugation $\tilde Q^{\natural}=Q_t-\vec Q$ and Hermitian conjugation $\tilde Q^*=\overline{Q}_t-\overline{\vec Q}$. Twice the scalar part is $2\operatorname{Sc}(\tilde Q_2)=2Q_{2,t}$, and $\langle\tilde Q_2\rangle_{\natural}=\operatorname{Sc}(\tilde Q_2^{\natural}\tilde Q_2)$ is the scalar of $\tilde Q_2^{\natural}\tilde Q_2$. The spectral corners of a pair of idempotents are $\mathbb{B}_{st}=\tilde\Pi_{\mathrm{id},s}\mathbb{B}\tilde\Pi_{\mathrm{id},t}$. The letters $L_{\tilde Q_2}$ and $R_{\tilde Q_2}$ denote left and right multiplication by $\tilde Q_2$.

## The Spectral Condition and the Root

**Radiality is the single hypothesis of the construction. It produces the root and the two idempotents, and nothing else is needed.**

### The Radial Sector

The condition $B^2\neq0$ defines the Radial pair $\Sigma_{11}\cup\Sigma_{01}$, the complement of the non-radial cone $\mathcal S$. On it the two eigenvalues are distinct, the minimal polynomial is squarefree, and the spectral decomposition exists. Whether an eigenvalue vanishes is irrelevant to the construction: on $\Sigma_{01}$ one eigenvalue is zero and the formulas below treat both strata together.

On $B^2=0$ the element is $Q_te_t+\vec Q$ with $\vec Q^2=0$. For $\vec Q\neq0$ its minimal polynomial is $(X-Q_t)^2$, so $L_{\tilde Q}$ has a two-dimensional eigenspace and no eigenbasis; on the scalar line $\vec Q=0$, $L_{\tilde Q}$ is scalar, so every basis is admissible and none is selected. At the origin the same holds. The construction below therefore covers exactly $B^2\neq0$.

### The Root

**Proposition (the root).** Let $B^2\neq0$ and

$$
\vec{Ζ}=-\frac{i\vec Q}{B}.
$$

Then $\vec{Ζ}$ is pure, $\vec{Ζ}^2=e_t$, and

$$
\tilde Q=Q_te_t+iB\vec{Ζ}.
$$

*Proof.* Since $\vec Q^2=-B^2e_t$, one has $\vec{Ζ}^2=(-i)^2\vec Q^2/B^2=-(-B^2e_t)/B^2=e_t$. The element is pure because $\vec Q$ is pure. The last identity is $\vec Q=iB\vec{Ζ}$.

The root is the vector part scaled to square $e_t$, up to the factor $-i$. It depends on $\vec Q$ only through its direction: replacing $\vec Q$ by $a\vec Q$ and $B$ by $aB$ leaves $\vec{Ζ}$ unchanged.

### The Idempotents

**Theorem (the spectral idempotents).** With $\vec{Ζ}$ as above, put

$$
\tilde\Pi_{\mathrm{id},++}=\frac{e_t+\vec{Ζ}}{2},\qquad
\tilde\Pi_{\mathrm{id},--}=\frac{e_t-\vec{Ζ}}{2}.
$$

Then $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ are non-zero idempotents, orthogonal, complete, and

$$
\tilde Q\tilde\Pi_{\mathrm{id},++}=\lambda_+\tilde\Pi_{\mathrm{id},++},\qquad
\lambda_+=Q_t+ iB,\qquad
\tilde Q=\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--}.
,\qquad 
\tilde Q\tilde\Pi_{\mathrm{id},--}=\lambda_-\tilde\Pi_{\mathrm{id},--},\qquad
\lambda_-=Q_t- iB,\qquad
\tilde Q=\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--}.
$$

*Proof.* The idempotence is $\tilde\Pi_{\mathrm{id},++}^2=(e_t+2\vec{Ζ}+\vec{Ζ}^2)/4=\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^2=(e_t-2\vec{Ζ}+\vec{Ζ}^2)/4=\tilde\Pi_{\mathrm{id},--}$, the orthogonality is $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=(e_t-\vec{Ζ}^2)/4=0$, and the sum is $e_t$. The action is

$$
\tilde Q\tilde\Pi_{\mathrm{id},++}=(Q_te_t+iB\vec{Ζ})\frac{e_t+\vec{Ζ}}{2}
=\frac{(Q_t+iB)(e_t+\vec{Ζ})}{2}=\lambda_+\tilde\Pi_{\mathrm{id},++},
$$

and the other sign is the same. Adding the two identities gives the decomposition.

**Corollary (Lagrange form).** The idempotents are

$$
\tilde\Pi_{\mathrm{id},++}=\frac{\tilde Q-\lambda_- e_t}{\lambda_+-\lambda_-},
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\frac{\tilde Q-\lambda_+ e_t}{\lambda_--\lambda_+},
$$

and they are the unique spectral idempotents of $\tilde Q$.

*Proof.* The Lagrange form is the identity $\tilde Q-\lambda_- e_t=+ 2iB\tilde\Pi_{\mathrm{id},++},\quad \tilde Q-\lambda_+ e_t=- 2iB\tilde\Pi_{\mathrm{id},--}$. For uniqueness, the minimal polynomial $(X-\lambda_+)(X-\lambda_-)$ is squarefree, so the spectral idempotents are the two idempotents of $\mathbb{C}[\tilde Q]\cong\mathbb{C}\times\mathbb{C}$, and they are determined by $\tilde Q$.

### The Two Branches

Replacing $B$ by $-B$ replaces $\vec{Ζ}$ by $-\vec{Ζ}$. This exchanges $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ and exchanges $\lambda_+$ and $\lambda_-$. The unordered pair of idempotents and the unordered spectrum are unchanged. The branch is therefore a labelling choice, not a second construction; throughout the article the square root is fixed by the convention of the chart, and the labels follow from it.

## The Corners and the Nilpotents

**The two idempotents split the algebra into four one-dimensional corners. The diagonal corners contain the idempotents; the mixed corners are the two lines on which the nilpotents live.**

### The Spectral Corners

**Definition (corners).** For $s,t\in\{+,-\}$ put

$$
\mathbb{B}_{st}=\tilde\Pi_{\mathrm{id},s}\mathbb{B}\tilde\Pi_{\mathrm{id},t}=\{\tilde Q_2:\ \tilde\Pi_{\mathrm{id},s}\tilde Q_2=\tilde Q_2,\ \tilde Q_2\tilde\Pi_{\mathrm{id},t}=\tilde Q_2\}.
$$

The corner rule is

$$
\mathbb{B}_{st}\mathbb{B}_{uv}\subseteq\delta_{tu}\mathbb{B}_{sv}.
$$

Each corner is a complex line, and the direct sum is the algebra:

$$
\mathbb{B}=\mathbb{B}_{++}\oplus\mathbb{B}_{+-}\oplus\mathbb{B}_{-+}\oplus\mathbb{B}_{--}.
$$

In the eigenbasis of the next section the four corners are spanned by the four basis vectors. The two diagonal corners are spanned by the idempotents themselves:

$$
\mathbb{B}_{++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++},\qquad
\mathbb{B}_{--}=\mathbb{C}\tilde\Pi_{\mathrm{id},--}.
$$

The two mixed corners are the ones that carry the nilpotents:

$$
\mathbb{B}_{+-}=\mathbb{C}\vec\Pi_{\mathrm{nil},+-},\qquad
\mathbb{B}_{-+}=\mathbb{C}\vec\Pi_{\mathrm{nil},-+}.
$$

The order of the indices is fixed by $\mathbb{B}_{+-}=\tilde\Pi_{\mathrm{id},++}\mathbb{B}\tilde\Pi_{\mathrm{id},--}$: the first index is the left multiplication side, the second the right multiplication side.

**Peirce reading.** The pair of idempotents together with the two mixed generators is a Peirce basis of the pair in the sense of *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*; the spectral corners are its four corners. The pair is the Peirce pair of the root $\vec{Ζ}$ (see *The Spectral Bases as Peirce Bases*), and the reciprocal rescaling of §*The Normalisation of the Pair* is the Peirce frame group.

### The Nilpotent Pair

**Lemma (one generator determines the other).** Let $0\neq u\in\mathbb{B}_{-+}$. Then there is a unique $v\in\mathbb{B}_{+-}$ with $uv=\tilde\Pi_{\mathrm{id},--}$. It satisfies

$$
vu=\tilde\Pi_{\mathrm{id},++},\qquad v^2=0.
$$

*Proof.* The map $\mathbb{B}_{+-}\to\mathbb{C}\tilde\Pi_{\mathrm{id},--}$, $x\mapsto ux$, is linear between complex lines. It is non-zero: if $u\mathbb{B}_{+-}=0$, then for every $b\in\mathbb{B}$ the element $\tilde\Pi_{\mathrm{id},+b}\tilde\Pi_{\mathrm{id},--}$ lies in $\mathbb{B}_{+-}$, so $u\tilde\Pi_{\mathrm{id},+b}\tilde\Pi_{\mathrm{id},--}=0$; since $u\tilde\Pi_{\mathrm{id},++}=u$, this gives $u\mathbb{B}\tilde\Pi_{\mathrm{id},--}=0$. Multiplying on the left by $\mathbb{B}$ gives $\mathbb{B}u\mathbb{B}\tilde\Pi_{\mathrm{id},--}=0$, contradicting the simplicity of $\mathbb{B}$ and $\tilde\Pi_{\mathrm{id},--}\neq0$. A non-zero linear map between lines is an isomorphism, so a unique $v$ maps to $\tilde\Pi_{\mathrm{id},--}$. Then $u(vu)=(uv)u=u$, and $vu\in\mathbb{C}\tilde\Pi_{\mathrm{id},++}$, so $vu=\tilde\Pi_{\mathrm{id},++}$. Finally $v^2\in\mathbb{B}_{+-}\mathbb{B}_{+-}=0$.

**Theorem (the pair).** Let $0\neq\vec\Pi_{\mathrm{nil},-+}\in\mathbb{B}_{-+}$ and let $\vec\Pi_{\mathrm{nil},+-}\in\mathbb{B}_{+-}$ be the element of the lemma. Then

$$
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},\qquad
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}^2=0.
,\qquad 
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},\qquad
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},+-}^2=0.
$$

Conversely, every pair with these three properties arises this way, and every admissible pair is obtained from $(\vec\Pi_{\mathrm{nil},-+},\vec\Pi_{\mathrm{nil},+-})$ by the reciprocal rescaling

$$
\vec\Pi_{\mathrm{nil},-+}\longmapsto\mu\vec\Pi_{\mathrm{nil},-+},\qquad
\vec\Pi_{\mathrm{nil},+-}\longmapsto\mu^{-1}\vec\Pi_{\mathrm{nil},+-},\qquad
\mu\in\mathbb{C}^{\times}.
$$

*Proof.* The three identities are the lemma. Conversely, a pair with these properties has $(\mu\vec\Pi_{\mathrm{nil},-+})(\mu^{-1}\vec\Pi_{\mathrm{nil},+-})=\tilde\Pi_{\mathrm{id},--}$, and the mixed corners are lines, so every pair is of this form.

**Remark (the residual freedom).** The theorem says that the algebraic data determine the pair only up to one complex scalar. The scale is not a property of the element; it is the freedom of choosing a generator in the one-dimensional corner.

## The Normalisation of the Pair

**A normalisation is a rule that selects one pair in each orbit of the reciprocal rescaling. The lemma leaves the scale free; a normalisation fixes it, either by an auxiliary vector or by the antisymmetric part of the element itself.**

### The Transverse-Vector Construction

**A fixed auxiliary vector turns the lemma into a formula. Every pure $V$ with $V_\perp^2\neq0$ produces an admissible pair.**

Let $V$ be pure and put

$$
V_\perp=V-\frac{(V,\vec Q)}{B^2}\vec Q,\qquad
(V,\vec Q)=V_xQ_x+V_yQ_y+V_zQ_z,
$$

so that $V_\perp$ is the projection of $V$ on the orthogonal complement of $\vec Q$. Then

$$
V_\perp^2=V^2+\frac{(V,\vec Q)^2}{B^2},
$$

and $V_\perp^2\neq0$ means that the projection $V_\perp$ is not isotropic. For a pure $V$ the square $V^2=-(V,V)e_t$ is central, so $V_\perp^2$ is a scalar, and the same symbol denotes that scalar.

**Proposition (the pair from a transverse vector).** Let $V$ be pure with $V_\perp^2\neq0$, and put

$$
u_+=\tilde\Pi_{\mathrm{id},-V}\tilde\Pi_{\mathrm{id},++},\qquad
u_-=\tilde\Pi_{\mathrm{id},+V}\tilde\Pi_{\mathrm{id},--}.
$$

Then $u_\pm\neq0$ and

$$
u_+u_-=V_\perp^2\,\tilde\Pi_{\mathrm{id},--},\qquad
u_-u_+=V_\perp^2\,\tilde\Pi_{\mathrm{id},++}.
$$

Consequently, for either square root $\alpha$ of $V_\perp^2$,

$$
\vec\Pi_{\mathrm{nil},-+}=\frac{u_+}{\alpha},\qquad
\vec\Pi_{\mathrm{nil},+-}=\frac{u_-}{\alpha}
$$

is an admissible pair.

*Proof.* Write $V=V_\parallel+V_\perp$, with $V_\parallel=((V,\vec Q)/B^2)\vec Q$ proportional to $\vec Q$ and hence commuting with $\vec{Ζ}$. The component $V_\parallel$ commutes with both idempotents, so it contributes only to the diagonal corners and drops out of $u_\pm$. For $V_\perp$ one expands

$$
u_\pm=\frac12\left(V_\perp\pm V_\perp\times\vec{Ζ}+(V_\perp,\vec{Ζ})\vec{Ζ}\right),
$$

using $V_\perp\times\vec{Ζ}=\tfrac12(V_\perp\vec{Ζ}-\vec{Ζ} V_\perp)$. Multiplying the two expressions and using $\vec{Ζ}^2=e_t$ and $(V_\perp,\vec{Ζ})=0$ gives $u_+u_-=V_\perp^2\tilde\Pi_{\mathrm{id},--}$. The other product is the same computation with the signs exchanged.

**Corollary (the closed forms).** Take $V=\vec w=\vec e_x+\vec e_y+\vec e_z$ and $\Sigma=Q_x+Q_y+Q_z$. Then $V_\perp^2=(\Sigma^2-3B^2)/B^2$, and, off the exceptional cone $\Sigma^2=3B^2$,

$$
\vec\Pi_{\mathrm{nil},-+}=
\frac{B\,\vec w-\dfrac{\Sigma}{B}\,\vec Q+\dfrac{i}{2}\,[\vec Q,\vec w]}
{2\sqrt{\Sigma^2-3B^2}}.
,\qquad 
\vec\Pi_{\mathrm{nil},+-}=
\frac{B\,\vec w-\dfrac{\Sigma}{B}\,\vec Q-\dfrac{i}{2}\,[\vec Q,\vec w]}
{2\sqrt{\Sigma^2-3B^2}}.
$$

On the exceptional cone, take $V=\vec e_\mu$ for any $\mu\in\{x,y,z\}$ with $Q_\mu^2\neq B^2$. Then

$$
\vec\Pi_{\mathrm{nil},-+}=
\frac{B\,\vec e_\mu-\dfrac{Q_\mu}{B}\,\vec Q+\dfrac{i}{2}\,[\vec Q,\vec e_\mu]}
{2\sqrt{Q_\mu^2-B^2}}.
,\qquad 
\vec\Pi_{\mathrm{nil},+-}=
\frac{B\,\vec e_\mu-\dfrac{Q_\mu}{B}\,\vec Q-\dfrac{i}{2}\,[\vec Q,\vec e_\mu]}
{2\sqrt{Q_\mu^2-B^2}}.
$$

At least one of the three axes satisfies $Q_\mu^2\neq B^2$ when $B^2\neq0$, because otherwise $Q_x^2=Q_y^2=Q_z^2=B^2$ would give $B^2=3B^2$.

The two formulas are the same construction with two different auxiliary vectors. On their common domain they differ by the reciprocal rescaling of the theorem, because both pairs satisfy the same product conditions.

On the complement of the normal locus the auxiliary vector is not needed: the frame choice of §*The Frame Choice from the Antisymmetric Part* is the case $V=n$ of the proposition above, and it is defined up to sign. On the normal locus the auxiliary vector remains the only route.

### The Frame Choice from the Antisymmetric Part

**Off the normal locus the pair has a second normalisation, defined up to sign by the element itself. It is the antisymmetric part of the sesquilinear square, and it uses no auxiliary vector.**

**Definition (the normal vector).** Put

$$
\Omega=\tfrac12\bigl(\tilde Q^*\tilde Q-\tilde Q\tilde Q^*\bigr)=\vec Q\times\overline{\vec Q}.
$$

Write $\vec Q=\vec A+i\vec C$ with $\vec A,\vec C\in\mathbb{R}^3$. Then

$$
\Omega=-2i\,\vec A\times\vec C,\qquad i\Omega=2\,\vec A\times\vec C,
$$

so $\Omega$ is pure and $i\Omega$ is real. It is orthogonal to $\vec Q$ in the complex bilinear product, $(\Omega,\vec Q)=0$.

*Proof.* The products $\tilde Q^*\tilde Q$ and $\tilde Q\tilde Q^*$ have the same scalar part, $|Q_t|^2+(\vec Q,\overline{\vec Q})$, so their difference is pure. Expanding the difference gives $2\vec Q\times\overline{\vec Q}$, so the half-difference is $\vec Q\times\overline{\vec Q}$, and $\vec Q\times\overline{\vec Q}=(\vec A+i\vec C)\times(\vec A-i\vec C)=-2i\,\vec A\times\vec C$. The orthogonality is that of a cross product with $\vec Q$.

**Theorem (the frame choice).** Suppose $\Omega\neq0$ and put

$$
n=\frac{i\Omega}{|\Omega|}\in\mathbb{R}^3,\qquad |n|=1.
$$

Then $(n,\vec Q)=0$ and the pair

$$
\vec\Pi_{\mathrm{nil},-+}=-i\,\tilde\Pi_{\mathrm{id},--}\,n\,\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},+-}=-i\,\tilde\Pi_{\mathrm{id},++}\,n\,\tilde\Pi_{\mathrm{id},--}
$$

is admissible: $\vec\Pi_{\mathrm{nil},-+}\in\mathbb{B}_{-+}$, $\vec\Pi_{\mathrm{nil},+-}\in\mathbb{B}_{+-}$, $\vec\Pi_{\mathrm{nil},-+}^2=0,\quad \vec\Pi_{\mathrm{nil},+-}^2=0$, and

$$
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},\qquad
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}.
$$

*Proof.* The vector $n$ is real and unitary by construction, and $(n,\vec Q)=0$ because $\Omega$ is a cross product with $\vec Q$. The pure element $n$ satisfies $n^2=-e_t$, so $V_\perp=n$ and $V_\perp^2=-e_t$ in the proposition of §*The Transverse-Vector Construction*, whose two square roots are $\alpha=\pm i$. For $u_+=\tilde\Pi_{\mathrm{id},--} n\tilde\Pi_{\mathrm{id},++},\quad u_-=\tilde\Pi_{\mathrm{id},++} n\tilde\Pi_{\mathrm{id},--}$ the proposition gives $u_+u_-=-\tilde\Pi_{\mathrm{id},--}$ and $u_-u_+=-\tilde\Pi_{\mathrm{id},++}$, and $\vec\Pi_{\mathrm{nil},-+}=-i u_+,\quad \vec\Pi_{\mathrm{nil},+-}=-i u_-$ gives the two identities. The squares vanish because a mixed corner multiplied by itself is zero. Changing the sign of $n$, or the sign of $\alpha$, changes the pair by the reciprocal rescaling with $\mu=-1$.

**Theorem (the normal locus).** The following are equivalent:

$$
\Omega=0;\qquad
\tilde Q\tilde Q^*=\tilde Q^*\tilde Q;\qquad
\tilde Q^*\in\mathbb{C}[\tilde Q];\qquad
\vec Q=c\,n_0,\quad c\in\mathbb{C}^{\times},\ n_0\in\mathbb{R}^3;\qquad
\mathrm{Re}\,\vec Q\parallel\mathrm{Im}\,\vec Q\quad(\vec Q\neq0\ \text{by}\ B^2\neq0).
$$

On this locus the frame choice does not exist, and none can be built from the element: every element of the algebra generated by $\tilde Q$ and $\tilde Q^*$ lies in $\mathbb{C}[\tilde Q]$, which commutes with $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$, so every mixed corner of every such element is zero.

*Proof.* The first equivalence is the definition. For an element with distinct eigenvalues, normality is equivalent to $\tilde Q^*$ being a polynomial in $\tilde Q$. If $\tilde Q$ is normal, $L_{\tilde Q^*}$ commutes with $L_{\tilde Q}$, hence preserves each eigenspace $E_\pm$; those are lines, one in each spinor copy, so $\tilde Q^*$ is diagonal in the eigenbasis and lies in $\mathbb{C}[\tilde Q]$. Conversely the minimal polynomial is squarefree of degree two, so $\mathbb{C}[\tilde Q]$ is the algebra of all functions on the spectrum, and it is closed under the conjugation of the coefficients. If $\tilde Q^*=\alpha\tilde Q+\beta e_t$, every element of $\mathbb{C}[\tilde Q]$ is a linear combination of $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$, hence diagonal, and its mixed corners vanish. Finally $\Omega=-2i\,\vec A\times\vec C$, so $\Omega=0$ is $\vec A\times\vec C=0$, the collinearity of $\vec A$ and $\vec C$; with $\vec Q\neq0$ this gives $\vec Q=c\,n_0$ with $n_0$ a real unit vector.

The locus has real codimension two: $\vec Q=c\,n_0$ has the four real parameters of $(c,n_0)\in\mathbb{C}\times S^2$ in the six real dimensions of $\vec Q$. It contains the Hermitian elements, where $\vec A=0$ and $\vec C$ is real, and the anti-Hermitian ones, where $\vec C=0$ and $\vec A$ is real.

**Remark (what $\mathrm{Vect}(\tilde Q\tilde Q^*)$ contains).** The antisymmetric part of the plain sesquilinear product, $\tilde Q_1\wedge_{*}\tilde Q_2$, and that of the quaternionic sesquilinear product, $\tilde Q_1\wedge_{\natural*}\tilde Q_2$, are the two codes of *Symmetric and Antisymmetric Decomposition of the Four General Products* whose values at the diagonal do not vanish. At $(\tilde Q,\tilde Q)$ they are

$$
\tilde Q_1\wedge_{*}\tilde Q_2(\tilde Q,\tilde Q)=\mathrm{Vect}(\tilde Q\tilde Q^*)
=2i\,\mathrm{Im}\bigl(\overline{Q}_t\vec Q\bigr)-\Omega,\qquad
\tilde Q_1\wedge_{\natural*}\tilde Q_2(\tilde Q,\tilde Q)=\Omega .
$$

The term $2i\,\mathrm{Im}(\overline{Q}_t\vec Q)$ lies in the real plane spanned by $\vec A$ and $\vec C$, and $\Omega$ is orthogonal to that plane. The normal component of $\mathrm{Vect}(\tilde Q\tilde Q^*)$ is therefore $-\Omega$: it contains the frame direction, and $\Omega$ is that direction. The scalar $Q_t$ moves the component inside the plane and leaves the normal one unchanged, which is why the frame choice depends on $\vec Q$ alone.

**Remark (equivariance).** Let $S$ be a real unit quaternion, $S^*=S^{-1}$. Then $\Omega\mapsto S\Omega S^{-1}$ and $n$ is rotated by $S$, so the frame choice is natural for the real form: it is equivariant under the subgroup of the inner automorphisms that preserves the quaternion conjugation. Under a general inner automorphism the pair is carried to a reciprocal rescaling, as in §*Equivariance under Inner Automorphisms*.

### The Convention Used in This Article

**The chart is the convention of the displayed formulas, of the worked example and of every table. The frame choice is the intrinsic alternative, and it agrees with the chart only up to the reciprocal rescaling.**

The protocol of the chart is: use the symmetric formula when $\Sigma^2\neq3B^2$; otherwise use the axis chart of the first $\mu\in\{x,y,z\}$, in that order, with $Q_\mu^2\neq B^2$; and fix the square roots at one representative of each direction of $\vec Q$, extending along the fibre by $B(a\tilde Q+b e_t)=aB(\tilde Q)$ and $\sqrt{a^2s}=a\sqrt s$ for $a\neq0$. The condition $\Sigma^2=3B^2$ and the axis choice depend on the direction only. This selects one pair at every radial $\tilde Q$, and the displayed formulas are homogeneous of degree zero. The choice is pointwise: it assigns a pair to each element, and no continuity of the branch is required. The axis charts are only a coordinate device: they cover the exceptional cone, where the symmetric formula is singular, and they do not add a second eigenbasis.

The frame choice is not a normalisation of the same kind: it is equivariant under the real inner automorphisms and it needs no auxiliary vector, but it is defined only off the normal locus. The two rules give different matrices for the same element, related by the diagonal similarity $\mathsf M_{\mathrm{chart}}=\operatorname{diag}(1,\mu^{-1})\,\mathsf M_{\mathrm{frame}}\operatorname{diag}(1,\mu)$. Quantities invariant under the similarity — the determinant, the trace and the spectrum — are properties of the element, not of the convention.

## The Eigenbasis

**With the pair fixed — by the chart of §*The Transverse-Vector Construction* or by the frame choice of §*The Frame Choice from the Antisymmetric Part* — the four vectors are a basis, and left and right multiplication by $\tilde Q$ are diagonal in it.**

### The Basis and the Multiplication Table

**Definition (the eigenbasis).** For a radial $\tilde Q$ with the chart of §*The Transverse-Vector Construction*, the **eigenbasis** is

$$
\mathcal{B}(\tilde Q)=(\tilde\Pi_{\mathrm{id},++},\ \vec\Pi_{\mathrm{nil},+-},\ \vec\Pi_{\mathrm{nil},-+},\ \tilde\Pi_{\mathrm{id},--}).
$$

**Theorem (basis and diagonalisation).** The four vectors are non-zero and lie in the four corners $\mathbb{B}_{++},\mathbb{B}_{+-},\mathbb{B}_{-+},\mathbb{B}_{--}$ respectively. They form a basis of $\mathbb{B}$, and

$$
L_{\tilde Q}=\operatorname{diag}(\lambda_+,\lambda_+,\lambda_-,\lambda_-),\qquad
R_{\tilde Q}=\operatorname{diag}(\lambda_+,\lambda_-,\lambda_+,\lambda_-)
$$

in that basis.

*Proof.* The corner of each vector is read from the indices: $\tilde\Pi_{\mathrm{id},++}\in\mathbb{B}_{++}$, $\vec\Pi_{\mathrm{nil},+-}\in\mathbb{B}_{+-}$, $\vec\Pi_{\mathrm{nil},-+}\in\mathbb{B}_{-+}$, $\tilde\Pi_{\mathrm{id},--}\in\mathbb{B}_{--}$. The corners are lines and their direct sum is $\mathbb{B}$, so four non-zero vectors, one in each, form a basis. For the left action, $\tilde Q\tilde\Pi_{\mathrm{id},++}=\lambda_+\tilde\Pi_{\mathrm{id},++},\quad \tilde Q\tilde\Pi_{\mathrm{id},--}=\lambda_-\tilde\Pi_{\mathrm{id},--}$ and

$$
\tilde Q\vec\Pi_{\mathrm{nil},+-}=(\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--})\vec\Pi_{\mathrm{nil},+-}=\lambda_+\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},+-}=\lambda_+\vec\Pi_{\mathrm{nil},+-},
$$

$$
\tilde Q\vec\Pi_{\mathrm{nil},-+}=(\lambda_+\tilde\Pi_{\mathrm{id},++}+\lambda_-\tilde\Pi_{\mathrm{id},--})\vec\Pi_{\mathrm{nil},-+}=\lambda_-\tilde\Pi_{\mathrm{id},--}\vec\Pi_{\mathrm{nil},-+}=\lambda_-\vec\Pi_{\mathrm{nil},-+}.
$$

For the right action, $\vec\Pi_{\mathrm{nil},+-}\tilde Q=\lambda_-\vec\Pi_{\mathrm{nil},+-}$ and $\vec\Pi_{\mathrm{nil},-+}\tilde Q=\lambda_+\vec\Pi_{\mathrm{nil},-+}$, with the idempotents as stated.

The multiplication of the four basis vectors is the table. The row is the left factor and the column is the right factor.

| product | $\tilde\Pi_{\mathrm{id},++}$ | $\vec\Pi_{\mathrm{nil},+-}$ | $\vec\Pi_{\mathrm{nil},-+}$ | $\tilde\Pi_{\mathrm{id},--}$ |
|---|---|---|---|---|
| $\tilde\Pi_{\mathrm{id},++}$ | $\tilde\Pi_{\mathrm{id},++}$ | $\vec\Pi_{\mathrm{nil},+-}$ | $0$ | $0$ |
| $\vec\Pi_{\mathrm{nil},+-}$ | $0$ | $0$ | $\tilde\Pi_{\mathrm{id},++}$ | $\vec\Pi_{\mathrm{nil},+-}$ |
| $\vec\Pi_{\mathrm{nil},-+}$ | $\vec\Pi_{\mathrm{nil},-+}$ | $\tilde\Pi_{\mathrm{id},--}$ | $0$ | $0$ |
| $\tilde\Pi_{\mathrm{id},--}$ | $0$ | $0$ | $\vec\Pi_{\mathrm{nil},-+}$ | $\tilde\Pi_{\mathrm{id},--}$ |

The table is the corner rule written out. It shows that the basis is a system of matrix units, with $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ the two diagonal units and the nilpotents the two off-diagonal units. The four vectors are therefore the Peirce basis of the spectral pair, and the coefficient matrix of $\tilde Q$ is $\operatorname{diag}(\lambda_+,\lambda_-)$.

**Remark (in what sense the eigenbasis is unique).** The uniqueness is that of the normalised normalised representative. The operator $L_{\tilde Q}$ has two distinct eigenvalues, and each eigenspace is two-dimensional; any basis of each eigenspace is therefore an eigenbasis of $L_{\tilde Q}$, and the set of eigenbases is not unique. What is unique, with the normalisation of §*The Transverse-Vector Construction* or with the frame choice of §*The Frame Choice from the Antisymmetric Part*, is the quadruple made of the two spectral idempotents and the two normalised corner generators. Every statement of uniqueness in this article refers to that quadruple.

### The Fourier Reading of the Basis

Put $\rho=i\vec{Ζ}=\vec Q/B$, a pure root of $-1$. Choose a pure $\nu$ with $\nu^2=1$ and $\nu\cdot\rho=0$, and put $\zeta=\rho\nu$; then $(e_t,\rho,\nu,\zeta)$ is the root-adapted basis of *Biquaternion Continuous Harmonic Analysis*, §*The Change of Basis*, and

$$
L_\rho\sim
\begin{pmatrix}
0&-1&0&0\\
1&0&0&0\\
0&0&0&-1\\
0&0&1&0
\end{pmatrix},
$$

the block of the complex structure repeated on the two planes.

**Proposition (the Fourier form of the eigenbasis).** With
$$
u_-=\tilde\Pi_{\mathrm{id},++}\nu=\tfrac12(\nu-i\zeta),
\qquad
u_+=\tilde\Pi_{\mathrm{id},--}\nu=\tfrac12(\nu+i\zeta),
$$
the quadruple $(\tilde\Pi_{\mathrm{id},++},u_-,u_+,\tilde\Pi_{\mathrm{id},--})$ is an eigenbasis of $L_{\tilde Q}$ with the eigenvalues $(\lambda_+,\lambda_+,\lambda_-,\lambda_-)$, and $\rho u_-=+iu_-$, $\rho u_+=-iu_+$.

*Proof.* Since $\vec{Ζ}=-i\rho$ and $\rho\nu=\zeta$, we have $\vec{Ζ}\nu=-i\zeta$, so $\tilde\Pi_{\mathrm{id},++}\nu=\tfrac12(\nu-i\zeta)=u_-$ and $\tilde\Pi_{\mathrm{id},--}\nu=\tfrac12(\nu+i\zeta)=u_+$. From $\rho\nu=\zeta$ and $\rho\zeta=-\nu$, $\rho u_-=\tfrac12(\zeta+i\nu)=iu_-$ and $\rho u_+=\tfrac12(\zeta-i\nu)=-iu_+$. Left multiplication by $\tilde Q=Q_te_t+B\rho$ is $Q_t\mathrm{id}+BL_\rho$, which gives the stated eigenvalues.

**The two cuts.** In the matrix model of §*The 2×2 Matrix Model*, the first Fourier plane is the diagonal subspace and the second is the off-diagonal subspace. The spectral eigenspaces are the two rows: $E_+=\operatorname{span}\{\tilde\Pi_{\mathrm{id},++},u_-\}$ is the first row, $E_-=\operatorname{span}\{u_+,\tilde\Pi_{\mathrm{id},--}\}$ the second. Each row meets each Fourier plane in one line, so neither decomposition refines the other. The Fourier factorization keeps the planes and applies an ordinary complex transform to each; the spectral decomposition regroups the four lines by eigenvalue.

### The Four Labels

Each basis vector is a joint eigenvector of four operators: left and right multiplication by $\tilde Q$ and by $\vec{Ζ}$. The labels are the corner indices.

| vector | corner | left ideal | $L_{\tilde Q}$ | $R_{\tilde Q}$ | $L_{\vec{Ζ}}$ | $R_{\vec{Ζ}}$ |
|---|---|---|---|---|---|---|
| $\tilde\Pi_{\mathrm{id},++}$ | $\mathbb{B}_{++}$ | $S_+$ | $\lambda_+$ | $\lambda_+$ | $+1$ | $+1$ |
| $\vec\Pi_{\mathrm{nil},+-}$ | $\mathbb{B}_{+-}$ | $S_-$ | $\lambda_+$ | $\lambda_-$ | $+1$ | $-1$ |
| $\vec\Pi_{\mathrm{nil},-+}$ | $\mathbb{B}_{-+}$ | $S_+$ | $\lambda_-$ | $\lambda_+$ | $-1$ | $+1$ |
| $\tilde\Pi_{\mathrm{id},--}$ | $\mathbb{B}_{--}$ | $S_-$ | $\lambda_-$ | $\lambda_-$ | $-1$ | $-1$ |

The identity $\tilde Q=Q_te_t+iB\vec{Ζ}$ explains the table: the left value is $Q_t+iBs$, the right value is $Q_t+iBt$, where $s$ and $t$ are the two signs. The two gradings, by left index and by right index, are independent, and the four rows are their four combinations.

### The 2×2 Matrix Model

Assign the four basis vectors to the matrix units by

$$
\tilde\Pi_{\mathrm{id},++}\longmapsto E_{11},\qquad
\vec\Pi_{\mathrm{nil},+-}\longmapsto E_{12},\qquad
\vec\Pi_{\mathrm{nil},-+}\longmapsto E_{21},\qquad
\tilde\Pi_{\mathrm{id},--}\longmapsto E_{22}.
$$

Then every element $\tilde Q_2\in\mathbb{B}$ has the unique expansion

$$
\tilde Q_2=Q_{2,11}\tilde\Pi_{\mathrm{id},++}+Q_{2,12}\vec\Pi_{\mathrm{nil},+-}+Q_{2,21}\vec\Pi_{\mathrm{nil},-+}+Q_{2,22}\tilde\Pi_{\mathrm{id},--},
\qquad Q_{2,ij}\in\mathbb{C},
$$

and is represented by

$$
\mathsf M_2^{Q}(\tilde Q_2)=
\begin{pmatrix}
Q_{2,11}&Q_{2,12}\\
Q_{2,21}&Q_{2,22}
\end{pmatrix}.
$$

The assignment is an isomorphism of algebras, and the element $\tilde Q$ itself has the diagonal matrix

$$
\mathsf M_2^{Q}(\tilde Q)=
\begin{pmatrix}
\lambda_+&0\\
0&\lambda_-
\end{pmatrix}.
$$

The two columns are the two spinor spaces, and the two rows are the two spectral eigenspaces. The entries are indexed by the corner: $Q_{2,ij}$ is the coefficient of the basis vector in $\mathbb{B}_{ij}$.

**Proposition (doubled scalar part and determinant).** For every $\tilde Q_2\in\mathbb{B}$,

$$
\operatorname{Tr}\mathsf M_2^{Q}(\tilde Q_2)=Q_{2,11}+Q_{2,22}=2Q_{2,t},\qquad
\det\mathsf M_2^{Q}(\tilde Q_2)=Q_{2,11}Q_{2,22}-Q_{2,12}Q_{2,21}=\langle\tilde Q_2\rangle_{\natural}.
$$

*Proof.* The trace is $2Q_{2,t}$ because the trace is a similarity invariant and $2\operatorname{Sc}\tilde Q_2=2Q_{2,t}$. The determinant is the central scalar, because the matrix model is an algebra isomorphism and $\det\mathsf M_2(\tilde Q_2)=\langle\tilde Q_2\rangle_{\natural}$.

### The Plain Pairing

The plain pairing $\langle\tilde Q_2,\tilde Q_2\rangle=2\operatorname{Sc}(\tilde Q_2\tilde Q_2)$ is non-degenerate on $\mathbb{B}$. In the eigenbasis its Gram matrix is

$$
G=
\begin{pmatrix}
1&0&0&0\\
0&0&1&0\\
0&1&0&0\\
0&0&0&1
\end{pmatrix},
$$

because $2\operatorname{Sc}(\tilde\Pi_{\mathrm{id},++})=1,\quad 2\operatorname{Sc}(\tilde\Pi_{\mathrm{id},--})=1$, $2\operatorname{Sc}(\vec\Pi_{\mathrm{nil},-+})=0,\quad 2\operatorname{Sc}(\vec\Pi_{\mathrm{nil},+-})=0$ and $2\operatorname{Sc}(\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-})=2\operatorname{Sc}(\tilde\Pi_{\mathrm{id},--})=1$. The pairing matrix of the basis is not the identity: the two idempotents have trace $1$, the two nilpotents have trace $0$, and the two mixed products have trace $1$. The matrix is its own inverse, so the dual basis of $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--})$ is $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+},\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--})$: the two nilpotents are exchanged and the two idempotents are self-dual. Consequently

$$
Q_{2,11}=2\operatorname{Sc}(\tilde\Pi_{\mathrm{id},++}\tilde Q_2),\qquad
Q_{2,12}=2\operatorname{Sc}(\vec\Pi_{\mathrm{nil},-+}\tilde Q_2),\qquad
Q_{2,21}=2\operatorname{Sc}(\vec\Pi_{\mathrm{nil},+-}\tilde Q_2),\qquad
Q_{2,22}=2\operatorname{Sc}(\tilde\Pi_{\mathrm{id},--}\tilde Q_2).
$$

## Expansion of Every Biquaternion

**The eigenbasis is a basis: every biquaternion has one expansion in it. The expansion is not a spectral decomposition of the expanded element; it is its reading in the coordinates of $\tilde Q$.**

### The Expansion Theorem

**Theorem (unique expansion).** Let $\tilde Q\in\mathbb{B}$ with $B^2\neq0$. Its normalised basis

$$
\mathcal{B}(\tilde Q)=(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--})
$$

is unique, and every $\tilde Q_2\in\mathbb{B}$ has the unique expansion

$$
\tilde Q_2=Q_{2,11}\tilde\Pi_{\mathrm{id},++}+Q_{2,12}\vec\Pi_{\mathrm{nil},+-}+Q_{2,21}\vec\Pi_{\mathrm{nil},-+}+Q_{2,22}\tilde\Pi_{\mathrm{id},--},
\qquad Q_{2,ij}\in\mathbb{C},
$$

with the coordinates given by the trace formulas above. The element $\tilde Q$ has the coordinates $(\lambda_+,0,0,\lambda_-)$.

*Proof.* The four vectors are a basis by the theorem of the previous section, so the expansion exists and is unique. The coordinates of $\tilde Q$ are read from its diagonal left action, or from the Lagrange form.

**Corollary (the coordinate map).** The assignment $\tilde Q_2\mapsto\mathsf M_2^{Q}(\tilde Q_2)$ is an isomorphism of complex algebras from $\mathbb{B}$ onto $M_2(\mathbb{C})$. Consequently the coordinates of a product are the product of the coordinates, the coordinates of the inverse are the inverse matrix, and the spectrum of $\tilde Q_2$ is the spectrum of its coordinate matrix.

The expansion of a general $\tilde Q_2$ is not a diagonalisation of $\tilde Q_2$: it is diagonal in $\mathcal{B}(\tilde Q)$ exactly when $Q_{2,12}=Q_{2,21}=0$. The basis is the eigenbasis of $\tilde Q$, not of $\tilde Q_2$.

### The Diagonal Subalgebra

**Proposition (what the basis diagonalises).** For $\tilde Q_2\in\mathbb{B}$ the following are equivalent:

1. $\tilde Q_2$ is diagonal in $\mathcal{B}(\tilde Q)$;
2. $\tilde Q_2\in\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}$;
3. $\tilde Q_2\in\operatorname{span}_{\mathbb{C}}\{e_t,\tilde Q\}$.

*Proof.* The diagonal elements are $Q_{2,11}\tilde\Pi_{\mathrm{id},++}+Q_{2,22}\tilde\Pi_{\mathrm{id},--}$, which is the second statement. Since $\tilde\Pi_{\mathrm{id},++}=(e_t+\vec{Ζ})/2,\quad \tilde\Pi_{\mathrm{id},--}=(e_t-\vec{Ζ})/2$ and $\vec{Ζ}=(\tilde Q-Q_te_t)/(iB)$, this is the plane spanned by $e_t$ and $\tilde Q$.

Thus the eigenbasis of $\tilde Q$ diagonalises simultaneously the whole pencil $\{a\tilde Q+b e_t\}$, and no other elements. This is the precise sense in which the basis is attached to $\tilde Q$: it is attached to the two-dimensional commutative subalgebra generated by $\tilde Q$.

### A Worked Example

Take

$$
\tilde Q=\vec e_x+\vec e_y,\qquad B^2=2,\qquad B=\sqrt2,\qquad \lambda_\pm=\pm i\sqrt2.
$$

Then

$$
\tilde\Pi_{\mathrm{id},++}=\frac12-\frac{i}{2\sqrt2}(\vec e_x+\vec e_y),
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\frac12+\frac{i}{2\sqrt2}(\vec e_x+\vec e_y),
$$

$$
\vec\Pi_{\mathrm{nil},-+}=\frac{\vec e_x-\vec e_y}{2\sqrt2}-\frac{i}{2}\vec e_z,\qquad
\vec\Pi_{\mathrm{nil},+-}=-\frac{\vec e_x-\vec e_y}{2\sqrt2}-\frac{i}{2}\vec e_z.
$$

The four basis vectors satisfy the multiplication table, and $\tilde Q=i\sqrt2\,\tilde\Pi_{\mathrm{id},++}-i\sqrt2\,\tilde\Pi_{\mathrm{id},--}$. This element lies on the normal locus: its vector part is real, so $\Omega=\vec Q\times\overline{\vec Q}=0$, and the frame choice of §*The Frame Choice from the Antisymmetric Part* is not available. The example uses the chart, as the tables do. The coordinates of the fixed units in this basis are

| element | $\tilde\Pi_{\mathrm{id},++}$ | $\vec\Pi_{\mathrm{nil},+-}$ | $\vec\Pi_{\mathrm{nil},-+}$ | $\tilde\Pi_{\mathrm{id},--}$ |
|---|---|---|---|---|
| $e_t$ | $1$ | $0$ | $0$ | $1$ |
| $\vec e_x$ | $i/\sqrt2$ | $-1/\sqrt2$ | $1/\sqrt2$ | $-i/\sqrt2$ |
| $\vec e_y$ | $i/\sqrt2$ | $1/\sqrt2$ | $-1/\sqrt2$ | $-i/\sqrt2$ |
| $\vec e_z$ | $0$ | $i$ | $i$ | $0$ |
| $\tilde Q$ | $i\sqrt2$ | $0$ | $0$ | $-i\sqrt2$ |

The table gives the coordinates of the fixed units. Every biquaternion is a complex linear combination of these units, so its coordinates are the same combination of the rows. For instance

$$
\vec e_x=\frac{i}{\sqrt2}\tilde\Pi_{\mathrm{id},++}-\frac{1}{\sqrt2}\vec\Pi_{\mathrm{nil},+-}\frac{1}{\sqrt2}\vec\Pi_{\mathrm{nil},-+}\frac{i}{\sqrt2}\tilde\Pi_{\mathrm{id},--}.
$$

### Change of Basis

For two radial elements $\tilde Q$ and $\tilde Q'$, let $D_{\tilde Q,\tilde Q'}$ be the matrix whose columns are the coordinates of the basis $\mathcal{B}(\tilde Q')$ in the basis $\mathcal{B}(\tilde Q)$. If $x$ and $x'$ are the coordinates of the same element in the two bases, then

$$
x=D_{\tilde Q,\tilde Q'}\,x'.
$$

The matrix is invertible, generally full, and satisfies the cocycle relation

$$
D_{\tilde Q,\tilde Q''}=D_{\tilde Q,\tilde Q'}\,D_{\tilde Q',\tilde Q''}.
$$

The change is not diagonal: two different elements have different idempotents and different nilpotents, so their eigenbases are related by a general change of basis. The matrix is the biquaternion analogue of the matrix $\mathsf D_Q$ of *The Radial stratum and Eigenbasis of a Biquaternion in Matrix Element Representations*, and the cocycle is the same.

## The Frame Attached to the Direction

**The eigenbasis is a function of the complex line spanned by the vector part. This is the sharp form of the statement that the construction uses only $B^2\neq0$.**

### Dependence on the Line

**Theorem (the basis depends on the direction).** Let $\tilde Q$ be Radial and let $a\in\mathbb{C}^{\times}$, $b\in\mathbb{C}$. Put

$$
\tilde Q'=a\tilde Q+b e_t.
$$

Then $\tilde Q'$ is Radial. With the chart fixed, its root is the root of $\tilde Q$, its idempotents are the idempotents of $\tilde Q$, and its eigenbasis is the eigenbasis of $\tilde Q$. Its eigenvalues are

$$
\lambda_\pm'=a\lambda_\pm+b.
$$

*Proof.* The vector part of $\tilde Q'$ is $a\vec Q$, so $B'{}^2=a^2B^2$ and, by the scaling rule of the chart, $B'=aB$. Hence

$$
\vec{Ζ}'=-\frac{i(a\vec Q)}{aB}=\vec{Ζ}.
$$

The idempotents depend on $\vec{Ζ}$ only. The closed forms are homogeneous of degree zero in $(\vec Q,B)$, so the pair is unchanged. The eigenvalues are $Q_t'\pm iB'=(aQ_t+b)\pm iaB=a\lambda_\pm+b$.

**Corollary (the projective reading).** The eigenbasis is a function on the complement of the conic $B^2=0$ in $\mathbb{P}^2$, the projective space of the vector part. The element $\tilde Q$ projects to the point $[\vec Q]$, and the fibre of the projection is the affine line $\{a\tilde Q+b e_t\}$. On that fibre the eigenbasis is constant and the spectrum is affine. The spectral cone is the conic $B^2=0$, and it is exactly the locus where the construction stops.

This explains why the central scalar does not enter: it changes along the fibre, while the eigenbasis does not.

### Equivariance under Inner Automorphisms

**Proposition (conjugation).** Let $S$ be a unit of $\mathbb{B}$ and put $\tilde Q'=S\tilde QS^{-1}$. Then $S\tilde\Pi_{\mathrm{id},++} S^{-1},\quad S\tilde\Pi_{\mathrm{id},--} S^{-1}$ are the idempotents of $\tilde Q'$, and

$$
S\,\mathcal{B}(\tilde Q)\,S^{-1}
=\bigl(\tilde\Pi_{\mathrm{id},++}',\ \mu\vec\Pi_{\mathrm{nil},+-}',\ \mu^{-1}\vec\Pi_{\mathrm{nil},-+}',\ \tilde\Pi_{\mathrm{id},--}'\bigr)
$$

for some $\mu\in\mathbb{C}^{\times}$. The construction is therefore equivariant up to the reciprocal rescaling.

*Proof.* Conjugation preserves the product, the unit, the trace and the square of the vector part. It sends the root of $\tilde Q$ to the root of $\tilde Q'$, and the corners to the corners. It preserves the product normalisation, so the image of an admissible pair is admissible for $\tilde Q'$, and two admissible pairs differ by the reciprocal rescaling.

The closed-form normalisation is not exactly equivariant, because the auxiliary vector $\vec w$ is fixed in the frame and is not invariant under conjugation. The equivariance is a property of the construction up to scale, not of the particular representative.

### The Boundary

The basis is defined on $\{B^2\neq0\}$ and stops on the non-radial cone $\mathcal S=\{B^2=0\}$. The Non-Radial pair belongs to *The Jordan Basis of a Non-Radial Biquaternion*; the central elements of $\Sigma_{10}$ and the origin of $\Sigma_{00}$ admit every basis and select none, and on $\Sigma_{01}$ the construction still works with one eigenvalue zero. The frame choice of §*The Frame Choice from the Antisymmetric Part* stops earlier, on the normal locus inside $\{B^2\neq0\}$. On the cone the two eigenvalues coalesce, the root $\vec{Ζ}=-i\vec Q/B$ is undefined, and the two spectral idempotents have no limit independent of the path: a sequence of radial elements converging to a point of the cone produces idempotents whose limit depends on the path. The cone splits by the conditions $\vec Q=0$ and $Q_t=0$, and each condition has canonical data of its own.

**The central condition $\vec Q=0$.** Then $\tilde Q=Q_te_t$ and $L_{\tilde Q}=Q_t\mathrm{id}$; every basis is admissible and none is selected, and the one-term writing $\tilde Q=Q_te_t$ is canonical. No refinement is canonical: every idempotent commutes with $\tilde Q$, so every complete pair $(e,f)$ gives the trivial corner form

$$
e\tilde Qe=Q_te,\qquad e\tilde Qf=0,\qquad f\tilde Qe=0,\qquad f\tilde Qf=Q_tf,
$$

with both off-diagonal corners zero, and the two diagonal coefficients equal. The frame freedom is the whole idempotent variety, of complex dimension two. At the origin the eigenvalue is zero as well, and the one-term writing is $0=0\cdot e_t$.

**The condition $\vec Q\neq0$, $Q_t=0$.** Then $\vec Q^2=0$. Write $\vec N=\vec Q$. The canonical data are the line $\mathbb{C}\vec N$, the plane $\ker L_{\vec N}=\operatorname{im}L_{\vec N}$, and the flag

$$
0\subset\mathbb{C}\vec N\subset\ker L_{\vec N}\subset\mathbb{B}.
$$

Every idempotent $e$ with $e\vec N=\vec N$ and $\vec Ne=0$ gives the corner form

$$
e\tilde Qe=0,\qquad e\tilde Qf=\vec N,\qquad f\tilde Qe=0,\qquad f\tilde Qf=0,\qquad f=e_t-e.
$$

This is a corner form, not a spectral decomposition: the two diagonal coefficients are equal, and the whole defect sits in the off-diagonal corner. Those idempotents are exactly the affine line

$$
e_b=e+b\vec N,\qquad b\in\mathbb{C},
$$

and the product identity $e_b\vec Nf_b=\vec N$ holds, with $f_b=e_t-e_b$. Equivalently, $e_b$ is the unique non-zero idempotent on the complement line $\mathbb{C}e_b$ to $\mathbb{C}\vec N$ in $\ker L_{\vec N}$; the parameter $b$ is the choice of that complement. The opposite corner $f_b\mathbb{B}e_b$ is a line that moves with $b$, so the spectral quadruple is not a function of the element **for the plain product**. A canonical choice of complement on the cone, hence of one quadruple, is made in *The Jordan Basis of a Non-Radial Biquaternion*, §*The Jordan Basis*. The element has no eigenbasis, because its eigenspace is $\ker L_{\vec N}$, of complex dimension two.

**The condition $\vec Q\neq0$, $Q_t\neq0$.** Put $\vec Q_{\mathrm{nil}}=\vec Q/Q_t$. Then $\vec Q_{\mathrm{nil}}^2=0$ and

$$
\tilde Q=Q_tu,\qquad u=e_t+\vec Q_{\mathrm{nil}},\qquad (u-e_t)^2=0.
$$

The element $u$ is unipotent, and $u^n=e_t+n\vec Q_{\mathrm{nil}}$ for every integer $n$; in particular $u^{-1}=e_t-\vec Q_{\mathrm{nil}}$ and $\tilde Q^{-1}=Q_t^{-1}(e_t-\vec Q_{\mathrm{nil}})$. The canonical data are those of the condition $Q_t=0$ applied to $\vec Q$: the line, the flag, the same affine family of frame idempotents. The corner form of $\tilde Q$ relative to $e_b$ is $\operatorname{diag}(Q_t,Q_t)$ with off-diagonal $\vec Q$, and it does not depend on $b$. The scalar part is central and adds nothing to the spectral corners but the eigenvalue $Q_t$. There is no eigenbasis, for the same reason: the eigenspace is $\ker L_{\vec Q}$, of complex dimension two.

**The two actions.** The right action does not supply a basis, under the defective condition. The operators $L_{\vec Q}$ and $R_{\vec Q}$ commute, both have rank two, both have the single eigenvalue zero, and their common eigenspace is the line

$$
\ker L_{\vec Q}\cap\ker R_{\vec Q}=\mathbb{C}\vec Q.
$$

A simultaneous eigenbasis would need four independent common eigenvectors, and there is one. In the eigenbasis $(e,\vec Q,\vec X,f)$, where $\vec X$ spans $f\mathbb{B}e$, the two nilpotent parts are

$$
L_{\vec Q}:\ e\mapsto0,\quad \vec Q\mapsto0,\quad \vec X\mapsto c\,e,\quad f\mapsto\vec Q,
$$

$$
R_{\vec Q}:\ e\mapsto\vec Q,\quad \vec Q\mapsto0,\quad \vec X\mapsto c\,f,\quad f\mapsto0,
$$

with $c\neq0$ depending on the scale of $\vec X$. The left chains are $(\vec X,e)$ and $(f,\vec Q)$; the right chains are $(e,\vec Q)$ and $(\vec X,f)$. The two pairings of the four vectors differ. If a basis put both operators in Jordan form, both would equal $J_2(0)\oplus J_2(0)$ in that basis, hence $L_{\vec Q}=R_{\vec Q}$; but $L_{\vec Q}(e)=0$ and $R_{\vec Q}(e)=\vec Q\neq0$. The right action supplies a second flag,

$$
0\subset\mathbb{C}\vec Q\subset\ker R_{\vec Q}\subset\mathbb{B},
$$

not a second basis. Choosing the complement to $\mathbb{C}\vec Q$ in $\ker L_{\vec Q}$ fixes $e$, and then $f=e_t-e$ fixes the complement in $\ker R_{\vec Q}$; the affine family $e_b=e+b\vec Q$ is the freedom of that single choice. The scale of $\vec X$ is a second freedom. The eigenbasis of the Radial pair is replaced, on the defective part of the Non-Radial pair, by a Jordan basis; a canonical choice of the complement removes both freedoms and selects one quadruple, constructed in *The Jordan Basis of a Non-Radial Biquaternion*.

## Spinors and the Corner Index

**The eigenbasis exhibits the two spinor spaces as the two columns of its matrix model. Each column is a minimal left ideal, each is a complex plane, and each carries both eigenvalues under left multiplication. The corner index is the right index, not the left one; it is not a chirality.**

The general statement is in *The Polarized Module of the Biquaternion Algebra*, §*The Left Action on a Couple*: the four basis vectors split into the couples $\mathcal{C}_+=(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+})$ and $\mathcal{C}_-=(\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--})$, and left multiplication acts on each couple by the same matrix. Here that matrix is $\operatorname{diag}(\lambda_+,\lambda_-)$, so each couple is a pair of eigenvectors.

### The Two Spinor Spaces

**Definition (spinor space).** A **spinor space** is a minimal non-zero left ideal of $\mathbb{B}$; it is what the corpus calls the **carrier**, and an **elementary spinor** is an element of one (*The Three Levels of the Spin-Half Carrier*). The two spinor spaces attached to $\tilde Q$ are

$$
S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},-+},
\qquad
S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}=\mathbb{C}\vec\Pi_{\mathrm{nil},+-}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}.
$$

A **spinor of the first spinor copy** is an element of $S_+$, that is an elementary spinor on the carrier $S_+$; a **spinor of the second spinor copy** is an element of $S_-$. Each spinor space has complex dimension two, and

$$
\mathbb{B}=S_+\oplus S_-.
$$

The two spaces are the two columns of the matrix model: $S_+$ is the first column and $S_-$ the second. They are isomorphic as left $\mathbb{B}$-modules, by right multiplication by $\vec\Pi_{\mathrm{nil},+-}$ with inverse right multiplication by $\vec\Pi_{\mathrm{nil},-+}$:

$$
S_+\longrightarrow S_-,\quad \zeta_+\longmapsto \zeta_+\vec\Pi_{\mathrm{nil},+-},
\qquad
S_-\longrightarrow S_+,\quad \zeta_-\longmapsto \zeta_-\vec\Pi_{\mathrm{nil},-+}.
$$

The two maps are inverse because $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ and $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$. They are distinct subspaces of $\mathbb{B}$ nevertheless. The copy index is therefore not an invariant of the left module; it is a property of the embedding of the module in the algebra.

### The Left Action on a Spinor

A spinor of the first spinor copy is

$$
\zeta_+=Q_{2,11}\tilde\Pi_{\mathrm{id},++}+Q_{2,21}\vec\Pi_{\mathrm{nil},-+},
$$

with coordinates $(Q_{2,11},Q_{2,21})$, the first column. Under left multiplication by $\tilde Q$,

$$
\tilde Q\zeta_+=\lambda_+Q_{2,11}\tilde\Pi_{\mathrm{id},++}+\lambda_-Q_{2,21}\vec\Pi_{\mathrm{nil},-+},
$$

so the coordinate pair is sent to $(\lambda_+Q_{2,11},\lambda_-Q_{2,21})$. In the basis $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+})$ of $S_+$, the left action is

$$
L_{\tilde Q}|_{S_+}=\operatorname{diag}(\lambda_+,\lambda_-).
$$

A spinor of the second spinor copy is

$$
\zeta_-=Q_{2,12}\vec\Pi_{\mathrm{nil},+-}+Q_{2,22}\tilde\Pi_{\mathrm{id},--},
$$

with coordinates $(Q_{2,12},Q_{2,22})$, the second column. In the basis $(\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--})$ of $S_-$,

$$
\tilde Q\zeta_-=\lambda_+Q_{2,12}\vec\Pi_{\mathrm{nil},+-}\lambda_-Q_{2,22}\tilde\Pi_{\mathrm{id},--},
\qquad
L_{\tilde Q}|_{S_-}=\operatorname{diag}(\lambda_+,\lambda_-).
$$

The same diagonal matrix acts on the two spinor copies. Each spinor copy therefore contains both eigenvalues, and the spectrum is copy-blind: knowing the spinor copy of a spinor tells nothing about which eigenvalue a component carries.

### The Right Action and the Definition of the Corner Index

Right multiplication by $\tilde Q$ is scalar on each spinor space:

$$
\zeta_+\tilde Q=\lambda_+\zeta_+\quad(\zeta_+\in S_+),\qquad
\zeta_-\tilde Q=\lambda_-\zeta_-\quad(\zeta_-\in S_-).
$$

Thus $S_+$ is the $\lambda_+$-eigenspace of $R_{\tilde Q}$ and $S_-$ the $\lambda_-$-eigenspace. The corner index is the eigenvalue of the right multiplication, in the same way that the spectral label is the eigenvalue of the left multiplication. The two statements are different: the left action carries both eigenvalues on each spinor copy, and the right action carries one eigenvalue on each. In particular the basis operator of the frame is $-R_{\vec{Ζ}}=-iR_{\vec u}$ with $\vec u=-i\vec{Ζ}$, so it is $-1$ on $S_+$ and $+1$ on $S_-$ (*Operator Chirality on the Biquaternion Algebra*), and the two letters $L$ and $R$ name its two values. The values separate the copies, and they are the values of a copy index: they are not a chirality of the module, because the two halves are the same module (*The Polarized Module of the Biquaternion Algebra*).

**Proposition (the two gradings).** The following two decompositions coexist:

- the left spectral decomposition $\mathbb{B}=\tilde\Pi_{\mathrm{id},++}\mathbb{B}\oplus\tilde\Pi_{\mathrm{id},--}\mathbb{B}$, the eigenspaces of $L_{\tilde Q}$;
- the right corner decomposition $\mathbb{B}=S_+\oplus S_-$, the eigenspaces of $R_{\tilde Q}$.

The four corners are the intersections:

$$
\mathbb{B}_{st}=\tilde\Pi_{\mathrm{id},s}\mathbb{B}\cap S_t.
$$

The four basis vectors are the four basis operators of the grid, with rows the left spectral index $s$ and columns the corner index $t$:

|  | $t=+$ | $t=-$ |
|---|---|---|
| $s=+$ | $\tilde\Pi_{\mathrm{id},++}$ | $\vec\Pi_{\mathrm{nil},+-}$ |
| $s=-$ | $\vec\Pi_{\mathrm{nil},-+}$ | $\tilde\Pi_{\mathrm{id},--}$ |

The rows are the right ideals $\tilde\Pi_{\mathrm{id},s}\mathbb{B}$, the eigenspaces of $L_{\tilde Q}$; the columns are the left ideals $S_t$, the eigenspaces of $R_{\tilde Q}$. The two idempotents act on the two sides: left multiplication by $\tilde\Pi_{\mathrm{id},s}$ is the projection onto the row labelled $s$, and right multiplication by $\tilde\Pi_{\mathrm{id},t}$ is the projection onto the column labelled $t$.

### A General Element Is a Pair of Spinors

Every $\tilde Q_2\in\mathbb{B}$ splits as

$$
\tilde Q_2=\tilde Q_2\tilde\Pi_{\mathrm{id},++}+\tilde Q_2\tilde\Pi_{\mathrm{id},--},
$$

a spinor of the first spinor copy plus a spinor of the second spinor copy. In the matrix model the two summands are the two columns:

$$
\tilde Q_2\longmapsto
\begin{pmatrix}
Q_{2,11}&Q_{2,12}\\
Q_{2,21}&Q_{2,22}
\end{pmatrix},
\qquad
\tilde Q_2\tilde\Pi_{\mathrm{id},++}\longmapsto
\begin{pmatrix}
Q_{2,11}&0\\
Q_{2,21}&0
\end{pmatrix},
\qquad
\tilde Q_2\tilde\Pi_{\mathrm{id},--}\longmapsto
\begin{pmatrix}
0&Q_{2,12}\\
0&Q_{2,22}
\end{pmatrix}.
$$

A general element is therefore not an elementary spinor but a Dirac spinor: it has one elementary spinor in each spinor copy. Left multiplication by any $\tilde Q_2\in\mathbb{B}$ acts on both columns by the same matrix $\mathsf M_2^{Q}(\tilde Q_2)$,

$$
\tilde Q_2\,\tilde Q_2\longmapsto
\mathsf M_2^{Q}(\tilde Q_2)\,\mathsf M_2^{Q}(\tilde Q_2),
$$

so it preserves each spinor copy. The off-diagonal entries of $\mathsf M_2^{Q}(\tilde Q_2)$ mix the two components inside one column, that is, the two spectral components inside one spinor copy; they do not mix the two columns.

**Remark (what mixes the spinor copies).** A left multiplication by an element never changes the spinor copy, because $S_\pm$ are left ideals. An operation that changes the spinor copy has to act on the right, or be a two-sided operation. In the matrix picture, right multiplication multiplies the matrix on the right and mixes the two columns. This is the algebraic distinction behind the two kinds of operation: the left action is the action of the algebra on its left modules, and it is copy-diagonal; a copy-changing term is not a left multiplication.

### The Adjoint

The Hermitian adjoint sends a left ideal to a right ideal:

$$
S_+^*=(\mathbb{B}\tilde\Pi_{\mathrm{id},++})^*=\tilde\Pi_{\mathrm{id},++}^*\mathbb{B}.
$$

It therefore does not act inside the corner decomposition: the two spinor copies are left ideals, and their images are right ideals. A minimal left ideal of $M_2(\mathbb{C})$ is not a right ideal, so the image is not one of the two spinor copies. The corner index belongs to the left-ideal decomposition, not to the matrix adjoint. The spinor adjoints and the reality conditions are treated in the companion articles on the signed adjoints.

### Physical Interpretation

In the language of physics, the element whose two columns these are is a Dirac spinor: an element of one spinor copy is an elementary spinor, and the general element is the pair. What the arithmetic above adds is the structure of that pair. The two parts are two copies of one elementary spinor and not two different ones, so the decomposition is a multiplicity and the index that separates the copies is a copy index, not a chirality (*The Three Levels of the Spin-Half Carrier*, §*The Pair Is a Multiplicity*; *The Polarized Module of the Biquaternion Algebra*). The two eigenvalues $\lambda_\pm$ play the role of two mass or energy labels inside each copy. An elementary spinor of a definite spinor copy has both labels: it is a two-component object whose components are its $\lambda_+$ and $\lambda_-$ parts. A frame transformation is a left multiplication by an invertible element, so it preserves the spinor copy; a copy-flip coupling, such as the right multiplication by one of the nilpotents, couples the two copies and is therefore not a left multiplication by an element. That coupling is not the chiral mass: the chiral mass pairs $S$ with the conjugate module $S^{\mathrm{c}}$, as in *The Unpolarized Module of the Biquaternion Algebra*. The off-diagonal entries of a general element mix the two spectral components inside one spinor copy, and never the two spinor copies.

## Summary

**With $B^2\neq0$, the normalised basis $\mathcal{B}(\tilde Q)=(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--})$ is unique, and every $\tilde Q_2\in\mathbb{B}$ has the unique expansion $\tilde Q_2=Q_{2,11}\tilde\Pi_{\mathrm{id},++}+Q_{2,12}\vec\Pi_{\mathrm{nil},+-}+Q_{2,21}\vec\Pi_{\mathrm{nil},-+}+Q_{2,22}\tilde\Pi_{\mathrm{id},--}$. The two spinor spaces are its two columns.**

| question | answer |
|---|---|
| hypothesis | $B^2\neq0$; the central scalar is irrelevant |
| domain | $B^2\neq0$, the complement of the spectral cone |
| root | $\vec{Ζ}=-i\vec Q/B$, $\vec{Ζ}^2=e_t$, $\tilde Q=Q_te_t+iB\vec{Ζ}$ |
| idempotents | $\tilde\Pi_{\mathrm{id},++}=(e_t+\vec{Ζ})/2,\quad \tilde\Pi_{\mathrm{id},--}=(e_t-\vec{Ζ})/2$, unique |
| nilpotents | $\vec\Pi_{\mathrm{nil},-+}\in\mathbb{B}_{-+}$, $\vec\Pi_{\mathrm{nil},+-}\in\mathbb{B}_{+-}$, $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$ |
| scale | determined up to $(\mu,\mu^{-1})$; fixed by the chart, or by the frame choice off the normal locus up to sign |
| frame direction | $n=i\Omega/|\Omega|$ with $\Omega=\tfrac12(\tilde Q^*\tilde Q-\tilde Q\tilde Q^*)=\vec Q\times\overline{\vec Q}$; exists exactly when $\tilde Q$ is not normal |
| basis | $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--})$; the normalised eigenbasis, unique once a normalisation is fixed |
| left action | $\operatorname{diag}(\lambda_+,\lambda_+,\lambda_-,\lambda_-)$ |
| right action | $\operatorname{diag}(\lambda_+,\lambda_-,\lambda_+,\lambda_-)$ |
| expansion | $\tilde Q_2=Q_{2,11}\tilde\Pi_{\mathrm{id},++}+Q_{2,12}\vec\Pi_{\mathrm{nil},+-}+Q_{2,21}\vec\Pi_{\mathrm{nil},-+}+Q_{2,22}\tilde\Pi_{\mathrm{id},--}$, unique |
| coordinates | algebra isomorphism onto $M_2(\mathbb{C})$, $\det=\langle\tilde Q_2\rangle_{\natural}$, $\operatorname{tr}=2Q_{2,t}$ |
| diagonal subalgebra | $\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}=\operatorname{span}\{e_t,\tilde Q\}$ |
| dependence | on $[\vec Q]\in\mathbb{P}^2$ only; the spectrum is affine on the fibre |
| spinors | $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$, spinor carriers (minimal left ideals here), complex dimension two |
| left action on spinors | $\operatorname{diag}(\lambda_+,\lambda_-)$ on each spinor copy |
| corner index | the right index, the eigenvalue of $R_{\tilde Q}$; independent of the left spectrum |
| boundary | $\mathcal S$ has two conditions: $\vec Q=0$ with no attached basis, and $\vec Q\neq0$ with a flag, a two-parameter frame freedom and no eigenbasis |

The construction of the basis fails exactly on the non-radial cone, and the failure has two forms. When $\vec Q=0$ every basis is admissible and none is selected; the one-term decomposition is canonical, and the frame freedom is the idempotent variety. When $\vec Q\neq0$ there is no eigenbasis: the canonical data are the line, the flag, and the affine family $e_b=e+b\vec Q$ of frame idempotents, and the two-sided action does not repair the defect. The spectral condition is thus the exact domain of the basis, and the central scalar is not part of it. The frame choice, as a normalisation, has a second boundary inside the domain: on the normal locus the basis exists, but the pair is fixed only by the chart, and one auxiliary vector is required.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}$ | the biquaternion algebra, $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ |
| $\tilde Q=Q_te_t+\vec Q$ | an element and its scalar–vector split |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the square of the vector part, the spectral discriminant |
| $B$ | a fixed square root of $B^2$ |
| $\vec{Ζ}=-i\vec Q/B$ | the root, a pure square root of $e_t$ |
| $\Omega=\tfrac12(\tilde Q^*\tilde Q-\tilde Q\tilde Q^*)$ | the antisymmetric sesquilinear square, $\vec Q\times\overline{\vec Q}=\tilde Q_1\wedge_{\natural*}\tilde Q_2(\tilde Q,\tilde Q)$ |
| $n=i\Omega/|\Omega|$ | the real unit normal, the frame direction off the normal locus |
| $\lambda_\pm=Q_t\pm iB$ | the two eigenvalues |
| $\tilde\Pi_{\mathrm{id},++}=(e_t+\vec{Ζ})/2,\quad \tilde\Pi_{\mathrm{id},--}=(e_t-\vec{Ζ})/2$ | the spectral idempotents |
| $\mathbb{B}_{st}=\tilde\Pi_{\mathrm{id},s}\mathbb{B}\tilde\Pi_{\mathrm{id},t}$ | the spectral corners |
| $\vec\Pi_{\mathrm{nil},-+},\quad \vec\Pi_{\mathrm{nil},+-}$ | the normalised nilpotents, $\vec\Pi_{\mathrm{nil},-+}\in\mathbb{B}_{-+}$, $\vec\Pi_{\mathrm{nil},+-}\in\mathbb{B}_{+-}$ |
| $\mathcal S=\{B^2=0\}$ | the non-radial cone, the boundary of the construction |
| $\vec N=\vec Q$ when $Q_t=0$, $\vec Q\neq0$ | the nilpotent part |
| $e_b=e+b\vec Q$ | the affine family of frame idempotents on the cone |
| $\vec X$ | a generator of the corner $f\mathbb{B}e$ |
| $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ | the spinor spaces, the two spinor copies |
| $L_{\tilde Q_2}$, $R_{\tilde Q_2}$ | left and right multiplication by the general element |
| $\mathsf M_2^{Q}$ | the matrix model attached to the eigenbasis |
| $2\operatorname{Sc}\tilde Q_2=2Q_{2,t}$ | twice the scalar part |
| $\langle\tilde Q_2\rangle_{\natural}=\operatorname{Sc}(\tilde Q_2^{\natural}\tilde Q_2)$ | the scalar of $\tilde Q_2^{\natural}\tilde Q_2$ |

## Further Reading

- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the quadratic, its roots and the four strata.
- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the spectral criterion, the two eigenvalues, the cone and the existence of the eigenbasis.
- [The Regular Radial Stratum: Apotent Elements](the-regular-radial-stratum-apotent-elements.html), for the stratum $\Sigma_{11}$, the spectral corners and the spinor spaces.
- [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html), for the stratum $\Sigma_{01}$, the scaled idempotents and the same eigenbasis with a zero eigenvalue.
- [The Regular Non-Radial Stratum: Scaled Unipotent Elements](the-regular-non-radial-stratum-scaled-unipotent-elements.html), for the central elements and the elements with $\vec Q\neq0$, where the construction stops.
- [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html), for the nilpotents and the origin.
- [The Spectral Bases as Peirce Bases](the-spectral-bases-as-peirce-bases.html), for the identification of the eigenbasis as the Peirce basis of the spectral root and the comparison with the Jordan basis.
- [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](the-peirce-basis-of-the-biquaternion-algebra.html), for the Peirce basis, the frame group and the matrix-unit reading.
- [The Jordan Basis of a Non-Radial Biquaternion](the-jordan-basis-of-a-non-radial-biquaternion.html), for the Non-Radial pair as a whole: the equation, the conditions inside the two strata, the geometry and the Jordan basis.
- [$M_2(\mathbb{C})$ Defining Representation](m2c-defining-representation.html), for the fixed model $\mathsf M_2$ used in the displays and for its four basis images.
- [Worked Examples of an Eigenbasis of a Biquaternion](worked-examples-of-an-eigenbasis-of-a-biquaternion.html), for computed eigenbases of the standard elements.
- [Worked Examples of the Jordan Basis of a Non-Radial Biquaternion](worked-examples-of-the-jordan-basis-of-a-non-radial-biquaternion.html), for the Non-Radial companion in the Jordan basis.
- [Symmetric and Antisymmetric Decomposition of the Four General Products](the-plain-bilinear-product.html), for the codes $\tilde Q_1\wedge_{*}\tilde Q_2$ and $\tilde Q_1\wedge_{\natural*}\tilde Q_2$ and the values of the two sesquilinear antisymmetric parts at the diagonal.
- [The Three Levels of the Spin-Half Carrier](the-three-levels-of-the-spin-half-carrier.html), for the two definitions used here, the pair as a multiplicity, and the right multiplier whose axis doubles.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the four strata and the comparison of the two cones.
- [Relations between the Biquaternion Exponential and the Fourier Kernel](relations-between-the-biquaternion-exponential-and-the-fourier-kernel.html), for the eigenbasis read in a root-adapted Fourier basis and the transverse cuts of the two decompositions.
- [The Biquaternion Eigenvalue Decomposition](the-biquaternion-eigenvalue-decomposition.html), for the spectral decomposition in the wider theory.
- Roger A. Horn and Charles R. Johnson, *Matrix Analysis* (2nd edition, Cambridge University Press, 2013), for the spectral projectors, the plain pairing and the matrix models.
- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995), for the identification of the biquaternion algebra with $M_2(\mathbb{C})$ and the spinor modules.
- Élie Cartan, *The Theory of Spinors* (Dover, 1981), for the classical theory of the two spinor copies.
