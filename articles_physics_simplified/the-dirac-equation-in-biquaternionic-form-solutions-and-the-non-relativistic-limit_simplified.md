# __The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit (simplified)__

----> <a href="../articles_physics/the-dirac-equation-in-biquaternionic-form-solutions-and-the-non-relativistic-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** On one element $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$ of $\mathbb{B}$, the equation $\mathcal{D}(\tilde{\mathcal P})\tilde\Xi=m\tilde\Xi$ — with $\mathcal{D}$ an action of two right multiplications and three left ones — has explicit plane-wave solutions in two branches, a twisted Dirac pairing that normalizes them to $\pm2m$, bilinears whose vector part is the conserved current, and a non-relativistic limit that eliminates the small part and yields the Pauli equation with $g=2$.

**Symbols:** $\mathcal{D}(\tilde{\mathcal P})\tilde Q=iE\tilde Q\vec e_x-\sum_{\imath} ip_{\imath}\vec e_{\imath}\tilde Q\vec e_y$ for the wave element $\tilde{\mathcal P}=iEe_t+p_1\vec e_x+p_2\vec e_y+p_3\vec e_z$; $\langle\tilde\Xi,\tilde\Xi\rangle_{\mathrm D}=2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi\,i\vec e_x)$ the twisted pairing, conjugate-linear in the first argument; $\vec u_p=\vec p/|\vec p|$; $\mathcal H(\tilde Q)=i\vec u_p\tilde Q$ the helicity; $\tilde\zeta_{R\pm}$, $\tilde\zeta_{L\pm}$ normalized spin elements; $\tilde w_\pm$, $\tilde v_\pm$ the positive- and negative-frequency amplitudes with $a_\pm^2=E\pm|\vec p|$ and $b_\pm^2=E\mp|\vec p|$; $\mathcal O$ the odd part of $\mathcal D$; $e$ the charge; $g$ the $g$-factor.

## The Load-Bearing Ideas

### 1. The action, its square, and the exchange of values

$\mathcal D$ has two properties, each a computation of products: it squares to the mass shell, $\mathcal{D}(\tilde{\mathcal P})^2\tilde Q=(E^2-\vec p^2)\tilde Q$ (the first term squared gives $+E^2\tilde Q$ since $\vec e_x^2=-e_t$ and the two factors of $i$ give $-1$; the spatial part squared gives $-\vec p^2\tilde Q$); and it exchanges the two values, since its two right multiplications are by $\vec e_x$ and $\vec e_y$, each of which exchanges them, while the left multiplications keep the value.

Read on the two values the equation is the pair $\mathcal D\tilde\Xi_R=m\tilde\Xi_L$, $\mathcal D\tilde\Xi_L=m\tilde\Xi_R$, each line one equation inside one value. The action rather than the gradient is used because at fixed momentum the gradient is one fixed left multiplier, whereas the action is written with products and units only: two right multiplications and three left ones, and no object other than $\tilde Q$, the invertibles and the numbers $E$ and $\vec p$.

The Dirac pairing $\langle\tilde\Xi,\tilde\Xi\rangle_{\mathrm D}=2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi\,i\vec e_x)$ is conjugate-linear in the first argument, linear in the second, and real on the diagonal; the twist on the right by the timelike unit is what makes it pair the two values.

### 2. Plane-wave solutions: helicity, the two branches, and the spin sums

For $|\vec p|\neq0$, $\mathcal H(\tilde Q)=i\vec u_p\tilde Q$ commutes with $\mathcal D$ — left multiplications commute with one another and with right multiplications — so it carries solutions into solutions; it squares to the identity and has the two values $\pm1$. With $\mathcal H\tilde\zeta_{R\pm}=\pm\tilde\zeta_{R\pm}$, $2\,\mathrm{Sc}(\tilde\zeta_{R\pm}^{*}\tilde\zeta_{R\pm})=1$ and $\tilde\zeta_{L\pm}=\frac{1}{E\mp|\vec p|}\mathcal D\tilde\zeta_{R\pm}$, the laws are $\mathcal D\tilde\zeta_{R\pm}=(E\mp|\vec p|)\tilde\zeta_{L\pm}$ and $\mathcal D\tilde\zeta_{L\pm}=(E\pm|\vec p|)\tilde\zeta_{R\pm}$.

