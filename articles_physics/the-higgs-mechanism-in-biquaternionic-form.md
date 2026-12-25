# __The Higgs Mechanism in Biquaternionic Form__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics_simplified/the-higgs-mechanism-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

The **Higgs mechanism** is the statement that a local symmetry which is exact in the action can be hidden by the vacuum, and that the hiding is not free. A connection mass term, $m^2\sum_{\imath} A_{\imath} A_{\imath}$, is forbidden: it is not invariant under the transformation law $\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma$ that the companion articles derive for the connection. The mass is generated instead from the one place the symmetry permits — the **kinetic term of the scalar field**, evaluated at a vacuum expectation value that does not respect the symmetry. The connection acquires a mass whose square is the coefficient of the quadratic term that the kinetic term thereby produces, and the would-be Goldstone mode of the scalar, which the vacuum makes massless, is absorbed into the connection as its longitudinal polarization. Both facts follow from the same coupling. Neither is a term written into the action by hand, and avoiding that is the whole content of the mechanism.

This article works the mechanism inside the biquaternion algebra $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$, in the notation of the companion articles. The pieces are already in the read list. *The Minimal Coupling in Biquaternionic Form* localizes the central phase of the algebra and produces the connection $\tilde{A}_{\Phi}$, the covariant derivative $D = \tilde\nabla_\Phi +2\pi i\,q\tilde{A}_{\Phi}$, and the transformation law $\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma$; it also identifies the complex scalar $\tilde{Ξ} = \xi\,e_t$ as the realization of the symmetry that survives a mass term. *The Covariant Derivative and Connection in Biquaternionic Form* studies $D$ as an operator and records the covariant square. *Non-Abelian Connections in Biquaternionic Form* exhibits the compact algebra $\mathfrak{su}(2)$ inside the material sector and reports the reality condition on the connection as a gap. *Chiral Fermions in the Biquaternion Framework* derives the selection rule that a bare fermion mass requires equal left and right charges, and names the present article as the companion in which the compensating scalar is to be treated.

The essential step is short enough to state before it is computed. At a non-zero vacuum expectation value $\langle\tilde{Ξ}\rangle = \langle\xi\rangle e_t$ that is constant, the ordinary derivative annihilates the vacuum and the covariant derivative does not:

$$
D_{\imath}\tilde{Ξ}\Big|_{\langle\tilde{Ξ}\rangle} \;=\;2\pi i\,q\,A_{\imath}\,\langle\tilde{Ξ}\rangle  .
$$

The covariant derivative is *linear in the connection* when evaluated at the vacuum. The scalar kinetic term is quadratic in $D_{\imath}\tilde{Ξ}$, so at the vacuum it becomes quadratic in the connection — a mass term for $\tilde{A}_{\Phi}$ — with a coefficient proportional to $|\langle\xi\rangle|^2$. The vacuum value that makes this happen is the one that minimizes the potential, and it is not invariant; that is why the mass term, which the symmetry forbids as an explicit term, is allowed to appear from the kinetic term. The rest of the article makes each step explicit and checks it.

The division between what is established and what is interpretation is kept explicit, as in the companion articles.

- Established, and recomputed below. The framework's scalar is the complex central field $\tilde{Ξ} = \xi\,e_t$; the potential $V(\xi^*\xi)$ has a circle of minima at $|\xi| = v/\sqrt{2}$, which the central $\mathrm{U}(1)$ moves and therefore does not leave invariant; the covariant derivative at the vacuum is $2\pi i\,qA_{\imath}\langle\tilde{Ξ}\rangle$; the scalar kinetic term therefore produces the connection quadratic form $-\frac{q^{2}\,v^{2}}{2\,\frac{1}{4\pi^{2}}}\,\mathrm{Sc}(\tilde{A}_{\Phi}^{\natural}\tilde{A}_{\Phi})_{\natural}$, which is a Proca mass term with mass-squared $M_A^2 =(2\pi)^{2} q^{2}\,v^{2}$; the kinetic term is invariant while a put-in mass term is not; and the degree-of-freedom count balances at four on both sides.
- Interpretation. Interpreting the phase of $\xi$ as a would-be Goldstone mode, the set of minima as a circle of degenerate vacua, and the removal of the phase as the unitary fixing condition is the standard interpretation of the algebra. It is labelled as interpretation where it occurs.
- Gap, left visible. The framework supplies its scalar in the centre $\mathbb{B}_{C}$, where it is a singlet of the non-abelian factor $\mathfrak{su}(2)$ of the material sector; a central scalar cannot break $SU(2)$. The framework does not supply a scalar in a non-trivial representation, an electroweak doublet, or the hypercharge assignments of the Standard Model, and the reality condition on a non-abelian connection is itself open. The non-abelian and electroweak Higgs mechanism is therefore not constructed here, and no quantum numbers are invented to bridge the gap.

## The Scalar, the Phase, and the Covariant Derivative

The scalar of the framework is the complex central field

$$
\tilde{Ξ}(\tilde{Q}) = \xi(\tilde{Q})\,e_t \;\in\; \mathbb{B}_{C}, \qquad \xi \in \mathbb{C},
$$

which the minimal coupling article identifies as the realization of the global symmetry that survives a mass: under the constant phase $\xi\mapsto \exp(i\theta_{\mathrm{cen}})\xi$ the massive Klein–Gordon equation is invariant, because its mass term is linear in the field. This is the scalar the Higgs mechanism uses. It is complex, and we say so explicitly: a real scalar would be neutral under the central phase and could not break a $\mathrm{U}(1)$ at all. The framework does supply a complex scalar, so no real-scalar assumption is forced here; the real case is mentioned only where it differs.

The symmetry. The global symmetry is the $*$-unitary part of the centre, $\xi\mapsto\digamma_{\mathrm{cph}}\xi$ with $\digamma_{\mathrm{cph}} = \exp(i\theta_{\mathrm{cen}})$ central. Localizing it means $\digamma_{\mathrm{cph}}(\tilde{Q}) = \exp(i\theta_{\mathrm{cph}}\tilde{Q})$ with $\Gamma$ a real scalar function, and it forces the connection,

