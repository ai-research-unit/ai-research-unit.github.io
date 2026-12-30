# __The Remarkable Subspaces and the Analysis of the Reduced Biquaternions__

## Introduction

The reduced biquaternion algebra is $A=\mathbb B_{\mathrm{red}}$ with basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$, where $i^{2}=-1$, $\vec u_{\mathrm r}^{2}=-1$, $(i\vec u_{\mathrm r})^{2}=1$, and the scalar $i$ is central. The eight **remarkable planes** of $A$ (*Introduction to the Remarkable Subspaces*) are the fixed and anti-fixed spaces of the three involutions (bar, tessarine sign, star) together with the two idempotent lines. On the algebra the reduced Cauchy–Riemann operator is
$$
\bar\partial=\Pi_{\mathrm{id},++}\,\partial/\partial\bar Q_+ + \Pi_{\mathrm{id},--}\,\partial/\partial\bar Q_-,\qquad
\Delta=8\Big(\partial^{2}/\partial Q_+\partial\bar Q_+ + \partial^{2}/\partial Q_-\partial\bar Q_-\Big),
$$
with $Q_+=Q_t-iQ_r$, $Q_-=Q_t+iQ_r$ the idempotent coordinates (*Reduced Biquaternion Regular Functions*). This article **restricts the analysis to each of the eight planes**: the shape of the CR system and of the Laplacian on each plane, the three types that occur, and the characteristic sets.

**The results.**
1. **The coordinate table.** Writing $\breve Q=q_t+q'_t i+q_r\vec u_{\mathrm r}+q'_r i\vec u_{\mathrm r}$ and $Q_\pm$ as above: on the eight planes the pairs $(Q_+,Q_-)$ are as in the table of §*The Eight Planes*; the restriction $Q_\pm|_L$ is either a real-linear isomorphism $L\to\mathbb C$ or has rank $1$ or $0$ (a real line, an imaginary line or the point $0$).
2. **The three types.** Every remarkable plane is of one of three types: **(E)** both $Q_+$ and $Q_-$ are isomorphisms (the four complex planes); **(D)** both have rank $1$ with real or imaginary image (the two split planes); **(I)** one is an isomorphism and the other vanishes identically (the two idempotent lines).
3. **The Laplacian.** On every one of the eight planes the restriction of $\Delta$ to functions of the plane is the ordinary two-dimensional Laplacian of that plane, up to a positive constant; in particular the restriction of $\Delta$ is always elliptic and never degenerate.
4. **Type (E): the ordinary Cauchy–Riemann equation.** On a plane of type (E) the two operators $\partial_{Q_+}$, $\partial_{Q_-}$ restrict to the ordinary complex Wirtinger derivatives in the plane; the CR system reduces to the single ordinary complex equation $\partial_{\bar\zeta}g=0$; the regular functions are the holomorphic functions of the plane coordinate, and they are harmonic.
5. **The coincidences.** On $\mathbb C=\mathbb R\{1,i\}$ one has $Q_-=Q_+$; on $\mathbb C\vec u_{\mathrm r}$ one has $Q_-=-Q_+$; on the Hermitian plane $\mathbb R\{1,\vec u_{\mathrm r}\}$ one has $Q_-=\overline{Q_+}$; on the anti-Hermitian plane $\mathbb R\{i,i\vec u_{\mathrm r}\}$ one has $Q_-=-\overline{Q_+}$. In the first two cases the two idempotent equations are **identical**; in the last two they are **conjugate**.
6. **Type (D): the split-complex analysis.** On the split plane $\mathbb R\{1,i\vec u_{\mathrm r}\}\cong\mathbb R[t]/(t^{2}-1)$ (and on its $i$-multiple $\mathbb R\{i,\vec u_{\mathrm r}\}$) both $Q_\pm$ are real: the CR system becomes the pair of **real transport equations** $(\partial_{q_t}-\partial_{q'_r})g_1=0$, $(\partial_{q_t}+\partial_{q'_r})g_1=0$; its solutions are the functions of one real variable, $g_1=\phi(Q_+)$; the characteristic set is the pair of characteristic lines $\xi_t=\pm\xi_r$; a solution of the degenerate system is harmonic only when affine.
7. **Type (I): the two complex analyses on the idempotent lines.** On $\mathbb C\Pi_{\mathrm{id},++}$ one has $Q_-=0$ identically and $Q_+=\lambda$ (the coordinate on the line); the CR system reduces to the **single ordinary complex equation** $\partial_{\bar\lambda}g_1=0$: the analysis of the line is the ordinary complex analysis, and the regular functions are $g_1(\lambda)\Pi_{\mathrm{id},++}+c\,\Pi_{\mathrm{id},--}$ with $g_1$ holomorphic and $c$ constant. On $\mathbb C\Pi_{\mathrm{id},--}$ the same with the roles exchanged.
8. **The characteristic sets.** On the type (E) planes the characteristic set is empty (elliptic system); on the type (D) planes it is two lines in the cotangent space (the two characteristic families); on the type (I) lines it is empty for the surviving equation and the whole cotangent space for the vanishing equation (the degenerate component of the characteristic set of the full algebra), the full characteristic set of the algebra being the union of the two planes $\zeta_{a}+\zeta_{b}=0$, $\zeta_{a'}+\zeta_{b'}=0$ and $\zeta_{a}-\zeta_{b}=0$, $\zeta_{a'}-\zeta_{b'}=0$.
9. **The comparison of the eight analyses.** Four complex analyses (the four type (E) planes), two degenerate systems (the split planes), two **one-dimensional complex analyses** (the idempotent lines); the count of the planes of each type is $4+2+2=8$.
10. **The incidence with the strata and the zero divisors.** The idempotent lines are the $N$-null set (the zero-divisor set); the split planes are the $N$-indefinite planes, the type (E) complex planes are the $N$-definite planes; the restriction of the analysis to the $N$-null set is the type (I) analysis.

