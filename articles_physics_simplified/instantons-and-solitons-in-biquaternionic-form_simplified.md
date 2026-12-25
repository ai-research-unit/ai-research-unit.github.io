# __Instantons and Solitons in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/instantons-and-solitons-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Instantons are Euclidean and solitons are Lorentzian objects, and the framework accommodates the first — the BPST solution sits inside its $\mathrm{SU}(2)=\mathrm{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}$ and solves the equation of motion, with charge $|\varrho|=1$ and action $S=8\pi^2/g^2$ — while it supplies no stable soliton at all, because it has a topological charge but no finite-energy configuration to occupy it and no potential in which a Bogomolny square could be completed.

The distinction is not a matter of taste. In the Lorentzian case the Hodge star on two-forms satisfies $\star^2=-1$, so $F=\star F$ forces $F=0$ on real fields: there are no nonzero real self-dual two-forms, and therefore no instantons, in the Lorentzian theory. In the Euclidean case the star satisfies $\star^2=+1$, the six-dimensional space of two-forms splits into a self-dual and an anti-self-dual three-dimensional half, and the instanton exists. The framework's own $ir'_t$ convention makes the point concrete: the factor $i$ in the time coordinate *is* the Lorentzian structure, and the Wick rotation — relabelling $ir'_t$ as a real coordinate, identifying $\mathbb{B}_\Phi$ with the real-quaternion subspace $\mathbb{B}_H$ — is exactly the passage from the Lorentzian star to the Euclidean one.

The framework's differential operators are Lorentzian, with material coordinates $(ir'_t,r_x,r_y,r_z)$:

$$
\tilde\nabla_\Phi=e_t\,\partial/\partial R_t+\vec e_x\,\partial/\partial R_x+\vec e_y\,\partial/\partial R_y+\vec e_z\,\partial/\partial R_z,\qquad \Box_\Phi=\Delta_\Phi-\partial^2/\partial {r'_t}^2,
$$

with $\partial/\partial R_t=\partial/\partial(ir'_t)$ so that $\partial^2/\partial R_t^2=-\partial^2/\partial{r'_t}^2$; $\Box_\Phi$ is hyperbolic, its characteristic cone is the zero-divisor cone of $\mathbb{B}_\Phi$, and this is the setting for solitons. Under $r'_t\mapsto-i\tau$ with $x_4=\tau$ the operator becomes

$$
\Box_\Phi=\partial^2/\partial x_4^2+\partial^2/\partial x_1^2+\partial^2/\partial x_2^2+\partial^2/\partial x_3^2,
$$

elliptic where it was hyperbolic, and this is the setting for instantons.

Both star signs were recomputed directly from $(\star F)_{\imath\jmath}=\tfrac12\sum_{\rho\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\rho\sigma}$ by applying it twice to each of the six basis two-forms, and in components $F_{4k}=E_{\imath}$, $F_{j\imath}=\sum_l\epsilon_{j\imath l}B_l$ the condition reads simply $\vec B=\pm\vec E$ — checked exactly on a generic field. So an instanton is a Euclidean object: a configuration obeying $F=\star F$ on the Lorentzian slice would be, on real fields, the zero field. What is available in the Lorentzian case is the complex combination $F\pm i\star F$ — the Riemann–Silberstein halves — but these are two complex halves of one real field, not independent real solutions.

## The Load-Bearing Ideas

### 1. The topological charge and its density

$$
\varrho=\frac{1}{8\pi^2}\int_{\mathbb{R}^4}\operatorname{tr}(F\wedge F)=\frac{1}{8\pi^2}\int_{\mathbb{R}^4}d^4r\,\tfrac14\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}\operatorname{tr}(F_{\imath\jmath}F_{\rho\sigma}),\qquad \varrho\in\mathbb{Z},
$$

with $F=d\mathcal{A}+i\kappa\mathcal{A}\wedge\mathcal{A}$ the curvature, $\operatorname{tr}$ the matrix trace on the group factor, and finite action assumed. The density is

