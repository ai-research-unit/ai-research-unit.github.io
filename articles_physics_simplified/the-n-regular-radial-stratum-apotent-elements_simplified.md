# __The N-Regular Radial Stratum: Apotent Elements (simplified)__

----> <a href="../articles_physics/the-n-regular-radial-stratum-apotent-elements.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The region $\Sigma_{11}=\{N\neq0,\ B^{2}\neq0\}$ — where $N=Q_t^{2}+B^{2}$ (the invariant magnitude) and $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$ (the vector square) — is the only stratum on which the phrase "two modes" is a statement about the element rather than about an approximation, and on the material sector its spectrum is the Doppler pair of one four-momentum: $N$ is read as the mass shell and $B^{2}$ as the magnitude of the momentum.

**The potency name.** The region is the **apotent** class: no non-zero multiple of an element of it is nilpotent, idempotent or unipotent.

## The Load-Bearing Ideas

### 1. The region, and why it is not a group

The region is the complement of the union of two cones, $\Sigma_{11}=\mathbb{B}\setminus(\mathcal N\cup\mathcal S)$ with $\mathcal N=\{N=0\}$ and $\mathcal S=\{B^{2}=0\}$; equivalently $\Sigma_{11}=\{\tilde Q:\langle\tilde Q\rangle_{\natural}B^{2}(\tilde Q)\neq0\}$, the product being a single polynomial of degree four in the four complex coordinates. It is open and dense in $\mathbb{B}$, of complex dimension four and real dimension eight, connected and not simply connected; its complement is a complex hypersurface of complex dimension three, real dimension six, real codimension two and Lebesgue measure zero. A hundred random draws with complex normal coefficients gave a hundred elements of the region: no draw landed on either cone, which is the numerical form of the measure-zero statement — a degenerate element has to be arranged. A stratum of codimension two does not separate: a path can pass from the region to the other side, but only at an isolated parameter value, and that value is where one of the two invariants vanishes.

The identity is not in the region — $e_t$ has $B^{2}=0$ and lies on the spectral wall — so the region contains no subgroup, because every subgroup contains the identity. It is a symmetric subset of the group of invertibles and not a subgroup; a region that excluded the identity is a region of *changes*. It is not simply connected, and the loop that shows it is the axis turning once: $\tilde Q(t)=e_t+\varepsilon e^{2\pi it}\vec e_x$ with $0\leq t\leq1$ and $\varepsilon\neq0$ has $N=1+\varepsilon^{2}e^{4\pi it}$ and $B^{2}=\varepsilon^{2}e^{4\pi it}$, neither vanishing, and its invariant image winds twice around $1$ and twice around $0$ — so it is not null-homotopic, and the whole obstruction is that the invariants are *squares* of the element, not that any group acts on it.

### 2. The spectrum, the two terms, and the fibre

On the region the characteristic polynomial is squarefree,

$$
p_{\tilde Q}(X)=X^{2}-2Q_tX+N(\tilde Q),\qquad \operatorname{disc}p_{\tilde Q}=-4B^{2}\neq0,\qquad \eta_{\pm}=Q_t\pm iB,\qquad \eta_{+}\eta_{-}=N\neq0,
$$

so the two eigenvalues are distinct and non-zero; the spectral idempotents are unique, $e_\pm=(\tilde Q-\eta_\mp e_t)/(\eta_\pm-\eta_\mp)$, and

$$
\tilde Q=\eta_{+}e_++\eta_{-}e_-,\qquad N=\eta_{+}\eta_{-},\qquad B^{2}=-\Bigl(\frac{\eta_{+}-\eta_{-}}{2}\Bigr)^{2},\qquad 2Q_t=\eta_{+}+\eta_{-},
$$

both coefficients non-zero and both terms null, since $N(e_\pm)=0$ and neither is zero. So the two invariants are the two elementary symmetric functions of the pair: the product, and minus a quarter of the squared difference.

Every element of the region carries an idempotent basis in which its own left multiplication is diagonal: with a fixed square root $B$ of $B^{2}$, the axis $\vec U=\vec Q/B$, the unit $\vec\varXi=-i\vec U$ with $\vec\varXi^{2}=e_t$, the idempotents $\tilde\Pi_{\mathrm{id},++}=(e_t+\vec\varXi)/2,\quad \tilde\Pi_{\mathrm{id},--}=(e_t-\vec\varXi)/2$ and a pair of nilpotents $\vec\Pi_{\mathrm{nil},+-},\quad \vec\Pi_{\mathrm{nil},-+}$ in the mixed corners satisfying $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ and $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$, the four elements $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--})$ are a basis of $\mathbb{B}$ with left multiplication $\operatorname{diag}(\eta_{+},\eta_{+},\eta_{-},\eta_{-})$ and right multiplication $\operatorname{diag}(\eta_{+},\eta_{-},\eta_{+},\eta_{-})$.