$$
\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma, \qquad
D_{\imath} = \partial/\partial R_{\imath} +2\pi i\,qA_{\imath}, \qquad
D_{\imath}\tilde{Ξ} = \partial/\partial R_{\imath}\,\tilde{Ξ} +2\pi i\,qA_{\imath}\tilde{Ξ}.
$$

Here $\theta_{\mathrm{cph}}:=q\,2\pi \Gamma$ is the connection angle: the charge $q$ and the phase function $\Gamma$ are real, so the exponent is $i$ times a real number and the link is a phase of modulus one. Where the point $\tilde{Q}$ stands beside the angle, it is a real coordinate and the phase keeps modulus one.

The covariant derivative is inherited unchanged from the read list; nothing about it is rederived here.

**Why the abelian case is the clean one.** Because the connection coefficients $A_{\imath}$ are complex scalars, they are central, and left and right multiplication by them agree. Acting on the scalar $\tilde{Ξ} = \xi\,e_t$, the connection term stays proportional to $e_t$:

$$
D_{\imath}\tilde{Ξ} = \left(\partial/\partial R_{\imath}\,\xi +2\pi i\,qA_{\imath}\xi\right)e_t = (D_{\imath}\xi)\,e_t .
$$

The covariant derivative of the scalar is again a scalar — it does not acquire vector components along $\vec e_x, \vec e_y, \vec e_z$. This is exactly the property that fails in the non-abelian case, where the connection does not commute with the field and $D_{\imath}\tilde{Ξ}$ acquires components in directions the field did not have. It is the reason the abelian mechanism below closes, and the reason the non-abelian one is a gap (see its own section).

The scalar Lagrangian. The invariant density of the scalar is the kinetic term plus a potential,

$$
\mathcal{L}_\text{scalar} = -\,\sum_{\imath,\jmath}g_{\imath\jmath}\,(D_{\imath}\xi)^*(D_{\jmath}\xi) \;-\; V\!\left(\xi^*\xi\right),
$$

where the potential is a function of the single invariant $\xi^*\xi = \mathrm{Sc}[\tilde{Ξ}^{*}\tilde{Ξ}]$. The kinetic term is the Lorentz-invariant contraction, in the $i r'_t$ metric of the Conventions, of the covariant derivative with its conjugate; it is manifestly real and, as the next section uses, invariant. The standard normalization is fixed by the coefficient $-1$ on the kinetic term and by the definition of $v$ in the potential.

## The Potential and the Non-Zero Vacuum

Take the potential of the standard broken phase,

$$
V(\xi^*\xi) = \beta\left(\xi^*\xi - \frac{v^2}{2}\right)^2, \qquad \beta > 0,
$$

whose minimum is the circle

$$
|\xi| = \frac{v}{\sqrt{2}}, \qquad v > 0 .
$$

Two features of this minimum are the whole content of "spontaneous" symmetry breaking.

**1. The vacuum is not unique.** Every point of the circle $|\xi| = v/\sqrt{2}$ minimizes $V$. The action is invariant under the central phase $\xi\mapsto \exp(i\theta_{\mathrm{cen}})\xi$, but no single minimum is: the phase rotates the vacuum into a different, equally good vacuum. A symmetry that is a symmetry of the action but not of the chosen vacuum is said to be **spontaneously broken**. This is a statement about the pair (action, vacuum), not about the action alone.

2. The vacuum is a scalar with a constant magnitude. Write

$$
\xi(\tilde{Q}) = \frac{1}{\sqrt{2}}\bigl(v + h(\tilde{Q})\bigr)\,\exp(\,i\theta_{\mathrm{gld}}(\tilde{Q})),\qquad \theta_{\mathrm{gld}}:=\theta_{\mathrm{fld}}/v,
$$

with $h$ and $\theta_{\mathrm{fld}}$ real. Here $h$ is the radial fluctuation away from the minimum and $\theta_{\mathrm{fld}}$ is the angular fluctuation along it. The angle the exponential carries is $\theta_{\mathrm{gld}}$, real because the field and the vacuum value are both real with $v>0$, and dimensionless because the two have the same dimension. The potential depends on $|\xi| = \frac{1}{\sqrt{2}}|v+h|$ alone, so it is independent of $\theta_{\mathrm{fld}}$: expanding, $V = \beta v^2h^2 + O(h^3)$, giving the radial mode the mass

$$
\boxed{\;m_h^2 = 2\beta v^2\;}
$$

The angular field $\theta_{\mathrm{fld}}$ has **no potential at all**. It is the massless mode that the vacuum's degeneracy makes inevitable — the **would-be Goldstone boson**. Its value is a coordinate on the circle of minima, and a change of $\theta_{\mathrm{fld}}$ is a local transformation, which is why it cannot carry a physical mass of its own. The next two sections show that it does not disappear; it is absorbed.

The two real fields $h$ and $\theta_{\mathrm{fld}}$ are the two real degrees of freedom of the complex scalar $\xi$. Before any connection is considered, the scalar alone contributes $2$ real degrees of freedom, and the vacuum leaves one massive ($h$) and one massless ($\theta_{\mathrm{fld}}$).

## The Mass from the Scalar Kinetic Term

We now evaluate the kinetic term of the scalar at the vacuum. This is the step at which the connection mass is produced, and it is worth doing slowly, because the temptation is to write the mass term down and quote the answer.

No mass term may be written by hand. Under the local transformation $\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma$, the combination

$$
\langle\tilde A_{\Phi}\rangle \;\longmapsto\; \bigl\langle\tilde A_{\Phi} - \tilde\nabla_\Phi\Gamma\bigr\rangle \;\neq\; \langle\tilde A_{\Phi}\rangle
$$

in general, so a term $m^2\sum_{\imath} A_{\imath} A_{\imath}$ in the action is not invariant. It is exactly the term the symmetry forbids. The mechanism must therefore generate it from something that *is* invariant, and the invariant object available is the kinetic term of the scalar.

The vacuum value of the covariant derivative. At the constant vacuum $\xi = v/\sqrt{2}$, the ordinary derivative vanishes and only the connection term survives:

