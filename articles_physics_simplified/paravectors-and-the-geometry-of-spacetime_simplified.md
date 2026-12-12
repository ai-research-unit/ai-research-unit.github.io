# __Paravectors and the Geometry of Spacetime (simplified)__

----> <a href="../articles_physics/paravectors-and-the-geometry-of-spacetime.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A paravector $p=p_te_t+i\vec p$ — the scalar unit plus the three positive-definite generators, with a *real* time — is a spacetime vector written in the algebra of physical space, and it is exactly the Hermitian subspace $\mathbb{B}_\Psi$ of the corpus, so that the corpus's imaginary time $ir'_t$ is not removed but relocated, and the boost becomes one multiplication, $p\mapsto\tilde V_{\Phi,\mathrm p}p_\parallel+p_\perp$, rather than a two-sided congruence.

## The Load-Bearing Ideas

### 1. The algebra of physical space is the informational sector

The three imaginary vectors $i\vec e_{\imath}$ satisfy $(i\vec e_j)(i\vec e_{\imath})+(i\vec e_{\imath})(i\vec e_j)=2\delta_{j\imath}e_t$, because $(i\vec e_j)(i\vec e_{\imath})=-\vec e_j\vec e_{\imath}$ and $(i\vec e_{\imath})^{2}=+e_t$; with $e_t$ they generate a three-dimensional positive-definite real algebra, and that algebra is all of $\mathbb{B}$. The paravector space is

$$
\mathcal P=\operatorname{span}_{\mathbb{R}}\{e_t,\ i\vec e_x,\ i\vec e_y,\ i\vec e_z\}=\bigl\{p_te_t+i\vec p:\ p_t\in\mathbb{R},\ \vec p\in\mathbb{R}^{3}\bigr\},
$$

which is the Hermitian subspace $\mathbb{B}_\Psi$, the fixed space of the star, and the material sector is its central-imaginary multiple, $\mathbb{B}_\Phi=i\mathbb{B}_\Psi$. The two readings are one decomposition — scalar part $p_te_t$ and vector part $i\vec p$ — the corpus reading them as the Hermitian half of $\mathbb{B}$ and the source as the time and space components of a spacetime vector.

Three squares are in play and must not be confused: the Euclidean square $\vec p\cdot\vec p=p_x^{2}+p_y^{2}+p_z^{2}$ is a number and positive definite; the algebra square $\vec p\,\vec p=-(\vec p\cdot\vec p)e_t$ is an element and negative definite; and the square of the vector part, $(i\vec p)(i\vec p)=+(\vec p\cdot\vec p)e_t$, is a third, positive again. The norm,

$$
p\,p^{\natural}=(p_te_t+i\vec p)(p_te_t-i\vec p)=\bigl(p_t^{2}-\vec p\cdot\vec p\bigr)e_t=\langle p\rangle_{\natural}e_t,
$$

is a number and the product is that number times $e_t$ — the Minkowski form of inertia $(+,-,-,-)$ of the informational sector. The material sector carries the same form with the opposite overall sign, $\langle ip\rangle_{\natural}=i^{2}\langle p\rangle_{\natural}=-(p_t^{2}-\vec p\cdot\vec p)$, so a paravector is timelike, lightlike or spacelike exactly when the corresponding material element is, the two conventions differing by the sign of the interval and by nothing else; the null cone is the same set in both readings.

### 2. Two conjugations, and why the dictionary needs both

The source's overbar is the quaternion conjugation ${}^{\natural}$: it negates the three vector units, fixes $e_t$ and the central $i$, and reverses the order of a product. Its dagger is the star ${}^{*}=\overline{\cdot^{\natural}}$, the Hermitian conjugation: it fixes the three imaginary vectors and negates $i$. They agree on the real scalars and on nothing else — on $i$ they already differ, $i^{\natural}=i$ and $i^{*}=-i$ — so they must not be interchanged; the one acting on a paravector is ${}^{\natural}$, the one appearing in the boost is ${}^{*}$, and that ${}^{*}$ is the identity on $\mathcal P$ is the defining property of $\mathbb{B}_\Psi$, not a coincidence.

