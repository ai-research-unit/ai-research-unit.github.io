# __Arithmetic Tensor Geometry and the Number-Theoretic Conjectures: What the Corpus Holds and What Is Open__

## 1. The Claims and Their Standing

External claims have circulated, without a paper, a theorem statement or a proof text, of proofs of the extended Riemann hypothesis, the ABC conjecture and Schanuel's conjecture, together with a matrix-multiplication exponent of $n^{9/4}$, a framework called arithmetic tensor geometry, formal verification in Lean, a dependency graph attributed to Ryan Williams, and an unsupplied competing proof. These are reports and summaries, not papers: they contain no theorem statement, no hypothesis and no proof text, and no linked Lean artefact. Every claim below is therefore an **external, unverified claim**; nothing in this article treats any of them as established, and no theorem of the corpus is presented as proving or refuting them.

This article is the public confrontation. It states, in order, what the corpus holds in arithmetic tensor geometry and its lower-bound scope; the positivity criteria that the three number-theoretic conjectures would require; the complexity prerequisites; the exact non-identifications among rank, von Neumann entropy and counting entropy; the conditional check of the $n^{9/4}$ claim against Lemma 17.1; and a final table of claim, nearest corpus object and what would settle it.

## 2. What the Corpus Holds: The Two-Error Bound and Its Scope

**The public synthesis.** The starting point is [Arithmetic Tensor Geometry: The Two-Error Bound for Shared Indices](arithmetic-tensor-geometry.html), with the technical articles [The Half-Perimeter Functional and the Sum Bound](the-half-perimeter-functional-and-the-sum-bound.html), [Wire Capacity and the Two-Error Bound](wire-capacity-and-the-two-error-bound.html), [The Two-Error Bound for Products of Shared Indices](the-two-error-bound-for-products-of-shared-indices.html), [The Modular Two-Error Bound and Cube-Exclusion Compression](the-modular-two-error-bound-and-cube-exclusion.html), [Integrality Modulo a Power of Two and the Congruence Error](integrality-modulo-a-power-of-two-and-the-congruence-error.html), [Arithmetic Rate Transfer Across Places](arithmetic-rate-transfer-across-places.html), [The Field Trace, the Discriminant and the Covering Lemma](the-field-trace-the-discriminant-and-the-covering-lemma.html) and [Spectral Bounds for Matrix Products](spectral-bounds-for-matrix-products.html).

**The set-up in brief.** For a finite nonempty $S\subset\mathbb R^2$, $I\subseteq S$ and $d\ge1$, let $\Delta(I)$ be half the perimeter of the convex hull of $I$, and let
$$
D_I(d)=\sum_{\jmath=1}^{d}\bigotimes_{x\in I}e_{\jmath}
$$
be the shared index of size $d$ on $I$, with wire cost $w(D_I(d))=\Delta(I)\log_2 d$, additive over products. If a product $Y$ of shared indices decomposes as
$$
Y=Z+G+L,\qquad Z\in2^{-b}\mathbb Z,\qquad G\in2^q\mathbb Z
$$
entrywise, with $b\ge0$, $q\ge1$, and
$$
\alpha=\log_2\Bigl(1+3\frac{\lVert L\rVert_F}{\lVert Y\rVert_F}\Bigr),\qquad
\beta=\frac{b}{b+q},
$$
then whenever $\alpha+\beta<1$,
$$
(1-\alpha-\beta)P(Y)-P(Z)
 \le(\alpha+\beta)\operatorname{diam}(S)\log_2 D_Y+\Delta(S)\log_2 3,