**The warning.** The restriction of $\bar\partial$ to a plane is **not** the intrinsic Cauchy–Riemann operator of the plane in general: it is the pull-back of the ambient operator, and on the degenerate planes it is a system of real equations; the "analysis on the plane" is the analysis of that pull-back, not an algebra-valued analysis of a smaller algebra (except on the planes that are subalgebras).

**The boundaries.** The algebra: *Reduced Biquaternion Space*; the planes: *Introduction to the Remarkable Subspaces*, *Comparison of the Remarkable Subspaces*; the CR operator: *Reduced Biquaternion Regular Functions*; the strata: *Radial and Non-Radial Splits in the Reduced Biquaternion Algebra*; the polar decomposition on the planes: *The Polar Decomposition and the Remarkable Subspaces of the Reduced Biquaternion Algebra*.

**Notation.** $\breve Q=q_t+q'_t i+q_r\vec u_{\mathrm r}+q'_r i\vec u_{\mathrm r}$; $Q_t=q_t+iq'_t$, $Q_r=q_r+iq'_r$; $Q_\pm=Q_t\mp iQ_r$; $\Pi_{\mathrm{id},\pm\pm}$ the idempotents; $\Pi_{\mathrm{id},++}=\tfrac12(1+i\vec u_{\mathrm r})$, $\Pi_{\mathrm{id},--}=\tfrac12(1-i\vec u_{\mathrm r})$; $\bar\partial$ the reduced Cauchy–Riemann operator; $\Delta$ the Laplacian; $L$ a remarkable plane; $\zeta$ the complex plane coordinate on a type (E) plane.

## The Eight Planes