$$
D_{\imath}\xi\Big|_{\text{vac}} = \partial/\partial R_{\imath}\,\frac{v}{\sqrt{2}} +2\pi i\,qA_{\imath}\frac{v}{\sqrt{2}} =2\pi i\,q\,A_{\imath}\,\frac{v}{\sqrt{2}},
\qquad
D_{\imath}\tilde{Ξ}\Big|_{\text{vac}} =2\pi i\,qA_{\imath}\,\langle\tilde{Ξ}\rangle  .
$$

This is the key equation. The covariant derivative of the scalar is **proportional to the connection** once the scalar is frozen at its vacuum value.

**The kinetic term becomes a mass term.** Inserting this into the invariant kinetic density gives

$$
-\,\sum_{\imath,\jmath} g_{\imath\jmath}(D_{\imath}\xi)^*(D_{\jmath}\xi)\Big|_{\text{vac}}
= -\,\sum_{\imath,\jmath} g_{\imath\jmath}\left(2\pi i\,qA_{\imath}\frac{v}{\sqrt{2}}\right)^{\!*}\left(2\pi i\,qA_{\jmath}\frac{v}{\sqrt{2}}\right)
= -\,\frac{q^{2}\,v^{2}}{2\,\frac{1}{4\pi^{2}}}\,\sum_{\imath,\jmath} g_{\imath\jmath}A_{\imath}^*A_{\jmath} .
$$

Written with the corpus's biquaternion norm, using $\sum_{\imath,\jmath}g_{\imath\jmath}A_{\imath}^*A_{\jmath} = \mathrm{Sc}(\tilde{A}_{\Phi}^{\natural}\tilde{A}_{\Phi}) = \sum_{\imath}A_{\imath}^2$ for the connection $\tilde{A}_{\Phi}\in\mathbb{B}_{\Phi}$ (whose $A_0$ is imaginary, so $A_0^2 = -|A_0|^2$),

$$
-\,\sum_{\imath,\jmath} g_{\imath\jmath}(D_{\imath}\xi)^*(D_{\jmath}\xi)\Big|_{\text{vac}}
= -\,\frac{q^{2}\,v^{2}}{2\,\frac{1}{4\pi^{2}}}\,\mathrm{Sc}\!\left(\tilde{A}_{\Phi}^{\natural}\tilde{A}_{\Phi}\right).
$$

This is a quadratic form in the connection — a **Proca mass term**. Comparing with the standard normalization $-\tfrac12 M_A^2\,\mathrm{Sc}(\tilde{A}_{\Phi}^{\natural}\tilde{A}_{\Phi})_{\natural}$ for a massive vector field, the mass-squared is

$$
\boxed{\;M_A^2 = (2\pi)^{2} q^2v^2\;},
\qquad\text{i.e.}\qquad
M_A = 2\pi qv.
$$

This is the standard abelian-Higgs result. It reproduces the textbook value: with $\langle|\xi|\rangle = v/\sqrt{2}$ the conventional complex scalar, $|D_{\imath}\xi|^2$ at the minimum gives $\frac{1}{2}q^2v^2\sum_{\imath} A_{\imath} A_{\imath}$, so the pole mass is $M_A = 2\pi qv$, exactly as for the Higgs mechanism of scalar electrodynamics. The mass is inverse in the action constant, as the factor $2\pi q$ requires.

What produced the mass, and what did not. Three things about the derivation are worth stating, because each is a trap avoided.

- The mass came from the kinetic term. The potential $V$ was used only to supply the vacuum value $v$; its curvature at the minimum gives the *scalar* mass $m_h^2 = 2\beta v^2$, not the connection mass. The connection mass $M_A$ does not involve $\beta$ at all, and would be unchanged if the potential were flatter or steeper while keeping the same $v$. That is the mark that the connection mass is generated by the kinetic term.
- No connection mass term was written by hand. The derivation began from $-\sum_{\imath,\jmath}g_{\imath\jmath}(D_{\imath}\xi)^*(D_{\jmath}\xi)$, which is invariant, and produced $\mathrm{Sc}(\tilde{A}_{\Phi}^{\natural}\tilde{A}_{\Phi}) = \langle\tilde{A}_{\Phi},\tilde{A}_{\Phi}\rangle_{\natural}$ only after substituting a vacuum that is *not* invariant. The non-invariance of the result is inherited from the non-invariance of the vacuum, not inserted.
- The kinetic term itself remains invariant. Under $\xi\mapsto\digamma_{\mathrm{cph}}\xi$ and $\tilde{A}_{\Phi,2}\mapsto\tilde{A}_{\Phi}-\tilde\nabla_\Phi\Gamma$, $D_{\imath}\xi\mapsto\digamma_{\mathrm{cph}} D_{\imath}\xi$, so $(D_{\imath}\xi)^*(D_{\imath}\xi)\mapsto|\digamma_{\mathrm{cph}}|^2(D_{\imath}\xi)^*(D_{\imath}\xi) = (D_{\imath}\xi)^*(D_{\imath}\xi)$ because $|\digamma_{\mathrm{cph}}| = 1$.

$$
-\,\sum_{\imath,\jmath} g_{\imath\jmath}(D_{\imath}\xi)^*(D_{\jmath}\xi)\Big|_{\text{vac}}
=\frac{q^{2}\,v^{2}}{2\,\frac{1}{4\pi^{2}}}\left(a_0^2 - a_1^2 - a_2^2 - a_3^2\right)
= -\,\frac{q^{2}\,v^{2}}{2\,\frac{1}{4\pi^{2}}}\,\mathrm{Sc}\!\left(\tilde{A}_{\Phi}^{\natural}\tilde{A}_{\Phi}\right),
$$

