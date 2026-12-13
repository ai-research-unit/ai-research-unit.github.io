# __The Minimal Coupling in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-minimal-coupling-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A symmetry that holds globally — the same at every point — can be promoted to one that holds locally at the price of introducing a new field, the connection, and replacing the ordinary derivative by a covariant derivative whose curvature is the field strength; in this algebra the global symmetry is the phase $\exp(i\theta_{\mathrm{cen}})$ of the centre $\mathbb{B}_{C}$, whose $*$-unitary part is $\mathrm{U}(1)$, so the redundancy of the biquaternionic Maxwell field is not an extra assumption but the local form of that global symmetry, and the potential biquaternion $\tilde A_{\Phi}$ is the connection it forces.

## The Load-Bearing Ideas

### 1. The global phase is a symmetry of the centre

The centre of $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ — the elements commuting with every biquaternion — is the complex scalar line through $e_{t}$, the largest set that can multiply a field from either side without ambiguity of order; its $*$-unitary elements are the phases $\digamma_{\mathrm{cph}}=\exp(i\theta_{\mathrm{cen}})$ with $\theta_{\mathrm{cen}}\in\mathbb{R}$, since $\lvert\exp(i\theta_{\mathrm{cen}})\rvert=1$, forming $\mathrm{U}(1)$. Because $\digamma_{\mathrm{cph}}$ is central and constant it passes through the gradient, $\tilde\nabla_{\Phi}(\digamma_{\mathrm{cph}}\tilde\Xi)=\digamma_{\mathrm{cph}}\tilde\nabla_{\Phi}\tilde\Xi$ with $\tilde\nabla_{\Phi}\digamma_{\mathrm{cph}}=0$, so every equation built from $\tilde\nabla_{\Phi}$ and central scalars is invariant — in particular $\tilde\nabla_{\Phi}\tilde\Xi=0$. Two fields carry it and both survive the mass, because the mass term is linear in the field: the complex scalar $\tilde\Xi=\xi_{\mathrm{cph}}e_{t}$ obeying $(\Box_{\Phi}-4\pi^{2}\nu_{m}^{2})\tilde\Xi=0$, and the biquaternion Dirac chiral pair, whose massless lines are $\tilde\nabla_{\Phi}\tilde\Xi_{R}=0$ and $(\tilde\nabla_{\Phi})^{\natural}\tilde\Xi_{L}=0$ and whose massive form is the value-mixing pair $\tilde\nabla_{\Phi}\tilde\Xi_{R}=2\pi\nu_{m}\tilde\Xi_{L}$, $(\tilde\nabla_{\Phi})^{\natural}\tilde\Xi_{L}=2\pi\nu_{m}\tilde\Xi_{R}$ — the mass playing a distinguished role only for the *axial* symmetry, not the phase symmetry.

### 2. Localising it forces the connection

Let the phase depend on the point, $\digamma_{\mathrm{cph}}(\tilde Q)=\exp(i\theta_{\mathrm{cph}}\tilde Q)$ with $\theta_{\mathrm{cph}}:=\kappa\Gamma$, where $\Gamma=\Gamma(\tilde Q)$ is a real scalar function and $\kappa$ the coupling. The product rule and the chain rule give $\tilde\nabla_{\Phi}\digamma_{\mathrm{cph}}=i\kappa\digamma_{\mathrm{cph}}\tilde\nabla_{\Phi}\Gamma$ and hence $\tilde\nabla_{\Phi}(\digamma_{\mathrm{cph}}\tilde\Xi)=\digamma_{\mathrm{cph}}\tilde\nabla_{\Phi}\tilde\Xi+i\kappa\digamma_{\mathrm{cph}}(\tilde\nabla_{\Phi}\Gamma)\tilde\Xi$: the equation $\tilde\nabla_{\Phi}\tilde\Xi=0$ is *not* preserved by a local phase, and the second term is exactly the cost of making the symmetry local — the term that forces a new field. Introduce a biquaternion-valued $\tilde A_{\Phi}$ and the covariant derivative $D\tilde\Xi:=\tilde\nabla_{\Phi}\tilde\Xi+i\kappa\tilde A_{\Phi}\tilde\Xi$ (multiplication on the left), and let the new field transform as

$$
\tilde A_{\Phi,2}=\tilde A_{\Phi}-\tilde\nabla_{\Phi}\Gamma .
$$

