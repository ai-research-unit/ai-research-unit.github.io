# __The Higgs Mechanism as an Erasure of Information in Biquaternionic Form (simplified)__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics/the-higgs-mechanism-as-an-erasure-of-information-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The word "erasure" is exact in one sense and misleading in another, and the distinction is the whole content: the phase of the scalar is erased from the observable description, because before the breaking the scalar has a radial and an angular real field and after it the angular field is not an independent physical field, but the information in the phase is not destroyed — it reappears as the longitudinal polarisation of the connection, the degree of freedom a massless vector does not have and a massive vector does, so the total count is conserved and the mass $M_A=2\pi q v$ is an invariant record of what the vacuum did.

The two statements do not contradict each other because the phase is a *pure redundant direction*: a rotation of the phase is a local transformation, so two vacua differing by a phase are two descriptions of one configuration — the erasure is of the description, and the physics is relocated.

## The Load-Bearing Ideas

### 1. The symmetric phase: two real fields and a circle of minima

The framework's scalar is the complex central field $\tilde\Xi=\xi e_t$, whose invariant content is the single real combination $\xi^*\xi=\mathrm{Sc}[\tilde\Xi^*\tilde\Xi]=|\xi|^2$; the potential is

$$
V(\xi^*\xi)=\beta\Bigl(\xi^*\xi-\frac{v^2}{2}\Bigr)^2,\qquad\beta>0,
$$

whose minimum is the circle $|\xi|=v/\sqrt2$ — every point minimises $V$ and no point is preferred by the action, which is invariant under the central phase $\xi\mapsto\exp(i\theta_{\mathrm{cen}})\xi$, so the vacuum is a member of a degenerate family parametrised by the phase. Writing

$$
\xi(\tilde Q)=\frac{1}{\sqrt2}\bigl(v+h(\tilde Q)\bigr)\exp\bigl(i\theta_{\mathrm{gld}}(\tilde Q)\bigr),\qquad\theta_{\mathrm{gld}}:=\vartheta_{\mathrm{fld}}/v,
$$

with $h$ and $\vartheta_{\mathrm{fld}}$ real, exhibits the two real fields: $h$ the radial fluctuation, with mass $m_h^2=2\beta v^2$ from the curvature, and $\vartheta_{\mathrm{fld}}$ the angular fluctuation, with no potential term at all. The angle $\theta_{\mathrm{gld}}$ is real because field and vacuum value are both real with $v>0$, and dimensionless because the two have the same dimension.

Considered as a classical label the phase is a continuum — a function space, not a finite string of bits — and if it were a physical observable, choosing one vacuum would erase all of it. Two facts make the actual situation different: the phase is not an observable, since the action is invariant under the central phase and the phase acts trivially on a state $\tilde{Ϛ}_\Psi\in\mathbb{B}_\Psi$, by $\tilde{Ϛ}_\Psi\mapsto\digamma_{\mathrm{cph}}\tilde{Ϛ}_\Psi\digamma_{\mathrm{cph}}^\dagger=|\digamma_{\mathrm{cph}}|^2\tilde{Ϛ}_\Psi$; and the invariant content of the vacuum is a single number, since $\tilde\Xi\tilde\Xi^{*}=|\xi|^2e_t$ is the whole of it and is phase-independent — checked for the generic value $\xi=0.8-0.35i$ under rotations $\exp(i\theta_{\mathrm{cen}})$ at $\theta_{\mathrm{cen}}=0.3,\,1.7,\,-2.2$, unchanged to within $3\times10^{-16}$. So the erasure of the phase from the description erases nothing physical, and what the vacuum does carry, the magnitude $v$, is untouched.

### 2. The Hessian: rank one, one record and one erased label

In the two real fields, $\xi=\frac{1}{\sqrt2}(v+h)\exp(i\theta_{\mathrm{gld}})$ gives $\xi^*\xi=\tfrac12(v+h)^2$ and $V=\frac{\beta}{4}h^2(2v+h)^2=\beta v^2h^2+\beta vh^3+\frac{\beta}{4}h^4$, a function of $h$ alone — the phase does not appear. So the Hessian at the minimum, in the coordinates $(h,\vartheta_{\mathrm{fld}})$, is $\operatorname{diag}(2\beta v^2,0)$: rank one, the radial direction massive with $m_h^2=2\beta v^2$, the phase flat with zero curvature — recomputed by finite differences, where at $\beta=1$ and $v=1.3$ the second derivative along $h$ came out as $3.38000000$ against the prediction $2\beta v^2=3.38000000$, while the curvature along $\vartheta_{\mathrm{fld}}$ is identically zero.

