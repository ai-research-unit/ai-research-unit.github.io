# __Excitation, Mode Function, and the Informational Sector (simplified)__

----> <a href="../articles_physics/excitation-mode-function-and-the-informational-sector.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** "An excitation and its state" packs three different objects with three different algebraic homes — the mode function is a definite solution living in the spinor module, the excitation operator is a sum of one element of each sector and hence in neither, and the occupation state is in $\mathbb B_\Psi$ only as a density matrix and only for exactly one fermionic mode, where the dimension count closes.

**Symbols:** $\mathbb B\cong M_2(\mathbb C)$ with units $e_t=1,\vec e_x,\vec e_y,\vec e_z$; $\mathbb B_\Psi$ the Hermitian (informational) sector and $\mathbb B_\Phi$ the anti-Hermitian (material) one, each of real dimension four; $a_{\mathrm{fop},r}(\vec p)$ and $a_{\mathrm{fop},r}^{\dagger}(\vec p)$ annihilation and creation operators; $w^{(r)}(\vec p)$ and $v^{(r)}(\vec p)$ positive- and negative-frequency spinors; $\theta_{\mathrm{pwp}}$ the plane-wave angle; $N$ the occupation-number operator; $\vec\Pi_{\mathrm{nil},x},\vec\Pi_{\mathrm{nil},y}$ the nilpotent ladder matrix units with $\vec\Pi_{\mathrm{nil},x}=\frac12(i\vec e_x-\vec e_y)$, $\vec\Pi_{\mathrm{nil},y}=\frac12(i\vec e_x+\vec e_y)$; $\tilde\Pi_{\mathrm{id},\pm}=\frac12(e_t\pm i\vec e_z)$; $\tilde\varpi_\Psi=\frac12(e_t+i\vec s_\Psi)$ a density matrix with $\vec s_\Psi\in\mathbb R^{3}$; $\operatorname{Sc}$ the scalar part; $\langle\cdot\rangle_\natural$ the biquaternion norm.

## The Load-Bearing Ideas

### 1. A mode function is a definite solution, and carries no occupation

The Dirac field expands on the spinor module as $\tilde\Xi_{\mathrm{fop}}(x)=\int\frac{d^{3}p}{h^{3}}A_{\vec p}\sum_{r=1}^{2}[a_{\mathrm{fop},r}(\vec p)w^{(r)}(\vec p)e^{-i\theta_{\mathrm{pwp}}}+b_{\mathrm{fop},r}^{\dagger}(\vec p)v^{(r)}(\vec p)e^{+i\theta_{\mathrm{pwp}}}]$ with $A_{\vec p}^{2}=\frac{hc}{4\pi E_{\vec p}}$, a length, the mode amplitude being named through its square because a root of the mode energy is a half power of the base units; each term is a mode function, three labels specifying one completely. "Definite" means a single element of the solution space, not the general superposition which is the integral over all modes. A mode function carries no occupation number: a single one is consistent with the vacuum, with one quantum, with two quanta for a boson, and with any superposition, and $a_{\mathrm{fop},r}(\vec p)$ is precisely the datum the mode function does not contain. Maxwell is structurally the same and algebraically simpler: the one-particle space at fixed momentum is two real polarization dimensions, identified with the plane in $\mathrm{Vect}(\mathbb B_\Phi)$ orthogonal to the propagation direction.

### 2. An excitation is an occupation

$\lvert1_{\vec p,r}\rangle=a_{\mathrm{fop},r}^{\dagger}(\vec p)\lvert0\rangle$, and $N=\sum_r\int\frac{d^{3}p}{h^{3}}a_{\mathrm{fop},r}^{\dagger}(\vec p)a_{\mathrm{fop},r}(\vec p)$ counts quanta with $[N,a_{\mathrm{fop},r}^{\dagger}]=+a_{\mathrm{fop},r}^{\dagger}$ and $[N,a_{\mathrm{fop},r}]=-a_{\mathrm{fop},r}$; the excitation is not a solution of the wave equation and its defining datum is the integer eigenvalue of $N$. For one fermionic mode this reduces to the finite-dimensional algebra, since $\mathbb B\cong M_2(\mathbb C)$ is exactly that mode's operator algebra: $\vec\Pi_{\mathrm{nil},x}$ and $\vec\Pi_{\mathrm{nil},y}$ satisfy $\{\vec\Pi_{\mathrm{nil},x},\vec\Pi_{\mathrm{nil},y}\}=e_t$ and are nilpotent, and the occupation-number operator is $\tilde\Pi_{\mathrm{id},-}=\vec\Pi_{\mathrm{nil},y}\vec\Pi_{\mathrm{nil},x}=\frac12(e_t-i\vec e_z)$ with vacuum complement $\tilde\Pi_{\mathrm{id},+}=\vec\Pi_{\mathrm{nil},x}\vec\Pi_{\mathrm{nil},y}=\frac12(e_t+i\vec e_z)$. The excitation operator is not Hermitian: $\vec\Pi_{\mathrm{nil},y}=\vec\Pi_{\mathrm{nil},x}^{*}\neq\vec\Pi_{\mathrm{nil},x}$ and $\vec\Pi_{\mathrm{nil},y}\neq-\vec\Pi_{\mathrm{nil},x}$.