**Definition (the eight planes).** The eight remarkable planes are:
$$
\begin{aligned}
&\mathbb C=\mathbb R\{1,i\}, &&\mathbb C\vec u_{\mathrm r}=\mathbb R\{\vec u_{\mathrm r},i\vec u_{\mathrm r}\},\\
&\mathbb R\{1,i\vec u_{\mathrm r}\} \ (\text{the real subalgebra, bar-fixed}), && \mathbb R\{i,\vec u_{\mathrm r}\}\ (\text{bar-anti-fixed}),\\
&\mathbb R\{1,\vec u_{\mathrm r}\}\ (\text{Hermitian, star-fixed}), && \mathbb R\{i,i\vec u_{\mathrm r}\}\ (\text{anti-Hermitian}),\\
&\mathbb C\Pi_{\mathrm{id},++}, && \mathbb C\Pi_{\mathrm{id},--}\ (\text{the idempotent lines}).
\end{aligned}
$$
The first six are the fixed and anti-fixed planes of the three involutions; the last two are the eigenlines of the multiplication by $i\vec u_{\mathrm r}$.

**Theorem (the coordinate table).** On each plane the idempotent coordinates $(Q_+,Q_-)$ are given by the following table, where $a,b$ are the real coordinates of the plane and $(Q_+,Q_-)$ are the corresponding values:

| plane | parametrisation | $Q_+$ | $Q_-$ | type |
|---|---|---|---|---|
| $\mathbb R\{1,i\}$ | $a+bi$ | $a+bi$ | $a+bi$ | E |
| $\mathbb C\vec u_{\mathrm r}$ | $a\vec u_{\mathrm r}+bi\vec u_{\mathrm r}$ | $b-ia$ | $-b+ia$ | E |
| $\mathbb R\{1,\vec u_{\mathrm r}\}$ | $a+b\vec u_{\mathrm r}$ | $a+ib$ | $a-ib$ | E |
| $\mathbb R\{i,i\vec u_{\mathrm r}\}$ | $ai+bi\vec u_{\mathrm r}$ | $b+ia$ | $-b+ia$ | E |
| $\mathbb R\{1,i\vec u_{\mathrm r}\}$ | $a+b\,i\vec u_{\mathrm r}$ | $a+b$ | $a-b$ | D |
| $\mathbb R\{i,\vec u_{\mathrm r}\}$ | $ai+b\vec u_{\mathrm r}$ | $i(b-a)$ | $i(a+b)$ | D |
| $\mathbb C\Pi_{\mathrm{id},++}$ | $\lambda\Pi_{\mathrm{id},++}$, $\lambda\in\mathbb C$ | $\lambda$ | $0$ | I |
| $\mathbb C\Pi_{\mathrm{id},--}$ | $\lambda\Pi_{\mathrm{id},--}$, $\lambda\in\mathbb C$ | $0$ | $\lambda$ | I |

*Proof.* $Q_+=Q_t-iQ_r$, $Q_-=Q_t+iQ_r$ with $Q_t=q_t+iq'_t$, $Q_r=q_r+iq'_r$ and the four coordinates read on the basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$. On $\mathbb R\{1,i\}$: $q_r=q'_r=0$, so $Q_t=Q_t$ and $Q_\pm=Q_t=a+bi$. On $\mathbb C\vec u_{\mathrm r}$: $q_t=q'_t=0$, $Q_r=a+bi$, $Q_+=-iQ_r=b-ia$, $Q_-=iQ_r=-b+ia$. On $\mathbb R\{1,\vec u_{\mathrm r}\}$: $q'_t=q'_r=0$, $Q_t=a$, $Q_r=b$, $Q_\pm=a\mp ib$. On $\mathbb R\{i,i\vec u_{\mathrm r}\}$: $q_t=q_r=0$, $Q_t=ia$, $Q_r=ib$, $Q_+=-i(ib)+ia=b+ia$, $Q_-=ia+i(ib)=-b+ia$. On $\mathbb R\{1,i\vec u_{\mathrm r}\}$: $Q_r=b\,i$, $Q_+=a-i(ib)=a+b$, $Q_-=a+i(ib)=a-b$. On $\mathbb R\{i,\vec u_{\mathrm r}\}$: $Q_t=ia$, $Q_r=b$, $Q_+=ia-ib=i(a-b)$, $Q_-=i(a+b)$. On the idempotent line: $\breve Q=\lambda\Pi_{\mathrm{id},++}=\tfrac\lambda2(1+i\vec u_{\mathrm r})$, so $Q_t=\lambda/2$, $Q_r=i\lambda/2$, $Q_+=\lambda/2-i(i\lambda/2)=\lambda$, $Q_-=\lambda/2+i(i\lambda/2)=0$; the exchange $\Pi_{++}\leftrightarrow\Pi_{--}$ gives the last row.