Multiplication by $i$ alone exchanges the sectors, $i\mathbb{B}_\Psi=\mathbb{B}_\Phi$, but does not preserve the labels: it sends $i\vec e_{\imath}$ to $-\vec e_{\imath}$. The dictionary that keeps them is $i$ composed with the quaternion conjugation, $\tilde Q=ip^{\natural}$, because ${}^{\natural}$ negates the imaginary vector part and the multiplication negates it back; the plain dual $ip$ is the material element of the *parity-reflected* event. That is the whole cost of the change of time convention. In coordinates, $p=r'_te_t+i(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z)$ corresponds to $\tilde R_\Phi=ir'_te_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$: the two readings carry the *same* numbers, one with a real time and one with an imaginary one.

### 3. The boost rule: one multiplication instead of a congruence

For a frame rotor $\tilde U_{\Psi,\mathrm b}$ of rapidity $\theta_{\mathrm{rap}}$ about the unit direction $\vec u_{\mathrm b}$, with $\tilde V_{\Phi,\mathrm p}=\tilde U_{\Psi,\mathrm b}^{2}$ the proper velocity, split a paravector into the part coplanar with the boost plane and the part orthogonal to it, $p_\parallel=p_te_t+i(\vec p\cdot\vec u_{\mathrm b})\vec u_{\mathrm b}$ and $p_\perp=i(\vec p-(\vec p\cdot\vec u_{\mathrm b})\vec u_{\mathrm b})$; then

$$
\tilde U_{\Psi,\mathrm b}\,p\,\tilde U_{\Psi,\mathrm b}^{*}=\tilde V_{\Phi,\mathrm p}\,p_\parallel+p_\perp .
$$

The two parts transform separately: two orthogonal imaginary vectors anticommute, so for $p_\perp$ the cross terms cancel and the squared term gives $\cosh^{2}(\theta_{\mathrm{rap}}/2)-\sinh^{2}(\theta_{\mathrm{rap}}/2)=1$, leaving $p_\perp$ fixed; while $p_\parallel$ commutes with the rotor, so the congruence collapses to a square, $\tilde U_{\Psi,\mathrm b}p_\parallel\tilde U_{\Psi,\mathrm b}=\tilde U_{\Psi,\mathrm b}^{2}p_\parallel=\tilde V_{\Phi,\mathrm p}p_\parallel$.

The operator content is that one two-sided action on the paravector space is a left multiplication on one part and no multiplication at all on the other — the proper velocity multiplies the coplanar part and the orthogonal part is fixed — and that is why a boost of a plane wave is a pair of one-sided operations rather than a conjugation. Against the two-sided operator the rule needs one factor instead of two; against a matrix it needs no basis in which the boost is aligned.

The proper velocity itself is $\tilde V_{\Phi,\mathrm p}=\gamma(e_t+\tanh\theta_{\mathrm{rap}} i\vec u_{\mathrm{rap}})$ with $\tanh\theta_{\mathrm{rap}}=v$ and $\gamma=\cosh\theta_{\mathrm{rap}}$, and $\tilde V_{\Phi,\mathrm p}\tilde V_{\Phi,\mathrm p}^{\natural}=\gamma^{2}(\operatorname{sech}^{2}\theta_{\mathrm{rap}})e_t=e_t$, so $\langle\tilde V_{\Phi,\mathrm p}\rangle_{\natural}=1$ — the paravector form of the constant length of the four-velocity. The corpus's four-velocity is the material element $\tilde V_\Phi=\gamma(i\,e_t+\vec v)=\gamma c(ie_t+\tanh\theta_{\mathrm{rap}}\vec u_{\mathrm{rap}})$, related by $\tilde V_\Phi=ic\tilde V_{\Phi,\mathrm p}^{\natural}$: the paravector is Hermitian with a real time component, the four-velocity anti-Hermitian with an imaginary one, and $i\tilde V_{\Phi,\mathrm p}$ alone would carry the space part with the wrong sign. The frame rotor is itself a paravector, the half-angle one, with $\tilde U_{\Psi,\mathrm b}^{2}=\cosh\theta_{\mathrm{rap}}e_t+\sinh\theta_{\mathrm{rap}}i\vec u_{\mathrm{rap}}=\tilde V_{\Phi,\mathrm p}$, $\gamma=\cosh\theta_{\mathrm{rap}}$ and $\gamma\tanh\theta_{\mathrm{rap}}=\sinh\theta_{\mathrm{rap}}$, its inverse being its quaternion conjugate.