Then $D_{2}(\digamma_{\mathrm{cph}}\tilde\Xi)=\digamma_{\mathrm{cph}}D\tilde\Xi$: the two $\tilde\nabla_{\Phi}\Gamma$ terms cancel and the centrality of $\digamma_{\mathrm{cph}}$ moves it to the left, so $D\tilde\Xi=0$ holds in every representative when it holds in one — the symmetry is localised, and the price is $\tilde A_{\Phi}$ and $D$. This is exactly the local transformation of the parent Maxwell article, so the Maxwell redundancy is derived, not posited. Two qualifications: the phase function must have constant imaginary part to keep $\tilde A_{\Phi,2}$ in $\mathbb{B}_{\Phi}$ — for real $\Gamma$ the scalar coefficient $\partial\Gamma/\partial R_{t}=-i\partial\Gamma/\partial r'_{t}$ is purely imaginary while the vector coefficients are real, which is the membership condition — and $\kappa$ is a parameter measuring the field's charge, which the algebra does not supply; setting $\kappa=0$ restores the global theory.

### 3. The field strength is the curvature

With $\tilde F=\mathrm{Vect}((\tilde\nabla_{\Phi})^{\natural}\tilde A_{\Phi})$ the exact identity is $\tilde F=\frac12\sum_{\imath\jmath}F_{\imath\jmath}\bar e_{\imath}e_{\jmath}$ with $F_{\imath\jmath}=\partial A_{\jmath}/\partial R_{\imath}-\partial A_{\imath}/\partial R_{\jmath}$, and in the abelian case, where the coefficients are complex scalars and commute,

$$
[D_{\imath},D_{\jmath}]=i\kappa\Bigl(\frac{\partial A_{\jmath}}{\partial R_{\imath}}-\frac{\partial A_{\imath}}{\partial R_{\jmath}}\Bigr)=i\kappa F_{\imath\jmath},
$$

so the field strength is the commutator of two covariant derivatives contracted with the biquaternion basis, $\tilde F=\frac{1}{2i\kappa}\sum_{\imath\jmath}[D_{\imath},D_{\jmath}]\bar e_{\imath}e_{\jmath}$ — the precise sense in which the field strength is the curvature: the curvature measures the failure of covariant derivatives to commute. Because $\tilde F$ is constructed from $\tilde A_{\Phi}$, the two homogeneous Maxwell equations hold identically — the magnetic field is $\vec B=\mathrm{rot}\,\vec A$ so $\mathrm{div}\,\vec B=0$, and $\vec E=-\partial\vec A/\partial r'_{t}-\vec\nabla_{\Phi}\xi_{\mathrm{scp}}$ so Faraday's law holds; in form language $dF=d^{2}A=0$, the homogeneous pair being the Bianchi identity and automatic, not independent equations of motion. The overall constant in the two boxed formulas depends on the convention for $\kappa$ and the normalisation of $\tilde A_{\Phi}$; the structural content is the identity of the objects. And the reason the identification is structural rather than accidental: a 2-form in four dimensions has six independent components, and the vector part of $\mathbb{B}$ has exactly six real dimensions.

### 4. What the transformation leaves: one coordinate, five invariants

**In the polar word $\tilde\Xi=\varrho\exp(i\theta_{\mathrm{cph}})\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rap}},\vec u_{\mathrm{rap}})\tilde u_{\mathrm r}$ the local transformation moves exactly one coordinate**: $\theta_{\mathrm{cph}}\mapsto\theta_{\mathrm{cph}}+\kappa\Gamma$ with $\tilde A_\Phi\mapsto\tilde A_\Phi-\tilde\nabla_\Phi\Gamma$, while $\varrho$, the boost and the rotor are fixed — a central scalar phase cannot change a modulus, a rapidity, or turn a rotor.

**The kinetic momentum is the invariant, and neither piece of it is.** The covariant wavevector $\tilde\Upsilon_{\Phi,\mathrm{gco}}=\tilde\nabla_\Phi\theta_{\mathrm{cph}}+\kappa\tilde A_\Phi$ is unchanged because the two shifts cancel; the phase gradient alone and the potential alone are both representative-dependent, so **only their sum is a field of the chart**.