Positive branch: $\tilde w_\pm=a_\pm\tilde\zeta_{R\pm}+b_\pm\tilde\zeta_{L\pm}$ with $a_\pm^2=E\pm|\vec p|$ and $b_\pm^2=E\mp|\vec p|$, and $\mathcal D\tilde w_\pm=m\tilde w_\pm$, because on the $L$ part the action returns $a_\pm b_\pm^2\tilde\zeta_{L\pm}$, which is $mb_\pm\tilde\zeta_{L\pm}$ since $a_\pm b_\pm=m$. Negative branch: $\tilde v_\pm=a_\pm\tilde\zeta_{R\pm}-b_\pm\tilde\zeta_{L\pm}$ with $\mathcal D\tilde v_\pm=-m\tilde v_\pm$; the relative minus sign is the standard one and it makes $\langle\tilde v,\tilde v\rangle_{\mathrm D}$ negative. The fields are these amplitudes times the phase $\exp(\mp i\theta_{\mathrm{pwp}})$ with $\theta_{\mathrm{pwp}}=2\pi Er_t^{\prime}-\vec p\cdot\vec r $, both with $E=+\sqrt{\vec p^{2}+m^{2}}$: the negative-frequency solution is the same construction with the opposite phase, not a different object.

At rest $\vec p=0$, $E=m$ and $\vec u_p$ is undefined, so the label is carried by any two orthonormal elements of the $R$ value. The ratio of the two parts in the split by the timelike unit is $\frac{\|\tilde\Xi_R\|}{\|\tilde\Xi_L\|}=\sqrt{\frac{E+m}{E-m}}$ for a normalized positive-frequency solution. The spin sums close: $\sum_\pm\tilde w_\pm\langle\tilde w_\pm,\cdot\rangle_{\mathrm D}=\mathcal D(\tilde{\mathcal P})+m$ and $\sum_\pm\tilde v_\pm\langle\tilde v_\pm,\cdot\rangle_{\mathrm D}=\mathcal D(\tilde{\mathcal P})-m$, each an element times a scalar.

### 3. Orthogonality and normalization

| quantity | value |
|---|---|
| $\langle\tilde w_\pm,\tilde w_{\pm'}\rangle_{\mathrm D}$ | $2m\,\delta_{\pm\pm'}$ |
| $\langle\tilde v_\pm,\tilde v_{\pm'}\rangle_{\mathrm D}$ | $-2m\,\delta_{\pm\pm'}$ |
| $\langle\tilde w_\pm,\tilde v_{\pm'}\rangle_{\mathrm D}$ | $0$ |
| $2\,\mathrm{Sc}(\tilde w_\pm^{*}\tilde w_{\pm'})$ | $2E\,\delta_{\pm\pm'}$ |
| $2\,\mathrm{Sc}(\tilde v_\pm^{*}\tilde v_{\pm'})$ | $2E\,\delta_{\pm\pm'}$ |

The minus sign of the negative branch is the standard sign, and the vanishing of the cross terms at equal momentum is the statement that the two branches are orthogonal under the twisted pairing. Three normalization conventions are in common use — $\langle\tilde w,\tilde w\rangle_{\mathrm D}=2m$, $\langle\tilde w,\tilde w\rangle_{\mathrm D}=1$ and $2\,\mathrm{Sc}(\tilde w^{*}\tilde w)=1$ — and they differ by momentum-dependent factors. The conserved current is the vector bilinear, $j_0=2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$ and $j_{\imath}=2\,\mathrm{Sc}(\tilde\Xi^{*}\vec e_{\imath}\tilde\Xi\vec e_z)$.

### 4. The bilinears

The scalar is $S=\langle\tilde\Xi,\tilde\Xi\rangle_{\mathrm D}=2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi\,i\vec e_x)$ and the pseudoscalar is $P=2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi\,\vec e_y)$; $S$ is real and $P$ purely imaginary, so the pseudoscalar is $iP$ with an explicit factor of $i$. Both are blind to a single value: $S$ pairs the two values, so a field of one value has no scalar and no Dirac mass, and $P$ vanishes for a helicity eigenstate.

On a normalized positive-frequency solution $j_0=2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)=2E$ — positive, the squared moduli of the four coefficients summed in the Hermitian frame — $j_{\imath}=2\,\mathrm{Sc}(\tilde\Xi^{*}\vec e_{\imath}\tilde\Xi\vec e_z)=2p_{\imath}$, real and equal to twice the momentum. There is a second bilinear of a different kind, the spin state of one part: with $\vec u$ a unit vector, $\tilde\rho=\frac12(e_t+i\vec u)$ is Hermitian with $\tilde\rho^2=\tilde\rho$ and $2\,\mathrm{Sc}\,\tilde\rho=1$, and $2\,\mathrm{Sc}(\tilde\rho\,i\vec e_{\imath})=u_{\imath}$ reads its Bloch vector back. The axial and tensor families are one product deeper and are not used here; the vector bilinear's split into convection and spin parts is the Gordon decomposition, treated elsewhere.