$$
\varrho(x)=\tfrac14\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}\operatorname{tr}(F_{\imath\jmath}F_{\rho\sigma})=\tfrac12\operatorname{tr}\Bigl(\sum_{\imath,\jmath}F_{\imath\jmath}\star F_{\imath\jmath}\Bigr).
$$

The trace is the *matrix* trace on the $\mathrm{SU}(2)$ factor, not the informational reduction $2\,\mathrm{S}(\tilde Q_1\tilde Q_2)$, which pairs a Hermitian state with a Hermitian observable and not two algebra elements. The integrality is the statement $\pi_3(\mathrm{SU}(2))=\mathbb{Z}$: a finite-action connection on $\mathbb{R}^4$ is classified at infinity by a map from the three-sphere to the symmetry group, and the density's integral is the degree of that map.

In the abelian case the same object collapses to the framework's second invariant, with $\tilde F=i\vec E-\vec B$:

$$
\tfrac14\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\imath\jmath}F_{\rho\sigma}=\tfrac12\sum_{\imath,\jmath}F_{\imath\jmath}\star F_{\imath\jmath}=\begin{cases}2iI_2 & \text{(Lorentzian, } ir'_t\text{ convention)},\\[2mm] 2I_2 & \text{(Euclidean)},\end{cases}\qquad I_2=\vec E\cdot\vec B,
$$

recomputed symbolically from the component matrix in both cases. So in the Maxwell sector the topological density *is* a function of the framework's invariant $I_2$ alone and no new invariant is required — while the non-abelian density is not a function of $I_2$, needs the matrix trace, and has no biquaternion-norm expression.

The parity is worth recording: $\sum_{\imath,\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}\operatorname{tr}(F_{\imath\jmath}F_{\rho\sigma})$ is a pseudoscalar under the Lorentz group, and in the abelian case it is proportional to $I_2=\vec E\cdot\vec B$, the parity-odd invariant (with $I_1$ parity-even). The charge is therefore the integral of a pseudoscalar density, changes sign under parity, and labels an orientation as well as a bundle — which is why the self-dual and anti-self-dual sectors have charges $+1$ and $-1$.

### 2. The density is a total derivative

The reason $\varrho$ is topological rather than dynamical: in the abelian case $F\wedge F=d(A\wedge F)$ because $dF=0$, and in components

$$
\sum_{\imath,\jmath}F_{\imath\jmath}\star F_{\imath\jmath}=\langle\tilde\nabla_\Phi,\tilde J_{\Phi,\mathrm{CS}}\rangle_{\natural},\qquad J_{\mathrm{CS},\imath}=\sum_{\jmath,\rho,\sigma}\epsilon_{\imath\jmath\rho\sigma}A_{\jmath}F_{\rho\sigma},
$$

verified symbolically, not quoted: taking a general smooth $A_{\imath}(x)$ in four flat coordinates, forming $F_{\imath\jmath}=\partial A_{\jmath}/\partial R_{\imath}-\partial A_{\imath}/\partial R_{\jmath}$ and computing both sides gives the identity with every second derivative cancelling — done first in flat Euclidean coordinates, then in the $ir'_t$ convention, with the same result.

The current $J_{\mathrm{CS},\imath}$ is representative-dependent: under $A_{\imath}\mapsto A_{\imath}+\partial\Gamma/\partial R_{\imath}$ it changes by a term whose divergence vanishes by the antisymmetry of $\epsilon$ and the Bianchi identity, so the density's integral is unchanged. The non-abelian identity is the same statement one integration by parts further along, with $F=d\mathcal{A}+i\kappa\mathcal{A}\wedge\mathcal{A}$:

$$
\operatorname{tr}(F\wedge F)=d\Omega_{\mathrm{CS}},\qquad \Omega_{\mathrm{CS}}=\operatorname{tr}\bigl(\mathcal{A}\wedge d\mathcal{A}+\tfrac23i\kappa\,\mathcal{A}\wedge\mathcal{A}\wedge\mathcal{A}\bigr),
$$

so $\varrho=\frac{1}{8\pi^2}\oint_{\partial(\mathbb{R}^4)}\Omega_{\mathrm{CS}}$, the boundary being the three-sphere at infinity.

The total-derivative property is what makes the charge topological in the precise sense: a variation $\delta\mathcal{A}$ that is local, single valued and vanishing at infinity changes the integrand by a total derivative and therefore changes $\varrho$ by nothing — only the boundary data, the winding of the phase function on $S^3_\infty$, can change it, and that winding is an integer, the degree of a map $S^3\to\mathrm{SU}(2)$. The charge is insensitive to the local shape, depends on no metric, and cannot be changed by any continuous finite-energy deformation.

Two traps. No abelian instanton on $\mathbb{R}^4$: for a smooth abelian field of finite action $A_{\imath}$ falls off at infinity and $J_{\mathrm{CS},\imath}$ falls off faster, so the surface term vanishes and $\varrho=0$ for every such field — equivalently the density integrates to zero on $\mathbb{R}^4$ or on $S^4$, where $H^2(S^4;\mathbb{Z})=0$, and a nonzero abelian charge requires a nontrivial line bundle that a four-sphere does not admit. And the charge is metric independent, since $\operatorname{tr}(F\wedge F)$ is built from the field strength and the antisymmetric symbol alone, whereas the action uses $\star$ and hence the metric — which is why the instanton problem is conformally invariant and the moduli on $\mathbb{R}^4$ and $S^4$ coincide.

### 3. Self-duality and the Bogomolny bound

$$
F_{\imath\jmath}=\pm\star F_{\imath\jmath},\qquad \star F_{\imath\jmath}=\tfrac12\sum_{\rho\sigma}\epsilon_{\imath\jmath\rho\sigma}F_{\rho\sigma},\qquad \star^2=+1,
$$

a first-order equation for the connection, reading $\vec B=\pm\vec E$ in components. Self-duality plus Bianchi implies the equation of motion: the Bianchi identity $dF=0$ is equivalent to the dual being divergence free,

$$
\sum_{\imath}\partial F_{\imath\jmath}/\partial R_{\imath}=0\ \Longleftrightarrow\ \sum_{\imath}\partial(\star F_{\imath\jmath})/\partial R_{\imath}=0,
$$

the divergence of the dual vanishing identically for a general abelian $F=dA$ while the divergence of $F$ does not — so if $F=\pm\star F$ then $\sum_{\imath}\partial F_{\imath\jmath}/\partial R_{\imath}=\pm\sum_{\imath}\partial(\star F_{\imath\jmath})/\partial R_{\imath}=0$, and every self-dual finite-action field is automatically a source-free solution of the second-order equation. The non-abelian statement is the same with $\partial/\partial R_{\imath}$ replaced by $D_{\imath}=\partial/\partial R_{\imath}+i\kappa[\mathcal{A}_{\imath},\cdot]$: the Bianchi identity $D_{[\imath}F_{\jmath\rho]}=0$ is $\sum_{\imath} D_{\imath}\star F_{\imath\jmath}=0$, and self-duality turns it into the Yang–Mills equation $\sum_{\imath} D_{\imath}F_{\imath\jmath}=0$ — the converse is false.

Self-duality saturates the Bogomolny bound: the pointwise identity

$$
|F\mp\star F|^2=2\operatorname{tr}\Bigl(\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}\Bigr)\mp2\operatorname{tr}\Bigl(\sum_{\imath,\jmath}F_{\imath\jmath}\star F_{\imath\jmath}\Bigr)
$$