### 4. Biparavectors are the six planes, and the field is one

A biparavector is a product of two orthogonal paravectors and represents a plane in spacetime; spacetime has four dimensions, so there are $\binom{4}{2}=6$ independent planes, and in the corpus's basis they are simply the three imaginary vector units and the three real ones — $\{i\vec e_x,i\vec e_y,i\vec e_z\}\cup\{\vec e_x,\vec e_y,\vec e_z\}$ — because $(i\vec e_j)(i\vec e_{\imath})=-\vec e_j\vec e_{\imath}$ is a real vector for $j\neq\imath$. The first triple are the planes containing the time direction, the timelike (boost) planes; the second are the spacelike (rotation) planes; the biparavector space is the corpus's six-dimensional pure subspace $\mathbb{B}_V$, and a biparavector with a part in each triple generates a general Lorentz transformation. The six planes are also the union of the vector parts of the two sectors — $i\vec e_{\imath}$ the vector part of a paravector, $\vec e_{\imath}$ that of a material element — which is the algebraic reason a boost and a rotation are two readings of one six-dimensional object.

The field strength is a biparavector: Baylis writes $F=\vec E+ic\vec B$, one element of each triple, and the corpus's pure-vector $\tilde F=i\vec E-c\vec B$ is the same object up to normalisation — multiplying by $-i$ and using $\vec B=\mu\vec H$ and $c=1/\sqrt{\epsilon\mu}$ gives $\vec E+i\vec B/\sqrt{\epsilon\mu}=\vec E+ic\vec B$ — the two readings putting the factor $i$ on opposite halves, which is the algebraic content of the electric–magnetic asymmetry.

### 5. Grading, and the three named subspaces

| object | grades | basis | real dim | corpus subspace |
|---|---|---|---|---|
| scalar | $0$ | $e_t$ | $1$ | centre $\mathbb{B}_C$ |
| pseudoscalar | $3$ | $i$ | $1$ | centre $\mathbb{B}_C$ |
| vector | $1$ | $i\vec e_{\imath}$ | $3$ | vector part of $\mathbb{B}_\Psi$ |
| bivector | $2$ | $\vec e_{\imath}$ | $3$ | vector part of $\mathbb{B}_\Phi$ |
| paravector | $0+1$ | $e_t,\ i\vec e_{\imath}$ | $4$ | $\mathbb{B}_\Psi$ |
| biparavector | $1+2$ | $i\vec e_{\imath},\ \vec e_{\imath}$ | $6$ | $\mathbb{B}_V$ |
| triparavector | $2+3$ | $\vec e_{\imath},\ i$ | $4$ | $\mathbb{B}_\Phi$ |

The four single grades carry the eight real dimensions between them, and each named object is a sum of consecutive grades; the last three rows are the three four- and six-dimensional objects of the algebra, each a subspace the corpus already names. The two four-dimensional sectors intersect in nothing but zero, and their vector parts are complementary halves of $\mathbb{B}_V$.

Multiplication by $i$ sends a paravector to a triparavector, $ip=pi=p_ti-\vec p$, so the dual carries $\mathbb{B}_\Psi$ onto $\mathbb{B}_\Phi$; the space part changes sign under the dual, so $ip$ is the material element of the reflected event and the material element of the event itself is $ip^{\natural}$. The identification $\mathrm{Cl}_{3,0}\cong\mathrm{Cl}^{+}_{1,3}$ is a *renaming*: a vector here is a plane there, and the two algebras hold the same eight components under different names — the cost is the renaming, the saving is that nothing is duplicated, since in the algebra of physical space the eight real dimensions are all there is.

A caution about the wedge: the corpus's $\wedge$ is the antisymmetric plain bilinear product, whose scalar part vanishes, so $p\wedge q=-\vec p\times\vec q$ — the negative cross product of the spatial parts, a pure element; it is *not* the exterior product of $\Lambda^{2}\mathbb{C}^{4}$, since the commutator is not associative whereas the exterior product is, and the wedge is valued in the algebra rather than in a space of two-forms.

