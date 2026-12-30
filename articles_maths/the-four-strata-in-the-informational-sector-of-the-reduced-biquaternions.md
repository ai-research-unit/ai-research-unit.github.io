# __The Four Strata in the Informational Sector of the Reduced Biquaternions__

## Introduction

The informational sector $A^{\Psi}=\mathbb R\Pi_{\mathrm{id},++}\oplus\mathbb R\Pi_{\mathrm{id},--}$ (*The Informational Sector of the Reduced Biquaternions*) is the plane with the coordinates $(q_+,q_-)$. The two axes $q_+=0$, $q_-=0$ (the idempotent lines) cut it into four **cells** $\Sigma_{11},\Sigma_{10},\Sigma_{01},\Sigma_{00}$, according to the signs of $q_+$ and $q_-$. The diagonals $q_+=q_-$ (the $1$-line) and $q_+=-q_-$ (the $i\vec u_{\mathrm r}$-line) subdivide the lateral cells into a future and a past half. This article develops the four strata: dimensions, signs, boundaries, the idempotent rays and the origin.

**The results.**
1. **The cells.** $\Sigma_{\varepsilon_+,\varepsilon_-}=\{q_+: \operatorname{sgn}q_+=\varepsilon_+,\ q_-:\operatorname{sgn}q_-=\varepsilon_-\}$, $\varepsilon_\pm\in\{+,-\}$, written $1$ for $+$ and $0$ for $-$: $\Sigma_{11}$, $\Sigma_{10}$, $\Sigma_{01}$, $\Sigma_{00}$; each is the open quadrant, of dimension $2$, convex, with the origin in its closure.
2. **The signs of the forms.** On every cell: $\langle\breve Q\rangle=\langle\breve Q\rangle_{\mathrm{ts}*}=\tfrac12(q_+^{2}+q_-^{2})>0$; $N=\langle\breve Q\rangle_{\mathrm{ts}}=\langle\breve Q\rangle_{*}=q_+q_-$ has the sign $\varepsilon_+\varepsilon_-$: positive on $\Sigma_{11},\Sigma_{00}$, negative on $\Sigma_{10},\Sigma_{01}$.
3. **The sign of the trace.** $\tau=q_++q_-=2q_t$: positive on $\Sigma_{11}$, negative on $\Sigma_{00}$; on $\Sigma_{10},\Sigma_{01}$ both signs occur, separated by the $i\vec u_{\mathrm r}$-line $q_+=-q_-$.
4. **The strata.** The **timelike** strata $\Sigma_{11}\subset C_+$ (future cone) and $\Sigma_{00}\subset -C_+$ (past cone); the **spacelike** strata $\Sigma_{10}$, $\Sigma_{01}$ (the lateral cells), each with a $\tau>0$ and a $\tau<0$ half.
5. **The cone.** $C_+=\overline{\Sigma_{11}}=\Sigma_{11}\cup\{\text{the two idempotent rays}\}\cup\{0\}$; the cone is the closure of the future timelike stratum.
6. **The boundaries.** The axes $\{q_-=0\}=S_{0\xi}$? — $\{q_-=0\}=\mathbb C\Pi_{\mathrm{id},++}\cap A^{\Psi}$ and $\{q_+=0\}$ are the two idempotent rays; the origin is the vertex; the two diagonals are the lines $q_+=q_-$ ($\tau$-sign line) and $q_+=-q_-$ ($i\vec u_{\mathrm r}$).
7. **The idempotent rays.** The rays $\mathbb R_{\ge0}\Pi_{\mathrm{id},++}=\Sigma_{11}$'s lower boundary and $\mathbb R_{\ge0}\Pi_{\mathrm{id},--}$; the two rays are the extreme rays of $C_+$; the rays $\mathbb R_{\le0}\Pi_{\mathrm{id},\pm\pm}$ generate $-C_+$.
8. **The origin.** $0$ is the vertex: the closure of all four cells; $N(0)=0$; $\tau(0)=0$; $0$ is the unique point where the four strata meet.
9. **The symmetry.** The star acts by the reflection $(q_+,q_-)\mapsto(q_-,q_+)$ and exchanges $\Sigma_{10}\leftrightarrow\Sigma_{01}$; it fixes $\Sigma_{11}$ and $\Sigma_{00}$; $-1$ exchanges $\Sigma_{11}\leftrightarrow\Sigma_{00}$ and $\Sigma_{10}\leftrightarrow\Sigma_{01}$.

**The warning.** The four strata are the cells of the **informational** sector $A^{\Psi}$ and of the sign of the algebraic coordinates; they are not the four strata of the material sector (*The Four Strata of N-Regularity and Radiality in the Material Sector*), which are the cells of the plane $A^{-}$.