was verified symbolically on a generic Euclidean field strength for both signs; the left side is a sum of squares, so its integral is non-negative. With $\int\operatorname{tr}(\sum F\star F)=16\pi^2|\varrho|$ and the Euclidean action $S=\frac{1}{2g^2}\int\operatorname{tr}(\sum F F)$,

$$
S\ge\frac{8\pi^2}{g^2}|\varrho|,
$$

with equality if and only if $F=\pm\star F$.

What the bound buys: existence can be shown by solving a first-order rather than a second-order equation, which is what makes the BPST solution findable by hand; stability in a fixed sector needs no potential, because the bound comes from the topology and the coupling and not from a scalar self-interaction; and the action in a sector is fixed by the charge and the coupling alone, $S_{\min}=8\pi^2|\varrho|/g^2$, which is the number the weight $e^{-S}$ of the dilute gas puts in its exponent.

### 4. Do the framework's invariants supply the density?

The field-strength article identifies exactly two independent local, derivative-free invariants, the real and imaginary parts of the biquaternion norm,

$$
I_1=\vec E^2-\vec B^2,\qquad I_2=\vec E\cdot\vec B,\qquad \langle\tilde F\rangle_{\natural}=\tilde F\tilde F^{\natural}=-(I_1+2iI_2),
$$