$$
where $D_Y$ is the number of entries of $Y$ including zeros. The modular form of Theorem 8.1 replaces the planar term by
$$
\gamma\,w(Y)-P_k(Z)\le\alpha K_L+\beta K_G+\Delta(S)\,h(\gamma,\alpha,\beta),
\qquad \gamma=1-\alpha-\beta,
$$
where $h(\gamma,\alpha,\beta)$ is the ternary counting entropy of correction placements. The per-copy corollary states: if $Y^{\otimes n}=Z_n+G_n+L_n$ with $b_n/q_n\to0$ and $\lVert L_n\rVert_F/\lVert Y\rVert_F^n\to0$, then
$$
\liminf_{n\to\infty}\frac1nP(Z_n)\ge w(Y),
$$
and if $Z_n$ is a sum of $2^{o(n)}$ tensor restrictions of products of wires, some summand has weighted wire length at least $n\,w(Y)-o(n)$. On the unit equilateral triangle this is $3n/2-o(n)$ bits in some summand.

**Scope, in the corpus's own words.** The theory is a **lower-bound theory**: it does not compute exact asymptotic spectral values beyond the diagonal law and the Gaussian cut identities, and it does not give a general numerical method. The archimedean transfer theorem (Theorem 16.4 of [Arithmetic Rate Transfer Across Places](arithmetic-rate-transfer-across-places.html)), its single-flattening corollary (16.5), the transfer through a finite prime (16.7) and the line version (16.9) forbid a tensor with a certificate at all places and a close approximation at one. [Spectral Bounds for Matrix Products](spectral-bounds-for-matrix-products.html) supplies Lemma 17.1: a structured-read matrix-product circuit with two controllers, two followers, an auxiliary factor, the stated budgets and correction rank at most $s^{-3000}$ has a certificate of bound $w-g$ with $g=s^{-52}$, which the transfer theorem excludes.

**The informational sector.** The finite-dimensional form of the same statement is in [The Two-Error Bound on an Informational Sector](the-two-error-bound-on-an-informational-sector.html): for $A=\bigoplus_iM_{n_i}(\mathbb C)$ with canonical trace and complex dimension $d=\sum_in_i^2$, placements, shared indices, spectral points and the half-perimeter functional; the $A=\mathbb B\cong M_2(\mathbb C)$ instance is recorded there with the biquaternion bit-accounting numbers. The spectral-point background is [Spectral Points on an Informational Sector](spectral-points-on-an-informational-sector.html), [Spectral Points and the Restriction Order](spectral-points-and-the-restriction-order.html) and [Asymptotic Tensor Rank on an Informational Sector](asymptotic-tensor-rank-on-an-informational-sector.html).

**What is not in the theory.** There is no map from a number-theoretic object (a zero of an $L$-function, an abc triple, a transcendence-degree statement) to a tensor placement satisfying the hypotheses of the two-error theorem. The corpus has the place-wise transfer, the field trace with multiplier, the discriminant and covering lemma, and the product formula; it does not have that object bridge. The requirements a bridge would have to meet, and the obstructions for each conjecture, are fixed in [The Object Bridge: What a Map from Number Theory to Tensor Placements Must Supply](the-object-bridge-what-a-map-from-number-theory-to-tensor-placements-must-supply.html); the primal (achievability) face is fixed in [The Primal Face of the Two-Error Bound: Decompositions and the Achievability Question](the-primal-face-of-the-two-error-bound-decompositions-and-the-achievability-question.html). Neither article asserts the existence of the object it specifies. The theory has no positivity statement about zeros of $L$-functions, no estimate for the radical of an abc triple, and no lower bound for a transcendence degree. Those are different theorems.

## 3. The Three Conjectures in Corpus Terms

### 3.1 The Riemann Hypothesis and the "Extended" Hypothesis

**The statements.** In [The Riemann Hypothesis](the-riemann-hypothesis.html), the classical RH is the statement that every nontrivial zero of $\zeta(s)$ has real part $\tfrac12$. Its equivalent formulations include the error term in the prime number theorem, Robin's inequality, Lagarias' inequality, the nonnegativity of all Li coefficients, the Nyman–Beurling density condition, Weil's positivity $W(h*h_{\mathrm{refl}})\ge0$ for every Schwartz function $h$, and the vanishing of the de Bruijn–Newman constant (whose nonnegativity was proved by Rodgers and Tao). The function-field analogue for curves over finite fields is a theorem of Weil, and for varieties by Deligne.

