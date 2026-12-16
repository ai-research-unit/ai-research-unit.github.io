# __The Fourier Transform and the Proca Equation in Biquaternionic Form (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics/the-fourier-transform-and-the-proca-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A Fourier transform turns the Proca operator into a constant matrix $\sigma_{\imath\jmath}=(k^2-4\pi^2\nu_m^2)\delta_{\imath\jmath}-2\pi\nu_{\imath} 2\pi\nu_{\jmath}$ whose determinant is exactly $-4\pi^2\nu_m^2(k^2-4\pi^2\nu_m^2)^3$: the cubic factor is the three polarisations, the linear factor is the longitudinal direction, the rank is four off the mass shell and one on it, and at $\nu_m=0$ the determinant vanishes everywhere, so the symbol becomes invertible nowhere at once.

**Symbols:** $\tilde\Upsilon_\Phi=2\pi i\nu_t^{\prime}e_t+2\pi\vec\nu_\Phi$ the wave-number element with $2\pi\nu_t^{\prime}=\omega$; $k^2=4\pi^2\nu_t^{\prime2}-4\pi^2\nu_\Phi^2$; $\nu_m=m$; $m^2:=k^2-4\pi^2\nu_m^2$ the repeated eigenvalue; $\sigma$ the Proca symbol; $[kA]:=2\pi\nu_t^{\prime}a_t^{\prime}-2\pi\vec\nu_\Phi\cdot\vec a$ the Lorenz form of the amplitude element $\tilde A_\Phi=i a_t^{\prime}e_t+\vec a$ (coefficient list $(a_t^{\prime},\vec a)$); $\nu_{\imath}$ the four-wave-number; $\ker\sigma$ the kernel.

## The Load-Bearing Ideas

### 1. The symbol is a central scalar minus a rank-one piece

The Proca operator is $\tilde\nabla_\Phi\mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\cdot)-4\pi^2\nu_m^2$, and the composition of gradient with conjugate gives $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}\mapsto-\langle\tilde\Upsilon_\Phi\rangle_{\natural}=k^2$, while the scalar projection gives $-2\pi i\tilde\Upsilon_\Phi[kA]$. So the symbol is $k^2-4\pi^2\nu_m^2$ less that rank-one piece — the first piece central, the second not.

In components, with the wave-number element $\tilde\Upsilon_\Phi$ carrying coefficient lists $2\pi\nu_{\imath}=(2\pi\nu_t^{\prime},-\kappa_x,-\kappa_y,-\kappa_z)$ and $2\pi\nu_{\jmath}=(2\pi\nu_t^{\prime},\kappa_x,\kappa_y,\kappa_z)$ in the two index conventions, $(\sigma A)_{\imath}=(k^2-4\pi^2\nu_m^2)A_{\imath}-2\pi\nu_{\imath}[kA]$, so the equation of motion on a mode is $\sigma A=0$. The first term is the Klein–Gordon symbol acting on each component; the second is the rank-one piece the Lorenz form subtracts, and the article is the study of the competition between them. The matrix is real and symmetric in the material metric, so its eigenvectors are orthogonal and its eigenvalues real.

### 2. The determinant and its two multiplicities

$$
\det\sigma=-4\pi^2\nu_m^2\bigl(k^2-4\pi^2\nu_m^2\bigr)^3,\qquad\text{eigenvalues }\{m^2,m^2,m^2,-\nu_m^2\}.
$$

The check is direct evaluation against the closed form, with $2\pi\vec\nu_\Phi=(0.3,0.2,0.1)$ and $2\pi\nu_m=0.7$ throughout, so $4\pi^2\nu_m^2=0.49$ and $4\pi^2\nu_\Phi^2=0.14$:

