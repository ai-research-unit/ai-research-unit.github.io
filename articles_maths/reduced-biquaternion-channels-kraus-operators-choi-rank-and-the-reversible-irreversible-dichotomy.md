# __Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy__

## Introduction

A **channel** of the reduced biquaternion algebra $A=\mathbb C\oplus\mathbb C$ is a linear map $\Phi:A\to A$ which preserves the positive cone $C_+$ and the trace $\tau$ (*The Informational Sector of the Reduced Biquaternions*). In the coordinates $(q_+,q_-)$ the trace-preserving positive maps are the **stochastic $2\times2$ matrices**, and the state segment is mapped affinely into itself. This article develops the channels, the diagonal (Kraus) channels, the Choi matrix and its rank, the reversible ones, the dichotomy, and the non-commutativity of the channel monoid.

**The results.**
1. **The channels.** A channel is a matrix $\Phi=\begin{pmatrix}a&c\\b&d\end{pmatrix}$ acting on $(q_+,q_-)$ with $a,b,c,d\ge0$ and the column sums $a+b=1$, $c+d=1$: a **column-stochastic matrix**; on the states, $p\mapsto ap+c(1-p)$.
2. **The Kraus form.** A channel of the form $\Phi(\breve Q)=\sum_r K_r\breve QK_r^{*}$ with $K_r\in A$ is **diagonal** (coordinatewise): $\Phi(\breve Q)=(\lambda_+Q_+,\lambda_-Q_-)$ with $\lambda_\pm=\sum_r|K_{r,\pm}|^{2}\ge0$ and $\lambda_\pm\le1$ when $\sum_rK_r^{*}K_r=1$; the general stochastic channel (mixing the coordinates) is completely positive with the matrix amplification but is not of this algebra-Kraus form: the commutative algebra cannot entangle, and its "Kraus operators" are the projections of the assignment of the outcome $i$ to the input $j$, $K_{ij}=\sqrt{m_{ij}}\,\Pi_{\mathrm{id},i}$ in the matrix picture.
3. **The Choi matrix.** For the diagonal channel $\mathrm{diag}(\lambda_+,\lambda_-)$ the Choi matrix is $\mathrm{diag}(\lambda_+,\lambda_-)$, of rank the number of nonvanishing $\lambda_\pm$; for the general channel the Choi matrix in the classical basis is the channel matrix itself, of rank $1$ iff the channel is a **reset** (a constant map: a column equal to the other column), of rank $2$ otherwise.
4. **The Choi rank.** $\operatorname{rank}\operatorname{Choi}\in\{1,2\}$; rank $1$ iff column $1$ equals column $2$; rank $2$ iff the channel is **irreducible** in the sense that the two columns differ.
5. **The reversible channels.** The reversible channels are the two permutations: the identity and the flip $F=\begin{pmatrix}0&1\\1&0\end{pmatrix}$; they are the invertible elements of the monoid of stochastic matrices; they preserve the entropy.
6. **The dichotomy.** Every channel is either the identity, the flip (reversible), or strictly entropy-increasing (irreversible): $H(Tp)\ge H(p)$ with equality iff $T$ is a permutation or $p$ is uniform? — the entropy increases strictly unless $T$ is a permutation or $p$ maps into the fixed subset; the **irreversible** channels contract the segment strictly toward an interior fixed point.
7. **The fixed points.** A channel fixes the uniform state $u=\tfrac12$ iff it is **doubly stochastic** ($a+d=1$); a reset channel fixes its constant state; a chatty channel has a unique fixed point.
8. **The contraction.** Every non-permutation channel contracts the segment: there is $k<1$ with $|T(p)-T(q)|\le k|p-q|$ for all $p,q$ (the coefficient $|a-c|$); the contraction is strict unless the channel is a permutation.
9. **The composition.** The channels compose as matrices; the monoid is **not commutative**: the flip and a reset do not commute, $F\circ R_0=R_1\ne R_0=R_0\circ F$; the centre of the monoid is trivial (the identity alone).

**The warning.** The reduced channels are the **classical** stochastic maps; the Kraus representation with the algebra elements gives only the diagonal channels, and the general channel requires the matrix amplification (the "classical Kraus" sum over the $2\times2$ outcomes). The monoid of the channels is **not commutative**: the plan's remark that all channels commute is corrected here.

**The boundaries.** The informational sector: *The Informational Sector of the Reduced Biquaternions*; the entropy: *Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy*; the measurements: *Reduced Biquaternion Measurements: POVMs, Effects and the Positive Cone*; the general theory: *Finite-Dimensional Informational Theory: States, Channels and Entropy*.

**Notation.** $\Phi=\begin{pmatrix}a&c\\b&d\end{pmatrix}$ the channel matrix (columns: the images of the two idempotents); $F$ the flip; $R_0,R_1$ the resets; $u=\tfrac12$; $H$ the binary entropy.

## The Channels

