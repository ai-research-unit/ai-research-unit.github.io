# __$P$, $T$ and the Representation Labels (simplified)__

----> <a href="../articles_physics/p-t-and-the-representation-labels.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Poincaré algebra has two Casimirs $C_1=\tilde P^{2}$ (the momentum squared) and $C_2=-\tilde W^{2}$ (the Pauli–Lubanski scalar), their eigenvalues label a one-particle module by the pair $(m,j)$ — or $(0,h)$ on the null cone — and $PT$, which preserves the momentum and reverses the spin, fixes $(m,j)$ and flips $h$, because the Casimir labels are untouchable and the helicity is not a Casimir label.

## The Load-Bearing Ideas

### 1. Two Casimirs, because the algebra is not simple

The Poincaré algebra is the Lorentz algebra together with four translation generators $\tilde P_{\imath}$, with $[\tilde M_{\imath\jmath},\tilde P_\rho]$ the Lorentz action on a vector and $[\tilde P_{\imath},\tilde P_{\jmath}]=0$. The translations commute, so the algebra is not simple and its Casimirs are not those of the Lorentz part alone — that is the whole structural difference, and it is what makes the labels physical: a Lorentz Casimir alone labels a representation of the homogeneous group, and a particle needs a momentum. Two independent Casimir operators exist, $C_1=\tilde P^{2}=\sum_{\imath}\varepsilon_{\imath}\tilde P_{\imath}\tilde P_{\imath}$ and $C_2=\tilde W^{2}=-\sum_{\imath}\varepsilon_{\imath}\tilde W_{\imath}\tilde W_{\imath}$, "Casimir" meaning commuting with all ten generators, so that the eigenvalues are constant on an irreducible module. The algebra has rank two after the translations are included: the momentum's length and one further invariant built from the Lorentz generators.

### 2. The first Casimir is the mass, and its sign picks the orbit

$C_1=N$ on the Hermitian slice and $C_1=-N$ on the material one: the invariant length of the four-momentum is the norm, read with the sign of the slice it is written on. On the Hermitian slice, where the article works, the sign separates three orbits: $N>0$ the hyperboloid, massive; $N=0$ the cone minus the vertex, massless; $N<0$ the other hyperboloid, tachyonic — the third being the same algebra with the sign flipped, and not a physical orbit of a stable particle.

The two sign conventions: on the Hermitian slice, where the norm is the interval $q_t^{2}-\lvert\vec q\rvert^{2}$, a timelike momentum has norm $+m^{2}c^{2}$, and the rest momentum is $\tilde P_{\mathrm{rest}}=mc\,e_t$ with $N=+m^{2}c^{2}$; on the material slice $\langle\tilde P\rangle_{\natural}=-m^{2}c^{2}$, the two readings differing by the sign of the norm. Both are statements about $N$; a formula transplanted from one slice to the other needs a sign, and nothing in the labelling depends on which is used, because the labels are the eigenvalues of Casimirs and not the norms themselves. $C_1=m^{2}c^{2}$ defines the mass shell: a three-dimensional hyperboloid in momentum space for $m\neq0$, the cone for $m=0$ — the shell is the orbit, and $m$ is the orbit's name.

### 3. The Pauli–Lubanski vector

$$
\tilde W_{\imath}=\tfrac12\sum_{\jmath,\rho,\sigma}\varepsilon_{\jmath}\varepsilon_\rho\varepsilon_\sigma\,\epsilon_{\imath\jmath\rho\sigma}\tilde M_{\jmath\rho}\tilde P_\sigma,
$$

the contraction of the Lorentz generators with the momentum, weighted by the alternating symbol — equivalently the spin part of the angular momentum projected onto the momentum. Three properties: it is orthogonal to the momentum identically, $\sum_{\imath}\varepsilon_{\imath}\tilde W_{\imath}\tilde P_{\imath}=0$, because the alternating symbol is antisymmetric in a pair and $P_\sigma P_{\imath}$ is symmetric; it is translation invariant, $[\tilde W_{\imath},\tilde P_{\jmath}]=0$; and the $\tilde W$'s close among themselves only on a fixed momentum shell. The second property is what makes $C_2$ a Casimir: a quantity built from $P$ and $M$ that commutes with $P$ and whose square commutes with $M$ is central.

