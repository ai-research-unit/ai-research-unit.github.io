# __A Matrix-Valued Charge Cannot Be Contracted: Three Couplings and the Operation the Matrix Rung Uses Instead (simplified)__

----> <a href="../articles_physics/a-matrix-valued-charge-cannot-be-contracted-three-couplings-and-the-operation-the-matrix-rung-uses-instead.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Three couplings of a particle to a field are usually written as contractions, but the corpus's matrix rung cannot be one: at that rung there is no separate charge to contract, the object the field acts on must come back matrix-valued, and since a contraction consumes an index — returning one with fewer — the rung needs an operation that acts on an algebra element and returns one, which is the algebra's own commutator.

## The Load-Bearing Ideas

### 1. Why a contraction is unavailable, and what replaces it

A contraction takes two objects and returns one with fewer indices; at the matrix rung the field $\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$ (with $P=\mathrm{diag}(\rho_{1},\dots,\rho_{4})$ the densities and $U_{\mathrm{frm}}\in\mathrm{SU}(4)$) acts on the pair momentum, which must come back matrix-valued — an operation that consumes the matrix index cannot return a matrix. So the slot needs an operation that *acts on* an algebra element and returns one, and the only such operation the algebra supplies is the commutator. The trichotomy classifies the three couplings by what each consumes:

| coupling | the object acted on | the operation | what it consumes | the result |
|---|---|---|---|---|
| Wong's equations | a charge $Q$ in the algebra | $\langle Q,\mathbb{F}(u)\rangle$, the trace pairing | one algebra index from each factor | a covector force |
| the classical spinning particle | an internal two-form $S_{\imath\jmath}$ | $\tfrac12\sum_{\imath,\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}S_{\imath\jmath}\mathbb{F}_{\imath\jmath}$ | two spacetime indices from each factor | a scalar coupling |
| the matrix rung | the pair momentum $\mathsf{P}_{\imath}$ | $[\mathbb{F},\mathsf{P}_{\imath}]$ | nothing | a matrix-valued source |

The classification is general; what this article works is the rung where the first two are unavailable, because that is where the classification has content. At the scalar and Proca rungs the force is a contraction of the field strength with the velocity, with the Proca rung adding a second contraction of the same kind; at the Dirac rung the same contraction with the spin tensor in place of one velocity factor; at the matrix rung the object must return matrix-valued, so the contraction cannot be used. This does not say the lower rungs' forces are the matrix one's limit — they are not, and a two-density truncation reproduces the abelian force law exactly and the non-abelian one not at all; it says the slot has a different filler at each rung, forced by what the balance must return.

### 2. The trace pairing is legitimate — but it needs cyclicity

Wong's contraction is not "multiply the two matrices": it is "pair them with an invariant form", and invariance is a condition the form must satisfy — the force $g\sum_{\jmath}\varepsilon_{\jmath}\langle Q,\mathbb{F}_{\imath\jmath}\rangle u_{\jmath}$ is gauge-covariant only if $\langle[A,Q],\mathbb{F}\rangle+\langle Q,[A,\mathbb{F}]\rangle=0$, which for the trace pairing is cyclicity, $\mathrm{tr}([A,Q]\mathbb{F})+\mathrm{tr}(Q[A,\mathbb{F}])=0$, the two terms cancelling. The corpus owns one pairing that fails this: the informational scalar $2\,\mathrm{Sc}(\tilde Q_{1}\tilde Q_{2})$, which is why the Yang–Mills action cannot be written with it — a real constraint a pairing can fail, not a defect of that scalar. And at the matrix rung the question does not arise at all, because no pairing is used: under $Q\to gQg^{-1}$ and $\mathbb{F}\to g\mathbb{F}g^{-1}$ the commutator transforms as $[\mathbb{F},\mathsf{P}]\to g[\mathbb{F},\mathsf{P}]g^{-1}$, the conjugation cancelling because the commutator is built from the algebra's product and its reverse — no invariant form required. The asymmetry is real and not a defect of the trace: the Yang–Mills action integrates a scalar and so needs a pairing producing an invariant scalar, while the matrix rung's balance equates a matrix to a matrix and needs neither.

### 3. The commutator is the only candidate, and it is forced

