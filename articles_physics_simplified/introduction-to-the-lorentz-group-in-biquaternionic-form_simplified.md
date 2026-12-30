# __Introduction to the Lorentz Group in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/introduction-to-the-lorentz-group-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The restricted Lorentz group $\mathrm{SO}_{+}(1,3)$ — the linear maps of flat spacetime that keep the interval and preserve spatial orientation and the direction of time — sits inside the biquaternion algebra as the unit elements acting by the two-sided product $\tilde X\mapsto\tilde U\tilde X\tilde U^{*}$, and the operators so obtained are *exactly* its transformations. The unit-norm condition is imposed on the full algebra and the congruence acts on both sectors; the material four-vector action is the reading used here, and the same group acts on $\mathbb{B}_{\Psi}$ as frame change.

## The Load-Bearing Ideas

### 1. The group is fixed by one quadratic form

With $\delta=\operatorname{diag}(1,-1,-1,-1)$ and $s^{2}(x)=x^{\mathsf T}\delta x=(x_0)^{2}-\lvert\mathbf{x}\rvert^{2}$, the maps preserving the form are those with $\Lambda^{\mathsf T}\delta\Lambda=\delta$; this one indefinite form, whose zero set is the light cone, carries the causal structure of flat spacetime. The condition leaves $\det\Lambda=\pm1$ and forces $(\Lambda_{00})^{2}=1+\sum_{\imath}(\Lambda_{\imath 0})^{2}\ge1$, so $\Lambda_{00}$ never vanishes and cannot change sign continuously: two discrete signs are available, and the restricted group is the part with $\det\Lambda=+1$ and $\Lambda_{00}\ge1$ — connected, containing the identity, and left by no continuous motion of an observer. Counting gives $16-10=6$ parameters, matching the antisymmetric infinitesimal array with $\binom{4}{2}=6$ entries: three planes containing the time axis and one space direction (boosts), three containing two space directions (rotations).

### 2. Every element is a boost times a rotation, and the product is not a product of groups

$$
\Lambda=\Lambda_{\mathrm b}(\vec\theta_{\mathrm{rap}})\,\Lambda_{\mathrm{rot}}(\vec u_{\mathrm r},\theta_{\mathrm{rot}}),\qquad v=\tanh\theta_{\mathrm{rap}},\quad\gamma=\cosh\theta_{\mathrm{rap}},
$$

and the parameters are unique: the first column is $(\gamma,-\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}})$, so $\vec v$ is read off, and what remains after the boost is removed fixes the time axis and is a rotation — a frame is fixed by the velocity of the observer and the orientation of the observer's axes, and by nothing else. The parameter of a rotation is periodic and bounded, the parameter of a boost is not, so two collinear boosts of rapidities $\theta_{\mathrm{rap},1}$ and $\theta_{\mathrm{rap},2}$ compose to rapidity $\theta_{\mathrm{rap},1}+\theta_{\mathrm{rap},2}$ (the addition theorem of the hyperbolic tangent), and the rotations form a compact set while the boosts do not. This is not $\mathrm{Boost}\times\mathrm{SU}(2)$: two boosts about different axes compose to a boost *and* a rotation, so the boosts are not closed and only the set of elements is a product. The half-angle enters every boost, with $\cosh\tfrac{\theta_{\mathrm{rap}}}{2}=\sqrt{(\gamma+1)/2}$ and $\sinh\tfrac{\theta_{\mathrm{rap}}}{2}=\sqrt{(\gamma-1)/2}$; at $v=0.6$, $\gamma=1.25$, $\theta_{\mathrm{rap}}=0.693147$ and $\cosh\tfrac{\theta_{\mathrm{rap}}}{2}=1.060660$.

### 3. In the algebra the interval is preserved by multiplicativity, not by imposition

