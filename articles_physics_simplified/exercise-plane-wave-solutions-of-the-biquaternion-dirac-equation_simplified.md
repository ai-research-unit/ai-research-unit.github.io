# __Exercise: Plane-Wave Solutions of the Biquaternion Dirac Equation (simplified)__

----> <a href="../articles_physics/exercise-plane-wave-solutions-of-the-biquaternion-dirac-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Seven worked problems verify, in the algebra and on its elements alone, that the biquaternion Dirac pair has explicit plane-wave solutions with the mass shell $E^2=\vec p^2+m^2$, covariant normalizations $2m$, $-2m$ and $0$, the spin sums $i\tilde P_\Phi\pm m$, a massless limit that locks helicity to the member, and helicity pieces whose common determinant is $m^2c^2+N$ — the square of the Klein–Gordon symbol — so the mass shell is the vanishing of a piece determinant.

**Symbols:** $\tilde\nabla_\Phi=e_t\partial/\partial R_t+\sum_\imath\vec e_\imath\partial/\partial R_\imath$ with conjugate having signs $(1,-1,-1,-1)$ and $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\partial^2/\partial R_t^2+\Delta_\Phi$; on the material sector $Q_t=iq_t^{\prime}$, $\partial/\partial R_t=-i\partial/\partial r_t^{\prime}$; $\theta_{\mathrm{pwp}}$ the plane-wave angle; $\tilde P_\Phi=ip_t^{\prime}e_t+\vec p$ with $N=-p_t^{\prime2}+|\vec p|^2$; $\tilde P_\Phi\tilde P_\Phi^{\natural}=N$; $\tilde w$, $\tilde v$ the positive- and negative-frequency branches; $\tilde Q_{\mathrm{disp}}=(e_t+\vec e_y)/\sqrt2$ the change-of-reading element; $\tilde{Ζ}=i\vec u_p$ the helicity element.

## The Load-Bearing Ideas

### 1. Problem 1: the solutions

Eliminating the second part gives $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\tilde\Xi_R=\Box_\Phi\tilde\Xi_R=4\pi^2\nu_m^2\tilde\Xi_R$; on a plane wave $\Box_\Phi$ is $-N$, so the pair is soluble exactly on the shell $E^2=\vec p^2+m^2$, and on it the second part is free while the first is determined by the gradient, $\tilde\Xi_L=\frac1m\tilde\nabla_\Phi\tilde\Xi_R=\frac{i}{m}\tilde P_\Phi\tilde\Xi_R$.

So the space of positive-frequency solutions at fixed momentum is two-dimensional, carried by $\tilde\Xi_R$, with helicity as its label. The two parts have unequal size: $\frac{\langle\tilde\Xi_L\rangle_*}{\langle\tilde\Xi_R\rangle_*}=\frac{E\mp|\vec p|}{E\pm|\vec p|}$ with the upper sign for helicity $+1$ and the lower for $-1$ — the left part dominates for negative helicity and the right part for positive, and at the massless point one of them vanishes.

The negative branch is the same construction with $m$ replaced by $-m$, $\tilde v_L=-\frac1m\tilde\nabla_\Phi\tilde v_C=-\frac{i}{m}\tilde P_\Phi\tilde v_C$, so the pair holds with the mass sign reversed. At rest, $\vec p=0$ and $E=m$ give $\tilde P_\Phi=ime_t$, the gradient acts as the central element $-m$, and the pair reads $\tilde w_L(0)=-\tilde w_R(0)$ — each solution space is two-dimensional over $\mathbb C$, a basis being $e_t-i\vec e_z$ and $\vec e_x+i\vec e_y$ for the positive-frequency space, with the two signs exchanged for the negative one. The rest frame supplies no direction to the operator, so the two dimensions carry no momentum label.

### 2. Problem 2: normalization and orthogonality