and shows that any other algebraic invariant is a function of these two.

The abelian case: yes. From

$$
\sum_{\imath,\jmath}F_{\imath\jmath}\star F_{\imath\jmath}=4iI_2\ \text{(Lorentzian)},\qquad \sum_{\imath,\jmath}F_{\imath\jmath}\star F_{\imath\jmath}=4I_2\ \text{(Euclidean)},
$$

both recomputed from the component convention, the imaginary part of the biquaternion norm, which is $I_2$, *is* the Pontryagin density up to the stated constant — a genuine affirmative finding, since in the Maxwell sector the topological density is not foreign to the framework's invariant theory but is one of its two invariants.

The non-abelian case: no, and the reason is a rank-two limitation. The density $\operatorname{tr}(F\wedge F)$ needs two things the abelian density does not, the wedge of two algebra-valued two-forms and the matrix trace; the wedge is available — the parent packs the components into the single biquaternion $\mathcal{F}=\frac12\sum_{\imath,\jmath}F_{\imath\jmath}\bar e_{\imath}e_{\jmath}$ — but the trace is not, and the biquaternion norm that produces $I_1$ and $I_2$ is the wrong bilinear for it, being a rank-two bilinear of a single algebra element. The representative also fails to transform as a bivector,

$$
\mathcal{F}\ \longmapsto\ \mathcal{F}_2=\tfrac12\sum_{\imath\jmath}\bigl(\tilde UF_{\imath\jmath}\tilde U^{-1}\bigr)\bar e_{\imath}e_{\jmath}\ne\tilde U\mathcal{F}\tilde U^{-1},
$$

so its biquaternion norm is not invariant: checked numerically on a random $\mathrm{SU}(2)$-valued two-form and a random $\mathrm{SU}(2)$ element, $\langle\mathcal{F}\rangle_{\natural}$ changed from $17.1838$ to $17.3970$, while the matrix-trace density $\operatorname{tr}(\sum F\star F)$ was invariant to machine precision, $-24.6702$ before and after.

This is where the rank-two limitation meets the topological density: a single biquaternion cannot carry a rank-two tensor, and the same limitation appears here in the algebra direction, since the density needs a bilinear carrying a second algebra index that the biquaternion norm does not have. A final remark on the primitive: the abelian $J_{\mathrm{CS},\imath}$ is a four-component object, so the four-vector sector has room to carry it and its divergence is the invariant density — but it is representative-dependent, so the invariant content is $I_2$ and not the current, and the non-abelian $\Omega_{\mathrm{CS}}$, being covariant rather than invariant, is further from the invariant calculus still.

### 5. The BPST instanton

On the Euclidean slice with the $\mathrm{SU}(2)$ basis $T_a=\tfrac12\vec e_a$, $a=1,2,3$,

$$
[T_a,T_b]=\epsilon_{abc}T_c,\qquad 2\operatorname{S}(T_aT_b)=-\tfrac12\delta_{ab},
$$

the second following from $\vec e_a=-i\sigma_a$ and $\operatorname{tr}(\sigma_a\sigma_b)=2\delta_{ab}$, and with $\mathcal{A}_{\imath}=\sum_a\mathcal{A}_{\imath a}T_a$, $\tilde{\mathcal{F}}=\tilde\nabla_\Phi\mathcal{A}+\tfrac12[\mathcal{A},\mathcal{A}]$, the instanton is

