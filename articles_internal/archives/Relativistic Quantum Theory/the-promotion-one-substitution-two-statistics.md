# __The Promotion: One Substitution, Two Statistics__

----> <a href="the-promotion-one-substitution-two-statistics_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** Quantisation in this category is **one substitution**: $\{\,,\,\}\to\frac{1}{i\frac{1}{2\pi}}[\,,\,]$, applied to the three brackets of §2. It produces **two** statistics, not three, because two of the three carriers are bosonic. It is a **postulate**: nothing in the functional forces it, and the corpus says so in its own words.

**Why one substitution and not a procedure.** The corpus's canonical-quantisation articles each present the substitution as if it were a procedure — expand, impose, normal-order. The procedure has many steps; the *content* has one. This article separates the content from the procedure: the content is the map from bracket to commutator, the procedure is how to compute its consequences.

**Why the count is two.** The photon and the scalar are both bosonic, so their brackets promote to commutators and their statistics coincide. The fermion's promotes to an anticommutator. Three carriers, two statistics; a draft that said three was wrong and this article says why.

**Why it must be a postulate.** The bracket's algebraic properties — antisymmetry, Jacobi — admit infinitely many deformations. A commutator is one; a $q$-deformed commutator is another; the Moyal bracket is a third. Nothing in the classical algebra selects one. The selection is made by experiment and by the requirement that the resulting theory reproduce the spectra, and stating it as a postulate is the honest way to say so.

**What the article does not do.** It does not derive the substitution from the algebra, and it does not derive the anticommutator from the commutator. It states the substitution, shows how it produces two statistics, and identifies the sign as coming from 2.2 and not from the rule.

**Standing.** The brackets of §2. The statement that the promotion is a postulate is the corpus's own, quoted below rather than paraphrased.

## The Substitution

**The map.**

$$
\{\,,\,\}\;\longrightarrow\;\frac{1}{i\frac{1}{2\pi}}\,[\,,\,] ,
\qquad [A,B]=AB-BA .
$$

**The factor.** The $1/i\frac{1}{2\pi}$ is fixed by the requirement that the promoted bracket of a conjugate pair be the canonical commutator $[q,p]=i\frac{1}{2\pi}$. A different factor would rescale the operators and change the spectrum. The $i$ is fixed by the requirement that the commutator of two Hermitian operators be anti-Hermitian, which is what the left side's antisymmetry requires.

**What the substitution acts on.** On the bracket as a bilinear operation, not on individual fields. The promotion is therefore a map between two *algebras*, and its content is that the map preserves the bracket's algebraic relations up to terms of order $\frac{1}{2\pi}^{2}$ — the correspondence principle's precise form.

**Why the $\frac{1}{2\pi}$ is there and not absorbed.** Because the substitution must reduce to the classical bracket as $\frac{1}{2\pi}\to0$: $\frac{1}{i\frac{1}{2\pi}}[A,B]\to\{A,B\}$ when the commutator's leading term is $i\frac{1}{2\pi}$ times the bracket. The $\frac{1}{2\pi}$'s presence is what makes the classical limit the classical bracket, and 8.2's coherent-state article is the place where that limit is taken properly.

## It Is a Postulate

**The corpus's own statement.** The relativistic-quantum-theory block's *Quantisation of the Free Fields* says, in the passage the whole category quotes: the bracket "is *postulated* to be the classical shadow of a quantum commutator." The word is the corpus's, and this article does not soften it.

**What a postulate is here.** A statement that is not derived from the theory's other axioms and is adopted because the theory built on it works. The promotion is a postulate in exactly that sense: the functional does not contain it, the bracket does not imply it, and the spectra that follow from it agree with experiment.

**Why the alternative is worse.** The alternative — deriving the commutator from the bracket — would require a principle that selects one deformation among infinitely many, and no such principle exists in the corpus. Adopting the postulate and testing its consequences is the only available method, and the corpus adopts it.

**What would falsify the postulate.** A spectrum that disagreed with experiment. Since the promoted theory's spectrum is the observed one to the accuracy the model can reach, the postulate is not in danger. But "not in danger" is not "derived", and the distinction is the article's point.

## Two Statistics

**The table.**

| carrier | bracket | symmetry | promoted to | statistic |
|---|---|---|---|---|
| photon | Peierls, transverse | antisymmetric | commutator | Bose–Einstein |
| scalar | Peierls, canonical limit | antisymmetric | commutator | Bose–Einstein |
| fermion | Dirac, matrix-valued | symmetric (Grassmann) | anticommutator | Fermi–Dirac |

