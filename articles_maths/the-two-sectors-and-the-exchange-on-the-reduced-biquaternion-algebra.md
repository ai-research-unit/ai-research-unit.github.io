# __The Two Sectors and the Exchange on the Reduced Biquaternion Algebra__

## Introduction

Under the informational involution (the bar) the reduced biquaternion algebra $A=\mathbb C\oplus\mathbb C$ splits into the fixed plane
$$
A^{+}=\{\breve Q:\bar{\breve Q}=\breve Q\}=\mathbb R\Pi_{\mathrm{id},++}\oplus\mathbb R\Pi_{\mathrm{id},--}\cong\mathbb R^{2}
$$
and the anti-fixed plane $A^{-}=\{\breve Q:\bar{\breve Q}=-\breve Q\}=iA^{+}\cong\mathbb R^{2}$. This article develops the two sectors, the **exchange** between them (the multiplication by $i$), the restriction of the forms and the comparison of the two sectors.

**The results.**
1. **The sectors.** $A^{+}=\{q_\pm\in\mathbb R\}=\mathbb R\{1,i\vec u_{\mathrm r}\}$; $A^{-}=\{q_\pm=0\}=iA^{+}=\mathbb R\{i,\vec u_{\mathrm r}\}$; $A=A^{+}\oplus A^{-}$, $\dim_{\mathbb R}A^{\pm}=2$, $A^{+}\cap A^{-}=\{0\}$; the projections are $P_{\pm}(\breve Q)=\tfrac12(\breve Q\pm\bar{\breve Q})$.
2. **The coordinates.** $\breve Q=(q_++ip_+)\Pi_{\mathrm{id},++}+(q_-+ip_-)\Pi_{\mathrm{id},--}$; on $A^{+}$: $\breve Q=q_t+q'_r\,i\vec u_{\mathrm r}$ with $q_t=\tfrac12(q_++q_-)$, $q'_r=\tfrac12(q_+-q_-)$; on $A^{-}$: $\breve Q=ip'_t+q_r\vec u_{\mathrm r}$ with $p'_t=\tfrac12(p_++p_-)$, $q_r=\tfrac12(p_--p_+)$.
3. **The exchange.** $J$: multiplication by $i$, a real-linear isomorphism $A^{+}\to A^{-}$ with $J^{2}=-\mathrm{id}$; $J(A^{-})=-A^{+}$; the bar and $J$ anticommute, $\overline{i\breve Q}=-i\bar{\breve Q}$.
4. **The trace.** $\tau|_{A^{+}}=q_++q_-=2q_t$, $\tau|_{A^{-}}=0$: the trace vanishes identically on the material sector; no element of $A^{-}$ is a state and $\tau$ is not positive on $A^{-}$.
5. **The forms on $A^{+}$.** $\langle\breve Q\rangle=q_t^{2}+q'_r{}^{2}$ (positive definite), $\langle\breve Q\rangle_{\mathrm{ts}}=q_t^{2}-q'_r{}^{2}$ (Lorentzian), $\langle\breve Q\rangle_{*}=q_t^{2}-q'_r{}^{2}$, $\langle\breve Q\rangle_{\mathrm{ts}*}=q_t^{2}+q'_r{}^{2}$.
6. **The forms on $A^{-}$.** $\langle\breve Q\rangle=-(p'_t)^{2}-q_r^{2}$ (negative definite), $\langle\breve Q\rangle_{\mathrm{ts}}=-(p'_t)^{2}+q_r^{2}$, $\langle\breve Q\rangle_{*}=(p'_t)^{2}-q_r^{2}$, $\langle\breve Q\rangle_{\mathrm{ts}*}=(p'_t)^{2}+q_r^{2}$.
7. **The signs.** The **definite** forms: $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ positive definite on both sectors; $\langle\cdot,\cdot\rangle$ positive definite on $A^{+}$ and negative definite on $A^{-}$. The **indefinite** forms: $\langle\cdot,\cdot\rangle_{\mathrm{ts}}$ and $\langle\cdot,\cdot\rangle_{*}$, Lorentzian on each sector.
8. **The cone in the sector.** $C_+\subset A^{+}$, $C_+\cap A^{-}=\{0\}$; $C_+=\{q_t\ge|q'_r|\}$ is the light cone of the Lorentzian form $\langle\cdot,\cdot\rangle_{\mathrm{ts}}$ in $A^{+}$, with the two idempotent rays as boundary rays.
9. **The exchange and the forms.** $J$ is an isometry of $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$, an anti-isometry of $\langle\cdot,\cdot\rangle$, $\langle\cdot,\cdot\rangle_{\mathrm{ts}}$, $\langle\cdot,\cdot\rangle_{*}$: the signs of the forms change under $J$ exactly for the three indefinite ones? — no: $\langle J\breve Q,J\breve R\rangle_{\mathrm{ts}}=-\langle\breve Q,\breve R\rangle_{\mathrm{ts}}$ while $\langle J\breve Q,J\breve R\rangle_{\mathrm{ts}*}=\langle\breve Q,\breve R\rangle_{\mathrm{ts}*}$.

**The warning.** "Hermitian" and "anti-Hermitian" are read with respect to the **bar**, not the star: the bar-fixed plane is $\mathbb R\{1,i\vec u_{\mathrm r}\}$ and the anti-fixed is $\mathbb R\{i,\vec u_{\mathrm r}\}$. The star preserves $A^{+}$ and exchanges its two coordinates; it is not the exchange of the two sectors.

**The boundaries.** The lead: *Informational-Material Theory on Reduced Biquaternions: The Common Setting*; the common object: *The Common Object on the Reduced Biquaternion Algebra: Space, Star, Forms, Trace and Cone*; the planes: *Introduction to the Remarkable Subspaces*; the material sector: *Material Theory on Reduced Biquaternions: The Material Sector, Forms and Strata*.

**Notation.** $\breve Q=Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--}$, $Q_\pm=q_\pm+ip_\pm$; $A^{+}$, $A^{-}$; $J$ the multiplication by $i$; $P_\pm$ the sector projections; $\tau=q_++q_-$.