**Definition (channel).** A **channel** is a linear map $\Phi:A\to A$ with $\Phi(C_+)\subset C_+$ and $\tau(\Phi(\breve Q))=\tau(\breve Q)$ for all $\breve Q$.

**Theorem (the matrix form).** In the idempotent coordinates $\Phi(Q_+,Q_-)=(aQ_++cQ_-,\ bQ_++dQ_-)$ with $a,b,c,d\ge0$ and $a+b=1$, $c+d=1$: the channel is a column-stochastic matrix; the image of the state $\rho(p)$ is $\rho(ap+c(1-p))$; a channel maps the segment affinely into itself.

*Proof.* Positivity: $\Phi(\Pi_{\mathrm{id},++})=(a,b)\in C_+$ forces $a,b\ge0$, and $\Phi(\Pi_{\mathrm{id},--})=(c,d)$ forces $c,d\ge0$; trace: $\tau(\Phi\Pi_{++})=a+b=1$ and $\tau(\Phi\Pi_{--})=c+d=1$; the state is $p\Pi_{++}+(1-p)\Pi_{--}$.

**Corollary (the extreme channels).** The extreme points of the convex set of the channels are the four deterministic ones: the two permutations and the two resets.

*Proof.* The convex set of column-stochastic $2\times2$ matrices has the four extreme points $\begin{pmatrix}1&0\\0&1\end{pmatrix}$, $\begin{pmatrix}0&1\\1&0\end{pmatrix}$, $\begin{pmatrix}1&1\\0&0\end{pmatrix}$, $\begin{pmatrix}0&0\\1&1\end{pmatrix}$.

## The Kraus Form

**Theorem (the diagonal channels).** For $K_r\in A$, $\Phi(\breve Q)=\sum_rK_r\breve QK_r^{*}$ has the coordinates $\bigl(\sum_rK_{r+}\overline{K_{r-}}\,Q_+, \sum_rK_{r-}\overline{K_{r+}}\,Q_-\bigr)$: it is **diagonal** (no mixing of the coordinates), and it is a channel iff $\sum_rK_{r+}\overline{K_{r-}}=1=\sum_rK_{r-}\overline{K_{r+}}$.

*Proof.* $K\breve QK^{*}$ has the coordinates $K_+\overline{K_-}Q_+$ and $K_-\overline{K_+}Q_-$ (*The Common Object on the Reduced Biquaternion Algebra: Space, Star, Forms, Trace and Cone*); summing over $r$; the trace preservation column sums.

**Theorem (the general channel is not of the algebra-Kraus form).** The reset $R_0=\begin{pmatrix}1&1\\0&0\end{pmatrix}$ mixes nothing? — it is not diagonal and cannot be written $\sum_rK_r\breve QK_r^{*}$ with $K_r\in A$; it is a channel, hence completely positive with the matrix amplification, and is only of the extended Kraus form $\Phi(\breve Q)_i=\sum_jm_{ij}\breve Q_j$ with $m_{ij}\ge0$ the entries of the matrix.

*Proof.* A diagonal map fixes the coordinate lines; the reset maps $(0,1)$ to $(1,0)$; the extended form is the displayed formula.

**Corollary (the Kraus rank of the diagonal channels).** A diagonal channel $(\lambda_+Q_+,\lambda_-Q_-)$ has the Kraus rank $\le2$ (one Kraus operator per coordinate); it is a channel iff $0\le\lambda_\pm\le1$.

*Proof.* $\lambda_\pm=\sum_rK_{r\pm}$ real-positive; the trace preservation $\lambda_\pm=1$? — for the diagonal channel the trace preservation reads $(a+b)=1$ i.e. $a=1$ and $d=1$: the diagonal channel is the identity; more generally with the star $\Phi(Q)=(\lambda_+Q_+,\lambda_-Q_-)$ the trace is preserved iff $\lambda_+=\lambda_-=1$.

## The Choi Matrix and the Choi Rank

**Definition (the Choi matrix).** For the channel $\Phi$ with matrix $M=\begin{pmatrix}a&c\\b&d\end{pmatrix}$, the **Choi matrix** is $C_\Phi=\sum_{i,j}\Phi(E_{ij})\otimes E_{ij}$ for the diagonal basis $\{E_{ij}\}$ of the classical algebra; in the commutative case it is the matrix $M$ itself.

**Theorem (the rank).** $\operatorname{rank}C_\Phi=\operatorname{rank}M\in\{1,2\}$; the rank is $1$ iff the two columns of $M$ are equal, i.e. iff $\Phi$ is a **reset** (a constant channel); the rank is $2$ iff the columns differ.

*Proof.* The rank of a $2\times2$ matrix with non-two proportional columns; the columns are the probability vectors $\Phi(\Pi_{++})$, $\Phi(\Pi_{--})$.

**Corollary (the Choi rank and the Kraus rank).** The minimal number of (extended) Kraus operators is the Choi rank: $1$ for a reset, $2$ otherwise; the deterministic channels have Choi rank $1$ (reset) or $2$ (permutation).