The Dirac pairing is the Hermitian one twisted by the timelike unit, $\langle\tilde\Xi,\tilde\Xi\rangle_{\mathrm D}=2\,\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi\,i\vec e_x)$; the twist is the frame's time direction, what makes the pairing a Lorentz scalar, and it exchanges the two values, so the pairing couples the two. The single identity $(i\vec u_p)^2=i^2\vec u_p^2=(-1)(-e_t)=e_t$ — a unit direction squares to $-1$ up to two cancelling minus signs — together with the geometric mean $\sqrt{E^2-\vec p^2}=m$ gives $\langle\tilde w_\pm,\tilde w_\pm\rangle_{\mathrm D}=2m$, $\langle\tilde v_\pm,\tilde v_\pm\rangle_{\mathrm D}=-2m$, and the Hermitian products $2E$.

### 3. Problem 3: the spin sums

For every element $\tilde\Xi$, $\sum_\pm\tilde w_\pm\langle\tilde w_\pm,\tilde\Xi\rangle_{\mathrm D}=i\tilde P_\Phi\tilde\Xi+m\tilde\Xi$ and $\sum_\pm\tilde v_\pm\langle\tilde v_\pm,\tilde\Xi\rangle_{\mathrm D}=i\tilde P_\Phi\tilde\Xi-m\tilde\Xi$: each left side is a sum of two products, one per helicity, and read as an operator it has rank two, each term being the solution multiplied by the number its pairing with $\tilde\Xi$ returns.

The two sums are complementary, and eliminating between the members gives the closure $\Box_\Phi\tilde\Xi_R=4\pi^2\nu_m^2\tilde\Xi_R$: the scalar square is the interval, $(-2\pi i\tilde\Upsilon_\Phi)^{\natural}(-2\pi i\tilde\Upsilon_\Phi)=4\pi^2\nu_t^{\prime2}+4\pi^2\vec\nu_\Phi^2$, the cross terms vanishing because $\nu_t^{\prime}$ is central and $\vec\nu_\Phi$ pure, and the plus before $\vec\nu_\Phi^2$ because the square of $i\vec\nu_\Phi$ is $+|\vec\nu_\Phi|^2$. No trace enters: each sum is a product of elements and a scalar, and each member is a left multiplication by an element, so the identity needs no basis and no index.

### 4. Problem 4: the massless limit and the locked labels

At $m=0$ the mass term is gone and the pair decouples into two independent equations, one on each part: the field annihilated by $\tilde\nabla_\Phi$ keeps one helicity and the field annihilated by $(\tilde\nabla_\Phi)^{\natural}$ the other, and the two labels are locked — positive helicity with one member, negative with the other — because no term is left to relate them. The two kernels were recomputed on six null momenta: each of two complex dimensions, disjoint, with helicity residual at most $6.5\times10^{-15}$.

### 5. Problem 5: the two parts and the change of the reading

The value is read by the right action $\tilde Q\mapsto-i\tilde Q\vec e_z$, which is an action of the algebra and not a derivative, depending on the frame's third direction and nothing else. Applied twice it returns the element, $-i(-i\tilde Q\vec e_z)\vec e_z=\tilde Q\vec e_z\vec e_z=\tilde Q$, so its spectrum is $+1,+1,-1,-1$ and the part of value $+1$ is of two complex dimensions. Three facts carry the whole exercise: a left multiplication keeps the value, because the reading multiplies on the right and the two sides commute; a product takes the value of its right factor; and a right multiplication by $\vec e_x$ or $\vec e_y$ exchanges the two values, because both anticommute with $\vec e_z$.

Right multiplication by $\tilde Q_{\mathrm{disp}}=(e_t+\vec e_y)/\sqrt2$, a unit element with $\tilde Q_{\mathrm{disp}}^{-1}=\tilde Q_{\mathrm{disp}}^{\natural}=(e_t-\vec e_y)/\sqrt2$, moves the reading from $\vec e_z$ to $\vec e_x$: for $\tilde\Xi_d=\tilde\Xi_c\tilde Q_{\mathrm{disp}}$, $-i\tilde\Xi_d\vec e_x=(-i\tilde\Xi_c\vec e_z)\tilde Q_{\mathrm{disp}}$. The values are unchanged, the bases move with the reading, and no derivative changes, because a left multiplication passes through a right multiplication — so right multiplication by $\tilde Q_{\mathrm{disp}}$ carries a solution of one reading to a solution of the other.