**The boundaries.** The informational sector: *The Informational Sector of the Reduced Biquaternions*; the strata of the material sector: *The Four Strata of N-Regularity and Radiality in the Material Sector*; the zero divisors: *Zero Divisors of the Algebra of the Reduced Biquaternions*; the planes: *Introduction to the Remarkable Subspaces*.

**Notation.** $q_\pm\in\mathbb R$; $\varepsilon_\pm\in\{1,0\}$ the signs; $\Sigma_{\varepsilon_+\varepsilon_-}$ the cells; $N=q_+q_-$; $\tau=q_++q_-$; $C_+=\overline{\Sigma_{11}}$.

## The Four Cells

**Definition (the cells).** For $\varepsilon=(\varepsilon_+,\varepsilon_-)\in\{1,0\}^{2}$,
$$
\Sigma_{\varepsilon}=\{\breve Q\in A^{\Psi}:\varepsilon_+=1\Rightarrow q_+>0,\ \varepsilon_+=0\Rightarrow q_+<0,\ \varepsilon_-=1\Rightarrow q_->0,\ \varepsilon_-=0\Rightarrow q_-<0\}.
$$
The **strata** of the sector are the four cells $\Sigma_{11},\Sigma_{10},\Sigma_{01},\Sigma_{00}$, together with their faces.

**Theorem (the cells are the quadrants).** Each $\Sigma_\varepsilon$ is an open convex quadrant of real dimension $2$ with the origin in its closure; the four cells are pairwise disjoint and their union is $A^{\Psi}\setminus(\{q_+=0\}\cup\{q_-=0\})$; the closure of $\Sigma_{11}$ is $C_+$; the closure of $\Sigma_{00}$ is $-C_+$; the closure of $\Sigma_{10}$ is $\{q_+\ge0,\ q_-\le0\}$.

*Proof.* The signs of the two coordinates define the quadrants; the union excludes the axes; $C_+=\{q_\pm\ge0\}$.

**Theorem (the faces).** The boundary faces of the cells are the four rays of the two axes: $\mathbb R_{\ge0}\Pi_{\mathrm{id},++}$, $\mathbb R_{\le0}\Pi_{\mathrm{id},++}$, $\mathbb R_{\ge0}\Pi_{\mathrm{id},--}$, $\mathbb R_{\le0}\Pi_{\mathrm{id},--}$, and the origin; the diagonals $q_+=q_-$ and $q_+=-q_-$ pass through the origin inside the cells $\Sigma_{11}\cup\Sigma_{00}$ and $\Sigma_{10}\cup\Sigma_{01}$ respectively.

*Proof.* The axes are the two idempotent lines; the diagonal $q_+=q_-$ has the points $q_t\ne0$, $q'_r=0$ (the $1$-line) and meets $\Sigma_{11}$ and $\Sigma_{00}$; the anti-diagonal $q_+=-q_-$ is the $i\vec u_{\mathrm r}$-line and meets $\Sigma_{10}$, $\Sigma_{01}$.

## The Signs of the Forms and of the Trace

**Theorem (the signs of the forms).** On $A^{\Psi}$: $\langle\breve Q\rangle=\langle\breve Q\rangle_{\mathrm{ts}*}=\tfrac12(q_+^{2}+q_-^{2})>0$ on every cell; $N=\langle\breve Q\rangle_{\mathrm{ts}}=\langle\breve Q\rangle_{*}=q_+q_-$ takes the sign $\varepsilon_+\varepsilon_-$: positive on $\Sigma_{11}\cup\Sigma_{00}$ (timelike) and negative on $\Sigma_{10}\cup\Sigma_{01}$ (spacelike); $N=0$ on the axes.

*Proof.* The formulas $\langle\breve Q\rangle=q_t^{2}+q'_r{}^{2}$, $\langle\breve Q\rangle_{\mathrm{ts}}=q_t^{2}-q'_r{}^{2}=q_+q_-$ of *The Informational Sector of the Reduced Biquaternions*; the sign of a product of two real numbers according to the signs.

**Theorem (the sign of the trace).** $\tau=q_++q_-=2q_t$ is positive on $\Sigma_{11}$, negative on $\Sigma_{00}$; on $\Sigma_{10}$ the sign of $\tau$ is the sign of $q_+ - |q_-|$: positive on the half $\{q_+>|q_-|\}$, negative on $\{q_+<|q_-|\}$, zero on the $i\vec u_{\mathrm r}$-line; symmetrically on $\Sigma_{01}$.

*Proof.* $\tau=q_++q_-$; on $\Sigma_{10}$, $q_->0$? — $q_->0$ replaced by $q_-<0$: $\tau=q_+-|q_-|$; the zero set $q_+=-q_-$.