$$
\mathcal{A}_{\imath a}(x)=2\sum_{\jmath}\varsigma_{\mathrm{thf},\imath\jmath a}\frac{x_{\jmath}}{r^2+\rho^2},\qquad r^2=x_4^2+x_1^2+x_2^2+x_3^2,
$$

with $\varsigma_{\mathrm{thf}}$ the self-dual 't Hooft symbols ($\varsigma_{\mathrm{thf},jka}=\epsilon_{ajk}$, $\varsigma_{\mathrm{thf},4ka}=\delta_{ak}$, $\varsigma_{\mathrm{thf},k4a}=-\delta_{ak}$), $\rho>0$ the radius, and $x_4=\tau$ the Euclidean time; replacing $\varsigma_{\mathrm{thf}}$ by the anti-self-dual $\bar\varsigma_{\mathrm{thf}}$ gives the anti-instanton.

Checked by substitution, not quoted: at $x=(0.4,-1.2,0.7,1.5)$ with $\rho=0.6$, the curvature formed by central finite differences gives $F_{\imath\jmath}=+\star F_{\imath\jmath}$ for every pair with residual $\max|F-\star F|\approx2\times10^{-11}$ using $\varsigma_{\mathrm{thf}}$, and $F_{\imath\jmath}=-\star F_{\imath\jmath}$ with residual $\max|F+\star F|\approx2\times10^{-11}$ using $\bar\varsigma_{\mathrm{thf}}$; in both cases the equation of motion $\tilde D\tilde F=\tilde\nabla_\Phi\tilde F+[\mathcal{A},\tilde F]=0$ holds to $\max|\tilde D\tilde F|\approx5\times10^{-7}$ at step $10^{-5}$.

The residual in the self-duality check is at the level of the arithmetic and the residual in the equation-of-motion check is the expected finite-difference error, so the solution is genuine. The self-dual configuration has $|\varrho|=1$ (with Hermitian generators and $\varrho=(1/8\pi^2)\int\operatorname{tr}(F\wedge F)$ the self-dual representative has $\varrho=+1$), and by the saturated bound its action is

$$
S=\frac{8\pi^2}{g^2},
$$

with $g$ the connection coupling. The radius $\rho$ does not appear in the action: it is a modulus, and its constancy is the conformal invariance of the Euclidean theory. The moduli of a single instanton are the five translation and dilatation parameters $(x_0,\rho)$ together with the three global $\mathrm{SU}(2)$ orientations, and it is this eight-dimensional family that the framework's instanton sector carries.

One convention point, because it is an effect of the sign: the parent's curvature carries an explicit factor $i$ in the commutator, $F_{\imath\jmath}=\partial\mathcal{A}_{\jmath}/\partial R_{\imath}-\partial\mathcal{A}_{\imath}/\partial R_{\jmath}+i\kappa[\mathcal{A}_{\imath},\mathcal{A}_{\jmath}]$, tied to the $ir'_t$ structure; on the Euclidean slice the curvature is written without it, with the $i$ dropped or absorbed into Hermitian generators and a real coupling, and keeping the Lorentzian factor literally on anti-Hermitian $\mathcal{A}_{\imath}$ with $\kappa=1$ the BPST configuration is not a solution.

The biquaternion packaging is the parent's $\mathcal{F}=\tfrac12\sum_{\imath,\jmath}F_{\imath\jmath}\bar e_{\imath}e_{\jmath}$: the representative is a single biquaternion, so the instanton has a biquaternionic form and self-duality can be read as a condition on it — but its invariant content is the matrix trace, not the biquaternion norm, so the instanton is expressible in the framework while its charge is computed by the one bilinear the framework's invariant calculus does not supply.

### 6. Solitons: what stability requires

