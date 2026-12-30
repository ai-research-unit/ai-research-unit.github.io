# __The Informational Sector of the Reduced Biquaternions__

## Introduction

The **informational sector** of the reduced biquaternion algebra $A=\mathbb B_{\mathrm{red}}$ is the fixed plane of the informational involution (the bar):
$$
A^{\Psi}=\{\breve Q:\bar{\breve Q}=\breve Q\}=\mathbb R\Pi_{\mathrm{id},++}\oplus\mathbb R\Pi_{\mathrm{id},--}=\mathbb R\oplus\mathbb R.
$$
This article develops the sector: its coordinates, its cone, its trace, its state set, its effects and its relation to the coordinatewise non-negative cone.

**The results.**
1. **The sector.** $A^{\Psi}=\{q_+\Pi_{\mathrm{id},++}+q_-\Pi_{\mathrm{id},--}:q_\pm\in\mathbb R\}$; real dimension $2$; it is the plane $\mathbb R\{1,i\vec u_{\mathrm r}\}$ of *Introduction to the Remarkable Subspaces*.
2. **The coordinates.** $(q_+,q_-)$ the idempotent coordinates; $(q_t,q'_r)$ the real coordinates with $q_t=\tfrac12(q_++q_-)$ (the coefficient of $1$) and $q'_r=\tfrac12(q_+-q_-)$ (the coefficient of $i\vec u_{\mathrm r}$).
3. **The cone.** $C_+=\{q_\pm\ge0\}=\{q_t\ge|q'_r|\}$: the light cone of the Lorentzian form $N=q_+q_-=q_t^{2}-q'_r{}^{2}$; its boundary is the two idempotent rays; its interior $\{q_t>|q'_r|\}$.
4. **The trace.** $\tau=q_++q_-=2q_t$: twice the $1$-coordinate; positive on the cone except at $0$.
5. **The state set.** $\Delta=\{q_\pm\ge0,\ q_++q_-=1\}$: the segment with endpoints the idempotents; the pure states the endpoints; the uniform state $\tfrac12$.
6. **The effects.** $\{e:0\le e_\pm\le1\}$: the unit square in $(q_+,q_-)$; the complement $1-e$; the Born weights $\tau(\rho e)$.
7. **The coordinatewise order.** In the idempotent coordinates the cone **is** the coordinatewise non-negative orthant; in the real coordinates $(q_t,q'_r)$ the coordinatewise orthant $\{q_t\ge0,\ q'_r\ge0\}$ is strictly smaller: the cone is the full light cone, and $C_+\cup(-C_+)$ is the union of the two light cones, not the whole plane.
8. **The Lorentzian geometry.** $N=q_+q_-=q_t^{2}-q'_r{}^{2}$ is the Minkowski quadratic form of the sector: the timelike vectors are the interior of $C_+$ and of $-C_+$, the spacelike are the two lateral cells of the strata, the null are the idempotent rays.
9. **The star on the sector.** The star maps $(q_+,q_-)\mapsto(q_-,q_+)$: it preserves $A^{\Psi}$ and the cone, fixes $q_t$ and negates $q'_r$: the reflection in the timelike axis $q_t$.

**The warning.** The cone is not the coordinatewise cone of the real basis: the coordinatewise order in $(q_t,q'_r)$ would give the quarter-plane $\{q_t\ge0,\ q'_r\ge0\}$, whereas the algebraic cone is the whole wedge $|q'_r|\le q_t$. The star is not the identity on the sector: it is the reflection $(q_t,q'_r)\mapsto(q_t,-q'_r)$ and it preserves the cone.

**The boundaries.** The lead: *Informational-Material Theory on Reduced Biquaternions: The Common Setting*; the common object: *The Common Object on the Reduced Biquaternion Algebra: Space, Star, Forms, Trace and Cone*; the strata: *The Four Strata in the Informational Sector of the Reduced Biquaternions*; the material sector: *Material Theory on Reduced Biquaternions: The Material Sector, Forms and Strata*.

**Notation.** $q_\pm\in\mathbb R$; $q_t=\tfrac12(q_++q_-)$; $q'_r=\tfrac12(q_+-q_-)$; $N=q_+q_-=q_t^{2}-q'_r{}^{2}$; $\tau=q_++q_-=2q_t$.

## The Sector and its Coordinates

**Theorem (the coordinate planes).** $A^{\Psi}=\{q_\pm\in\mathbb R\}=\{q_t+q'_r\,i\vec u_{\mathrm r}\}$; the map $(q_+,q_-)\mapsto(q_t,q'_r)$ is an invertible $\mathbb R$-linear map with matrix $\tfrac12\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ of determinant $-\tfrac12$; the inverse is $q_\pm=q_t\pm q'_r$.

*Proof.* $\Pi_{\mathrm{id},\pm\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$; expanding; the inverse by summing and subtracting.

**Theorem (the form $N$ on the sector).** $N(\breve Q)=Q_+Q_-$ restricted to $A^{\Psi}$ is the real quadratic form $N=q_+q_-=q_t^{2}-q'_r{}^{2}$; it is the restriction of $\langle\breve Q\rangle_{\mathrm{ts}}$: $\langle\breve Q\rangle_{\mathrm{ts}}=N$ on $A^{\Psi}$.

*Proof.* $Q_\pm=q_\pm$ real; $q_t^{2}-q'_r{}^{2}=\tfrac14((q_++q_-)^{2}-(q_+-q_-)^{2})=q_+q_-$; $\langle\breve Q\rangle_{\mathrm{ts}}=Q_t^{2}+Q_r^{2}$ with $Q_t=q_t$, $Q_r=iq'_r$ gives $q_t^{2}-q'_r{}^{2}$.

**Corollary (the other forms on the sector).** $\langle\breve Q\rangle=q_t^{2}+q'_r{}^{2}=\tfrac12(q_+^{2}+q_-^{2})$; $\langle\breve Q\rangle_{*}=q_t^{2}-q'_r{}^{2}=N$; $\langle\breve Q\rangle_{\mathrm{ts}*}=q_t^{2}+q'_r{}^{2}=\tfrac12(q_+^{2}+q_-^{2})$.

*Proof.* The same substitutions into the four diagonal forms.

## The Cone and the Trace

**Theorem (the cone).** $C_+=\{q_\pm\ge0\}=\{q_t\ge|q'_r|\}$; its boundary is the pair of idempotent rays $\mathbb R_{\ge0}\Pi_{\mathrm{id},\pm\pm}$; its interior is $\{q_t>|q'_r|\}$; it is pointed, closed, convex; $\tau\ge0$ on $C_+$ with $\tau=0$ only at $0$.

*Proof.* $q_\pm=q_t\pm q'_r\ge0$ is $q_t\ge|q'_r|$; the boundary cases $q_+=0$ or $q_-=0$; the trace $q_++q_-=2q_t\ge0$.

**Theorem (the trace).** $\tau=2q_t$ is the sum of the coordinates; it is the order unit functional: $\tau\le0$ on $-C_+$, $\tau>0$ on $C_+\setminus\{0\}$; the function $\tau$ is the unique (up to a factor) positive linear functional vanishing on no interior point — the positive linear functionals on $A^{\Psi}$ are $a q_++b q_-$ with $a,b\ge0$; $\tau$ is the one with $a=b=1$.

*Proof.* The dual cone of the orthant is the orthant itself: positive functionals have non-negative coordinate weights.

## The State Set and the Effects

**Theorem (the state set).** $\Delta=\{\rho\in A^{\Psi}:\rho\in C_+,\ \tau(\rho)=1\}=\{(p,1-p):p\in[0,1]\}$; the endpoints are the idempotents; the relative interior is $\{0<p<1\}$.

*Proof.* $\tau=q_++q_-=1$ with $q_\pm\ge0$: the segment.

**Theorem (the effects).** $E=\{e\in C_+:1-e\in C_+\}=\{0\le q_\pm\le1\}$: the unit square in the coordinates $(q_+,q_-)$; its extreme points are $0$, $\Pi_{++}$, $\Pi_{--}$, $1$; the Born weight of the state $\rho(p)$ on the effect $e$ is $\tau(\rho e)=p\,e_++(1-p)e_-$.

*Proof.* $1-e$ has the coordinates $1-q_\pm$; the inequalities are coordinatewise; the product $\rho e$ has the coordinates $p e_\pm$, $(1-p)e_\pm$, whose trace is the displayed sum.

**Corollary (the outcome distribution).** A two-outcome measurement $(e,1-e)$ gives the outcome distribution $\bigl(p e_++(1-p)e_-,\ p(1-e_+)+(1-p)(1-e_-)\bigr)$: a pair of two stochastic linear functions of $p$.

*Proof.* The Born formula on $e$ and on $1-e$; the two weights sum to $\tau(\rho)=1$.

## The Coordinatewise Order

**Theorem (the cone against the coordinatewise cone).** In the idempotent coordinates $(q_+,q_-)$, $C_+$ **is** the coordinatewise non-negative orthant; in the real coordinates $(q_t,q'_r)$, the coordinatewise non-negative orthant is the quarter-plane $\{q_t\ge0,\ q'_r\ge0\}$, strictly inside $C_+=\{q_t\ge|q'_r|\}$; the cone $C_+$ contains vectors with $q'_r<0$ (for instance $\Pi_{\mathrm{id},--}=\tfrac12(1-i\vec u_{\mathrm r})$, of coordinates $q_t=\tfrac12$, $q'_r=-\tfrac12$) and $-C_+$ contains vectors with $q'_r>0$ — $-C_+=\{q_t\le-|q'_r|\}$.

*Proof.* The half-angle of the light cone is $\pi/4$; $\Pi_{--}$ has $q_\pm=(0,1)$, $q_t=\tfrac12$, $q'_r=-\tfrac12$; the description of $-C_+$ by the two inequalities.

**Corollary (the null set).** $N=0$ on $A^{\Psi}$ iff $q_+=0$ or $q_-=0$: the two idempotent lines; these are the boundary rays of $C_+$ and of $-C_+$.

*Proof.* $N=q_+q_-$ real.

## The Lorentzian Geometry

**Theorem (the types of vectors).** In $A^{\Psi}$ with the form $N=q_t^{2}-q'_r{}^{2}$: the **timelike** vectors are $N>0$: the interior of $C_+$ and of $-C_+$; the **spacelike** are $N<0$: the two lateral cells $\{q_+>0,\ q_-<0\}$ and $\{q_+<0,\ q_->0\}$; the **null** are the idempotent rays $q_+=0$ or $q_-=0$.

*Proof.* $N=q_+q_-$ and the sign of a product.

**Theorem (the reflection of the star).** The star acts on $A^{\Psi}$ by $(q_+,q_-)\mapsto(q_-,q_+)$, i.e. $(q_t,q'_r)\mapsto(q_t,-q'_r)$: the reflection in the timelike axis; it preserves $C_+$, $\tau$ and $N$; the bar and the ts act trivially on $A^{\Psi}$.

*Proof.* The star's coordinates $\breve Q^{*}=\bar Q_-\Pi_{++}+\bar Q_+\Pi_{--}$ for real $Q_\pm$ gives the swap; $q_t$ is symmetric and $q'_r$ antisymmetric under the swap.

**Corollary (the two null directions and the symmetry group).** The isometry group of $N$ on $A^{\Psi}$ is $O(1,1)$, of four components; the stabiliser of the cone $C_+$ is its index-two subgroup $O^{+}(1,1)$, generated by the boost $(q_+,q_-)\mapsto(aq_+,a^{-1}q_-)$, $a>0$, and the star-reflection; the discrete subgroup generated by the star-reflection and $-1$ is the Klein four group $\{\mathrm{id},\mathrm{star},-\mathrm{id},-\mathrm{star}\}$, in which $-\mathrm{id}$ and $-\mathrm{star}$ act on $-C_+$.

*Proof.* The Lorentzian plane $O(1,1)$ has four components; the cone-preserving ones are the identity component (the boosts) and the component of the star-reflection; the negatives of the two act on $-C_+$.

## Summary

| object | value |
|---|---|
| sector | $A^{\Psi}=\mathbb R\oplus\mathbb R=\mathbb R\{1,i\vec u_{\mathrm r}\}$ |
| coordinates | $(q_+,q_-)$; $(q_t,q'_r)=(\tfrac{q_++q_-}{2},\tfrac{q_+-q_-}{2})$ |
| cone | $C_+=\{q_\pm\ge0\}=\{q_t\ge|q'_r|\}$; boundary the idempotent rays |
| trace | $\tau=q_++q_-=2q_t\ge0$ on $C_+$ |
| states | $\Delta=\{(p,1-p)\}$ segment |
| effects | unit square $0\le q_\pm\le1$ |
| form $N$ | $N=q_+q_-=q_t^{2}-q'_r{}^{2}$ |
| star | reflection $(q_t,q'_r)\mapsto(q_t,-q'_r)$; preserves $C_+$, $\tau$, $N$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $A^{\Psi}$ | the informational sector | this article |
| $C_+$ | the cone in the sector | this article |
| $N$ | the norm $q_+q_-=q_t^{2}-q'_r{}^{2}$ on the sector | this article |
| $E$ | the effect square | this article |

## Further Reading

- [Informational-Material Theory on Reduced Biquaternions: The Common Setting](informational-material-theory-on-reduced-biquaternions.html), for the lead.
- [The Common Object on the Reduced Biquaternion Algebra: Space, Star, Forms, Trace and Cone](the-common-object-on-the-reduced-biquaternion-algebra-space-star-forms-trace-and-cone.html), for the forms.
- [The Four Strata in the Informational Sector of the Reduced Biquaternions](the-four-strata-in-the-informational-sector-of-the-reduced-biquaternions.html), for the cells.
- [Introduction to the Remarkable Subspaces](introduction-to-the-remarkable-subspaces.html), for the plane $\mathbb R\{1,i\vec u_{\mathrm r}\}$.
