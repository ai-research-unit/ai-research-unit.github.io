# __Exercise: The Non-Relativistic Limit and the Pauli Equation (simplified)__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="exercise-the-non-relativistic-limit-and-the-pauli-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The non-relativistic reduction of the one-sided biquaternion Dirac pair — performed as a systematic Foldy–Wouthuysen elimination of the small component rather than the parent's one-step approximation — yields the Pauli Hamiltonian with $g=2$ produced by the $2mc^2$ in the denominator, and at the next order in $1/c$ the relativistic kinetic correction, the Darwin term and the spin–orbit coupling with the Thomas factor of $\frac12$ already in the coefficient $1/(4m^2c^2)$, whose sum reproduces the exact Dirac fine structure at every level $n\le6$.

**Symbols:** $\tilde\nabla_\Phi$ the gradient with conjugate signs $\varepsilon=(1,-1,-1,-1)$ and $\Box_\Phi=\partial^2/\partial R_t^2+\Delta_\Phi$; on the material sector $Q_t=iq_t^{\prime}$; $D_3=\sum_\imath\vec e_\imath\partial/\partial r_\imath$ the pure part; $\pi_\imath=p_\imath-qA_\imath$ with $q$ the charge; $Ξ$ the scalar potential; $\vec A$ the vector potential; $\Gamma F=-iF\vec e_z$ the chirality with values $\mp1$ on $F_L$ and $F_R$; $\beta F=iF\vec e_x$ the mass grading; $O$ the odd kinetic operator; $\varepsilon$ the kinetic energy $E-mc^2$; $S_1$, $S_2$ the Foldy–Wouthuysen generators; $\mathfrak Z$ the nuclear charge; $j$, $\ell$, $n$ the angular-momentum and principal quantum numbers.

## The Load-Bearing Ideas

### 1. Two equations are not one, and only the one-sided pair is reduced

| | one-sided pair | two-sided form |
|---|---|---|
| equation | $\tilde\nabla_\Phi F_R=mF_L$, $(\tilde\nabla_\Phi)^{\natural}F_L=mF_R$ | $\mathcal NF=(i\partial/\partial r_t^{\prime}+D_3)F-mi\overline F\vec e_z=0$ |
| multiplication | left by both gradients | left by the derivative, right by $\vec e_z$, antilinear bar |
| mass | off-diagonal pairing of the halves | $-mi\overline F\vec e_z$: a conjugation and a direction |
| chirality | the central sign, $\mp1$ | right multiplication by $-i\vec e_z$ |
| use | the formulation and its kinematics | the dictionary, the Cauchy theory, the integral representation |

The pair is linear in the field while the mass term of the two-sided form is antilinear, so they are different operators; the reduction is of the one-sided pair read on the Dirac module $\mathcal S_{\mathrm{rep}}=\mathbb B$, and the two-sided form's non-relativistic reduction is not attempted.

### 2. The Hamiltonian form and its two gradings

The chirality separates the two members of the pair and commutes with every left multiplication, hence with the gradient; the mass grading $\beta F=iF\vec e_x$ squares to the identity, anticommutes with the chirality, $\beta\Gamma=-\Gamma\beta$, and commutes with the gradient, its two values splitting the module into a large and a small part.

The equation of motion is $i\frac{1}{2\pi}c\frac{\partial F}{\partial r_t^{\prime}}=HF$ with $H=\beta mc^2+O+qΞ$ and $OF=c\sum_\imath\vec e_\imath\pi_\imath F\vec e_y=-i\frac{1}{2\pi}c(D_{3,A}F)\vec e_y$ — the mass term is the grading itself times the mass, and the kinetic operator is the pure part of the covariant gradient multiplied on the right by $\vec e_y$. The algebra is $\beta^2=1$, $\beta O=-O\beta$, $\beta qΞ=qΞ\beta$, $O=O^{\dagger}$, $\beta=\beta^{\dagger}$, so $O$ is odd, $qΞ$ even and $H$ Hermitian; the eigenvalues of $H$ at zero potential are $\pm\sqrt{m^2c^4+c^2\vec\pi^2}$, which is the mass shell of the pair. On the two parts the even operator $qΞ$ is the electrostatic energy and $O$ is what couples large and small: $O\tilde\Xi_{\mathrm{evn}}$ is small and $O\tilde\Xi_{\mathrm{odd}}$ is large.

### 3. Problem 1: the elimination, step by step

