# __The Dirac Equation: What the Algebra Supplies and What It Imports__

----> <a href="../articles_physics_simplified/the-dirac-equation-what-the-algebra-supplies-and-what-it-imports_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A reformulation of known physics is easiest to defend when it says, ingredient by ingredient, which parts of the physics it **forces** and which parts it **carries**. The Dirac equation is the right place to make that accounting, because it is the equation the corpus claims most for. The claim is usually stated in one sentence — the algebra writes the spin-half equation with one element and one derivative and no matrix — and that sentence is true. It is also compatible with very different readings of what has been achieved: that the equation is derived, that it is rewritten, or that the algebra merely supplies a notation in which the same inputs produce the same outputs.

This article separates the three. It takes the equation apart into the ingredients an equation has — an operator, a carrier, a mass term, a set of solutions, a coupling, a promotion to a quantum field — and for each it states whether the algebra **derives** it, **represents** it, or **imports** it. *The Electron in Biquaternionic Form* makes the same accounting for the particle; this article makes it for the equation, and the two tables are meant to be read side by side. The particle-specific entries (the anomalous moment, the electron/positron labelling) are not repeated here.

The discipline is the corpus's: a claim of derivation is a claim that the entry can be recomputed from the definitions in this article's references, on an element and not on a family of elements. An entry that cannot be recomputed that way is not derived, however natural its notation makes it look.

**The answer, stated at the outset.** The operator is derived. The pair is derived. The mass term's **shape** is derived, its **value** is imported. The carrier is derived up to the choice of one closed subspace, which is represented. The dispersion and the spin sums are derived; the normalisation is chosen. The minimal coupling is derived; the charge is imported. The tree-level $g=2$ is derived; the anomaly is outside. The promotion to a quantum field is transcribed rather than derived. The number of generations is imported. The equation is therefore neither a derivation of the Standard Model nor a redescription of it: it is a derivation of the equation's grammar with the Standard Model's numbers left where they were found.

## The Operator

**Derived.** The Dirac operator is the gradient $\tilde\nabla_\Phi$ of *Operator and Calculus Conventions*, and its first-order property is a consequence of the algebra's product: the operator is an element acting by left multiplication, its conjugate multiplies it to the scalar d'Alembertian, and the product of the two is second order in the wave and first order in the field. Nothing in this step is a choice. The operator is the derivative every carrier in the corpus shares; the Dirac equation is not given a special operator, and no matrix is introduced to make one.

**Represented.** The frame and its declared third direction, by which the two values of an element are read. A frame is a choice of chart, not datum: the equation is the same equation in every frame, and only the labels move. The corpus declares one frame per article rather than per equation, and the declarations are collected in *Frame and Metric Conventions*.

**Imported.** Nothing. The operator carries no measured number.

## The Carrier

**Derived.** A spin-half *module* must be a minimal left ideal, because the operator acts by left multiplication and a module must be closed under it; the carrier itself is the plane whose closure is that ideal. That the algebra has such ideals, that they are two-dimensional over $\mathbb{C}$, and that none lies in the material sector are statements about the algebra and are proved in *The Spin-Half Spaces*. The consequence used here is exact: the field is one element and the carrier is the whole algebra, with the two values being what a test on the element returns, not two spaces added by hand.

**Represented.** Which minimal left ideal, and the identification of the two values $L$ and $R$ with the frame's third direction. These are conventions of the chart; a different frame relabels them and changes no prediction. The spin magnitude $\frac{1}{4\pi}$ in $\vec S=\frac{1}{4\pi}i\vec e_{\imath}$ is likewise a normalisation, as the electron article records; the algebra supplies a direction and fixes no scale for it.

**Imported.** Nothing. The carrier's dimension is a theorem about $\mathbb{B}\cong M_2(\mathbb{C})$, not a fit to the electron.

## The Mass Term