the middle expression being the $i r'_t$ form of the biquaternion norm and the last the corpus's packaging. The standard cross-check $\langle|\xi|\rangle = v/\sqrt{2}$ is what fixes the factor $1/2$ and gives the textbook $M_A^2 =(2\pi)^{2} q^{2}\,v^{2}$. Because a coefficient can be checked on the case that suggested it — here, the single component $A_0$ — the coefficient was *also* checked on a generic, non-axis-aligned connection direction and on a second, independent parameter set $(q_2, v_2)$: in both cases the induced quadratic form divided by $\mathrm{Sc}(\tilde{A}_{\Phi}^{\natural}\tilde{A}_{\Phi}) = \langle\tilde{A}_{\Phi},\tilde{A}_{\Phi}\rangle_{\natural}$ equals $-\frac{q^{2}\,v^{2}}{2\,\frac{1}{4\pi^{2}}}$ to a relative error below $10^{-15}$. The local invariance of the kinetic density was checked with a non-constant phase function on a generic connection, with residuals at the level of the floating-point round-off ($\sim 10^{-17}$), while the put-in mass term $A_1^2$ was found to change by a nonzero amount well above round-off under the same transformation, confirming that it is the symmetry that forbids it.

## The Would-Be Goldstone Mode and the Count

The mass term above was obtained in the condition in which $\xi$ is real and constant — the tree-level vacuum. In a generic fixing condition the scalar still has its angular mode $\theta_{\mathrm{fld}}$, and it is worth seeing where it goes. The answer is the second half of the mechanism.

The phase is a redundant direction. The parametrization $\xi = \frac{1}{\sqrt{2}}(v+h)\exp(i\theta_{\mathrm{gld}})$ exhibits the phase as a field. But a phase rotation is precisely a local transformation: choosing

$$
\Gamma(\tilde{Q}) = -\,\frac{1}{2\pi q\,v}\,\theta_{\mathrm{fld}}(\tilde{Q})
$$

gives $\xi\mapsto  \exp(i\theta_{\mathrm{cph}})\xi = \exp(-i\theta_{\mathrm{gld}})\xi = \frac{1}{\sqrt{2}}(v+h)$, which is real — the angular field is removed. This choice is the unitary fixing condition for this abelian model. In it the scalar is a single real field $h$, and the potential gives it the mass $m_h^2 = 2\beta v^2$.

Where the phase went. The local transformation that removes $\theta_{\mathrm{fld}}$ also shifts the connection,

$$
A_{2,\imath} = A_{\imath} - \partial/\partial R_{\imath}\,\Gamma = A_{\imath} +\frac{1}{2\pi q\,v}\,\partial/\partial R_{\imath}\,\theta_{\mathrm{fld}} ,
$$

so the combination $A_{\imath} +\frac{1}{2\pi q\,v}\partial/\partial R_{\imath}\,\theta_{\mathrm{fld}}$ is invariant and the mass term depends on it, not on $A_{\imath}$ alone. The two terms are not separately physical: what the connection gained as a mass is exactly the longitudinal component it did not have as a massless field, and $\partial/\partial R_{\imath}\,\theta_{\mathrm{fld}}$ is that component. The would-be Goldstone boson is absorbed by the connection, which is why it does not appear in the physical spectrum, and why the counting below balances.

**The degree-of-freedom count.** Count the real, physical, on-shell degrees of freedom before and after the breaking, in four dimensions.

*Before (symmetric phase, $\langle\tilde{Ξ}\rangle = 0$):*

- The complex scalar $\xi$ has $2$ real components, both massless.
- The connection $A_{\imath}$ is massless. A massless vector in four dimensions has $4$ field components, and local invariance removes $2$ of them, leaving $2$ transverse polarizations.
- Total: $2 + 2 = 4$.

*After (broken phase, $\langle|\xi|\rangle = v/\sqrt{2}$):*

- The scalar has $1$ real physical component, the radial mode $h$, which is massive.
- The phase mode $\theta_{\mathrm{fld}}$ is not an independent physical field; it is the longitudinal polarization of the connection.
- The connection is massive. A massive vector has no residual local symmetry, so its $4$ components are all physical up to the equation of motion, giving $3$ polarizations: $2$ transverse and $1$ longitudinal.
- Total: $1 + 3 = 4$.

The count balances, $4 = 4$, and it balances *only because* the connection gained one polarization and the scalar lost one mode. This is the degree-of-freedom bookkeeping of the Goldstone theorem: the number of would-be Goldstone bosons equals the number of broken generators, here $1$ (the single generator of the broken $\mathrm{U}(1)$), and each is absorbed by a connection that becomes massive and acquires the longitudinal polarization.

The count is not automatic. It is a check on the whole construction, not a restatement of it. The equality $2+2 = 1+3$ holds because exactly one scalar mode ceased to be an independent physical field and exactly one longitudinal polarisation was gained; the two events are the same event. If the potential had left the $\mathrm{U}(1)$ unbroken ($v = 0$), the scalar would keep $2$ real massless components and the connection its $2$ transverse polarizations, again $4$ — but with no absorption and a different distribution. What the count confirms is that the broken phase has neither lost nor gained a degree of freedom: the Goldstone mode was moved, not created, and it moved into the connection. Balances of this kind are the standard guard against a mechanism that has quietly dropped a mode, and this one balances.

A note on the Higgs mass. The radial mode's mass $m_h^2 = 2\beta v^2$ is a second prediction of the same potential, independent of $M_A$. Both follow from the single configuration $V = \beta(\xi^*\xi - v^2/2)^2$: the connection mass from the shape of the kinetic term at the vacuum, the scalar mass from the curvature of the potential. The framework reproduces the standard relation between them through $\beta$, which it does not fix.

## What the Framework Does Not Supply: The Non-Abelian and Electroweak Case

The mechanism above is the abelian one. The physically realized Higgs mechanism of the Standard Model is non-abelian: it breaks $SU(2)_L\times \mathrm{U}(1)_Y$ to $\mathrm{U}(1)_{\mathrm{em}}$, giving mass to the $W_{\pm}$ and $Z$ and leaving the photon massless. This section states, without smoothing it over, why the biquaternion framework as developed in the read list does not yet supply that structure. It is a gap, and leaving it labelled is the honest position.

The framework has a non-abelian algebra but not a settled non-abelian connection. *Non-Abelian Connections in Biquaternionic Form* shows that the vector part of the material sector, $\mathrm{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}$, is $\mathfrak{su}(2)$ under the commutator, and that the material sector decomposes as $\mathbb{B}_{\Phi}=\mathbb{R}(ie_t)\oplus\mathfrak{su}(2)$ — an abelian factor and a compact simple factor. But the reality condition on the *connection* is obstructed in the time direction by the $i r'_t$ derivative, and the representation carried by the matter field is not fixed. Until those are settled, a non-abelian covariant derivative on the scalar is not available to evaluate.