**Corollary (the four cells and the two signs).** The sign pair $(\operatorname{sgn}N,\operatorname{sgn}\tau)$ takes the values $(+,+)$ on $\Sigma_{11}$, $(+,-)$ on $\Sigma_{00}$, $(-,\pm)$ on $\Sigma_{10}\cup\Sigma_{01}$: the lateral cells are cut by the $i\vec u_{\mathrm r}$-line into a positive-trace and a negative-trace half.

*Proof.* The two theorems above.

## The Cone and the Idempotent Rays

**Theorem (the cone as the closure of the future stratum).** $C_+=\overline{\Sigma_{11}}=\Sigma_{11}\cup\mathbb R_{\ge0}\Pi_{\mathrm{id},++}\cup\mathbb R_{\ge0}\Pi_{\mathrm{id},--}\cup\{0\}$; the extreme rays of $C_+$ are the two idempotent rays; $C_+\cap(-C_+)=\{0\}$.

*Proof.* $C_+=\{q_\pm\ge0\}$; the boundary is the union of the two rays; the extreme rays are the boundary rays of a convex wedge.

**Theorem (the null directions).** $N=0$ on $A^{\Psi}$ iff the point lies on one of the two idempotent lines; the null lines are the boundary of $C_+$ and of $-C_+$.

*Proof.* $N=q_+q_-=0$ iff $q_+=0$ or $q_-=0$.

**Corollary (the origin).** The origin is the vertex of the four cells; it is the unique point where the closures of the four cells meet; $\tau(0)=N(0)=0$; the origin is the only point where the four strata fail to be smooth.

*Proof.* The closures are the four closed quadrants; the common point is $0$.

## The Symmetries

**Theorem (the star and the negation).** The star acts by $(q_+,q_-)\mapsto(q_-,q_+)$: it fixes $\Sigma_{11}$, $\Sigma_{00}$ and exchanges $\Sigma_{10}\leftrightarrow\Sigma_{01}$; the multiplication by $-1$ maps $\Sigma_{\varepsilon_+,\varepsilon_-}$ to $\Sigma_{1-\varepsilon_+,1-\varepsilon_-}$; the group generated is the Klein four group acting transitively on the two pairs of cells; the bar and the ts act trivially.

*Proof.* The star's coordinate swap and $-1$'s sign change; the group $\{\mathrm{id},\mathrm{star},-\mathrm{id},-\mathrm{star}\}$.

**Theorem (the reflection of the diagonals).** The diagonal $q_+=q_-$ ($1$-line) is fixed by the star; the anti-diagonal $q_+=-q_-$ ($i\vec u_{\mathrm r}$-line) is pointwise fixed by $-\mathrm{star}$; the star exchanges the two halves of $\Sigma_{10}$ and of $\Sigma_{01}$? — it maps the $\tau>0$ half of $\Sigma_{10}$ to the $\tau>0$ half of $\Sigma_{01}$ (the trace is star-invariant).

*Proof.* $\tau$ is the sum of the coordinates, invariant under the swap; the two lines.

## Summary

| cell | $q_+$ | $q_-$ | $N$ | $\tau$ |
|---|---|---|---|---|
| $\Sigma_{11}$ | $>0$ | $>0$ | $>0$ | $>0$ |
| $\Sigma_{10}$ | $>0$ | $<0$ | $<0$ | $\pm$ |
| $\Sigma_{01}$ | $<0$ | $>0$ | $<0$ | $\pm$ |
| $\Sigma_{00}$ | $<0$ | $<0$ | $>0$ | $<0$ |

| face | description |
|---|---|
| two axes | the idempotent rays $q_-=0$, $q_+=0$ |
| $q_+=q_-$ | the $1$-line ($\tau$-positive diagonal) |
| $q_+=-q_-$ | the $i\vec u_{\mathrm r}$-line ($\tau=0$ on the lateral cells) |
| origin | the vertex of the four cells |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\Sigma_{\varepsilon_+\varepsilon_-}$ | the four cells | this article |
| $N=q_+q_-$ | the norm on the sector | *The Informational Sector of the Reduced Biquaternions* |
| $\tau=q_++q_-$ | the trace | this article |

## Further Reading

- [The Informational Sector of the Reduced Biquaternions](the-informational-sector-of-the-reduced-biquaternions.html), for the sector.
- [The Four Strata of N-Regularity and Radiality in the Material Sector](material-theory-four-strata-of-n-regularity-and-radiality.html), for the strata of the material sector.
- [Zero Divisors of the Algebra of the Reduced Biquaternions](zero-divisors-of-the-algebra-of-the-reduced-biquaternions.html), for the idempotent lines.
- [Introduction to the Remarkable Subspaces](introduction-to-the-remarkable-subspaces.html), for the planes.