**Why the photon and the scalar coincide.** Both fields are commuting numbers, both brackets are antisymmetric, both promotions give commutators. The two carriers differ in spin and in mass and in their couplings, and they agree in their statistics. That agreement is not an assumption; it follows from the two brackets' symmetries.

**Why the fermion differs.** Its bracket is symmetric under exchange (2.2), and a symmetric bracket promotes to an anticommutator. The reason is the Grassmann-valued field, which supplies the extra sign that makes the bracket symmetric, and the reason *that* is Grassmann-valued is the first-order kinetic term. The chain is 2.2's, and this article only consumes it.

**What "two and not three" means.** A reader might expect one statistic per carrier. The expectation is wrong because statistics is a property of the bracket's symmetry, and two of the three brackets have the same symmetry. Three carriers, two symmetries, two statistics.

## The Sign Is the Bracket's

**The claim.** The anticommutator's sign is not introduced by the promotion rule. The rule is one rule: $\{\,,\,\}\to\frac{1}{i\frac{1}{2\pi}}[\,,\,]_{\pm}$, with the $\pm$ determined by the bracket's symmetry. The sign is *read off* the bracket, and the bracket's sign is 2.2's computation.

**Why the distinction matters.** A reader who thinks the promotion "chooses" the anticommutator for fermions will look for a principle in the promotion that is not there. The principle is in the constraint structure: the fermion's second-class matrix has a Grassmann-compatible symmetry, and the promotion has no choice but to respect it.

**The spin–statistics theorem's role.** The theorem says that a field of half-integer spin must be quantised with the anticommutator for the theory to be local and unitary. In this category the theorem is not needed as a separate input: the fermion's spin is $\tfrac12$, its kinetic term is first order, its constraint is second class, and its bracket is symmetric. The theorem's conclusion is the chain's last link, and the chain is the corpus's derivation of it in this model.

**What the theorem adds.** It adds the *necessity*: a half-integer-spin field quantised with a commutator would have a Hamiltonian unbounded below. The corpus's chain gives the *form* of the statistic; the theorem gives the *reason it cannot be otherwise*. Both are needed for the full statement, and the article states both.

## What the Promotion Does to the Fields

**The mode expansion.** Each free field is expanded in the modes of 1.4, and the coefficients become operators. The photon's $\epsilon_\pm$ coefficients become $a_\pm,a^{\dagger}_\pm$; the fermion's $u_{1,2}$ become $a_{1,2},a^{\dagger}_{1,2}$ and $b_{1,2},b^{\dagger}_{1,2}$; the scalar's complex amplitude becomes $a,b^{\dagger}$.

**The algebra.** The promoted brackets become

