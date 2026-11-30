# __Klein–Gordon from the Dirac Square in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/klein-gordon-from-the-dirac-square-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternionic Dirac equation is a first-order pair on two chiral halves, and squaring it with the *other* gradient gives $\Box_\Phi-4\pi^2\nu_m^2$ on each half — not a scalar factorisation, which the algebra forbids, but an operator-valued square root on the pair; the two readings are exact both ways, since the second half is the derivative of the first, $\tilde\Xi_L=\frac{1}{2\pi\nu_m}\tilde\nabla_\Phi\tilde\Xi_R$, and the free Dirac solutions stand in bijection with the free Klein–Gordon solutions of one chiral half.

**Symbols:** $\tilde\nabla_\Phi$ the gradient (first order, multiplying on the left); $(\tilde\nabla_\Phi)^{\natural}$ its quaternion conjugate; $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\Delta_\Phi-\partial^2/\partial r_t^{\prime2}$ the series-convention d'Alembertian; $Q_t=iq_t^{\prime}$; $\nu_m=mc/h$; $\tilde\Xi=(\tilde\Xi_L,\tilde\Xi_R)$ the ordered pair of halves; $\tilde\Upsilon_\Phi$ the wave biquaternion; $\langle\cdot\rangle_\natural$ the quaternion norm; $\tilde P_\Phi$ the four-momentum.

## The Load-Bearing Ideas

### 1. The reduction: squaring the pair with both gradients

