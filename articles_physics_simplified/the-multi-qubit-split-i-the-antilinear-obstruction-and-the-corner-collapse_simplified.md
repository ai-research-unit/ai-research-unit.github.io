# __The Multi-Qubit Split, I: The Antilinear Obstruction and the Corner Collapse (simplified)__

----> <a href="../articles_physics/the-multi-qubit-split-i-the-antilinear-obstruction-and-the-corner-collapse.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The material/informational split of one factor does not pass to the complex tensor product — the partial star $\sigma_1={}^{*}\otimes\mathrm{id}$ fails to descend through the quotient $\mathbb B\otimes_\mathbb C\mathbb B=(\mathbb B\otimes_{\mathbb R}\mathbb B)/(i\otimes e_t-e_t\otimes i)$ because its image class is $-2i\mathrm I_4$, nonzero — while the total star ${}^{*}\otimes{}^{*}$ does descend, so the $2^{n}$ labelled corners collapse pairwise onto two spaces, the Hermitian and anti-Hermitian parts, distinguished only by the parity of the number of material factors: one bit, and not a $\mathbb Z_2$-grading.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$, real dimension eight, basis $e_t,\vec e_x,\vec e_y,\vec e_z$, central scalar $i$; $^{*}$ Hermitian conjugation, fixing $\mathbb B_\Psi$ and negating $\mathbb B_\Phi$; $\sigma_1={}^{*}\otimes\mathrm{id}$ the partial star on the first factor and $\sigma_{\mathrm{tot}}={}^{*}\otimes{}^{*}$ the total star; $I=(i\otimes e_t-e_t\otimes i)$ the quotient ideal, $i\mathrm I_4$ its image in $M_4(\mathbb C)$; $C_{\Psi\Psi}=\operatorname{span}_{\mathbb R}\{a\otimes b:a,b\in\mathbb B_\Psi\}$ and the three other corners; $k$ the number of material factors; $\sigma_\imath$ the Pauli matrices; $\operatorname{Herm}$ and $\mathrm{anti\text{-}Herm}$ the Hermitian and anti-Hermitian parts.

## The Load-Bearing Ideas

### 1. The quotient and the descent criterion

The complex tensor product has complex dimension sixteen, real dimension thirty-two, and is the real tensor product modulo the relation $i\otimes e_t=e_t\otimes i$ — the relation that makes the two factors share one central scalar. A real-linear map $f$ descends to $A/I$ exactly when $f(I)\subseteq I$; if not, no induced map exists and no choice of representative repairs it, because the failure is a statement about the ideal and not about a particular element.

### 2. The partial star does not descend

On the generator, $\sigma_1(i\otimes e_t-e_t\otimes i)=(-i)\otimes e_t-e_t\otimes i$; modulo $I$ the two terms have the same class, so the class of the image is that of $-2(i\otimes e_t)$, which is $-2i\mathrm I_4$ under the isomorphism with $M_4(\mathbb C)$ — nonzero, so the image does not lie in $I$. In one sentence: the partial star reverses the sign of the central scalar, and the relation defining the quotient identifies two of its values, so a map that flips the scalar cannot preserve it. This is not a failure of the star, which is a perfectly good involution of $\mathbb B$; what it is not is a map of pairs — it acts on one factor and knows nothing about the other, while the quotient has made the factors share the one thing the star wants to reverse. For $n$ factors the same two lines applied in the $j$-th slot kill every partial star $\sigma_j$, so the conclusion is uniform: there is no per-subsystem sector label at any $n\ge2$.

### 3. The total star descends, and labels the whole

$\sigma_{\mathrm{tot}}(i\otimes e_t-e_t\otimes i)=(-i)\otimes e_t-e_t\otimes(-i)=-(i\otimes e_t-e_t\otimes i)\in I$, so the total star descends and induces the canonical involution of $M_4(\mathbb C)$, whose fixed space is $\operatorname{Herm}(M_4(\mathbb C))$ of real dimension sixteen. Of the four involutions built from the two stars — identity, two partials, total — exactly one survives, and it labels the whole and not a part: its two eigenspaces are the Hermitian and anti-Hermitian parts of the joint algebra, the two $*$-sectors of $M_4(\mathbb C)$ itself.

### 4. The corners merge pairwise

