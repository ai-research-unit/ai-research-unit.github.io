# __Coulomb Scattering and Rutherford's Formula in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/coulomb-scattering-and-rutherfords-formula-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Coulomb potential $V(r)=\frac{Z_1Z_2e^{2}}{r}=\frac{\alpha}{r}$ multiplies $e_t$, so the Hamiltonian is central, the partial-wave decomposition is a decomposition of the scalar envelope, and the amplitude and every phase are central — which is why the exact quantum cross section is Rutherford's $\frac{d\sigma}{d\Omega}=\frac{(Z_1Z_2e^{2})^{2}}{16E^{2}\sin^{4}(\theta_{\mathrm{sct}}/2)}$, identical to the classical one.

**Symbols:** $Z_1e$, $Z_2e$ the charges; $r$ the separation; $\alpha=Z_1Z_2e^{2}$, attractive for $\alpha<0$ and repulsive for $\alpha>0$; $E$ the energy; $\nu_\Phi$ the wave number; $\nu_m=\frac{mc}{h}$ the mass wave number; $v=c\nu_\Phi/\nu_m$; $\digamma_{\mathrm{smt}}=\frac{2\pi m\alpha}{h^{2}\nu_\Phi}=\frac{2\pi\alpha}{hv}$ the Coulomb parameter; $l$, $n_{\mathrm{mag}}$ the angular quantum numbers; $\rho=kr$; $F_l$, $G_l$ the regular and irregular Coulomb functions; $C_l$ the normalisation; $\sigma_l$ the Coulomb phase; $\theta_{\mathrm{sct}}$ the scattering angle; $f$ the amplitude; $\theta_{\mathrm{cld}}=-\digamma_{\mathrm{smt}}\ln\sin^{2}(\theta_{\mathrm{sct}}/2)$.

## The Load-Bearing Ideas

### 1. Centrality reduces everything to a scalar envelope

$H=[-\frac{hc}{8\pi^{2}\nu_m}\Delta_\Phi+\frac{\alpha}{r}]e_t$ is central, so $H\tilde\Xi=E\tilde\Xi$ reduces to the scalar equation and every stationary state is $\tilde\Xi=\xi_{\mathrm{scl}}\xi$ with $\xi$ a constant module element. Spherical symmetry then separates the angular part with $Y_{l,n_{\mathrm{mag}}}$; with $u_l=rR_l$ and $\rho=kr$ the radial equation becomes the Coulomb wave equation $\frac{\mathrm{d}^{2}u_l}{\mathrm{d}\rho^{2}}+[1-\frac{2\digamma_{\mathrm{smt}}}{\rho}-\frac{l(l+1)}{\rho^{2}}]u_l=0$. The barrier $l(l+1)/\rho^{2}$ and the Coulomb term $-2\digamma_{\mathrm{smt}}/\rho$ are both central scalars, so the module does nothing; it is the same central equation as the hydrogen bound-state problem, now at positive energy.

### 2. The long-range tail makes the asymptotics a Coulomb-modified sine

The regular solution is $F_l=C_l\rho^{l+1}\exp(-i\rho)M(l+1-i\digamma_{\mathrm{smt}},2l+2,2i\rho)$ with $C_l=\frac{2^{l}\exp(-\pi\digamma_{\mathrm{smt}}/2)\lvert\Gamma(l+1+i\digamma_{\mathrm{smt}})\rvert}{\Gamma(2l+2)}$, $M$ the confluent hypergeometric series. Because the tail never dies, the asymptotic form is not a free sine but $F_l\to\sin(\rho-\digamma_{\mathrm{smt}}\ln2\rho-\frac{l\pi}{2}+\sigma_l)$ with the boxed $\sigma_l=\arg\Gamma(l+1+i\digamma_{\mathrm{smt}})$. The $\digamma_{\mathrm{smt}}\ln2\rho$ term is the irreducible long-range effect: the phase grows logarithmically without bound, so the wave function never becomes a pure plane wave. Checks: $F_l$ solved the wave equation with residual of order $10^{-8}$ at $\digamma_{\mathrm{smt}}=0.5,1.0$, $l=0,1,2$, $\rho=2$–$3$ (limited by the finite-difference second derivative), and the normalisation was confirmed at small $\rho$, where $F_l/C_l\rho^{l+1}\to1$. The Coulomb phase obeys $\sigma_{l+1}-\sigma_l=\arctan(\frac{\digamma_{\mathrm{smt}}}{l+1})$, reproduced to machine precision ($10^{-16}$) for $\digamma_{\mathrm{smt}}=0.3,0.5,1.0,2.0$ and $l=0,1,2,3$; and $\sigma_0=-\gamma_E\digamma_{\mathrm{smt}}+\sum_{n\ge1}\frac{(-1)^{n+1}\zeta(2n+1)}{2n+1}\digamma_{\mathrm{smt}}^{2n+1}$ gives at $\digamma_{\mathrm{smt}}=0.2$ the numerical $-0.11230222$ against the series $-0.11230223$, and at $0.4$, $-0.20715583$ against $-0.20715583$.

### 3. The amplitude sums to a closed form whose modulus is Rutherford's