Factoring out the rest energy, $F=\exp(-i\theta_{\mathrm{rst}})G$ with $\theta_{\mathrm{rst}}=r_t^{\prime}2\pi\nu_m$, the central factor commuting with every operator, leaves $i\frac{1}{2\pi}\partial_{r_t^{\prime}}\tilde\Xi_{\mathrm{evn}}=O\tilde\Xi_{\mathrm{odd}}+qΞ\tilde\Xi_{\mathrm{evn}}$ and $i\frac{1}{2\pi}\partial_{r_t^{\prime}}\tilde\Xi_{\mathrm{odd}}=O\tilde\Xi_{\mathrm{evn}}-2mc^2\tilde\Xi_{\mathrm{odd}}+qΞ\tilde\Xi_{\mathrm{odd}}$.

The $-2mc^2$ is the rest energy already added in, and its presence is what makes the elimination converge: solving exactly, $\tilde\Xi_{\mathrm{odd}}=\frac{1}{i\frac{1}{2\pi}\partial_{r_t^{\prime}}+2mc^2-qΞ}O\tilde\Xi_{\mathrm{evn}}$, the denominator is $2mc^2+\varepsilon-qΞ$ on a field whose temporal eigenvalue is the kinetic energy, so the expansion parameter is $(\varepsilon-qΞ)/(2mc^2)$ — it vanishes at rest and is small exactly in the non-relativistic regime. Removing the phase after the elimination instead of before divides by $i\frac{1}{2\pi}\partial_{r_t^{\prime}}+mc^2$, whose eigenvalue is $E\approx mc^2$ and not $\varepsilon$; the parameter is then of order one and the series does not converge.

Neglecting the other terms gives $\tilde\Xi_{\mathrm{odd}}=\frac{O}{2mc^2}\tilde\Xi_{\mathrm{evn}}+O(c^{-3})$, so the small part is of relative order $v/c$; substituting eliminates it exactly at this order, $i\frac{1}{2\pi}\partial_{r_t^{\prime}}\tilde\Xi_{\mathrm{evn}}=[\frac{O^2}{2mc^2}+qΞ]\tilde\Xi_{\mathrm{evn}}$, with $O^2/(2mc^2)=(\vec\pi^2-\frac{1}{2\pi}q\boldsymbol\sigma\vec B)/2m$ on the large part.

The systematic version uses $S_1=-\frac{i}{2mc^2}\beta O=-\frac{1}{2mc}\sum_\imath\vec e_\imath\pi_\imath(\cdot)\vec e_z=\frac{i}{4\pi\nu_m}(D_{3,A}\cdot)\vec e_z$, the three forms being one after $\beta O=-ic\sum_\imath\vec e_\imath\pi_\imath(\cdot)\vec e_z$ and the product $i\vec e_x\vec e_y=i\vec e_z$. The elementary commutators are $i[S_1,\beta mc^2]=-O$, $i[S_1,O]=\frac{\beta O^2}{mc^2}$ and $[S_1,[S_1,\beta mc^2]]=\frac{\beta O^2}{mc^2}$: the first cancels the odd term, the second contributes $+\frac{\beta O^2}{mc^2}$ and the third $-\frac12$ of the same, giving $+\frac{\beta O^2}{2mc^2}$; the residual odd term $O_1=i[S_1,E]=\frac{q}{4\pi\nu_m}(\vec E\cdot)\vec e_z$ is removed by $S_2=-\frac{i}{2mc^2}\beta O_1$, so to the order at which the first corrections appear $H_1=\beta mc^2+qΞ+\frac{\beta O^2}{2mc^2}+O_1+O(c^{-2})$.

### 4. Problem 2: minimal substitution and $g=2$

Minimal coupling shifts every derivative, $\partial/\partial R_\imath\to\partial/\partial R_\imath-2\pi iqA_\imath$, giving $i\frac{1}{2\pi}c\partial_{r_t^{\prime}}\to i\frac{1}{2\pi}c\partial_{r_t^{\prime}}-qΞ$, $\vec\pi=p-q\vec A$ and $V=qΞ$. With $p=-i\frac{1}{2\pi}\nabla$, $[\pi_i,\pi_j]=i\frac{1}{2\pi}q\epsilon_{\imath\jmath\ell}B_\imath$, that is $\vec\pi\times\vec\pi=i\frac{1}{2\pi}q\vec B$ for $\vec B=\vec\nabla_\Phi\times\vec A$.

