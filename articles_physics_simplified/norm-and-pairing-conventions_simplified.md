# __Norm and Pairing Conventions (simplified)__

----> <a href="../articles_physics/norm-and-pairing-conventions.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A norm is its form read at two equal arguments, so the four forms give four algebraic norms — plain $P$, quaternionic $N$, Hermitian $H$ and Krein $\mathrm{Kr}$, each a letter of two arities — and the norm-one glyph $\tilde U$ means $N=1$ and no other norm, while the polar word $\tilde Q=\varrho\exp(i\theta_{\mathrm{pha}})\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ (scale, central phase, boost, rotor) exists on the complement of the zero-divisor cone and is read in three bracketings whose domains are not nested.

Conventions only: existence and uniqueness of the word are proved in the polar-decomposition articles, the pairings in the article on the three pairings. No contravariant index appears anywhere in the series; the one metric is the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$, which raises nothing.

## The Load-Bearing Ideas

### 1. Four norms, one bar, four labelled bars

$$
\mathrm{Norm}(\tilde Q)=\mathrm{Form}(\tilde Q,\tilde Q),
$$

and this is a convention of notation, not of substance. Each bracket has two arities: $\langle\tilde Q_1,\tilde Q_2\rangle$ is the form, $\langle\tilde Q\rangle$ the norm; likewise for the other three. Read with one argument, the two bilinear norms take values in $\mathbb{C}$ and the two sesquilinear norms in $\mathbb{R}$, because a sesquilinear form has a real diagonal.

| Bracket | Form | Letter | Algebraic norm | Value | Realified inertia | Role |
|---|---|---|---|---|---|---|
| $\langle\tilde Q_1,\tilde Q_2\rangle=\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ | plain | $P$ | $Q_t^{2}-Q_x^{2}-Q_y^{2}-Q_z^{2}$ | $\mathbb{C}$ | $(4,4)$ | complex cone |
| $\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)$ | quaternionic | $N$ | $Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$ | $\mathbb{C}$ | $(4,4)$ | multiplicative; zero-divisor cone |
| $\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ | Hermitian | $H$ | $\lvert Q_t\rvert^{2}+\lvert Q_x\rvert^{2}+\lvert Q_y\rvert^{2}+\lvert Q_z\rvert^{2}$ | $\mathbb{R}$ | $(8,0)$ | definite; topology |
| $\langle\tilde Q_1,\tilde Q_2\rangle_{\natural*}=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^{*})$ | Krein | $\mathrm{Kr}$ | $\lvert Q_t\rvert^{2}-\lvert Q_x\rvert^{2}-\lvert Q_y\rvert^{2}-\lvert Q_z\rvert^{2}$ | $\mathbb{R}$ | $(2,6)$ | indefinite |

The plain letter is $P$ and not $B$, because $B$ is the modulus of the vector part, $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$. The quaternionic norm is the determinant in the $2\times2$ image and the multiplicative one, vanishing exactly on the zero-divisor cone; the Hermitian norm is the definite one and carries the topology; the quaternionic norm has a second spelling as the central element $\tilde Q\tilde Q^{\natural}$, where $\langle\tilde Q\rangle_{\natural}=c\,e_t$ names the same scalar coefficient $c$.