**The curvature is the invariant of the invariant**: $D^{\natural}D=\sum_{\imath} D_{\imath}^{2}+i\kappa\tilde F$, and $\tilde F$ survives the transformation because a gradient can be absorbed and a field strength cannot. The list is therefore $\varrho$; rapidity and its axis; rotor and its axis; $\tilde\Upsilon_{\Phi,\mathrm{gco}}$; $\tilde F$ — and $\theta_{\mathrm{cph}}$ is not on it. **The three frame factors are exactly the invariant part of the decomposition and the phase is exactly the representative-dependent part**, which the element form cannot say because it has no coordinates to split.

**A negative consequence worth stating.** The connection is central, so it cannot reach inside the product and change the rotor's factor: the spin's transport is the free one, and **the magnetic moment is not a rotor rotation in this chart** — Larmor precession appears here as no rotor equation at all, only as the composition of the rotor's own rate with the frame's transport. That composition is Thomas precession.

### 5. Maxwell is one instantiation, and the redundancy survives the principle

The connection $\tilde A_{\Phi}$, its transformation law, the scalar part $S=\mathrm{Sc}((\tilde\nabla_{\Phi})^{\natural}\tilde A_{\Phi})$ and $\tilde F$ are the objects of the Maxwell article, so the single equation $\tilde\nabla_{\Phi}\tilde F=-Z\tilde J_{\Phi}$ is the sourced curvature equation of the abelian connection, and its integrability condition $\mathrm{Sc}((\tilde\nabla_{\Phi})^{\natural}(Z\tilde J_{\Phi}))=0$ — biquaternionic charge conservation — is the consistency condition of that equation. The redundancy is not removed by the principle: the Lorenz condition $S=0$ is a *choice* setting the scalar part to zero, and the quantization article finds the framework cannot fix the representative — the Legendre transform is singular, with the primary constraint $\mathrm{Sc}(\tilde\pi_{\mathrm{id}})\approx0$ and the secondary Gauss law $\mathrm{Sc}((\tilde\nabla_{\Phi})^{\natural}\tilde\pi_{\mathrm{id}})\approx0$, both first class and generating the local transformations. The two results are complementary and consistent: the minimal coupling explains the *origin* of the connection and its redundancy, and the quantization article shows the redundancy is not an artifact the algebra can eliminate; neither supplies a principle fixing the representative. The sector question is not resolved: the potential sits in $\mathbb{B}_{\Phi}$ while the canonical momentum biquaternion sits in $\mathbb{B}_{\Psi}$, and the phase lives in the centre, which is shared by both sectors — so the straddle is inherited, not explained.

### 6. What the algebra supplies, and what it only transcribes

| the algebra supplies | it only transcribes | it is interpretation |
|---|---|---|
| a canonical abelian group, the $*$-unitary part of the centre, attached without a choice of representation | the global-to-local argument itself, which is standard | reading $\tilde A_{\Phi}$ as a connection on a bundle |
| a home for the curvature: six real dimensions for a six-component 2-form | the value of the coupling $\kappa$ | reading $\tilde F$ as its curvature |
| preservation of $\mathbb{B}_{\Phi}$ for real phase functions | the principle fixing the representative | — |
| the same scalar imaginary $i$ for the phase and for $ir'_{t}$ (an observation, flagged as a gap) | — | — |

The last row is worth its caveat: in the standard formulation the $\mathrm{U}(1)$ of electromagnetism and the $i$ of the $ir'_{t}$ device are unrelated, and here they are the same element of $\mathbb{B}$; because the phase is central it commutes with everything, and it is not yet established that the shared generator carries content rather than being an artifact of writing both structures in one algebra. The bundle picture is a consistent geometric interpretation of an algebraic content — the transformation law, the covariance, the curvature identities — and the commutator identity is what makes it precise; the algebra does not by itself force it.

### 7. The non-abelian gap

If the connection is algebra-valued, the multiplications no longer commute and the curvature acquires a commutator term, $F_{\imath\jmath}=\partial A_{\jmath}/\partial R_{\imath}-\partial A_{\imath}/\partial R_{\jmath}+i\kappa[A_{\imath},A_{\jmath}]$, with $D_{\imath}D_{\jmath}\tilde\Xi-D_{\jmath}D_{\imath}\tilde\Xi=i\kappa F_{\imath\jmath}\tilde\Xi$. No enlargement of the algebra is needed to write it, but the commutator algebra of $\mathbb{B}$ is $\mathfrak{gl}(2,\mathbb{C})$, not a compact simple algebra: to land on something like $\mathrm{SU}(2)$ one must impose anti-Hermiticity and tracelessness on the connection — the algebra supplies the non-commutativity but not the compactness, and whether the needed reality conditions are natural here is left open.

