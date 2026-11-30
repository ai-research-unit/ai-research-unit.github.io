# __The Group of Unit-Norm Biquaternions (simplified)__

----> <a href="../articles_physics/the-group-of-unit-norm-biquaternions.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The set of biquaternions of unit norm, $G=\{\tilde U\in\mathbb{B}:\tilde U\tilde U^{\natural}=e_t\}$, is a group — the spinor group of the restricted Lorentz group, isomorphic to $SL(2,\mathbb{C})$ — of real dimension six, simply connected, non-compact, retracting onto $SU(2)$, and covered by an exponential chart that is not onto and not injective.

## The Load-Bearing Ideas

### 1. The defining condition is complex, and that matters

With $\tilde U^{\natural}=U_t-U_x\vec e_x-U_y\vec e_y-U_z\vec e_z$ and $\langle\tilde U\rangle_{\natural}=U_t^{2}+U_x^{2}+U_y^{2}+U_z^{2}$, the group is $\{\tilde U:\langle\tilde U\rangle_{\natural}=e_t\}$. The condition is complex — one equation over $\mathbb{C}$, that is two real equations, on eight real coordinates — and it is not the condition $\lvert\langle\tilde U\rangle_{\natural}\rvert=1$, which would define a larger set that is not the Lorentz group. Under the isomorphism the condition reads $\det\mathsf M_2(\tilde U)=1$, so $G\cong SL(2,\mathbb{C})$.

Closure is multiplicativity: $\langle\tilde U\tilde V\rangle_{\natural}=\langle\tilde U\rangle_{\natural}\langle\tilde V\rangle_{\natural}=e_t$, and this is the multiplicativity of the determinant, the single algebraic fact on which the group structure rests. The inverse is the quaternion conjugate, $\tilde U^{-1}=\tilde U^{\natural}$, two-sided because the norm is central; on a boost it reverses the rapidity, on a rotation the angle. The centre is $Z(G)=\{\pm e_t\}\cong\mathbb{Z}/2\mathbb{Z}$ — the kernel of the double cover, and the reason every conjugation is blind to the sign of the rotor. The unit-norm set is neither compact nor the group of invertibles: that group is $\mathbb{B}^{\times}=\{\tilde Q:\langle\tilde Q\rangle_{\natural}\neq0\}\cong GL_2(\mathbb{C})$ of real dimension eight, and $G$ is the kernel of the norm inside it.

### 2. One element, three descriptions

| description | the data | what it shows |
|---|---|---|
| unit norm | one complex equation on eight real coordinates | the set, with no frame |
| Hermitian pair of factors | a positive Hermitian factor and a unitary factor | the boost and the rotation, and the Cartan word |
| Hermitian pair of spinors | two columns with pairing one | the module and its two chiral halves |

By factors: every $\tilde U=\tilde H\tilde\Upsilon$ with $\tilde H=\tilde H^{*}$, $\operatorname{Tr}\mathsf M_2(\tilde H)>0$, $\det\mathsf M_2(\tilde H)=1$, and $\tilde\Upsilon^{*}\tilde\Upsilon=e_t$, the pair unique. The Hermitian factor is a pure boost $\exp(i\tfrac{\theta_{\mathrm{rpd}}}{2}\vec u_{\mathrm b})$; the unitary factor is a pure rotation $\exp(\tfrac{\theta_{\mathrm{axr}}}{2}\vec u_{\mathrm r})$; positivity is what makes the pair unique, and it is an open condition, so the pair varies smoothly. The group is thus the product of the two sets — not a direct product of groups: $P$ is a submanifold and not a subgroup, and the sets meet in $e_t$ alone, which is why one writes $P\cdot K$ and not $P\times K$. By spinors: $\mathsf M_2(\tilde U)=(\xi\ \ \upsilon_{\mathrm{spr}})$, two columns, with $\det(\xi\ \ \upsilon_{\mathrm{spr}})=1$ — the two spinors are paired to one by the antisymmetric Hermitian form of the module, and this is what makes the one-sided action on spinors and the two-sided action on four-vectors differ.

### 3. The dimension is counted twice and both give six

