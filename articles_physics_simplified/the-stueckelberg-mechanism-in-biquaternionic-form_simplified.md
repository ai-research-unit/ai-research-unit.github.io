# __The Stueckelberg Mechanism in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-stueckelberg-mechanism-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Proca mass term is not invariant under the abelian local transformation, and the Stueckelberg construction restores the invariance by making the transformation parameter a central scalar that shifts: with $\tilde{A}_{\Phi}\mapsto\tilde{A}_{\Phi}-\tilde{\nabla}_\Phi\Gamma$ and $\xi\mapsto\xi-\Gamma$, the combination $\tilde{A}_{\Phi,\mathrm{u}}=\tilde{A}_{\Phi}-\tilde{\nabla}_\Phi\xi$ is invariant and the mass term is built from it.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with $\vec e_{\imath}^2=-e_t$; $\tilde{A}_\Phi\in\mathbb{B}_\Phi$ the material connection with field strength $\tilde{F}$, $\langle\cdot\rangle_\natural$ the Minkowski square, $\Gamma\in\mathbb{R}$ the local parameter, $\xi$ (i.e. $\tilde{Q}_5=\xi e_t$) the real central Stueckelberg scalar, $\mu$ the mass, $\zeta\in\mathbb{R}$ the $R_\zeta$ parameter, and $\varrho$, $\theta_{\mathrm{fld}}$ the radial and phase modes of a complex central scalar.

The Proca Lagrangian is $\mathcal{L}_{\mathrm{P}}=-\tfrac14\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}-\tfrac12\mu^2\sum_{\imath} A_{\imath} A_{\imath}$ with $\tilde{\nabla}_\Phi\tilde{F}-\mu^2\tilde{A}_\Phi=0$ and the Lorenz condition $\langle\tilde{\nabla}_\Phi,\tilde{A}_\Phi\rangle_\natural=0$ following from the divergence; the field strength is invariant but the mass term is not, the transformation changing the action by a term proportional to $\mu^2$. The Proca field is therefore a connection whose local symmetry is explicitly broken by the mass: consistent, but with the symmetry absent.

## The Load-Bearing Ideas

### 1. The obstruction and what follows from it

Expanding the shifted square, $\langle\tilde{A}_\Phi-\tilde{\nabla}_\Phi\Gamma\rangle_\natural=\langle\tilde{A}_\Phi\rangle_\natural-2\langle\tilde{A}_\Phi,\tilde{\nabla}_\Phi\Gamma\rangle_\natural+\sum_{\imath}(\partial_{\imath}\Gamma)^2$, shows the failure explicitly.

The three standard consequences: the Proca propagator $(-g_{\imath\jmath}+k_{\imath} k_{\jmath}/\mu^2)/(k^2-\mu^2)$ has a longitudinal part $k_{\imath} k_{\jmath}/\mu^2$ that grows with energy instead of falling; the longitudinal mode is put in by hand as a third polarisation; and the count is preserved in the replacement — a massless vector has two polarisations and a shift scalar one, a massive vector three, so the scalar's degree of freedom has become the longitudinal polarisation.

### 2. The invariant mass term, and the field content it costs

The Stueckelberg Lagrangian is $\mathcal{L}_{\mathrm{S}}=-\tfrac12\mathrm{Re}\langle\tilde{F}\rangle_\natural-\tfrac12\mu^2\langle\tilde{A}_{\Phi,\mathrm{u}}\rangle_\natural$, invariant under the abelian local transformation for any $\Gamma$ because $\tilde{F}$ and $\tilde{A}_{\Phi,\mathrm{u}}$ are — the cancellation $\tilde{A}_{\Phi,2}-\tilde{\nabla}_\Phi\xi_2=\tilde{A}_\Phi-\tilde{\nabla}_\Phi\Gamma-\tilde{\nabla}_\Phi\xi+\tilde{\nabla}_\Phi\Gamma=\tilde{A}_{\Phi,\mathrm{u}}$ was checked explicitly on polynomial test fields.

The symmetry is the original abelian symmetry, not a new one: the Stueckelberg field transforms with the same parameter as the connection, so the group is unchanged and the mass term is now compatible with it. The mechanism is the minimal addition that removes the Proca obstruction, and the addition is central, so the sector structure is undisturbed.

Expanding the invariant mass term gives three pieces — the Proca mass, a derivative mixing $\mu^2\langle\tilde{A}_\Phi,\tilde{\nabla}_\Phi\xi\rangle_\natural$, and the scalar's kinetic term $-\tfrac12\mu^2\sum_{\imath}(\partial_{\imath}\xi)^2$. Rescaling $\xi=\xi_{\mathrm{scl}}/\mu$ makes the kinetic term $-\tfrac12\sum_{\imath}(\partial_{\imath}\xi_{\mathrm{scl}})^2$, the healthy Klein–Gordon sign, and the mixing $+\mu\sum_{\imath} A_{\imath}\partial_{\imath}\xi_{\mathrm{scl}}$, so the Lagrangian reads as a massless vector, a massless scalar and a derivative mixing of strength $\mu$. The mixing is removed by the local transformation the symmetry permits; the Lagrangian has five field components and one local symmetry, and describes three physical polarisations.

