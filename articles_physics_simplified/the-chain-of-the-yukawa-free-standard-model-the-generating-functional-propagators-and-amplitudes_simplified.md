# __The Chain of the Yukawa-Free Standard Model: The Generating Functional, Propagators and Amplitudes__ (simplified)

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-chain-of-the-yukawa-free-standard-model-the-generating-functional-propagators-and-amplitudes.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The generating functional is the gauge-fixed path integral over gauge fields, ghosts, the doublet and 45 massless Weyl components; its expansion yields propagators and vertices with no Yukawa insertion.

## The Load-Bearing Ideas

1. **Path integral.** Gauge-fixed measure for gluons, weak bosons, hypercharge boson, scalar, fermions and ghosts.
2. **Symmetry.** BRST/Slavnov–Taylor identities ensure gauge independence.
3. **Connections.** Propagators from the quadratic part; vertices from the interaction terms.
4. **Yukawa absence.** No Yukawa expansion; no fermion–Higgs vertices or mass insertions.
5. **Fermion loops.** Still present through gauge vertices.
6. **Effective action.** Same operator content as the classical action plus loop renormalisations; no fermion mass generated.

## Preserved Numbers and Qualifications

Connected and one-particle-irreducible functionals are $\ln Z$ and $\Gamma$. The five parameters renormalise from gauge and scalar loops. Chiral symmetry protects the massless fermion kinetic term.

## The Main Equation

$$
\boxed{\;
Z[J]=\int\mathcal D G\,\mathcal D W\,\mathcal D B\,\mathcal D H\,\mathcal D\psi\,\mathcal D\bar\psi\,\mathcal D c\,
e^{i\int d^4x(\mathcal L_{\mathrm{YF}}+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{ghost}}+J\Phi)},\qquad Y_{u,d,e}=0.\;}
$$

## Additional Review Points

- The boxed generating functional is $Z[J]=\int\mathcal D G\,\mathcal D W\,\mathcal D B\,\mathcal D H\,\mathcal D\psi\,\mathcal D\bar\psi\,\mathcal D c\,e^{i\int d^4x(\mathcal L_{\mathrm{YF}}+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{ghost}}+J\cdot\phi)}$.
- The effective action has the same operator structure as the classical action plus loop corrections; it depends on five parameters and no Yukawa coupling.
- The fermion propagator is massless, $i k\!\!\!/(k^2+i\epsilon)$, and the scalar propagator is $i/(k^2-m_h^2+i\epsilon)$.
- The perturbative expansion contains the full gauge, ghost, Higgs and gauge–Higgs vertices and no $h\bar ff$, Goldstone–fermion or charged-Higgs–fermion vertex.
- The chain from sources to connected correlators to amputated amplitudes is the standard LSZ construction, with massless fermion wavefunctions and massive vector polarisations.

## Key Checks and Limits

**Derivation snapshot.** Write the path integral $Z[J]=\int\mathcal D G\,\mathcal D W\,\mathcal D B\,\mathcal D H\,\mathcal D\psi\,\mathcal D\bar\psi\,\mathcal D c\,e^{i\int d^4x(\mathcal L_{\mathrm{YF}}+\mathcal L_{\mathrm{gf}}+\mathcal L_{\mathrm{ghost}}+J\cdot\phi)}$. Expand around the vacuum in the broken phase, separating the quadratic terms, the interactions and the source couplings. Introduce the generating functional $W[J]$ and the effective action $\Gamma[\phi]$ by Legendre transformation; the connected and one-particle-irreducible correlators follow by functional differentiation. The Yukawa matrices vanish, so the fermion–scalar source coupling is absent and the free fermion propagator has no mass insertion. Expand the interaction vertices: gauge self-interactions, fermion–gauge couplings, scalar potential terms and gauge–Higgs couplings; no Yukawa vertex appears. Obtain the amplitudes as sums over connected diagrams with external propagators removed and the amputated on-shell wavefunctions; the massless fermions have no threshold and the massive vectors have their Proca polarisations.

**Counting check.** The generating functional depends only on $g_s,g,g_{\mathrm Y},v,m_h$ and the gauge-fixing parameters; the source terms for fermions couple to massless chiral fields. The fields are twelve gauge bosons, $45$ massless Weyl components and one complex scalar doublet; all Yukawa matrices vanish.

**Limit check.** Restoring the Yukawa matrices adds fermion–scalar source couplings and mass terms; the chain structure is otherwise unchanged. Deleting the weak and scalar sectors leaves the QCD+QED generating functional with massless quarks and charged leptons, gluons and the photon. Taking the free limit keeps only the quadratic part of the generating functional, giving free propagators with independent bosonic masses.

**Consistency check.** Verify that every term in the exponent is the classical density plus gauge fixing and ghosts plus sources and that no Yukawa term is present. Check that the quadratic part inverts to the stated propagators: massless fermion, massive and massless vector, Higgs and ghost. Check that the interaction expansion generates the gauge self-vertices and gauge–fermion vertices but no Yukawa vertices. Check the LSZ amputation for massless fermions and massive vectors; the external wavefunctions carry the correct normalisations.

**Place in the category.** This simplified account keeps the claim, the main equation, the load-bearing facts and the limits; the full article supplies the detailed derivation, the consistency audit, the internal links and the convention notes.

## Why This Article Is Longer Than a Bare Definition

The full article defines every symbol, writes the expanded equations and vertices, separates the classical density from the promoted quantum action where relevant, and states the parameter ledger, the sign conventions and the limits that connect this slot to the parent Standard Model and to the neighbouring categories. The simplified version keeps those load-bearing facts and compresses the derivation; it does not introduce a different convention.

**Parent and neighbour check.** Generating functional: path integral measure and sources — gauge fields, ghosts, scalar doublet and massless Weyl fermions; no Yukawa interaction. Chain: sources to correlators to amplitudes — standard LSZ chain with massless fermions and massive vector polarisations. Restoring Yukawa couplings gives the Standard Model parent with massive fermions; deleting fields or interactions gives the QCD+QED, Bosonic Electroweak, Yukawa-free Electroweak or Free Layer boundary described above. The massless chiral fermions remain unless explicitly deleted, so the gauge beta functions keep their fermion-loop contributions whenever the corresponding gauge group and matter are present.

## Five-Sentence Summary

The path integral is gauge-fixed by ghosts. Expanding it gives the propagators of the gauge, scalar and massless-fermion fields. Vertices are the gauge and Higgs-sector ones. No Yukawa insertion exists. Fermion loops enter through gauge couplings only.

## One-Sentence Version

Chain from path integral to propagators and amplitudes in the Yukawa-free Standard Model, with no Yukawa block.

## What This Simplification Omits

The explicit BRST source identities and effective-action derivation.

The full article writes the path integral, the effective action, the LSZ reduction and the diagrammatic expansion in detail.