**Corollary (the type is a rank condition).** The type of a plane is read on the two real-linear maps $Q_\pm|_L$: type (E) both are bijections onto $\mathbb C$; type (D) both have rank $1$ with image a real or imaginary line; type (I) one is a bijection and the other vanishes.

*Proof.* From the table: a bijection gives $\mathbb C$ (rank $2$ over $\mathbb R$), a real or imaginary line (rank $1$), a point (rank $0$).

## The Laplacian on the Planes

**Theorem (the restriction of the Laplacian).** Let $L$ be a remarkable plane and $f$ a function depending only on the coordinates of $L$. Then
$$
\Delta\big|_L=\partial^{2}_{a}+\partial^{2}_{b}
$$
in the coordinates $a,b$ of the plane (i.e. the restriction of $\Delta$ is the ordinary two-dimensional Laplacian of the plane), for all the eight planes.

*Proof.* $\Delta=\partial^2_{q_t}+\partial^2_{q'_t}+\partial^2_{q_r}+\partial^2_{q'_r}$; on a plane two of the four coordinates are held at zero and the other two are $a,b$; the Laplacian is the sum of the four squares of the partial derivatives, so the restriction is the sum of the two squares $\partial_a^2+\partial_b^2$.

**Corollary (ellipticity).** The restriction $\Delta|_L$ is elliptic on every remarkable plane; no remarkable plane is characteristic for the Laplacian.

*Proof.* The principal symbol of $\partial_a^2+\partial_b^2$ is $\xi_a^2+\xi_b^2$, which vanishes for real covectors only at $\xi=0$.

**Corollary (the factorization on the planes).** On every plane one has $\Delta|_L=8\big(\partial_{Q_+}\partial_{\bar Q_+}+\partial_{Q_-}\partial_{\bar Q_-}\big)$ read through the table; on the type (E) planes this is $4\partial_{\zeta}\partial_{\bar\zeta}$ in the plane coordinate $\zeta$ up to a positive constant; on the type (I) lines it is $8\partial_\lambda\partial_{\bar\lambda}$; on the type (D) planes it is $4(\partial_{Q_+}\partial_{\bar Q_+})$ with $Q_+$ real, i.e. $4\partial_{Q_+}^{2}$ on functions of $Q_+$ alone.

*Proof.* The factorization theorem of *Reduced Biquaternion Regular Functions* restricted to the plane, using the table for the values of $Q_\pm$.

## Type (E): the Four Complex Planes

**Theorem (the ordinary Cauchy–Riemann equation).** Let $L$ be a plane of type (E), with plane coordinate $\zeta$ such that $Q_+|_L=\zeta$ (or $\zeta$ times a unimodular constant) and $Q_-|_L$ is $\zeta$, $-\zeta$, $\bar\zeta$ or $-\bar\zeta$. Then the restriction of $\bar\partial$ to functions $f=g_1(Q_+)\Pi_{\mathrm{id},++}+g_2(Q_-)\Pi_{\mathrm{id},--}$ of the plane is the pair of equations
$$
\partial_{\bar\zeta}g_1=0,\qquad \partial_{\bar\zeta}g_2=0\ (\text{for } Q_-=\pm\zeta),\qquad
\partial_\zeta g_2=0\ (\text{for } Q_-=\pm\bar\zeta),
$$
i.e. an **elliptic** system equivalent to the ordinary complex CR equation, with the solutions the holomorphic functions of $\zeta$.