### 5. The non-relativistic limit: elimination, Pauli, $g=2$

The unit that separates rest energy from kinetic part is $\vec e_x$: right multiplication by $i\vec e_x$ takes the two values $\pm1$, and the field splits into a large and a small part. $\mathcal D$ is not of one value under that unit — its first term is that same right multiplication, so it keeps the value, while its spatial part reverses it — hence $\mathcal D\tilde Q=Ei\tilde Q\vec e_x+\mathcal O(\tilde Q)$ with $\mathcal O(\tilde Q)=-i\sum_{\imath} p_{\imath}\vec e_{\imath}\tilde Q\vec e_y$ odd, $i(\mathcal O\tilde Q)\vec e_x=-\mathcal O(i\tilde Q\vec e_x)$, carrying the large part onto the small one and back.

With minimal coupling $E\to E-eΞ$ and $p_{\imath}\to\pi_{\imath}=p_{\imath}-eA_{\imath}$ (the material potential $\tilde A_\Phi=iΞ\,e_t-\vec A$, coefficient list $A_{\imath}=(Ξ,-\vec A)$), the two lines are $(E-eΞ-m)\tilde\Xi=-\mathcal O\tilde\Xi$ and $(E-eΞ+m)\tilde\Xi=\mathcal O\tilde\Xi$; the second gives the small part from the large one, $\tilde\Xi=\frac{1}{E-eΞ+m}\mathcal O\tilde\Xi\approx\frac{1}{2m}\mathcal O\tilde\Xi$, the approximation being the one in which kinetic energy and potential are small against the rest energy — and it is the only step of the limit that discards anything.

Substituting back eliminates the small part: $(E-eΞ-m)\tilde\Xi=-\frac{1}{2m}\mathcal O^2\tilde\Xi$. Evaluating $\mathcal O^2$ on a large part, the sum over the two indices symmetrizes, the symmetric part giving the kinetic square and the antisymmetric part the magnetic term: $\mathcal O^2\tilde\Xi=-\vec\pi^2\tilde\Xi+ie\vec B\tilde\Xi$ with $\vec B=\vec\nabla_\Phi\times\vec A$. With $E\to i\frac{1}{2\pi}\partial/\partial r_t^{\prime}$ and the rest energy factored out by $\tilde\Xi=e^{-ir_t^{\prime}/(1/\nu_m)}\tilde\Xi^{\prime}$, this is the Pauli equation $i\frac{1}{2\pi}\frac{\partial\tilde\Xi^{\prime}}{\partial r_t^{\prime}}=[\frac{(\vec p-e\vec A)^2}{2m}+eΞ-\frac{e}{4\pi m}i\vec B]\tilde\Xi^{\prime}$, whose first two terms are the ordinary non-relativistic Hamiltonian and whose third is the spin–magnetic coupling, the unknown being one element of two complex dimensions.