**Derived.** The mass is the one coefficient that ties the two values together, and its placement is forced three times over. It must pair the two values and act inside neither, because a term that kept the value would give a one-sided equation for each value and would not pair them — "off-diagonal" is the display name for that pairing, and the basis-free statement is that the restriction of the term to either value vanishes; it must couple $L$ to $R$ and $R$ to $L$ with one coefficient, because the pair is one element; and it must respect parity, which exchanges the two values and therefore forces the symmetric coupling rather than two independent masses. In the chiral pair the coefficient is the central scalar $2\pi\nu_m$, so its **side is invisible** — the term may be read as a left or as a right multiplication. The siding becomes visible only when the mass is carried by a spatial unit, where it is a right multiplication followed by a conjugation and no longer a single basis operator. These three statements are recomputable from the product and from the parity action, and they are what *The Dirac Pair and the Mass Term* and *Antilinear Structure and the Two Kinds of Mass in Biquaternionic Form* establish.

**Represented.** The writing of the coefficient as a wave number, $\nu_m=m$, so that the rest energy and the mass shell are read in one length. This is the corpus's convention, stated in *The Three Wavenumbers of a Particle*, and it changes no number.

**Imported.** The value $m$. The equation is solved for any mass and says nothing about which masses exist. The hierarchy of the three charged lepton masses, the ratio $m_\mu/m_e$, and the absolute scale are outside the equation, and no choice of notation moves them inside it.

## The Solutions

**Derived.** The plane-wave solutions, their dispersion $\tilde{\mathcal P}\tilde{\mathcal P}^{\natural}=-\nu_m^{2}$, the spin sums and the completeness relation, the orthogonality of the two helicity states, the bilinears and the non-relativistic reduction to the Pauli equation with $g=2$ at tree level. Each of these follows from the equation and the product, and each is written in *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit*, with the explicit and degenerate families as sections of the same article.

**Represented.** The normalisation of the spinors, $2\,\mathrm{Sc}(\tilde\zeta^{*}\tilde\zeta)=1$, and the phase of each solution. These are conventions of the pairing; they cancel from every cross section and every expectation value.

**Imported.** Nothing at this level. The mass enters through $\nu_m$ and is already counted above; the coupling enters through the next section and not here.

## The Couplings

**Derived.** Minimal coupling is a shift of the gradient by the connection, and the shift is forced by the requirement that the equation be invariant when the phase of the field is made local. The tree-level gyromagnetic factor is the equation's one quantitative prediction: the $1/2m$ coefficient of the mass term and the minimal coupling together give $g=2$ for a structureless spin-half field, which *The Classical Origin of $g=2$ in Biquaternionic Form* separates into the convective theorem $g=1$ and the algebraic factor two.

**Represented.** The sign convention of the charge and the identification of the field with the electron rather than the positron. Charge conjugation is a symmetry of the equation, so the labelling is a convention on top of it.

**Imported.** The charge value $e$, its quantisation, and the anomalous moment $a=(g-2)/2$, which is a radiative correction outside the classical equation. The electroweak couplings and the $V-A$ structure are Standard Model input as well; the algebra supplies the chirality on which they act and does not fix their strength.

## The Promotion

**Transcribed, not derived.** The passage from the one-element equation to an operator-valued field, with anticommutators and a Fock space, is the corpus's promotion: one substitution, the bracket to the anticommutator, with the sign read from the bracket. The algebra carries the spinor module and the sign, and the promotion adds no parameter; but the postulate itself is not a theorem of the algebra, and the corpus says so where it states it, in *The Promotion of the Free Fields: Four Canonical Quantisations and Two Statistics* and *The Spin–Statistics Theorem in Biquaternionic Form*. The statistics are therefore **derived conditional on the promotion**, and the promotion is the one step this accounting cannot put in the derived column.

## The Ledger