### 6. Velocity composition, and the rotation that appears

If $B$ moves with proper velocity $\tilde V_{\Phi,\mathrm p,BA}=\tilde U_{\Psi,\mathrm b,BA}^{2}$ relative to $A$ and $C$ with $\tilde V_{\Phi,\mathrm p,CB}=\tilde U_{\Psi,\mathrm b,CB}^{2}$ relative to $B$, then the rotor of $C$ relative to $A$ is $\tilde U_{CA}=\tilde U_{\Psi,\mathrm b,BA}\tilde U_{\Psi,\mathrm b,CB}$, and the boost rule applied to $\tilde V_{\Phi,\mathrm p,CB}$ gives

$$
\tilde V_{\Phi,\mathrm p,CA}=\tilde V_{\Phi,\mathrm p,BA}\,\tilde V_{\Phi,\mathrm p,CB}^{\parallel}+\tilde V_{\Phi,\mathrm p,CB}^{\perp},
$$

the split taken relative to $\vec u_{\mathrm b,BA}$: the second velocity is boosted by the first and its transverse part is untouched. For $\vec v_{BA}=0.5c\,\vec e_x$ and $\vec v_{CB}=0.4c\,\vec e_y$ the rule gives $\tilde V_{\Phi,\mathrm p,CA}=1.2599(e_t+i(0.5\vec e_x+0.34641\vec e_y))$ and $\vec v_{CA}=(0.5,0.34641,0)c$ — the textbook value $v_y=v_y'/[\gamma_{BA}(1+\tanh\theta_{\mathrm{rap}}_{BA}\tanh\theta_{\mathrm{rap}}'_x)]$ with $\tanh\theta_{\mathrm{rap}}'_x=0$, the composed Lorentz factor being $\gamma_{CA}=1/\sqrt{1-0.5^{2}-0.34641^{2}}=1.2599$; the transverse part keeps its direction and loses the factor $\gamma_{BA}$, and no transverse velocity appears in the denominator because the component of $\vec v_{CB}$ along $\vec v_{BA}$ vanishes.

The composite is not a boost: $\tilde U_{CA}$ is a product of two Hermitian elements, hence Hermitian only when they commute, though of norm one since the norm is multiplicative. Its polar word is $\tilde U_{CA}=\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ with $\tilde u_{\mathrm r}$ a real unit rotor, and then $\tilde U_{CA}\tilde U_{CA}^{*}=\tilde U_{\Psi,\mathrm b}^{2}=\tilde V_{\Phi,\mathrm p,CA}$ — the rotor factor being the Wigner (Thomas) rotation, the algebraic reason the composition of two boosts is not a boost; in the example it is a rotation of $6.40^{\circ}$ about $-\vec e_z$, sign and axis fixed by the order of the factors. The naive reading $\tilde V_{\Phi,\mathrm p,CA}=\tilde U_{CA}^{2}$ is right only in the collinear case, where $\tilde u_{\mathrm r}=e_t$. For collinear boosts the factors commute and the law collapses to $\tilde V_{\Phi,\mathrm p,CA}=\tilde V_{\Phi,\mathrm p,BA}\tilde V_{\Phi,\mathrm p,CB}$, giving $\tanh\theta_{\mathrm{rap}}_{CA}=(\tanh\theta_{\mathrm{rap}}_{BA}+\tanh\theta_{\mathrm{rap}}_{CB})/(1+\tanh\theta_{\mathrm{rap}}_{BA}\tanh\theta_{\mathrm{rap}}_{CB})$ and $\gamma_{CA}=\gamma_{BA}\gamma_{CB}(1+\tanh\theta_{\mathrm{rap}}_{BA}\tanh\theta_{\mathrm{rap}}_{CB})$. For non-collinear boosts the product of the two proper velocities is not a proper velocity at all — the standard trap.

### 7. What the reading adds, and what it does not