In the rest frame of a massive particle $W_0=0$ and $\vec W=\pm mc\vec S$, the sign fixed by the orientation convention of $\epsilon$; the spin operator $\vec S$ is dimensionless, being the generators of the rest-frame rotation group, so its square is $s(s+1)$ on the spin-$s$ module and carries no unit:

$$
C_2=m^{2}c^{2}\lvert\vec S\rvert^{2}=m^{2}c^{2}s(s+1).
$$

The computation is verified in the spin-$\tfrac12$ representation: with $\tilde P=(mc,0,0,0)$ the four Pauli–Lubanski generators come out as $W_0=0$ and $\vec W=mc\vec S$, with $\vec S^{2}=+s(s+1)$, so $C_2=\tfrac34m^{2}c^{2}$, which is $s(s+1)$ at $s=\tfrac12$. Since $\vec W/(mc)$ is the spin vector in the rest frame, $C_2/(m^{2}c^{2})$ is the Casimir of the rest-frame rotation group — the spin label is not an independent input, it is what $C_2$ measures.

### 4. The two labels

An irreducible unitary module of positive mass is labelled by $(m,j)$ with $m>0$ and $j\in\{0,\tfrac12,1,\tfrac32,\dots\}$, of dimension $2j+1$ times the dimension of the momentum orbit measure, the two numbers being the eigenvalues $C_1=m^{2}c^{2}$ and $C_2=m^{2}c^{2}j(j+1)$. In the rest frame the momentum is $(mc,\vec 0)$ and the little group is the rotation group, so the module restricts to the spin-$j$ representation of $SU(2)$ of dimension $2j+1$: the label $j$ is the spin of the rest-frame state and the momentum label is the orbit. The counting is $2=1+1$ — one continuous label for the mass, one for the spin — and the spin's one parameter is discrete; the rest of the representation is the orbit: three momentum parameters, of which the mass fixes one combination and the little group acts on the rest.

### 5. The massless case folds the labelling

On the cone, $\sum_{\imath}\varepsilon_{\imath}\tilde W_{\imath}\tilde P_{\imath}=0$ and $\tilde W$ is orthogonal to a null vector, so $\tilde W$ is either proportional to $\tilde P$ or spacelike; the physical (finite-dimensional) case is the proportional one, $\tilde W_{\imath}=h\tilde P_{\imath}$ with $h$ a constant on the module. Then $C_2=-\sum\varepsilon_{\imath}\tilde W_{\imath}\tilde W_{\imath}=h^{2}\cdot0=0$: the second Casimir *vanishes* on the massless orbit, and $h$ is not read from it. $h$ is the helicity, the component of the spin along the momentum, dimensionless like the spin operator, invariant under the compact part of $E(2)$ and fixed by the requirement that the two null rotations act trivially; the massless labels are $(0,h)$ with $h\in\{0,\pm\tfrac12,\pm1,\dots\}$, and parity, if it is a symmetry, requires both $h$ and $-h$ in the spectrum.

The label space folds along the cone: for $m>0$ the two Casimirs are independent, and for $m=0$ one is identically zero and the other carries a label with no massive analogue — so the massless labelling is not the $m\to0$ limit of the massive one, and a reader who takes the limit term by term will find the multiplicities diverge, because the little group has grown from $SU(2)$ to $E(2)$. The second possibility, $\tilde W$ spacelike, gives the "continuous spin" representations — infinitely many states per momentum, labelled by a continuous parameter, unitary and not realised in nature.

### 6. What $PT$ does to the labels

Parity reverses the spatial momentum and leaves the energy; time reversal reverses both the momentum and the spin. Neither is in the connected Lorentz group, so both are discrete operations acting on the label set. $PT$ leaves the momentum invariant, so it preserves $C_1$; it reverses the spin vector, so it preserves $C_2$ as well, since a Casimir is quadratic in the spin:

$$
PT:(m,j)\longmapsto(m,j),\qquad (0,h)\longmapsto(0,-h).
$$

The second entry is the interesting one: on the massless orbit the second Casimir is zero and $h$ is a *linear* function of the spin, so the operation that reverses the spin reverses the helicity, while on the massive orbit the label is quadratic and survives. That is the precise sense in which $PT$ does nothing to the labels and the precise sense in which it does something: the Casimir labels are untouchable, and the helicity is not a Casimir label. $PT$ does not identify two inequivalent representations and does not make the labelling ambiguous: it maps a representation to another one, the map being the identity on the massive labels and the flip on the massless ones — a statement that $PT$ "doubles the spectrum" is about which representations are realised in a $PT$-symmetric theory, not about the labelling.