*Proof.* By the table $Q_+$ and $Q_-$ are each $\zeta$, $-\zeta$, $\bar\zeta$ or $-\bar\zeta$; the ordinary Wirtinger rules give $\partial_{\bar Q_\pm}=\pm\partial_{\bar\zeta}$ for $Q_\pm=\pm\zeta$ (the same equation) and $\partial_{\bar Q_\pm}=\pm\partial_\zeta$ for $Q_\pm=\pm\bar\zeta$ (the antiholomorphic equation).

**Corollary (the four complex planes and the coincidences).** On $\mathbb R\{1,i\}$: $Q_-=Q_+$; on $\mathbb C\vec u_{\mathrm r}$: $Q_-=-Q_+$; on $\mathbb R\{1,\vec u_{\mathrm r}\}$: $Q_-=\overline{Q_+}$; on $\mathbb R\{i,i\vec u_{\mathrm r}\}$: $Q_-=-\overline{Q_+}$. In the first two planes the two idempotent equations are **identical** (both say $\partial_{\bar\zeta}(\cdot)=0$); in the last two they are **conjugate** (the two holomorphic/antiholomorphic readings), and the regular function on the plane is determined by a single holomorphic function of $\zeta$.

*Proof.* The table: the four rows of type (E) give the four relations; the equation $\partial_{\bar Q_\pm}g=0$ in the four cases: for $Q_-=Q_+$: the same equation twice; for $Q_-=-Q_+$: $\partial_{\overline{-\zeta}}=\partial_{-\bar\zeta}$ up to sign, again the same equation; for $Q_-=\bar\zeta$: $\partial_{\bar Q_-}=\partial_{\zeta}$, so the second equation is the first for the conjugate function; for $Q_-=-\bar\zeta$: the same.

**Theorem (harmonicity on the type (E) planes).** On a type (E) plane a regular function is harmonic for $\Delta|_L$, and conversely every harmonic function of the plane is the sum of a holomorphic and an antiholomorphic function (the representation $f=g_1(\zeta)\Pi_{\mathrm{id},++}+g_2(\bar\zeta)\Pi_{\mathrm{id},--}$).

*Proof.* $\Delta|_L=4\partial_\zeta\partial_{\bar\zeta}$ on the plane (up to a positive constant) and $\partial_{\bar\zeta}g_1=0$ gives $\Delta g_1=0$; conversely a harmonic function is the sum of a holomorphic and an antiholomorphic part, which is the general solution of the CR system on the plane.

## Type (D): the Split Planes

**Theorem (the split-complex analysis).** Let $L=\mathbb R\{1,i\vec u_{\mathrm r}\}$ with coordinates $\breve Q=a+b\,i\vec u_{\mathrm r}$; then $Q_+=a+b$, $Q_-=a-b$, and the CR system restricts to the two **real transport equations**
$$
(\partial_{a}-\partial_{b})g_1=0,\qquad (\partial_{a}+\partial_{b})g_2=0 :
$$
the solutions are $g_1=\phi(a+b)=\phi(Q_+)$ and $g_2=\psi(a-b)=\psi(Q_-)$, i.e. the functions of the two characteristic variables; the system is **hyperbolic** with the characteristic lines $da+db=0$ and $da-db=0$.

*Proof.* $\partial_{Q_+}=\tfrac12(\partial_{Q_t}+i\partial_{Q_r})$ with $Q_t=a$, $Q_r=b\,i$: $\partial_{Q_r}=-i\partial_b$, so $\partial_{Q_+}=\tfrac12(\partial_a+i(-i\partial_b))=\tfrac12(\partial_a+\partial_b)$ and $\partial_{\bar Q_+}=\tfrac12(\partial_a-\partial_b)$; the equation $\partial_{\bar Q_+}g_1=0$ is $(\partial_a-\partial_b)g_1=0$, whose solutions are $\phi(a+b)$; the equation $\partial_{\bar Q_-}g_2=0$ with $Q_-=a-b$ gives $(\partial_a+\partial_b)g_2=0$ and $g_2=\psi(a-b)$.

**Corollary (the characteristic set of the split plane).** The principal symbol of the restricted system vanishes on the two lines $\xi_a-\xi_b=0$ and $\xi_a+\xi_b=0$ in the cotangent space of the plane.