$$
[a_{\vec k},a^{\dagger}_{\vec k'}]=\delta^{(3)}(\vec k-\vec k'),\qquad
\{a_{\vec p},a^{\dagger}_{\vec p'}\}=\delta^{(3)}(\vec p-\vec p'),
$$

one commutator and one anticommutator, with the same delta-function normalisation and different brackets. The normalisation is fixed by the equal-time delta of 2.1 and 2.2; the bracket type is fixed by this article's table.

**The vacuum.** The state annihilated by all the annihilation operators, $a|0\rangle=0$, $b|0\rangle=0$. Its existence is a consequence of the algebra's positivity, and its *uniqueness* is the statement that the representation is irreducible. §3.4–3.7 build the Fock spaces on it.

**What the expansion does not fix.** It does not fix the ordering of the operators in composite objects. Normal ordering is a separate prescription, and 3.3's ledger is where it is recorded as a choice about the vacuum rather than a consequence of the promotion.

## What the Promotion Does Not Add

**No parameter.** The promotion multiplies no row of the functional by a new number. Four parameters before, four after (1.2).

**No field.** The promoted theory has the same three carriers. The promotion changes what the fields *are* — operators instead of functions — and not what they are *of*.

**No symmetry.** The promoted theory has the same $U(1)$. The promotion does not enlarge the group, and 2.4's ceiling argument is the reason it cannot.

**No dynamics.** The Hamiltonian is the Legendre transform of the same Lagrangian; the promotion changes the algebra, not the energy. That the two are consistent is the statement that the promoted Hamiltonian generates the promoted time evolution, and it is a theorem about the substitution, not an extra assumption.

**The ledger in one line.** Structure changes; number does not. 2.4 is that sentence's article.

## The Map's Properties

**Linearity.** The substitution is linear in both arguments, because the bracket and the commutator are. The linearity is what makes the map well defined on sums of observables, and it is the reason the promotion can be applied mode by mode.

**The correspondence limit.** $\frac{1}{i\frac{1}{2\pi}}[A,B]\to\{A,B\}+O(\frac{1}{2\pi})$ for operators whose commutator's leading term is $i\frac{1}{2\pi}$ times the bracket. The limit is the map's defining property, and 8.2's coherent state is where it is realised.

**The failure of exactness.** The map is not an algebra homomorphism: $\frac{1}{i\frac{1}{2\pi}}[AB,C]\neq\{AB,C\}$ in general, because the ordering of the product matters. The failure is the ordering ambiguity, and 3.3's normal-ordering ledger is its bookkeeping.

**The statistics' insertion.** The map's $\pm$ is read off the bracket's symmetry and not imposed. The reading is the reason the map produces two statistics from one rule, and 2.2 is where the symmetry is computed.

**The centre's role.** The factor $1/i\frac{1}{2\pi}$ needs a central imaginary unit, and the algebra's centre supplies it. The supply is what makes the map internal, and the internality is the reason the promotion is a biquaternionic operation.

**The irreducibility.** The map's image is an algebra of operators on the module, and the module's irreducibility is the statement that the image is complete. A reducible module would allow a finer superselection, and the model's module is irreducible.

## The Ordering Question

**The problem.** The map sends products to products, but $\{FG,H\}\neq\{F,G\}H+F\{G,H\}$ in general, and the commutator of a product is not the bracket's image. The mismatch is the ordering ambiguity, and it is the map's only inexactness.

**The resolution.** The promotion is applied to the *bracket*, not to the products, and the ordering is fixed separately by requiring the Hamiltonian to be Hermitian. The separation is the standard one, and the corpus's normal-ordering article records it.

**The cost.** The ordering's choice changes the vacuum's energy by an infinite constant, and the constant is removed by normal ordering. The removal is a redefinition of the vacuum's zero point, and it is not a change to the physics.

**The check.** The promoted commutator of two free fields must reproduce the canonical one at equal times, and the reproduction is the statement that the promotion's composition with the expansion is consistent. 3.1 and 3.2 are the checks, and their agreement is the map's validation.

**The alternative.** A deformation quantisation (the Moyal bracket) promotes the whole algebra and not only the bracket. The model does not use it, and the choice is the corpus's: the bracket-only promotion is the one its articles implement.

**The consequence.** The model's quantum theory is the canonical one applied to the biquaternionic functional. The consequence is the ledger's (2.4), and the ordering section is its technical footnote.

## What the Postulate Cannot Explain

**The measurement problem.** The promotion produces a state space and unitary evolution. It does not say when a measurement happens or why one outcome occurs. Those questions are outside the postulate, and the corpus does not answer them.

**The Born rule.** Probabilities as squared amplitudes are an additional rule, not a consequence of the bracket. The promotion gives the algebra; the Born rule gives the interpretation.

**The choice of deformation.** Infinitely many deformations of the bracket exist. One is chosen because its spectra match experiment. The postulate is selected empirically, and the article says so.

**The arrow of time.** The bracket is time-symmetric; the collapse is not. The asymmetry is imported by the interpretation, and the algebra does not supply it.

**Why the article still matters.** Because it separates what the quantisation gives from what it does not. A reader who expects the promotion to explain measurement has misread the category's claim, and the ledger (2.4) is the corrective.

**The honest statement.** The model is a quantum field theory in the standard sense: it has a Hilbert space, unitary evolution and a Born rule. The biquaternion algebra supplies the carrier structure, not the interpretation.

## Summary

One substitution, applied to three brackets, produces two statistics: commutators for the photon and the scalar, an anticommutator for the fermion. The substitution is a postulate, adopted because the spectra work. The sign of the anticommutator is the bracket's, computed in 2.2, and the spin–statistics theorem supplies the necessity. The promotion adds structure and no number.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\{\,,\,\}$ | the classical bracket |
| $[\,,\,]$ | the commutator |
| $[\,,\,]_{+}$ or $\{\,,\,\}_{\text{quantum}}$ | the anticommutator |
| $\frac{1}{2\pi}$ | $\frac{1}{2\pi}$ |
| $a,a^{\dagger}$ | annihilation and creation operators |
| $\pm$ | the bracket-type sign read off the symmetry |

## Further Reading

- *The Dirac Bracket on the Constrained Carriers*, where the fermionic sign is computed.
- *What Quantisation Adds and What It Does Not: Structure Against Number*, the ledger this article feeds.
- *The Quantized Dirac Field in Biquaternionic Form* and *The Quantized Scalar Field in Biquaternionic Form*, the two expansions.
- *Fock Space and Creation/Annihilation Operators in Biquaternionic Form*, the algebra's representation.
