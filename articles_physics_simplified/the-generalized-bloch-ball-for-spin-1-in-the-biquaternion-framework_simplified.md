# __The Generalized Bloch Ball for Spin 1 in the Biquaternion Framework (simplified)__

----> <a href="../articles_physics/the-generalized-bloch-ball-for-spin-1-in-the-biquaternion-framework.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For spin $1$ the biquaternion framework contains the operators but no Bloch ball that is the state space: the states are the Hermitian unit-trace $3\times3$ matrices with $\lvert\vec b\rvert\le1$ and $\det\rho\ge0$ in an eight-dimensional Bloch space, the largest ball inside them is the inscribed ball of radius $\frac12$, the pure states form $\mathbb{CP}^{2}$ of real dimension four, and the spin-polarization three-ball is a set of expectation values rather than of states.

**Symbols:** $\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_k$ the spin elements; $\mathrm{ad}_{\tilde S_{\Psi,k}}$ the adjoint action; $F_1,F_2,F_3$ the spin-$1$ matrices in units of $\frac{1}{2\pi}$, with eigenvalues $+1,0,-1$; $\digamma_{\mathrm{gmn},a}$, $a=1,\dots,8$, the Gell-Mann basis with $\operatorname{tr}(\digamma_a\digamma_b)=2\delta_{ab}$; $\vec b=(b_1,\dots,b_8)$ the generalized Bloch vector; $\mathrm{tr}$ the normalized trace with $\mathrm{tr}(I_3)=1$; $\eta$ an eigenvalue of $\rho$; $\tilde\Pi_{\mathrm{id,sym}}=\frac14(3e_t\otimes e_t-\sum_{\imath}\vec e_{\imath}\otimes\vec e_{\imath})$ the symmetric idempotent and $\tilde\Pi_{\mathrm{id,singlet}}$ the singlet; $\vec s=\langle\vec F\rangle$ the spin vector; $M=\vec u\cdot\vec F$; $P_0$ the highest-weight projector.

## The Load-Bearing Ideas

### 1. The operators exist: adjoint action and two fundamental factors

On the scalar-free part $W=\operatorname{span}_\mathbb C\{i\vec e_x,i\vec e_y,i\vec e_z\}$, $\mathrm{ad}_{\tilde S_{\Psi,k}}(ie_l)=[\tilde S_{\Psi,k},ie_l]=i\frac{1}{2\pi}\epsilon_{kln}ie_m$, so $\tilde S_{\Psi,\mathrm{adj},k}$ is an angular momentum in the three-dimensional representation; in the matrix realisation with $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$ this is a triple of $3\times3$ matrices with $[F_i,F_j]=i\frac{1}{2\pi}\epsilon_{ij\ell}F_\ell$ and $F_1^{2}+F_2^{2}+F_3^{2}=2\frac{1}{4\pi^{2}}I_3$, each with eigenvalues $\frac{1}{2\pi}\times\{+1,0,-1\}$. Equivalently $\tilde F_{\imath}=\frac{1}{4\pi}(i\vec e_{\imath}\otimes e_t+e_t\otimes i\vec e_{\imath})$ is the total spin of the two-spin problem, acting irreducibly on the three-dimensional symmetric subspace — the range of $\tilde\Pi_{\mathrm{id,sym}}$ — and trivially on the singlet. A state of spin $1$ is a positive unit-trace element of that symmetric sector: $\tilde\varpi_\Psi\ge0$, $\operatorname{tr}_{2Q}\tilde\varpi_\Psi=1$, $\tilde\Pi_{\mathrm{id,singlet}}\tilde\varpi_\Psi\tilde\Pi_{\mathrm{id,singlet}}=0$.

### 2. Coordinates and the two invariants

A Hermitian unit-trace $3\times3$ matrix is $\rho=\frac13I_3+\frac{1}{\sqrt3}b_a\digamma_{\mathrm{gmn},a}$ with $b_a=\frac{3\sqrt3}{2}\mathrm{tr}(\rho\digamma_{\mathrm{gmn},a})$, normalized so pure states sit at $\lvert\vec b\rvert=1$ as in the qubit convention. Its spectrum is fixed by two invariants, $\operatorname{tr}(\rho^{2})=\frac13(1+2\lvert\vec b\rvert^{2})$ and $\det\rho$, through the characteristic equation $\eta^{3}-\eta^{2}+\frac12(1-\operatorname{tr}\rho^{2})\eta-\det\rho=0$: the trace fixes the eccentricity about the maximally mixed $\frac13$, and $\det\rho$ vanishes on the positivity boundary.