With $N(\tilde Q)=\tilde Q\tilde Q^{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$, multiplicative in the sense $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$, the unit elements

$$
G=\{\tilde U\in\mathbb{B}:N(\tilde U)=1\}\cong\mathrm{SL}(2,\mathbb{C})
$$

form a group — one complex equation on four complex coordinates, hence complex dimension $3$, real dimension $6$ — with inverse $\tilde U^{\natural}$. Four-vectors are the anti-Hermitian elements, with imaginary scalar and real vector, and a unit element acts by

$$
\tilde X\longmapsto\tilde U\tilde X\tilde U^{*},
$$

whose image is again anti-Hermitian, since $(\tilde U\tilde X\tilde U^{*})^{*}=\tilde U\tilde X^{*}\tilde U^{*}=-\tilde U\tilde X\tilde U^{*}$. On such an element $N(\tilde X)=-(x_0)^{2}+\lvert\mathbf{x}\rvert^{2}=-s^{2}(x)$, so the interval is the norm up to a sign, and

$$
N(\tilde U\tilde X\tilde U^{*})=N(\tilde U)N(\tilde X)N(\tilde U^{*})=N(\tilde X),
$$

because $N(\tilde U^{*})=\overline{N(\tilde U)}=1$. The invariance of the interval is not imposed; it is the multiplicativity of the norm.

### 4. The operator group is the restricted Lorentz group

Writing $\Theta_{\tilde U}$ for that map, it is a homomorphism, $\Theta_{\tilde U}\Theta_{\tilde V}=\Theta_{\tilde U\tilde V}$, and every $\Theta_{\tilde U}$ lies in $\mathrm{SO}_{+}(1,3)$. The kernel is $\{\pm e_t\}$: an operator that is the identity fixes every anti-Hermitian element, and those span the algebra over $\mathbb{C}$, so $\tilde U$ is central, hence a complex scalar, and $N(\tilde U)=1$ leaves $\pm e_t$. That kernel is discrete, so the image has dimension six, and a six-dimensional subgroup of a connected six-dimensional group is open, hence all of $\mathrm{SO}_{+}(1,3)$:

$$
G/\{\pm e_t\}\cong\mathrm{SO}_{+}(1,3).
$$

The correspondence is one-to-one on operators: $\tilde U$ and $-\tilde U$ are different elements giving the same operator, and nothing else is lost.

| the standard object | the algebra's object |
|---|---|
| the interval $s^{2}$ | the norm $N$ |
| $\det\Lambda=1$ and $\Lambda_{00}\ge1$ | $N=1$ |
| the two-to-one cover | the sign $\pm e_t$ |
| the four-vector | an anti-Hermitian element |
| the Lorentz transformation | the two-sided pair $\tilde U\tilde X\tilde U^{*}$ |
| the invariance of the interval | the multiplicativity of $N$ |

### 5. The word: boost times rotation, with the angle halved in the element

$$
\tilde U=\tilde U_{\mathrm b}\tilde u_{\mathrm r},\qquad \tilde U_{\mathrm b}=\exp\Bigl(i\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}\Bigr),\qquad \tilde u_{\mathrm r}=\exp\Bigl(\tfrac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}\Bigr),
$$

with $\vec u_{\mathrm b},\vec u_{\mathrm r}\in S^{2}$, $\theta_{\mathrm{rap}}\ge0$ and $\theta_{\mathrm{rot}}\in[0,2\pi]$: the boost factor $\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ is Hermitian, the rotation factor $\cos\tfrac{\theta_{\mathrm{rot}}}{2}e_t+\sin\tfrac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ is real, both have norm one, and conversely every unit element is such a product.