### 7. The little-group reading

The little group of a momentum is $G_{\tilde P}=\{\tilde U\in G:\mathrm{Cg}_{\tilde U}(\tilde P)=\tilde P\}$, the stabiliser under the congruence action — $SU(2)$ for timelike momentum, the double cover of $E(2)$ for null momentum. A representation of the Poincaré group is a representation of the little group induced to the whole group, so the labels are little-group labels:

| orbit | little group | label | what it names |
|---|---|---|---|
| timelike | $SU(2)$ | $j$ | the spin, dimension $2j+1$ |
| null | $E(2)$ | $h$ | the helicity, one state per sign |
| spacelike | $SU(1,1)$ | continuous | not physical |

The two readings agree because a Casimir restricted to the stabiliser is a Casimir of the stabiliser: $C_2$ becomes $m^{2}c^{2}\vec S^{2}$ on the rest frame, the $SU(2)$ Casimir, and on the cone it collapses to zero while the helicity becomes the label of $E(2)$'s compact part. The Casimir reading gives the value, the little-group reading gives the count of states; neither is more fundamental, and "the two labels" always means $(m,j)$ or its massless substitute.

## What the Article Does Not Claim

- The tachyonic orbit is not a physical orbit of a stable particle; it is the same algebra with the sign of the invariant flipped.
- The massless labelling is not the $m\to0$ limit of the massive one, and the multiplicities diverge in that limit.
- $PT$ does not identify inequivalent representations and does not make the labelling ambiguous, nor is "doubling the spectrum" a statement about labelling.
- The continuous-spin representations are named and not used, being unrealised in nature.

## Five-Sentence Summary

1. The Poincaré algebra's translations commute, so it is not simple and has two Casimirs, the momentum squared and the Pauli–Lubanski scalar, of which the first is the mass and its sign picks the massive, massless or tachyonic orbit.
2. The Pauli–Lubanski vector is orthogonal to the momentum, translation invariant, and closes on a shell, and on the rest frame $\vec W=\pm mc\vec S$, so $C_2=m^{2}c^{2}j(j+1)$.
3. The pair $(m,j)$ labels a massive module of dimension $2j+1$ times the orbit measure, with $j$ the rest-frame spin and the momentum label the orbit.
4. On the cone $\tilde W=h\tilde P$, $C_2$ vanishes, the labels become $(0,h)$, and the little group has grown from $SU(2)$ to $E(2)$, so the massless labelling is not a limit of the massive one.
5. $PT$ preserves the momentum and reverses the spin, hence fixes $(m,j)$ and flips $h$ — the Casimir labels survive and the linear helicity label does not.

## One-Sentence Version

Two Casimirs label a particle by mass and spin, or by mass and helicity on the null cone, and $PT$ — which preserves the momentum and reverses the spin — leaves the first pair alone and flips the second's helicity.

## What This Simplification Omits

- The rank-two argument in detail, the orbit picture and stabiliser proofs, and the Summary of Notation and Further Reading.

Kept: the algebra with its bracket structure and commuting translations; the non-simplicity and its consequence for the labels; both Casimirs with their signs; the rank-two statement; the three-orbit sign table; both slice conventions with $+m^{2}c^{2}$ and $-m^{2}c^{2}$ and the rest momentum $mc\,e_t$; the transplant warning; the shell description; the Pauli–Lubanski definition and all three properties with their reasons; the centrality argument; the rest-frame values with $\pm mc\vec S$ and the dimensionless spin; the $s(s+1)$ formula; the spin-$\tfrac12$ verification with $\tfrac34m^{2}c^{2}$; the $C_2/(m^{2}c^{2})$ reading; the $(m,j)$ labelling with both eigenvalue formulas; the $2j+1$ restriction; the $2=1+1$ counting; the cone proportionality with $\tilde W=h\tilde P$; the vanishing $C_2$; the helicity's definition, invariance and allowed values; the parity requirement; the fold with the diverging multiplicities; the continuous-spin alternative; the $PT$ actions, both map entries and the linear-versus-quadratic reason; the untouchable-Casimir statement; the no-identification and no-doubling cautions; the little-group definition; the three-row table; the induced-representation statement; the agreement of readings with both restrictions; and the value-versus-count division of labour.