Bars around a complex element are the ordinary complex modulus, $\lvert Q\rvert=\sqrt{Q\bar Q}=\sqrt{q^{2}+q'^{2}}$ for $Q=q+iq'$, real and non-negative — not a bracket of the layer, which keeps its bracket, $\langle Q\rangle=Q^{2}$ and $\langle Q\rangle_{*}=Q\bar Q$. The same bars apply to a complex coefficient, $\lvert Q_{\imath}\rvert=\sqrt{q_{\imath}^{2}+{q'_{\imath}}^{2}}$, and over $\mathbb{C}$ the squared modulus is the Hermitian norm, $\lvert Q\rvert^{2}=\langle Q\rangle_{*}$. The argument of a nonzero $Q_t$ is the register angle $\theta_{\mathrm{pha}}=\arg Q_t$ in $Q_t=\lvert Q_t\rvert e^{i\theta_{\mathrm{pha}}}$, modulo $2\pi$, with principal value $-\pi<\operatorname{Arg}Q_t\le\pi$.

The base bar is the square root of the Hermitian norm — the one real non-negative norm of the four:

$$
\lVert\tilde Q\rVert=\bigl(\langle\tilde Q\rangle_{*}\bigr)^{1/2}=\Bigl(\sum_{\imath}\lvert Q_{\imath}\rvert^{2}\Bigr)^{1/2},
$$

and it is written bare, because the root is unique among the four and a label would separate nothing. The other three never take bars: the plain and quaternionic norms are complex, $P(e_t+(1+i)\vec e_x)=1-2i$ and $N(e_t+(1+i)\vec e_x)=1+2i$, and the Krein norm takes both signs, $\mathrm{Kr}(e_t+\vec e_x)=0$ and $\mathrm{Kr}(\vec e_x+\vec e_y+\vec e_z)=-3$; a root of such a value is not a norm. A label stands on the bar only for a *different* norm, and the corpus keeps four: the nuclear $\lVert A\rVert_{\mathrm{nuc}}$, spectral $\lVert f\rVert_{\mathrm{sp}}$, sup $\lVert f\rVert_{\mathrm{sup}}$ and operator $\lVert A\rVert_{\mathrm{op}}$ norms. A matrix or operator takes its own bracket: for $\mathsf M\in M_n(\mathbb{C})$ the Hermitian form is the trace form $\langle\mathsf M_1,\mathsf M_2\rangle_{*}=\operatorname{tr}(\mathsf M_1^{*}\mathsf M_2)$.

### 2. The unitary convention: $\tilde U$ means $N=1$ and no other norm

The glyphs $U$, $\tilde u$, $\tilde U$ mark an element of norm one; for the biquaternion algebra that norm is $N$ and only $N$. It does not mark a $*$-unitary element. "Norm one" is fixed layer by layer: on $\mathbb{C}$, $\lvert Q\rvert=1$ gives $\mathrm{U}(1)=S^{1}$; on $\mathbb{H}$, $\langle\tilde q\rangle_{\natural}=1$ gives $Sp(1)=S^{3}=\mathrm{SU}(2)$, and the rotors are these elements; on the split-quaternions it gives $\mathrm{SL}_2(\mathbb{R})$; on $\mathbb{B}$,

$$
\mathbb{B}^{\times}_{1}=\{\tilde Q:\langle\tilde Q\rangle_{\natural}=e_t\}\cong\mathrm{SL}(2,\mathbb{C}).
$$

The other three level sets exist and carry no glyph: $\{P=e_t\}$ is the complex hyperboloid, $\{H=1\}$ the unit sphere of $\mathbb{R}^{8}$, $\{\mathrm{Kr}=1\}$ the indefinite level set. Only $N$ decides invertibility, which is why it is the glyph's norm: $\{N=0\}$ is the origin together with the zero divisors, while the other three degenerate sets contain units. The phrase "the norm in view" belongs to the polar decompositions, where the author names the norm in the text; it is not a licence to read one glyph under four norms.

$*$-unitary is not norm one. The $*$-unitary group is

$$
\mathrm{U}(\mathbb{B})=\{\tilde Q:\tilde Q^{*}\tilde Q=e_t\}\cong\mathrm{U}(2)=S^{1}\cdot S^{3},
$$

of real dimension four, and the two conditions are independent: $\mathrm{U}(2)\cap\mathrm{SL}(2,\mathbb{C})=\mathrm{SU}(2)=S^{3}$; the set $\{H=1\}$ contains $\mathrm{U}(2)$ strictly (dimension seven against four); and $\mathbb{B}^{\times}_{1}$ does not contain $\mathrm{U}(2)$, since $\mathrm{U}(2)\not\subset\mathrm{SL}(2,\mathbb{C})$. A boost is a unit element and is not $*$-unitary: $\tilde U_{\Psi,\mathrm b}$ is $N$-norm one and $\tilde U_{\Psi,\mathrm b}^{*}\tilde U_{\Psi,\mathrm b}\neq e_t$. The glyph asserts the first and never the second; an article needing a $*$-unitary element states $\tilde Q^{*}\tilde Q=e_t$.

The letter $u$ names a unit element and nothing else: never a velocity, a speed, a Lorentz factor or a rapidity (the letter of a motion is $v$, the four-velocity is $\tilde V_{\Phi}$). The exponential is $\exp(\cdot)$, never $e^{\cdot}$, since $e$ is the base. Coordinates carry the unit's letter and their direction's label, $\tilde U=U_te_t+U_x\vec e_x+U_y\vec e_y+U_z\vec e_z$ with $U_{\imath}=u_{\imath}+iu'_{\imath}$; subscripts may be added, $\tilde U_1,\tilde U_2$. The boost of rapidity $\theta_{\mathrm{rap}}$ along the unit $\vec u_{\mathrm b}$ is the Hermitian norm-one element

$$
\tilde U_{\Psi,\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}.
$$

### 3. The polar word and the two norms it is read against

The domain is the complement of the zero-divisor cone, $\langle\tilde Q\rangle_{\natural}\neq0$, and no larger set. Every element there is the ordered product

$$
\tilde Q=\varrho\,\exp(i\theta_{\mathrm{pha}})\,\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r},\qquad \varrho>0,\quad -\tfrac{\pi}{2}<\theta_{\mathrm{pha}}\le\tfrac{\pi}{2},\quad \theta_{\mathrm{rap},w}\ge0,\quad \theta_{\mathrm{rot}}\in[0,2\pi],
$$

with four factors: the real central scale $\varrho$ (dilation by $\varrho^{2}$); the central unit phase $\exp(i\theta_{\mathrm{pha}})$ (scalar multiplication); the Hermitian positive boost $\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap},w})=\cosh\frac{\theta_{\mathrm{rap},w}}{2}e_t+i\sinh\frac{\theta_{\mathrm{rap},w}}{2}\vec u_{\mathrm b}$ of determinant $1$, acting by congruence $X\mapsto\tilde U_{\Psi,\mathrm b}X\tilde U_{\Psi,\mathrm b}^{*}$; and the real unit quaternion rotor $\tilde u_{\mathrm r}=\cos\frac{\theta_{\mathrm{rot}}}{2}e_t+\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ (a rotation, not a boost), acting by conjugation $X\mapsto\tilde u_{\mathrm r}X\tilde u_{\mathrm r}^{*}$. The order is forced: scale and phase are central, the boost stands on the left of the rotor, and the rotor is what remains. The word is a section of the word map, not of the exponential; the two coincide only when the exponents commute, and the defect is the Baker–Campbell–Hausdorff term.

