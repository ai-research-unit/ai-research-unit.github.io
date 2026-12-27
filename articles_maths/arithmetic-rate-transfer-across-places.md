# __Arithmetic Rate Transfer Across Places__

## Introduction

The arithmetic input to tensor geometry is a tensor over a number field $K$ whose image at one embedding approximates a product of shared indices, while at other places it has small approximations with a spectral certificate. Taking the entrywise trace of a multiple of the tensor by an element of $K$ produces a single tensor whose entries are divisible by a high power of two, at the cost of small archimedean errors at the other embeddings. The two-error bound controls that sum, and the resulting decomposition contradicts a modular obstruction. This article states the archimedean transfer theorem, its finite-prime analogue, and the polynomial-certificate framework; the geometric bound is in *The Two-Error Bound for Products of Shared Indices*.

## Polynomial certificates

**Definition (certificate).** A **polynomial certificate with bound $u$** for a tensor $V$ is a polynomial tensor $\mathcal{P}$ over $\mathbb Z$ with an assignment $z$ of its parameters such that $V=\mathcal{P}(z)$ and

$$
P(\mathcal{P}(z'))\le u
$$

for every complex assignment $z'$ in the certified domain. Degrees and coefficient norms are polynomially bounded, and the assigned parameter moduli are at most exponential in a fixed polynomially bounded quantity. The bound holds at every assignment, not only at the given one, so the parameters may be varied to control dyadic denominators without losing the bound.

## Archimedean transfer

**Theorem 16.4 (archimedean transfer).** Let $X$ be a product of shared labels with value $w$, let $P$ be an accuracy parameter, let $H$ be a size bound with $P\le H\le2^{\mathrm{poly}(P)}$, and let $g$ be a gap with $1/\mathrm{poly}\le g=o(1)$. There is no sequence of tensors $T$ over $K$ of size at most $H$ in the format of $X$ such that:

1. at every embedding $\sigma:K\hookrightarrow\mathbb C$, $\sigma(T)$ has a certificate with bound $w+1$;
2. at one special embedding $\iota$, $\|\iota(T)-X\|_F\le2^{-P^{1/5}}$;
3. at archimedean places of total weight $\rho>0$ (excluding the place of $\iota$), $T$ admits approximations to $Q$ bits by tensors with certificates of bound $w-g$, with $Q\le2^{\mathrm{poly}(P)}$ and
   $$\rho Q\ge H/g^4,$$
   where $\rho$ is the sum of the local degrees of the selected places divided by $[K:\mathbb Q]$.

There is also a congruence version: condition (2) may be replaced by the existence of an integer tensor $Y$ with a certificate of bound $w+1$ such that, for $q=\lfloor P^{1/10}\rfloor$,

$$
Y\equiv X\pmod{2^q},\qquad \|Y\|_F\le2^{H_0},\qquad \|\iota(T)-Y\|_F\le2^{-H_0^4/g}
$$

for some $P\le H_0\le H$.

**Proof ingredients.** (a) The modular obstruction (Lemma 16.2): for $q=\lfloor P^{1/10}\rfloor$, decompositions $X^{\otimes t}=Z+G+L$ with $G\in2^q\mathbb Z$, $\|L\|_F=J^{-\omega(1)}$ and $Z$ a sum of $m$ products of certified tensors with $\sum_{\imath} u_{\jmath\imath}\le t(w-g/2)$ do not exist for every fixed $B$ and all large $J$ when $t=\lceil J^B\rceil$. This follows by rounding parameters, applying the two-error bound to $X^{\otimes t}$ and using the sum rule. (b) The covering lemma (Lemma 16.3): prescribed balls at all places contain an element of $K$ if the weighted sum of log radii is at least $\log(r|\operatorname{disc}K|^{1/r})$; the proof uses the ideal encoding, Minkowski space and Banaszczyk's transference theorem. (c) The trace multiplier: form a truncated expansion $U=\sum_{\jmath=0}^k[z^{\jmath}](T+z(Y-T))^{\otimes t}$ with $k=\lfloor g^2t\rfloor$, so omitted terms have norm $J^{-\omega(1)}$ and the certificate bound loses only $o(tg)$. The trace of $\xi U$ with $\xi$ from the covering lemma is divisible by $2^q$, and subtracting $Y^{\otimes t}-X^{\otimes t}$ supplies the decomposition of the obstruction.

**Rank bound for a single cut (Theorem 2.1).** Let $Y$ be a product of shared indices on $S$, let $S=S_1\sqcup S_2$ be a nontrivial cut, and put
$$
r=\prod_{\kappa:\,I_\kappa\cap S_1\ne\varnothing,\;I_\kappa\cap S_2\ne\varnothing}d_\kappa.
$$
If $Y=Z+G+E$ with $Z\in2^{-b}\mathbb Z$, $G\in2^q\mathbb Z$, $\|E\|_F\le\epsilon\|Y\|_F$ and $0\le\epsilon<1$, then the rank $R$ of the flattening of $Z$ across the cut satisfies
$$
R\ge(1-\epsilon^2)r\,
\frac{q-\log_2\bigl(1+\epsilon/\sqrt{1-\epsilon^2}\bigr)}{q+b},
$$
with the convention $R\ge0$ when the factor is nonpositive. The proof selects a block of small relative Frobenius error, bounds its rank from below by singular values, and compares a nonzero minor expanded modulo $2^q$ with the block bound; as $b/q\to0$ and $\epsilon\to0$, the rank recovers $r-o(1)$.

**Corollary 16.5 (single flattening).** The same transfer holds for a single cut using only the rank bound Theorem 2.1, without the flat theorem. **Corollary 16.9 (line version):** all points of the target may be placed on a Euclidean line, where a modular spectral line exists and Theorem 8.1 with $k=1$ suffices.

## Finite-prime transfer and matrix products

**Theorem 16.7 (transfer through a finite prime).** With a $p$-adic parameter space and a chart $F(a,b)=0$, $d(a)\ne0$, so a polynomial has a fixed power basis $U(a)+bV(a)$, one replaces the archimedean approximations at places in a set $\Sigma$ above a fixed prime $p$ by polynomial approximants $F_v(\tau_v)$ of degree at most $P$, with $h_v(T)\le H$ and $\|T-F_v(\tau_v)\|_v\le2^{-Q}$; and at every complex embedding $\sigma$, on a measurable set of at least half the base measure, on every sheet, $\sigma(F_v)$ can be approximated to $QJ^C$ bits by tensors with certificate bound $w-g$. Then no such sequence exists.

**Section 17 (spectral bounds for matrix products).** A matrix-product circuit acts on a memory with product basis; for output $y$ a slice has the form

$$
V_y=L_{\mathrm{out}}P_r(y_r)M_r\cdots P_1(y_1)M_1L_{\mathrm{in}} .
$$

The target $X$ copies preassigned output values, with slices $X_y e_{h,x}=1_{x=y}e_{h,x}$ indexed by an endpoint label $h$ and output strings $x$. With endpoints at $O=(0,0)$ and $T=(1,0)$ and outputs placed in time order on the line $y=\delta(1-x)$, $\delta^2=s^{-50}/N$, $s=J^\epsilon$, the spectral bound of any matrix-product approximant is strictly below the geometric value of the target. Thus a matrix-product circuit cannot compute the exact shared-index target, and certified tensor networks cannot reproduce its low-cost approximation.

## Summary

A number-field tensor that approximates a shared-index target at one embedding and admits certified low-cost approximations at other places is impossible once the archimedean or finite-place approximation budget crosses the stated threshold. The proof uses the two-error bound to turn an entrywise trace into a forbidden decomposition, a covering lemma to choose the trace multiplier, and truncated powers to control the errors. The finite-prime and matrix-product versions extend the transfer to all places and to circuit approximants.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $K$ | Number field |
| $\iota$ | Special complex embedding |
| $\sigma$ | Embedding $K\hookrightarrow\mathbb C$ |
| $P$ | Accuracy parameter |
| $g$ | Spectral gap |
| $Q$ | Bit precision |
| $\rho$ | Weight of the selected archimedean places |
| $q=\lfloor P^{1/10}\rfloor$ | Congruence exponent |
| certificate | Polynomial tensor with a uniform spectral bound |

## Further Reading

- John von Neumann, *Collected Works*, for the analytic background on traces and lattices.
- Wojciech Banaszczyk, "Inequalities for convex bodies and polar reciprocal lattices in $\mathbb R^n$", *Discrete & Computational Geometry* 13 (1995), 217–231.
- The corpus articles *Algebraic Number Theory* (lattices and discriminants) and *Geometric Measure Theory* (Brunn–Minkowski and convex geometry) for the lattice-covering background.
- The corpus article [The Object Bridge: What a Map from Number Theory to Tensor Placements Must Supply](the-object-bridge-what-a-map-from-number-theory-to-tensor-placements-must-supply.html), for the input data a transfer theorem needs and the obstructions per conjecture.
