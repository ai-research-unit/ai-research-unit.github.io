# __The Connection Path Integral in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-connection-path-integral-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The functional integral over a connection is ill-defined as it stands — the action is constant along each local-transformation orbit, so the integral carries the infinite factor $\mathrm{Vol}(\mathcal{G})$ (the volume of the symmetry group) — and the Faddeev–Popov construction removes it by trading that factor for a delta functional and a determinant $\mathcal{J}_{\mathrm{FP}}$, which in the abelian case is the constant $\det(-\Box_{\Phi})$ (a power of the central d'Alembertian) and in the non-abelian case is a functional of the potential requiring ghosts, the resulting Gaussian integral giving a propagator whose gauge parameter $\zeta$ sits entirely in the longitudinal projector and so cancels against conserved currents.

## The Load-Bearing Ideas

### 1. The problem: an infinite factor per orbit

The vacuum amplitude is

$$
Z=\int\mathcal{D}\tilde A_{\Phi}\exp(i\theta_{\mathrm{act}}),\qquad
S[\tilde A_{\Phi}]=\int d^{4}r\Bigl(-\tfrac14\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\Bigr)=-\tfrac12\int d^{4}r\,\mathrm{Re}\,\mathrm{Sc}\bigl(\tilde F\tilde F^{\natural}\bigr),
$$

with every exponent written $2\pi\,i\,S$ so that it is a pure number with $h=1$, the coupling $\kappa=2\pi\,Q$ sitting in the covariant derivative and no charge absorbed into the connection. The action depends on $\tilde A_{\Phi}$ only through $\tilde F$, invariant under $\tilde A_{\Phi}\mapsto\tilde A_{\Phi,\Gamma}=\tilde A_{\Phi}-\tilde\nabla_{\Phi}\Gamma$, and the measure is invariant too since the transformation is a unit-Jacobian shift: $\mathcal{D}\tilde A_{\Phi,\Gamma}=\mathcal{D}\tilde A_{\Phi}$. Hence the integrand is constant on each orbit and

$$
Z=\mathrm{Vol}(\mathcal{G})\times\int_{\text{orbits}}\mathcal{D}\tilde A_{\Phi,\mathrm{rep}}\exp(i\theta_{\mathrm{act}}),
$$

with $\mathrm{Vol}(\mathcal{G})$ infinite — one local transformation per function $\Gamma$. The pathology is a property of the measure, not of the action: the same action over a space representing each orbit once is finite.

The measure is a product over the four material components, $\mathcal{D}\tilde A_{\Phi}=\mathcal{D}A_{0}\mathcal{D}\vec A$ with $\tilde A_{\Phi}=iA_{0}e_{t}+\sum_{\imath\in\{x,y,z\}}A_{\imath}\vec e_{\imath}$, using $\mathbb{B}_{\Phi}=\mathrm{span}_{\mathbb{R}}\{ie_{t}\}\oplus V$; and since $\tilde\nabla_{\Phi}\Gamma=e_{t}\partial\Gamma/\partial R_{t}+\sum_{\imath}\vec e_{\imath}\partial\Gamma/\partial R_{\imath}$, the orbit is spanned by the four derivatives of one phase function — one-dimensional at each point, so a single fixing condition suffices.

### 2. The answer: the Faddeev–Popov identity

Insert unity as

$$
1=\mathcal{J}_{\mathrm{FP}}[\tilde A_{\Phi}]\int\mathcal{D}\Gamma\,\delta\bigl(G[\tilde A_{\Phi,\Gamma}]\bigr),
$$

with $G[\tilde A_{\Phi}]=0$ the fixing condition and $\mathcal{J}_{\mathrm{FP}}$ the determinant so defined. Its crucial property is invariance, $\mathcal{J}_{\mathrm{FP}}[\tilde A_{\Phi,\Gamma}]=\mathcal{J}_{\mathrm{FP}}[\tilde A_{\Phi}]$, because two local transformations compose to a local transformation. Shifting $\tilde A_{\Phi}\to\tilde A_{\Phi}^{\Gamma^{-1}}$ at fixed $\Gamma$ and using the invariance of measure, determinant and action,

$$
Z=\int\mathcal{D}\tilde A_{\Phi}\,\mathcal{J}_{\mathrm{FP}}[\tilde A_{\Phi}]\,\delta\bigl(G[\tilde A_{\Phi}]\bigr)\exp(i\theta_{\mathrm{act}}):
$$