From the defining condition: eight real coordinates minus two real equations, so $8-2=6$. From the isomorphism: four complex entries, one complex equation, so complex dimension three and real dimension six. From the factors: three parameters from the boosts (the rapidity vector) and three from the rotations (the axis-angle vector, a genuine sum and not a product of independent sets, because the pair is unique once positivity is imposed).

"The group is six-dimensional while the algebra is eight" is true of the associative algebra and false of the Lie algebra, and a sentence that does not say which is meant cannot be checked. The associative algebra $\mathbb{B}$ has real dimension eight and the group is cut out of it by one complex equation; the two directions lost are the scale $r$ and the central phase $\theta_{\mathrm{pha}}$, since a unit-norm element has neither and every invertible is a positive scale times a central phase times an element of $G$. The Lie algebra has real dimension six and is the traceless part — traceless in the $2\times2$ image, which means vanishing scalar part, $\operatorname{Tr}\mathsf M_2(\tilde Q)=2Q_t$ — and it is not the associative algebra under the commutator, whose two extra directions are the centre, exponentiating to the scale and the phase, neither of which lies in $G$.

### 4. The shape: compact part, non-compact direction, one end

The $*$-unitary elements $K=\{\tilde\Upsilon:\tilde\Upsilon^{*}\tilde\Upsilon=e_t\}\cong SU(2)$, of real dimension three, are the maximal compact subgroup; because they have real quaternion coefficients, $K=SL(2,\mathbb{C})\cap\mathbb{B}_H$ — the unit real quaternions, the rotation group's double cover — and on $K$ the norm condition and $*$-unitarity coincide, which is why rotations are both unit-norm and unitary. The complement holds the boosts: $P=\{\tilde H\in G:\tilde H^{*}=\tilde H,\ \operatorname{Tr}\mathsf M_2(\tilde H)>0\}$, a closed submanifold of dimension three, diffeomorphic to $\mathbb{R}^{3}$ through the rapidity vector, and not a subgroup — it is the symmetric space $G/K$, and the identification is the polar decomposition.

Three consequences: the group retracts onto $SU(2)\cong S^{3}$, being homeomorphic to $\mathbb{R}^{3}\times SU(2)$, hence is connected and simply connected with trivial fundamental group — which is what makes the double cover of the Lorentz group a cover of a simply connected group; it is not compact, since the rapidity is unbounded and the measure on the boosts grows like $\sinh^{2}\theta_{\mathrm{rpd}}$; and it has one end, as does the Lorentz group obtained by quotienting by $\{\pm e_t\}$ — the topological reason a boost cannot be continuously undone by rotations alone.

### 5. The exponential chart, where it stops and why

$\exp:\mathfrak{sl}(2,\mathbb{C})\to G$, the scalar-free part of real dimension six, with the series closing on a pure generator because every scalar-free element satisfies a quadratic:

$$
\exp(a\vec u)=\cos a+\sin a\,\vec u,\qquad \exp(ia\vec u)=\cosh a+i\sinh a\,\vec u\qquad(\vec u^{2}=-e_t),
$$

these two lines being the rotation and the boost in exponential form (rotation $\exp(\tfrac{\theta_{\mathrm{axr}}}{2}\vec u_{\mathrm r})$, boost $\exp(i\tfrac{\theta_{\mathrm{rpd}}}{2}\vec u_{\mathrm b})$). The chart is not onto the group: it misses one conjugacy class, that of $-e_t+\tilde N$ with $\tilde N$ a nonzero nilpotent. It is not injective either, and the failure is entirely the compact direction's: $\theta_{\mathrm{axr}}$ and $\theta_{\mathrm{axr}}+4\pi$ give the same element while $\theta_{\mathrm{axr}}+2\pi$ gives its negative; at $\theta_{\mathrm{axr}}=2\pi$ every axis gives $-e_t$, so the sphere of radius $\pi$ collapses to a point and the chart is not injective on any neighbourhood of it; and $\exp(2\pi k\vec u)=e_t$, $\exp((2k+1)\pi\vec u)=-e_t$ for every integer $k$, so the fibre over each central element contains a whole family of spheres. Along a fixed boost axis the rapidity map is injective on $\mathbb{R}$.

