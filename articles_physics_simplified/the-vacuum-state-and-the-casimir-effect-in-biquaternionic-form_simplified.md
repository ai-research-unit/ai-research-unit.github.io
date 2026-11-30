# __The Vacuum State and the Casimir Effect in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-vacuum-state-and-the-casimir-effect-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The one-mode vacuum is native to the algebra — it is the idempotent $\tilde\Pi_{\mathrm{id},+}=\frac12(e_t+i\vec e_z)$ of the informational sector $\mathbb{B}_\Psi$, with expectation $\langle\tilde H_\Psi\rangle_0=2\operatorname{Sc}(\tilde\Pi_{\mathrm{id},+}\tilde H_\Psi^{*})$ — while the field vacuum is not, the zero-point energy is a central scalar whose coefficient $\sum_r\sigma_{\mathrm{met},r}=2$ is the two physical transverse polarisations, and the parallel-plate sum gives $E_{\mathrm{EM}}/A=-\frac{\pi^{2}hc}{1440\pi a^{3}}$ and an attractive $F_{\mathrm{EM}}/A=-\frac{\pi^{2}hc}{480\pi a^{4}}$.

**Symbols:** $\mathbb B$, $\mathbb B_\Psi$ the informational (Hermitian) sector, $\mathbb B_\Phi$ the material sector, $\mathbb B_C$ the centre; $|0\rangle$ the vacuum, $\mathcal F=\bigoplus_{n\ge0}(\mathcal H_1^{\otimes n})_\pm$ the Fock space over the one-particle space $\mathcal H_1$; $a_{\mathrm{fop},r},a^{\dagger}_{\mathrm{fop},r}$ mode operators, $\sigma_{\mathrm{met},r}$ the metric signature of polarization $r$; $\tilde\Pi_{\mathrm{id},\pm}$ the complementary idempotents, $\vec\Pi_{\mathrm{nil},x},\vec\Pi_{\mathrm{nil},y}$ the nilpotent pair; $\operatorname{Sc}$ scalar part, $\tilde H_\Psi$ the Hamiltonian; $h$ the action quantum, $c$ the speed of light, $f_{\mathrm{frq},k}$ the frequency, $\omega$ the angular frequency, $A_{\mathrm{mode},m}^{2}=\frac{c}{2\omega}$; $\Lambda$ the cutoff, $V$ the volume, $A$ the plate area, $a$ the plate separation; $k_3=n\pi/a$ the longitudinal wave number, $\vec\nu_\perp$ the transverse one; $\epsilon$ permittivity, $\mu$ permeability.

## The Load-Bearing Ideas

### 1. The one-mode vacuum is native; the field vacuum is not

For a single fermionic mode the algebra contains the whole ladder: with $\vec\Pi_{\mathrm{nil},x}=\frac12(i\vec e_x-\vec e_y)$ and $\vec\Pi_{\mathrm{nil},y}=\frac12(i\vec e_x+\vec e_y)$ satisfying $\{\vec\Pi_{\mathrm{nil},x},\vec\Pi_{\mathrm{nil},y}\}=e_t$, the number operator is the idempotent $\tilde\Pi_{\mathrm{id},-}=\vec\Pi_{\mathrm{nil},y}\vec\Pi_{\mathrm{nil},x}=\frac12(e_t-i\vec e_z)\in\mathbb B_\Psi$, so the vacuum idempotent is the complementary one, $|0\rangle\langle0|=e_t-\tilde\Pi_{\mathrm{id},-}=\frac12(e_t+i\vec e_z)=\tilde\Pi_{\mathrm{id},+}$. Here $i\vec e_z$ is a root of $+1$ and the two idempotents are its pair; the expectation is the Born rule specialized, $\langle\tilde H_\Psi\rangle_0=2\operatorname{Sc}(|0\rangle_*\langle0|\tilde H_\Psi)=2\operatorname{Sc}(\tilde\Pi_{\mathrm{id},+}\tilde H_\Psi)$, and this is the one place where the framework's vacuum is genuinely algebraic rather than transcribed. The field vacuum is not: it is the $n=0$ term of a Fock space built from a module, that Fock space is not a subalgebra, and "the biquaternion vacuum" is not a biquaternion.

