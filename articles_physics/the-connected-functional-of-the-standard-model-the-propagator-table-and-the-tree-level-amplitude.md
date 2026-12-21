# __The Connected Functional of the Standard Model: The Propagator Table and the Tree-Level Amplitude__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-connected-functional-of-the-standard-model-the-propagator-table-and-the-tree-level-amplitude_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The broken phase's $Z$ is fixed. What is its logarithm, what are its five propagators, and what does the tree-level part of it produce?

**The answer.**

$$
\boxed{\;W[\tilde J]=\tfrac12\bigl\langle J,K^{-1}J\bigr\rangle+\cdots,
\qquad
K^{-1}\in\{\text{massive vector, photon, Goldstone, ghost, physical scalar}\},
\qquad
W_{\mathrm{tree}}=S[H_{\mathrm{cl}}]+\langle J,H_{\mathrm{cl}}\rangle;\;}
$$

five types, one table, and a tree-level part that is the sourced field equations read at their solution.

**Three statements, and the second is the corpus's own.** The Gaussian at the broken vacuum has five propagator types and not two, because the fixing puts the Goldstones and the ghosts in the spectrum and because the physical scalar is one field and not four. The Ward–Takahashi identities are invariances of $Z$ and not of $W$: $W$ is not invariant, and the statement that it is gauge-independent on shell is a different and weaker statement. And the Goldstone equivalence theorem is the statement that the $\zeta$-dependent pieces cancel between the Goldstone and the ghost — a cancellation in $W$, not in an amplitude by accident.

**The scope.** Below $M_{\mathrm{VR}}$, at the broken vacuum, tree level for the amplitude and the Gaussian, with the five types and one parameter $\zeta$.

**Position.** The second article of the chain, after [the generating functional](the-generating-functional-of-the-standard-model-sources-fixing-the-ghosts-and-the-angle.html). The propagator table is [the electroweak apparatus](the-quantum-apparatus-of-the-electroweak-particular-cases-five-propagators-four-ghost-pairs-and-one-parameter.html)'s and is cited; the Ward identity is [the Schwinger–Dyson article](the-schwinger-dyson-equations-and-the-ward-takahashi-identities-in-biquaternionic-form.html)'s; the amplitude's reduction is [LSZ](the-lsz-reduction-formula-in-biquaternionic-form.html)'s.

## The Gaussian at the Broken Vacuum

**One kernel, five types, and the fifth is the one a reader forgets.** The quadratic part of the broken phase's Lagrangian is not a sum over four fields; it is a matrix in the space of the twelve gauge fields and the four scalar components, and its inverse has five distinct behaviours:

| type | field | propagator's denominator | pole |
|---|---|---|---|
| massive vector | $W_{\pm}$, $Z$ | $p^{2}-M^{2}$ on the transverse part | $p^{2}=M_{W}^{2},M_{Z}^{2}$ |
| photon | $A$ | $p^{2}$ on the transverse part | $p^{2}=0$ |
| Goldstone | $\xi_{\pm}$, $\xi_{0}$ | $p^{2}-\zeta M^{2}$ | $p^{2}=\zeta M^{2}$ |
| ghost | $c$, $\bar c$ | $p^{2}-\zeta M^{2}$ | $p^{2}=\zeta M^{2}$ |
| physical scalar | $h$ | $p^{2}-m_{h}^{2}$ | $p^{2}=m_{h}^{2}$ |

**Why the table is five and not three.** A reader who counts only the physical particles counts two — the massive vectors and the scalar — and loses the Goldstones because they are "eaten" and the ghosts because they are "unphysical". In $Z$ they are neither: they are fields with propagators, their poles are at $\zeta M^{2}$, and the cancellation that makes them invisible in an amplitude is a cancellation between them and not an absence.

**The mixing is resolved by the fixing, and that is what the fixing is for.** In the neutral sector the four fields $(W_{3},B)$ mix through the mass matrix, whose eigenvalues are $M_{Z}^{2}$ and zero; the rotation that diagonalises it is the weak angle, and the massless eigenvector is the photon. The mixing is a property of the quadratic form and not of the group, which is why the photon's couplings are what they are after the rotation and not before.

**What the Gaussian's inverse is not.** It is not the propagator of the unbroken theory with masses inserted. The unbroken propagator has one type per field and no Goldstone; the broken one has five because the fixing of a broken group must fix the directions the Goldstones parametrise. The difference is the whole content of the Higgs mechanism as a statement about $Z$.

