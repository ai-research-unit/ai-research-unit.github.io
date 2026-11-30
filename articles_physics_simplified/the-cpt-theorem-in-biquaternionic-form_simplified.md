# __The CPT Theorem in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-cpt-theorem-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion framework carries three discrete operations on the one field $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$ — $C[\tilde\Xi]=(-\tilde\Xi_{R,J},\tilde\Xi_{L,J})$ with $J=\bar{\cdot}$ (the coefficient conjugation), $P[\tilde\Xi](r_t^{\prime},\vec r)=(\tilde\Xi_R,\tilde\Xi_L)(r_t^{\prime},-\vec r)$, $T[\tilde\Xi](r_t^{\prime},\vec r)=(\tilde\Xi_{L,J},\tilde\Xi_{R,J})(-r_t^{\prime},\vec r)$ — each verified to preserve the free chiral pair, and their composition $\mathrm{CPT}[\tilde\Xi](x)=(-\tilde\Xi_L,\tilde\Xi_R)(-x)$ is complex-linear; but the theorem itself is transcribed, not derived, and the exchange of the two entries is what no multiplication by an element supplies.

**Symbols:** $\mathbb B$ the biquaternion algebra; $\tilde\Xi$ the field with two members $\tilde\Xi_L,\tilde\Xi_R$ (the two entries of the pair); $\tilde\nabla_\Phi=e_t\frac{\partial}{\partial R_t}+\vec e_x\frac{\partial}{\partial R_x}+\vec e_y\frac{\partial}{\partial R_y}+\vec e_z\frac{\partial}{\partial R_z}$ the gradient, $(\tilde\nabla_\Phi)^{\natural}$ its quaternion conjugate, $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\frac{\partial^{2}}{\partial R_t^{2}}+\Delta_\Phi$ the d'Alembertian, read on $\mathbb B_\Phi$ with $Q_t=iq_t^{\prime}$ as $\Delta_\Phi-\partial^{2}/\partial r_t^{\prime2}$; $\nu_m=\frac{mc}{h}$ the mass wave number, $m$ the mass, $h$ the action quantum, $c$ the speed of light; $\nu_t^{\prime}=\frac{E_{\vec p}}{hc}$, $\vec\nu_\Phi=\frac{\vec p}{h}$ the energy and momentum wave numbers, $E_{\vec p}$ the energy, $\vec p$ the momentum; $\theta_{\mathrm{pwp}}=\frac{p\cdot x}{h}$ the plane-wave angle, $2\pi i\tilde\Upsilon_\Phi=-2\pi\nu_t^{\prime}e_t+2\pi i\vec\nu_\Phi$ the symbol with $-\tilde\Upsilon_\Phi^{\natural}\tilde\Upsilon_\Phi=4\pi^{2}\nu_t^{\prime2}-\lvert2\pi\vec\nu_\Phi\rvert^{2}=4\pi^{2}\nu_m^{2}$ on shell; $\omega=-\vec e_z$, $\Gamma=i\omega=-i\vec e_z$ the chirality, $\Gamma^{2}=e_t$; $J=\bar{\cdot}$ the coefficient conjugation, ${}^{\natural}$ the quaternion and ${}^{*}$ the Hermitian conjugation; $\mathbb B_\Phi,\mathbb B_\Psi$ the material and informational sectors; $R_\omega$ the right multiplication by $\omega$.

## The Load-Bearing Ideas

### 1. The field, the pair, and why the pair cannot be one equation