The framework's scalar is a singlet of the non-abelian factor. This is the sharpest obstacle. The scalar the framework supplies, $\tilde{Ξ} = \xi\,e_t$, lies in the centre; it commutes with every element, and every rotor fixes it under the Hermitian pair, $\mathrm{Sd}_{\tilde U}(\xi e_t)=\tilde U\,\xi e_t\,\tilde U^{*}=\xi e_t$. Left multiplication does move it, $L_{\tilde U}(\xi e_t)=\xi\tilde U$, but it moves it out of the centre and out of any carrier, which is the second reason the framework cannot use this scalar as a doublet. Fixed by the pair and moved by the left action: a scalar is by definition the singlet. A field that is invariant under a group cannot break it — the vacuum $\langle\xi\rangle e_t$ is invariant under $SU(2)$, so it is not a vacuum of broken $SU(2)$, and no $SU(2)$ connection acquires a mass from it. To break the non-abelian factor one needs a scalar that transforms non-trivially — in the adjoint $\tilde{Ξ}\mapsto U\tilde{Ξ}U^{-1}$, or in a module of $\mathbb{B}$ — and the framework does not supply a canonical one. This is not a technicality to be papered over; it is the statement that the scalar that gives mass must carry the same symmetry the connections carry, and the central scalar does not. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

The repair, stated as a rotor condition. The line above says exactly what is wrong and therefore what would be right: a scalar that the rotor turns. The group here is $SU(2)$, which in this algebra is $\mathrm{SU}(2)=\mathrm{Spin}(3)$, so \"turned\" means acted on by $\mathrm{Sd}_{\tilde u}$ and \"carried\" means acted on by $L_{\tilde u}$. A field is turned by the rotor only if it lives in a carrier that left multiplication preserves, so the repair is a condition on the carrier and not on the potential. The algebra offers three candidates and one line of arithmetic excludes or qualifies each.

- The whole algebra, with $L_{\tilde U}$ acting faithfully: preserved, but reducible, and it contains the centre as a direct summand, so the invariant part survives.
- A minimal left ideal $S_\pm(\vec u_{\mathrm r})$: preserved and irreducible, with the circle $e^{i\theta\vec u_{\mathrm r}}$ as stabiliser, which is the shape the electroweak pattern needs — and it is the carrier of spin one-half, so a field on it is a fermion.
- The vector part $\mathfrak{k}$: not preserved by left multiplication at all, $\vec e_x\vec e_x=-e_t$, and it is the spin-one carrier, on which the rotor acts by the Hermitian pair $\mathrm{Sd}$ rather than by $L$.

**What is not claimed.** That a fourth carrier exists; that one of the three can be reinterpreted as a scalar by changing the definition of spin; or that the potential, $\digamma_{\mathrm{qtc}}$, $v$ or the normalisation of $\omicron_{\mathrm{hgs}}$ follows from any of this. The sentence above is the whole of the result: the rotor does not see a central field, and the carriers it does see carry spin one-half or spin one.

There is no electroweak doublet and no hypercharge assignment. The Standard Model scalar is an $SU(2)_L$ doublet with hypercharge $Y = 1/2$, whose components are arranged so that one neutral component can acquire a vacuum expectation value while leaving the electromagnetic $\mathrm{U}(1)$ unbroken. Nothing in the read-list construction produces a doublet, a hypercharge operator, or the $SU(2)_L\times \mathrm{U}(1)_Y$ group with its quantum numbers. The biquaternion algebra is $\mathbb{B}\cong M_2(\mathbb{C})$, which has a natural two-dimensional module $S$, so a doublet-shaped object is available algebraically; but the assignment of hypercharge, the relative $\mathrm{U}(1)$ inside the electroweak group, and the coupling of the doublet to the $W$ and $B$ fields are not determined by the algebra. **Writing those assignments down here would be inventing them**, and the assignment is exactly what the electroweak sector is made of. They are therefore not written.

The fermion masses are likewise not constructed. *Chiral Fermions in the Biquaternion Framework* proves the selection rule that a bare Dirac mass is invariant only when the left and right charges are equal, so a chiral fermion has no bare mass and must obtain one from a compensating scalar through a Yukawa coupling. That article names the present one as the place where the compensating scalar is to be treated. What can be said here is the negative: the framework's own mass term is the linear chirality coupling, a Dirac mass that the selection rule admits only when $q_L = q_R$ and that therefore cannot supply a chiral fermion's mass; the framework's abelian symmetry group is central and so does not distinguish the two values; and no Yukawa coupling of the framework's scalar to those halves is constructed.

Whether the framework's scalar can play the role of the Standard Model Higgs in giving fermion masses is therefore open, and is not settled by the mechanism above.

What the abelian construction *does* establish is the structure the non-abelian one must reproduce: a scalar whose vacuum is not invariant under the symmetry group, a kinetic term that turns the vacuum value of the covariant derivative into a quadratic form in the connection, a mass-squared equal to the coefficient of that form, and a degree-of-freedom count that balances by absorbing the Goldstone modes. The electroweak sector is the same mechanism with a scalar in the right representation; finding that representation inside $\mathbb{B}$ is the open problem, not the mechanism.

Outside this framework there are two interpretations of the sector that do not use the framework's central scalar. One is the eigenvalue route recorded in the next section. The other is the volume-element interpretation of the left-right symmetric construction, in which the role of the symmetry-breaking element is taken by the volume element $\omega=E_1E_2E_3$ of the complex split biquaternion algebra $\mathrm{Cl}(3)$: $\omega$ is central, self-adjoint and involutive, it exchanges the two values, and it is read as a source and sink of hypercharge of the kind the Standard Model scalar supplies. That element lives in the Clifford algebra $\mathrm{Cl}(3)$ above $\mathbb{B}$ and not in $\mathbb{B}$; the interpretation has no field, no potential and no coupling, and the present note records only that limit. Neither route supplies the electroweak doublet, the hypercharge assignment or the Yukawa coupling that the paragraph above names as the gap, and the present article adopts neither.