### 3. The state space: quadratic necessary, cubic exact

$\operatorname{tr}(\rho^{2})\le1$ holds for every state with equality exactly for pure states, because $\rho^{2}\le\rho$ and the trace is one; hence $\lvert\vec b\rvert^{2}\le1$ is necessary — the unit-ball condition — but not sufficient, since the determinant can be negative inside the ball. A Hermitian unit-trace $\rho$ is a state if and only if $\lvert\vec b\rvert\le1$ and $\det\rho\ge0$: with $\lvert\vec b\rvert\le1$ one has $\operatorname{tr}(\rho^{2})\le1$, and if an eigenvalue $\eta_1<0$ then $\det\rho\ge0$ forces $\eta_2\eta_3\le0$, whence $\eta_2\le0$ and $\eta_3=1-\eta_1-\eta_2>1$, contradicting $\operatorname{tr}(\rho^{2})\le1$. The state space is therefore the intersection of the eight-dimensional unit ball with the cubic hypersurface region $\det\rho\ge0$; along the $\digamma_{\mathrm{gmn},8}$ axis the boundary is at $\lvert\vec b\rvert=\frac12$ exactly. The cubic is not cosmetic: for the qubit the invariant was the quadratic form $\langle\tilde\varpi_\Psi\rangle_\natural=\eta_+\eta_-$ and positivity was a single Lorentzian inequality, whereas here positivity is the conjunction of a quadratic and a cubic. The eight Bloch directions are not the spin directions: $F_1=\frac{1}{\sqrt2}(\digamma_1+\digamma_6)$, $F_2=\frac{1}{\sqrt2}(\digamma_2+\digamma_7)$, $F_3=\frac12\digamma_3+\frac{\sqrt3}{2}\digamma_8$, so $s_1=\sqrt{\frac23}(b_1+b_6)$, $s_2=\sqrt{\frac23}(b_2+b_7)$, $s_3=\frac{1}{\sqrt3}b_3+b_8$, and the remaining combinations describe quadrupole alignment with no qubit counterpart — two states can share a spin vector and differ in quadrupole.

### 4. The inscribed ball, of radius $\frac12$ and no larger

Every Hermitian unit-trace $\rho$ with $\lvert\vec b\rvert\le\frac12$ is a state, and the radius is sharp: writing $\rho=\frac13I+T$ with $T$ traceless Hermitian, $\operatorname{tr}(T^{2})=\frac23\lvert\vec b\rvert^{2}$, and the largest eigenvalue obeys $\mu_{\max}\le\sqrt{\frac23\operatorname{tr}(T^{2})}=\frac23\lvert\vec b\rvert$, so $\langle v\rvert\rho\lvert v\rangle\ge\frac13-\frac23\lvert\vec b\rvert\ge0$ whenever $\lvert\vec b\rvert\le\frac12$. Sharpness: along $\digamma_{\mathrm{gmn},8}$ the traceless part has spectrum $\frac{t}{3}(1,1,-2)$, so $\rho=\frac13I+\frac{t}{\sqrt3}\digamma_8$ has spectrum $\{\frac13+\frac{t}{3},\frac13+\frac{t}{3},\frac13-\frac{2t}{3}\}$, whose least eigenvalue vanishes at $t=\frac12$ and is negative beyond. So the generalized Bloch ball of the spin-$1$ state space is the inscribed ball of radius $\frac12$, centred on $\frac13I_3$: every state in it is a state, it is the largest such ball, and the ratio $\frac12$ to the pure-state sphere is the quantitative statement that the qutrit state space is far from a ball.

### 5. Pure and coherent states, and the two three-balls