A bilinear operation $B(\mathbb{F},\mathsf{P})$ taking two algebra elements to an algebra element and derivable from the algebra's own structure must be built from the product; the product $\mathbb{F}\mathsf{P}$ is one such operation and is not antisymmetric, $\mathsf{P}\mathbb{F}$ another, and their difference is the commutator while their sum is the anticommutator. The commutator is the algebra's action on itself — an inner derivation $D_{\mathbb{F}}\mathsf{P}=[\mathbb{F},\mathsf{P}]$ — and the infinitesimal transformation $\mathsf{P}\to\mathsf{P}+\epsilon[\mathbb{F},\mathsf{P}]$ is what a gauge transformation does to the momentum; the force term should be the momentum's change under the field's transformation, and that change *is* the commutator, whereas the product $\mathbb{F}\mathsf{P}$ would be a change under multiplication, which is not a transformation of the algebra into itself. The anticommutator is excluded because it is not a derivation — it does not satisfy the Leibniz rule, so it generates no transformation — and the commutator is antisymmetric precisely because transformations are generated by the antisymmetric part of the product. In the pair basis, with $\mathbb{F}$ diagonal,

$$
[\mathbb{F},\Xi]_{kl}=(f_{k}-f_{l})\Xi_{kl},
$$

the derivation acting diagonally with an eigenvalue that is the difference of the two field eigenvalues, each pair transported by its own weight; the corpus's check H tests this identity with a residual of $9.2\times10^{-16}$ on data of order unity — round-off — which confirms the implementation, not the mathematics. And the abelian limit closes the trichotomy: in a commutative algebra the commutator vanishes identically and the balance loses its source, which is the statement that a commutative algebra has no inner derivations — so the matrix rung cannot be abelian, an abelian matrix rung having no force term at all, and the non-abelian structure is what makes the term nonzero.

### 4. Two eigenvalue splittings, and they behave oppositely

The balance contains two differences of eigenvalues, computed from different matrices:

$$
q_{kl}=\rho_{k}-\rho_{l}\ \text{from the density }P \qquad\text{against}\qquad f_{k}-f_{l}\ \text{from the field strength }\mathbb{F}.
$$

The inertia is a difference of densities and it *divides* — the guidance relation's denominator, $\Omega_{kl}=M_{kl}/q_{kl}$, resisting motion, and appearing in the product-rule term $\Omega_{kl}\partial_{\imath}q_{kl}$; the force weight is a difference of field eigenvalues and it *multiplies*, the commutator's eigenvalue, what the field applies to the pair. A reader who swaps them gets a guidance relation that multiplies and a source that divides, and both are wrong. They cannot coincide in general, because the densities are $\Xi$'s eigenvalues while $\mathbb{F}$ is a different matrix built from the connection's curvature: $q_{kl}$ and $f_{k}-f_{l}$ are differences of eigenvalues of two different Hermitian matrices, and in a configuration where $\mathbb{F}$ happens to be diagonal in the same basis as $P$ they are two different functions of the same four labels. Check C witnesses the first splitting and involves no commutator — $\lVert M-(\mathrm{diag}\,dP+\Omega_{kl}(\rho_{l}-\rho_{k}))\rVert=3.7\times10^{-8}$, the diagonal part plus the inertia-weighted guidance, with the density's eigenvalues and the connection and no field strength — while check H witnesses the second; neither tests the other, and treating them as one verification conflates the two splittings. The signs differ because check C's display puts the guidance's term on the momentum's side, and the article does not reconcile signs across displays: the corpus's displays are the authority for their own. $\mathbb{F}$'s Hermiticity (check I: $\lVert F-F^{\dagger}\rVert=0$ and $\max\lvert\mathrm{Im}\,f\rvert=0$) is what makes $f_{k}-f_{l}$ real.

### 5. The four differences from Wong

| | Wong's equations | the matrix rung's balance |
|---|---|---|
| the charge | a separate algebra element $Q$, carried by the particle | none; the field's own matrix structure supplies the pair index |
| the operation | the trace pairing $\langle Q,\mathbb{F}(u)\rangle$ | the commutator $[\mathbb{F},\mathsf{P}]$, the algebra's inner derivation |
| the output | a covector force, equated to an acceleration | a matrix-valued source, equated to a divergence |
| the cyclicity requirement | needed, and failed by the informational scalar | not needed; the commutator is covariant without an invariant form |