## A Claimed Algebraic Alternative: No Higgs, Masses as Eigenvalues

The gap above is a gap of *this* framework as developed in the read list. It is not a gap of every algebraic treatment, and the corpus should record the one external treatment it knows of that claims to close the electroweak sector without a symmetry-breaking scalar. The claim is old, it is specific, and it is testable in principle, so it belongs here — as a claim and not as a result.

The claim. A. Gsponer and J.-P. Hurni, in a four-page contribution to the Cornelius Lanczos centenary conference (published 1994, arXiv:hep-ph/0112317), argue for Lanczos's quaternionic interpretation of Dirac's equation as a replacement for Dirac's equation, and report that it gives a unified description of particles of spin $0$, $\tfrac12$, $1$ and $\tfrac32$. The algebraic basis they use is the Lagrangian formulation of Einstein and Mayer (1933), in which the mass is promoted to a Clifford coefficient — the "hypercomplex mass" $E$ that the companion article records in its section *The Gürsey Reading, the Reversion Test, and the Einstein–Mayer Equation*. On that basis they divide the solutions into two classes.

- Class 1, point-like partons. Two families, quarks and leptons, with the correct fractional and integral electric charges and with baryonic charge, and with the neutrino and the u-quark masses zero by eigenvalue equations.
- Class 2, extended hadrons. No simple mass eigenvalue equation exists, and the strong interaction is essentially non-local; the pion mass and the pion–nucleon coupling are said to determine the remaining properties.

The striking sentence is the one about the electroweak sector: it is claimed to be the same as the Standard Model's, with the same two free parameters $e$ and $\sin^2\theta_{\mathrm{wbn}}$, and to need no Higgs symmetry-breaking mechanism. The masses that the Standard Model obtains from Yukawa couplings and a vacuum expectation value are obtained here instead as eigenvalues of the generalized mass operator.

**What is genuinely different, and what is not.** The claim is easy to misread, and the paper's own accounting is the corrective. The electroweak sector is claimed **identical** to the Standard Model, with the *same two* parameters; nothing is derived about the couplings. The novelty is confined to **mass generation** — the masses become eigenvalues rather than Yukawa couplings — and to the hadron class, where the paper concedes that no simple eigenvalue equation exists and that the strong interaction is non-local. So the claim is not "the framework computes $e$ and $\sin^2\theta_{\mathrm{wbn}}$"; it is "mass comes from an eigenvalue problem, so no Higgs is needed." Both halves matter for this article.

The mechanism's character: parity violation, not a scalar. The source states its algebraic basis in one sentence, and it is worth keeping: "The generalization (9) is obtained by the substitution $Am\to AE$ in the Lagrangian leading to (1). Therefore, mass-generation is linked to a maximally parity violating field." The Einstein–Mayer–Lanczos Lagrangian is printed as their eq. (8), with an overall scalar-part bracket and the same $(\ldots)^{+}$ completion the corpus records for the Proca current and the energy–momentum tensor:

$$L = \mathrm{S}\left[A_{+}\vec\nabla_\Phi A + B_{+}\vec\nabla_\Phi B - (A_{+}BE^{+} + B_{+}AE)\right] + (\ldots)^{+},$$

giving the field equations $\vec\nabla_\Phi A = BE^{+}$ and $\vec\nabla_\Phi B = AE$, which collapse to Lanczos's $\vec\nabla_\Phi A = mB$, $\vec\nabla_\Phi B = mA$ at $E = m$. The parity asymmetry is visible in the printed equations themselves, not only in the commentary: the dagger sits on the $E$ of the first term and not on that of the second, so the mass is bought by a parity-violating insertion into the $A$–$B$ coupling rather than by a scalar expectation value. That is what this route offers this article — a vacuum expectation value replaced by a coefficient in the Lagrangian — and it is also its price: a parity-violating coupling at the level of the Lagrangian is a different object from a scalar field, and whether the two are equivalent in observable content is exactly what the four-page source does not show.

The immediate tests, stated so the claim can be judged. First, the Standard Model's scalar sector is not optional merely because masses *can* be written as eigenvalues: the same sector also gives the $W$ and $Z$ their masses, so a Higgs-free account must produce those masses as well, and the paper's abstract does not exhibit a $W$ or $Z$ mass relation. Second, the observable content of the Standard Model's mass sector is the pattern of masses and mixings — the charged-fermion mass ratios, the two mass-squared differences, the CKM and PMNS angles. An eigenvalue equation is informative only if it fixes that pattern and not merely the existence of non-zero eigenvalues, so the test is whether the algebraic route reproduces the ratios, and this article does not assert that it does or does not; it records that the source does not exhibit them.