## The Ward–Takahashi Identities: $Z$'s Invariance, Not $W$'s

**The identity, in its general form.** The gauge invariance of the measure and of the action gives

$$
0=\int\mathcal{D}\xi\;\frac{\delta}{\delta\xi}\Bigl[\mathcal{O}[\xi]\,e^{i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}}}\Bigr],
$$

for any operator $\mathcal{O}$ and any field $\xi$ along a gauge direction. With $\mathcal{O}=1$ and $\xi$ the gauge field, the identity says that the divergence of the current is a contact term; with $\mathcal{O}$ a product of fields it relates an $n$-point function to an $(n-1)$-point one. That is [the Schwinger–Dyson article](the-schwinger-dyson-equations-and-the-ward-takahashi-identities-in-biquaternionic-form.html)'s statement, and it is about $Z$.

**Why it is not $W$'s invariance.** $W=-i\ln Z$ up to the $\frac{1}{2\pi}$, so a relation that is linear in $Z$ becomes a relation among $W$'s derivatives with an extra term from the logarithm. In practice: $Z$ is invariant under a gauge transformation only when the source is transformed too, and $W$ inherits that transformation and not an invariance. A reader who writes "$W$ is gauge-invariant" has dropped the transformation of the source, and the dropped term is exactly the one the Goldstone equivalence theorem is about.

**The consequence the corpus uses.** Every Ward identity in this phase is read as a statement about $Z$'s response to a gauge transformation of the source, and every "gauge independence" statement about an amplitude is then a statement about the residue at the pole after the sources are removed. The two-step reading is what keeps the identities from being applied where they do not hold.

**The broken-phase form.** With the fixing, the identity acquires the ghost term: the transformation of the gauge field is compensated by the transformation of the ghost, and the identity that survives is the Slavnov–Taylor one. The corpus's Schwinger–Dyson article states the general form; what the model adds is which fields the transformation acts on and which masses appear — $M_{W}$ in the longitudinal Ward identity, $M_{Z}$ in the neutral one, and zero in the photon's.

## The Identity Written Out: One Line, Three Propagators

**The propagator, in $R_{\xi}$.** The massive vector's propagator is

$$
D_{\imath\jmath}(k)=\frac{-i}{k^{2}-M^{2}}\Bigl[\eta_{\imath\jmath}-\frac{k_{\imath}k_{\jmath}}{k^{2}}\Bigr]-\frac{i\,\zeta\,k_{\imath}k_{\jmath}}{k^{2}\,\bigl(k^{2}-\zeta M^{2}\bigr)},
$$

and the second term is the one everything in this article is about. It is purely longitudinal, its pole is at $k^{2}=\zeta M^{2}$ — exactly where the Goldstone's pole is — and its coefficient is $\zeta$ and not one. The $\zeta$ is not decoration: it is the same $\zeta$ that multiplies the Goldstone–gauge mixing term, whose vertex is $\zeta M$, so the second term's numerator is the square of that vertex over the Goldstone's propagator, and the longitudinal piece and the Goldstone's exchange carry one $\zeta$ each and cancel between them.

**The same coefficient read at the three limits.** At $\zeta=1$ the bracket and the second term combine into $-i\eta_{\imath\jmath}/(k^{2}-M^{2})$, the Feynman gauge, and at that value the two poles sit together with equal residue. At $\zeta\to0$ the second term vanishes identically, the propagator is purely transverse, and the Goldstone's mass $\zeta M^{2}$ vanishes with it — the term and the mode disappear together, which is the same statement. At $\zeta\to\infty$ the second term becomes $+i\,k_{\imath}k_{\jmath}/(k^{2}M^{2})$ and the propagator is the unitary-gauge one that grows like $k^{2}/M^{2}$. A coefficient of one instead of $\zeta$ gives the wrong $\zeta\to\infty$ limit and a spurious pole at $k^{2}=0$, which is why the factor is written out here.

**The Ward identity, contracted.** For an external conserved current $J_{\imath}$ with $k_{\imath}J_{\imath}=0$, the second term's contribution vanishes identically, because $k_{\imath}k_{\imath}k_{\jmath}=k^{2}k_{\jmath}$ against $J_{\jmath}$ gives $k_{\jmath}J_{\jmath}$ times $k^{2}/k^{2}$. That is the trivial half. The nontrivial half is the *Green's function* identity, which for the $W$ reads