**The vocabulary.** The mandatory disambiguation is [The Generalised Riemann Hypothesis and the Extended Hypothesis](the-generalised-riemann-hypothesis-and-the-extended-hypothesis.html): GRH-Dirichlet, GRH-$K$ for number fields and Hecke $L$-functions, the grand hypothesis for all automorphic $L$-functions, and the ambiguous phrase "extended Riemann hypothesis", which in different literatures denotes GRH-Dirichlet or GRH-$K$, never classical RH alone and never a proved theorem over number fields. A claim of having proved "the extended Riemann hypothesis" without naming the class of $L$-functions, the base field and the range of zeros is not a well-defined claim.

**What would be needed.** A proof of any number-field form requires a positivity or an object-specific argument for the family of $L$-functions; the positivity criteria listed above are the corpus's nearest objects. The arithmetic tensor geometry of Part IV is a lower-bound theory about tensor placements and has no positivity statement about zeros of $L$-functions. No theorem of the corpus proves or refutes RH or any of its generalised forms.

### 3.2 The ABC Conjecture

**The statements.** In [The ABC Conjecture: Radical, Szpiro and the Function-Field Theorem](the-abc-conjecture-radical-szpiro-and-the-function-field-theorem.html), an abc triple is a pairwise coprime triple of nonzero integers $a,b,c$ with $a+b=c$; its radical is $\operatorname{rad}(abc)=\prod_{p\mid abc}p$, and its quality is $q=\log\max\{|a|,|b|,|c|\}/\log\operatorname{rad}(abc)$. The abc conjecture is the statement that for every $\epsilon>0$ there is a constant $C_\epsilon$ such that
$$
\max\{|a|,|b|,|c|\}\le C_\epsilon\operatorname{rad}(abc)^{1+\epsilon}
$$
for every abc triple; equivalently the radical is bounded below by a power of the height, which is a lower-bound statement on the radical. The article records the Szpiro and Masser–Oesterlé forms at statement level, the Frey-curve relation, the classical examples and the elementary lower bound on the quality, and it states and proves the function-field analogue, the theorem of Mason–Stothers, with its characteristic-$p$ caveat. The conjecture over $\mathbb Q$ is open.

**What would be needed.** The corpus has the height definitions in [Heights on Projective Space and the Product Formula](heights-on-projective-space-and-the-product-formula.html), the radical and the quality in the ABC article, and the function-field theorem; it does not have a map from abc triples to tensor placements. The two-error bound is a lower bound on spectral cost, not a lower bound on a radical; no implication in either direction is known. An abc proof would be a new theorem, not a corollary of the ground-state count of the two-error bound.

### 3.3 Schanuel's Conjecture and the Name Collision