The first difference is the deepest, and the one the title names: Wong's particle carries a charge that is *not* the field, while the matrix rung's fluid carries no charge because its "charge" is the field's own basis — and a charge that is the field's basis cannot be contracted with the field, a statement about the rung's structure and not about a choice of variables. The second follows from the first: with no separate charge there is nothing to pair, what remains is the field acting on the momentum, and the field's action on an algebra element is its commutator — the commutator was forced, not chosen for convenience. The third is index counting: Wong's output is a covector because its left side is one, the matrix rung's output a matrix because its left side is, and nothing about the group's size enters; only the index count does. The fourth makes the matrix rung self-sufficient: it does not inherit the Yang–Mills action's pairing problem, so that action's discussion of the trace is not a premise here.

### 6. What a force block owes its reader, and the verdict

Every sector block ends in a force article owing six statements — the object (the pair momentum $\mathsf{P}_{\imath,kl}$), the source (the commutator with the field strength), the operation (a commutator, or a contraction where a charge exists), the weights (inertia divides, force weight multiplies), the singular set (where $q_{kl}=0$: equal densities, the eigenvalue crossing where the pair description degenerates), and the verdict (a balance, the velocity being internal). It is an inventory of what must be *derivable*, not a template to fill mechanically: each line must come from the rung's action and not be asserted — the object and source from the balance, the operation from the algebra, the weights from the two splittings, the singular set from the guidance relation, the verdict from the velocity's type. "A balance" is a verdict and not a demotion, and a force article ending with it has completed its obligation.

## What the Article Does Not Claim

- It does not claim the commutator is a force: it is the balance's *source*, and at the matrix rung there is no trajectory to accelerate, so "force" names the momentum's rate of change and not a mass times an acceleration — a continuation of classical vocabulary by analogy, exact in form and not in content.
- It does not claim the trace pairing is unavailable or illegitimate: it is available, cyclic, and right for the Yang–Mills action; the claim is that the matrix rung has nothing to pair.
- It does not claim the two splittings are unrelated — only that they are different functions with opposite roles.
- It does not claim the trichotomy is a theorem: three couplings are named, a fourth is not excluded, and the spinning-particle entry is the frame's weakest, related to the algebra-valued cases by analogy rather than structure; a coupling to a background that is itself an algebra element times a two-form is not covered.
- It does not claim the lower rungs are limits of the matrix rung, nor that a rung with scalar momentum and matrix field would behave the same — at such a rung a contraction would exist, a prediction the corpus cannot test.

## Five-Sentence Summary

1. A contraction consumes an index, so at the matrix rung — where the result must be matrix-valued — no contraction is available and the commutator acts in its place.
2. The trace pairing Wong uses is legitimate but needs cyclicity, which the informational scalar fails, while the commutator is covariant by construction without any invariant form.
3. The commutator is forced as the algebra's inner derivation, acting diagonally in the pair basis with weight $f_{k}-f_{l}$, and it vanishes in a commutative algebra, so the rung cannot be abelian.
4. The inertia $q_{kl}=\rho_{k}-\rho_{l}$ divides while the force weight $f_{k}-f_{l}$ multiplies, and the two are eigenvalues of different matrices, witnessed by separate checks.
5. The four differences from Wong follow from the absent charge, and a force block owes six statements, ending with the verdict that the matrix rung's equation is a balance.

## One-Sentence Version

Because a matrix-valued momentum cannot be contracted with the field, the matrix rung's force slot is filled by the algebra's inner derivation, whose weight is the field-eigenvalue splitting and not the inertia that divides the guidance relation.

## What This Simplification Omits

- The column-scoping section, the conventions section's provenance, the section stating what a force block owes with its derivability argument in full, the honest limitations of the trichotomy, the open questions, the "what this article adds and what it relabels" section, the summary of notation, the summary, and the further reading.

Kept: the no-contraction argument with the $\mathrm{SU}(4)$ field and the trichotomy table including the lower-rung and Dirac columns; the cyclicity condition with the invariance equation, the informational-scalar failure, the commutator's covariance and the scalar-versus-matrix asymmetry; the uniqueness argument with the product, the derivation, the anticommutator's exclusion, the pair-basis identity with $9.2\times10^{-16}$ and the abelian closure; the two splittings with both definitions, the divide-versus-multiply contrast, the different-matrices argument, check C's $3.7\times10^{-8}$, the sign remark and check I; the four-difference table with the forcing order and index count; and the six-statement inventory with the singular set and the balance verdict.