$$
k_{\imath}\,\Gamma_{\imath\jmath}(k)=M_{W}\,\Gamma_{\xi\jmath}(k)-\bigl(\text{ghost term}\bigr),
$$

with $\Gamma$ the one-particle-irreducible vertex and $\Gamma_{\xi\jmath}$ the Goldstone–vector mixed vertex. The right side is what makes the left side's longitudinal part vanish on shell: the Goldstone's contribution cancels the mass term, and the ghost's cancels the remainder in the non-Abelian case. Three propagators, one identity, and the cancellation is among the three.

**Why the identity must be stated at the level of vertices and not only of propagators.** A propagator's longitudinal part can always be removed by hand in a computation with conserved external currents; a loop's can not, because the loop integral's longitudinal part is contracted with an internal momentum that is integrated over, and the surface term is where the anomaly would live. That is why the identity is a statement about $\Gamma$'s vertices and why the ghost term is not optional: dropping it gives a $\zeta$-dependent one-loop amplitude, which is the standard first error in a broken-phase computation.

**The three masses, in the three identities.** $M_{W}$ in the charged one, $M_{Z}$ in the neutral one, zero in the photon's — and the zero is the reason the photon's identity is the ordinary Ward identity of QED and needs no Goldstone. The pattern is worth carrying: **the mass in the identity is the mass the fixing's Goldstone carries**, and a reader who sees a mass appear in a Ward identity should look for the Goldstone that cancels it.

**The check the line offers.** Take the $W$'s propagator, contract with $k_{\imath}$, and compare with $M_{W}$ times the Goldstone propagator $i/(k^{2}-\zeta M^{2})$: the two agree at the pole and differ by a contact term off it, and the contact term is the $k_{\imath}k_{\jmath}/k^{2}$ piece that a conserved current annihilates. Doing the check once at tree level is what makes the loop statement believable; doing it only at the pole is what makes the equivalence theorem look like a coincidence.

## $W$ at Tree Level, and the Sourced Field Equations

**The transform, as in the primordial rung and with one difference.** At order zero $W_{\mathrm{tree}}=S[\xi_{\mathrm{cl}}]+\langle J,\xi_{\mathrm{cl}}\rangle$, where $\xi_{\mathrm{cl}}$ solves the sourced equations. The difference from the primordial rung is that the expansion point is nonzero: $\xi_{\mathrm{cl}}$ at $\tilde J=0$ is $H=v/\sqrt2$ and not zero, so the sourced equations are the equations for a fluctuation about a vacuum and the tree-level $W$ carries $v$ in its coefficients.

**The equations, in the broken phase's form.** The gauge field's equation is the Yang–Mills equation with the massive term $M^{2}A$ and the currents of the fermions and of the scalar; the scalar's is the Higgs equation with the potential's cubic and quartic; the fermions' are the Dirac equations with $m_{f}=y_{f}v/\sqrt2$. The three are coupled, and the coupling is what makes a tree amplitude more than a product of propagators when a loop is closed — at tree level it is a product, and that is the whole simplification.

**Why the tree-level amplitude is a product and not a sum of products.** A tree diagram has no closed loop, so it is a product of vertices and propagators along each external line and a sum over the diagrams' topologies. The sum is over topologies and not over loop orders, and the difference matters: a tree amplitude at this rung already contains every power of the couplings that the topology requires.

**Three tree-level statements worth carrying.**

- **The $s$-channel pole is the physical mass.** The residue at $p^{2}=M_{Z}^{2}$ is the $Z$'s coupling to the external currents, and the $\zeta$-dependent part of the propagator does not contribute because the pole is transverse there. This is the amplitude-level shadow of the Ward identity.
- **The four-fermion amplitude is one exchange.** At energies below $M_{W}$, the $W$ exchange is a contact interaction with coefficient $g^{2}/8M_{W}^{2}=G_{F}/\sqrt2$, and the identity is the statement that $G_{F}$ is not a new parameter but $v$'s.
- **The Higgs amplitude is the potential's third derivative.** The $hHH$ and $hhhh$ vertices are read from $V$, and the couplings are $\lambda v$ and $\lambda$, so a measurement of the triple-Higgs coupling is a measurement of $\lambda$ and not of a new number.

## The Goldstone Equivalence Theorem as a Cancellation in $W$

**The statement.** At energies large against $M_{W}$, the amplitude for emitting a longitudinal $W$ equals the amplitude for emitting the corresponding Goldstone, up to corrections of order $M_{W}/E$. In the language of this article: the $\zeta$-dependent part of the vector propagator and the $\zeta$-dependent part of the Goldstone propagator cancel, and what survives is the Goldstone's coupling at the pole.