The two numbers the interpretation needs: the rank is the number of directions with a restoring force, hence of massive fields — the directions in which the vacuum *records* a value, the mass being the record and the same for every point of the family; and the kernel is the number of flat directions, hence of would-be Goldstone modes — the directions *erased* from the description, because they are the coordinates along which the vacuum is degenerate. For a general breaking of $G$ to $H$ the count is the standard one: the number of flat directions equals the number of broken generators $\dim(G/H)$ — for $\mathrm{U}(1)\to1$, one — and the same number counts the connections that become massive. And the flat direction is not merely unrecorded but *unrecordable*: no curvature, hence no restoring force and no mass; a redundant coordinate, hence no observable and no measurement — the two properties coincide because the phase is both flat in the potential and a redundant direction.

### 3. The erasure is an explicit local transformation

Choose

$$
\Gamma(\tilde Q)=-\frac{1}{2\pi q\,v}\,\vartheta_{\mathrm{fld}}(\tilde Q),
$$

so that the covariant phase factor is $\exp(i\theta_{\mathrm{cph}})=\exp(-i\theta_{\mathrm{gld}})$ with $\theta_{\mathrm{cph}}:=q\,2\pi\Gamma$, and

$$
\xi\longmapsto\exp(i\theta_{\mathrm{cph}})\xi=\tfrac{1}{\sqrt2}(v+h)\exp(i\theta_{\mathrm{gld}})\exp(-i\theta_{\mathrm{gld}})=\tfrac{1}{\sqrt2}(v+h),
$$

which is the unitary fixing condition: the scalar is a single real field $h$, and the removal is effected entirely by a local transformation — which is what makes the erased object a redundant label rather than a physical field. The same transformation shifts the connection,

$$
A_{2,\imath}=A_{\imath}-\frac{\partial\Gamma}{\partial R_{\imath}}=A_{\imath}+\frac{1}{2\pi q\,v}\frac{\partial\vartheta_{\mathrm{fld}}}{\partial R_{\imath}},
$$

so that $\mathcal{A}_{\imath}=A_{\imath}+\frac{1}{2\pi q v}\partial_{\imath}\vartheta_{\mathrm{fld}}$ is invariant, and the mass term depends on it rather than on $A_{\imath}$ alone; the two terms are not separately physical. What appears as the removal of one field and the shift of another is one local transformation: the erasure and the modification are the same operation seen from the two ends — the mechanism *uses* the redundancy rather than suffering it.

### 4. Where the information goes: a conserved count

| Phase | Scalar | Connection | Total |
|---|---|---|---|
| Symmetric, $\langle\tilde\Xi\rangle=0$ | $2$ real, massless | $2$ transverse (massless) | $4$ |
| Broken, $\langle\lvert\xi\rvert\rangle=v/\sqrt2$ | $1$ real (radial $h$), massive | $3$ ($2$ transverse $+1$ longitudinal) | $4$ |

The balance $2+2=1+3$ is the conservation statement: one scalar mode ceased to be an independent physical field and one longitudinal polarisation was gained, and the two events are the same event — nothing created, nothing destroyed, the Goldstone mode *moved*.

The physical content of the relocation is the mass, and its derivation is the derivation of a record. At the constant vacuum $\xi=v/\sqrt2$ — the unitary condition, where $\mathcal{A}_{\imath}=A_{\imath}$ — the ordinary derivative vanishes and

$$
D_{\imath}\xi\Big|_{\mathrm{vac}}=2\pi i\,qA_{\imath}\frac{v}{\sqrt2},
$$

so the invariant kinetic term becomes a quadratic form in the connection,