## The Sectors

**Theorem (the sector decomposition).** $A^{+}=\{q_\pm\in\mathbb R\}=\mathbb R\{1,i\vec u_{\mathrm r}\}$, $A^{-}=\{q_\pm=0\}=iA^{+}=\mathbb R\{i,\vec u_{\mathrm r}\}$; $A=A^{+}\oplus A^{-}$; both have real dimension $2$ and $A^{+}\cap A^{-}=\{0\}$.

*Proof.* $\breve Q=(q_++ip_+)\Pi_{\mathrm{id},++}+(q_-+ip_-)\Pi_{\mathrm{id},--}=\breve Q^{+}+i\breve Q'$ with $\breve Q^{+}=q_+\Pi_{++}+q_-\Pi_{--}\in A^{+}$ and $\breve Q'\in A^{+}$; $\Pi_{++}+\Pi_{--}=1$ and $\Pi_{++}-\Pi_{--}=i\vec u_{\mathrm r}$; the four real parameters $q_\pm,p_\pm$ are independent.

**Theorem (the coordinate forms of the sectors).** On $A^{+}$: $\breve Q=q_t+q'_r\,i\vec u_{\mathrm r}$ with $q_t=\tfrac12(q_++q_-)$, $q'_r=\tfrac12(q_+-q_-)$; on $A^{-}$: $\breve Q=ip'_t+q_r\vec u_{\mathrm r}$ with $p'_t=\tfrac12(p_++p_-)$, $q_r=\tfrac12(p_--p_+)$.