### 6. Problem 6: the mass-shell condition

With $\tilde\Upsilon_\Phi=\frac{i\omega}{c}e_t+2\pi\vec\nu_\Phi$ in the material sector, the quaternionic norm is $\langle\tilde\Upsilon_\Phi\rangle_\natural=(\frac{i\omega}{c})^2+k_1^2+k_2^2+k_3^2=-\frac{\omega^2}{c^2}+4\pi^2\nu_\Phi^2$, the sign change being $i^2=-1$. The dispersion relation $\omega^2=c^24\pi^2\nu_\Phi^2+c^24\pi^2\nu_m^2$ substituted into it gives $\langle\tilde\Upsilon_\Phi\rangle_\natural=-\frac{1}{c^2}(c^2\vec\nu_\Phi^2+c^2\nu_m^2)+\vec\nu_\Phi^2=-\nu_m^2$, which is $\tilde P_\Phi\tilde P_\Phi^{\natural}=-m^2c^2$; with $E=hf_{\mathrm{frq}}$ and $\vec p=h\vec\nu_\Phi$, the norm is quadratic and equals $\langle\tilde P_\Phi\rangle_\natural/(h^2/4\pi^2)=-4\pi^2\nu_m^2$. The two roots $\omega=\pm\sqrt{c^24\pi^2\nu_\Phi^2+c^24\pi^2\nu_m^2}$ are the two frequency branches, the families $\tilde w$ and $\tilde v$, with the two helicity values within each.

### 7. Problem 7: the helicity pieces and the piece determinant

The square of the wave element is not scalar while its product with its conjugate is: $(-2\pi i\tilde\Upsilon_\Phi)^{\natural}(-2\pi i\tilde\Upsilon_\Phi)=\frac{(2\pi)^2p^2}{h^2}$. For $\vec p\neq0$, $\tilde{Ζ}=i\vec u_p$ satisfies $\tilde{Ζ}^2=e_t$, so left multiplication by it has eigenvalues $\pm1$ each twice, with two-dimensional eigenspaces that are the helicity pieces; it commutes with the symbol, both being left multiplications by commuting elements.

On a piece the pair has diagonal entries $-m$ and off-diagonal entries $i\tilde P_\Phi$ and $i\tilde P_\Phi^{\natural}$, so $\det=-mc\cdot(-mc)-(i\tilde P_\Phi)(i\tilde P_\Phi^{\natural})=m^2c^2+\tilde P_\Phi\tilde P_\Phi^{\natural}=m^2c^2+N$. The spectrum gives the same number: the off-diagonal block squares to $-N$ times the identity, so for $N<0$ its eigenvalues on the piece are $-m+\sqrt{-N}$ and $-m-\sqrt{-N}$, whose product is $m^2c^2+N$; the mass term is a multiple of the identity, shifts the two equally and enters once, and the determinant of the whole symbol is $\det_{\mathrm{pair}}=(m^2c^2+N)^2$, the square of the Klein–Gordon symbol. The two pieces are isospectral and carry the same pair of eigenvalues, and their common determinant is the datum a single piece carries.

The mass shell is the vanishing of a piece determinant: each is $m^2c^2+N$, so the pair is singular exactly when $N=-m^2c^2$, and at that momentum each piece has a one-dimensional kernel — two zero modes, one per helicity. Worked case $\vec p\parallel\vec e_z$ with $m=1.3$, $E=2$, $B=0.9$: $N=-3.19$, $\sqrt{-N}=1.786057$, each piece determinant is $m^2c^2+N=-1.5$, each piece spectrum is $\{-3.086057,\,0.486057\}$, and the pair determinant is $2.25=(m^2c^2+N)^2$. On the shell with $m=1.3$ and $\vec p=(0.4,-0.7,0.9)$, $E=\sqrt{m^2+\vec p^2}=1.774824$, each piece determinant is zero, each spectrum is $\{-2m,\,0\}=\{-2.6,\,0\}$, and the pair has rank two with a one-dimensional kernel per helicity.