*Proof.* The symbols of $\partial_a-\partial_b$ and $\partial_a+\partial_b$ are $\xi_a-\xi_b$ and $\xi_a+\xi_b$.

**Theorem (harmonicity of the split solutions).** A solution $f=\phi(a+b)\Pi_{\mathrm{id},++}+\psi(a-b)\Pi_{\mathrm{id},--}$ of the split system satisfies $\Delta|_Lf=2(\phi''\Pi_{\mathrm{id},++}+\psi''\Pi_{\mathrm{id},--})$; hence $f$ is harmonic iff $\phi$ and $\psi$ are affine.

*Proof.* $\Delta|_L=\partial_a^2+\partial_b^2$; $\partial_a^2\phi(a+b)=\phi''$, $\partial_b^2\phi(a+b)=\phi''$, so $\Delta\phi=2\phi''$; the same for $\psi$.

**Theorem (the $i$-multiple plane).** On $\mathbb R\{i,\vec u_{\mathrm r}\}$ with $\breve Q=ai+b\vec u_{\mathrm r}$: $Q_+=i(a-b)$, $Q_-=i(a+b)$; the restricted system is the pair of real transport equations $(\partial_a+\partial_b)g_1=0$, $(\partial_a-\partial_b)g_2=0$, with the characteristic variables $a-b$ and $a+b$; the type is again (D).

*Proof.* From the table $Q_+=i(a-b)$, $Q_-=i(a+b)$; $Q_t=ia$ gives $\partial_{Q_t}=-i\partial_a$ and $Q_r=b$ gives $\partial_{Q_r}=\partial_b$; hence $\partial_{\bar Q_+}=\tfrac12(-i\partial_a-i\partial_b)$ and $\partial_{\bar Q_-}=\tfrac12(-i\partial_a+i\partial_b)$, which vanish on functions of $a-b$ and of $a+b$ respectively.

*Proof.* From the table $Q_+=i(a-b)$, $Q_-=i(a+b)$; $\partial_{Q_t}=-i\partial_a$ (since $Q_t=ia$), $\partial_{Q_r}=\partial_b$: $\partial_{\bar Q_+}=\tfrac12(-i\partial_a-i\partial_b)$ and $\partial_{\bar Q_-}=\tfrac12(-i\partial_a+i\partial_b)$, i.e. the transport equations in the variables $a\mp b$.

## Type (I): the Two Complex Analyses on the Idempotent Lines

**Theorem (the analysis on $\mathbb C\Pi_{\mathrm{id},++}$).** On the line $L=\mathbb C\Pi_{\mathrm{id},++}$ with $\breve Q=\lambda\Pi_{\mathrm{id},++}$, $\lambda\in\mathbb C$: $Q_+=\lambda$ and $Q_-=0$ identically. The CR system restricts to the **single** ordinary complex equation
$$
\partial_{\bar\lambda}g_1=0,
$$
while the equation for $g_2$ is $\partial_{\bar Q_-}g_2=0$ with $Q_-=0$ identically, i.e. is satisfied by every function of the plane; hence the regular functions on the line are
$$
f=g_1(\lambda)\,\Pi_{\mathrm{id},++}+c\,\Pi_{\mathrm{id},--},\qquad g_1\ \text{holomorphic in}\ \lambda,\ c\in\mathbb C .
$$

*Proof.* The table (last rows): $Q_+=\lambda$, $Q_-=0$; the operator $\partial_{\bar Q_-}$ with $Q_-=0$ acts on functions of $\lambda$: a function $g_2$ of the plane has $g_2=g_2(Q_-)=g_2(0)=c$ constant, and its derivative vanishes; the equation for $g_1$ is the ordinary complex one in $\lambda$.