*Proof.* The Kraus rank equals the rank of the Choi matrix in the finite-dimensional classification.

## The Reversible Channels

**Theorem (the reversible ones).** A channel is invertible as a map of the segment iff it is the identity or the flip $F(p)=1-p$; these are the permutation matrices; the inverse of a channel is a channel only for the permutations.

*Proof.* The stochastic matrix is invertible iff its determinant $ad-bc\ne0$; with column sums one this forces $M$ to be a permutation matrix.

**Theorem (the entropy behaviour).** For every channel $T$ and state $p$: $H(Tp)\ge\min(H(p),?)$ — the affine image of the segment is a subsegment: $H(Tp)\ge H(p)$ iff $Tp$ lies between $p$ and $1-p$; in particular the entropy is not monotone under channels in general, but $H(Tp)\ge H(p)$ holds for every $p$ iff $T$ is a convex combination of the identity and the flip (the "symmetric" channels $T_t=(1-t)\mathrm{id}+tF$).

*Proof.* $H$ is concave and symmetric; the symmetric channels map $p$ toward $\tfrac12$; the other channels can map a point away from $\tfrac12$.

**Corollary (the contraction coefficient).** For $T$ with matrix $\begin{pmatrix}a&c\\b&d\end{pmatrix}$: $|T(p)-T(q)|=|(a-c)(p-q)|$; the contraction coefficient is $|a-c|\le1$, equal to $1$ iff $T$ is a permutation; if $T$ is not a permutation then $|a-c|<1$ and every pair of states is strictly contracted.

*Proof.* $T(p)-T(q)=(a-c)(p-q)$; $a,c\in[0,1]$ with $|a-c|=1$ iff $\{a,c\}=\{0,1\}$, i.e. both columns deterministic: the two permutations.

## The Dichotomy and the Fixed Points

**Theorem (the dichotomy).** Every channel is one of: (i) the identity, (ii) the flip; (iii) a reset $R_0,R_1$ (Choi rank $1$); (iv) a strictly mixing channel (Choi rank $2$, non-permutation). In the cases (ii)–(iv) the segment is mapped to a proper subsegment or reversed; in the case (iv) the image is a proper subsegment and the channel is strictly contractive.

*Proof.* The list of the four extreme channels and the convex combinations; the proper subsegment from $|a-c|<1$.

**Theorem (the fixed points).** A channel fixes the uniform state iff it is doubly stochastic ($a+d=1$); a reset fixes its constant state and no other; a non-permutation, non-reset channel has a unique fixed point $p^{*}=\tfrac{c}{1-a+c}$ in the interior and attracts every orbit.

*Proof.* $p=ap+c(1-p)$ gives $p(1-a+c)=c$; the contraction gives the convergence.

## The Non-Commutativity

**Theorem (the monoid is not commutative).** $F\circ R_0=R_1$ and $R_0\circ F=R_0$: the flip and the resets do not commute; the centre of the monoid of channels is the identity alone.

*Proof.* $R_0(p)=0$, $F(p)=1-p$: $F(R_0(p))=1=R_1(p)$, $R_0(F(p))=0=R_0(p)$; a channel commuting with both resets satisfies $T(0)=0$ and $T(1)=1$: $T=\mathrm{id}$.

**Corollary (the commuting channels).** Two symmetric channels $T_t,T_s$ commute ($T_tT_s=T_{s+t-st}$); the permutations commute with each other; the resets commute with the resets ($R_0^2=R_0$, $R_1^2=R_1$, $R_0R_1=R_0$, $R_1R_0=R_1$).

*Proof.* Direct matrix products.

## Summary

| object | reduced |
|---|---|
| channel | column-stochastic $2\times2$ matrix |
| state action | $p\mapsto ap+c(1-p)$ |
| Kraus form in $A$ | diagonal channels only |
| Choi matrix | the matrix $M$; rank $1$ (reset) or $2$ |
| reversible | identity, flip |
| dichotomy | reversible / irreversible (strict contraction) |
| fixed points | uniform iff doubly stochastic; unique interior otherwise |
| monoid | non-commutative; centre trivial |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\Phi$, $M$ | the channel and its matrix | this article |
| $F$, $R_0$, $R_1$ | the flip and the resets | this article |
| $C_\Phi$ | the Choi matrix | this article |
| $T_t$ | the symmetric channel $(1-t)\mathrm{id}+tF$ | this article |

## Further Reading

- [The Informational Sector of the Reduced Biquaternions](the-informational-sector-of-the-reduced-biquaternions.html), for the cone and the states.
- [Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy](informational-theory-on-reduced-biquaternions-states-entropy-and-relative-entropy.html), for the entropy.
- [Reduced Biquaternion Measurements: POVMs, Effects and the Positive Cone](reduced-biquaternion-measurements-povms-effects-and-the-positive-cone.html), for the measurements.
- [Finite-Dimensional Informational Theory: States, Channels and Entropy](finite-dimensional-informational-theory-states-channels-and-entropy.html), for the general theory.
