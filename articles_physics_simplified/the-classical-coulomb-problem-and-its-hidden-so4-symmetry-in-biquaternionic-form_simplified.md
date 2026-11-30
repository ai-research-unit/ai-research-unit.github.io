# __The Classical Coulomb Problem and Its Hidden SO(4) Symmetry in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-classical-coulomb-problem-and-its-hidden-so4-symmetry-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Coulomb problem is the Kepler problem with $\kappa=-ϙ_1ϙ_2/(4\pi\epsilon_0)$, and its two conserved vectors $\vec L$ and $\vec A$ close under the Poisson bracket into an algebra that is $\mathrm{SO}(4)\cong\mathrm{SU}(2)\oplus\mathrm{SU}(2)$ for $E<0$, $\mathrm{E}(3)$ at $E=0$ and $\mathrm{SO}(3,1)$ for $E>0$ — which is the classical origin of the $n^{2}$ degeneracy, though the algebra $\mathbb B$ itself holds only an $\mathrm{SO}(3,1)$, not the $\mathrm{SO}(4)$.

**Symbols:** $ϙ_1,ϙ_2$ the charges, $\epsilon_0$ the permittivity, $r$ separation, $\vec u_r$ the unit radial vector, $V$ potential, $\vec F$ force; $\kappa=-ϙ_1ϙ_2/(4\pi\epsilon_0)$ the coupling, $m$ the reduced mass; $\vec r,\vec p$ position and momentum, $\vec L=\vec r\times\vec p$ angular momentum, $\vec A$ the Runge–Lenz vector, $\vec D$ its rescaling, $\vec S_{\pm,\mathrm{tot}}$ the balanced generators; $H$ the Hamiltonian, $E$ energy, $L=\lvert\vec L\rvert$; $V_{\mathrm{eff}}$ the effective potential, $p$ semi-latus rectum, $e$ eccentricity, $a$ semi-major axis, $\theta$ the polar angle; $v_\infty$ asymptotic speed, $b$ impact parameter, $\Theta$ deflection angle, $\sigma$ cross section, $\Omega$ solid angle; $h$ the action quantum, $n$ the principal quantum number, $s$ the representation label; $\mathbb B$ the biquaternion algebra, $\mathbb B_\Phi,\mathbb B_\Psi$ its material and informational sectors.

## The Load-Bearing Ideas

### 1. The force, the parameter, and the two orbit types

For a light charge $ϙ_1$ in the field of a fixed heavy $ϙ_2$: $V(r)=\frac{ϙ_1ϙ_2}{4\pi\epsilon_0}\frac1r$ and $\vec F=\frac{ϙ_1ϙ_2}{4\pi\epsilon_0}\frac{\vec u_r}{r^{2}}$; writing $\kappa=-ϙ_1ϙ_2/(4\pi\epsilon_0)$ gives the Kepler form $\vec F=-\kappa\vec u_r/r^{2}$, attractive ($\kappa>0$) for opposite charges. The two-body problem reduces to one body with $m$ the reduced mass, exactly as in the gravitational case. The effective potential is $V_{\mathrm{eff}}(r)=-\frac\kappa r+\frac{L^{2}}{2mr^{2}}$; for $\kappa>0$ bound orbits are ellipses $r(\theta)=\frac{p}{1+e\cos(\theta-\theta_0)}$ with $p=\frac{L^{2}}{m\kappa}$, $e=\sqrt{1+\frac{2EL^{2}}{m\kappa^{2}}}$ and $a=-\kappa/(2E)$, while $E\geq0$ gives a parabola or hyperbola; for $\kappa<0$ the effective potential decreases monotonically and every orbit is unbound. The particle is structureless — charge and mass, no intrinsic magnetism — and the Runge–Lenz vector is not an internal vector: it is a function of the orbital variables $(\vec r,\vec p)$. The repulsive orbit gives Rutherford scattering, $\tan\frac\Theta2=\frac{\lvert\kappa\rvert}{mv_\infty^{2}b}$ and $\frac{d\sigma}{d\Omega}=\left(\frac{\lvert\kappa\rvert}{2mv_\infty^{2}}\right)^{2}\frac{1}{\sin^{4}(\Theta/2)}=\left(\frac{\lvert ϙ_1ϙ_2\rvert}{16\pi\epsilon_0E}\right)^{2}\frac{1}{\sin^{4}(\Theta/2)}$, whose agreement with experiment established the nuclear model, using only the classical orbit.

### 2. Six conserved quantities, five independent

