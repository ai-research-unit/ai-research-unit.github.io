# __The Coupled Proca Equation in Biquaternionic Form (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics/the-coupled-proca-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Coupling the Proca field to a connection forces the carrier from the real material sector to the whole algebra, because the sector is not closed under multiplication ($\vec e_x\vec e_x=-e_t$); on that complex carrier the mass term stays invariant, the field strength acquires a bilinear extra term the free curl does not have, the Lorenz condition survives in covariant form as an identity with a source — the curvature term of the covariant d'Alembertian is a pure vector, but it multiplies the pure-vector field strength into a scalar — a constant scalar potential shifts the energy exactly, and the phase symmetry the free field lacks supplies the charge current the inhomogeneous Maxwell equation needs.

**Symbols:** $\tilde A\in\mathbb{B}$ the complex potential (eight real numbers), $\tilde A_\Phi\in\mathbb{B}_\Phi$ the connection; $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi iq\tilde A_\Phi$ the covariant derivative; $\natural$ the quaternion conjugate, $*$ coefficient conjugation, $\mathrm{Sc}$ the scalar part, $\mathrm{Vect}$ the pure-vector part ($\mathbb{B}_V$); $\tilde F$ the field strength, $\tilde F_\Phi$ the connection's curvature; $\tilde C=2\pi iq\tilde A_\Phi$ the coupling element of a constant background; $\tilde\Upsilon_\Phi$ the wavevector biquaternion; $\nu_m=m$ the mass wave number; $q$ the charge; $\digamma_{\mathrm{cph}}=\exp(i\vartheta_{\mathrm{cph}})$ the central phase; $j_{\imath}$ the charge current.

## The Load-Bearing Ideas

### 1. The closure obstruction forces the carrier

The free potential is $\tilde A_\Phi=i a'_t e_t+\vec A$ with real coefficients, anti-Hermitian, and its norm $\langle\tilde A_\Phi\rangle_\natural=-(a'_t)^2+\vec A^2$ is the Minkowski square. The material sector has real dimension four inside an algebra of real dimension eight and is anti-Hermitian, while a product of two of its elements carries a real scalar part: $\vec e_x\vec e_x=-e_t$ is the simplest case, and $-e_t$ is Hermitian, so it is outside the sector. The minimal substitution adds a material element, so the covariant derivative of a material field is a material element plus a product of two material elements, and the equation cannot be posed inside the sector. Projecting after every multiplication is not covariant; enlarging to $\mathbb{B}$ is, and gives the standard charged Proca field. The same factor $i$ that breaks the closure is the one the free mass term could not tolerate, so **the carrier that closes under the coupling is the carrier on which the mass term is invariant** — one fact, not two.

### 2. The field strength carries the connection, the Dirac one does not

The Proca equation contains $\tilde F$, and $\tilde F$ is built from the covariant gradient, so the connection enters twice:

$$
\tilde F=\mathrm{Vect}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A\bigr)+2\pi i\,q\,\mathrm{Vect}\bigl(\tilde A_\Phi^{\natural}\tilde A\bigr).
$$

The second term is bilinear in the two potentials and runs from $0.7$ to $12$ over a hundred random draws, so it is not a correction. It is the algebra's form of what a non-abelian field strength carries, produced by the non-commutativity of the units: $[D_{\imath},D_{\jmath}]=2\pi iqF_{\Phi,\imath\jmath}$. In the Dirac equation the field strength is not in the equation at all and the coupling enters once; that contrast is the band's structural centre.

### 3. Covariance is exact, massive as well as massless

Under $\tilde A\mapsto\digamma_{\mathrm{cph}}\tilde A$, $\tilde A_\Phi\mapsto\tilde A_\Phi-\tilde\nabla_\Phi\Gamma$ with $\digamma_{\mathrm{cph}}$ central, the derivative and the field strength are covariant, and both sides of the equation acquire one factor $\digamma_{\mathrm{cph}}$. The mass term is linear in the field, so it acquires the same factor and breaks nothing; the *bilinear* mass term of the action is invariant because $\digamma\bar\digamma=1$. The free mass term is quadratic in a real field, the phase would have to cancel against itself, and it cannot — which is exactly why a massive charged vector field exists and a massive real one cannot be charged.

