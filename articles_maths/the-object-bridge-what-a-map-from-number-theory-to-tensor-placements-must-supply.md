# __The Object Bridge: What a Map from Number Theory to Tensor Placements Must Supply__

## Introduction

The transfer theorem of [Arithmetic Rate Transfer Across Places](arithmetic-rate-transfer-across-places.html) excludes a sequence of tensors over a number field that approximates a product of shared labels at one embedding while admitting certified cheaper approximations at the other places. A number-theoretic conjecture would follow from such a theorem only if a counterexample to the conjecture could be turned into the excluded sequence. That turning is the **object bridge**: a map from a number-theoretic object to the tuple of data — a field $K$, a product $X$ of shared labels, a tensor $T$ over $K$, the accuracy, size, gap and precision parameters, and the certificates — on which the transfer theorems act. The corpus has the receiving side in full: the transfer theorems 16.4, 16.5, 16.7 and 16.9, the rank bound Theorem 2.1, the covering lemma 16.3, the product formula and the height definitions. It has no bridge: no theorem of the corpus sends a zero of an $L$-function, an abc triple or a transcendence-degree statement to a tensor placement.

This article is a specification. It fixes the data that a bridge must produce, lists the necessary conditions the output must satisfy, and states the obstructions for the three conjectures separately. It proves no bridge and asserts that none exists; it proves or refutes no conjecture. The status is the one recorded in [Arithmetic Tensor Geometry and the Number-Theoretic Conjectures: What the Corpus Holds and What Is Open](arithmetic-tensor-geometry-and-the-number-theoretic-conjectures-what-the-corpus-holds-and-what-is-open.html): the bridge is missing. In this article the letter $P$ denotes the accuracy parameter of the transfer theorems, not the spectral functional of the two-error articles.

## The receiving side: the data of the transfer theorems

**Theorem 16.4 (archimedean transfer).** Let $X$ be a product of shared labels with value $w$, let $P$ be an accuracy parameter, let $H$ be a size bound with $P\le H\le2^{\mathrm{poly}(P)}$, and let $g$ be a gap with $1/\mathrm{poly}\le g=o(1)$. There is no sequence of tensors $T$ over $K$ of size at most $H$ in the format of $X$ such that:

1. at every embedding $\sigma:K\hookrightarrow\mathbb C$, $\sigma(T)$ has a certificate with bound $w+1$;
2. at one special embedding $\iota$, $\|\iota(T)-X\|_F\le2^{-P^{1/5}}$;
3. at archimedean places of total weight $\rho>0$ (excluding the place of $\iota$), $T$ admits approximations to $Q$ bits by tensors with certificates of bound $w-g$, with $Q\le2^{\mathrm{poly}(P)}$ and
$$
\rho Q\ge H/g^4,
$$
where $\rho$ is the sum of the local degrees of the selected places divided by $[K:\mathbb Q]$.

There is also a congruence version: condition (2) may be replaced by the existence of an integer tensor $Y$ with a certificate of bound $w+1$ such that, for $q=\lfloor P^{1/10}\rfloor$,
$$
Y\equiv X\pmod{2^q},\qquad \|Y\|_F\le2^{H_0},\qquad \|\iota(T)-Y\|_F\le2^{-H_0^4/g}
$$
for some $P\le H_0\le H$.

**The other forms.** The single-flattening form (Corollary 16.5) replaces the flat theorem by the rank bound Theorem 2.1 for one cut $S=S_1\sqcup S_2$: if $Y=Z+G+E$ with $Z\in2^{-b}\mathbb Z$, $G\in2^q\mathbb Z$, $\|E\|_F\le\epsilon\|Y\|_F$ and $0\le\epsilon<1$, then the flattening rank $R$ of $Z$ across the cut obeys
$$
R\ge(1-\epsilon^2)\,r_{\mathrm{cut}}\,\frac{q-\log_2\bigl(1+\epsilon/\sqrt{1-\epsilon^2}\bigr)}{q+b},
\qquad
r_{\mathrm{cut}}=\prod_{\kappa:\,I_\kappa\cap S_1\ne\varnothing,\;I_\kappa\cap S_2\ne\varnothing}d_\kappa .
$$
(The source writes $r$ for this product; it is written $r_{\mathrm{cut}}$ here, since $r=[K:\mathbb Q]$ in the covering lemma below.)
The line form (Corollary 16.9) places all points of the target on a Euclidean line, where a modular spectral line exists and Theorem 8.1 with $k=1$ suffices. The finite-prime form (Theorem 16.7) replaces the archimedean approximations at the places in a set $\Sigma$ above a fixed prime $p$ by polynomial approximants $F_v(\tau_v)$ of degree at most $P$, with $h_v(T)\le H$ and $\|T-F_v(\tau_v)\|_v\le2^{-Q}$, on a $p$-adic parameter space with a chart $F(a,b)=0$, $d(a)\ne0$, and a fixed power basis $U(a)+bV(a)$; at every complex embedding $\sigma$, on a measurable set of at least half the base measure, on every sheet, $\sigma(F_v)$ can be approximated to $QJ^C$ bits by tensors with certificate bound $w-g$.

