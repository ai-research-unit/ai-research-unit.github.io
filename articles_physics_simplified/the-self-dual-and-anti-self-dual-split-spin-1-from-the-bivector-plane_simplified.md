# __The Self-Dual and Anti-Self-Dual Split: Spin 1 from the Bivector Plane (simplified)__

----> <a href="../articles_physics/the-self-dual-and-anti-self-dual-split-spin-1-from-the-bivector-plane.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Integer spin lives not in the spinor module but in the algebra's antisymmetric tensors, where the Hodge dual of the field strength is nothing but minus left multiplication by the scalar imaginary, $\star\tilde F=-i\tilde F$ — so that the six-dimensional two-form splits into a self-dual and an anti-self-dual half, each of which is pure spin one under rotations.

## The Load-Bearing Ideas

### 1. Why integer spin needs another representation

The four-vector representation is $(\tfrac12,\tfrac12)$, of complex dimension four, and its restriction to rotations is $(\tfrac12,\tfrac12)|_{SU(2)}\cong\tfrac12\otimes\tfrac12\cong1\oplus0$ — dimension $3\oplus1$: a three-dimensional spin-one piece (the spatial components) and a one-dimensional spin-zero piece (the time component), which is why the four-vector alone does not isolate integer spin. The antisymmetric tensor representation is the antisymmetric square of the four-vector, $\Lambda^{2}((\tfrac12,\tfrac12))\cong(1,0)\oplus(0,1)$, of complex dimension $3+3=6$, the complexification of the real six-dimensional two-form space; its two summands are conjugate to one another and each restricts to a *pure* spin-one multiplet with no spin-zero piece. The dimension count is the whole content of the split: a real two-form has six real components, the same as a complex three-vector; the complexification doubles that to six complex components, and the Hodge dual, whose square is $-1$, separates them into two three-dimensional complex eigenspaces — the two summands, with the real two-form the real form on which the halves are conjugate.

| representation | restriction to $SU(2)$ | weights |
|---|---|---|
| $(\tfrac12,\tfrac12)$ | $1\oplus0$ | $\{+1,0,0,-1\}$ |
| $(1,0)\oplus(0,1)$ | $1\oplus1$ | $\{+1,0,-1\}\oplus\{+1,0,-1\}$ |

A single spin-one multiplet has one state of each weight; the extra weight-zero state in the four-vector is a spin-zero multiplet, and the two-form has no extra zero — so the antisymmetric tensor is pure integer spin. This is the algebraic content of the statement that the vector potential carries a scalar admixture while the field strength does not.

### 2. The carrier: the vector part of the algebra

The vector part $\mathbb{B}_V=\{Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\}$ has complex dimension three, equivalently real dimension six with basis $\{\vec e_x,\vec e_y,\vec e_z,i\vec e_x,i\vec e_y,i\vec e_z\}$ — the six bivectors of the Clifford algebra, the three rotation generators being the images of $\vec e_{\imath}$ and the three boost generators the images of $i\vec e_{\imath}$. The real vector part is therefore at once the space of real antisymmetric tensors, that is of bivectors and field strengths, and the Lorentz Lie algebra $\mathfrak{so}(1,3)$ with the commutator bracket — and that is not a coincidence of dimension: both are the antisymmetric square of the four-vector space, which in the $ir'_t$ convention is the material sector $\mathbb{B}_\Phi=\operatorname{span}\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$. The field strength is a pure vector, $\tilde F=i\vec E-\vec B\in\mathbb{B}_V$ for a vacuum field, $\epsilon=\mu=1$, imaginary electric part and real magnetic part, and the standard combination $\vec N=\vec E+i\vec B$, $\tilde F=i\vec N$, is the Riemann–Silberstein vector: the complex structure appearing in $\vec N$ is the algebra's scalar imaginary, the same complex structure that defines the Hodge dual.

### 3. The Hodge dual is minus the scalar imaginary

$$
\star(\vec E,\vec B)=\left(\vec B,-\vec E\right),\qquad \star^{2}=-1,\qquad \star\vec N=-i\vec N,
$$

since $\star(\vec E+i\vec B)=\vec B-i\vec E=-i(\vec E+i\vec B)$; hence

$$
\boxed{\ \star\tilde F=-i\tilde F\ }
$$