**Why it is a statement about $W$ and not about a diagram.** The two $\zeta$-dependent pieces are both in $W$'s quadratic part, and their cancellation is the statement that $W$'s $\zeta$-dependence is confined to a contact term that does not contribute at the pole. A diagram-by-diagram proof exists and is longer; the functional statement is one line and is the corpus's route.

**What the theorem does and does not license.**

- **It licenses** replacing a longitudinal vector by its Goldstone in a high-energy amplitude, which is what makes the equivalence theorem useful.
- **It does not license** replacing a transverse vector by anything: the theorem is about the longitudinal part, and at low energy the longitudinal part is the suppressed one.
- **It does not hold off shell**, because off shell the contact term is nonzero and the two amplitudes differ by it.

**The ghost's role.** The ghost's propagator has the same $\zeta M^{2}$ pole, and its contribution is what makes the cancellation exact rather than approximate in the Abelian limit. In the non-Abelian case the cancellation is the Slavnov–Taylor identity's, and the ghost is again the term that closes it.

## What This Article Does Not Do

**It does not recompute the propagator table.** The five types, the four ghost pairs and the one parameter are [the apparatus article](the-quantum-apparatus-of-the-electroweak-particular-cases-five-propagators-four-ghost-pairs-and-one-parameter.html)'s, and the QCD sector's is the strong-force category's. What is added here is the reading of the table as one kernel's inverse and the two functional statements about it.

**It does not cross $M_{\mathrm{VR}}$.** Above the restructuring the vacuum is $\Xi=0$, the kernel is block diagonal in three carriers, and there are no Goldstones because nothing is broken. The five types are a broken-phase phenomenon and the primordial rung has three.

**It does not compute a loop.** The one-loop content of this phase is [the effective action](the-effective-action-of-the-standard-model-1pi-the-smeft-tower-and-the-quantum-equation-of-motion.html)'s, where the tower and the loop series meet.

## One Amplitude, Worked

**The process.** $e_{+}e_{-}\to\mu_{+}\mu_{-}$, at energies well above $M_{Z}$ and well below the tower's scale, so that both the photon and the $Z$ propagate and no four-fermion operator contributes. Two diagrams, one per propagator type, and their sum is the amplitude the table produces.

**The two propagators, and what each contributes.**

$$
\mathcal{M}=\mathcal{M}_{\gamma}+\mathcal{M}_{Z},
\qquad
\mathcal{M}_{\gamma}=\frac{e^{2}}{p^{2}}\,j_{\mathrm{em},\imath}j_{\imath,\mathrm{em}},
\qquad
\mathcal{M}_{Z}=\frac{g^{2}/4}{p^{2}-M_{Z}^{2}}\,\frac{1}{1-\tfrac{\zeta M_{Z}^{2}}{p^{2}}}\,j_{\imath,Z}j_{\imath,Z},
$$

with the $\zeta$-dependent factor written on the $Z$'s longitudinal part. The photon's denominator has no $\zeta$ and no mass; the $Z$'s has both, and the second factor is the one that must not survive.

**Why the $\zeta$-dependent factor does not contribute.** The currents $j_{Z}$ of the external fermions are conserved at the vertex — the external legs are on shell and transverse — so the longitudinal part of the $Z$'s propagator contracts with a conserved current and vanishes. The statement is the amplitude-level Ward identity, and it is the reason the cross section can be computed with the transverse part alone. In a process with a *longitudinal* external $Z$ the contraction does not vanish, and the Goldstone's exchange is what cancels the $\zeta$-dependence instead — the equivalence theorem, in the one place a reader can watch it happen.

**The interference, and the observable that carries the angle.** The two amplitudes interfere, and the interference term is not symmetric in the scattering angle: the photon is vector-like and the $Z$ is not, so the forward-backward asymmetry $A_{FB}$ measures the product of the two couplings. Two things follow, and both are the article's:

- **The asymmetry is the $\sin^{2}\theta_{W}$ measurement.** It is read from the interference and not from either amplitude alone, which is why a computation that drops one diagram gets a finite and wrong asymmetry.
- **The $Z$'s width is a loop statement.** The propagator written above has a real pole; the physical propagator's pole is displaced by the fermion loops, and the displacement is the width. At the order of this article the displacement is not written, and the omission is stated rather than hidden.