### 2. The zero-point energy, and why its coefficient is two

The covariant expansion carries four polarisations with metric $\sigma_{\mathrm{met}}=(-1,+1,+1,+1)$, and reordering the modes gives, per mode, the contribution $\sum_r\sigma_{\mathrm{met},r}\frac12hf_{\mathrm{frq},k}$, where $\sum_r\sigma_{\mathrm{met},r}=-1+1+1+1=2$. So the constant is that of two transverse modes, and $E_0=2V\int\mathrm{d}^{3}\nu_\Phi\frac12\frac{h}{2\pi}c|2\pi\vec\nu_\Phi|\to\frac{hc\Lambda^{4}}{16\pi\pi^{2}}V$: quartically divergent and proportional to the volume — the biquaternion transcription of the standard free-space density for two polarisations. For the two fermion branches the Dirichlet comparison is $E_{\mathrm D,0}=-2V\int\frac{\mathrm{d}^{3}p}{h^{3}}E_{\vec p}$, also quartically divergent; the sign difference is the standard one and is not removed by the framework. The zero-point energy is a central scalar — a real multiple of $e_t$, an element of the centre $\mathbb B_C$ — so a constant one is unobservable, which is why the Casimir effect, where the constant is made to vary, is the right place to look for it.

### 3. The plates, and the divergent sum

Two perfectly conducting parallel plates of area $A$ separated by $a$ along $\vec e_z$ impose $E_\parallel=0$; between them $k_3=n\pi/a$ and $\vec\nu_\perp$ is continuous, and the modes split into $\mathrm{TE}_n$ and $\mathrm{TM}_n$ for $n=1,2,\dots$, one polarisation each, plus the single $n=0$ TEM mode, all with frequency $\omega=c\sqrt{\vec\nu_\perp^{2}+(\pi n/a)^{2}}$. The bare sum $\frac{E(a)}{A}=\frac{hc}{4\pi}\int\frac{\mathrm{d}^{2}k_\perp}{(2\pi)^{2}}[2\sum_{n=1}^{\infty}\sqrt{\vec\nu_\perp^{2}+(\pi n/a)^{2}}+|\vec\nu_\perp|]$ diverges quartically, and the physical energy is the change the plates produce, a difference of two separately divergent terms that must be defined by a regularisation. Euler–Maclaurin does not close the problem by itself: for $g(x)=\sqrt{\vec\nu_\perp^{2}+(\pi x/a)^{2}}$, which is even and linearly growing, the finite part it produces is not the physical one. Two routes then agree — the spectral zeta function and the heat kernel with its modular relation — and both give the Dirichlet-scalar energy for one massless degree of freedom, $-\frac{\pi^{2}hc}{2880\pi a^{3}}$.

### 4. The factor of two, and the force

| route to the factor two | what it says |
| --- | --- |
| mode count | the factor $2$ multiplying $\sum_{n\ge1}$ is the TE and TM families, one polarisation each, both with $n\ge1$; only the TEM mode is left over |
| indefinite metric | $\sum_r\sigma_{\mathrm{met},r}=-1+1+1+1=2$ |
| algebra | the four covariant polarisation directions are the four directions $\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$, and the two transverse ones are the plane orthogonal to $\vec u_\Phi$ in $\operatorname{Vect}(\mathbb B_\Phi)$, reproducing the biquaternion norm |