The modulus is the square root of the quaternionic norm, not of the Hermitian one: $\varrho e^{i\theta_{\mathrm{pha}}}=\sqrt{\langle\tilde Q\rangle_{\natural}}$ on the principal branch, multiplicative, vanishing exactly on the cone. The Hermitian norm is the total size, carries the topology, and never enters the existence condition. Two warnings: a square root of the Hermitian norm is the topological norm (real) and not the polar modulus (complex), and the polar articles' $E^{2}=\sum_{\imath}\lvert Q_{\imath}\rvert^{2}$ is not the physical energy — for a four-momentum it is $m^{2}\cosh2\theta_{\mathrm{rap}}$, not $m^{2}\cosh^{2}\theta_{\mathrm{rap}}$.

### 4. Four objects called a boost, and the four-momentum

Four distinct objects carry the word, and the factor of two between them is the most common error in the corpus. The frame rotor $\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}})$ has exponent angle $\theta_{\mathrm{rap}}/2$ and acts linearly on a spinor by left multiplication; the four-vector factor $\mathcal B_{\Psi}=\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}})^{-2}=\cosh\theta_{\mathrm{rap}}e_t-i\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm b}$ has exponent angle $-\theta_{\mathrm{rap}}$; the generator is the Hermitian element $\tfrac12 i\theta_{\mathrm{rap}}\vec u_{\mathrm b}$ whose exponential is the frame rotor; and the rapidities are $\theta_{\mathrm{rap}}$ (kinematic) and $\theta_{\mathrm{rap},w}=2\theta_{\mathrm{rap}}$ for a four-vector element, whose word axis is opposite the frame axis. A four-vector is bilinear in the spinor, so the word stores the boost in the frame rotor and deposits it twice in the four-vector.