**The statement.** In [Transcendence: Lindemann–Weierstrass, Gelfond–Schneider and Schanuel's Conjecture](transcendence-lindemann-weierstrass-gelfond-schneider-and-schanuels-conjecture.html), Schanuel's conjecture is the statement that for complex numbers $z_1,\dots,z_n$ linearly independent over $\mathbb Q$, the field $\mathbb Q(z_1,\dots,z_n,e^{z_1},\dots,e^{z_n})$ has transcendence degree at least $n$ over $\mathbb Q$. It would imply Lindemann–Weierstrass and Gelfond–Schneider, the algebraic independence of $e$ and $\pi$, and many open algebraic-independence statements. The two classical theorems are proved; Schanuel's conjecture is open; the article records the known cases and the consequences.

**The name collision.** The corpus also has the homological **Schanuel's lemma** in [Projective and Injective Modules](projective-and-injective-modules.html), an unrelated statement about modules. The spelling "Shanuel" is a variant spelling of Schanuel's conjecture, not a different object; the corpus uses "Schanuel". A proof claim about "Shanuel's conjecture" must mean the exponential algebraic-independence statement, not the homological lemma.

**What would be needed.** A proof would be a new algebraic-independence theorem. The corpus has no arithmetic-tensor-geometry argument for transcendence degree; the two-error bound and the spectral points of Part IV/V do not mention exponentials, linear forms in logarithms or transcendence bases. The name collision is a separate issue from the mathematics, and both must be fixed before the claim is well formed.

## 4. The Complexity Prerequisites

**The classes.** In [Complexity Classes, Cook–Levin and the Matrix-Multiplication Exponent](complexity-classes-cook-levin-and-the-matrix-multiplication-exponent.html), $\mathrm P$ and $\mathrm{NP}$ are the polynomial-time deterministic and nondeterministic decision classes; $\mathrm{NP}$ has the certificate characterisation; $\mathrm{coNP}$ is the class of complements. Whether $\mathrm P=\mathrm{NP}$ is open; whether $\mathrm{NP}=\mathrm{coNP}$ is open. The Cook–Levin theorem makes SAT (and 3-SAT) NP-complete by encoding the accepting computation of a nondeterministic polynomial-time machine as a Boolean formula. It is a completeness theorem, not a lower bound; it does not show $\mathrm P\ne\mathrm{NP}$.

**Diagonalization.** The time hierarchies give $\mathrm{DTIME}(n^k)\subsetneq\mathrm{DTIME}(n^{k+1})$ and $\mathrm P\subsetneq\mathrm{EXPTIME}$, but do not separate $\mathrm P$ from $\mathrm{NP}$; relativisation and natural-proof barriers limit diagonal arguments. Diagonalization is a technique of computability and complexity, not a construction of a geometric object; no theorem of complexity theory says that diagonalization produces an emergent Euclidean geometry. "Diagonalization in the reverse direction" is not a standard theorem of complexity theory.

**The exponent $\omega$.** The matrix multiplication tensor is $\langle n,n,n\rangle=\sum_{i,j,k}E_{ik}\otimes E_{kj}\otimes E_{ji}\in M_n(F)^{\otimes3}$; its tensor rank equals the least number of scalar multiplications in a bilinear algorithm; $\omega=\inf\{\tau:R(\langle n,n,n\rangle)\le n^{\tau+o(1)}\}$. Strassen's seven-product algorithm gives $R(\langle2,2,2\rangle)=7$ and $\omega\le\log_2 7\approx2.807355$; the Alder–Strassen bound gives $R(\langle n,n,n\rangle)\ge2n^2-1$ and $\omega\ge2$. The best published upper bound known to the corpus is $\omega<2.371552$ (Vassilevska Williams–Xu–Xu–Zhou, 2024); $\omega=2$ is open. An $n^{9/4}$ algorithm would improve $2.371552$ by a wide margin; since $9/4=2.25$, no such algorithm is known in the standard bilinear model, and the claim is recorded as unverified and unused. The asymptotic spectrum of tensors (Strassen) is a compact set of monotone multiplicative functions on tensors, with asymptotic rank the maximum; it is a different object from the complexity classes and from the von Neumann entropy of a state.

**What complexity does not give.** A tensor-rank lower bound is not a lower bound on the running time of a Turing machine, and a class inclusion is not a statement about tensor rank. The Cook–Levin theorem is about Boolean satisfiability and polynomial-time reductions, not about representing an arbitrary number-theoretic problem as a tensor network of the type used in the two-error bound. The corpus has no theorem converting a complexity-class separation into a number-theoretic conjecture or conversely.

## 5. The Exact Non-Identifications

The word "entropy" and the word "spectrum" each cover several objects. The corpus separates them explicitly.

**Rank is not entropy.** For a nonzero tensor $T$ and a cut $S:S^c$, with $r=\operatorname{rank}_{S:S^c}(T)$ and Schmidt weights $p_1,\dots,p_r$,
$$
S(\rho_S(T))=-\sum_{i=1}^r p_i\log_2 p_i\le\log_2 r,
\qquad\text{equivalently}\qquad
2^{S(\rho_S(T))}\le r,
$$
with equality if and only if $p_1=\cdots=p_r=1/r$, that is, if and only if $T$ is maximally entangled across the cut. Equality is one-sided and cut-relative; it is not an identity. The general statement and counterexamples are in [Spectral Points and Entropy: Rank, von Neumann and the Counting Entropy](spectral-points-and-entropy-rank-von-neumann-and-the-counting-entropy.html); the biquaternion version is [Biquaternion Spectral Points and Entanglement Entropy: What Equality Cannot Hold](biquaternion-spectral-points-and-entanglement-entropy-what-equality-cannot-hold.html). In particular the von Neumann entropy is not a spectral point: it vanishes on simple tensors rather than taking the value $1$, and its exponential $2^{S}$, which is normalised and multiplicative, fails monotonicity under the restriction order and direct-sum additivity.

**The counting entropy is not a von Neumann entropy.** The ternary entropy $h(\gamma,\alpha,\beta)=-\sum_iP_i\log_2P_i$ of the modular two-error theorem is the Shannon entropy of a three-outcome type: it counts the type class of correction placements and appears multiplied by the half-perimeter $\Delta(S)$. It has no state space, no reduced slice, no monotonicity under restriction and no tensor-placement argument. The coordinate bits $8q$ or $4q$ of [Biquaternion Bit Accounting: Congruence, Dyadic Approximation and Bit Loss](biquaternion-bit-accounting-congruence-dyadic-approximation-and-bit-loss.html) count lattice precision and are neither $S(\rho_S(T))$ nor $2^{S(\rho_S(T))}$.

**The entropy functionals are not spectral points.** The phrase "the entropy functionals built from the entropy of the reduced slices of a tensor are spectral points" is not valid. The flattening ranks and the support functionals are the spectral points; the reduced-slice entropy is a concave function of a state and an entanglement measure on pure bipartite cuts. The entropy rate $\lim_nS(\rho_n)/n$ and Strassen's asymptotic spectrum are different limits over different objects; no theorem in the corpus identifies them.

**The multi-factor layer.** The general statements are in the Part V articles [Multi-Factor Registers: The Three Obstructions and the Composition Counts](multi-factor-registers-the-three-obstructions-and-the-composition-counts.html), [Three-Factor Entanglement: The Hyperdeterminant, the Tangle and the Two Classes](three-factor-entanglement-the-hyperdeterminant-the-tangle-and-the-two-classes.html), [Quantitative Monogamy on a Two-Level Marginal: The Bloch-Ball Form and the Cut Bound](quantitative-monogamy-on-a-two-level-marginal-the-bloch-ball-form-and-the-cut-bound.html) and [Replica Moments and the Area Law on a Register](replica-moments-and-the-area-law-on-a-register.html), with the biquaternion specialisations [Biquaternion Three-Factor Registers: GHZ, W and the Tangle](biquaternion-three-factor-registers-ghz-w-and-the-tangle.html), [Biquaternion Multi-Factor Registers: The Chain, the Central Involution and the Cut Bound](biquaternion-multi-factor-registers-the-chain-the-central-involution-and-the-cut-bound.html), [Biquaternion Replica Moments and the Area Law](biquaternion-replica-moments-and-the-area-law.html), [Biquaternion Bit Accounting and the Two-Error Bound](biquaternion-bit-accounting-and-the-two-error-bound.html) and [Biquaternion Spectral Points and Entanglement Entropy: What Equality Cannot Hold](biquaternion-spectral-points-and-entanglement-entropy-what-equality-cannot-hold.html). The physics reading and the numerical checks are in [The Informational Sector: Multi-Qubit Composition, Entanglement and Entropy](../articles_physics/the-informational-sector-multi-qubit-composition-entanglement-and-entropy.html). None of these articles proves a number-theoretic conjecture, and none asserts that entanglement is a proof of one.

## 6. The $n^{9/4}$ Claim and the Lemma 17.1 Check

**The lemma (statement).** Lemma 17.1 of [Spectral Bounds for Matrix Products](spectral-bounds-for-matrix-products.html) concerns a structured-read matrix-product circuit with two controllers, two followers and an auxiliary factor; the formal model is fixed in [Structured-Read Matrix-Product Circuits: The Model and the Hypotheses](structured-read-matrix-product-circuits-the-model-and-the-hypotheses.html). Under the read structure, the size budgets
$$
n_{\mathrm{aux}}\le \frac{N}{s^2},\qquad
n_D\ge \frac{N}{s},\qquad
n_F\le M n_D,\qquad
(1+m)\log J=o(n_D),
$$
the two phase budgets, polynomially bounded prime divisors, and correction rank at most $s^{-3000}$ per step, the lemma produces a certificate of bound $w-g$ with $g=s^{-52}$; the transfer theorem then excludes the circuit.

**The conditional verdict.** An $n^{9/4}$ algorithm would contradict Lemma 17.1 and the transfer theorem **if** its circuit meets every one of these hypotheses. If any hypothesis fails — the read structure, any of the four size budgets, either phase budget, the polynomial bound on prime divisors, or the correction-rank bound — the check reads **not applicable**, not contradiction. No actual circuit is supplied in the source, so the check cannot be applied here. The corpus records the claim as unverified and the lemma as the object against which a supplied circuit would be tested.

## 7. Claim, Nearest Corpus Object and What Would Settle It

| claim | nearest corpus object | what would settle it | status |
|---|---|---|---|
| "extended Riemann hypothesis" proved | [The Riemann Hypothesis](the-riemann-hypothesis.html); [The Generalised Riemann Hypothesis and the Extended Hypothesis](the-generalised-riemann-hypothesis-and-the-extended-hypothesis.html); the positivity criteria (Weil, Li, Nyman–Beurling, de Bruijn–Newman) | a named $L$-family, a positivity/object-specific proof, and a formal or peer-checkable artefact | external, unverified; the phrase is ambiguous; no corpus theorem |
| ABC conjecture proved | [The ABC Conjecture: Radical, Szpiro and the Function-Field Theorem](the-abc-conjecture-radical-szpiro-and-the-function-field-theorem.html); [Heights on Projective Space and the Product Formula](heights-on-projective-space-and-the-product-formula.html) | a proof of the radical lower bound, or a checked formal proof; an object bridge from abc triples to tensor placements | external, unverified; no corpus theorem |
| Schanuel's conjecture proved | [Transcendence: Lindemann–Weierstrass, Gelfond–Schneider and Schanuel's Conjecture](transcendence-lindemann-weierstrass-gelfond-schneider-and-schanuels-conjecture.html); the name disambiguation | an algebraic-independence proof; the spelling "Shanuel" resolved to Schanuel; not the homological lemma | external, unverified; no corpus theorem |
| $n^{9/4}$ matrix multiplication | [Complexity Classes, Cook–Levin and the Matrix-Multiplication Exponent](complexity-classes-cook-levin-and-the-matrix-multiplication-exponent.html); Lemma 17.1 of [Spectral Bounds for Matrix Products](spectral-bounds-for-matrix-products.html) | a circuit meeting every hypothesis of Lemma 17.1, or a standard bilinear algorithm; if the hypotheses fail, not applicable | conditional; no circuit supplied; recorded as unverified |
| computation as a tensor network via Cook–Levin | [Complexity Classes, Cook–Levin and the Matrix-Multiplication Exponent](complexity-classes-cook-levin-and-the-matrix-multiplication-exponent.html); [Asymptotic Tensor Rank on an Informational Sector](asymptotic-tensor-rank-on-an-informational-sector.html) | a theorem converting a computation tableau to a tensor placement of the two-error type; Cook–Levin alone does not give it | conceptual; no such theorem in the corpus |
| "Euclidean geometry emerges from diagonalization" | [The Half-Perimeter Functional and the Sum Bound](the-half-perimeter-functional-and-the-sum-bound.html); [The Modular Two-Error Bound and Cube-Exclusion Compression](the-modular-two-error-bound-and-cube-exclusion.html); [Distance Changes Forced by Probes](distance-changes-forced-by-probes.html) | a theorem deriving geometry from the spectral structure; the corpus has geometric consequences of cube exclusion and probes, not of diagonalization | no such theorem |
| "$p$-adic distances extend the geometry" | [Arithmetic Rate Transfer Across Places](arithmetic-rate-transfer-across-places.html); [Heights on Projective Space and the Product Formula](heights-on-projective-space-and-the-product-formula.html) | an object bridge from a number field's places to a tensor placement; the product formula and transfer are not such a map | conceptual; no object bridge |
| "entanglement background" | [Registers: Tensor Products, Partial Trace and Entanglement](registers-tensor-products-partial-trace-and-entanglement.html); [Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html); [Three-Factor Entanglement: The Hyperdeterminant, the Tangle and the Two Classes](three-factor-entanglement-the-hyperdeterminant-the-tangle-and-the-two-classes.html); the biquaternion articles | a proved relation between entanglement invariants and the claimed number-theoretic proofs; none is asserted | definitions and inequalities only; no number-theoretic proof |
| formal verification in Lean | no Lean layer in the corpus | a linked, machine-checkable proof artefact | unverified |
| reported obfuscated competing proof | no corpus object | a public proof artefact; obfuscation is not verification | external, unverified |