the infinite factor has been traded for a delta functional and a determinant, neither of which depends on the group volume.

### 3. The abelian determinant is a constant built from $\Box_{\Phi}$

Take $G[\tilde A_{\Phi}]=\langle\tilde\nabla_{\Phi},\tilde A_{\Phi}\rangle_{\natural}-\omega$ with $\omega$ fixed. Under a local transformation $S\mapsto S-\Box_{\Phi}\Gamma$ (writing $S=\langle\tilde\nabla_{\Phi},\tilde A_{\Phi}\rangle_{\natural}$), so $G[\tilde A_{\Phi,\Gamma}]=0$ means $\Box_{\Phi}\Gamma=S-\omega$, and the Jacobian of $\Gamma\mapsto G[\tilde A_{\Phi,\Gamma}]$ is the operator $-\Box_{\Phi}$ acting on $\Gamma$:

$$
\mathcal{J}_{\mathrm{FP}}[\tilde A_{\Phi}]=\det\Bigl(\frac{\delta G[\tilde A_{\Phi,\Gamma}]}{\delta\Gamma}\Bigr)=\det(-\Box_{\Phi})
$$

up to a sign convention. This is independent of $\tilde A_{\Phi}$ — a constant functional built from the central scalar d'Alembertian, absorbable into the normalisation — so for the abelian connection there are no ghosts in the path integral: the determinant is constant and only the delta functional survives. The biquaternion content is exactly the centrality of $\Box_{\Phi}$.

Representing the delta by a Nakanishi–Lautrup field, $\delta(\langle\tilde\nabla_{\Phi},\tilde A_{\Phi}\rangle_{\natural}-\omega)=\int\mathcal{D}B\exp(i\theta_{\mathrm{lgr}})$ with $\theta_{\mathrm{lgr}}=\int d^{4}r\,B(\langle\tilde\nabla_{\Phi},\tilde A_{\Phi}\rangle_{\natural}-\omega)\in\mathbb{R}$, and averaging over $\omega$ with the Gaussian weight $w(\omega)=\exp(-i\omega^{2}/(2\zeta))$ — completing the square, $-\omega^{2}/(2\zeta)-B\omega=-\frac{1}{2\zeta}(\omega+\zeta B)^{2}+\tfrac{\zeta}{2}B^{2}$ — leaves

$$
\mathcal{L}_{\mathrm{gf}}=B\langle\tilde\nabla_{\Phi},\tilde A_{\Phi}\rangle_{\natural}+\tfrac{\zeta}{2}B^{2},
$$

the BRST article's term; eliminating $B$ returns $-\tfrac{1}{2\zeta}(\langle\tilde\nabla_{\Phi},\tilde A_{\Phi}\rangle_{\natural})^{2}$, whose momentum-space form $\mathcal{F}_{\mathrm{med},\imath\jmath}=-N\delta_{\imath\jmath}+(1-\zeta^{-1})p_{\imath}p_{\jmath}$ is the one inverted below. The canonical and path-integral routes rejoin at the same Lagrangian.

For the non-abelian theory the determinant is not constant: with $G_{a}=\sum_{\imath}\partial A_{\imath a}/\partial R_{\imath}-\omega_{a}$,

$$
\frac{\delta G_{a}[\tilde A_{\Phi,\Gamma}]}{\delta\Gamma_{b}}=\sum_{\imath}\frac{\partial}{\partial R_{\imath}}(D_{\imath})_{ab},\qquad
\mathcal{J}_{\mathrm{FP}}=\det\Bigl(\sum_{\imath}\frac{\partial}{\partial R_{\imath}}D_{\imath}\Bigr),
$$

a functional of the potential through the structure constants, and it must be represented by ghosts: the Gaussian representation over anticommuting $c,\bar c$ gives the ghost Lagrangian $-\sum_{\imath,a}\bar c_{a}\partial(D_{\imath}c)_{a}/\partial R_{\imath}$. The algebra is realized by the commutator on a subspace of $\mathbb{B}_{\Psi}$, so the field-dependence of the determinant *is* the statement that the algebra is non-abelian.

### 4. The Gaussian integral and the propagator