*Proof.* Expand $\Pi_{\mathrm{id},\pm\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$ and collect.

**Corollary (the projections).** $P_{\pm}(\breve Q)=\tfrac12(\breve Q\pm\bar{\breve Q})$ are the projections onto $A^{\pm}$; $P_{+}+P_{-}=\mathrm{id}$; $P_\pm$ are $\mathbb R$-linear and commute with the algebra structure? — they are projections on the space, not algebra homomorphisms.

*Proof.* $\bar{\breve Q}=\breve Q^{+}-i\breve Q'$ in the decomposition of the theorem.

## The Exchange

**Theorem (the exchange).** The multiplication by $i$ maps $A^{+}$ isomorphically onto $A^{-}$ and $A^{-}$ onto $iA^{-}=-A^{+}$; $J^{2}=-\mathrm{id}$; $J$ is real-linear and bijective; $\bar J=-J\bar{\cdot}$, i.e. the bar and $J$ anticommute.

*Proof.* $i\cdot\mathbb R\{1,i\vec u_{\mathrm r}\}=\mathbb R\{i,\vec u_{\mathrm r}\}$; $i\cdot\mathbb R\{i,\vec u_{\mathrm r}\}=-\mathbb R\{1,i\vec u_{\mathrm r}\}$; $i^{2}=-1$; the bar is $\mathbb C$-antilinear: $\overline{i\breve Q}=-i\bar{\breve Q}$.

**Theorem (the exchange and the trace).** $\tau(J\breve Q)=0$ for every $\breve Q\in A^{+}$; $\tau|_{A^{-}}=0$.

*Proof.* $J\breve Q$ has purely imaginary coordinates, whose real parts vanish.

**Theorem (the exchange and the forms).** For all $X,Y\in A$:
$$
\langle JX,JY\rangle_{\mathrm{ts}*}=\langle X,Y\rangle_{\mathrm{ts}*},\qquad \langle JX,JY\rangle=-\langle X,Y\rangle,\qquad \langle JX,JY\rangle_{\mathrm{ts}}=-\langle X,Y\rangle_{\mathrm{ts}},\qquad \langle JX,JY\rangle_{*}=-\langle X,Y\rangle_{*}.
$$
The sesquilinear forms are Hermitian ($\mathbb C$-linear in the first slot, antilinear in the second), hence $\langle iX,iY\rangle=i\bar i\langle X,Y\rangle=\langle X,Y\rangle$; the bilinear forms satisfy $\langle iX,iY\rangle=i^{2}\langle X,Y\rangle=-\langle X,Y\rangle$.

*Proof.* The polar forms are homogeneous of degree $2$; for the Hermitian forms the scalar $i$ cancels; for the bilinear ones it gives $i^{2}$.

**Corollary (the automorphisms of the sectors).** A real-linear algebra automorphism of $A$ either fixes or swaps the idempotents and conjugates the coefficients: the group is generated by the bar, the ts and the swap, of order $8$; the automorphisms commuting with the bar are the coordinatewise conjugations of the two real coordinates.

*Proof.* An automorphism of $\mathbb C^{2}$ fixing $1$ permutes the idempotents and acts on each coefficient field by the identity or the conjugation (over $\mathbb R$); the count $2\cdot2\cdot2$.

## The Forms on the Sectors

**Theorem (the restriction table on $A^{+}$).** For $\breve Q=q_t+q'_r\,i\vec u_{\mathrm r}$ (so $Q_t=q_t$, $Q_r=iq'_r$):
$$
\langle\breve Q\rangle=q_t^{2}+q'_r{}^{2},\quad \langle\breve Q\rangle_{\mathrm{ts}}=q_t^{2}-q'_r{}^{2},\quad \langle\breve Q\rangle_{*}=q_t^{2}-q'_r{}^{2},\quad \langle\breve Q\rangle_{\mathrm{ts}*}=q_t^{2}+q'_r{}^{2}.
$$

*Proof.* Substitute $Q_t=q_t$, $Q_r=iq'_r$ into $Q_t^{2}-Q_r^{2}$, $Q_t^{2}+Q_r^{2}$, $|Q_t|^{2}-|Q_r|^{2}$, $|Q_t|^{2}+|Q_r|^{2}$.

**Theorem (the restriction table on $A^{-}$).** For $\breve Q=ip'_t+q_r\vec u_{\mathrm r}$ (so $Q_t=ip'_t$, $Q_r=q_r$):
$$
\langle\breve Q\rangle=-(p'_t)^{2}-q_r^{2},\quad \langle\breve Q\rangle_{\mathrm{ts}}=-(p'_t)^{2}+q_r^{2},\quad \langle\breve Q\rangle_{*}=(p'_t)^{2}-q_r^{2},\quad \langle\breve Q\rangle_{\mathrm{ts}*}=(p'_t)^{2}+q_r^{2}.
$$

*Proof.* Substitute $Q_t=ip'_t$, $Q_r=q_r$ into the same four formulas.