The one parameter, three readings: $\beta=\tanh\theta_{\mathrm{rap}}$, $\gamma=\cosh\theta_{\mathrm{rap}}$, $\sinh\theta_{\mathrm{rap}}=\sinh\theta_{\mathrm{rap}}$, with $d\theta_{\mathrm{rap}}/d\beta=\gamma^{2}$; the boost is the hyperbolic rotation of the $(t,x)$ plane by arc length $\theta_{\mathrm{rap}}$, so collinear boosts add angles, $\theta_1+\theta_2$, and the velocity-addition formula is the theorem $\tanh(\theta_1+\theta_2)=(\tanh\theta_1+\tanh\theta_2)/(1+\tanh\theta_1\tanh\theta_2)$ rather than the definition. The speed $v$, the ratio $\beta$ and the factor $\gamma$ are readings, kept wherever a measured number is printed.

With $\tilde P_{\Phi}=i(E)e_t+\vec p$, $E=m\cosh\theta_{\mathrm{rap}}$ and $\vec p=m\sinh\theta_{\mathrm{rap}}\,\vec u_p$,

$$
\tilde P_{\Phi}=im\,\mathcal B_{\Psi},\quad \mathcal B_{\Psi}=e^{-i\theta_{\mathrm{rap}}\vec u_p},\quad \varrho e^{i\theta_{\mathrm{pha}}}=im,\quad \Theta=-i\theta_{\mathrm{rap}},\quad \vec U=\vec u_p,
$$

with $B=\lvert\vec p\rvert$ and eigenvalues $\eta_{\pm}=Q_t\pm iB=im\,e^{\pm\theta_{\mathrm{rap}}}$. Since $\vec u_p^{2}=-e_t$, $\mathcal B_{\Psi}=\cosh\theta_{\mathrm{rap}}e_t-i\sinh\theta_{\mathrm{rap}}\vec u_p$: its scalar part is real and at least one, the $i$ sits only on the bivector term, and it is not a phase. Three errors to avoid: writing $\Theta=+i\theta_{\mathrm{rap}}$ swaps the eigenvalues; using $\theta_{\mathrm{rap}}$ for the word parameter when the element is a four-vector halves the rapidity; taking the frame rotor for the four-vector factor gives $im\,\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}})$, a four-vector of rapidity $\theta_{\mathrm{rap}}/2$. The Hamilton axis points along the momentum, the word's axis in $\mathcal B_{\Psi}$ opposite it.

### 5. Trace, determinant and the Born ratio

The trace in this series is read on the $2\times2$ image:

$$
\operatorname{tr}\mathsf M_2(\tilde Q)=2\,\mathrm{Sc}\,\tilde Q=2Q_t .
$$

The factor $2$ is forced by $\mathsf M_2(e_t)=I_2$ and cannot be divided out; it cancels in every ratio, and the Born weight *is* a ratio:

$$
p=\frac{\langle\tilde{Ϛ}_{\Psi},\tilde H_{\Psi}\rangle_{*}}{\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}}=\frac{2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_{\Psi})}{2\,\mathrm{Sc}\,\tilde{Ϛ}_{\Psi}},\qquad 2\,\mathrm{Sc}\,\tilde{Ϛ}_{\Psi}=1\iff\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\tfrac12,
$$

with $\tilde{Ϛ}_{\Psi}$ a state and $\tilde H_{\Psi}$ an effect. A normalised state therefore has matrix trace one; dropping the $2$ from the trace and inserting it in the ratio are the two opposite mistakes. The word *trace* is used for the trace of a carrier named in the sentence: the matrix image here, or a cyclic functional on the algebra, $\tau(xy)=\tau(yx)$; an element is read in $\mathrm{Sc}$, and *traceless* on an element is written *scalar-free*. A determinant is the multiplicative norm of the algebra and the determinant of the image is its carrier, at exponent $1$: $\det\mathsf M_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$; the exponent is the multiplicity of the image because a product of eigenvalues needs no dimension count.