| Ingredient | Status | Where it comes from |
|---|---|---|
| The gradient as the Dirac operator | Derived | the product and its conjugate; first order by construction |
| The chiral pair, one element | Derived | the two values read by one frame direction |
| The module as a minimal left ideal | Derived | $\mathbb{B}\cong M_2(\mathbb{C})$; the ideals of the spin-half carrier article |
| Which ideal, and the $L/R$ labels | Represented | frame convention |
| The mass term pairing the two values, symmetric | Derived | one element; parity exchanges the values |
| The mass value $\nu_m=m$ | Imported | parameter of the equation |
| The dispersion and the spin sums | Derived | the equation and the pairing |
| The spinor normalisation and phases | Represented | convention of the pairing |
| Minimal coupling as a shift | Derived | local phase invariance |
| Tree-level $g=2$ | Derived | the $1/2m$ coefficient; convective theorem $g=1$ plus the algebraic factor |
| The charge value and its quantisation | Imported | minimal coupling; no derivation |
| The anomalous moment | Outside | a radiative correction; the tree-level $g=2$ is what the algebra supplies |
| The promotion and the statistics | Transcribed (conditional) | one substitution; a postulate, not a theorem |
| The number of generations | Imported | no discriminator in the algebra |

## What Would Move an Entry

An entry moves from imported to derived only when a computation in the algebra returns its value and not merely its shape. Three would be decisive, and none is available: a derivation of a mass ratio, which would turn the mass column into a prediction; a derivation of the charge quantum, which would fix the coupling rather than its form; and a derivation of the generation count, which would need a structure the algebra does not have — the ceiling named in *What the Biquaternion Algebra Cannot Do*. Until one of them exists, the honest description of the corpus is the one this table gives: the equation's grammar is derived, the Standard Model's numbers are imported, and the difference between the two columns is the difference between a reformulation and a theory of the values.

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## Summary

The Dirac equation's operator, pair, mass-term shape, solutions and minimal coupling are forced by the algebra; the carrier is forced up to a frame convention; the mass and charge values, the anomaly and the generation count are imported; the promotion to a quantum field is a postulate the algebra makes natural but does not prove. The tree-level $g=2$ is the one quantitative prediction that crosses from the algebra to a measured number. Stating the boundary this way is not a concession: it is what makes the derived column checkable and keeps the corpus from claiming the imported one.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde\nabla_\Phi$ | the gradient, the Dirac operator, acting by left multiplication |
| $(\tilde\nabla_\Phi)^{\natural}$ | its quaternion conjugate; the pair's second operator |
| $\tilde{Ξ}=\tilde{Ξ}_{L}+\tilde{Ξ}_{R}$ | the field, one element of $\mathbb{B}$, split by the frame's third direction |
| $\nu_m=m$ | the mass wave number, the reciprocal of the Compton wavelength |
| $\tilde{\mathcal P}\tilde{\mathcal P}^{\natural}=-\nu_m^{2}$ | the mass shell |
| $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ | the two minimal left ideals, where the two values are read |
| $g=2$ | the tree-level gyromagnetic factor |
| $a=(g-2)/2$ | the anomalous moment, outside the classical equation |

## Further Reading

- *The Free Dirac Equation in Biquaternionic Form* — the equation derived, with the operator, the pair and the mass term.
- *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit* — the dispersion, the spin sums, the normalisation and the Pauli limit.
- *The Electron in Biquaternionic Form* — the same accounting for the particle, with the derived, represented and outside columns.
- *The Classical Origin of $g=2$ in Biquaternionic Form* — the convective theorem and the algebraic factor two.
- *Antilinear Structure and the Two Kinds of Mass in Biquaternionic Form* — why a mass is a pairing with a conjugate.
- *The Promotion of the Free Fields: Four Canonical Quantisations and Two Statistics* — the promotion this article places in the transcribed column.
- *What the Biquaternion Algebra Cannot Do: A Catalogue of Algebraic Obstructions* — the ceiling that keeps the generation count imported.