The basis depends on the element — its axis is built from $\vec Q$ — and the nilpotent pair is unique only up to the reciprocal rescaling $\mu,\mu^{-1}$, which a normalisation removes. This is why the region carries more than its spectrum: the spectrum fixes the trace and the norm and nothing else, the *direction* of the vector part being a second datum carried by the eigenprojections. An element of the region is a spectrum together with a frame, and the two are not interchangeable: the non-trivial idempotents $e_+=(e_t+\vec\varXi)/2$ with $\vec\varXi^{2}=e_t$ and $\vec\varXi\neq\pm e_t$ form a smooth connected complex surface with two points removed, which is why the region has four real dimensions more than its spectrum; and the eigenvalue map is surjective onto $\mathbb{C}^{\times}\times\mathbb{C}^{\times}$ minus the diagonal, not injective and not a homomorphism — the eigenvalues of a product are not determined by those of its factors, only the product of the two eigenvalues is, and it is the norm.

The two minimal left ideals are the two spinor spaces, $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},-+}$ and $S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}=\mathbb{C}\vec\Pi_{\mathrm{nil},+-}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}$, with $\mathbb{B}=S_+\oplus S_-$; on each, left multiplication by $\tilde Q$ is $\operatorname{diag}(\eta_{+},\eta_{-})$, so a spinor of either copy carries both modes, and the right eigenvalue — $\eta_{+}$ on $S_+$ and $\eta_{-}$ on $S_-$ — is the value index that distinguishes the two copies.

### 3. Products, squaring and inversion

The norm is multiplicative, so a product of two elements of the region is invertible and the region is inverse-closed; it is not product-closed, the product landing in the region or on the wall $B^{2}=0$, and squaring leaves the region exactly when $Q_t=0$. Both facts follow from the multiplicativity of the norm and from the eigenstructure of the product, and they are the reason the region is a *symmetric subset* of the group of invertibles rather than a subgroup.

### 4. The material face: the Doppler pair

The material case is *mass in motion*.

On the material sector, with $\tilde P_\Phi=iEe_t+\vec p$, the invariants are $N=-E^{2}+\lvert\vec p\rvert^{2}$ and $B^{2}=\lvert\vec p\rvert^{2}\geq0$, so the material part of the region is the stratum minus its two walls,

$$
\Sigma_{11}\cap\mathbb{B}_\Phi=\bigl\{\vec p\neq0,\ \lvert\vec p\rvert\neq\lvert E\rvert\bigr\},
$$

the rest point $\vec p=0$ and the light cone — checked on a hundred random real choices of $E$ and $\vec p$, the membership rule agreeing with the two predicates on all hundred, with the two walls the only failures. The region is not a causal class: it contains both the timelike momenta $\lvert\vec p\rvert<\lvert E\rvert$ and the spacelike ones $\lvert\vec p\rvert>\lvert E\rvert$, differing only in the sign of $N$.

| branch | condition | eigenvalues | mass $m=\sqrt{-N}$ | reading |
| --- | --- | --- | --- | --- |
| timelike | $\lvert\vec p\rvert<\lvert E\rvert$ | both on the same imaginary half | real $m>0$ | a massive particle in motion |
| light | $\lvert\vec p\rvert=\lvert E\rvert$ | one eigenvalue zero | $m=0$ | the wall, not the region |
| spacelike | $\lvert\vec p\rvert>\lvert E\rvert$ | on opposite imaginary halves | imaginary $m$ | a spacelike momentum |

The spectrum *is* the Doppler pair:

$$
\eta_{\pm}=i\Bigl(E\pm\lvert\vec p\rvert\Bigr)=i\,m\,e^{\pm\theta_{\mathrm{rap}}},\qquad \cosh\theta_{\mathrm{rap}}=\frac{E}{m},\quad \sinh\theta_{\mathrm{rap}}=\frac{\lvert\vec p\rvert}{m},
$$

and the four elementary readings of the pair are

$$
\eta_{+}+\eta_{-}=2iE,\qquad \eta_{+}-\eta_{-}=2i\lvert\vec p\rvert,\qquad \eta_{+}\eta_{-}=-m^{2},\qquad \frac{\eta_{+}}{\eta_{-}}=e^{2\theta_{\mathrm{rap}}}.
$$

