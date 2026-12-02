# __The Fermion Self-Energy and the Mass Pole__

----> <a href="../articles_physics_simplified/the-fermion-self-energy-and-the-mass-pole_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The fermion's self-energy has exactly **two** independent divergences, and each is fixed by a physical condition: the residue at the pole fixes the wavefunction counterterm, and the pole's position fixes the mass counterterm. The conditions are not scheme choices; the *values* are, and the article keeps the two apart.

**Why two and not one.** Because the fermion's propagator has two structures — a $\slashed p$ piece and a mass piece — and a divergence in each is independent. The decomposition into two form factors is the article's first result, and the count of counterterms follows from it.

**Why the mass pole is the article's subject.** Because it is the model's only definition of the physical fermion mass. The parameter $m_{1/2}$ is a number in the functional (1.2); the pole is where the particle is; and the difference between them is the self-energy's finite part. The article is the statement that the difference is computable and that the counterterm is what makes it finite.

**What the article does not do.** It does not compute the full self-energy's finite part — that is a standard integral and the corpus's QED article has it — and it does not discuss the on-shell scheme's renormalon. It states the decomposition, the count, and the two conditions.

**Standing.** The rules of 4.2, dimensional regularisation, and the on-shell scheme.

## The Diagram and the Decomposition

**The diagram.** A fermion emits and reabsorbs a photon: the one-loop self-energy, order $q^{2}$.

**Why the decomposition is possible.** The self-energy is a $4\times4$ matrix that depends on $p$ only through $\slashed p$ and the unit matrix. Lorentz invariance and the Dirac algebra then give

$$
\Sigma(p)=\slashed p\,A(p^{2})+m_{1/2}c\,B(p^{2}) ,
$$

with $A$ and $B$ two scalar functions. The decomposition is not an approximation; it is the most general form the matrix can take.

**Why two functions and not four.** The four possible matrix structures — $1,\gamma^{5},\gamma^{\mu},\gamma^{\mu}\gamma^{5}$ — reduce to two because the self-energy conserves parity and charge conjugation, and because $\slashed p$ is the only vector available. The reduction is a symmetry statement, and it is what makes the count two.

**Why the two functions are independent.** $A$ multiplies the kinetic structure and $B$ the mass structure. A divergence in $A$ renormalises the field's normalisation; a divergence in $B$ renormalises the mass. They cannot be combined, because they multiply different terms in the Lagrangian.

## The Counterterms

**The two.** $\delta Z_\psi$ for the wavefunction and $\delta m_\psi$ for the mass. In the renormalised Lagrangian the fermion's terms become

$$
(1+\delta Z_\psi)\bar\psi\,i\slashed\partial\psi-(m_{1/2}+\delta m_\psi)\bar\psi\psi ,
$$

with the counterterms' divergences chosen to cancel $\Sigma$'s.

**Why exactly two.** Because the Lagrangian has two fermion terms — kinetic and mass — and each needs one counterterm. A third would need a third structure, and the decomposition says there are only two.

**Why the counterterms are local.** A counterterm is a polynomial in momentum, and the two structures are the two polynomials available: $\slashed p$ and $1$. The divergences' momentum dependence is therefore absorbed exactly, which is the statement that the theory is renormalisable in this sector.

**What the counterterms do not fix.** The finite parts. A counterterm's divergence is fixed by the requirement that the renormalised quantity be finite; its finite part is fixed by the renormalisation condition, and the conditions are the next section.

## The Two Conditions

**The residue condition.** The renormalised propagator near the pole is

$$
S(p)\sim\frac{i Z_\psi}{\slashed p-m_{\text{phys}}c}\quad\text{as }\slashed p\to m_{\text{phys}}c ,
$$

and the condition is $Z_\psi=1$: the residue is one, by the canonical normalisation of 2.3.

**The pole condition.** The physical mass is defined as the pole's position:

$$
\slashed p-m_{1/2}c-\Sigma(p)\big|_{\slashed p=m_{\text{phys}}c}=0 .
$$

The condition is that $m_{\text{phys}}$ be the observed mass.

**Why the two conditions are independent.** The residue is the coefficient of the pole and the position is where the pole is. A shift of the mass moves the pole and does not change the residue at tree level; a rescaling of the field changes the residue and not the pole. The two conditions therefore fix the two counterterms independently.

**Why the conditions are not scheme choices.** Every scheme must reproduce the pole, because the pole is where the particle is. The *values* of the counterterms differ between schemes — $\overline{\mathrm{MS}}$ keeps only the divergence, on-shell keeps a finite part too — but the *conditions* are the same physical requirements. The article's distinction is between the conditions (fixed) and the scheme (chosen).

## The Pole and the Parameter

**The relation.** Expanding the pole condition to one loop,

$$
m_{\text{phys}}=m_{1/2}+\delta m_{\text{phys}},\qquad
\delta m_{\text{phys}}=\frac{3q^{2}}{8\pi^{2}}m_{1/2}\ln\frac{\Lambda}{m_{1/2}}+\cdots
$$

in the corpus's units, where the coefficient is the standard QED one.

**Why the coefficient is $3$ and not something else.** It is the QED anomalous dimension's, and it comes from the photon's transverse propagator's two polarisations and the Dirac trace's structure. The number is not the article's invention; it is the one-loop QED result, quoted in the corpus's notation.

**Why the parameter and the pole differ.** Because the self-energy's finite part is nonzero. The parameter is what the functional contains; the pole is what the spectrum shows; the difference is the loop's finite contribution. The article's statement is that the difference is computable and that the counterterm is what makes the computation finite.

**What the difference does not mean.** It does not mean the parameter is unphysical. It means the parameter is scheme-dependent: a different scheme gives a different $m_{1/2}$ for the same pole. The pole is the invariant, and the parameter is the scheme's label for it.