$$
-\sum_{\imath,\jmath}g_{\imath\jmath}(D_{\imath}\xi)^*(D_{\jmath}\xi)\Big|_{\mathrm{vac}}=-\frac{q^2v^2}{2\,\frac{1}{4\pi^2}}\,\mathrm{Sc}\bigl(\tilde A_\Phi^{\natural}\tilde A_\Phi\bigr),
$$

the last step using the material-sector reality condition $\tilde A_\Phi\in\mathbb{B}_\Phi$, which makes $\sum_{\imath,\jmath}g_{\imath\jmath}A_{\imath}^*A_{\jmath}=A_0^2+\vec A^2=\langle\tilde A_\Phi,\tilde A_\Phi\rangle_{\natural}$ — the two sides would differ for a connection with four unconstrained complex components — hence

$$
M_A^2=(2\pi)^2q^2v^2,\qquad M_A=2\pi q\,v,
$$

recomputed by two independent routes on the non-axis-aligned connection $A_0=0.37i$, $A_1=0.82$, $A_2=-0.51$, $A_3=0.29$ — $A_0$ imaginary and the rest real, as $\mathbb{B}_\Phi$ requires — at $\kappa=2\pi q=0.7$ and $v=1.3$. The mass is the record of the breaking: the vacuum family is a circle, but every member yields the same $v$ and hence the same mass — the surviving information is one invariant number, and the phase information the erasure removed was never physical.

### 5. The map: *-unitary on the whole, many-to-one on the observables

On the full degrees of freedom the passage from symmetric to broken is reversible: the local transformation is implemented by a $*$-unitary (the central phase), acting by conjugation on the combined state space, and relative entropy is invariant under such a map,

$$
S\bigl(U\tilde{Ϛ}_{\Psi,1}U^\dagger\,\big\|\,U\tilde{Ϛ}_{\Psi,2}U^\dagger\bigr)=S\bigl(\tilde{Ϛ}_{\Psi,1}\|\tilde{Ϛ}_{\Psi,2}\bigr),
$$

checked on explicit superpositions with Bloch vectors $\vec s_\Psi=(0.41,-0.52,0.23)$ and $\vec s=(-0.33,0.61,0.47)$ under a rotation by $2.0$ radians about the axis $(0.55,0.31,-0.77)$. Restricted to the invariant observables the map is not invertible: the phase is projected out, so distinct full descriptions differing by a phase give the same observable content — the map is $*$-unitary on the total space and many-to-one on the base, and its information loss is exactly the information in the fibre, which is zero because the fibre is an orbit.

Three cases then separate: *redundancy*, where the fibre is an orbit carrying no physical information and nothing is erased; *loss*, where the fibre is non-trivial and its elements are distinct configurations no representative recovers and no record survives, as in confinement; and *relocation*, this article's case, where the fibre is an orbit but the mechanism's action produces a physical record, the mass, and the count is conserved. The test separating relocation from loss is whether the erasure leaves an invariant record — the Higgs mechanism does, in $M_A$ and $m_h$; confinement does not. The test separating relocation from mere redundancy is whether the erasure has a physical consequence.

### 6. The vacuum as a stable record, and the Landauer comparison

The broken vacuum is a stable record: a definite $|\xi|$, a definite mass spectrum, a definite set of invariant observables. The massive variable is the one whose measurement is stable; the phase is not a variable at all because it is representative. The formal structure resembles decoherence — a preferred subalgebra, an idempotent-looking reduction — but the mechanism differs: in decoherence the pointer basis is selected by interaction with an environment and coherences decay because the environment records them; here the stable variables are selected by the structure and the potential, and no environment is involved.

Landauer's principle states that erasing one bit in contact with a bath at temperature $T$ dissipates at least $T\ln2$, because the information must go somewhere; the Higgs erasure does not incur that cost, and the reason is the thesis — the object erased is a redundant coordinate, not a record, and a redundant coordinate is not the kind of thing that must go somewhere. A caution: if the phase were a *physical* (global) variable rather than a redundant coordinate, the apparent erasure would be the *reset* of a record — a map taking the variable to a standard value whatever its prior value, exactly the operation Landauer prices — and the mechanism would be genuinely dissipative.

### 7. What the framework supplies and does not supply