Applying $(\tilde\nabla_\Phi)^{\natural}$ to the first member, $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\tilde\Xi_R=(\tilde\nabla_\Phi)^{\natural}(2\pi\nu_m\tilde\Xi_L)=2\pi\nu_m(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=4\pi^2\nu_m^2\tilde\Xi_R$, where the middle equality uses that $m$ is a scalar and the last uses the second member; since $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\Box_\Phi$ is central, $(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi_R=0$, and applying $\tilde\nabla_\Phi$ to the second member gives the same for $\tilde\Xi_L$.

Three things the algebra contributes: the reduction uses the two different gradients, since $\tilde\nabla_\Phi$ alone squares to a non-central element and only the passage to the conjugate produces a central scalar; it eliminates both members at once, because the mass couples them so that squaring forces each half onto the same second-order shell; and it is linear in the mass squared, knowing only $m^2$ and retaining no memory of the sign of $m$ or of the chirality that carried it.

The gradient and its conjugate are $\tilde\nabla_\Phi=e_t\partial/\partial R_t+\sum_\imath\vec e_\imath\partial/\partial R_\imath$ and $(\tilde\nabla_\Phi)^{\natural}=e_t\partial/\partial R_t-\sum_\imath\vec e_\imath\partial/\partial R_\imath$, and their product cancels the mixed terms by the quaternion table twice — the spacelike ones because $\{\vec e_j,\vec e_\imath\}=0$ for $j\neq\imath$, the timelike ones because the scalar part commutes with the vector part. Hence $\Box_\Phi\tilde\Xi=\sum_\jmath(\Box_\Phi\Xi_\jmath)e_\jmath$ with no mixing of components, which is why the square gives one second-order equation rather than a system.

### 2. The square root is operator-valued, not scalar

The Klein–Gordon companion proves $\Box_\Phi-4\pi^2\nu_m^2$ has no first-order scalar square root inside the algebra, and the two results are consistent: writing $((\tilde\nabla_\Phi)^{\natural}+A)(\tilde\nabla_\Phi+B)=\Box_\Phi+(A+B)\partial/\partial R_t+\sum_\imath(A\vec e_\imath-\vec e_\imath B)\partial/\partial R_\imath+AB$, cancelling the first-order terms requires $B=-A$ and $A\vec e_\imath+\vec e_\imath A=0$ for all three units, and an element anticommuting with all three quaternion units must vanish.

So the Dirac square root is an operator on the pair of chiral halves; the pair is two equations and its opposite-mass partner is the same two lines with $\nu_m$ written $-\nu_m$. Because $m$ is central, the two lines compose cleanly to $(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi_L=0$ and $(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi_R=0$, the mass-gradient terms cancelling because the mass passes through the gradients.

### 3. The kernel: the square knows less than the pair

On a plane wave, $\tilde\nabla_\Phi\mapsto-\frac{\omega}{c}e_t+2\pi i\vec\nu_\Phi$, $(\tilde\nabla_\Phi)^{\natural}\mapsto-\frac{\omega}{c}e_t-2\pi i\vec\nu_\Phi$ and $\Box_\Phi\mapsto\frac{\omega^2}{c^2}-4\pi^2\vec\nu_\Phi^2$, while $\langle\tilde\Upsilon_\Phi\rangle_\natural=-\frac{\omega^2}{4\pi^2c^2}+\vec\nu_\Phi^2=-\frac{1}{4\pi^2}\Box_\Phi$, so the second-order equation is the mass-shell condition $\tilde P_\Phi\tilde P_\Phi^{\natural}=-m^2c^2$, equivalently $\omega^2=4\pi^2c^2(\nu_\Phi^2+\nu_m^2)$, which is $E^2=\vec p^2c^2+m^2c^4$ under $E=hf_{\mathrm{frq}}$, $\vec p=h\vec\nu_\Phi$ and $\nu_m=mc/h$.

The kernel of the square is larger than the kernel of the pair: for a fixed three-momentum a scalar Klein–Gordon field has a two-dimensional complex solution space, and the first-order equation selects half of it, its solution fixed by one half alone — given $\tilde\Xi_R$, the first member defines $\tilde\Xi_L=m^{-1}\tilde\nabla_\Phi\tilde\Xi_R$, and the second then holds exactly when $(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi_R=0$.

At $\nu_m=0$ the reduction carries no information: the pair is two independent equations whose conjugate product is the massless $\Box_\Phi$, and squaring either gives back only $\Box_\Phi\tilde\Xi=0$. The mass is therefore what makes the square *imply* the first-order equation rather than merely follow from it.

### 4. What the square carries and what it does not

Carried: the mass shell with the relativistic dispersion, the mass-squared coefficient produced by the coupling rather than inserted, and the decoupling of the four coefficient fields as a consequence of centrality. Not carried: the sign of the mass, the chirality of each half, the amplitude carried by each half, and the relation between the halves at each frequency branch — the square is even in $m$ and chirality-blind. Not claimed: the square does not turn the spin-$\frac12$ field into a spin-$0$ field; the Klein–Gordon equation is obeyed by each component, but the object obeying it is a pair of biquaternion fields, so the reduction is a statement about the operator, not about what the field is.

The structural reading: the passage from the pair to the square is the passage from an operator that exchanges the halves to one that acts in each — in the two lines the gradient exchanges the halves and the mass acts in each, and composing the two mass-shifted maps cancels the exchange. The only identities used are $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Box_\Phi$, which is exact, and $\tilde P_\Phi\tilde P_\Phi^{\natural}=-m^2c^2$, the definition of the shell.

### 5. The converse: the second half is a derivative, not independent data

Read the first member as a definition, $\tilde\Xi_L:=\frac{1}{2\pi\nu_m}\tilde\nabla_\Phi\tilde\Xi_R$, and substitute it into the second: the left side becomes $\frac{1}{2\pi\nu_m}\Box_\Phi\tilde\Xi_R$, so the equation is $\Box_\Phi\tilde\Xi_R=4\pi^2\nu_m^2\tilde\Xi_R$. So $(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi_R=0$ if and only if the pair holds with $\tilde\Xi_L=\frac{1}{2\pi\nu_m}\tilde\nabla_\Phi\tilde\Xi_R$: read left to right a Klein–Gordon field generates a Dirac field, read right to left the first half of any Dirac field obeys Klein–Gordon.

The map $\tilde\Xi_R\mapsto(\tilde\Xi_R,\frac{1}{2\pi\nu_m}\tilde\nabla_\Phi\tilde\Xi_R)$ is $\mathbb{C}$-linear, injective and onto the solution space of the pair, so the free Dirac solutions stand in bijection with the free Klein–Gordon solutions of one chiral half — the same data described twice, with the second member not a second equation but a definition. The equivalence was checked on plane waves at both frequency signs, with residual at the floating-point level, and the defect $\frac{1}{2\pi\nu_m}(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi_R$ shows the mass shell is the exact condition and not an approximation. This does not contradict the one-way statement: that one is about the pair, whose second-order space is twice its first-order space, while this one is about a single chiral half, of which the pair takes half.

Read as potential and field strength, the pair says the field is the derivative of the potential; the gradient alone would suggest a redundancy, since $\tilde\nabla_\Phi\kappa=0$ leaves the potential undetermined, but the generated half in this algebra carries no such redundancy, and one step of the source's argument is not adopted, namely its reading that the transformation law of the field is not forced.

The static Yukawa pair makes the smallest illustration: $\tilde\Xi_R=e^{-2\pi\nu_m r}/r$ solves the massive equation because $\Delta_\Phi(e^{-2\pi\nu_m r}/r)=4\pi^2\nu_m^2e^{-2\pi\nu_m r}/r$ away from the origin, checked symbolically, and the definition gives $\tilde\Xi_L=\frac{1}{2\pi\nu_m}\vec\nabla_\Phi\frac{e^{-2\pi\nu_m r}}{r}=-\frac{(1+2\pi\nu_m r)e^{-2\pi\nu_m r}}{2\pi\nu_m r^3}\vec r$, with the second member checked symbolically term by term. Three features are the algebra's: scalar in and pure vector out, because the static condition removes the timelike term of the gradient; the singularity rises by one power, from $1/r$ to $1/r^2$ times a radial vector, with the profile $(1+2\pi\nu_m r)e^{-2\pi\nu_m r}$; and the pair is spherically symmetric. The pair's density $\rho^{(D)}=\langle\tilde\Xi_R\rangle_*+\langle\tilde\Xi_L\rangle_*=\frac{e^{-4\pi\nu_m r}}{r^2}(1+\frac{(1+2\pi\nu_m r)^2}{4\pi^2\nu_m^2r^2})$ is positive everywhere, integrable at infinity and singular at the origin as $1/r^2$, while the Klein–Gordon density vanishes identically for this static configuration because every term of it carries a time derivative.

What the correspondence does not give: no new solutions and no privileged half, since the split is symmetric, parity sending $\tilde\nabla_\Phi$ to $(\tilde\nabla_\Phi)^{\natural}$; failure under minimal coupling, because with $\tilde\nabla_\Phi\mapsto\tilde\nabla_\Phi-ie\tilde A_\Phi$ the generalized gradients stop commuting; and no physical content added, since the distribution of free modes over the shell, the amplitudes and the chiralities are unchanged.

## Five-Sentence Summary

1. Squaring the chiral pair with the other gradient reduces each half to $(\Box_\Phi-4\pi^2\nu_m^2)\tilde\Xi=0$, using the two different gradients and eliminating both members at once.
2. The square root cannot be a scalar factor, because an element anticommuting with all three quaternion units must vanish, so the root is operator-valued on the pair.
3. The square carries the mass shell and the mass-squared coefficient but loses the sign of the mass, the chirality and the amplitude of each half, and it does not turn the spin-$\frac12$ field into a spin-$0$ field.
4. Conversely the second half is the derivative of the first, so a Klein–Gordon field generates a Dirac field and the free solution spaces of one chiral half coincide.
5. The static Yukawa example shows scalar in and pure vector out, a singularity rising from $1/r$ to $1/r^2$, and a positive pair density where the Klein–Gordon density vanishes.

## One-Sentence Version

The Dirac pair squares to the Klein–Gordon operator on each chiral half only through an operator-valued root on the pair, and the converse holds exactly because the second half is $\frac{1}{2\pi\nu_m}$ times the gradient of the first, making the two free solution spaces one space described twice.

## What This Simplification Omits

- The reduced-theory square subsection, the ordered-pair symbol section, the discussions of the source's transformation-law argument and of infinite solution chains, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the full reduction with its three contributions; the gradient and conjugate displays and the two cancellation reasons; the component-decoupling consequence; the scalar-root obstruction with the $A$,$B$ computation and the vanishing argument; the opposite-mass partner; the two boxed second-order equations; the plane-wave multipliers and the norm identity; the mass-shell condition with $\omega^2$ and $E^2$; the kernel comparison with the $m^{-1}\tilde\nabla_\Phi$ definition; the massless degeneracy; the carried/not-carried/not-claimed ledger; the exchange-to-acting reading; the two identities; the converse definition and substitution; the boxed equivalence and bijection with linearity and injectivity; the floating-point check and the exactness of the shell; the reconciliation with the one-way statement; the potential/field-strength reading and the non-adopted step; the Yukawa generator and generated half with the symbolic checks; the three algebraic features; the two densities with the $1/r^2$ singularity; and the three things the correspondence does not give.