It adds a real time — the null cone is a cone in a four-dimensional real space with an indefinite form, not the image of one under multiplication by $i$; a computational rule — the boost as one multiplication, with a plane-geometric bookkeeping in which a boost is a function of the timelike plane and a rotation of the spacelike plane; and a plane-valued field — the field strength as a biparavector, a sum of the two triples. It does not add a different theory: the paravector space is $\mathbb{B}_\Psi$, its conjugation is ${}^{\natural}$, the star is the identity there, and the Lorentz group is the same group of unit-norm biquaternions; every external result written in the algebra of physical space is a result of the corpus in a different basis, and the dictionary is the whole of the translation. The corpus writes the *anti-Hermitian* reading of the same four-vector; the paravector interpretation writes the *Hermitian* one, and the two are exchanged by the central $i$ composed with ${}^{\natural}$.

## What the Article Does Not Claim

- It does not present a different theory: the Lorentz group, the null cone, the field and its invariants are the same objects under a change of basis.
- The corpus's $\wedge$ is not the exterior product of $\Lambda^{2}\mathbb{C}^{4}$.
- The product of two non-collinear proper velocities is not a proper velocity; the naive product is the standard trap.
- The composite of two boosts is not a boost unless they commute.
- The gamma matrices are basis operators, not elements, and carry no frame label.

## Five-Sentence Summary

1. The paravectors of the algebra of physical space are the Hermitian subspace $\mathbb{B}_\Psi$, so a spacetime vector can be written with a real time and the corpus's imaginary time is only relocated.
2. Three squares — Euclidean, algebra and vector-part — must be kept apart, and the paravector norm $p_t^{2}-\vec p\cdot\vec p$ is the Minkowski form whose material counterpart carries the opposite overall sign.
3. The two conjugations ${}^{\natural}$ and ${}^{*}$ differ on $i$, and the dictionary between the readings is $i$ composed with ${}^{\natural}$, the plain dual being the parity-reflected event.
4. The boost rule $\tilde U_{\Psi,\mathrm b}p\tilde U_{\Psi,\mathrm b}^{*}=\tilde V_{\Phi,\mathrm p}p_\parallel+p_\perp$ replaces the two-sided congruence with one multiplication, multiplying the coplanar part and fixing the orthogonal part.
5. Biparavectors are the six spacetime planes and the field strength is one of them, while velocity composition follows the same rule and leaves a Wigner rotation of $6.40^{\circ}$ in the example.

## One-Sentence Version

Reading the biquaternions as paravectors gives spacetime a real time and turns the boost into a single multiplication, without changing any object of the theory — only the basis in which it is written.

## What This Simplification Omits

- The detailed proof steps of the boost rule beyond the two-part argument; the Summary of Notation and Further Reading.

Kept: the anticommutation with $2\delta_{j\imath}e_t$; the paravector space as a real span and its identification with $\mathbb{B}_\Psi$ and $\mathbb{B}_\Phi=i\mathbb{B}_\Psi$; all three squares with their signs; the norm product with $e_t$ and the material sign reversal; the timelike/lightlike/spacelike agreement and the shared null cone; both conjugations with their actions and the $i^{\natural}=i$, $i^{*}=-i$ difference; the $ip^{\natural}$ dictionary and the parity-reflected dual; the coordinate correspondence with $r'_t$; the boost rule with both parts, the anticommutation and squaring arguments, the operator reading and the two savings; the proper velocity with the unimodularity and the $ic\tilde V_{\Phi,\mathrm p}^{\natural}$ relation; the rotor as a paravector with the half-angle identities; the $\binom{4}{2}=6$ planes, both triples, the $\mathbb{B}_V$ identification and the sector-union reading; $F=\vec E+ic\vec B$ against $\tilde F=i\vec E-c\vec B$ with the normalisation; the full grading table; the dual $ip=p_ti-\vec p$ and the reflected event; the $\mathrm{Cl}_{3,0}\cong\mathrm{Cl}^{+}_{1,3}$ renaming with its cost and saving; the wedge caution with $-\vec p\times\vec q$; the composition law with the $0.5c$/$0.4c$ example, $1.2599$ and $0.34641$; the polar word, the Wigner rotation at $6.40^{\circ}$ about $-\vec e_z$ and the collinear formulas for $\tanh\theta_{\mathrm{rap}}$ and $\gamma$; the standard trap; and the three additions with the not-a-different-theory disclaimer.