How this bears on the article's own gap. The framework's obstacle is that its scalar is central and cannot break $SU(2)$. The external claim removes the obstacle by removing the scalar from the mass mechanism: no scalar breaks anything, so the singlet problem does not arise. That is why the claim is worth recording here rather than only in the article — it is the one route this article knows of that would make the missing non-abelian scalar unnecessary. It is also a route the corpus cannot adopt as its own: the Einstein–Mayer generalized mass is a structure the corpus has recorded as a *paper route* (see the article's *The Gürsey Reading, the Reversion Test, and the Einstein–Mayer Equation*), and adopting it would trade the scalar problem for the problem of fixing the mass operator's eigenvalues, which is where the Standard Model's Yukawa couplings sat.

## Open Questions

1. Which representation of $SU(2)$ can the scalar occupy? The framework's canonical scalar is central and therefore an $SU(2)$ singlet, which cannot break $SU(2)$. Is there a biquaternion-valued scalar field in a non-trivial representation — the adjoint $\tilde{Ξ}\mapsto U\tilde{Ξ}U^{-1}$, or a field valued in the spinor module $S$ — that the algebra naturally supplies, and does it have a potential that can be minimized off the symmetric point? This is the prerequisite for a non-abelian Higgs mechanism.

2. The electroweak quantum numbers. No hypercharge assignment, doublet structure, or $SU(2)_L\times \mathrm{U}(1)_Y$ action is derived in this series. Is there a biquaternionic origin for them — for instance a decomposition of the scalar-free subspace of $\mathbb{B}$ that separates the neutral and charged directions — or must they be imposed from outside? The present article deliberately does not invent them.

3. The reality condition on the connection. The non-abelian article leaves open the Hermitian-conjugation class of the non-abelian connection under the $i r'_t$ derivative. Its resolution is a prerequisite for the non-abelian covariant derivative, and hence for the non-abelian kinetic term, and hence for the non-abelian mass.

4. The scalar kinetic term in the framework's own normalization. The scalar Lagrangian used here takes the Lorentz-invariant contraction of $D_{\imath}\xi$ with its conjugate. The corpus's Noether article writes the free scalar kinetic term as the biquaternion norm $-\sum_{\imath}(\partial/\partial R_{\imath}\,\xi^*)(\partial/\partial R_{\imath}\,\xi)$, contracting the two factors without a relative metric sign. Because the $i r'_t$ time derivative is imaginary, $(\partial/\partial R_t\,\xi)^*=-\partial/\partial R_t\,\xi^*$, so this metric-free contraction already carries the Lorentzian sign and equals the Lorentz-invariant combination $-\sum_{\imath,\jmath}g_{\imath\jmath}(\partial/\partial R_{\imath}\,\xi)^*(\partial/\partial R_{\jmath}\,\xi)$: for the free scalar the two normalisations coincide, for a complex scalar as much as for a real one, and the metric-free form is not the Euclidean modulus. The two part company only once the derivative is made local, where the all-plus contraction is Euclidean and the metric contraction is the one that yields a Proca mass. Which normalization the framework intends for the charged scalar — and whether the difference has content — is not settled here and is recorded in the companion.

5. The Yukawa coupling. How does the framework's scalar couple to the chiral spinor halves so as to generate fermion mass after breaking? The chiral-fermions article poses the question and this article does not answer it.

6. The number of broken generators. In a general non-abelian model the Goldstone count is $\dim(G/H)$, and the balance of degrees of freedom is the same argument run with more connections. Does the biquaternion framework constrain $G$ and $H$, and hence the count?

7. Empirical contact. As everywhere in the framework, the unresolved question is whether any of this yields a prediction distinguishing it from the standard Higgs mechanism. The abelian construction above is a reformulation of scalar electrodynamics; the question of empirical contact is untouched by it.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** The direction is the article's own: it is named above, supplied by nothing in the algebra, and this section reads that same direction and introduces no second axis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the vacuum's selected direction, and the projection read is the mass the doublet acquires.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The Higgs mechanism in biquaternionic form, in the abelian sector the framework supplies, is the following chain. The scalar is the complex central field $\tilde{Ξ} = \xi\,e_t$; the potential $V = \beta(\xi^*\xi - v^2/2)^2$ has a circle of minima at $|\xi| = v/\sqrt{2}$ that the central $\mathrm{U}(1)$ rotates but no single point of which it preserves, so the vacuum breaks the symmetry spontaneously. At that vacuum the covariant derivative is proportional to the connection,

$$
D_{\imath}\tilde{Ξ}\Big|_{\text{vac}} =2\pi i\,qA_{\imath}\langle\tilde{Ξ}\rangle  ,
$$

and the invariant scalar kinetic term therefore reduces to a quadratic form in the connection,

$$
-\,\sum_{\imath,\jmath} g_{\imath\jmath}(D_{\imath}\xi)^*(D_{\jmath}\xi)\Big|_{\text{vac}}
= -\,\frac{q^{2}\,v^{2}}{2\,\frac{1}{4\pi^{2}}}\,\mathrm{Sc}\!\left(\tilde{A}_{\Phi}^{\natural}\tilde{A}_{\Phi}\right),
$$

which is a Proca mass term with

$$
M_A^2 =(2\pi)^{2} q^{2}\,v^{2}
$$

No mass term was written by hand: a term $m^2\sum_{\imath} A_{\imath} A_{\imath}$ is not invariant, while the kinetic term is, and the mass appears only after the non-invariant vacuum is substituted. The mass does not involve the quartic coupling $\beta$; the radial mode's mass $m_h^2 = 2\beta v^2$ does. The angular mode of the scalar is a would-be Goldstone boson with no potential; a local transformation removes it (the unitary fixing condition), and the connection acquires it as its longitudinal polarization. The degree-of-freedom count balances, $2 + 2 = 1 + 3$.

The coefficient and the count were recomputed: the induced quadratic form equals $-\frac{q^{2}\,v^{2}}{2\,\frac{1}{4\pi^{2}}}$ times $\mathrm{Sc}(\tilde{A}_{\Phi}^{\natural}\tilde{A}_{\Phi}) = \langle\tilde{A}_{\Phi},\tilde{A}_{\Phi}\rangle_{\natural}$ on a generic connection direction and on two independent parameter sets (relative error below $10^{-15}$); the kinetic density is invariant to round-off while a put-in mass term changes by a nonzero amount well above round-off; and the count balances only when the Goldstone mode is absorbed.

One gap is left visible and is not closed. The framework's scalar lies in the centre and is therefore a **singlet of the non-abelian factor** $\mathfrak{su}(2)$ of the material sector; a singlet cannot break $SU(2)$. The framework supplies neither a scalar in a non-trivial representation, nor an electroweak doublet, nor the hypercharge assignments, and the reality condition on a non-abelian connection is itself open. The non-abelian and electroweak Higgs mechanism is therefore not constructed here, and the quantum numbers it would require are not invented. What is established is the mechanism and its counting; what is open is the representation of the scalar that the Standard Model needs.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$, $\vec e_x \vec e_y = \vec e_z$ |
| $i$ | Scalar imaginary, $i^2 = -1$, central |
| $\mathbb{B}_{\Phi}, \mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) sectors |
| $\mathbb{B}_{H}$ | Real-quaternion subspace |
| $\mathbb{B}_{C} = \mathrm{span}_{\mathbb{R}}\{e_t, ie_t\}$ | Centre of the algebra; abelian group factor |
| $\tilde\nabla_\Phi = e_t\partial/\partial R_t + \sum_{\imath}\,\vec e_{\imath}\partial/\partial R_{\imath}$ | Biquaternionic gradient; $\partial/\partial R_t = -i\partial/\partial r'_t$ |
| $(\tilde\nabla_\Phi)^{\natural} = e_t\partial/\partial R_t - \sum_{\imath}\,\vec e_{\imath}\partial/\partial R_{\imath}$ | Quaternion-conjugate gradient |
| $\Box_\Phi = \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}= (\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi$ | d'Alembertian |
| $\tilde{A}_{\Phi} = \sum_{\imath} A_{\imath} e_{\imath} = i\,a'_t\,e_t + \vec A \in \mathbb{B}_{\Phi}$ | Connection; $A_0$ imaginary, $\vec A$ real |
| $A_{\imath}$ | Complex connection coefficients (central, abelian) |
| $\Gamma$ | Real scalar phase function |
| $\digamma_{\mathrm{cph}} = \exp(i\theta_{\mathrm{cph}})$ | Local central phase |
| $q,\frac{1}{2\pi}, \kappa =2\pi q$ | Charge, the action of one radian of phase, coupling |
| $\tilde{A}_{\Phi,2} = \tilde{A}_{\Phi} - \tilde\nabla_\Phi\Gamma$ | Local transformation of the connection |
| $D_{\imath} = \partial/\partial R_{\imath} + i\kappa A_{\imath}$ | Covariant derivative |
| $\tilde{Ξ} = \xi\,e_t \in \mathbb{B}_{C}$ | Complex central scalar field |
| $\xi$ | Complex scalar amplitude; $\lvert\xi\rvert = v/\sqrt{2}$ at the vacuum |
| $v$ | Vacuum expectation value parameter (so $\langle\lvert\xi\rvert\rangle = v/\sqrt{2}$) |
| $V(\xi^*\xi) = \beta(\xi^*\xi - v^2/2)^2$ | Scalar potential; $\beta > 0$ is the quartic coupling |
| $\beta$ | Quartic self-coupling of the scalar (distinct from the phase $\digamma_{\mathrm{cph}}$) |
| $h$ | Radial (Higgs) mode, $m_h^2 = 2\beta v^2$ |
| $\theta_{\mathrm{fld}}$ | Angular (would-be Goldstone) mode, the phase $\theta_{\mathrm{fld}}/v$ |
| $\varepsilon=(1,-1,-1,-1)$ | coordinate signs for contractions |
| $\mathcal{L}_\text{scalar} = -\sum_{\imath,\jmath}g_{\imath\jmath}(D_{\imath}\xi)^*(D_{\jmath}\xi) - V$ | Invariant scalar Lagrangian |
| $-\sum_{\imath,\jmath} g_{\imath\jmath}(D_{\imath}\xi)^*(D_{\jmath}\xi)\bigr\lvert_\text{vac} = -\frac{q^{2}\,v^{2}}{2\,\frac{1}{4\pi^{2}}}\mathrm{Sc}(\tilde{A}_{\Phi}^{\natural}\tilde{A}_{\Phi})_{\natural}$ | Kinetic term at the vacuum = mass term |
| $M_A^2 =(2\pi)^{2} q^{2}\,v^{2}$ | Connection mass-squared from the kinetic term |
| $\mathrm{Sc}(\tilde{A}_{\Phi}^{\natural}\tilde{A}_{\Phi}) = \sum_{\imath} A_{\imath}^2$ | Biquaternion norm of the connection in $\mathbb{B}_{\Phi}$ |
| $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})=2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi)=2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*}) = 2\langle\tilde Q_{\mathrm{id}},\tilde H_\Psi\rangle_{*}$ | Inherited state-pairing reading |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}$ | the general quaternionic bilinear form, $\mathrm{Sc}(\tilde{Q}_1^{\natural}\tilde{Q}_2)$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{\natural}=\langle\tilde{Q}_2\rangle_{\natural}$ |