The identity $C_{\Psi\Psi}=C_{\Phi\Phi}$ follows because $(i\vec e_\imath)\otimes(i\vec e_\imath)=(i\otimes i)(\vec e_\imath\otimes\vec e_\imath)=-(\vec e_\imath\otimes\vec e_\imath)$, since $i\otimes i$ has class $i^{2}=-1$: the left side is informational in both slots and the right material in both, so each corner contains the other, and each has dimension sixteen. Likewise $C_{\Psi\Phi}=C_{\Phi\Psi}$, because $(\mathrm ia)\otimes b=-(a\otimes\mathrm ib)$, and this common space is the anti-Hermitian part. So $\mathbb B\otimes_\mathbb C\mathbb B=C_+\oplus C_-$ with $C_+=C_{\Psi\Psi}=C_{\Phi\Phi}=\operatorname{Herm}(M_4(\mathbb C))$ and $C_-=C_{\Psi\Phi}=C_{\Phi\Psi}$ its anti-Hermitian part, each of real dimension sixteen. The corners do not fail to extend; they merge, pairwise, and the merging is exact — every two-qubit observable is entirely informational or entirely material, and neither description is preferred because the two describe the same element.

### 5. The parity rule, and why it is not a grading

Each material factor contributes a sign because $x^{*}=-x$ for $x\in\mathbb B_\Phi$, so $(x_1\otimes\cdots\otimes x_n)^{*\otimes n}=(-1)^{k}x_1\otimes\cdots\otimes x_n$ with $k$ the number of material factors; the span of tensors with exactly $k$ material factors is therefore the eigenspace for $(-1)^{k}$, and the $2^{n}$ corners collapse onto two spaces, $\bigoplus_{k\ \mathrm{even}}C_\imath=\operatorname{Herm}(M_{2^{n}}(\mathbb C))$ and $\bigoplus_{k\ \mathrm{odd}}C_\imath=\mathrm{anti\text{-}Herm}(M_{2^{n}}(\mathbb C))$, each of real dimension $4^{n}/2=2^{2n-1}$. The numbers: at $n=2$, four corners give two spaces of real dimension $16$ summing to $32=\dim_{\mathbb R}M_4(\mathbb C)$; at $n=3$, eight corners give two spaces of $64$ summing to $128=\dim_{\mathbb R}M_8(\mathbb C)$. The split could in principle distinguish $2^{n}$ sectors and distinguishes two, so the collapse costs exactly one bit — the parity of the number of material factors, a property of the whole list and not of any member. The parity rule is not a grading: the two spaces are eigenspaces of an antilinear involution and multiplication by $i$ exchanges them, $iC_+=C_-$, so neither is closed under the product, and a $\mathbb Z_2$-grading would require $\mathbb C$-linearity and a product law. The rank check: in the Pauli model the sixteen tensors $\mathrm I\otimes\mathrm I$, $-\sigma_\imath\otimes\mathrm I$, $-\mathrm I\otimes\sigma_\imath$ and $\sigma_\imath\otimes\sigma_\ell$ are linearly independent and span the Hermitian part, and a random-element check confirmed both spans Hermitian to machine precision with agreement on a sample of sixteen independent vectors.

## Five-Sentence Summary

1. The complex tensor product is the real one modulo the relation identifying the two factors' central units.
2. The partial star moves that relation to a nonzero class $-2i\mathrm I_4$, so it does not descend and there is no per-factor label.
3. The total star does descend, and its two eigenspaces are the Hermitian and anti-Hermitian parts of the joint algebra.
4. The four corners merge pairwise, $C_{\Psi\Psi}=C_{\Phi\Phi}$ and $C_{\Psi\Phi}=C_{\Phi\Psi}$, because $i\otimes i$ has class $-1$.
5. What survives is one bit of parity, not a $\mathbb Z_2$-grading, since multiplication by $i$ exchanges the two eigenspaces.

## One-Sentence Version

The split does not survive composition as a per-factor label because the partial star does not descend through the complex quotient, but the total star does, collapsing the $2^{n}$ corners onto the Hermitian and anti-Hermitian parts by parity of material factor count.

## What This Simplification Omits

- The introduction's section map; the proof details of the parity theorem and the corner identity beyond the representative cases; the Bell-basis reading; the discussion of what the notation does and does not assert; the notation table and the further-reading list.

Kept: the claim; the symbol list; the quotient and descent criterion; the obstruction with its class; the total star; the corner merging; and the parity rule with all its dimensions and the rank check.