## 8. Conclusion

The corpus contains a substantial arithmetic tensor geometry of its own, with the two-error bound, the modular Theorem 8.1, the per-copy corollary and the place-transfer theorems, and it states its scope: a lower-bound theory on tensor placements. The corpus also contains the informational theory that the claims' language assumes, the multipartite layer and the biquaternion specialisations, with the explicit non-identifications among rank, von Neumann entropy and counting entropy. The three number-theoretic conjectures are stated and open; their positivity criteria are recorded; the complexity classes and the exponent $\omega$ are stated; the $n^{9/4}$ claim is conditional on the Lemma 17.1 hypotheses and no circuit is supplied. The real missing pieces are the object bridge from a number-theoretic object to a tensor placement and the primal (achievability) face, specified in [The Object Bridge](the-object-bridge-what-a-map-from-number-theory-to-tensor-placements-must-supply.html) and [The Primal Face](the-primal-face-of-the-two-error-bound-decompositions-and-the-achievability-question.html); neither is supplied by the reports, and neither is a theorem of the corpus. The honest position is therefore: the claims are external and unverified; no theorem in the corpus proves or refutes them; what the corpus can do is state what would be needed and check what can be checked.

## Further Reading

- [Arithmetic Tensor Geometry: The Two-Error Bound for Shared Indices](arithmetic-tensor-geometry.html), for the synthesis and the scope statement.
- [The Modular Two-Error Bound and Cube-Exclusion Compression](the-modular-two-error-bound-and-cube-exclusion.html), for Theorem 8.1 and the counting entropy.
- [Arithmetic Rate Transfer Across Places](arithmetic-rate-transfer-across-places.html), for the place-transfer theorems.
- [Spectral Bounds for Matrix Products](spectral-bounds-for-matrix-products.html), for Lemma 17.1 and the circuit criterion.
- [The Riemann Hypothesis](the-riemann-hypothesis.html) and [The Generalised Riemann Hypothesis and the Extended Hypothesis](the-generalised-riemann-hypothesis-and-the-extended-hypothesis.html), for the RH family and the disambiguation.
- [The ABC Conjecture: Radical, Szpiro and the Function-Field Theorem](the-abc-conjecture-radical-szpiro-and-the-function-field-theorem.html), for the statement and the function-field theorem.
- [Transcendence: Lindemann–Weierstrass, Gelfond–Schneider and Schanuel's Conjecture](transcendence-lindemann-weierstrass-gelfond-schneider-and-schanuels-conjecture.html), for Schanuel's conjecture and the name collision.
- [Complexity Classes, Cook–Levin and the Matrix-Multiplication Exponent](complexity-classes-cook-levin-and-the-matrix-multiplication-exponent.html), for the complexity prerequisites and $\omega$.
- [Spectral Points and Entropy: Rank, von Neumann and the Counting Entropy](spectral-points-and-entropy-rank-von-neumann-and-the-counting-entropy.html), for the non-identifications.
- [The Two-Error Bound on an Informational Sector](the-two-error-bound-on-an-informational-sector.html), for the finite-dimensional form and the biquaternion instance.