**Corollary (the signs).** $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ is positive definite on **both** sectors (it is the Euclidean norm); $\langle\cdot,\cdot\rangle$ is positive definite on $A^{+}$ and **negative definite** on $A^{-}$: the sectors are its positive and negative eigenspaces, and it is the form $\langle\breve Q\rangle$ that is positive exactly on the light cone $\{q_t\ge|q'_r|\}\subset A^{+}$? — $\langle\breve Q\rangle$ is positive definite on $A^{+}$ and the cone is the light cone of $\langle\cdot,\cdot\rangle_{\mathrm{ts}}$; $\langle\cdot,\cdot\rangle_{\mathrm{ts}}$ and $\langle\cdot,\cdot\rangle_{*}$ are Lorentzian on each sector.

*Proof.* The diagonal forms above; the inertia of a diagonal form is the count of the signs.

## The Cone in the Sector

**Theorem (the cone lies in the informational sector).** $C_+\subset A^{+}$ and $C_+\cap A^{-}=\{0\}$; $C_+=\{q_t\ge|q'_r|\}$, the light cone of the Lorentzian form $\langle\cdot,\cdot\rangle_{\mathrm{ts}}=q_t^{2}-q'_r{}^{2}$ in $A^{+}$, with the two idempotent rays as boundary rays.

*Proof.* $C_+=\{q_\pm\ge0\}$; $q_\pm=q_t\pm q'_r$ gives $q_t\ge|q'_r|$; the boundary $q_t=\pm q'_r$ is $\{q_+=0\}$ or $\{q_-=0\}$, the idempotent lines.

**Corollary (no material state).** Since $\tau|_{A^{-}}=0$, every state has zero material component: $\Delta\subset A^{+}$, and every state is a convex combination of the two idempotents; the same holds for the effects.

*Proof.* $\tau(\rho)=1$ with $\rho=q_\pm$ real and $p_\pm=0$: $\rho=p_+\Pi_{++}+p_-\Pi_{--}$, $p_++p_-=1$; for an effect $0\le e\le1$ the imaginary parts vanish coordinatewise.

## Summary

| object | reduced |
|---|---|
| $A^{+}$ | $\mathbb R\oplus\mathbb R=\mathbb R\{1,i\vec u_{\mathrm r}\}$, dim $2$ |
| $A^{-}$ | $iA^{+}=\mathbb R\{i,\vec u_{\mathrm r}\}$, dim $2$ |
| exchange $J$ | multiplication by $i$; $J^{2}=-\mathrm{id}$; $\bar\cdot$ and $J$ anticommute |
| trace on the sectors | $\tau|_{A^{+}}=q_++q_-$; $\tau|_{A^{-}}=0$ |
| cone | $C_+\subset A^{+}=\{q_t\ge|q'_r|\}$; $C_+\cap A^{-}=\{0\}$ |
| states | $\Delta\subset A^{+}$: segment with endpoints $\Pi_{\mathrm{id},\pm\pm}$ |
| forms on $A^{+}$ | $\langle\cdot\rangle$ definite $+$; $\langle\cdot\rangle_{\mathrm{ts}}$, $\langle\cdot\rangle_{*}$ Lorentzian |
| forms on $A^{-}$ | $\langle\cdot\rangle$ definite $-$; $\langle\cdot\rangle_{\mathrm{ts}}$, $\langle\cdot\rangle_{*}$ Lorentzian |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $A^{+},A^{-}$ | the informational and material sectors | this article |
| $J$ | the exchange (multiplication by $i$) | this article |
| $P_\pm$ | the sector projections $\tfrac12(\breve Q\pm\bar{\breve Q})$ | this article |
| $q_\pm,p_\pm$ | real and imaginary parts of $Q_\pm$ | this article |

## Further Reading

- [Informational-Material Theory on Reduced Biquaternions: The Common Setting](informational-material-theory-on-reduced-biquaternions.html), for the lead.
- [The Common Object on the Reduced Biquaternion Algebra: Space, Star, Forms, Trace and Cone](the-common-object-on-the-reduced-biquaternion-algebra-space-star-forms-trace-and-cone.html), for the forms and the cone.
- [The Forms of the Algebra of the Reduced Biquaternions](the-forms-of-the-algebra-of-the-reduced-biquaternions.html), for the four forms.
- [Introduction to the Remarkable Subspaces](introduction-to-the-remarkable-subspaces.html), for the Hermitian and anti-Hermitian planes.