### 3. Three objects, three homes

The mode function is a definite solution $w^{(r)}(\vec p)e^{-i\theta_{\mathrm{pwp}}}$, whose home is the spinor module $\mathbb B\tilde\Pi_{\mathrm{id},+}$ for Dirac and $\mathrm{Vect}(\mathbb B_\Phi)$ for Maxwell polarization. The excitation operator $\vec\Pi_{\mathrm{nil},y}$ (or $a_{\mathrm{fop},r}^{\dagger}$) is in neither sector: splitting $\vec\Pi_{\mathrm{nil},x}=\frac12i\vec e_x+(-\frac12\vec e_y)$ and $\vec\Pi_{\mathrm{nil},y}=\frac12i\vec e_x+\frac12\vec e_y$, the first term of each is in $\mathbb B_\Psi$ and the second in $\mathbb B_\Phi$ — not a defect but the statement that raising and lowering are not observables. The occupation state is the careful case: the state vector $\lvert\tilde\Xi\rangle=\alpha\lvert0\rangle+\beta\lvert1\rangle$ is an element of the two-dimensional occupation Hilbert space $S\cong\mathbb C^{2}$, not of the algebra; it is the density matrix $\tilde\varpi_\Psi=\frac12(e_t+i\vec s_\Psi)$ with $\lvert\vec s_\Psi\rvert\le1$ and the occupation-number observable that are elements of $\mathbb B_\Psi$. So "the informational sector carries the state" means it carries the state as a density matrix, not as a vector, and it carries the occupation-number observable, not the ladder operators.

### 4. The assertions verified, and in what sense $\mathbb B_\Psi$ is a Hilbert space

A1: $\tilde\Pi_{\mathrm{id},-}^{*}=\frac12(e_t+(-i\vec e_z)^{*})=\frac12(e_t-i\vec e_z)=\tilde\Pi_{\mathrm{id},-}$, so it is in $\mathbb B_\Psi$; A2: the complement $\tilde\Pi_{\mathrm{id},+}$ likewise, and more generally $\frac12(e_t+i\vec u)$ is Hermitian and idempotent; A3: for $\tilde\varpi_\Psi$ one has $\tilde\varpi_\Psi^{2}-\tilde\varpi_\Psi=\frac14(\lvert\vec s_\Psi\rvert^{2}-1)e_t$, $2\operatorname{Sc}(\tilde\varpi_\Psi)=1$, $\tilde\varpi_\Psi^{*}=\tilde\varpi_\Psi$, with eigenvalues $\eta_\pm=\frac12(1\pm\lvert\vec s_\Psi\rvert)$, so positivity is exactly $\lvert\vec s_\Psi\rvert\le1$ and the set is the Bloch ball, a three-dimensional subset of the four-dimensional real $\mathbb B_\Psi$; A4: the ladder operators are in neither sector; A5: the canonical relation holds once, in fermionic form, $\{\vec\Pi_{\mathrm{nil},x},\vec\Pi_{\mathrm{nil},y}\}=\tilde\Pi_{\mathrm{id},+}+\tilde\Pi_{\mathrm{id},-}=e_t$. $\mathbb B_\Psi$ is not a complex vector space ($i\mathbb B_\Psi=\mathbb B_\Phi$), not closed under multiplication ($(i\vec e_x)(i\vec e_y)=-\vec e_z\in\mathbb B_\Phi$), and not a Hilbert space under the biquaternion norm, which restricts to $h_t^{2}-\lvert\vec h_\Psi\rvert^{2}$, of inertia $(1,3)$, indefinite and vanishing on the cone $h_t^{2}=\lvert\vec h_\Psi\rvert^{2}$. It is a four-dimensional real Hilbert space under the Hilbert–Schmidt pairing, since $2\operatorname{Sc}(i\vec e_\imath i\vec e_\jmath)=2\delta_{\imath\jmath}$ and $2\operatorname{Sc}(e_t i\vec e_\imath)=0$. These assertions are about one mode only: the ladder units and Peirce idempotents are attached to a single pair of orthogonal idempotents.