The centrality conserves $\vec L=\vec r\times\vec p=\frac12[\vec r,\vec p]$, $\{L_{\mathrm{orb},i},H\}=0$ with $H=p^{2}/(2m)-\kappa/r$. The inverse square conserves additionally $\vec A=\vec p\times\vec L-m\kappa\vec u_r$, $\{A_i,H\}=0$, with $\vec A\cdot\vec L=0$, $\lvert\vec A\rvert=m\lvert\kappa\rvert e$ and $\lvert\vec A\rvert^{2}=m^{2}\kappa^{2}+2mEL^{2}$; its meaning is that the apsidal line is fixed, the vector pointing from the force centre to perihelion. The six are not independent on the four-dimensional bound phase space: the constraints are $\vec L\cdot\vec A=0$ and $\lvert\vec A\rvert^{2}=m^{2}\kappa^{2}+2mEL^{2}$, the second a relation among squares on a fixed energy shell, leaving five independent conserved quantities for the three-dimensional bound problem.

### 3. The brackets, and one algebra per sign of the energy

The brackets close: $\{L_{\mathrm{orb},i},L_{\mathrm{orb},j}\}=\epsilon_{\imath\jmath\ell}L_{\mathrm{orb},k}$, $\{L_{\mathrm{orb},i},A_j\}=\epsilon_{\imath\jmath\ell}A_{\imath}$, and $\{A_i,A_j\}$ proportional to $\epsilon_{\imath\jmath\ell}L_{\mathrm{orb},k}$ with a coefficient depending on $E$ — which is why the algebra differs by sign of energy.

| Energy | Rescaled vector | Algebra | Group |
| --- | --- | --- | --- |
| $E<0$ | $\vec D=\vec A/\sqrt{-2mE}$ | $\{D,D\}=\epsilon L$, $\{L,D\}=\epsilon D$ | $\mathrm{SO}(4)\cong\mathrm{SU}(2)\oplus\mathrm{SU}(2)$ |
| $E=0$ | $\vec D=\vec A$ | $\{D,D\}=0$, $\{L,D\}=\epsilon D$ | $\mathrm{E}(3)$ |
| $E>0$ | $\vec D=\vec A/\sqrt{2mE}$ | $\{D,D\}=-\epsilon L$, $\{L,D\}=\epsilon D$ | $\mathrm{SO}(3,1)$ |

In the bound case the generators $\vec S_{\pm,\mathrm{tot}}=\frac12(\vec L\pm\vec D)$ each satisfy the angular-momentum algebra, giving $\mathrm{SO}(4)\cong\mathrm{SU}(2)\oplus\mathrm{SU}(2)$, with equal Casimirs $(\vec S_{\pm,\mathrm{tot}})^{2}=\frac14(L^{2}+D^{2})=\frac{m\kappa^{2}}{8\lvert E\rvert}$; at a representative bound point both evaluate to $0.27982080$. For $E>0$ the sign flip gives $\mathrm{SO}(3,1)$, the Lorentz group in three space dimensions, with Casimirs $\vec L\cdot\vec D$ and $L^{2}-D^{2}$ and infinite-dimensional representations; at $E=0$ the third bracket vanishes and the group is $\mathrm{E}(3)$.

### 4. The classical origin of the degeneracy

$\mathrm{SO}(4)$ has double cover $\mathrm{SU}(2)\times\mathrm{SU}(2)$ and irreducible representations $\mathcal D^{s}\otimes\mathcal D^{s}$, of dimension $(2s+1)^{2}$: the degeneracy is a perfect square, whose label is $2s+1$. The Casimir fixes $s$ through $(\vec S_{\pm,\mathrm{tot}})^{2}=\frac{m\kappa^{2}}{8\lvert E\rvert}$, so specifying $E$ specifies $s$; quantized, $2s+1=n$ and $\dim=n^{2}$, and inverting the Casimir relation recovers the Balmer formula $E_n=-m\kappa^{2}/(2\frac{h^{2}}{4\pi^{2}}n^{2})$, which is how Pauli obtained the spectrum in 1926 from the commutation relations. What is answered: the square form is a balanced $\mathrm{SO}(4)$ representation generated by $\vec L$ and $\vec A$. What remains open: $\vec L$ and $\vec A$ are functions on phase space, not elements of $\mathbb B$, and $\mathrm{SO}(4)$ is six-dimensional, whereas $\mathbb B$ has real dimension eight and its largest compact subalgebra is the four-dimensional material sector containing the $\mathrm{SU}(2)$ of rotations — its scalar-free six-dimensional part is $\mathrm{SO}(3,1)\cong\mathrm{SL}(2,\mathbb C)$, spanned by $\vec e_\imath/2$ and the boosts $i\vec e_\imath/2$, with $[\frac{\vec e_\imath}{2},\frac{\vec e_\jmath}{2}]=\epsilon_{\imath\jmath k}\frac{\vec e_\imath}{2}$, $[\frac{\vec e_\imath}{2},\frac{i\vec e_\jmath}{2}]=\epsilon_{\imath\jmath k}\frac{i\vec e_\imath}{2}$ and $[\frac{i\vec e_\imath}{2},\frac{i\vec e_\jmath}{2}]=-\epsilon_{\imath\jmath k}\frac{\vec e_\imath}{2}$: the split real form of the complexification whose compact real form is $\mathrm{SO}(4)$.