**The certificate.** A **polynomial certificate with bound $u$** for a tensor $V$ is a polynomial tensor $\mathcal P$ over $\mathbb Z$ with an assignment $z$ of its parameters such that $V=\mathcal P(z)$ and
$$
P_{\mathrm{sp}}(\mathcal P(z'))\le u
$$
for every complex assignment $z'$ in the certified domain; degrees and coefficient norms are polynomially bounded, and the assigned parameter moduli are at most exponential in a fixed polynomially bounded quantity. The certificate is what the transfer theorem consumes at each place. (The source writes $P$ for this spectral functional; here it is written $P_{\mathrm{sp}}$ to keep the accuracy parameter $P$ distinct.)

**The covering input (Lemma 16.3).** At every place $v$ prescribe a ball in $K_v$ of radius $\rho_v=2^{r_v}$, with $r_v$ in the value group at the finite places and $\rho_v=1$ at almost all finite places. The balls contain an element of $K$ if
$$
\sum_v n_v\log_2\rho_v\ge r\log_2\bigl(r|d_K|^{1/r}\bigr)=\log_2\bigl(r^r|d_K|\bigr),
$$
where $r=[K:\mathbb Q]$, $n_v$ is the local degree and $d_K$ the discriminant. The ball radii $\rho_v$ of the lemma and the place weight $\rho$ of Theorem 16.4 are different quantities. The proof of the transfer theorem uses the lemma to choose the trace multiplier $\xi\in K$: $\operatorname{tr}(\xi U)$ is divisible by $2^q$, $\xi$ is close to the required multiplier at the special embedding, and its other archimedean values are bounded by the prescribed radii.

**The two-error input.** The transfer proof also invokes the modular obstruction (Lemma 16.2): for $q=\lfloor P^{1/10}\rfloor$, decompositions
$$
X^{\otimes t}=Z+G+L,\qquad G\in2^q\mathbb Z,\qquad \|L\|_F=J^{-\omega(1)},
$$
with $Z$ a sum of $m$ products of certified tensors with $\sum_{\imath}u_{\jmath\imath}\le t(w-g/2)$ do not exist for every fixed $B$ and all large $J$ when $t=\lceil J^B\rceil$. It is proved by rounding parameters, applying the two-error bound to $X^{\otimes t}$ and using the sum rule.

**The input tuple.** A candidate output of a bridge is therefore the tuple

| datum | meaning in the transfer theorem |
|---|---|
| $K$ | number field, $r=[K:\mathbb Q]$, discriminant $d_K$ |
| $\iota$ | special embedding $K\hookrightarrow\mathbb C$ |
| $X$, $w$ | product of shared labels and its value |
| $P$ | accuracy parameter |
| $H$ | size bound, $P\le H\le2^{\mathrm{poly}(P)}$ |
| $g$ | gap, $1/\mathrm{poly}\le g=o(1)$ |
| $T$ | tensor over $K$, size $\le H$, in the format of $X$ |
| certificates at every $\sigma$ | bound $w+1$ |
| selected places, weight $\rho$ | archimedean places other than $\iota$, $\rho>0$ |
| $Q$ | bit precision, $Q\le2^{\mathrm{poly}(P)}$, $\rho Q\ge H/g^4$ |
| certificates at the selected places | bound $w-g$ |
| covering budget | $\sum_v n_v\log_2\rho_v\ge\log_2(r^r|d_K|)$ |
| congruence version | $Y\in\mathbb Z$ with $Y\equiv X\pmod{2^q}$, $\|Y\|_F\le2^{H_0}$, $\|\iota(T)-Y\|_F\le2^{-H_0^4/g}$ |
| finite-prime version | $p$-adic parameter space, chart $F(a,b)=0$, $d(a)\ne0$, approximants $F_v(\tau_v)$ of degree $\le P$ |

## The object bridge and its logical shape

**Counterexample datum.** For a conjecture $C$, a **counterexample datum** is a datum whose existence refutes $C$. For the Riemann hypothesis or a generalised form it is a nontrivial zero $\rho$ of the $L$-function with $\operatorname{Re}\rho\ne\tfrac12$, together with the $L$-function's defining data; for the ABC conjecture it is a pairwise coprime triple $a+b=c$ of quality $q=\log\max\{|a|,|b|,|c|\}/\log\operatorname{rad}(abc)>1+\delta$; for Schanuel's conjecture it is a tuple $z_1,\dots,z_n\in\mathbb C$ linearly independent over $\mathbb Q$ with $\operatorname{trdeg}_{\mathbb Q}\mathbb Q(z_1,\dots,z_n,e^{z_1},\dots,e^{z_n})\le n-1$.

**Definition (object bridge).** An **object bridge** for $C$ is a rule that associates to every counterexample datum, at every scale, a tuple $\mathscr B$ as in the table above satisfying the hypotheses of one of Theorem 16.4, Corollary 16.5, Theorem 16.7 and Corollary 16.9 (with the corresponding extra data for the last three: a nontrivial cut, the $p$-adic chart, the line placement); in particular $T$ is a tensor over $K$ in the format of $X$ and of size at most $H$, and conditions 1–3 of Theorem 16.4 (or their analogues) hold.

**Logical shape.** If an object bridge for $C$ exists, then $C$ holds: a counterexample produces the tuple $\mathscr B$, the transfer theorem forbids every such tuple, contradiction. The bridge is the contrapositive side of the transfer theorem. The transfer theorems exclude sequences, so a single tuple at one scale is not enough; the clause "at every scale" in the definition is what supplies the sequence. Conversely, a bridge is not a proof of the transfer theorem and says nothing about the geometry: the geometry is already in the corpus.

**What the corpus has and does not have.** It has the transfer theorems, the rank bound, the covering lemma, the product formula and heights; it has no bridge for any conjecture, and not a single instance of the tuple attached to a number-theoretic object. The nearest corpus objects are the positivity criteria for the Riemann hypothesis, the radical and quality definitions for ABC, and the transcendence theorems for Schanuel; none of them supplies a tensor $T$.

## Necessary conditions on the output

**Proposition (checklist).** Let $\mathscr B$ be an output of a bridge for a form of the transfer theorem. Then:

1. **Covering budget.** With $r=[K:\mathbb Q]$, the radii must satisfy $\sum_vn_v\log_2\rho_v\ge\log_2(r^r|d_K|)$ (Lemma 16.3);
2. **Size and accuracy chain.** $P\le H\le2^{\mathrm{poly}(P)}$, $1/\mathrm{poly}\le g=o(1)$, $Q\le2^{\mathrm{poly}(P)}$ and $\rho Q\ge H/g^4$;
3. **Archimedean weight.** $\rho>0$ requires at least one selected archimedean place of $K$ distinct from the place of $\iota$. A number field of degree $r$ has at most $r$ archimedean places counted with local degree; for $K=\mathbb Q$ one has $r=1$, a single archimedean place, and $\rho=0$: the archimedean form 16.4 gives no information over $\mathbb Q$; there the available forms are the single-flattening form 16.5, the finite-prime form 16.7 and the line form 16.9. For a real quadratic $K$, taking one real embedding as $\iota$ and the other as the selected place gives $n_v=1$ and $\rho=1/2$;
4. **Congruence data.** In the congruence form there is an integer tensor $Y$ with $Y\equiv X\pmod{2^q}$, $q=\lfloor P^{1/10}\rfloor$, $\|Y\|_F\le2^{H_0}$ and $\|\iota(T)-Y\|_F\le2^{-H_0^4/g}$ with $P\le H_0\le H$;
5. **Entries.** $T$ has entries in $K$; at every embedding $\sigma$ the tensor $\sigma(T)$ has a polynomial certificate over $\mathbb Z$; so the entries of $\sigma(T)$ are images of algebraic numbers and the certificate parameters are integers of polynomially bounded size;
6. **Format.** $T$ has the format of $X$: its local spaces match those of $X$, so the label sizes $d_\kappa$ and the subsets $I_\kappa$ of the product are part of the output.

**Remark (consistency with the two-error bound).** The modular obstruction (Lemma 16.2) requires the parameters $\alpha=\log_2(1+3\|L\|_F/\|X\|_F)$ and $\beta=b/(b+q)$ of the two-error bound to satisfy $\alpha+\beta<1$ at the places where the bound is applied, and the gap $g$ is the one of the certificate bound $w-g$. The bridge must produce $X$, the tensor powers $X^{\otimes t}$ with $t=\lceil J^B\rceil$, the parameters $J$ and $B$, and the certificates with $\sum u_{\jmath\iota}\le t(w-g/2)$; none of these is attached to an object in the corpus.

## The three conjectures

### The Riemann hypothesis and its generalised forms

**The datum.** In [The Riemann Hypothesis](the-riemann-hypothesis.html) and [The Generalised Riemann Hypothesis and the Extended Hypothesis](the-generalised-riemann-hypothesis-and-the-extended-hypothesis.html) the statement is fixed; the "extended" hypothesis is ambiguous between GRH-Dirichlet, GRH-$K$ and the grand hypothesis, so a bridge for a claimed proof must name the $L$-family before it can be stated. A counterexample datum is a nontrivial zero $\rho$ with $\operatorname{Re}\rho\ne\tfrac12$.

**What the bridge would have to do.** Produce $K$, a product $X$ of shared labels and a tensor $T$ over $K$ with $\iota(T)$ close to $X$ to $2^{-P^{1/5}}$ and cheap certificates at the other places, with the analytic datum $\rho$ encoded in the arithmetic data.

**Obstruction.** $\rho$ is a complex number, and it is not algebraic in general; $T$ has entries in a number field $K$, which contains only algebraic numbers. The discrete data attached to $\rho$ are the order of vanishing and the counting quantities, not $\operatorname{Re}\rho$ itself. The corpus's nearest objects are the positivity criteria (Weil, Li, Nyman–Beurling, de Bruijn–Newman), which are inequalities over test functions, not tensor placements. For the direct encoding this is an obstruction: the analytic, continuous type of the datum does not match the finite algebraic type of the receiving data. It is not a theorem that no bridge exists; a bridge might encode discrete data derived from $\rho$ without placing $\rho$ in $K$, and the corpus contains no statement converting a zero to a discrete label or a tensor.

### The ABC conjecture

**The datum.** In [The ABC Conjecture: Radical, Szpiro and the Function-Field Theorem](the-abc-conjecture-radical-szpiro-and-the-function-field-theorem.html) the conjecture and the function-field theorem are stated; the heights and the product formula are in [Heights on Projective Space and the Product Formula](heights-on-projective-space-and-the-product-formula.html). A counterexample datum is a pairwise coprime triple $a+b=c$ with quality exceeding $1+\delta$.

**What is available.** $K=\mathbb Q$ is allowed. The prime support of $abc$ gives integers; the radical and $\log\max\{|a|,|b|,|c|\}$ give log-sizes; the product formula is the place-wise identity $\prod_v|x|_v^{n_v}=1$.

**What is missing.**

- **A placement.** No map sends the primes dividing $abc$ to label sizes $d_\kappa$ and subsets $I_\kappa\subseteq S$; the corpus has no candidate.
- **The chart of Theorem 16.7.** The finite-prime form requires a $p$-adic parameter space, a chart $F(a,b)=0$ with $d(a)\ne0$, a degree-$\le P$ power-basis representation $U(a)+bV(a)$, and approximants $F_v(\tau_v)$ at places above a fixed prime $p$; none of this is instantiated for any object in the corpus.
- **The archimedean form.** Over $\mathbb Q$ the weight $\rho$ of other archimedean places is zero, so Theorem 16.4 does not apply; a bridge over $\mathbb Q$ must use the single-flattening form 16.5 with Theorem 2.1 on a cut, the finite-prime form 16.7, or the line form 16.9.
- **The congruence data.** The modulus $2^q$, $q=\lfloor P^{1/10}\rfloor$, the integer tensor $Y$ and its norm bound $2^{H_0}$, and the approximation $\|\iota(T)-Y\|_F\le2^{-H_0^4/g}$ are not attached to any triple.

**Classification.** Arithmetically typed and finite: the datum is discrete, so the obstruction is the missing construction, not an incompatibility of types. This is where a bridge is conceivable; the corpus does not supply one.

### Schanuel's conjecture

**The datum.** In [Transcendence: Lindemann–Weierstrass, Gelfond–Schneider and Schanuel's Conjecture](transcendence-lindemann-weierstrass-gelfond-schneider-and-schanuels-conjecture.html) the conjecture is stated: for $z_1,\dots,z_n$ linearly independent over $\mathbb Q$, $\operatorname{trdeg}_{\mathbb Q}\mathbb Q(z_1,\dots,z_n,e^{z_1},\dots,e^{z_n})\ge n$. A counterexample datum is a nonzero polynomial $P\in\mathbb Q[X_1,\dots,X_{2n}]$ with
$$
P(z_1,\dots,z_n,e^{z_1},\dots,e^{z_n})=0.
$$

**Obstruction (structural).** The tensor $T$ has entries in a number field $K$, and the certificates are polynomials over $\mathbb Z$. The datum involves $e^{z_{\imath}}$. By Lindemann–Weierstrass (LW1), for distinct algebraic numbers $\alpha_1,\dots,\alpha_m$ the numbers $e^{\alpha_j}$ are linearly independent over $\overline{\mathbb Q}$ (in particular $e^{z_{\imath}}$ is transcendental for algebraic $z_{\imath}\ne0$); by (LW2), if $z_1,\dots,z_n$ are algebraic and linearly independent over $\mathbb Q$, then $e^{z_1},\dots,e^{z_n}$ are algebraically independent over $\mathbb Q$, so a counterexample datum has at least one transcendental $z_{\imath}$. The relation $P$ is not an identity among elements of $K$: $e^{z_{\imath}}\notin K$ for algebraic $z_{\imath}\ne0$, and for general $z_{\imath}$ there is no reason for $z_{\imath}$ or $e^{z_{\imath}}$ to be algebraic. For the direct encoding this is an obstruction — the type of the receiving datum, finitely many algebraic numbers and a polynomial certificate over $\mathbb Z$, does not admit the counterexample datum as its entries. It does not prove that no bridge exists, since a bridge might encode discrete data derived from $z$ and $e^z$; the corpus records no such encoding and no arithmetic-tensor-geometry argument for transcendence degree.

### The matrix-multiplication exponent

The $n^{9/4}$ claim is not a number-theoretic conjecture with a counterexample datum. Its test object is the structured-read circuit of Lemma 17.1, fixed in [Structured-Read Matrix-Product Circuits: The Model and the Hypotheses](structured-read-matrix-product-circuits-the-model-and-the-hypotheses.html) and stated in [Spectral Bounds for Matrix Products](spectral-bounds-for-matrix-products.html); the claim is conditional on a circuit meeting (L1)–(L8). It appears here only to separate the two questions: a circuit is a construction, a bridge is a map from counterexample data. No bridge from number theory enters the $n^{9/4}$ claim.

## A checklist for a candidate bridge

A candidate bridge can be tested against the following conditions; a failure names the failing item and reads not applicable, not contradiction.

| check | condition | source |
|---|---|---|
| field | $K$ a number field, $r=[K:\mathbb Q]$, $d_K$ | [The Field Trace, the Discriminant and the Covering Lemma](the-field-trace-the-discriminant-and-the-covering-lemma.html) |
| archimedean weight | a selected archimedean place other than $\iota$; $\rho>0$ | Theorem 16.4 |
| covering budget | $\sum_vn_v\log_2\rho_v\ge\log_2(r^r|d_K|)$ | Lemma 16.3 |
| size chain | $P\le H\le2^{\mathrm{poly}(P)}$, $Q\le2^{\mathrm{poly}(P)}$, $\rho Q\ge H/g^4$ | Theorem 16.4 |
| gap | $1/\mathrm{poly}\le g=o(1)$ | Theorem 16.4 |
| format | $T$ over $K$, size $\le H$, in the format of $X$ | Theorem 16.4 |
| special embedding | $\|\iota(T)-X\|_F\le2^{-P^{1/5}}$ | Theorem 16.4 (2) |
| certificates | bound $w+1$ at every $\sigma$; bound $w-g$ at the selected places | certificate definition |
| congruence | $Y\in\mathbb Z$, $Y\equiv X\pmod{2^q}$, $q=\lfloor P^{1/10}\rfloor$, $\|Y\|_F\le2^{H_0}$, $\|\iota(T)-Y\|_F\le2^{-H_0^4/g}$ | congruence version |
| two-error parameters | $\alpha=\log_2(1+3\|L\|_F/\|X\|_F)$, $\beta=b/(b+q)$, $\alpha+\beta<1$ | two-error bound |
| finite-prime chart | $p$-adic parameter space, $F(a,b)=0$, $d(a)\ne0$, degree $\le P$ | Theorem 16.7 |
| rank form | a cut $S_1\sqcup S_2$ and the flattening rank bound of Theorem 2.1 | Corollary 16.5 |

## What would settle it

- A written map for one conjecture. The most plausible are a bridge over $\mathbb Q$ for the ABC conjecture using the single-flattening form 16.5, the finite-prime form 16.7, or the line form 16.9, and a bridge for a named $L$-family whose arithmetic data admit a finite encoding.
- A theorem linking the label sizes $d_\kappa$ (or the local dimensions) and the subsets $I_\kappa$ to the arithmetic quantities of the conjecture: primes, conductor, radical.
- The chart $F(a,b)=0$ of the finite-prime theorem, instantiated for an actual object.
- For the analytic conjecture, an arithmetic encoding of a zero, or a positivity route that does not pass through a tensor placement.
- For Schanuel, a different receiving theorem than the number-field transfer, since the obstruction is to the direct encoding; none is in the corpus.

## Summary

An object bridge turns a counterexample datum of a number-theoretic conjecture into the tuple of data of a transfer theorem: a number field $K$, a product $X$ of shared labels, a tensor $T$ over $K$ in the format of $X$, the parameters $P$, $H$, $g$, $Q$, $\rho$, and the certificates at the places. Its logical shape is the contrapositive of the transfer: the bridge plus the transfer theorem proves the conjecture. The necessary conditions on the output are the covering budget $\log_2(r^r|d_K|)$, the size and accuracy chain, the weight condition $\rho>0$ (which Theorem 16.4 cannot meet over $\mathbb Q$), the congruence data, the format, and the consistency of the two-error parameters. The obstructions differ: the Riemann hypothesis fails on type (a complex zero against a number field); Schanuel's conjecture fails structurally (the exponential of an algebraic number is transcendental, so no number field contains the datum); ABC is arithmetically typed and finite, where the missing item is the placement and the $p$-adic chart. The corpus has the receiving theorems and no bridge.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $K$, $r$, $d_K$ | Number field, degree $[K:\mathbb Q]$, discriminant |
| $\iota$ | Special embedding $K\hookrightarrow\mathbb C$ |
| $X$, $w$ | Product of shared labels and its value |
| $P$ | Accuracy parameter of the transfer theorem |
| $H$ | Size bound |
| $g$ | Gap of the certificate bound |
| $T$ | Tensor over $K$ in the format of $X$ |
| $Q$ | Bit precision at the selected places |
| $\rho$ | Weight of the selected archimedean places |
| $q$ | Congruence exponent, $q=\lfloor P^{1/10}\rfloor$ |
| $Y$, $H_0$ | Integer tensor of the congruence version and its size bound |
| $d_\kappa$, $I_\kappa$ | Shared label sizes and subsets of $X$ |

## Further Reading

- [Arithmetic Rate Transfer Across Places](arithmetic-rate-transfer-across-places.html), for Theorems 16.4, 16.5, 16.7, 16.9 and the certificates.
- [The Field Trace, the Discriminant and the Covering Lemma](the-field-trace-the-discriminant-and-the-covering-lemma.html), for the covering lemma 16.3 and the trace multiplier.
- [Heights on Projective Space and the Product Formula](heights-on-projective-space-and-the-product-formula.html), for heights, places and the product formula.
- [Absolute Values, Valuations and Completions](absolute-values-valuations-and-completions.html) and [Global Fields](global-fields.html), for the place vocabulary.
- [The Riemann Hypothesis](the-riemann-hypothesis.html) and [The Generalised Riemann Hypothesis and the Extended Hypothesis](the-generalised-riemann-hypothesis-and-the-extended-hypothesis.html).
- [The ABC Conjecture: Radical, Szpiro and the Function-Field Theorem](the-abc-conjecture-radical-szpiro-and-the-function-field-theorem.html).
- [Transcendence: Lindemann–Weierstrass, Gelfond–Schneider and Schanuel's Conjecture](transcendence-lindemann-weierstrass-gelfond-schneider-and-schanuels-conjecture.html).
- [Arithmetic Tensor Geometry and the Number-Theoretic Conjectures: What the Corpus Holds and What Is Open](arithmetic-tensor-geometry-and-the-number-theoretic-conjectures-what-the-corpus-holds-and-what-is-open.html), for the status table.
- [The Primal Face of the Two-Error Bound: Decompositions and the Achievability Question](the-primal-face-of-the-two-error-bound-decompositions-and-the-achievability-question.html), for what a bridge and an achievability statement would jointly have to supply.
- Volker Strassen, "The asymptotic spectrum of tensors", *Journal für die reine und angewandte Mathematik* 384 (1988), 102–152.