### 3. The scalar's equation is the divergence of the vector's

The vector equation is $\tilde{\nabla}_\Phi\tilde{F}-\mu^2\tilde{A}_{\Phi,\mathrm{u}}=0$ and the scalar equation is $\mu^2\langle\tilde{\nabla}_\Phi,\tilde{A}_{\Phi,\mathrm{u}}\rangle_\natural=0$.

Taking the divergence of the vector equation gives $\partial_{\jmath}\tilde{\nabla}_\Phi\tilde{F}-\mu^2\langle\tilde{\nabla}_\Phi,\tilde{A}_{\Phi,\mathrm{u}}\rangle_\natural=0$, and the first term vanishes identically by the antisymmetry of $F$ — so the scalar equation is not independent but is the divergence of the vector's, and the system over-determines nothing.

### 4. Two representatives, one count

The Stueckelberg ($*$-unitary) fixing sets $\xi\mapsto0$ by $\Gamma=\xi$; the Lagrangian then reduces to the Proca one, and the count is the Proca count: four components of $A_{\imath}$, one constraint from the deformed Gauss law, three physical polarisations — the scalar absorbed into the longitudinal polarisation.

The covariant $R_\zeta$ family keeps the scalar and imposes $G=\langle\tilde{\nabla}_\Phi,\tilde{A}_\Phi\rangle_\natural-\zeta\mu^2\xi=0$; with $\mathcal{L}_\zeta=\mathcal{L}_{\mathrm{S}}-\frac{1}{2\zeta}G^2$ the vector propagator is $D_{\imath\jmath}(p)=-\frac{i}{N+\mu^2}(\delta_{\imath\jmath}+\frac{(\zeta-1)p_{\imath} p_{\jmath}}{N+\zeta\mu^2})$, reducing to the Proca propagator as $\zeta\to\infty$, and the scalar carries mass $\zeta\mu^2$. The parameter interpolates between the unitary fixing condition at $\zeta\to\infty$, where the scalar mass becomes infinite and the scalar decouples, and the Landau-type end.

The count is the same in every representative: fields $4+1=5$, minus one local symmetry, minus one mass-term constraint, gives three physical modes — the local symmetry removing the scalar by fixing it to a function of the vector (zero in the unitary condition), the mass term removing the timelike component. In the $R_\zeta$ representative the three are two transverse vectors and one longitudinal mixture.

### 5. The abelian Higgs is the same construction plus a potential, and each mechanism's cost is exact

The abelian Higgs couples the vector to a complex central scalar with $V=\beta(\xi^*\xi-v^2/2)^2$ and $D_{\imath}=\partial_{\imath}+i\kappa A_{\imath}$, whose minimum is at $|\xi|=v/\sqrt2$; writing $\xi=\varrho e^{i\theta_{\mathrm{fld}}}$, the phase enters only through the combination $A_{\imath}+\frac{1}{\kappa}\partial_{\imath}\theta_{\mathrm{fld}}$ and shifts under a local transformation. The Stueckelberg field *is* that phase, and the Stueckelberg Lagrangian is what remains of the Higgs Lagrangian when the radial mode is removed — held at its vacuum value — with $\xi=-\frac{v}{\mu}\theta_{\mathrm{fld}}$ and $\mu=\kappa v=2\pi Q v$. Conversely the abelian Higgs is the ultraviolet completion: the Stueckelberg mass is a parameter $\mu$, and the Higgs gives it a dynamical origin $\mu=\kappa\langle\varrho\rangle$ plus a radial mode the Stueckelberg model omits.

The explicit limit: with $\xi=\frac{1}{\sqrt2}(\varrho+v)e^{i\theta_{\mathrm{fld}}}$, $D_{\imath}\xi=\frac{1}{\sqrt2}e^{i\theta_{\mathrm{fld}}}[\partial_{\imath}\varrho+i(\varrho+v)(\partial_{\imath}\theta_{\mathrm{fld}}+\kappa A_{\imath})]$, so the Goldstone enters through $A_{\imath}+\frac{1}{\kappa}\partial_{\imath}\theta_{\mathrm{fld}}$ and the local transformation $\xi\mapsto e^{i\kappa\Gamma}\xi$, $A_{\imath}\mapsto A_{\imath}-\partial_{\imath}\Gamma$ shifts $\theta_{\mathrm{fld}}\mapsto\theta_{\mathrm{fld}}+\kappa\Gamma$ — the same shift; the radial mode has mass $m_h^2=2\beta v^2$.

| | Stueckelberg | Abelian Higgs |
|---|---|---|
| field | central scalar $\xi$ | complex central scalar $\xi$ |
| symmetry of the mass term | shift $\xi\to\xi-\Gamma$ | phase rotation |
| potential | none | $V=\beta(\xi^*\xi-v^2/2)^2$ |
| vacuum value | none | $\lvert\xi\rvert=v/\sqrt2$ |
| mass | parameter $\mu$ | $\mu=\kappa v=2\pi Q v$ |
| radial mode | absent (or infinitely heavy) | present, $m_h=\sqrt{2\beta}\,v$ |
| Goldstone mode | $\xi$, kept or removed by the representative | $\theta_{\mathrm{fld}}$, same |
| parameters | $\mu$ | $v$ and $\beta$ (or $v$ and $m_h$) |