**Corollary (the two complex analyses).** The two idempotent lines carry **two** ordinary complex analyses, one per line: on $\mathbb C\Pi_{\mathrm{id},++}$ the variable is $Q_+=\lambda$, on $\mathbb C\Pi_{\mathrm{id},--}$ the variable is $Q_-=\lambda$; they are the two complex analyses of the algebra, and they are the restriction of the idempotent decomposition $f=g_1(Q_+)\Pi_{++}+g_2(Q_-)\Pi_{--}$ to the $N$-null set.

*Proof.* The table; the idempotent lines are the $N$-null set (the zero-divisor set), on which one of the two coordinates vanishes.

**Theorem (harmonicity on the idempotent line).** On $\mathbb C\Pi_{\mathrm{id},++}$ the Laplacian restricts to $\Delta|_L=8\partial_\lambda\partial_{\bar\lambda}$ and every regular function is harmonic.

*Proof.* On the line the coordinate $Q_-$ is identically zero, so the second term of $\Delta=8(\partial_{Q_+}\partial_{\bar Q_+}+\partial_{Q_-}\partial_{\bar Q_-})$ acts on the constant term $c$ and gives $0$; the remaining term is $\partial_\lambda\partial_{\bar\lambda}$, which annihilates the holomorphic $g_1$.

**Theorem (the null set and the type).** The union $\mathbb C\Pi_{\mathrm{id},++}\cup\mathbb C\Pi_{\mathrm{id},--}$ is the $N$-null set $\{N(\breve Q)=0\}$; the type of a plane is invariant under the three involutions (which permute the eight planes), and the involutions exchange the two idempotent lines (tessarine sign and star) or fix them (bar).

*Proof.* $Q_+Q_-=(Q_t-iQ_r)(Q_t+iQ_r)=Q_t^2+Q_r^2=N$; the null set is $\{Q_+Q_-=0\}=\{Q_+=0\}\cup\{Q_-=0\}$; the remark on the involutions is *Introduction to the Remarkable Subspaces*.

## The Characteristic Sets

**Theorem (the characteristic sets of the eight analyses).** For the restricted system on a remarkable plane:
- type (E): the characteristic set is **empty** (elliptic system);
- type (D): the characteristic set is the two lines $\xi_a=\pm\xi_b$, i.e. the pair of characteristic covectors of the two transport equations;
- type (I): the characteristic set is **empty** for the equation $\partial_{\bar\lambda}g_1=0$ (it is the ordinary complex CR equation), and the **whole cotangent space** for the equation of the vanishing coordinate (which is trivially satisfied).

*Proof.* The symbols: on (E), the ordinary complex CR symbol $\tfrac12(\xi_a+i\xi_b)$ vanishes only at $\xi=0$; on (D), the symbols $\xi_a\mp\xi_b$; on (I), the symbol of $\partial_{\bar\lambda}$ is $\tfrac12(\xi_\alpha+i\xi_\beta)$ (non-zero off the origin) and the symbol of the vanishing equation is $0$.

**Corollary (the characteristic set of the full algebra).** The characteristic set of the reduced Cauchy–Riemann operator $\bar\partial$ on $A$ is the union of the two planes of covectors $\zeta_a+\zeta_b=0$, $\zeta_{a'}+\zeta_{b'}=0$ and $\zeta_a-\zeta_b=0$, $\zeta_{a'}-\zeta_{b'}=0$; its intersection with the cotangent space of each of the eight planes is the characteristic set of the restricted analysis computed above.

*Proof.* The symbol of $\bar\partial$ is the product of the two symbols of $\partial_{\bar Q_+}$ and $\partial_{\bar Q_-}$ (the idempotents being the eigen-coordinates); the zero set of the product is the union of the two planes; restricting the covectors to the cotangent space of a plane gives the intersections, which are the sets above.

**Corollary (the count).** The eight analyses: $4$ elliptic-type complex analyses (the type (E) planes), $2$ hyperbolic degenerate systems (the split planes), $2$ one-dimensional complex analyses (the idempotent lines); $4+2+2=8$.

*Proof.* The table of types.

## Summary