The sign is worth checking without the shortcut: $\star\tilde F=i\star\vec E-\star\vec B=i\vec B+\vec E$ and $-i\tilde F=-i(i\vec E-\vec B)=\vec E+i\vec B$ — the same, with no assumption on the field's time dependence or wavevector. The identity is linear in the field, so one check covers all superpositions: with $\epsilon$ and $\mu$ fixed and $\vec E,\vec B$ taken as a sum of two unrelated uniform fields — two Fourier components with different wavevectors and independent amplitudes — the residual of $\star\tilde F+i\tilde F$ is at the level of $10^{-16}$ in units where the components are of order one, the floating-point round-off. Because $\star$ is real-linear with $\star^{2}=-1$ it is a complex structure on the six-dimensional real vector part, and the identity says this complex structure is, up to sign, the algebra's own: left multiplication by $i$ is central, squares to $-1$ and preserves the vector part, and $\star\tilde F=-i\tilde F=\tilde F(-i)$ since $i$ is central, so left and right multiplication agree — no Clifford generator, no gamma matrix, no choice of representation enters.

### 4. The projectors and the split

$$
\tilde\Pi_{\mathrm{id},sd,asd}=\tfrac12(1\pm i\star),\qquad \star\tilde\Pi_{\mathrm{id},sd,asd}=\mp i\,\tilde\Pi_{\mathrm{id},sd,asd},
$$

and they are idempotent and orthogonal, $\tilde\Pi_{\mathrm{id},sd}^{2}=\tilde\Pi_{\mathrm{id},sd}$, $\tilde\Pi_{\mathrm{id},asd}^{2}=\tilde\Pi_{\mathrm{id},asd}$, $\tilde\Pi_{\mathrm{id},sd}\tilde\Pi_{\mathrm{id},asd}=\tilde\Pi_{\mathrm{id},asd}\tilde\Pi_{\mathrm{id},sd}=0$, $\tilde\Pi_{\mathrm{id},sd}+\tilde\Pi_{\mathrm{id},asd}=1$, decomposing the complexified vector part into two three-dimensional complex spaces. The $\star=-i$ space is the self-dual half and the $\star=+i$ space the anti-self-dual half, each a copy of $(1,0)$ respectively $(0,1)$. For a general complexified two-form,

$$
\tilde F_{\mathbb{C}}=\tilde F_{+}+\tilde F_{-},\qquad \tilde F_{+}=\tfrac12\bigl(\tilde F_{\mathbb{C}}+i\star\tilde F_{\mathbb{C}}\bigr),\qquad \tilde F_{-}=\tfrac12\bigl(\tilde F_{\mathbb{C}}-i\star\tilde F_{\mathbb{C}}\bigr),
$$

the two pieces independent and transforming separately under the Lorentz group.

The subtlety: the real vector part is already complex, its complex structure supplied by the scalar imaginary, so on $\mathbb{B}_V$ itself the dual is the scalar $-i$, every element carries that one eigenvalue, and the split is invisible. The complexification the projectors require is a second, external one — coefficients in a new unit, the $i$ of the projectors, distinct from the algebra's $i$ in $\star\tilde F=-i\tilde F$ — making $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{B}_V$ of complex dimension six, on which the eigenvalues are $\pm i$ with three-dimensional eigenspaces. The real field strength is a real form of that space: with $\vec N=\vec E+i\vec B$ and $\vec N^{*}=\vec E-i\vec B$, the field strength and its coefficient conjugate are $\tilde F=i\vec N$, $\bar{\tilde F}=-i\vec N^{*}$, and the dual acts with opposite signs on the two coordinates, being $+i$ on $\vec N^{*}$ where it is $-i$ on $\vec N$ — $\vec N(\star F)=-i\vec N(F)$ and $\vec N^{*}(\star F)=+i\vec N^{*}(F)$ — these being statements about the two coordinates, since the dual commutes with coefficient conjugation; the pair $(\vec N,\vec N^{*})$ is a real form of the pair of halves, and for a real field the two are complex conjugates, so $\tilde F$ with its conjugate already carries all six real components.

The split is Lorentz covariant: the action on the field strength is complex-linear on the Riemann–Silberstein vector — a boost written as a complex $3\times3$ matrix $M$ acting on $\vec N$ acts on $i\vec N$ as $iM$ — so it commutes with multiplication by $i$ and consequently $\star$ commutes with the boost and maps each half to itself; the halves are invariant subspaces, which is what it means for them to be the two three-dimensional complex representations.

### 5. The spin-one triplet in the algebra's letters