A soliton is a static, finite-energy, localised solution of the Lorentzian field equations that is *stable*: one a small perturbation cannot disperse. The last clause is the substance — a static solution can always be perturbed in the direction of a modulus or a decaying mode, and a localised configuration with no conserved obstruction generally radiates away, so stability must be *argued*.

The two standard arguments. Topological sector: a charge $\varrho$ is topological when it takes discrete values and cannot change under any continuous finite-energy deformation, so a configuration with $\varrho\ne0$ cannot relax to the vacuum — the magnetic flux

$$
\varrho_m\propto\oint_{S^2}\vec B\cdot d\vec A
$$

is an integer because it is the degree of a map $S^2\to S^2$ (or $S^2\to\mathrm{U}(1)$), so $\pi_2(S^2)=\mathbb{Z}$, and a configuration with $\varrho_m=1$ cannot be deformed into one with $\varrho_m=0$ — but a topological sector alone only forbids decay to the vacuum, not infinite energy, since a charge-carrying configuration can still have a singular core, which is exactly the framework's singular point configuration.

Bogomolny bound: a bound $E\ge|\varrho|$ with equality for a first-order equation both proves stability and identifies the equation, by the same completing of the square used for the instanton — the cleanest illustration being the one-dimensional kink of the $\xi^4$ model,

$$
E=\int dx\Bigl[\tfrac12(\partial\xi/\partial R_x)^2+\tfrac{\digamma_{\mathrm{qt}}}{4}(\xi^2-v^2)^2\Bigr],\qquad W(\xi)=\sqrt{\tfrac{\digamma_{\mathrm{qt}}}{2}}\Bigl(v^2\xi-\tfrac13\xi^3\Bigr),
$$

for which

$$
\tfrac12\Bigl(\partial\xi/\partial R_x\mp\sqrt{\tfrac{\digamma_{\mathrm{qt}}}{2}}(v^2-\xi^2)\Bigr)^2=\tfrac12(\partial\xi/\partial R_x)^2+\tfrac{\digamma_{\mathrm{qt}}}{4}(\xi^2-v^2)^2\mp\partial W/\partial R_x,
$$

verified symbolically by expanding both sides, so that

$$
E\ge|W(v)-W(-v)|=\frac{2\sqrt{2\digamma_{\mathrm{qt}}}}{3}v^3,
$$

with equality if and only if $\partial\xi/\partial R_x=\pm\sqrt{\digamma_{\mathrm{qt}}/2}(v^2-\xi^2)$ — the bound saturated by the kink, whose stability is therefore proved and not merely conjectured. The bound needs two ingredients: a potential with degenerate minima, and a first-order equation the configuration satisfies, with the energy functional containing the potential in the combination that completes the square.

The framework's situation: its Lorentzian field content is the abelian Maxwell field, the non-abelian connection and the free scalar field; the Maxwell and non-abelian sectors are connections alone, their static finite-energy content exhausted by the Coulomb field and its singular point limit, and neither has a potential in which a Bogomolny square could be completed; the scalar sector is a *free* massive field with no self-interaction, hence no degenerate vacua and no kink.

Consequently: the framework has a topological charge but no finite-energy configuration carrying it — $\varrho_m$ is genuinely topological, but its only representative is a singular point configuration with divergent energy, and no smooth finite-energy representative with $\varrho_m\ne0$ was exhibited — and it has no Bogomolny bound for a soliton, because there is no energy functional containing a potential to complete the square, so there is no configuration this article can call a stable soliton, and it calls none.

This is a gap in the field content, not a defect in the algebra: $\mathbb{B}$ and its subspaces are capable of carrying a scalar, a connection and a potential, and what is missing is a potential in the theory as developed. And the instanton and the soliton are not two cases of one construction: the instanton comes from a *first-order* Euclidean condition whose power is that it replaces the equation of motion, while the soliton would come from a *second*-order Lorentzian one.

## Five-Sentence Summary