| $2\pi\nu_t^{\prime}$ | $k^2-\nu_m^2$ | eigenvalues | $\det\sigma$ | $-\nu_m^2(k^2-\nu_m^2)^3$ |
|---|---|---|---|---|
| $0.5$ | $-0.38$ | $\{-0.49,-0.38,-0.38,-0.38\}$ | $+2.68872800\times10^{-2}$ | $+2.68872800\times10^{-2}$ |
| $\sqrt{0.63}$ | $0$ | $\{-0.49,0,0,0\}$ | $0$ | $0$ |
| $1.6$ | $+1.93$ | $\{-0.49,1.93,1.93,1.93\}$ | $-3.52263793$ | $-3.52263793$ |

A matrix with eigenvalues $\{m^2,m^2,m^2,-\nu_m^2\}$ says exactly the counting: three directions scale with the Klein–Gordon symbol and one does not. The vanishing of the determinant is one condition and it is the mass shell: $\det\sigma=0$ requires $k^2=4\pi^2\nu_m^2$, since the linear factor is a constant and never vanishes for a massive field. The multiplicities survive at $\nu_m=0$ only as a degenerate limit: the linear factor then vanishes identically, the determinant is zero for every $k$, and the three-plus-one structure collapses.

### 3. Rank four off the shell, one on it

Off the shell the symbol is invertible and the kernel is empty: at $2\pi\nu_t^{\prime}=1$ with the same wave vector and mass the singular values are $\{0.948946,\,0.37,\,0.37,\,0.191054\}$, so the rank is four and $\dim\ker\sigma=0$.

On the shell the rank is one: at $2\pi\nu_t^{\prime}=\sqrt{0.63}$ the singular values are $\{0.77,0,0,0\}$, so the rank is one and the kernel is three-dimensional; the one surviving direction is the wave number itself, and the three annihilated directions span the Lorenz plane. In symbols, $\sigma\nu_{\imath}=-\nu_m^2\nu_{\imath}$ and $\sigma A=0\iff[kA]=0$ and $k^2=\nu_m^2$, the first checked to $1.1\times10^{-16}$ on the shell, the second being the eigenvalue statement read as a kernel.

Off the shell nothing propagates, and that is the same statement as the dispersion relation: $\sigma A=0$ has only the trivial solution away from $k^2=4\pi^2\nu_m^2$.

### 4. The kernel is the Lorenz plane

At $2\pi\nu_t^{\prime}=\sqrt{0.63}$ the three null vectors of the symbol give $[kA]=+3.08\times10^{-17}$, $-1.72\times10^{-17}$ and $+2.88\times10^{-17}$, each of unit length and each annihilated to $9\times10^{-17}$. So the kernel is the Lorenz plane — the same plane the parent identifies by fixing $A_t=i(1/\omega)2\pi\vec\nu_\Phi\cdot\vec a$; the two derivations are independent and coincide: one is a divergence, the other a kernel.

The fourth direction is not annihilated, and its eigenvalue is the mass: the wave number is an eigenvector with eigenvalue $-\nu_m^2$, verified to $1.1\times10^{-16}$. The polarisation count is read off the kernel and not off the rank: three annihilated directions and one amplified, the amplified one being the direction whose removal would leave two.

### 5. Two ranks in the corpus, and the count as kernel minus orbit

The corpus counts degrees of freedom twice, and the two computations must be distinguished once and then never confused: this article's map is the four-by-four Proca symbol, rank four off the shell and one on it; the sibling's map is left multiplication by $2\pi i\tilde\Upsilon_\Phi$ on the vector part, $3\to4$, rank three off the cone and two on it. The first counts how many amplitudes the equation leaves free; the second how many field strengths the gradient can produce; both report three propagating directions for the massive field, from different numbers.

The massless column is where they separate visibly: for $\nu_m=0$ the symbol has rank three off the cone and one on it, and the count follows from one formula applied four times — the count is the kernel's dimension minus the orbit's dimension inside it: Proca on the shell $3-0=3$, Maxwell on the cone $3-1=2$. The two fields have the same rank on their respective surfaces and the same kernel dimension, and they differ in whether the wave number belongs to the kernel — the whole difference between the theories, and the mass's entry into the count.

### 6. The massless limit is a failure of invertibility, and the symbol is even