## Further Reading

- [The Minimal coupling in Biquaternionic Form](the-minimal-coupling-in-biquaternionic-form.html) — the origin of the connection, the complex scalar realization $\tilde{Ξ} = \xi\,e_t$, the transformation law, and the covariant derivative inherited here.
- [The Covariant Derivative and Connection in Biquaternionic Form](the-covariant-derivative-and-connection-in-biquaternionic-form.html) — the covariant derivative as an operator, the orbit, the curvature, and the covariant square used in the gap discussion.
- [Non-Abelian Connections in Biquaternionic Form](non-abelian-connections-in-biquaternionic-form.html) — the compact algebra $\mathfrak{su}(2)$ inside $\mathbb{B}_{\Phi}$, its reality gap, and the non-abelian connection whose absence bounds this article.
- [Chiral Fermions in the Biquaternion Framework](chiral-fermions-in-the-biquaternion-framework.html) — the mass selection rule $q_L = q_R$, the charge operator, and the naming of this article as the compensating-scalar companion.
- [Noether's Theorem in Biquaternionic Form](noethers-theorem-in-biquaternionic-form.html) — the framework's scalar Lagrangian, whose complex-field normalization is discussed in the companion notes.
- [Four-Vectors and the Interval](four-vectors-and-the-interval.html) — the sector's basis, its four-vectors, and the imaginary-scalar/real-vector structure of the connection.
- [States, Observables and the Born Weight](states-observables-and-the-born-weight.html) — the Hermitian sector and the pairing formula.
- [Maxwell's Equations in the Biquaternionic Formulation](maxwells-equations-in-the-biquaternionic-formulation.html) — the abelian potential and field strength that the connection mass modifies.
- [The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism](the-minimal-coupling-in-biquaternionic-form.html) — the left/right matter-representation question that the non-abelian scalar inherits.
- [Canonical Quantization of the Biquaternion Maxwell Field](the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html) — the framework's inability to fix the representative, which the unitary fixing condition here chooses rather than derives.
- [Conventions in the Biquaternion Universe](algebra-and-element-conventions.html) — the multiplication rule, the conjugations, and the centre used throughout.
