# __Informational-Material Theory on Reduced Biquaternions: The Common Setting__

## Introduction

The reduced biquaternion algebra $A=\mathbb B_{\mathrm{red}}=\mathbb C\oplus\mathbb C$ is the commutative two-dimensional complex algebra with basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$, $i^{2}=\vec u_{\mathrm r}^{2}=-1$, $(i\vec u_{\mathrm r})^{2}=1$, and the two idempotents $\Pi_{\mathrm{id},++}=\tfrac12(1+i\vec u_{\mathrm r})$, $\Pi_{\mathrm{id},--}=\tfrac12(1-i\vec u_{\mathrm r})$ (*Reduced Biquaternion Space*). This is the **lead** of the Informational-Material Theory on the reduced biquaternions: it fixes the common setting — the algebra, the involution, the trace, the cone, the state set, the two sectors and the exchange — and lists the series.

**The setting.** $A=\mathbb C\Pi_{\mathrm{id},++}\oplus\mathbb C\Pi_{\mathrm{id},--}$; the informational involution is the **bar** $\overline{\breve Q}=\overline{Q_+}\Pi_{\mathrm{id},++}+\overline{Q_-}\Pi_{\mathrm{id},--}$ (it fixes the idempotents and conjugates the two complex coordinates); the trace is $\tau(\breve Q)=q_++q_-=2\,\mathrm{Sc}(\breve Q)$ with $q_\pm=\operatorname{Re}Q_\pm$; the positive cone is $C_+=\{\breve Q:q_+\ge0,\ q_-\ge0\}$; the state set is the slice $\tau=1$: the segment $\Delta=\{(p_+,p_-):p_\pm\ge0,\ p_++p_-=1\}$.

**The two sectors.** The **informational sector** is the fixed plane $A^{+}=\{\breve Q:\bar{\breve Q}=\breve Q\}=\mathbb R\Pi_{\mathrm{id},++}\oplus\mathbb R\Pi_{\mathrm{id},--}\cong\mathbb R^{2}$; the **material sector** is the anti-fixed plane $A^{-}=iA^{+}=\mathbb R\{i,\vec u_{\mathrm r}\}\cong\mathbb R^{2}$; the **exchange** is the multiplication by $i$, $A^{+}\to A^{-}$, a real-linear isomorphism of square $-1$; $A=A^{+}\oplus A^{-}$.

**The results.**
1. $A$ is a commutative $\mathrm{C}^{*}$-algebra of complex dimension $2$; in the idempotent coordinates it is the coordinatewise product $\mathbb C^{2}$.
2. The bar is a $\mathbb C$-antilinear involutive algebra automorphism; the involution group of the algebra is the Klein four group $\{\mathrm{id},\mathrm{bar},\mathrm{ts},\mathrm{star}\}$; the bar is the involution of the informational side, the star (which swaps the idempotents) is the involution of the sesquilinear form (*The Forms of the Algebra of the Reduced Biquaternions*).
3. $\tau=2\,\mathrm{Sc}=q_++q_-$ is positive: $\tau(\bar{\breve Q}\breve Q)=|Q_+|^{2}+|Q_-|^{2}>0$ for $\breve Q\ne0$.
4. $C_+=\{q_\pm\ge0\}$ is a pointed closed convex cone with interior $\{q_\pm>0\}$ containing $1$; it is the coordinatewise non-negative orthant in the idempotent coordinates, and the light cone $\{q_t\ge|q'_r|\}$ of the plane $A^{+}$.
5. The states are the points of the segment $\Delta$; the pure states are the two endpoints $(1,0)$, $(0,1)$ (the two idempotents); the maximally mixed state is $(\tfrac12,\tfrac12)=\tfrac12$.
6. The informational sector $A^{+}\cong\mathbb R^{2}$ carries the two-outcome **classical** theory: there is no quantum layer (no matrix block $M_n(\mathbb C)$, $n\ge2$).
7. The material sector $A^{-}\cong\mathbb R^{2}$ carries the abelian Lie algebra of dimension $2$ and the trivial adjoint action; the four forms restrict with their signs; $\tau|_{A^{-}}=0$.
8. The series: this lead; the common object (P30); the two sectors and the exchange (P31); the classification of the finite-dimensional cases (P32); the informational theory: states, entropy, relative entropy (P33); the informational sector (P34); the four strata (P35); the channels (P36); the measurements (P37); the registers (P38); the multi-factor registers (P39); the entropy inequalities (P40); the accessible information (P41); thermality (P42); information thermodynamics (P43); large deviations (P44); description length (P45); the codes (P46); the method of types (P47); Shearer (P48); bit accounting (P49); the asymptotic tensor rank (P50); the spectral points (P51); the information protocols (P52); the material theory (P53); its element (P54); the forms (P55); the squaring map (P56); the strata (P57); the congruence group (P58); the derivative (P59); the Fourier transform (P60); the two sectors compared (P61); the forms and norms compared (P62); the spectrum (P63); similarity and congruence (P64); the null cones (P65); what transfers (P66); the sign of the norm (P67); the eight additional articles of the block: the resource theories, the redundancy and the classical record, the decoherence and the pointer states, the reference frames and the relative sectors, the black hole information and the Page curve, the thermodynamics of computation, the metrology and the experimental tests.

**The warning.** The theory is **classical**, not quantum: the algebra is commutative, the cone is the orthant, the states form a segment, the entropy is the binary Shannon entropy; every quantum phenomenon (noncommutation, entanglement, discord, no-cloning) is absent and is replaced by its classical shadow. The star is not the involution of the informational sector: it swaps the idempotents, does not preserve the cone, and $\breve Q\breve Q^{*}$ has trace $2\operatorname{Re}(Q_+\overline{Q_-})$ of either sign.

**The boundaries.** The algebra: *Reduced Biquaternion Space*; the forms: *The Forms of the Algebra of the Reduced Biquaternions*; the planes: *Introduction to the Remarkable Subspaces*; the classical informational theory: *Finite-Dimensional Classical Information Theory*

**Notation.** $\breve Q=Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--}$; $Q_\pm=q_\pm+ip_\pm$; $\bar{\breve Q}=\overline{Q_+}\Pi_{\mathrm{id},++}+\overline{Q_-}\Pi_{\mathrm{id},--}$; $\tau(\breve Q)=q_++q_-$; $C_+=\{q_\pm\ge0\}$; $\Delta$ the state segment; $A^{+}$, $A^{-}$ the two sectors.