### The three pairings are three bracketings with non-nested domains

| Pairing | Factorisation | Fails when | Witness |
|---|---|---|---|
| word | $\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ | $\langle\tilde Q\rangle_{\natural}=0$ | any element of the cone |
| quaternion | $\tilde q\,e^{i\theta_{\mathrm{rap}}}$ | $\tilde q_r=0$ (the construction, on the word's domain) | $i\vec e_x+i\vec e_y$: $N=-2$ but $\tilde q_r=0$ |
| Hamilton | $\varrho e^{i\theta_{\mathrm{pha}}}e^{\vec U\Theta}$ | $\langle\vec Q,\vec Q\rangle_{\natural}=0$ | $e_t+\vec e_x+i\vec e_y$: $N=1$ but $\langle\vec Q,\vec Q\rangle_{\natural}=0$ |
| Cartan | $\tilde Q_H\tilde Q_0$ | $\langle\tilde Q\rangle_{\natural}=0$; the widest | $e_t+i\vec e_x$: on the cone (generalised form gives a partial isometry) |

The domains are not nested: the quaternion construction can fail where the word exists, and the Hamilton pairing can fail where both exist. The tangent equation $\tan\theta_{\mathrm{rap}}=\tilde q_r^{-1}\tilde q_i$ has no real solution exactly when $\tilde q_r^{-1}\tilde q_i$ is a unit pure quaternion, and that case forces $\langle\tilde Q\rangle_{\natural}=0$, so on the complement of the cone the construction exists exactly when $\tilde q_r\neq0$ — but $\tilde q_r\neq0$ alone is not sufficient on the whole algebra, since $e_t+i\vec e_x$ has $\tilde q_r=e_t$ and lies on the cone.

## Five-Sentence Summary

1. Each form read at two equal arguments gives a norm, and the four are $P$, $N$, $H$ and $\mathrm{Kr}$, $P$ and $N$ complex-valued and $H$ and $\mathrm{Kr}$ real, with only $H$ definite and only $N$ multiplicative and decisive for invertibility.
2. The base bar is the square root of the Hermitian norm and is written bare; the plain, quaternionic and Krein norms never take bars, and a labelled bar is reserved for a different norm altogether.
3. The glyph $\tilde U$ means $N$-norm one, $\mathbb{B}^{\times}_{1}\cong\mathrm{SL}(2,\mathbb{C})$, which is not the $*$-unitary condition $\mathrm{U}(\mathbb{B})\cong\mathrm{U}(2)$ of real dimension four, since neither group contains the other.
4. The polar word $\tilde Q=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ exists off the zero-divisor cone, with modulus the quaternionic root and the Hermitian norm entering only as the topological size.
5. The trace is $2\,\mathrm{Sc}\,\tilde Q=2Q_t$ with a forced factor $2$ that cancels in the Born ratio, the determinant is $N$ at exponent one, and the three pairings' domains are not nested.

## One-Sentence Version

The four algebraic norms $P$, $N$, $H$, $\mathrm{Kr}$ are their forms at equal arguments, only $H$ is definite and only $N$ multiplicative and invertibility-deciding, the glyph $\tilde U$ means $N=1$ rather than $*$-unitarity, and the polar word with its four factors is read off the cone in three bracketings whose domains are not nested.

## What This Simplification Omits

- The per-layer unitary tables (real, split-complex, dual, reduced-biquaternion, split-biquaternion layers), the full Baker–Campbell–Hausdorff discussion, and the generalised polar decomposition on the cone.
- The Summary of Notation and the Further Reading, and the details of the operator and matrix norm conventions.

Kept: the four norms with values, inertias and roles; the modulus, argument and base-bar rules with the four examples; the layer-by-layer norm-one sets; $\mathbb{B}^{\times}_{1}$ and $\mathrm{U}(\mathbb{B})$ with their dimensions and intersections; the polar word with its four factors and ranges; the modulus-versus-topological-norm warning; the four boosts with the factor of two; the four-momentum eigenvalues; the trace $2\,\mathrm{Sc}\,\tilde Q$, the determinant, the Born ratio, and the three pairings' witnesses.