**What the amplitude shows about the four types.** The massive vector appears as $\mathcal{M}_{Z}$, the photon as $\mathcal{M}_{\gamma}$; the Goldstone and the ghost appear only inside the $\zeta$-dependent factor that cancels; and the physical scalar does not appear at all, because no external Higgs is emitted. Four of the five types are present in one process, and the fifth's absence is a statement about the process and not about the table.

**The check the process offers.** The propagator's low-energy limit is a contact term, and its coefficient must be the Fermi constant. For the $W$ the reduction needs no angle: at $p^{2}\ll M_W$ the propagator gives $\hat g^2/(8M_W^2)=G_F/\sqrt2$, which is the definition of $v$, $1/v^{2}=\sqrt2\,G_F$, read backwards. For the $Z$ the same reduction gives $(g^{2}+g'^{2})/8M_Z^{2}$, and that this equals the $W$'s is not an identity of the group: it is $\rho=1$, the tree-level relation $M_W=M_Z\cos\theta_W$. A computation whose low-energy limit misses $G_F/\sqrt2$ has a coupling wrong; one that reaches $G_F/\sqrt2$ from the $Z$ alone has used $\rho=1$ and should say so.

## Checks

1. **Five types, five denominators.** Massive vector $p^{2}-M^{2}$, photon $p^{2}$, Goldstone $p^{2}-\zeta M^{2}$, ghost $p^{2}-\zeta M^{2}$, scalar $p^{2}-m_{h}^{2}$; the last two share the pole by construction. $\checkmark$
2. **The neutral mixing has one massless eigenvalue.** $\det(M^{2})=0$ in the neutral block, so the photon is massless and its eigenvector is the weak rotation of $(W_{3},B)$. $\checkmark$
3. **The Ward identity is about $Z$.** $\langle\delta\mathcal{O}\rangle+\langle\mathcal{O}\,\delta S\rangle=0$, linear in $Z$; the logarithm turns it into a relation among $W$'s derivatives with a source term. $\checkmark$
4. **$G_{F}$ is $v$'s.** $g^{2}/8M_{W}^{2}=1/(2v^{2})=G_{F}/\sqrt2$, so $G_{F}$ carries no parameter of its own. $\checkmark$
5. **The equivalence theorem is a cancellation at the pole.** Both $\zeta$-dependent pieces are in $K^{-1}$'s longitudinal part; the contact term does not contribute at $p^{2}=M^{2}$. $\checkmark$

## Summary

The connected functional of the broken phase is one kernel's inverse with five types — massive vector, photon, Goldstone, ghost, physical scalar — because the fixing of a broken group puts the Goldstones and the ghosts in the spectrum. The Ward identities are $Z$'s invariance and not $W$'s, and the difference is the source's transformation. At tree level $W$ is the sourced action at the sourced solution, and the amplitude is a product of vertices and propagators along the topologies. The Goldstone equivalence theorem is the cancellation of the $\zeta$-dependent parts of the vector and Goldstone propagators at the pole, which is why it is a statement about $W$ and not about a diagram.

## Summary of Notation

| symbol | meaning |
|---|---|
| $K^{-1}$ | the propagator, the inverse of the broken-phase quadratic kernel |
| $M_{W},M_{Z},m_{h}$ | the three masses the vacuum supplies |
| $\zeta$ | the gauge parameter; the Goldstone's and ghost's pole is at $\zeta M^{2}$ |
| $G_{F}$ | $1/(\sqrt2\,v^{2})$, not an independent parameter |

## Further Reading

- [The Generating Functional of the Standard Model](the-generating-functional-of-the-standard-model-sources-fixing-the-ghosts-and-the-angle.html), for the roster and the fixing.
- [The Quantum Apparatus of the Electroweak Particular Cases](the-quantum-apparatus-of-the-electroweak-particular-cases-five-propagators-four-ghost-pairs-and-one-parameter.html), for the five propagators and the four ghost pairs.
- [The Schwinger–Dyson Equations and the Ward–Takahashi Identities](the-schwinger-dyson-equations-and-the-ward-takahashi-identities-in-biquaternionic-form.html), for the identity's general form.
- [Fixing the Representative in the Electroweak Theory](fixing-the-representative-in-the-electroweak-theory-r-xi-conditions-ghosts-and-the-goldstone-equivalence-theorem.html), for the equivalence theorem.
- [The LSZ Reduction Formula in Biquaternionic Form](the-lsz-reduction-formula-in-biquaternionic-form.html), for the passage from $W$ to the amplitude.