Pure states are rank one; since $\operatorname{tr}(\rho^{2})=\frac13(1+2\lvert\vec b\rvert^{2})$, $\lvert\vec b\rvert=1$ is equivalent to $\operatorname{tr}(\rho^{2})=1$ and hence to rank one, so $\rho^{2}=\rho\iff\lvert\vec b\rvert=1\iff\det\rho=0$ with $\lvert\vec b\rvert=1$. The pure states are the intersection of $S^{7}$ with the cubic, a four-real-dimensional manifold $\mathbb{CP}^{2}$, and the strata are: pure (dimension $4$), rank-two boundary ($\det\rho=0$, $\lvert\vec b\rvert<1$, dimension $7$), and interior ($\det\rho>0$, invertible) — for the qubit only the first stratum survives, the sphere $S^{2}$. Coherent states are the pure states of maximal polarization, $\langle\vec F\rangle=\vec u$ with $\lvert\vec u\rvert=1$; with $M=\vec u\cdot\vec F$ and $P_0=\lvert1,1\rangle\langle1,1\rvert$, $\rho_{\mathrm{coh}}(\vec u)=\frac12(M^{2}+M)$, whose eigenvalues $\frac12(m^{2}+m)$ are $1,0,0$ for $M$'s eigenvalues $+1,0,-1$. They have three equivalent descriptions: the orbit of the highest-weight idempotent under $\tilde Q_{\mathrm{id}}\mapsto\tilde u\tilde Q_{\mathrm{id}}\tilde u^{*}$; the symmetrised product $\rho_{\mathrm{coh}}(\vec u)=\tilde\Pi_{\mathrm{id,sym}}(\tilde Q_{\mathrm{id}}(\vec u)\otimes\tilde Q_{\mathrm{id}}(\vec u))\tilde\Pi_{\mathrm{id,sym}}$; and the image of the degree-two Veronese embedding of the Bloch sphere in $\mathbb{CP}^{2}$, so they form an $S^{2}$ inside the four-dimensional pure manifold. The spin vector obeys $\lvert\vec s\rvert\le1$, since $\vec s\cdot\vec u=\operatorname{tr}(\rho\,\vec u\cdot\vec F)\le\operatorname{tr}\rho=1$ with equality exactly for $\rho_{\mathrm{coh}}(\vec u)$; the image is a convex three-ball, but it is a shadow, not the state space:

| Ball | Definition | What it is |
| --- | --- | --- |
| Generalized Bloch ball | inscribed ball $\lvert\vec b\rvert\le\frac12$ in the $8$-dimensional Bloch space | a genuine set of states, the largest ball of states |
| Polarization ball | image of the state space under $\rho\mapsto\langle\vec F\rangle$ | a three-ball of expectation values, not a set of states |

For the qubit the two coincide, because the Bloch ball is at once the state space, the inscribed ball and the image of the spin directions; for spin $1$ they separate, and that separation is the clearest single statement of what changes between spin $\frac12$ and spin $1$. Not claimed: the algebra supplies no cone whose unit-weight slice is the state space — the qubit's was the slice of the future cone of the biquaternion norm on $\mathbb B_\Psi$ by the hyperplane $\operatorname{Sc}=\frac12$, while the spin-$1$ space is eight-dimensional and is not such a slice — and this is a consequence of the module structure, since a three-level system is not a module of $\mathbb B$.

## Five-Sentence Summary

1. The framework contains spin-$1$ operators, by adjoint action on the vector part and as the symmetric part of two fundamental factors.
2. A state is an eight-dimensional Bloch vector with $\lvert\vec b\rvert\le1$ and $\det\rho\ge0$, the second a cubic condition not present for the qubit.
3. The largest ball of states is the inscribed ball of radius $\frac12$, sharp along the $\digamma_8$ direction.
4. Pure states sit at $\lvert\vec b\rvert=1$ and form $\mathbb{CP}^{2}$ of real dimension four, with a rank-two boundary of dimension seven below them.
5. The polarization three-ball is an image of expectation values, not the state space, and the two balls coincide only for the qubit.

## One-Sentence Version

Spin $1$ in the biquaternion framework is an eight-dimensional convex state space cut by a quadratic and a cubic, whose largest inscribed ball has radius $\frac12$ and whose spin-polarization ball is only a shadow of it.

## What This Simplification Omits

- The qubit reference section's details; the proof that the state space is a face of the two-qubit state space; the discussion of what the algebra supplies and does not beyond the cone statement; the notation table and further reading.

Kept: the claim; the symbol list; the operators; the coordinates and invariants; the exact positivity conditions with the cubic; the inscribed-ball proof and sharpness; the pure, rank-two and coherent strata; and the two-ball comparison table.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the spin-one measurement, and the projection read is the magnetic weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