### 5. The degree count closes for exactly one fermionic mode

Dimensions over $\mathbb R$ except where marked:

| Object | Dimension | Home |
| --- | --- | --- |
| $\mathbb B_\Psi$ (Hermitian elements) | $4$ | the sector |
| $\mathbb B_\Phi$ (anti-Hermitian elements) | $4$ | the sector |
| Spinor module $\mathbb B\tilde\Pi_{\mathrm{id},+}$ (Dirac, fixed $\vec p$) | $4$ | module |
| $\mathbb B\tilde\Pi_{\mathrm{id},+}\cap\mathbb B_\Psi$ | $1$ (the ray $\mathbb R\tilde\Pi_{\mathrm{id},+}$) | overlap |
| Occupation space, one fermionic mode | $4$ | module $\cong\mathbb C^{2}$ |
| Occupation space, one bosonic mode | $\infty$ | $\ell^{2}(\mathbb N)$ |
| Hermitian operators on one fermionic mode | $4$ | $\mathbb B_\Psi$ |
| Density matrices of one fermionic mode | $3$ | Bloch ball $\subset\mathbb B_\Psi$ |
| Occupation space, two fermionic modes | $8$ | $\mathbb C^{4}$ |
| Hermitian operators on two fermionic modes | $16$ | $\operatorname{Herm}(4,\mathbb C)\not\subset\mathbb B$ |

The count closes for exactly one fermionic mode: its operator space has four real dimensions and is $\mathbb B_\Psi$ under the fixed isomorphism $\mathsf M_2$; two modes give $\mathbb C^{4}$ of real dimension eight and Hermitian operators of dimension sixteen, which the four-dimensional sector cannot contain; one bosonic mode is infinite-dimensional, so no finite-dimensional sector carries it; and a global field state is a density matrix on Fock space, not an element of $\mathbb B$. The mismatch is a real finding that bounds the sector hypothesis rather than contradicting it. Not claimed: the mode function is not in $\mathbb B_\Psi$ — the solution space meets the sector in the single real ray $\mathbb B\tilde\Pi_{\mathrm{id},+}\cap\mathbb B_\Psi=\mathbb R\tilde\Pi_{\mathrm{id},+}$, checked on real, imaginary and generic complex spinors, so away from the idempotent a definite solution is not Hermitian; the count does not extend the home to a second mode, a boson or a field; and the identification of the occupation and phase axes in the two-level truncation is offered as interpretation, not result.

## Five-Sentence Summary

1. A mode function is one definite solution of the free equation, labelled by momentum, spin and frequency sign, and carries no occupation number.
2. An excitation is an occupation, counted by $N$, and for one fermionic mode its algebra is $\mathbb B\cong M_2(\mathbb C)$ with $\tilde\Pi_{\mathrm{id},-}=\frac12(e_t-i\vec e_z)$.
3. The three objects have three homes: the spinor module, neither sector, and $\mathbb B_\Psi$ for the density matrix and occupation observable.
4. $\mathbb B_\Psi$ is a four-dimensional real Hilbert space under the trace pairing, not a complex space, not a subalgebra, and indefinite under the biquaternion norm of inertia $(1,3)$.
5. The dimension count closes for exactly one fermionic mode, fails at two modes and at one boson, and the solution space meets the sector only in the ray $\mathbb R\tilde\Pi_{\mathrm{id},+}$.

## One-Sentence Version

A mode function, an excitation operator and an occupation state are three different objects, and only the last two have algebraic homes — the density matrix and occupation observable in the four-dimensional real sector $\mathbb B_\Psi$, the operator in neither sector — and only for exactly one fermionic mode.

## What This Simplification Omits

- The introduction's framing; the parent articles' derivations of the field expansion and the ladder units; the Maxwell polarization details; the summary-of-notation and further-reading lists.

Kept: the claim; the symbol list; the mode function and its lack of occupation; the excitation and its non-Hermitian operator; the three homes; the five assertions and the Hilbert-space qualifications; and the degree table with the closing statement and the mode-function overlap.