## The Algebra and the Coordinates

**Theorem (the coordinatewise form).** In the idempotent coordinates $\breve Q\mapsto(Q_+,Q_-)$, the algebra $A$ is $\mathbb C^{2}$ with the componentwise product.

*Proof.* $\Pi_{\mathrm{id},\pm\pm}$ are orthogonal idempotents with sum $1$ and each $Q_\pm\Pi_{\mathrm{id},\pm\pm}$ has square $Q_\pm^{2}\Pi_{\mathrm{id},\pm\pm}$; the product formula $\breve Q\breve R=Q_+R_+\Pi_{\mathrm{id},++}+Q_-R_-\Pi_{\mathrm{id},--}$.

**Theorem (the bar).** The bar maps $\breve Q$ to $\overline{Q_+}\Pi_{\mathrm{id},++}+\overline{Q_-}\Pi_{\mathrm{id},--}$: it fixes the idempotents, conjugates the two coordinates, is a $\mathbb C$-antilinear involutive algebra automorphism.

*Proof.* The bar fixes $1$ and $i\vec u_{\mathrm r}$, negates $i$ and $\vec u_{\mathrm r}$ (*The Forms of the Algebra of the Reduced Biquaternions*); $\overline{\Pi_{\mathrm{id},\pm\pm}}=\Pi_{\mathrm{id},\pm\pm}$; the coordinate action is the complex conjugation.

**Theorem (the trace relation).** $Q_t=\tfrac12(Q_++Q_-)$ and $Q_r=\tfrac i2(Q_+-Q_-)$; hence $q_++q_-=2\,\operatorname{Re}Q_t=2\,\mathrm{Sc}(\breve Q)$.