With the fixing, the action is quadratic: with $N=\sum_{\imath}p_{\imath}p_{\imath}$ (the momentum components complex, time imaginary) and $\mathcal{F}_{\mathrm{med},\imath\jmath}=-N\delta_{\imath\jmath}+(1-\zeta^{-1})p_{\imath}p_{\jmath}$,

$$
S_{2}=\tfrac12\int\frac{d^{4}p}{h^{4}}\tilde A_{\Phi,\imath}(-p)\mathcal{F}_{\mathrm{med},\imath\jmath}(p)\tilde A_{\Phi,\jmath}(p),\qquad
Z_{2}=(\det K)^{-1/2},
$$

so the two-point function is the inverse of $K$:

$$
D_{\imath\jmath}(p)=\frac{-1}{N}\Bigl(\delta_{\imath\jmath}-\frac{(1-\zeta)p_{\imath}p_{\jmath}}{N}\Bigr).
$$

The residue splits into two projectors. The transverse projector $P_{\imath\jmath}=\delta_{\imath\jmath}-p_{\imath}p_{\jmath}/N$ is idempotent, has trace three off shell and annihilates $p_{\jmath}$: $P^{2}=P$, $\mathrm{tr}\,P=3$, $\sum_{\jmath}P_{\imath\jmath}p_{\jmath}=0$. The longitudinal projector $L_{\imath\jmath}=p_{\imath}p_{\jmath}/N$ is its complement and carries the parameter:

$$
P+L=\delta,\qquad PL=LP=0,\qquad D=-\frac{1}{N}(P+\zeta L),\qquad K=-N\Bigl(P+\frac{1}{\zeta}L\Bigr),
$$

with idempotency, orthogonality and the traces three and one verified.

### 5. Why the parameter drops out

Since the $\zeta$-dependence sits entirely in $L$,

$$
D_{\imath\jmath}(\zeta)-D_{\imath\jmath}(\zeta_{2})=-\frac{\zeta-\zeta_{2}}{p^{4}}p_{\imath}p_{\jmath},
$$

and a conserved current has $\sum_{\jmath}p_{\jmath}j_{\jmath}=0$, so the contraction vanishes: $\sum_{\jmath}(D_{\imath\jmath}(\zeta)-D_{\imath\jmath}(\zeta_{2}))j_{\jmath}=0$. Verified numerically with the conserved-current element $\tilde J_\Phi$ carrying coefficient list $j_{\jmath}=(p_{3},0,0,\omega)$, the contraction of $D(1)-D(3)$ with $j$ being zero to machine precision at two momenta. The claim is not that the propagator is parameter-independent — it is not — but that the piece depending on the parameter is the piece a conserved current cannot see; every amplitude with external conserved currents, or with on-shell transverse legs, is $\zeta$-independent. This is the path-integral version of the gauge choice being a choice, not a physical input.

The transverse projector is the algebra's object: its three off-shell directions are the vector-part directions of $\mathbb{B}_{\Phi}$ orthogonal to the momentum; on shell for a massless field the momentum is null, the longitudinal direction lies on the light cone and decouples, and two directions remain — the two transverse polarizations. The count two is not visible in the trace of $P$ off shell; it emerges on shell, where one direction is removed by the structure and the positivity of the physical subspace. The massive Proca field is the case where the longitudinal direction is kept and the count is three.

With a source, $Z[J]=(\det K)^{-1/2}\exp(-\frac{i}{2}\int\frac{d^{4}p}{h^{4}}\sum J_{\imath}(-p)D_{\imath\jmath}(p)J_{\jmath}(p))$ by completing the square with the shift $A_{\imath}\to A_{\imath}+\sum_{\jmath}D_{\imath\jmath}J_{\jmath}$, and

$$
\langle0\rvert T A_{\imath}(x)A_{\jmath}(y)\lvert0\rangle=-\frac{\delta^{2}\ln Z[J]}{\delta J_{\imath}(x)\delta J_{\jmath}(y)}\Big|_{J=0}=i\,D_{\imath\jmath}(x-y),
$$

the overall $i$ being the one the $i\epsilon$ prescription supplies (the same $i$ as in $\mathcal{G}_{F}(p)=-i/(N+\mu^{2}-i\epsilon)$). The $\zeta$-dependent piece of $\ln Z$ is proportional to $(J_{\imath}p_{\imath})(p_{\jmath}J_{\jmath})$ and vanishes for a conserved source — the cancellation now an identity at the level of the generating functional, whose quantum-theory statement is the Ward identity.