The spin term comes out as $-\frac{qc}{4\pi\nu_m}\boldsymbol\sigma\vec B=-\frac{q}{m}\vec S\vec B=-\vec\mu\vec B$, so $\vec\mu=\frac{qc}{4\pi\nu_m}\boldsymbol\sigma=\frac{q}{m}\vec S$ with $\vec S=\frac{1}{4\pi}\boldsymbol\sigma$; comparing with $\vec\mu=g\frac{q}{2m}\vec S$ gives $g=2$ for a structureless spin-$\frac12$ particle. For the electron $q=-e$ and $\vec\mu_e=-\frac{e}{m_e}\vec S=-g\frac{e}{2m_e}\vec S$, whose magnitude at $S_z=\frac{1}{4\pi}$ is one Bohr magneton $\mu_B=ec\frac{1}{4\pi\nu_{m_e}}$; the measured anomalous part $a=(g-2)/2\approx\alpha/2\pi$ is a radiative correction outside the equation treated here. The coefficient $1/2m$ is the whole content of the result: it is produced by the $2mc^2$ in the denominator of the elimination, not put in by hand.

### 5. Problem 3: the next order — Darwin, spin–orbit, kinetic correction

The $c^{-2}$ even terms have two sources: the second-order term $-\frac12[S_1,[S_1,E]]$ of the first transformation gives the Darwin and spin–orbit couplings, and the expansion of the free large-part energy gives the relativistic kinetic correction; the second transformation removes the residual odd term and adds no even term at this order. The algebra gives $-\frac12[S_1,[S_1,E]]=-\frac{q}{8\pi m^2c^2}i(\vec E\times\vec\pi)-\frac{q}{8\,4\pi^2\nu_m^2}\vec\nabla_\Phi\cdot\vec E$, the first term from the antisymmetric part of $\vec e_j\vec e_\imath=-\delta_{j\imath}+\epsilon_{j\imath l}\vec e_l$ and the second from the symmetric part.

Since $\vec\nabla_\Phi\cdot\vec E=-\vec\nabla_\Phi^2V/q$, the second is the Darwin term $\frac{1}{8\,4\pi^2\nu_m^2}\vec\nabla_\Phi^2V=-\frac{q}{8\,4\pi^2\nu_m^2}\vec\nabla_\Phi\cdot\vec E$, Hermitian because $\vec\nabla_\Phi\cdot\vec E$ is a real function of position. Since $\vec\nabla_\Phi V=q\nabla Ξ=-q\vec E$, the first is the spin–orbit term $-\frac{q}{8\pi m^2c^2}\boldsymbol\sigma(\vec E\times\vec\pi)=\frac{1}{8\pi m^2c^2}\frac1r\frac{dV}{dr}\boldsymbol\sigma\vec L$ for central $V$, with $\vec L=\vec r\times p$ — the coefficient $1/(4m^2c^2)$ already contains the Thomas factor of $\frac12$, since a naive Lorentz transformation to the electron's instantaneous rest frame would give twice this value. The relativistic kinetic correction is the next term in the expansion of $\sqrt{m^2c^4+O^2}$.

The decisive check is against the exact spectrum: in a hydrogenic atom with nuclear charge $\mathfrak Z$, $\delta E_{\mathrm{kin}}=-\frac{mc^2(\mathfrak Z\alpha)^4}{2n^3}[\frac{1}{\ell+\frac12}-\frac{3}{4n}]$, $\delta E_{\mathrm{SO}}=\frac{mc^2(\mathfrak Z\alpha)^4}{2n^3}\frac{j(j+1)-\ell(\ell+1)-\frac34}{2\ell(\ell+\frac12)(\ell+1)}$ for $\ell\neq0$, and $\delta E_{\mathrm D}=\frac{mc^2(\mathfrak Z\alpha)^4}{2n^3}$ for $\ell=0$, zero otherwise, against the exact $\delta E_{\mathrm{exact}}=-\frac{m(\mathfrak Z\alpha)^4}{2n^3}[\frac{1}{j+\frac12}-\frac{3}{4n}]$. Evaluated with exact rational arithmetic for every level with $n\le6$ — 36 levels, with $j=\ell\pm\frac12$ and one value at $\ell=0$ — the sum $\delta E_{\mathrm{kin}}+\delta E_{\mathrm{SO}}+\delta E_{\mathrm D}$ equals $\delta E_{\mathrm{exact}}$ in every case, with difference exactly $0$.

### 6. Problems 4 and 5: Hermiticity, the sector, and dimensions