One parameter and no potential against two parameters and a potential; both give the same mass, and in the limit where the radial mode decouples the Higgs description reduces to the Stueckelberg one — neither is more fundamental.

### 6. Why the framework's route is this one, and where it stops

The Stueckelberg field is the phase $\tilde{Q}_5$ of the central scalar $\tilde{\Xi}_{\mathrm{St}}=\varrho\exp(i\tilde{Q}_5)\in\mathbb{B}_C$ with $\tilde{Q}_5=\xi e_t$, so both it and the vector lie in the same two-dimensional centre that carries the abelian symmetry group; the invariant $\tilde{A}_{\Phi,\mathrm{u}}$ is what the covariant derivative of a central scalar produces.

Three properties make it natural: it requires only the shift, since the central scalar's phase *is* a shift field under the central local symmetry and no potential or vacuum value is needed — the algebra does not supply a potential for the central scalar; it is the Proca mass made invariant with a central addition; and it keeps the field content minimal, with two real central directions sufficing.

What does not carry over: the non-abelian case. A Stueckelberg field is a local transformation promoted to a dynamical field; for the abelian factor that is a phase, which the centre supplies, but for the compact factor the object would be $\tilde{U}^*\partial_{\imath}\tilde{U}\in\mathfrak{su}(2)$ with $\tilde{U}$ in $\mathrm{SU}(2)$ — well posed, since the form takes values in the closed Lie algebra and $\mathrm{SU}(2)$ is compact, so its pointwise length is defined. The framework cannot supply it: a field in $\mathrm{SU}(2)$ is a field in the group, not an element of the algebra, and the framework's own scalar is central — it reaches the circle and no more, so the abelian Stueckelberg field is the shadow of the rotor-valued one taken along the centre. In the non-abelian theory $F$ is not invariant but transforms in the adjoint, $F_{2,\imath\jmath}=UF_{\imath\jmath}U^{-1}$, and a scalar that compensates must transform in the adjoint too.

Not supplied: the mechanism does not generate the mass from a vacuum value — $\mu$ is a parameter and its value is not explained — it does not extend to the compact factor, and it does not supply the fermion masses.

## Five-Sentence Summary

1. The Proca mass term fails to be invariant under the abelian local transformation, leaving a theory whose longitudinal propagator part grows with energy and whose third polarisation is inserted by hand.
2. The Stueckelberg field is a central scalar that shifts with the transformation parameter, so the combination $\tilde{A}_{\Phi,\mathrm{u}}=\tilde{A}_\Phi-\tilde{\nabla}_\Phi\xi$ is invariant and the mass term built from it is invariant under the original symmetry.
3. The scalar equation is the divergence of the vector equation, so nothing is over-determined, and the count $4+1-1-1=3$ holds in every representative whether the scalar is fixed to zero or kept with mass $\zeta\mu^2$.
4. The abelian Higgs is the same construction with a potential and a radial mode, with the Stueckelberg field the phase and $\mu=\kappa v$; it costs two parameters against one, and reduces to Stueckelberg when the radial mode decouples.
5. The framework's central scalar supplies exactly this phase, which is why the mechanism is its natural route to a massive abelian vector — and why it stops at the abelian factor, since the non-abelian version needs an adjoint field the central scalar is not.

## One-Sentence Version

The Stueckelberg mechanism makes the Proca mass invariant by promoting the abelian transformation parameter to a central shift field, preserving the symmetry, the three-mode count and the field content at the price of one parameter and no potential, and in this framework that phase is precisely what the centre supplies — which is also why it cannot reach the compact factor.

## What This Simplification Omits

- The introduction's list of companion articles, the derivation of where the extra degree of freedom comes from beyond the counting statement, the full $R_\zeta$ algebra, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the Proca Lagrangian, equation and Lorenz condition with the $O(\mu^2)$ failure; the expanded shifted square; the three consequences including the growing longitudinal part; the Stueckelberg Lagrangian, its invariance and the explicit polynomial check; the "original symmetry, not a new one" statement and the minimality claim; the three expansion pieces and the rescaling with its signs; the five components and three polarisations; both equations and the divergence argument; both fixings with $\xi=0$, $G$, the propagator, $\zeta\mu^2$ and the two limits; the $5-1-1=3$ count and its distribution; the polar-form Higgs relation with $\mu=\kappa v=2\pi Q v$, $m_h^2=2\beta v^2$ and the explicit covariant derivative; the full comparison table; the central-scalar reading with $\tilde{\Xi}_{\mathrm{St}}$; the three naturalness properties; the non-abelian obstruction with $\tilde{U}^*\partial_{\imath}\tilde{U}$ and the adjoint transformation; and the not-supplied list.