| plane | $Q_+$ | $Q_-$ | type | restriction of the CR system | characteristic set |
|---|---|---|---|---|---|
| $\mathbb R\{1,i\}$ | $\zeta$ | $\zeta$ | E | $\partial_{\bar\zeta}g=0$ | empty |
| $\mathbb C\vec u_{\mathrm r}$ | $\zeta$ | $-\zeta$ | E | $\partial_{\bar\zeta}g=0$ | empty |
| $\mathbb R\{1,\vec u_{\mathrm r}\}$ | $\zeta$ | $\bar\zeta$ | E | $\partial_{\bar\zeta}g=0$ | empty |
| $\mathbb R\{i,i\vec u_{\mathrm r}\}$ | $\zeta$ | $-\bar\zeta$ | E | $\partial_{\bar\zeta}g=0$ | empty |
| $\mathbb R\{1,i\vec u_{\mathrm r}\}$ | $a+b$ | $a-b$ | D | $(\partial_a\mp\partial_b)g=0$ | $\xi_a=\pm\xi_b$ |
| $\mathbb R\{i,\vec u_{\mathrm r}\}$ | $i(a-b)$ | $i(a+b)$ | D | transport | $\xi_a=\pm\xi_b$ |
| $\mathbb C\Pi_{\mathrm{id},++}$ | $\lambda$ | $0$ | I | $\partial_{\bar\lambda}g_1=0$ | empty / all |
| $\mathbb C\Pi_{\mathrm{id},--}$ | $0$ | $\lambda$ | I | $\partial_{\bar\lambda}g_2=0$ | empty / all |

| object | value |
|---|---|
| restriction of $\Delta$ | the plane Laplacian $\partial_a^2+\partial_b^2$ on every plane (elliptic) |
| type (E) planes | holomorphic functions are harmonic; $\Delta=4\partial_\zeta\partial_{\bar\zeta}$ |
| type (D) planes | solutions $\phi(a+b),\psi(a-b)$; harmonic iff affine |
| type (I) lines | regular functions $g_1(\lambda)\Pi_{++}+c\Pi_{--}$; harmonic |
| characteristic set of $A$ | two planes of covectors in the cotangent space of $A$ |
| null set | $\mathbb C\Pi_{++}\cup\mathbb C\Pi_{--}=\{N=0\}$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $L$ | a remarkable plane | this article |
| $Q_\pm$ | the idempotent coordinates | *Reduced Biquaternion Regular Functions* |
| $\bar\partial$ | the reduced Cauchy–Riemann operator | *Reduced Biquaternion Regular Functions* |
| $\Delta$ | the Euclidean Laplacian | *Reduced Biquaternion Analysis* |
| $N$ | the algebraic norm $Q_t^2+Q_r^2=Q_+Q_-$ | *Introduction to the Remarkable Subspaces* |
| type (E), (D), (I) | the three types of planes | this article |

## Further Reading

- Lars Hörmander, *The Analysis of Linear Partial Differential Operators I* (Springer, 1983), for the characteristic set and the types of first-order systems.
- William Fulton and Joe Harris, *Representation Theory* (Springer, 1991), for the ordinary Cauchy–Riemann equation and the harmonic functions of one complex variable.
- [Introduction to the Remarkable Subspaces](introduction-to-the-remarkable-subspaces.html), for the eight planes.
- [Comparison of the Remarkable Subspaces](comparison-of-the-remarkable-subspaces.html), for the spaces at a glance.
- [Reduced Biquaternion Regular Functions](reduced-biquaternion-regular-functions.html), for the operator $\bar\partial$ and the regularity system.
- [Reduced Biquaternion Analysis](reduced-biquaternion-analysis.html), for the Laplacian and the metric setting.
- [Radial and Non-Radial Splits in the Reduced Biquaternion Algebra](radial-and-non-radial-splits-in-the-reduced-biquaternion-algebra.html), for the strata and the zero divisors.
- [The Polar Decomposition and the Remarkable Subspaces of the Reduced Biquaternion Algebra](the-polar-decomposition-and-the-remarkable-subspaces-of-the-reduced-biquaternion-algebra.html), for the polar data on the planes.