The sum is twice the energy, the difference twice the momentum, the product minus the mass squared, and the ratio the square of the Doppler factor — which is why the pair is called the Doppler pair: the two eigenvalues are what one frequency becomes when read in the two null directions of the momentum. The fourth reading couples the other three: a boost preserves the product and shifts the logarithm of the ratio by twice the rapidity, which is rapidity addition, a statement about the spectral pair and not about a coordinate transformation. On the spacelike branch $\varrho=\lvert N\rvert^{1/2}$ is a proper length rather than a mass, and the mass column above is $m=\sqrt{-N}$, the reading the causal sign gives and not the modulus of the polar word.

A boost preserves $N$ and moves $B^{2}$: over nine rapidities from $-2$ to $2$ applied to $E=1.6$, $\lvert\vec p\rvert=1.249$ (in units of $m$ and $m$), the norm was preserved to $9\times10^{-16}$ and $B^{2}$ ran from $0.0022$ to $110.3$. At the single rapidity $\theta_{\mathrm{rap}}=\operatorname{artanh}(\lvert\vec p\rvert/E)$ the vector part vanishes and $B^{2}=0$; there the computed momentum was $0$ to machine precision, the energy $1.0000000000$, the norm unchanged — so the boost lands exactly on the wall, on its scalar part. That is the precise sense in which the wall is the rest frame, not an obstruction a motion cannot reach but the endpoint of the boost that removes the motion: a particle in motion is in the region, its rest frame is on the wall, and the passage is a limit, not a jump, since for every other rapidity the element is still in the region. So the mass shell survives every boost, and the two-mode splitting survives every boost except the one that reaches the wall.

Mass is not additive: for two null momenta $\tilde P_1=iE_1+E_1\vec n_1$ and $\tilde P_2=iE_2+E_2\vec n_2$ with unit $\vec n$,

$$
N(\tilde P_1+\tilde P_2)=-\bigl(E_1+E_2\bigr)^{2}+\lvert E_1\vec n_1+E_2\vec n_2\rvert^{2}=-2E_1E_2(1-\cos\theta),
$$

with $\theta$ the angle between the directions, reproduced on a hundred random pairs to $1.4\times10^{-14}$. The sum of two null momenta is null when the two are parallel (the null wall) and lies in the region otherwise; a system of two massless parts can carry a mass, and the mass belongs to the sum and to neither part.

### 5. The polar word, and the flow

The region is the domain of the polar word: $\varrho e^{i\theta_{\mathrm{pha}}}=\sqrt N\neq0$ and every element has a unique writing

$$
\tilde Q=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r},\qquad \varrho=\lvert N\rvert^{1/2},
$$

a modulus, a central phase, a Hermitian boost and a real rotor — the check $N(\tilde Q/(\varrho e^{i\theta_{\mathrm{pha}}}))=1$ closing to $1\times10^{-15}$ over a hundred elements. The region is the only stratum on which both decompositions exist: on the scaled idempotent stratum $\Sigma_{01}$ the modulus vanishes and the polar word fails while the spectral decomposition survives, and on the scaled unipotent stratum $\Sigma_{10}$ the modulus survives while the spectral decomposition fails.

The flow $\tilde X\mapsto e^{\theta\tilde Q}$ is unitary exactly on the material sector: for a material element $\tilde Q^{*}=-\tilde Q$, so the flow is $*$-unitary and the Hermitian norm constant — measured over $0\leq\theta\leq3$, the norm of $i.3e_t+0.2\vec e_x+0.6\vec e_y-0.4\vec e_z$ had spread $7\times10^{-16}$, while for a complex element the norm grew by a factor $302$ — the general growth being

$$
\langle e^{\theta\tilde Q}\rangle_{*}=\lvert e^{\theta Q_t}\rvert^{2}\bigl(\lvert\cos B\theta\rvert^{2}+\lvert\sin B\theta\rvert^{2}\lVert\vec U\rVert^{2}\bigr),\qquad \lVert\vec U\rVert^{2}\geq1,
$$

with equality exactly when $\vec U$ is real, i.e. when the element is normal, $\tilde Q\tilde Q^{*}=\tilde Q^{*}\tilde Q$; the computed $\lVert\vec U\rVert^{2}$ was $1.000000$ for a real axis and $1.305085$ for a complex one. So the region contains both a conservative flow and a growing one, and the cut is not between timelike and spacelike nor between small and large: it is between the elements in the material sector and those outside it.

### 6. Only one carrier reaches the region

The centre $\mathbb{C}e_t$ has real dimension $2$ and $B^{2}=0$ at every point, so its intersection with the region is empty; the ideals $S_\pm$ have real dimension $4$ and $N=0$ at every point, so theirs is empty too; only the material sector reaches the region. The exclusions are structural, not accidental. And the names need the material chart: on the full complex algebra the region is a spectral type, and *mass in motion*, *energy*, *momentum* are readings of $N$ and $B^{2}$. The two eigenvalues are not two energies — their sum is twice the energy and their product minus the mass squared, and each separately is a frame-dependent null frequency with no independent meaning.