The dynamics is the chiral pair $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$, $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$, two first-order equations, one per member, with each member obeying $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=0$ and completing the other by $\tilde\Xi_L=\frac{1}{2\pi\nu_m}\tilde\nabla_\Phi\tilde\Xi_R$, $\tilde\Xi_R=\frac{1}{2\pi\nu_m}(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L$. The pair cannot be shortened to one equation because the gradient's square is not scalar: $\tilde\nabla_\Phi^{2}=\frac{\partial^{2}}{\partial R_t^{2}}-\Delta_\Phi+2e_t\sum_\imath\vec e_\imath\frac{\partial^{2}}{\partial R_t\partial R_\imath}$, whose last term is a pure vector; so the free equation stays first order in one member and the massive equation is the two lines. The chirality is one right multiplication, $\Gamma=i\omega=-i\vec e_z$ with $\Gamma^{2}=e_t$, so the two members are not the eigenspaces of the chirality — a left action preserves every eigenspace of a right multiplication — and the pair is not a pair of chiral projections.

### 2. The three operations and what each does

A discrete operation is a map of the field whose output also solves the pair, and the test is a substitution on the differential equation with the conjugation applied pointwise.

| Operation | Action on $(\tilde\Xi_L,\tilde\Xi_R)$ | Internal factor | Entries | Linear? |
| --- | --- | --- | --- | --- |
| $C$ | $(-\tilde\Xi_{R,J},\ \tilde\Xi_{L,J})$ | $\Gamma$ | exchanges | anti-linear |
| $P$ | $(\tilde\Xi_R,\ \tilde\Xi_L)(r_t^{\prime},-\vec r)$ | $1$ | exchanges | linear |
| $T$ | $(\tilde\Xi_{L,J},\ \tilde\Xi_{R,J})(-r_t^{\prime},\vec r)$ | $1$ | keeps | anti-linear |
| $\mathrm{CPT}=C\circ P\circ T$ | $(-\tilde\Xi_L,\ \tilde\Xi_R)(-x)$ | $\Gamma$ | keeps | linear |

The signs are forced, not chosen. For $C$, the exchange alone leaves the conjugate equation one sign short of $+\nu_m\overline{\tilde\Xi_R}$, since $-\tilde\Upsilon_\Phi^{\natural}\tilde\Upsilon_\Phi=+\nu_m^{2}$, and the missing sign is the right multiplication by $\Gamma$, giving $-1$ on the left entry and $+1$ on the right; hence $C^{2}[\tilde\Xi]=-\tilde\Xi$ at residual $0$, and this sign is not a convention, because an anti-linear map rescaled by a phase obeys $(\digamma_{\mathrm{cfm}}C)^{2}=\lvert\digamma_{\mathrm{cfm}}\rvert^{2}C^{2}$. For $T$, the conjugation and the reflection of $r_t^{\prime}$ both reverse the $e_t$ term, so the two reversals cancel and no internal factor appears; $T^{2}=\mathrm{id}$, and putting $-1$ on the left entry leaves a residual of order $10^{1}$ at $2\pi\nu_m=3$ and $2\pi\vec\nu_\Phi=(1,2,2)$ in units of $\nu_m$. For $P$ only the spatial derivatives change sign, the field is not conjugated, and the two entries are exchanged; parity keeps the positive-frequency branch positive and reverses the momentum, $\vec\nu_\Phi\mapsto-\vec\nu_\Phi$.

### 3. The verification and its limits

The checks were made on the differential equation itself, not only on a momentum-space identity, for the three parameter sets $(2\pi\nu_m,2\pi\vec\nu_\Phi/\nu_m)=(3,(1,2,2)),(5,(3,4,0)),(\frac72,(1,0,-2))$, each with $\nu_t^{\prime}=+\sqrt{\lvert\vec\nu_\Phi\rvert^{2}+\nu_m^{2}}$, on the sixteen combinations of the four basis elements for the two arbitrary constant coefficients $\xi,\xi_2$ and on both frequency branches, with $\xi,\xi_2$ unconstrained because the two members are independent. What was not checked: nothing for a field with a local interaction — the verification is of the free pair only, and no claim is made there — and $T$ was not defined as the linear time-reversal map sometimes written, nor with a relative sign.

### 4. The algebra's conjugations are not the discrete operations

The three conjugations ${}^{\natural}$, $\bar{\cdot}$, ${}^{*}$ are order-two maps commuting pairwise with $\natural=\bar{\cdot}\circ{}^{*}$, so they and the identity form a $\mathbb Z_2\times\mathbb Z_2$; all three preserve both sectors, and ${}^{*}$ is $+1$ on $\mathbb B_\Psi$ and $-1$ on $\mathbb B_\Phi$. The sector split is a condition on the coefficients and is not the chirality split, which is another decomposition of the same object; the sector swap is multiplication by the central $i$, which is not a conjugation, so the sector transition is neither the particle–antiparticle nor the chiral-conjugate transition. Only $C$'s internal factor is a multiplication by an element, the chirality's right multiplication by $-i\vec e_z$; what $C$ and $P$ need and cannot get from the algebra is the exchange of the two entries, because a multiplication reaches both entries with one and the same factor on a fixed side and is therefore diagonal on the pair.

### 5. The composition, and the group of eight

Composing $T$ then $P$ then $C$ gives $\mathrm{CPT}[\tilde\Xi](x)=(-\tilde\Xi_L,\tilde\Xi_R)(-x)$, and it was verified that this solves the pair on all three parameter sets and sixteen coefficient choices, that it is complex-linear, $\mathrm{CPT}[i\tilde\Xi]=+i\mathrm{CPT}[\tilde\Xi]$ since the two anti-linear factors combine, that it reverses the argument and the charge, that it keeps the two entries, and that its internal factor is $\Gamma$ read on the two eigenspaces of $R_\omega$. A second reading comes from the classification of order-two maps: the eight products $\{1,P,T,PT,C,CP,CT,CPT\}$ close with $C^{2}=-e_t$ (the fermionic sign) and satisfy $\{1,P,T,PT,C,CP,CT,CPT\}/\{\pm1\}\cong\mathbb Z_2\times\mathbb Z_2\times\mathbb Z_2$, the sign a free phase. $C$ is the one operation not built from the conjugations alone — it needs the conjugation and the exchange, which makes it the twisted map, and that is the algebraic form of the finding above. Not established: the CPT theorem itself, which is transcribed with its hypotheses of locality, Hermiticity, Lorentz invariance, positivity and spin–statistics; a free equation is a special case in which $C$, $P$ and $T$ are separately symmetries, whose content is the survival of the composition under interactions; and no $\mathbb B$-intrinsic form of $C$ and $P$, no action on the S-matrix and no derivation of CPT from the algebra is supplied.

## Five-Sentence Summary

1. The field is one element with two independent members obeying a first-order chiral pair, which cannot be one equation because the gradient's square is not scalar.
2. Charge conjugation conjugates the coefficients, exchanges the entries and carries the chirality factor $\Gamma$, so $C^{2}=-\tilde\Xi$; parity reflects space and exchanges the entries without a factor; time reversal conjugates and reflects time, keeps the entries, and has $T^{2}=\mathrm{id}$.
3. Each operation was verified on the differential equation for three parameter sets, sixteen coefficient choices and both frequency branches, and only for the free pair.
4. The algebra's own conjugations preserve both sectors and cannot exchange the two entries, so $C$ and $P$ lie outside the algebra's own action.
5. The composition acts as $(-\tilde\Xi_L,\tilde\Xi_R)(-x)$, is complex-linear and keeps the entries, and the eight operations form $\mathbb Z_2^{3}$ up to sign, but the theorem is transcribed rather than derived.

## One-Sentence Version

In biquaternions the free Dirac pair carries three discrete operations whose composition is a linear, entry-preserving symmetry equal to $-1$ on the left member and $+1$ on the right, with the anti-linearity supplied by the coefficient conjugation and the one missing ingredient — the exchange of the two entries — unavailable to any multiplication by an element.

## What This Simplification Omits

- The detailed derivations of the sign for $C$ and of the absence of a factor for $T$, the full verification record, the seven open questions, the relation to the six companion articles, the notation table and the further-reading list.

Kept: the claim; the symbol list; the pair and the non-scalar square of the gradient; the operations table with the forced signs and $C^{2}=-\tilde\Xi$ at residual $0$; the verification's parameter sets and its negative results; the distinction from the algebra's conjugations; and the CPT composition with the group of eight.