Every term of the reduced Hamiltonian is Hermitian: $\vec\pi^2c/(2mc)$ because $\pi_i^{\dagger}=\pi_i$; $qΞ$ because it multiplies by a real function; $-\frac{qc}{4\pi\nu_m}\boldsymbol\sigma\vec B$ because both factors are Hermitian; $-\frac{(\boldsymbol\sigma\vec\pi)^4}{8m^3c^2}$ as minus a real multiple of a Hermitian square; the Darwin term as multiplication by a real function; and the spin–orbit term, the one whose Hermiticity is not automatic, because $(\vec E\times\vec\pi)_i^{\dagger}=(\vec E\times\vec\pi)_i+i\frac{1}{2\pi}(\vec\nabla_\Phi\times\vec E)_i$, so it is Hermitian if and only if $\vec\nabla_\Phi\times\vec E=0$, which holds for an electrostatic field.

Under the isomorphism a Hermitian $2\times2$ matrix $h_tI_2+\vec h_\Psi\boldsymbol\sigma$ corresponds to $h_te_t+i\vec h_\Psi\in\mathbb{B}_\Psi$, so every term of the reduced two-component Hamiltonian lands in $\mathbb{B}_\Psi$ — this is the precise content of the parent's remark that the spin term is an observable of the informational sector. What does not land there: the right multiplications $\beta mc^2$ (multiplier $i\vec e_x$, Hermitian) and $O$ (multiplier $\vec e_y$, anti-Hermitian), the anti-Hermitian generator $iS_1$, and the real structure $\flat=-{}^{*}$, which maps $\mathbb{B}_\Psi$ to $\mathbb{B}_\Phi$ and fixes $\mathbb{B}_\Phi$. On dimensions, every term is a number, so the only bookkeeping left is two counts: the leading terms carry no extra $\frac{1}{2\pi}$ and are order $v^{0}$, the three corrections are each suppressed by $v^{2}$ and carry the extra mass in the denominator, and the spin term alone carries one power of $\frac{1}{2\pi}$ in its coefficient — which, written with $\vec S=\frac{1}{4\pi}\boldsymbol\sigma$, is $-(q/m)\vec S\vec B$, the classical coupling of a magnetic dipole.

## Five-Sentence Summary

1. The one-sided pair is linear and is the equation reduced, while the two-sided form's antilinear mass term makes it a different operator that is not reduced here.
2. Its Hamiltonian $H=\beta mc^2+O+qΞ$ uses the chirality and mass gradings, with $O$ odd and Hermitian.
3. The Foldy–Wouthuysen elimination, powered by the $2mc^2$ denominator, gives the Pauli Hamiltonian and $g=2$ as the coefficient $1/2m$ it produces.
4. The next order in $1/c$ yields the Darwin term, the spin–orbit coupling with the Thomas factor included, and the relativistic kinetic correction, whose sum matches the exact Dirac fine structure at all 36 levels with $n\le6$.
5. Every term is Hermitian, every term of the reduced Hamiltonian lands in $\mathbb{B}_\Psi$, and the three corrections each carry $c^{-2}$.

## One-Sentence Version

The systematic elimination of the small component from the one-sided biquaternion Dirac pair produces the Pauli Hamiltonian with $g=2$ and, at order $c^{-2}$, the Darwin, spin–orbit and kinetic corrections whose sum reproduces the exact Dirac fine structure at every level $n\le6$.

## What This Simplification Omits

- The detailed operator-side ledger, the full reduction of the $\mathbb{B}_\Psi$ representatives term by term, the SI unit table, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the five-row one-sided/two-sided table and the reason only the pair is reduced; both gradings with their algebra; the Hamiltonian with $O$ and its two-sided form; the Hermiticity and eigenvalue statements; the large/small reading; the rest-energy factor and the convergence parameter with the wrong-order contrast; the leading elimination with $O(c^{-3})$ and the $O^2$ expansion; the $S_1$ generator in three forms; the three commutators and the $H_1$ result; the $O_1$ and $S_2$ step; minimal coupling with the shifted derivative; the momentum commutator and $\vec\pi\times\vec\pi$; the spin term, $g=2$ and the electron moment with the Bohr magneton; the anomalous-moment qualification; the two sources of the $c^{-2}$ terms; the explicit $-\frac12[S_1,[S_1,E]]$ split with both algebraic origins; the Darwin term and its Hermiticity; the spin–orbit term with the Thomas factor; the three fine-structure shifts and the exact Dirac shift; the 36-level exact-rational check with difference exactly $0$; the term-by-term Hermiticity with the curl condition; the $\mathbb{B}_\Psi$ correspondence and the three non-landing classes; and the dimensional pattern with $c^{-2}$ and the single $\frac{1}{2\pi}$.