The rotation algebra inside $\mathbb{B}$ is $\mathfrak{g}=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}$ with $[\vec e_{\imath},\vec e_{\jmath}]=2\epsilon_{\imath\jmath k}\vec e_{\imath}$ (in the article's indexing), and its Hermitian normalisation $\tilde S_{\imath}=\tfrac12i\vec e_{\imath}$ satisfies $[\tilde S_i,\tilde S_j]=i\epsilon_{\imath\jmath\ell}\tilde S_{\imath}$ with $\tilde S_{\imath}^{*}=\tilde S_{\imath}$ — the factor $i$ the only difference. The carrier is the vector part itself, of complex dimension three, under the adjoint action $\tilde Q\mapsto[\tilde S_{\imath},\tilde Q]$, with weight basis

$$
v_+=\vec u_{\mathrm r1}+i\vec u_{\mathrm r2},\qquad v_0=\vec u_{\mathrm r},\qquad v_-=\vec u_{\mathrm r1}-i\vec u_{\mathrm r2},
$$

the multiplet is quantised on the axis $\vec u_{\mathrm r}$ — the direction the state supplies and the algebra does not — with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$; the worked example $\vec u_{\mathrm r}=\vec e_z$, $\vec u_{\mathrm r1}=\vec e_x$, $\vec u_{\mathrm r2}=\vec e_y$ prints it $v_+=\vec e_x+i\vec e_y$, $v_0=\vec e_z$, $v_-=\vec e_x-i\vec e_y$.

weights $+1,0,-1$, one state each, maximal weight $1$, and Casimir $2$ on $\mathbb{B}_V$ against $0$ on the centre $\mathbb{B}_C=\{Q_te_t\}$ — that is $s(s+1)$ at $s=1$ and at $s=0$, the adjoint module being $\mathbb{B}\cong\mathcal V_0\oplus\mathcal V_2$ in the maths convention where $\mathcal V_n$ has dimension $n+1$. The highest-weight vector is nilpotent, and in that example $v_+^{2}=(-e_t+i\vec e_z)+(-i\vec e_z+e_t)=0$ — a statement about the product and not about a length, since $v_+$ has a positive trace-form norm. The generators act by the commutator and not by left multiplication, so the triplet is a carrier and not a module; and the weights are integers where the spinor's are half-integers, so a rotation by $2\pi$ returns the triplet to itself and the spinor to minus itself. The generator of a physical rotation is the real $D_{\imath}=\tfrac12\operatorname{ad}_{\vec e_k}$, not the Hermitian $\tilde S_{\imath}$; on $v_+$ it has eigenvalue $-i$, and multiplication by $i$ recovers the integer weight $+1$ — the same factor $i$ makes the generators self-adjoint for the trace form and turns their anti-Hermitian spectrum into integer weights. Each half of the two-form is a copy of this triplet, and with the axis along the propagation direction the three weights are the three helicity states.

The same halves as symmetric spinor products: $\operatorname{sym}^{2}(S)\cong(1,0)$ of complex dimension $3$, and the symmetric square of the conjugate module is $(0,1)$ — so the self-dual half is a symmetric two-spinor and the anti-self-dual half a symmetric two-spinor of the conjugate type, carriers that are representations of the group but not modules over $\mathbb{B}$.

### 6. Duality, helicity, and the reality obstruction

The duality rotation $\vec N\mapsto\exp(-i\theta_{\mathrm{dua}})\vec N$, at $\theta_{\mathrm{dua}}=\pi/2$ the classical electric–magnetic duality, is multiplication of the field strength by a central phase, and it acts on the two halves by opposite phases — $\exp(-i\theta_{\mathrm{dua}})$ and $\exp(+i\theta_{\mathrm{dua}})$ — so each half is carried into itself while the relative phase runs through the circle. The invariants $I_1=\vec E^{2}-\vec B^{2}$ and $I_2=\vec E\cdot\vec B$ are the real and imaginary parts of $\vec N\cdot\vec N=I_1+2iI_2$ and mix under the rotation, $I_1\mapsto I_1\cos2\theta_{\mathrm{dua}}+2I_2\sin2\theta_{\mathrm{dua}}$ and $2I_2\mapsto2I_2\cos2\theta_{\mathrm{dua}}-I_1\sin2\theta_{\mathrm{dua}}$, so the modulus $I_1^{2}+4I_2^{2}$ is invariant under duality while each of $I_1$ and $I_2$ separately is not.

For a plane wave of definite wavevector $\vec u_\Phi$, Faraday's law gives $\vec B=\vec u_\Phi\times\vec E$ and the transverse amplitude splits into circular components with $\vec u_\Phi\times\varepsilon_{\mathrm{fop},\pm}=\mp i\varepsilon_{\mathrm{fop},\pm}$; then

$$
\boxed{\ \vec E+i\vec B=2E_+\varepsilon_{\mathrm{fop},+},\qquad \vec E-i\vec B=2E_-\varepsilon_{\mathrm{fop},-}\ }
$$

so the self-dual combination contains only helicity $+1$ and the anti-self-dual only helicity $-1$, and no transverse amplitude gives both. The third eigenvalue, zero, belongs to the propagation direction and is not a transverse polarization: for the massless field the longitudinal mode is removed by the redundancy.

The reality obstruction: a real field strength is never an eigenform of the dual, and the reason is a count — with $\vec E,\vec B$ real the condition $\vec E\pm i\vec B=0$ separates into $\vec E=0$ and $\vec B=0$, six real equations on six real components whose only solution is the zero field. Nullness is a different condition and does not help: $\vec N\cdot\vec N=0$ is one complex equation, met by a real field when $\vec E\cdot\vec B=0$ and $\lvert\vec E\rvert=\lvert\vec B\rvert$, and it neither implies duality purity nor follows from it. Nothing is lost, because a real field is always the real part of a duality-pure complex field — $\vec N=\vec E+i\vec B$ is that field — and that is the step by which complex solutions return to real physics. The split is therefore a decomposition and never a condition a real field could satisfy; any scheme imposing self-duality as an equation must take its field outside $\mathbb{B}_\Phi$.

## What the Article Does Not Claim

- The split does not hold on the real vector part; it requires the second, external complexification, and a real field lies in neither half.
- Self-duality is not a condition on real fields: the projectors act on the complexified vector part, and the halves appear separately only as the circular polarizations.
- The triplet is not a module over the algebra: it is a carrier under the adjoint action, and no module over $M_2(\mathbb{C})$ has odd complex dimension.
- The two triplets preserved by the real rotations are not the chiral halves: rotations preserve the compact and hyperbolic triples separately, while the chiral halves mix them and need the external complexification.

## Five-Sentence Summary

1. A four-vector restricts to $1\oplus0$ and carries a scalar admixture, whereas the two-form $(1,0)\oplus(0,1)$ restricts to two pure spin-one multiplets of complex dimension three each.
2. The carrier is the algebra's vector part, complex dimension three and real dimension six, which is at once the bivector and field-strength space and the Lorentz Lie algebra.
3. On it the Hodge dual is minus left multiplication by the scalar imaginary, $\star\tilde F=-i\tilde F$, an identity linear in the field and verified to $10^{-16}$ on a superposition of two unrelated uniform fields.
4. The projectors $\tfrac12(1\pm i\star)$ split the complexified vector part into the self-dual $(1,0)$ and anti-self-dual $(0,1)$ halves, each restricting to the pure spin-one triplet with weights $+1,0,-1$ and Casimir $2$.
5. The halves are the two helicities of the radiation field, they mix under duality rotations while $I_1^{2}+4I_2^{2}$ does not, and no real field is an eigenform — the split is a decomposition, not a condition.

## One-Sentence Version

Spin one is not a module of the biquaternion algebra but a three-dimensional complex vector part on which the Hodge dual is minus the scalar imaginary, so that self-dual and anti-self-dual halves are the two pure spin-one multiplets and the two helicities.

## What This Simplification Omits

- The derivation of the covariant-transformation argument in full, the closing tour of where the split sits in the module category with its adjoint-action examples, the algebrodynamical programme's self-dual Maxwell field, and the Summary of Notation and Further Reading.

Kept: both Clebsch–Gordan restrictions with their dimensions and weights; the dimension count with the doubled complexification and the dual squaring to $-1$; the vector part with both bases and the Clifford and Lie-algebra identifications; the material sector and the antisymmetric-square reason; the field strength in both forms with the Riemann–Silberstein vector; the dual acting on $(\vec E,\vec B)$ with $\star^{2}=-1$; the identity with both sides computed; the $10^{-16}$ superposition check; the complex-structure reading with centrality of $i$; the projectors with all four algebraic relations and the assignment of signs to names; the general split formula; the invisibility on $\mathbb{B}_V$; the second complexification; both coordinates with their opposite-sign actions and the conjugation compatibility; the real-form statement; the covariance argument with the complex matrix $M$; the rotation algebra and its Hermitian normalisation; the weight basis and Casimir values with $s(s+1)$; the nilpotent highest weight; the carrier-not-module point; the $2\pi$ integer-versus-half-integer statement; the $D_{\imath}$ versus $\tilde S_{\imath}$ factor $i$; the helicity identification; the symmetric-square descriptions; the duality rotation with both phases and both invariant transformations plus the invariant modulus; the plane-wave circular components and the boxed combinations; the zero-helicity remark; the six-equation reality count; the nullness independence with both conditions; the real-part step; and the consequence for self-dual schemes.
