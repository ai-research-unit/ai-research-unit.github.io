# __The $2\times2$ Matrix Model: Determinant and Trace, Two-to-One on the Group (simplified)__

----> <a href="../articles_physics/the-2x2-matrix-model.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Through $\mathsf M_2$, the determinant is the algebra's complex form $N$ and the trace is twice the time — while the Hermitian-slice interval is a different function, which the determinant equals only on the Hermitian slice — and the trace and the determinant, being two scalars of eight real data, cannot show the interior of either wall or separate the scale from the phase.

## The Load-Bearing Ideas

### 1. The convention box: two facts, and the confusion they invite

$$
\mathsf M_2(\tilde Q)=\begin{pmatrix}Q_t-iQ_z & -iQ_x-Q_y\\ -iQ_x+Q_y & Q_t+iQ_z\end{pmatrix},
$$

and the two facts that are the whole box:

$$
\det\mathsf M_2(\tilde Q)=N(\tilde Q)\ \text{for every }\tilde Q,\qquad \det\mathsf M_2(\tilde Q)=q_t^{2}-\lvert\vec q\rvert^{2}\ \text{on the Hermitian slice},
$$

with $N(\tilde Q)=Q_t^{2}+B^{2}$, $B^{2}:=Q_x^{2}+Q_y^{2}+Q_z^{2}$. The entries of the array are complex numbers and the element is a biquaternion; the map relates them, and no statement about one is a statement about the other until it is translated. $N$ is the algebra's quadratic form, multiplicative, $N(\tilde Q\tilde P)=N(\tilde Q)N(\tilde P)$, vanishing exactly on the zero divisors. The Hermitian-slice interval is not $N$: it is what $N$ becomes on the Hermitian slice, whose elements are $\tilde Q=q_t e_t+\sum_{\imath}i q_{\imath}\vec e_{\imath}$ with $q_t,q_{\imath}$ real and coordinate list $(q_t,\vec q)$, where the image $q_tI_2+q_x\sigma_x+q_y\sigma_y+q_z\sigma_z$ is Hermitian and $B^{2}=-\lvert\vec q\rvert^{2}$.

The disagreement is not pedantic, and the cases are explicit: for $\tilde Q=e_t+\vec e_x$, $N=1+1=2$, while the element has no interval at all — it is not a displacement; for $\tilde Q=e_t+i\vec e_x$, which lies on the Hermitian slice with coordinate list $(1,1,0,0)$, $N=1-1=0$ and the determinant is $0$, the interval null, so both stories agree — the case where a reader who confuses the two forms gets the right answer for the wrong reason; for $\tilde Q=2e_t+i\vec e_x$, $N=4-1=3$ and the interval is $3$, agreement again; and the disagreement appears the moment a coefficient breaks the pattern: $\tilde Q=2e_t+\vec e_x$ has $N=5$ and no interval at all. The rule: every sentence that says "the determinant is the interval" means the determinant on the Hermitian slice; every sentence that says "$N$" means the complex form — a computation that mixes them produces a positive-definite metric where the physics has a Lorentzian one. Verified on a hundred random real coordinate lists of the Hermitian slice: the image is Hermitian to $10^{-15}$, the determinant equals $N$, and the determinant equals $q_t^{2}-\lvert\vec q\rvert^{2}$; off the slice, on a hundred random complex elements, the determinant equals $N$ and neither of the other two in general.

### 2. What the matrix computes

The trace is twice the time: $\operatorname{tr}\mathsf M_2(\tilde Q)=2Q_t$, the one linear datum of the model, its factor of two coming with $\mathsf M_2(e_t)=I_2$ and not dividable out without changing the map. It carries the time and nothing else — blind to the vector part, hence to the direction of motion, the axis of rotation and the modulus.

The determinant is the modulus squared: with modulus $\varrho e^{i\theta_{\mathrm{pha}}}$ a chosen square root of $N$, $\det\mathsf M_2(\tilde Q)=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ — which is why the model computes every norm in the series, since the determinant is multiplicative and the modulus of a product is the product of the moduli.

The singular values are the two scales: on the invertibles, with $\tilde U=\tilde U_{\mathrm b}\tilde u_{\mathrm r}$ a boost of rapidity $\theta_{\mathrm{rap}}$ times a rotation, $s_{\pm}=e^{\pm\theta_{\mathrm{rap}}/2}$, and in general $s_{\pm}=\varrho e^{i\theta_{\mathrm{pha}}}e^{\pm\theta_{\mathrm{rap}}/2}$. Check: for $\theta_{\mathrm{rap}}=1.7$ and $\theta_{\mathrm{rot}}=0.9$ the two singular values are $2.33964685$ and $0.42741493$, against $e^{0.85}=2.33964685$ and $e^{-0.85}=0.42741493$, their product $1$. Their product is the modulus and the rotation contributes nothing: singular values are invariant under the unitary factor, so they see the boost and only the boost — a rotation changes the matrix and leaves the two singular values alone.

The spectrum is the eigenstructure: $\eta_{\pm}=Q_t\pm iB$; and the model displays not only the eigenvalues but the eigenlines, because an eigenvector of $\mathsf M_2(\tilde Q)$ is a spinor and the eigenline is a point of the projective line — the one place where the matrix model shows more than the four scalar data of trace and determinant.

### 3. Each wall has exactly one image

| wall | algebraic condition | condition on the image |
|---|---|---|
| N-null cone | $N=0$ | $\det M=0$ |
| spectral wall | $B^{2}=0$, $N\neq0$ | $(\operatorname{tr}M)^{2}=4\det M$, $\det M\neq0$ |