The fibre is what a laboratory would meet: an exponential coordinate is six numbers — three rapidities, three rotation angles — that do not determine the element uniquely, the same statement as the two-to-one cover at the level of coordinates, since a rotation by $2\pi$ returns $-e_t$ and by $4\pi$ returns $e_t$. The practical rule: an exponential coordinate is used where a path is meant — a continuous motion of a frame — and never where an element alone is meant. Verified: on four elements (a rotation by $0.7$, a boost of rapidity $0.9$, their product, a random unit-norm element) a traceless logarithm followed by exponentiation returns the element to $2\times10^{-16}$, while $\pm e_t$ lie on the cut locus and need the analytic values $\exp(0)=e_t$ and $\exp(\operatorname{diag}(i\pi,-i\pi))=-e_t$ — a naive numerical logarithm fails there, and that failure is the visible face of the excluded conjugacy class.

## What the Article Does Not Claim

- It does not replace the norm condition by a modulus condition, and it states that doing so gives a set that is not the Lorentz group.
- It does not claim the factorisation is a direct product of groups, nor that $P$ is a subgroup.
- It does not claim the exponential chart is onto or injective, and it does not prove the exclusion of the class of $-e_t+\tilde N$ here — that belongs to the exponential-map article.
- The parametrisations of boost and rotation are taken from the companion and not re-derived.

## Five-Sentence Summary

1. The unit-norm set is defined by one complex equation on eight real coordinates, is closed under multiplication by multiplicativity of the norm, has the quaternion conjugate as its inverse and $\{\pm e_t\}$ as its centre, and is isomorphic to $SL(2,\mathbb{C})$.
2. The same element reads three ways — a norm condition, a unique positive Hermitian factor times a unitary one, and a pair of spinor columns paired to one — and the second description is a product of sets, not of groups.
3. The dimension is six whether counted from the equations, from the isomorphism, or as three boost parameters plus three rotation parameters, while the associative algebra has eight and the Lie algebra six, the extra pair being the scale and the phase.
4. The group retracts onto $SU(2)$, is simply connected and non-compact with one end, and its exponential chart misses the class of $-e_t$ plus a nilpotent and is non-injective only along the compact direction, where $2\pi$ gives $-e_t$ and $4\pi$ the identity.
5. Round trips through the chart return elements to $2\times10^{-16}$ away from the cut, and the cut itself is where a naive logarithm fails.

## One-Sentence Version

The unit-norm biquaternions form $SL(2,\mathbb{C})$: six-dimensional, simply connected, non-compact, retracting onto $SU(2)$, described equally by a complex norm equation, by a unique boost-times-rotation factorisation, or by a pair of spinor columns, and charted by an exponential that misses one conjugacy class and identifies rotation angles modulo $4\pi$.

## What This Simplification Omits

- The proofs of closure, inverse and centre in full, the derivation of the Cartan word, the topology article's treatment of the cover, the proofs of the shape statements, and the Summary of Notation and Further Reading.

Kept: the defining condition, its complex nature and the warning about the modulus; closure by multiplicativity; the inverse and its effect on boosts and rotations; the centre; the invertibles and their dimension; the three descriptions with the table; the factor conditions, the boost and rotation identifications, the positivity argument and the $P\cdot K$ caveat; the spinor-column description with the pairing; all three dimension counts; the scale-and-phase and tracelessness discussion with $\operatorname{Tr}\mathsf M_2(\tilde Q)=2Q_t$; $K$, its identification with $SL(2,\mathbb{C})\cap\mathbb{B}_H$ and the coincidence of conditions; $P$, its dimension, diffeomorphism and failure to be a subgroup; the retraction, simple connectivity, non-compactness with the $\sinh^{2}\theta_{\mathrm{rpd}}$ growth, and the one-end statement; the exponential chart with both closed forms, the excluded class, the $4\pi$ and $2\pi$ statements, the collapsed sphere, the fibre over the central elements, the injectivity of the rapidity; the numerical round trip at $2\times10^{-16}$ with both analytic values.