The numerical check on 100 random real four-momenta: the departure of the symbol from commuting with left multiplication by $\tilde{Ζ}$ was at most $5.4\times10^{-16}$; $(-2\pi i\tilde\Upsilon_\Phi)^{\natural}(-2\pi i\tilde\Upsilon_\Phi)$ and $\tilde P_\Phi\tilde P_\Phi^{\natural}$ departed from $\pm N$ by nothing to machine precision; $\tilde{Ζ}^2$ from $e_t$ by $2.2\times10^{-16}$; the block's eigenvalues from $-m\pm\sqrt{-N}$ by $8.0\times10^{-15}$; the product of the eight eigenvalues from $(m^2c^2+N)^4$ by $1.4\times10^{-57}$; and the amplitude ratio of Problem 1 from $(E\mp|\vec p|)/(E\pm|\vec p|)$ to $1.6\times10^{-14}$ relative.

What the splitting is and is not: it says the mass does not see the helicity, so a massive state is a pair of helicity pieces with equal spectra and unequal contents. Two objects are needed by the exercise and not given in the parent: the negative-frequency solutions $\tilde v$ and the change-of-reading element $\tilde Q_{\mathrm{disp}}$.

## Five-Sentence Summary

1. Eliminating the second part puts the solutions on the shell $E^2=\vec p^2+m^2$, where the first part is $\frac1m$ times the gradient of the second and the parts stand in the norm ratio $(E\mp|\vec p|)/(E\pm|\vec p|)$.
2. The single identity $(i\vec u_p)^2=e_t$ and the geometric mean $\sqrt{E^2-\vec p^2}=m$ give the covariant values $2m$, $-2m$ and $0$, with Hermitian products $2E$.
3. The spin sums close to $i\tilde P_\Phi\pm m$ for every element, with no trace and no basis entering.
4. At $m=0$ the pair decouples and helicity is locked to the member, while the value read by $-i\tilde Q\vec e_z$ is unchanged by the change of reading $\tilde Q_{\mathrm{disp}}$.
5. The symbol commutes with the helicity element, splits into two isospectral pieces of determinant $m^2c^2+N$, and is singular exactly on $N=-m^2c^2$, with the numeric checks at the $10^{-14}$ to $10^{-16}$ level.

## One-Sentence Version

The seven problems confirm that the biquaternion Dirac pair is soluble on $E^2=\vec p^2+m^2$, normalized to $\pm2m$, closed by the spin sums $i\tilde P_\Phi\pm m$, locked in helicity at $m=0$, and singular exactly where a helicity piece determinant $m^2c^2+N$ vanishes.

## What This Simplification Omits

- The derivations inside each problem, the rest-frame basis checks, the discussion of what the splitting means beyond its one-line statement, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the elimination and shell in Problem 1 with the boxed first part and its gradient form; the two-dimensional solution space; the amplitude ratio with both helicity signs; the negative branch with the reversed mass; the rest-frame equations and basis; the pairing with its twist; the $(i\vec u_p)^2$ identity; the covariant and Hermitian values; the two spin sums with the rank-two reading; the closure with the explicit norm square; the no-trace remark; the massless decoupling and the lock; the six-null-momenta check with $6.5\times10^{-15}$; the reading action, its spectrum $+1,+1,-1,-1$ and three facts; the $\tilde Q_{\mathrm{disp}}$ change with its identities and commutation; the wave biquaternion norm and dispersion in Problem 6 with both boxed forms; the two frequency branches; the helicity element, its square and commuting; the piece determinant $m^2c^2+N$ with both derivations; the pair determinant squared; the shell as $N=-m^2c^2$ with two zero modes; both worked cases with $N=-3.19$, $1.786057$, $-1.5$, $\pm3.086057$, $0.486057$, $2.25$, $1.774824$ and $\{-2.6,0\}$; the full numerical ledger with $5.4\times10^{-16}$, $2.2\times10^{-16}$, $8.0\times10^{-15}$, $1.4\times10^{-57}$ and $1.6\times10^{-14}$; the equal-spectra statement; and the two objects the exercise adds to the parent.