The $g$-factor: writing the spin term as $-\vec\mu\cdot\vec B$ and comparing with $\vec\mu=g\frac{e}{2m}\vec S$, with $\vec S=\frac{1}{4\pi}i\vec e_{\imath}$ per component and $\vec\mu\cdot\vec B=\frac{e}{m}\vec S\cdot\vec B=\frac{e}{4\pi m}i\vec B$, identifies $g=2$. The factor is not put in by hand: it is the coefficient $1/2m$ that the elimination produced.

### 6. The massless case: Weyl equations and the helicity–chirality lock

Setting $m=0$ decouples the values into $\mathcal D\tilde\Xi_R=0$ and $\mathcal D\tilde\Xi_L=0$, each of one value and each with a one-dimensional solution space at fixed momentum: the first solved by $\tilde\zeta_{R+}$, the helicity $+1$ element of the $R$ value, the second by $\tilde\zeta_{L-}$, the helicity $-1$ element of the $L$ value. The first carries a single value — no part of the other value appears in it, which is what "chirality is conserved at $m=0$" states. The locking of chirality to helicity is that counting: one solution per value, of opposite helicity. The mass term is the only term relating the two parts and the reason the locking fails at $m\neq0$.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the equation is printed; the mass is the off-diagonal entry.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Five-Sentence Summary

1. The action $\mathcal D$ squares to $E^2-\vec p^2$ and exchanges the two values, and the twisted pairing reads those values against each other.
2. Helicity commutes with $\mathcal D$, so the plane waves come in two branches built from normalized spin elements, with amplitudes $a_\pm^2=E\pm|\vec p|$ and $b_\pm^2=E\mp|\vec p|$.
3. The pairing normalizes the positive branch to $+2m$, the negative to $-2m$, with zero cross terms, and the spin sums close to $\mathcal D\pm m$.
4. The bilinears give a real scalar, a purely imaginary pseudoscalar, the current $j_0=2E$ with $j_{\imath}=2p_{\imath}$, and the pure spin state $\tilde\rho$.
5. Eliminating the small part in the non-relativistic limit yields the Pauli equation and $g=2$ as the coefficient $1/2m$ the elimination produced, while at $m=0$ the values decouple into two Weyl equations of opposite helicity.

## One-Sentence Version

The biquaternionic Dirac equation is solved explicitly by two plane-wave branches normalized to $\pm2m$ under a twisted pairing, its vector bilinear is the conserved current, and its non-relativistic elimination gives the Pauli equation with $g=2$ from the mass term alone.

## What This Simplification Omits

- The introductions to the field and the pairing, the spin-label discussion beyond the helicity computation, the Gordon decomposition and the axial/tensor families, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the action's two properties with their computations; the pair reading and the reason for the action over the gradient; the pairing and its twist; the helicity definition, commutation, square and the four laws; both branches with the amplitudes and the $a_\pm b_\pm=m$ step; the relative minus sign and its consequence; the phases with $\theta_{\mathrm{pwp}}$ and the single $E$; the rest-frame degeneracy of $\vec u_p$; the amplitude ratio; the two spin sums; the five-row orthogonality table; the three normalization conventions; the current's definition; $S$ and $P$ with their reality and single-value blindness; $j_0=2E$ and $j_{\imath}=2p_{\imath}$; the pure spin state with its Bloch vector; the $\vec e_x$ split and the odd part $\mathcal O$; minimal coupling and the small-part elimination with its one approximation; the $(E-eΞ-m)$ equation; $\mathcal O^2=-\vec\pi^2+ie\vec B$ with the symmetric/antisymmetric split; the boxed Pauli equation; the $g=2$ identification and its non-hand-inserted character; and the massless decoupling with the one-dimensional kernels and the helicity–chirality lock.