## The Ward Identity's Role

**The statement.** $Z_1=Z_2$, where $Z_1$ is the vertex's renormalisation and $Z_2=1+\delta Z_\psi$ the fermion's.

**Why it holds.** Because the vertex and the self-energy's $\slashed p$ piece are related by the same Ward identity of 4.1. Differentiating the identity with respect to the external momentum gives the relation between the two renormalisations.

**What it saves.** One counterterm. Without the identity the vertex would need its own divergent counterterm; with it, the vertex's renormalisation is the fermion's, and 6.1's count is one smaller than it would otherwise be.

**Why it is checked here.** Because the self-energy is where $Z_2$ is computed. The article's $\delta Z_\psi$ is the input to the identity, and 6.1's identity row is the output. The two articles are one calculation seen from two ends.

## What the Self-Energy Does Not Do

**It does not shift the charge.** The charge's renormalisation comes from the vertex and the photon's wavefunction (6.1's $\delta q$), not from the fermion's self-energy. The self-energy shifts the mass and the field's normalisation only.

**It does not generate a magnetic moment.** The magnetic moment is the *other* form factor, the one the decomposition dropped by parity and charge conjugation. The corpus's anomalous-moment article computes it, and it is a different structure: $\sigma^{\mu\nu}k_\nu$ rather than $\slashed p$ or $1$.

**It does not remove the divergence.** It exhibits it. The counterterm removes it, and the article's job is to state which counterterm and why exactly that one.

**It does not determine the scheme.** It determines the two conditions; the scheme is the choice of how to satisfy them, and 6.1 is where the choice is made explicit.

## The Integral, Written Out

**The diagram's value.** $\Sigma(p)=(-iq)^{2}\int\frac{\mathrm{d}^{4}k}{(2\pi)^{4}}\frac{i\gamma^{\mu}i(\slashed p-\slashed k+m)i\gamma_{\mu}}{((p-k)^{2}-m^{2})(k^{2}+i0)}$, with the photon's propagator in Feynman gauge. The numerator's $\gamma^{\mu}(\slashed p-\slashed k+m)\gamma_{\mu}$ reduces by the Dirac algebra to $-2(\slashed p-\slashed k)+4m$.

**The reduction.** The numerator becomes $-2\slashed p+2\slashed k+4m$, and the $\slashed k$ term's integral vanishes by symmetry. The remainder is proportional to $\slashed p$ and to $1$, which are the two form factors.

**The form factors.** $A$ and $B$ are the coefficients of $\slashed p$ and $m$ after the reduction, and each is a scalar integral. Their divergences are logarithmic and linear respectively, and the linear one is the mass's.

**The mass's quadratic sensitivity.** The $B$ integral has a quadratic divergence in a cutoff scheme and a logarithmic one in dimensional regularisation. The difference is the scheme's, and the physical mass's one-loop correction is the logarithmic part.

**The on-shell condition.** Setting $\slashed p=m$ gives $\Sigma=m(A+B)$, and the pole condition is $m_{\text{phys}}=m[1+A(m^{2})+B(m^{2})]$. The bracket is the one-loop correction, and its divergence is $\delta m$.

**The residue.** The derivative of $\Sigma$ with respect to $\slashed p$ at the pole gives the wavefunction's renormalisation, and the condition $Z_\psi=1$ fixes $\delta Z_\psi$'s finite part. The two conditions are independent because they involve different derivatives.

## The Residue and the Field

**The residue's meaning.** The propagator near the pole is $iZ/(\slashed p-m)$ with $Z=1+\delta Z_\psi+\ldots$. $Z$ is the probability that the field operator creates the one-particle state, and it is not one after loops.

**The LSZ reading.** The S-matrix's external legs carry $\sqrt{Z}$, and the cross section carries $Z$. A field with $Z\neq1$ is a field that only partly creates its particle, and the remainder is the multi-particle continuum.

**The condition.** $Z=1$ at the renormalisation point is a choice of field normalisation, not a physical statement. The physical statement is that cross sections are finite when the $Z$'s are included.

**The two counterterms' independence.** $\delta m$ shifts the pole's position; $\delta Z_\psi$ fixes the residue. A shift of the pole does not change the residue, and a rescaling does not move the pole, so the two conditions are independent.

**What a nonzero $Z$ costs.** It changes the relation between the field and the particle, and every operator's matrix element between one-particle states carries a factor. The model's loops therefore renormalise operators as well as parameters.

**The check.** The Ward identity relates $\delta Z_\psi$ to the vertex's counterterm, and the relation is the statement that the residue is not independent of the coupling's renormalisation.

## Summary

Two form factors, two counterterms, two conditions. The self-energy decomposes into a $\slashed p$ piece and a mass piece, each with one divergence; the residue condition fixes $\delta Z_\psi$ and the pole condition fixes $\delta m_\psi$. The parameter and the pole differ by the finite part, the difference is computable, and the Ward identity ties the fermion's renormalisation to the vertex's so that one counterterm is saved.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Sigma(p)$ | the fermion self-energy |
| $A(p^{2}),B(p^{2})$ | its two form factors |
| $\delta Z_\psi$ | the wavefunction counterterm |
| $\delta m_\psi$ | the mass counterterm |
| $m_{\text{phys}}$ | the pole mass |
| $Z_1,Z_2$ | vertex and fermion renormalisations |

## Further Reading

- *The Counterterm Inventory: Seven, One Identity, and One Protected Zero*, where the two counterterms are counted.
- *The Anomalous Magnetic Moment in Biquaternionic Form*, the form factor this article drops.
- *The Propagator Table and the Gauge Parameter*, the propagator whose pole this article defines.
- *The Running of the Charge and the Two Thresholds*, the running of a different quantity.