1. Instanton and soliton are different objects, because $\star^2=+1$ on the Euclidean slice gives real self-dual two-forms while $\star^2=-1$ on the Lorentzian one forces any real self-dual $F$ to vanish.
2. The charge $\varrho=(1/8\pi^2)\int\operatorname{tr}(F\wedge F)$ is an integer by $\pi_3(\mathrm{SU}(2))=\mathbb{Z}$, its density is a total derivative, it is metric independent, and it admits no abelian representative on $\mathbb{R}^4$.
3. Self-duality plus Bianchi gives the equation of motion and saturates $S\ge8\pi^2|\varrho|/g^2$, with the BPST solution reaching $|\varrho|=1$, $S=8\pi^2/g^2$ and an eight-dimensional moduli space, verified by substitution to $2\times10^{-11}$ and $5\times10^{-7}$.
4. The abelian density is $I_2$ up to a constant, but the non-abelian one needs the matrix trace that the rank-two biquaternion norm does not supply, the norm changing from $17.1838$ to $17.3970$ where the trace stays at $-24.6702$.
5. The framework has a topological charge but no finite-energy configuration to carry it and no potential for a Bogomolny bound, so it has no soliton, though the kink bound itself would give $2\sqrt{2\digamma_{\mathrm{qt}}}\,v^3/3$.

## One-Sentence Version

The framework's instanton sector is real — a BPST solution inside its $\mathrm{SU}(2)$ with charge one and action $8\pi^2/g^2$, its abelian charge density being the invariant $I_2$ — while its soliton sector is empty, since a topological charge exists with no finite-energy carrier and no potential exists to bound.

## What This Simplification Omits

- The summary, the notation table, further reading, and the cross-references to the non-abelian-connection, field-strength, Wick-rotation and dilute-gas articles; the Jackiw–Nohl–Rebbi–'t Hooft ansatz in quaternionic form with $\partial g/\partial r'_t+D_3g+|g|^2=0$ and its relation to the Fueter-type operator; and the Skyrme-model comparison.

Kept: the claim with the BPST charge and action; the Euclidean/Lorentzian distinction with $\star^2=\pm1$ and the $ir'_t$ remark; the Lorentzian gradient and d'Alembertian with the $R_t$ sign; the Wick-rotated elliptic operator; the component reading $\vec B=\pm\vec E$; the zero-field warning; the Riemann–Silberstein remark; the charge display with $\varrho\in\mathbb{Z}$ and $\pi_3(\mathrm{SU}(2))=\mathbb{Z}$; the density and the matrix-trace versus informational-reduction distinction; the abelian density display with $2iI_2$ and $2I_2$; the pseudoscalar statement with $I_1$ and $I_2$; the total-derivative identity with $J_{\mathrm{CS}}$ and the symbolic verification; gauge dependence of the current; the non-abelian Chern–Simons form and the surface integral; the deformation argument; the no-abelian-instanton trap with $H^2(S^4;\mathbb{Z})=0$ and $\mathbb{CP}^2$; metric independence and conformal invariance; the self-duality display; the Bianchi-implies-divergence-free step and the covariant version; the Bogomolny pointwise identity; $S\ge8\pi^2|\varrho|/g^2$; the three things the bound buys; $I_1$, $I_2$ and the norm display; the abelian $4iI_2$ and $4I_2$; the wedge-available/trace-unavailable argument; the non-transforming representative display; $17.1838\to17.3970$ against $-24.6702$; the rank-two limitation; the primitive remark; the $\mathrm{SU}(2)$ basis with $2\operatorname{S}(T_aT_b)=-\tfrac12\delta_{ab}$; the BPST display with 't Hooft symbols and $\rho$; all three numerical checks with the sample point and radius; $|\varrho|=1$ and $S=8\pi^2/g^2$; the five-plus-three moduli; the convention point about the $i$; the biquaternion packaging; the definition of a soliton; both stability arguments with $\pi_2(S^2)=\mathbb{Z}$ and the flux; the kink energy with $\digamma_{\mathrm{qt}}$, $W(\xi)$ and $2\sqrt{2\digamma_{\mathrm{qt}}}v^3/3$; the two required ingredients; and the whole no-soliton conclusion with the algebra-versus-content distinction and the first-order/second-order contrast.