So $\frac{E_{\mathrm{EM}}}{A}=2(-\frac{\pi^{2}hc}{2880\pi a^{3}})=-\frac{\pi^{2}hc}{1440\pi a^{3}}$, and with the sign convention $\frac{F}{A}=-\frac{\partial}{\partial a}\frac{E(a)}{A}$, a negative force pulls the plates together, so $\frac{F_{\mathrm{EM}}}{A}=-\frac{\partial}{\partial a}(-\frac{\pi^{2}hc}{1440\pi a^{3}})=-\frac{\pi^{2}hc}{480\pi a^{4}}<0$ — attractive. The sign chain is worth stating: $E$ is negative and increases towards zero with $a$, so its derivative is positive and the force is negative. The second route reaches the same force from the heat kernel, where the Casimir part of the exact difference scales as $a^{-3}$, so $\frac{F_{\mathrm{EM}}}{A}=\frac{3}{a}(-\frac{\pi^{2}hc}{1440\pi a^{3}})=-\frac{\pi^{2}hc}{480\pi a^{4}}$, using only that scaling and no differentiation of the zeta result. Both routes were recomputed symbolically, and the one-dimensional case gives the same structure.

### 5. What is native and what is imported

Native: the one-mode vacuum and its expectation values, the fermion parity $(-1)^{F}=i\vec e_z$, the zero-point energy as a central scalar (native as an interpretation), the two physical transverse polarisations as the $\vec u_\Phi$-orthogonal plane in $\operatorname{Vect}(\mathbb B_\Phi)$, the indefinite metric $(-1,+1,+1,+1)$ as the biquaternion norm, and the factor of two. Imported: the photon Fock vacuum, because there is no bosonic ladder in $\mathbb B$; the field mode algebra and Fock space; the conducting plates and their boundary conditions, since no native description of a boundary exists; the removal of the timelike and longitudinal states, which needs a subsidiary condition and no algebraic principle; and the regularisation, since the algebra selects none. The numerical Casimir coefficient is standard: reproduced, not derived from $\mathbb B$. The one structural feature bearing on boundaries is the local complex structure, since $c=1/\sqrt{\epsilon\mu}$; it suggests but does not establish a genuinely biquaternionic route to the finite-temperature and dielectric Casimir effect of Lifshitz.

## Five-Sentence Summary

1. For one fermionic mode the vacuum is an idempotent of the informational sector with the Born-rule expectation $2\operatorname{Sc}(\tilde\Pi_{\mathrm{id},+}\tilde H_\Psi)$, but for a field it is a state in an imported module.
2. The zero-point energy is a central scalar whose coefficient $\sum_r\sigma_{\mathrm{met},r}=2$ makes it the energy of two transverse modes, quartically divergent and proportional to volume.
3. Between conducting plates the bare mode sum diverges quartically and Euler–Maclaurin alone gives the wrong finite part, so the subtraction needs a regularisation.
4. The zeta function and heat-kernel routes agree on the Dirichlet-scalar energy, and the factor of two — from the mode count, the indefinite metric and the algebra — gives $E_{\mathrm{EM}}/A=-\frac{\pi^{2}hc}{1440\pi a^{3}}$.
5. The force is $-\frac{\pi^{2}hc}{480\pi a^{4}}$, attractive by the sign convention, and the framework supplies the vacuum, the central scalar, the transverse plane and the factor two while importing the Fock construction, the boundaries, the subsidiary condition and the regularisation.

## One-Sentence Version

The biquaternion vacuum is an idempotent for one mode and an imported state for a field, the zero-point constant $\sum_r\sigma_{\mathrm{met},r}=2$ is the transverse polarisation count, and the resulting electromagnetic Casimir energy $-\frac{\pi^{2}hc}{1440\pi a^{3}}$ and attractive force $-\frac{\pi^{2}hc}{480\pi a^{4}}$ are reproduced rather than derived from the algebra.

## What This Simplification Omits

- The detailed zeta-function and heat-kernel computations with their modular relation, the subsidiary condition algebra, the open questions, the boundaries and Lifshitz discussion beyond one sentence, and the notation table.

Kept: the claim; the symbol list; the vacuum idempotent construction with the nilpotent pair and the expectation formula; the metric coefficient with the divergent integral and the fermionic comparison; the plate configuration with the mode families, the divergence and the Euler–Maclaurin failure; the three-route table for the factor two with both energy and force values and the sign chain; and the native/imported ledger with the Lifshitz remark.