The N-null cone's image is the singular matrices, one complex hypersurface of the four-dimensional space of matrices — the algebra and the matrix agree exactly here, and no information is lost in the condition itself. The spectral wall's image comes from the discriminant of the characteristic polynomial, $(\operatorname{tr}M)^{2}-4\det M=4Q_t^{2}-4N=-4B^{2}$, so it is the set of matrices with a repeated eigenvalue; on the invertibles the repeated eigenvalue is $\pm1$, so the wall elements are the unipotent ones, shown as matrices similar to a Jordan block with eigenvalue $1$ or $-1$. Two numbers decide which wall an element is on, and they are $\operatorname{tr}M$ and $\det M$ — that is the whole of what the model shows about the walls.

### 4. What the matrix cannot show

The interior of each wall. The condition says *that* an element is on the wall, not *where*: the N-null cone is a three-dimensional cone and its image a three-dimensional hypersurface, the map injective, so no element is lost — but no scalar reading of the image distinguishes two points of the wall. A reader who wants the null direction must look at the matrix's null space, and one who wants the phase along the wall must look at the entries. The practical warning: a computation that classifies a frame transformation by trace and determinant alone classifies it only up to the two walls, and two different frames with the same trace and determinant are indistinguishable to it.

Scale and phase are both a modulus. The central factor $re^{i\theta_{\mathrm{pha}}}$ enters only through $\det\mathsf M_2(\tilde Q)=r^{2}e^{2i\theta_{\mathrm{pha}}}$, so the model sees one complex number where the algebra has two real data and cannot separate them. Two consequences: the four-factor word $(r,\theta_{\mathrm{pha}},\tilde U_{\mathrm b},\tilde u_{\mathrm r})$ has seven named data, of which the determinant sees two as one complex number and therefore neither separately; and two elements differing by $r\to-r$, $\theta_{\mathrm{pha}}\to\theta_{\mathrm{pha}}+\pi$ have the same matrix, since $(-r)e^{i(\theta_{\mathrm{pha}}+\pi)}=re^{i\theta_{\mathrm{pha}}}$ — the coordinate description of the group is two-to-one even where the group map is one-to-one, the redundancy proved from $\mathbb{C}^{\times}\cap SL(2,\mathbb{C})=\{\pm I\}$.

What it does show completely: being an isomorphism of associative algebras, it shows the multiplication, the inverses, the group, the group of invertibles, the spectrum, the eigenlines and the involutions once translated — nothing about the algebra is lost. What is lost is what a *scalar* reading of the image can recover: the trace and the determinant see two numbers out of the eight real data of an element, the singular values and the spectrum see four more, and the remaining two are the relative angle of the two axes, which no scalar of the matrix can carry.

## What the Article Does Not Claim

- The determinant is not the interval: it equals $N$ for every element and equals the interval only on the Hermitian slice, and the article's rule forbids mixing the two.
- The factor of two in the trace is not a normalisation and cannot be divided out; on the four-component carrier representation the corresponding trace is twice the trace here, and a reader comparing the two must keep the factor.
- The model is not lossy about the algebra; it is lossy about what scalar readings recover.
- It does not claim the trace and determinant classify a frame, and it does not settle how much two eigenvalues leave undetermined.

## Five-Sentence Summary

1. The determinant equals the complex form $N$ for every biquaternion, and equals the Hermitian-slice interval $q_t^{2}-\lvert\vec q\rvert^{2}$ only on the Hermitian slice, the two agreeing on $e_t+i\vec e_x$ and $2e_t+i\vec e_x$ and diverging the moment a coefficient breaks the pattern.
2. The trace is twice the time and is blind to everything else, while the determinant is the modulus squared and is multiplicative, which is what makes the whole polar machinery run on one determinant.
3. The singular values are $e^{\pm\theta_{\mathrm{rap}}/2}$ times the modulus, verified as $2.33964685$ and $0.42741493$ at rapidity $1.7$, and they see the boost and only the boost.
4. Each of the two walls has one image — the singular matrices for the N-null cone, and the repeated-eigenvalue condition $(\operatorname{tr}M)^{2}=4\det M$ with $\det M\neq0$ for the spectral wall — and trace and determinant decide only which wall is meant.
5. The matrix cannot show where on a wall an element lies, nor separate the scale from the phase, since both appear as one modulus and $r\to-r$ with $\theta_{\mathrm{pha}}\to\theta_{\mathrm{pha}}+\pi$ is invisible.

## One-Sentence Version

The $2\times2$ image is exact — the determinant carries the complex norm, the trace twice the time — but its scalar readings see two numbers of eight, so the walls' interiors, and the distinction between scale and phase, remain outside it.

## What This Simplification Omits

- The derivation of the singular values, the treatment of the eigenlines and the projective line, the forward references to the spectrum, Cartan-word and exceptional-point articles, and the Summary of Notation and Further Reading.

Kept: the map with both facts displayed; the multiplicativity and zero-divisor statement; the Hermitian slice with its matrix and $B^{2}=-\lvert\vec q\rvert^{2}$; all four numerical examples with both values each; the rule and the positive-definite warning; both verifications with $10^{-15}$ and both on- and off-slice statements; the trace with its factor-of-two caveat and its blindness; the determinant as $\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ and the multiplicativity consequence; the singular values with the general form, the check with all four numbers, and the rotation-invariance reading; the spectrum with the eigenline remark; the walls table; the null-cone image; the discriminant and the unipotent/Jordan-block statement; the interior-of-the-wall loss with both remedies and the classification warning; the scale/phase loss with both consequences and $\mathbb{C}^{\times}\cap SL(2,\mathbb{C})=\{\pm I\}$; the complete-showing statement with the two-of-eight and four-more count and the relative angle of axes.