### 5. What the algebra holds and does not hold

It holds the real three-space (all four vectors lie in $\mathrm{span}\{\vec e_x,\vec e_y,\vec e_z\}\subset\mathbb B_\Phi$), the rotation group acting by $\tilde u(\cdot)\tilde u^{*}$, the central scalars (energy, potential, coupling, the Casimir $m\kappa^{2}/(8\lvert E\rvert)$), and the six-dimensional Lorentz algebra. A six-dimensional rotation algebra does arise from the algebra on itself: left and right multiplication by unit real quaternions are isometries of $\mathbb H\cong\mathbb R^{4}$, and under them $\mathbb B$ is a single balanced representation, the two Casimirs equal because the three left maps sum to $-3$ times the identity, as do the three right maps. It does not hold the reciprocal length — $\vec u_r=\vec r/\lvert\vec r\rvert$ needs $\lvert\vec r\rvert^{-1}$, not a polynomial, and normalization is nonlinear; nor the phase space, since the functions on $(\vec r,\vec p)$ form an infinite-dimensional space the finite algebra does not act on; nor a compact six-dimensional algebra.

## What the Article Does Not Claim

It does not claim the Coulomb problem has intrinsic magnetism: the particle is structureless, and $\vec A$ is not an internal vector but a function of $(\vec r,\vec p)$. It does not claim the six conserved quantities are independent: two constraints leave five. It does not claim one algebra for all energies: the third bracket's coefficient changes sign, giving $\mathrm{SO}(4)$, $\mathrm{E}(3)$ or $\mathrm{SO}(3,1)$. It does not claim the biquaternion algebra accounts for the $n^{2}$ degeneracy: it holds $\mathrm{SO}(3,1)$, not $\mathrm{SO}(4)$, and the generators live on phase space. It does not claim the algebra implements normalization or acts on phase space. It does not use spin, magnetic moment or any quantum state in the Rutherford cross section.

## Five-Sentence Summary

1. The Coulomb force is the Kepler force with $\kappa=-ϙ_1ϙ_2/(4\pi\epsilon_0)$, giving elliptic, parabolic or hyperbolic orbits, and Rutherford scattering in the repulsive case.
2. Angular momentum and the Runge–Lenz vector give six conserved quantities, five independent on the bound phase space.
3. Their Poisson brackets close, with an energy-dependent coefficient that yields $\mathrm{SO}(4)$ for bound, $\mathrm{E}(3)$ at threshold and $\mathrm{SO}(3,1)$ for unbound motion.
4. In the bound case the balanced generators have equal Casimirs $m\kappa^{2}/(8\lvert E\rvert)$ and representations of dimension $(2s+1)^{2}$, whence $n^{2}$.
5. This answers the degeneracy's square form, but the algebra $\mathbb B$ holds only the $\mathrm{SO}(3,1)$ of its scalar-free part, not $\mathrm{SO}(4)$.

## One-Sentence Version

The Coulomb problem's conserved angular momentum and Runge–Lenz vector close into $\mathrm{SO}(4)$ for bound orbits — whose balanced representations of dimension $(2s+1)^{2}$ explain the $n^{2}$ degeneracy — while the biquaternion algebra itself contains only the $\mathrm{SO}(3,1)$ of its scalar-free part.

## What This Simplification Omits

- The full Rutherford cross-section derivation; the independence counting in detail; the numerical-check paragraph; the balanced-representation geometry; the Pauli and gamma legacy section; the notation table and further reading.

Kept: the claim; the symbol list; the force, parameter and orbit types; the six quantities and constraints; the three brackets, the table and the Casimirs with $0.27982080$; the degeneracy argument and Balmer formula; the algebra's contents and exclusions, including the $\mathrm{SO}(3,1)$ commutators; every non-claim.