### 8. Why the prescription attaches to the pair and not to the two-sided form

There are two Dirac equations on the algebra, and the prescription reaches only one of them. The reason is not a preference: **the two-sided form has no continuous central phase symmetry at all**.

Send $F\mapsto\digamma F$ with $\digamma$ central and constant. The derivative term scales by $\digamma$; the antilinear mass term scales by $\bar\digamma$, because conjugation is what it acts with. The two agree only for real $\digamma$, so the invariance group is the **real rescalings** $r\in\mathbb{R}^{\times}$ — no phase in it.

**No phase, no connection.** Making a symmetry local means a covariant derivative whose transport is a complex phase. On the two-sided form there is no circle to localize, so $\tilde\nabla\mapsto\tilde\nabla+(\text{connection})$ cannot be applied; coupling that form is a different construction.

**The mass term is the diagnostic.** The antilinear term is the only term that conjugates, and conjugation is exactly what turns $\digamma$ into $\bar\digamma$. So the obstruction is carried by the term the pair does not have, and the biquaternion form of the coupling is **not fixed by the free equation alone** — the coupling follows the symmetry group, and the two forms have different ones.

## What the Article Does Not Claim

- It does not claim the algebra forces the bundle picture: the geometric reading is interpretation, and the algebraic content is the transformation law, the covariance and the curvature identities.
- It does not claim the principle fixes the representative: the Lorenz condition is a choice, and the framework cannot fix the gauge.
- It does not claim to resolve the sector straddle (material connection, informational momentum) or the shared-imaginary observation.
- It does not claim a one-line biquaternionic form of the Bianchi identity; only that the homogeneous equations are not independent given the potential representation.
- It does not fix $\kappa$, and does not settle the non-abelian reality conditions.

## Five-Sentence Summary

1. The global phase is the $*$-unitary part of the centre, so it commutes with the gradient and every equation built from the gradient and central scalars is invariant, mass included.
2. Making the phase local produces one extra term, which forces a connection $\tilde A_{\Phi}$ with $\tilde A_{\Phi,2}=\tilde A_{\Phi}-\tilde\nabla_{\Phi}\Gamma$ and a covariant derivative under which the field equation holds in every representative.
3. The field strength is the curvature, $\tilde F=\frac{1}{2i\kappa}\sum[D_{\imath},D_{\jmath}]\bar e_{\imath}e_{\jmath}$ with $[D_{\imath},D_{\jmath}]=i\kappa F_{\imath\jmath}$, so the homogeneous Maxwell equations are the automatic Bianchi identity.
4. Maxwell is therefore one instantiation of the minimal coupling, with its redundancy derived rather than posited, while the representative remains unfixed.
5. What the algebra supplies is the group, the six-dimensional home for the curvature and the sector preservation; the argument, the coupling and the gauge choice are transcribed, and the non-abelian compactness is a visible gap.

## One-Sentence Version

Localising the centre's $\mathrm{U}(1)$ phase forces the potential biquaternion as a connection and its vector part as the curvature, so the biquaternionic Maxwell field's gauge redundancy and its Bianchi identity both follow from one global symmetry rather than being assumed.

## What This Simplification Omits

- The operator-versus-action convention discussion, the two-Dirac-equations framing, the component form of $D$'s action, the curvature-identity derivation in full, the mass-term and axial-symmetry section with the two-sided equation, the external frame-free local-$\mathrm{U}(1)$ construction, the Pauli gamma appendix, the open questions, the summary of notation, the summary, and the further reading.

Kept: the centre and its phase with the gradient argument and both realisations; the invariant list under the local transformation — one coordinate moved, the covariant wavevector and the curvature invariant, the frame factors as the invariant part and the phase as the representative-dependent part, and the negative spin consequence; the localisation with the chain rule, the non-preservation, the transformation law, the cancellation, the $\mathbb{B}_{\Phi}$ condition and the $\kappa$ remarks; the curvature with both identities, the six-dimensional count, the Bianchi reading and the constant caveat; the Maxwell instantiation with the source, the integrability condition, the Lorenz choice, both first-class constraints and the sector straddle; the supplies/transcribes/interpretation table with the shared-$i$ caveat; and the non-abelian commutator term with the $\mathfrak{gl}(2,\mathbb{C})$ gap.