### 4. The constraint survives with a source, and the ordinary divergence does not

The covariant d'Alembertian splits as $\sum_{\imath}\tilde\nabla_{\mathrm{gco},\Phi,\imath}^2+2\pi iq\tilde F_\Phi$: a central scalar part plus a pure vector. The scalar part of the *operator* is free of the curvature — but the operator's vector part multiplies the field strength, which is itself a pure vector, and the scalar part of a product of two pure vectors is $-\vec u\cdot\vec v$. So the trace of the equation is an identity with a source,

$$
\mathrm{Sc}\bigl((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A\bigr)=\frac{2\pi iq}{4\pi^{2}\nu_m^{2}}\,\mathrm{Sc}\bigl(\tilde F_\Phi\tilde F\bigr),
$$

the background curvature contracted with the field strength over the mass squared. It is homogeneous in exactly three settings: no curvature, no charge, or a field strength orthogonal to the background. The composite's scalar part is $-2\pi iq b$ to $10^{-16}$ on a constant field strength in the background $A_x=b\,r'_t$, and zero in the other three. The ordinary divergence is fixed twice over — by the potential's bilinear term and by this — and it is not zero.

### 5. A constant scalar potential is an exact shift, and the current exists

For $\tilde C$ central and real, the symbol gains a term in the temporal slot only, and the roots move by one amount, $f_{\mathrm{frq}}=\pm\sqrt{\vec\nu_\Phi^2+\nu_m^2}-q a'_t$, that is $E\mapsto E-q a'_t$ in the frequency, with the particle and the antiparticle moving oppositely. The shift is exact because zero curvature means pure representative. A magnetic constant potential is a pure vector, does not commute, and changes the basis rather than the spectrum. The phase is now a symmetry, so the Noether current $j_{\imath}=\mathrm{Sc}(\tilde A^{*}i\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde A)$ exists, is invariant and is conserved — the source the free article's §*No Second Current* says the free equation does not have. It is not $i\tilde A\tilde A^{*}$: that bilinear carries no derivative, so its divergence cannot be the equation's.

## Five-Sentence Summary

1. The coupling cannot live in the material sector, because the sector is not closed, so the carrier enlarges to $\mathbb{B}$ and the free field becomes its real slice.
2. On the complex carrier the mass term is invariant, so the equation is exactly covariant with a mass, which is why a massive charged vector exists.
3. The field strength carries the connection through a bilinear term of size $0.7$ to $12$, the algebra's form of the non-abelian commutator term.
4. The covariant Lorenz condition survives as an identity with a source, $2\pi iq\,\mathrm{Sc}(\tilde F_\Phi\tilde F)/4\pi^2\nu_m^2$, because the operator's pure-vector curvature term multiplies the pure-vector field strength into a scalar; the ordinary divergence is fixed by the potential's bilinear term as well.
5. A constant scalar potential shifts every energy by $q a'_t$ exactly, and the phase symmetry supplies the conserved current the free field cannot have.

## One-Sentence Version

The Proca field cannot be charged inside its own sector, and moving it to the complex carrier buys exact massive covariance, a field strength with a bilinear connection term, a covariant Lorenz condition with a curvature source, an exact energy shift in a constant scalar potential, and the charge current the free theory lacks.

## What This Simplification Omits

- The operator and conjugate-operator displays, the sign-pair derivation, the chain-rule proofs of covariance, the mirror-by-$\natural$ remark, the commutator and Bianchi discussion, the component covariant curl, the constant-background vector-potential case in full, the open questions and the notation table.

Kept: the claim; the symbol list; the closure argument with its dimension count and the mass-term identity; the two-term field strength with its measured range and the Dirac contrast; the covariance statement with the reason the mass survives; the constraint with its curvature source, its three vanishing settings and the exact check; the exact scalar shift and the current with what it is not.