The endpoint $2\pi$ belongs to the range: at $\theta_{\mathrm{rot}}=2\pi$ the rotor is $-e_t$ whatever the axis, and no angle below $2\pi$ produces it — a half-open interval would leave $-e_t$, and every element whose rotation factor is $-e_t$, outside the image of the word. Verified: on one hundred random unit elements the word reproduces the element to $7.6\times10^{-15}$ with $\theta_{\mathrm{rot}}<2\pi$, and one hundred elements built with rotation factor $-e_t$ all require $\theta_{\mathrm{rot}}=2\pi$. The product is unique, by the left polar decomposition $\tilde H=(\tilde U\tilde U^{*})^{1/2}$, $\tilde\Upsilon=\tilde H^{-1}\tilde U$ a real quaternion fixing the time axis, so $\tilde U=\tilde H\tilde\Upsilon$ with three parameters in each factor — the $3+3=6$.

Acting, each factor gives back its own transformation, and the rotation may be taken first: $\tilde X\mapsto\tilde U_{\mathrm b}(\tilde u_{\mathrm r}\tilde X\tilde u_{\mathrm r}^{*})\tilde U_{\mathrm b}^{*}$, whose congruences are the boost matrix and $R(\vec u_{\mathrm r},\theta_{\mathrm{rot}})$. The angle is halved in the element and whole in its action, because the congruence squares it — the parameters acting on a four-vector are $\theta_{\mathrm{rap}}$ and $\theta_{\mathrm{rot}}$, not half of them. The half-angle is not a convenience: the eigenvalues of $\tilde U_{\mathrm b}$ are $e^{\pm\theta_{\mathrm{rap}}/2}$, and $\tilde u_{\mathrm r}$ is minus the identity at $\theta_{\mathrm{rot}}=2\pi$ while its congruence is the identity — the half is what the algebra needs so that its own elements square to the transformation, and the sign it produces is the two-to-one cover.

## What the Article Does Not Claim

- It does not derive the dynamics of any field, and it does not state that the biquaternion formulation predicts anything beyond the group; the identification made is of groups and of operators.
- It does not claim the boosts form a subgroup, and it does not claim the decomposition is a direct product of groups.
- The sign in $N(\tilde X)=-s^{2}(x)$ is a convention: only the invariance is used, and it is the same for both signs.

## Five-Sentence Summary

1. One indefinite quadratic form defines the group, its two discrete signs select the restricted component, and ten independent conditions on sixteen entries leave six parameters, three boosts and three rotations.
2. Every element is a boost times a rotation with parameters unique from the first column, but the boosts are not closed, so this is a product of sets and not of groups.
3. The unit biquaternions form a group isomorphic to $SL(2,\mathbb{C})$ of real dimension six and act on anti-Hermitian elements by $\tilde U\tilde X\tilde U^{*}$, preserving the interval because the norm is multiplicative.
4. That action is a homomorphism with kernel $\{\pm e_t\}$, and dimension counting makes the image open in the connected six-dimensional group, hence the whole of $\mathrm{SO}_{+}(1,3)$.
5. Each unit element is uniquely a Hermitian boost factor times a real rotation factor, with the half-angle in the element and the full angle in its action, and the endpoint $2\pi$ is required because $-e_t$ must be reachable.

## One-Sentence Version

The restricted Lorentz group is exactly the group of unit biquaternions modulo $\pm e_t$ acting by two-sided conjugation, and the interval's invariance there is nothing but the multiplicativity of the norm.

## What This Simplification Omits

- The explicit boost matrix display, the derivation of the six parameters in full, the worked numerical example beyond its values, the verification details, the discussion of the alternative right polar word, and the Further Reading.

Kept: the interval, the defining equation, both discrete signs and the connectedness argument; the parameter count in both forms; the boost–rotation decomposition with uniqueness and the Thomas–Wigner obstruction; the rapidity addition and the compactness contrast; the half-angle identities with all values at $\beta=0.6$; the norm and its multiplicativity; the group $G$ with its dimensions and inverse; the action, its anti-Hermitian image and the multiplicativity proof of interval invariance; the kernel argument and the openness argument with the isomorphism; the mapping table; the word with both factors and their ranges; the $2\pi$ endpoint with both verifications; the uniqueness by polar decomposition and the $3+3=6$; the action order, the half-angle/whole-angle statement and the two-to-one cover.