With $\theta_{\mathrm{sct},l}=\sigma_l$, $f_C(\theta_{\mathrm{sct}})=-\frac{1}{2ik}\sum_l(2l+1)(\exp(2i\theta_{\mathrm{sct},l})-1)P_l(\cos\theta_{\mathrm{sct}})$ sums to the boxed $f_C=-\frac{\digamma_{\mathrm{smt}}}{4\pi\nu_\Phi\sin^{2}(\theta_{\mathrm{sct}}/2)}\exp[-i\digamma_{\mathrm{smt}}\ln\sin^{2}(\frac{\theta_{\mathrm{sct}}}{2})+2i\theta_{\mathrm{sct},0}]$, with $\lvert f_C\rvert^{2}=\frac{\digamma_{\mathrm{smt}}^{2}}{16\pi^{2}\nu_\Phi^{2}\sin^{4}(\theta_{\mathrm{sct}}/2)}$, independent of the phases. Using $\frac{\digamma_{\mathrm{smt}}^{2}}{16\pi^{2}\nu_\Phi^{2}}=\frac{\alpha^{2}}{16E^{2}}$ gives the boxed Rutherford formula $\frac{d\sigma}{d\Omega}=\frac{(Z_1Z_2e^{2})^{2}}{16E^{2}\sin^{4}(\theta_{\mathrm{sct}}/2)}$. For like charges it is positive everywhere and finite away from the forward direction; for opposite charges it is unchanged, since the sign of $\alpha$ disappears in $\digamma_{\mathrm{smt}}^{2}$. The classical route gives the same thing, with $b=\frac{\alpha}{2E}\cot(\frac{\theta_{\mathrm{sct}}}{2})$ and $\frac{d\sigma}{d\Omega}=\frac{b}{\sin\theta_{\mathrm{sct}}}\lvert\frac{\mathrm{d}b}{\mathrm{d}\theta_{\mathrm{sct}}}\rvert$; the classical and quantum expressions agreed at $E=1,2,5$ and $\theta_{\mathrm{sct}}=30^\circ,60^\circ,90^\circ$ to relative error below $2\times10^{-16}$.

### 4. The Born amplitude is right in modulus and wrong only in phase

The first Born amplitude is the Fourier transform of the central scalar at the momentum transfer, $f_B=-\frac{(2\pi)^{2}2m}{h^{2}}\frac{1}{4\pi}\int\mathrm{d}^{3}r\exp(i\theta_{\mathrm{trf}})V(r)=-\frac{\digamma_{\mathrm{smt}}}{4\pi\nu_\Phi\sin^{2}(\theta_{\mathrm{sct}}/2)}$, whose modulus is exactly that of $f_C$. So $f_C=f_B\exp[-i\digamma_{\mathrm{smt}}\ln\sin^{2}(\frac{\theta_{\mathrm{sct}}}{2})+2i\theta_{\mathrm{sct},0}]$: the two differ by a pure phase, the Born approximation being wrong about the phase and right about the magnitude. That the modulus is already exact is a consequence of the scale-free $1/r$ structure; the framework adds only the observation that this is an argument about scalars.

### 5. What the notation provides, and what stays open

The notation provides: centrality of the whole problem; the phases as central $*$-unitary elements of $\mathrm{U}(1)\subset\mathbb{B}_C$, the same kind as the free phase; the momentum transfer as a real quaternion; and continuity with the bound problem, the radial equation being the same central scalar equation at positive energy. Open: the partial-wave summation is cited as standard, not supplied; for a screened potential the physics is the ordinary Born series and phase-shift analysis with no new structure; whether the algebra gives a preferred representative for the divergent Coulomb phase is not known; and whether the reformulation distinguishes itself from scalar Coulomb scattering is open. The logarithmic phase is the non-relativistic analogue of an infrared divergence: the long-range tail produces a phase growing without bound with distance.

## Five-Sentence Summary

1. The Coulomb Hamiltonian is central, so the problem reduces to a scalar envelope and the Coulomb wave equation at positive energy.
2. The long-range tail makes the asymptotic form a Coulomb-modified sine with a logarithm and the phase $\sigma_l=\arg\Gamma(l+1+i\digamma_{\mathrm{smt}})$.
3. The partial-wave series sums to a closed amplitude whose modulus is independent of the phases.
4. That modulus, combined with $\digamma_{\mathrm{smt}}^{2}/(16\pi^{2}\nu_\Phi^{2})=\alpha^{2}/(16E^{2})$, is Rutherford's formula, matching the classical Kepler result to $2\times10^{-16}$.
5. The Born amplitude differs from it by a pure phase, and every phase here is a central element.

## One-Sentence Version

Coulomb scattering in biquaternionic form is one central scalar problem whose phase-shift series reproduces Rutherford's classical cross section exactly, with the Born amplitude differing only by a central phase.

## What This Simplification Omits

- The explicit hypergeometric and Legendre manipulations; the detailed Weierstrass product derivation; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the central reduction and Coulomb wave equation; the regular and irregular functions with all four numerical checks; the closed amplitude and Rutherford's formula with the classical comparison; the Born phase-only difference; and the provided/open ledger with the infrared remark.