### 6. What is summed over, and what the fixing condition is

Three structural remarks. The measure is on the material sector $\mathbb{B}_{\Phi}$ — no sum over the informational sector in the free connection integral; the informational sector enters only when a non-abelian algebra is realized, through the generators and then the ghosts, so the non-abelian connection path integral couples the two fixed-point sectors and the abelian one does not. The determinant's biquaternion content is exhausted by two facts: the centrality of $\Box_{\Phi}$ and the realization of the algebra by the commutator. And the ghosts are Grassmann-odd while the algebra has no odd elements, so the full fixed-representative integral is over the Grassmann envelope.

The fixing condition has a natural biquaternionic form: the scalar part $S=\mathrm{Sc}((\tilde\nabla_{\Phi})^{\natural}\tilde A_{\Phi})$ is what a local transformation shifts, $S\mapsto S-\Box_{\Phi}\Gamma$, and $\langle\tilde\nabla_{\Phi},\tilde A_{\Phi}\rangle_{\natural}=0$ is the statement that this scalar vanishes. A choice of representative is a choice of value of the scalar part of $(\tilde\nabla_{\Phi})^{\natural}\tilde A_{\Phi}$ at each point, and the delta functional is a delta on that scalar. The canonical companion arrives at the same condition as the Gauss law, first class and generating the local transformations; the path-integral route arrives at it as a fixing function — the same scalar, and the choice of representative is the choice of its value.

### 7. The coupled scalar's exponent: one substitution, two interaction shapes

The connection sits **inside the exponent**, in the phase's gradient — a substitution, not an added term. **Two shapes follow**: a quartic potential becomes a **vertex**, while the derivative coupling **changes the Gaussian's covariance** and moves the propagator. Only the second requires a counterterm.

## What the Article Does Not Claim

- It does not derive the functional-integral framework, the Faddeev–Popov trick, the auxiliary field, the Gaussian evaluation or the ghost representation: these are imported.
- It does not supply the choice of fixing condition or of $\zeta$, the symmetry group, the odd coordinates, or the Euclidean continuation and convergence of the integral.
- It does not claim the propagator is independent of $\zeta$ — only that the $\zeta$-dependent piece is invisible to conserved currents.
- It does not repeat the detailed non-abelian construction (loop expansion, ghost loops, renormalisation), which belongs to the companion subcategory.

## Five-Sentence Summary

1. The connection path integral carries the infinite volume of the symmetry group because the action and measure are constant along each orbit, a pathology of the measure rather than of the action.
2. The Faddeev–Popov identity replaces that factor by a delta functional on a fixing condition times a determinant invariant under local transformations.
3. For the abelian connection the determinant is the constant $\det(-\Box_{\Phi})$, a power of the central scalar operator, so no ghosts appear; for the non-abelian connection it depends on the potential through the structure constants and requires ghosts.
4. The Gaussian integration gives $D_{\imath\jmath}=-(\delta_{\imath\jmath}-(1-\zeta)p_{\imath}p_{\jmath}/N)/N$, whose $\zeta$-dependence lies wholly in the longitudinal projector and cancels against conserved currents.
5. The transverse projector with trace three off shell is the algebra's own object, and on shell it leaves the two physical polarizations.

## One-Sentence Version

The connection path integral in biquaternion form is made finite by Faddeev–Popov gauge fixing, whose determinant is the constant $\det(-\Box_{\Phi})$ in the abelian case and a ghost-represented functional in the non-abelian one, with the resulting propagator's gauge parameter confined to the longitudinal projector and therefore invisible to conserved currents.

## What This Simplification Omits

- The introduction's framing of the three routes to the same physics and the list of companion articles, the full non-abelian loop and renormalisation material, the open questions, the itemized accounting of supplied versus imported, the summary, the summary of notation, and the further reading.

Kept: the amplitude and action in both forms, the exponent and coupling conventions, the orbit factorization and the measure decomposition; the Faddeev–Popov identity with the determinant's invariance and the boxed result; the abelian determinant with the $\omega$ averaging and the recovered $\mathcal{L}_{\mathrm{gf}}$; the non-abelian determinant; the quadratic form, propagator, both projectors with their properties; the $\zeta$ difference and the numerical check; the source functional, the $i$ from $i\epsilon$ and the Ward-identity remark; and the measure, ghost-envelope and Gauss-law remarks.