At $\nu_m=0$ the determinant vanishes identically, so the symbol is invertible nowhere in the limit; the approach is smooth in the numbers and singular in the structure. With $2\pi\nu_t^{\prime}=1.5$ fixed and no entry near its own shell, $|\det\sigma|$ falls from $2.083$ at $\nu_m=0.7$ through $0.7418$ at $0.3$, $9.261\times10^{-2}$ at $0.1$, $8.444\times10^{-3}$ at $0.03$ to $2.947\times10^{-15}$ at $0$, while $s_{\min}/s_{\max}$ falls from $2.002\times10^{-1}$ through $3.403\times10^{-2}$, $3.704\times10^{-3}$, $3.325\times10^{-4}$ to $1.089\times10^{-16}$ and the rank stays four until it drops to three — a fall of twelve orders of magnitude in the determinant and fifteen in the ratio.

So the limit is not a limit of symbols: every $\nu_m>0$ gives an invertible symbol off the shell and a propagator with one pole on it, while at $\nu_m=0$ there is no invertible point and the propagator is not defined as an inverse. The parent's discontinuous count and the Stueckelberg device are the position-space faces of this one fact.

The symbol is even, exactly: $\sigma(-\tilde\Upsilon_\Phi)=\sigma(\tilde\Upsilon_\Phi)$ to machine precision, $0.00\times10^0$ in the largest entry difference, because both terms are quadratic. The parity is a slot and not a coincidence: the gradient's symbol is first order and the Proca operator second, so its symbol is quadratic in a first-order symbol. Two consequences: the frequency roots come in the pair $\pm\sqrt{\vec\nu_\Phi^2+\nu_m^2}$, so inverting $\sigma=0$ for $\omega$ is two-valued and the particle–antiparticle pairing is structural; and the parity says nothing about the amplitude's sign, which is the polar chart's branch — the two are independent.

## Five-Sentence Summary

1. The Proca symbol is a central scalar $k^2-4\pi^2\nu_m^2$ minus a rank-one piece built from the Lorenz form, and its determinant is $-4\pi^2\nu_m^2(k^2-4\pi^2\nu_m^2)^3$ with eigenvalues $\{m^2,m^2,m^2,-\nu_m^2\}$.
2. That eigenvalue list is the counting: three directions scale with the Klein–Gordon symbol and one, the wave number, is scaled by $-\nu_m^2$.
3. Off the shell the rank is four with empty kernel; on the shell the rank is one and the three-dimensional kernel is exactly the Lorenz plane.
4. The count is the kernel's dimension minus the orbit's dimension, giving $3-0=3$ for Proca and $3-1=2$ for Maxwell, the two theories differing in whether the wave number belongs to the kernel.
5. At $\nu_m=0$ the determinant vanishes for every $k$, so the symbol is invertible nowhere, while the symbol's evenness in the wave number stands exact and gives the two frequency roots.

## One-Sentence Version

The Proca symbol has eigenvalues $\{m^2,m^2,m^2,-\nu_m^2\}$, so its determinant's cubic and linear factors are the three polarisations and the longitudinal direction, its rank falls from four to one on the mass shell where the kernel becomes the Lorenz plane, and the massless limit destroys invertibility at every wave number at once.

## What This Simplification Omits

- The conventions section, the discussion of the field strength's massless symbol, the presentation of the two corpus ranks in full, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the operator and its two symbol pieces; the component matrix with its reality and symmetry; the determinant with its eigenvalue list; the three-row verification table with the fixed wave vector and mass; the multiplicity reading; the on-shell condition; the degenerate zero-mass limit of the multiplicities; the singular values off and on the shell with the ranks and kernel dimensions; the eigenvalue relation $\sigma\nu_{\imath}=-\nu_m^2\nu_{\imath}$ with its $1.1\times10^{-16}$ check; the kernel's three $[kA]$ residuals and the $9\times10^{-17}$ annihilation; the polarisation count from the kernel; the two-ranks distinction; the kernel-minus-orbit formula with $3-0=3$ and $3-1=2$; the full massless-limit sequence with both columns; and the exact evenness with its two consequences.