## The Two Halves of the Stratum

**Hermitian ($\mathbb{B}_{\Psi}$).** $\tilde Q=q_t e_t+i q\vec u$ with $q>0$, $|\vec u|=1$ and $q_t\neq\pm q$. Then $N=q_t^2-q^2\neq0$ and $B^2=-q^2\neq0$, the spectrum is the real pair $q_t\pm q$, and the element is normal. Informational reading: a pure state with a real spectrum and both populations non-zero.

**Anti-Hermitian ($\mathbb{B}_{\Phi}$).** $\tilde Q=i q'_t e_t+\vec q$ with $|\vec q|^2\neq0$ and $q'_t{}^2\neq|\vec q|^2$. Together the two halves exhaust the stratum, and multiplication by $i$ swaps them while preserving the stratum, since $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$.

**The two slices.** The material slice is the anti-Hermitian half read as four-momentum; the informational slice is the Hermitian half read as a state.

## What the Article Does Not Claim

- The region is not a causal class: it contains the spacelike branch, whose mass $m=\sqrt{-N}$ is imaginary.
- The two eigenvalues are not two energies, and the two minimal ideals are not the two values.
- No dynamics is supplied: no evolution equation, no mass spectrum, no particle count.
- The region is not a subgroup and does not contain the identity; rest is a limit, not an interior point.
- The numerical checks are checks of identities, not of the reading.

## Five-Sentence Summary

1. The region is the complement of the two cones $N=0$ and $B^{2}=0$: open, dense, connected but not simply connected, of real dimension eight, containing no group because it excludes the identity.
2. On it the spectrum is a distinct non-zero pair $\eta_\pm=Q_t\pm iB$, the two-term writing is unique with both terms null, and the invariants are the product and minus a quarter of the squared difference.
3. The spectrum fixes the invariants only; the direction is a second datum carried by the eigenprojections, so an element is a spectrum plus a frame.
4. On the material sector the pair is the Doppler pair $i\,m\,e^{\pm\theta_{\mathrm{rap}}}$, whose sum, difference, product and ratio are energy, momentum, mass and rapidity.
5. A boost preserves the norm and moves the vector square, reaching the wall at exactly one rapidity — the rest frame — while the sum of two null momenta carries a mass that belongs to neither.

## One-Sentence Version

The region where both invariants are non-zero is the only place where an element has both a spectrum and a frame, and on the material sector that pair of structures is a four-momentum whose spectrum is a Doppler pair and whose frame is its direction.

## What This Simplification Omits

- The source table of mathematical articles, most of the twelve interpretation labels I.10.m–I.10.x, the explicit Peirce-corner and nilpotent constructions, and the Summary of Notation and Further Reading.

Kept: the region as complement of two cones with the degree-four product; both dimension counts for the region and its complement with codimension two and measure zero; the hundred-draw check; the non-separation argument; the identity exclusion and the no-subgroup consequence; the winding loop with both invariant values and the squares explanation; the characteristic polynomial, discriminant $-4B^{2}$, both eigenvalues and the two-term writing with the null terms and the symmetric-function reading; the Peirce basis with the axis, the unit $\vec\varXi$, both idempotents, both nilpotents with their products and nilpotency, and the left and right diagonal forms; the element-dependence, the rescaling freedom and the four-extra-dimensions fibre; the eigenvalue map's surjectivity and non-homomorphism; the two ideals with both eigenvalues and the Peirce index; inverse-closure versus product-closure with the $Q_t=0$ squaring condition; the material invariants and the material region with its two walls and the hundred-pair check; the timelike/spacelike inclusion; the three-row branch table with $m=\sqrt{-N}$; the Doppler pair with both hyperbolic relations and all four readings; the rapidity-addition reading; the proper-length remark on the spacelike branch; the boost's preservation of $N$ with $9\times10^{-16}$, the $B^{2}$ range $0.0022$ to $110.3$ and the rest rapidity with $1.0000000000$; the limit-not-jump reading; the two-null-momentum formula with $1.4\times10^{-14}$ and the non-additivity; the polar word with $1\times10^{-15}$; the one-stratum argument with both failures; the flow with $7\times10^{-16}$, the factor $302$ and the growth law with both $\lVert\vec U\rVert^{2}$ values; the emptiness of the centre and ideal intersections; and all five disclaimers.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the direction of the motion, and the projection read is the component of the mass.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian subspace; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},-+},\vec\Pi_{\mathrm{nil},+-}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