*Proof.* $\Pi_{\mathrm{id},\pm\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$; expanding $\breve Q=Q_t+Q_r\vec u_{\mathrm r}$.

## The Trace

**Definition (the trace).** $\tau(\breve Q)=q_++q_-=2\,\mathrm{Sc}(\breve Q)$.

**Theorem (positivity and the C*-property).** $\tau(1)=2$; $\tau(\bar{\breve Q}\breve Q)=|Q_+|^{2}+|Q_-|^{2}$, which is $>0$ for $\breve Q\ne0$ and vanishes only at $0$.

*Proof.* $\bar{\breve Q}\breve Q=|Q_+|^{2}\Pi_{\mathrm{id},++}+|Q_-|^{2}\Pi_{\mathrm{id},--}$, and the trace is the sum of the coordinates; the coordinates of $1$ are $1$, so $\tau(1)=2$.

**Corollary (normalisation).** $\tau(\Pi_{\mathrm{id},++})=\tau(\Pi_{\mathrm{id},--})=1$: each idempotent is a state, and the states are the convex combinations of the two.

*Proof.* $\Pi_{\mathrm{id},++}$ has coordinates $(1,0)$, so $\tau=1$; the same for $\Pi_{\mathrm{id},--}$.

## The Positive Cone and the States

**Definition (the cone).** $C_+=\{\breve Q:\breve Q=\sum_j\bar a_j a_j\}=\{\breve Q:q_+\ge0,\ q_-\ge0\}$.

**Theorem (the cone is the orthant).** $C_+=\{\breve Q:q_+\ge0,\ q_-\ge0\}$: the positive cone of $A$ is the coordinatewise non-negative orthant in the idempotent coordinates; its interior is $\{q_\pm>0\}$; it is pointed ($C_+\cap(-C_+)=\{0\}$), closed, convex, with $1$ interior; it is the cone generated by the two idempotents.

*Proof.* $\bar a a=|a_+|^{2}\Pi_{\mathrm{id},++}+|a_-|^{2}\Pi_{\mathrm{id},--}$ has non-negative real coordinates, and every pair $(q_+,q_-)\ge0$ is $\bar a a$ with $a=\sqrt{q_+}\Pi_{\mathrm{id},++}+\sqrt{q_-}\Pi_{\mathrm{id},--}$; the sums of such elements are the orthant; pointed: $q_\pm\ge0$ and $\le0$ forces $0$.

**Definition (state).** A **state** is $\rho\in C_+$ with $\tau(\rho)=1$; the state set is $\Delta$.

**Theorem (the segment).** $\Delta=\{(p_+,p_-):p_\pm\ge0,\ p_++p_-=1\}$, a closed segment with endpoints $\Pi_{\mathrm{id},++}$ and $\Pi_{\mathrm{id},--}$; every state is $p\Pi_{\mathrm{id},++}+(1-p)\Pi_{\mathrm{id},--}$ with $p\in[0,1]$; the pure states are the endpoints; the maximally mixed state $(\tfrac12,\tfrac12)=\tfrac12$.

*Proof.* $\tau$ is the sum of the two coordinates; the slice of the orthant at sum $1$ is the segment; the segment has two extreme points; $\tfrac12\Pi_{\mathrm{id},++}+\tfrac12\Pi_{\mathrm{id},--}=\tfrac12$.

## The Two Sectors and the Exchange

**Theorem (the sectors).** $A^{+}=\{\breve Q:\bar{\breve Q}=\breve Q\}=\mathbb R\Pi_{\mathrm{id},++}\oplus\mathbb R\Pi_{\mathrm{id},--}=\mathbb R\{1,i\vec u_{\mathrm r}\}$; $A^{-}=iA^{+}=\mathbb R\{i,\vec u_{\mathrm r}\}$; $A=A^{+}\oplus A^{-}$; both are of real dimension $2$ with intersection $\{0\}$.

*Proof.* $\bar{\breve Q}=\breve Q$ iff $\overline{Q_\pm}=Q_\pm$, i.e. $q_\pm$ real: the real span of the idempotents, which is $\mathbb R\{1,i\vec u_{\mathrm r}\}$ (the bar-fixed plane, the Hermitian plane of *Introduction to the Remarkable Subspaces*); $i\cdot\mathbb R\{1,i\vec u_{\mathrm r}\}=\mathbb R\{i,\vec u_{\mathrm r}\}$; the sum is direct: $\breve Q=\breve Q^{+}+i\breve Q'$ with $\breve Q^{+}\in A^{+}$, $\breve Q'\in A^{+}$.

**Theorem (the exchange).** The multiplication by $i$ is a real-linear isomorphism $A^{+}\to A^{-}$ with $J^{2}=-\mathrm{id}$ on $A$; the bar and $J$ anticommute: $\overline{i\breve Q}=-i\bar{\breve Q}$; $\tau(J\breve Q)=0$ for $\breve Q\in A^{+}$, and $\tau$ vanishes identically on $A^{-}$.

*Proof.* $q_\pm$ real gives $iQ_\pm$ purely imaginary, whose real part is $0$; the bar is antilinear.

**Corollary (the real vector space).** $A$ is the realification of $\mathbb C^{2}$: $A^{+}$ is the real part and $A^{-}$ the imaginary part of the complex coordinates; the trace is the real part of the sum of the coordinates.

*Proof.* The decomposition $Q_\pm=q_\pm+ip_\pm$.

## Summary

| object | value |
|---|---|
| algebra | $A=\mathbb C\oplus\mathbb C$ in $\Pi_{\mathrm{id},\pm\pm}$ |
| involution | bar: fixes the idempotents, conjugates $Q_\pm$ |
| trace | $\tau=q_++q_-=2\,\mathrm{Sc}$ |
| cone | $C_+=\{q_+\ge0,\ q_-\ge0\}$ |
| states | segment $\Delta=\{(p_+,p_-):p_\pm\ge0,\ p_++p_-=1\}$ |
| informational sector | $A^{+}=\mathbb R\oplus\mathbb R=\mathbb R\{1,i\vec u_{\mathrm r}\}$ |
| material sector | $A^{-}=iA^{+}=\mathbb R\{i,\vec u_{\mathrm r}\}$ |
| exchange | multiplication by $i$; $J^{2}=-\mathrm{id}$; $\tau|_{A^{-}}=0$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\tau$ | the trace $q_++q_-$ | this article |
| $C_+$ | the positive cone | this article |
| $\Delta$ | the state segment | this article |
| $A^{+},A^{-}$ | the informational and material sectors | this article |
| $\Pi_{\mathrm{id},\pm\pm}$ | the two idempotents | *Reduced Biquaternion Space* |

## Further Reading

- [Reduced Biquaternion Space](reduced-biquaternion-space.html), for the algebra and the idempotents.
- [The Forms of the Algebra of the Reduced Biquaternions](the-forms-of-the-algebra-of-the-reduced-biquaternions.html), for the bar and the four forms.
- [Introduction to the Remarkable Subspaces](introduction-to-the-remarkable-subspaces.html), for the eight planes.
- [Finite-Dimensional Informational Theory: States, Channels and Entropy](finite-dimensional-informational-theory-states-channels-and-entropy.html), for the general informational theory.