Supplied by the algebra and recomputed here: the complex central scalar with its single invariant combination, checked to $3\times10^{-16}$; the degenerate circle of vacua and the $*$-unitary elimination of the phase, which is the redundancy the mechanism spends; and the identification of the phase as the coordinate of the orbit. Transcribed from standard physics: the mechanism itself, the Goldstone theorem and its count, the balance $2+2=1+3$, the unitary condition, the Proca mass form, the longitudinal polarisation, and Landauer's principle. Not supplied: a non-abelian or electroweak Higgs mechanism — the framework's scalar is a singlet of the $\mathrm{SU}(2)$ factor and a central scalar cannot break $\mathrm{SU}(2)$; there is no electroweak doublet, no hypercharge assignment, and no constructed Yukawa coupling to the chiral fermions; and the radial mass depends on $\beta$, which the framework does not fix. No prediction distinguishing the interpretation from standard scalar electrodynamics is derived: the mechanism is standard, the interpretation is the framework's.

## Five-Sentence Summary

1. The scalar potential has a circle of minima at $|\xi|=v/\sqrt2$ and a Hessian of rank one — $2\beta v^2$ along the radial field $h$, zero along the phase — so the count of records is one and the count of erased labels is one, and the flat direction is unrecordable as well as unrecorded.
2. The erasure is an explicit local transformation $\Gamma=-\vartheta_{\mathrm{fld}}/(2\pi q v)$ that puts the scalar into the single real field $h$ and shifts the connection so that $\mathcal{A}_{\imath}=A_{\imath}+\frac{1}{2\pi q v}\partial_{\imath}\vartheta_{\mathrm{fld}}$ is invariant — one operation seen from two ends.
3. Nothing is lost: the count balances as $2+2=1+3$, the phase's degree of freedom reappearing as the longitudinal polarisation, and the mass $M_A=2\pi q v$ with $M_A^2=(2\pi)^2q^2v^2$ is the invariant record every point of the circle yields.
4. The map is $*$-unitary on the full degrees of freedom and many-to-one on the observables, so the loss is exactly the information in an orbit — zero — which makes the case a relocation, distinct from confinement's genuine loss and from mere redundancy.
5. The vacuum is a stable record selected by structure rather than environment, so the erasure costs no $T\ln2$: a redundant coordinate need not go anywhere, and only if the phase were a physical variable would the operation be a Landauer-priced reset.

## One-Sentence Version

The Higgs mechanism erases a redundant coordinate and not a record — the phase disappears from the description while its degree of freedom reappears as the connection's longitudinal polarisation, leaving the mass as the invariant record of a count that never changed.

## What This Simplification Omits

- The summary, notation table, further reading, the six open questions, the citation list of nine companion articles, and the detailed discussion of the channel's $*$-unitary action beyond its statement and one check.

Kept: the claim with $M_A=2\pi qv$ and $v/\sqrt2$; the redundancy resolution; the potential with $\beta>0$ and the circle; the doublet parametrisation with $\theta_{\mathrm{gld}}=\vartheta_{\mathrm{fld}}/v$; both masses; the classical-continuum remark; the two non-observability facts with the $\digamma_{\mathrm{cph}}$ action; the $3\times10^{-16}$ check at $\xi=0.8-0.35i$; the potential expansion and Hessian with rank one; the $3.38000000$ finite-difference check at $\beta=1$, $v=1.3$; the rank/kernel reading and the $\dim(G/H)$ count; the unrecordable argument; the full local transformation with $\Gamma$, $\theta_{\mathrm{cph}}$, the unitary condition and the connection shift; the invariant combination; the redundancy-use remark; the full degree-of-freedom table and $2+2=1+3$; the vacuum derivative; the kinetic-term quadratic form with the reality condition; $M_A^2$ and $M_A$ with the numerical connection and $\kappa=0.7$, $v=1.3$; the record reading; the relative-entropy invariance with the Bloch vectors and the $2.0$-radian rotation; the fibre/quotient argument; the redundancy/loss/relocation triad with both tests; the stable-record and decoherence contrast; the Landauer comparison with $T\ln2$ and the reset caution; and the supplied/transcribed/not-supplied ledger with the $\beta$ and non-abelian gaps.
