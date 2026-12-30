# __The Holomorphic Dynamics and the Jacobian of the Reduced Biquaternion Quadratic Map__

## Introduction

The reduced biquaternion quadratic map is $F_C(\breve Q)=\breve Q^2+C$, i.e. in the idempotent coordinates the pair $F_{c_1,c_2}(Q_+,Q_-)=(Q_+^2+c_1,Q_-^2+c_2)$ (*The Reduced Biquaternion Quadratic Map and Its Julia Sets*). The algebra carries the complex structure $J$ of the multiplication by $i$; in the complex coordinates $Q_t=q_t+iq'_t$, $Q_r=q_r+iq'_r$ the map is a **holomorphic** polynomial map of $\mathbb C^2$, and in the idempotent coordinates it splits as two complex polynomials. This article develops the **holomorphic dynamics**: the derivative $DF_{\breve Q}(H)=2\breve QH$, the complex Jacobian determinant $4Q_+Q_-=4N$, the real Jacobian $16|Q_+Q_-|^{2}$, the critical set (the null cone), the local inverse and its four branches, the critical values and critical orbits, the fixed points and the equilibrium measure.

**The results.**
1. **The complex structure and holomorphy.** $J$ (multiplication by $i$) has $J^2=-\mathrm{id}$; the complex coordinates are $(Q_t,Q_r)\in\mathbb C^2$ and $Q_\pm=Q_t\mp iQ_r$ are $\mathbb C$-linear; $F_C$ is a polynomial of degree $2$ in $(Q_t,Q_r)$, hence holomorphic (entire) on $\mathbb C^2$.
2. **The derivative.** $DF_{\breve Q}(H)=2\breve QH$ (the multiplication by $2\breve Q$); it is $\mathbb C$-linear for $J$; in the idempotent coordinates it acts by $H_\pm\mapsto2Q_\pm H_\pm$.
3. **The complex Jacobian.** In the complex coordinates $(Q_t,Q_r)$:
$$
J_{\mathbb C}=\begin{pmatrix}2Q_t & -2Q_r\\ 2Q_r & 2Q_t\end{pmatrix},\qquad \det J_{\mathbb C}=4(Q_t^{2}+Q_r^{2})=4Q_+Q_-=4N(\breve Q).
$$
4. **The real Jacobian.** For a $\mathbb C$-linear map of $\mathbb C^2$ the real determinant is $|\det J_{\mathbb C}|^{2}$, so the real Jacobian determinant of $F_C$ is $16|Q_+Q_-|^{2}=16|N(\breve Q)|^{2}\ge0$: the map is orientation preserving and its real Jacobian vanishes exactly on the null set.
5. **The critical set.** $\{\det J_{\mathbb C}=0\}=\{N=0\}=\mathbb C\Pi_{\mathrm{id},++}\cup\mathbb C\Pi_{\mathrm{id},--}$: the critical set is the $N$-null cone, the union of the two idempotent lines (the zero divisors); the map is a local biholomorphism exactly at the invertible elements.
6. **The critical values.** $F_C(\{Q_+=0\})=\{Q_+=c_1\}$ and $F_C(\{Q_-=0\})=\{Q_-=c_2\}$: the critical values form the two complex lines through $C$ parallel to the idempotent lines; the map is $4$-to-$1$ on the complement of the critical values (the four sign choices of the square roots).
7. **The local inverse.** At every invertible $\breve Q$ the inverse function theorem gives a local inverse; globally the equation $F_C(\breve Q)=\breve W$ has the four solutions $Q_\pm=\pm\sqrt{W_\pm-c_\pm}$ on the invertible part; on the null set the squaring of a line is the $2$-to-$1$ map $\lambda\mapsto\lambda^{2}$ branched at $0$.
8. **The critical orbits.** The critical point $0$ has the orbit $0\mapsto C\mapsto F_C(C)\mapsto\cdots$ (the pair of the complex critical orbits of $0$ under $f_{c_1}$ and $f_{c_2}$); the connectedness locus is $\{c_1\in\mathcal M\}\times\{c_2\in\mathcal M\}=\mathcal M\times\mathcal M$ (*The Reduced Biquaternion Mandelbrot Set and the Connectedness Locus*).
9. **The fixed points.** $F_C(\breve Q)=\breve Q$ iff $Q_\pm^{2}-Q_\pm+c_\pm=0$: four fixed points (the two roots in each coordinate); the multiplier is the pair $(2Q_+,2Q_-)$; a fixed point is attracting iff $|2Q_\pm|<1$ in both coordinates.
10. **The Julia set of the product.** $J_C=\partial K_C=(J_{c_1}\times K_{c_2})\cup(K_{c_1}\times J_{c_2})$; $J_C$ is the boundary of the filled set and the support of the equilibrium measure.
11. **The equilibrium measure.** With $G$ the reduced Green's function of *The Escape Radius and the Green's Function for the Reduced Biquaternions*: $\mu_C=(dd^{c}G)^{2}$ (the Monge–Ampère measure of $G$ in the two complex coordinates) is the product $\mu_{c_1}\otimes\mu_{c_2}$ of the complex equilibrium measures of $K_{c_1},K_{c_2}$; total mass $1$; supported on $J_{c_1}\times J_{c_2}\subset J_C$.
12. **The holomorphic dynamics is the product dynamics.** $F_C$ is a holomorphic endomorphism of $\mathbb C^2$ of degree $2$ that splits as the product of two degree-$2$ polynomials; every invariant of the holomorphic dynamics (the Julia set, the filled set, the equilibrium measure, the Green function, the connectedness locus) is the corresponding product or maximum of the two complex invariants.

**The warning.** The complex structure $J$ is one of the two natural complex structures of the algebra (the multiplication by $i$; the other, the multiplication by $i\vec u_{\mathrm r}$, has square $+1$ and is not a complex structure); the holomorphy is read in $(Q_t,Q_r)$, not in the idempotent coordinates $(Q_+,Q_-)$ separately, where the map is holomorphic but the coordinates are oblique with respect to the real structure. The complex Jacobian $4N$ and the real Jacobian $16|N|^{2}$ agree in their zero set (the null cone) but the complex one is the determinant of the $\mathbb C$-linear map and the real one the determinant of the $\mathbb R$-linear map: the "Jacobian" of the theorems below is always specified.

**The boundaries.** The map: *The Reduced Biquaternion Quadratic Map and Its Julia Sets*; the Green's function: *The Escape Radius and the Green's Function for the Reduced Biquaternions*; the connectedness locus: *The Reduced Biquaternion Mandelbrot Set and the Connectedness Locus*; the critical set: *Zero Divisors of the Algebra of the Reduced Biquaternions*; the complex structure: *Reduced Biquaternion Analysis*; the differentiability: *Reduced Biquaternion Analysis*.

**Notation.** $J$ the multiplication by $i$; $(Q_t,Q_r)\in\mathbb C^2$ the complex coordinates; $Q_\pm=Q_t\mp iQ_r$; $N=Q_+Q_-$; $J_{\mathbb C}$ the complex Jacobian matrix; $K_C$ the filled Julia set; $J_C$ the Julia set; $\mu_C$ the equilibrium measure; $dd^{c}$ the complex Monge–Ampère operator in $(Q_t,Q_r)$.

## The Complex Structure and Holomorphy

**Theorem (the complex structure).** The multiplication by $i$ on $A$ is a real-linear map $J$ with $J^{2}=-\mathrm{id}$; the complex coordinates are $Q_t=q_t+iq'_t$ and $Q_r=q_r+iq'_r$; the maps $Q_\pm=Q_t\mp iQ_r$ are $\mathbb C$-linear and the algebra is $\mathbb C^2$ in them.

*Proof.* $i$ is central with $i^{2}=-1$, so $J^{2}=-\mathrm{id}$; the coordinate identification is *Reduced Biquaternion Space*; $Q_t\mp iQ_r$ are complex-linear combinations of the complex coordinates.

**Theorem (holomorphy).** $F_C$ is a polynomial of degree $2$ in $(Q_t,Q_r)$ with complex coefficients, hence holomorphic on $\mathbb C^2$.

*Proof.* $Q_+'=Q_+^{2}+c_1$ and $Q_-'=Q_-^{2}+c_2$ with $Q_\pm$ complex-linear in $(Q_t,Q_r)$; $Q_t'$ and $Q_r'$ are their complex-linear combinations, hence polynomials of degree $2$.

**Corollary (the idempotent coordinates).** In the idempotent coordinates $F_C$ is the pair of complex polynomials $(Q_+,Q_-)\mapsto(Q_+^{2}+c_1,Q_-^{2}+c_2)$; the change of coordinates $(Q_t,Q_r)\leftrightarrow(Q_+,Q_-)$ is $\mathbb C$-linear and invertible.

*Proof.* $Q_+ = Q_t - iQ_r$, $Q_- = Q_t + iQ_r$: the matrix $\begin{pmatrix}1&-i\\ 1&i\end{pmatrix}$ has determinant $2i\neq0$.

## The Derivative and the Jacobian

**Theorem (the derivative).** $DF_{\breve Q}(H)=2\breve QH$; in the idempotent coordinates $(DF_{\breve Q}(H))_\pm=2Q_\pm H_\pm$.

*Proof.* $F_C(\breve Q+H)-F_C(\breve Q)=2\breve QH+H^{2}=2\breve QH+o(H)$; the componentwise reading in the idempotent coordinates.

**Corollary (the rank of the derivative).** $DF_{\breve Q}$ is invertible iff $Q_+\neq0$ and $Q_-\neq0$ (the invertible elements); the rank drops by one on each punctured idempotent line and is $0$ at the origin.

*Proof.* The multiplication by $2\breve Q$ is invertible iff $\breve Q$ is invertible (*The Group of Invertibles of the Algebra of the Reduced Biquaternions*); in the idempotent coordinates the operator is diagonal with the entries $2Q_\pm$, of rank $2$, $1$ or $0$ according to the number of nonvanishing coordinates.

**Theorem (the complex Jacobian).** In the complex coordinates $(Q_t,Q_r)$,
$$
J_{\mathbb C}=\frac{\partial(Q_t',Q_r')}{\partial(Q_t,Q_r)}=\begin{pmatrix}2Q_t & -2Q_r\\ 2Q_r & 2Q_t\end{pmatrix},
\qquad \det J_{\mathbb C}=4(Q_t^{2}+Q_r^{2})=4Q_+Q_-=4N(\breve Q).
$$

*Proof.* $Q_t'=\tfrac12(Q_+^{2}+Q_-^{2})+\mathrm{const}$ and $Q_r'=\tfrac1{2i}(Q_-^{2}-Q_+^{2})+\mathrm{const}$; differentiating with respect to $Q_t,Q_r$ using $\partial Q_+/\partial Q_t=1$, $\partial Q_+/\partial Q_r=-i$, $\partial Q_-/\partial Q_t=1$, $\partial Q_-/\partial Q_r=i$: $\partial_{Q_t}Q_t'=Q_++Q_-=2Q_t$, $\partial_{Q_r}Q_t'=i(Q_--Q_+)=-2Q_r$, $\partial_{Q_t}Q_r'=(Q_--Q_+)/i=2Q_r$, $\partial_{Q_r}Q_r'=Q_++Q_-=2Q_t$; the determinant $4Q_t^{2}+4Q_r^{2}=4(Q_t^{2}+Q_r^{2})=4Q_+Q_-$ (since $Q_+Q_-=Q_t^{2}+Q_r^{2}=N$).

**Theorem (the real Jacobian).** The real Jacobian determinant of $F_C$ on $\mathbb R^4$ is
$$
\det_{\mathbb R}DF_{\breve Q}=|4N(\breve Q)|^{2}=16|Q_+Q_-|^{2}\ge0;
$$
the map is orientation preserving everywhere and its real Jacobian vanishes exactly on the $N$-null set.

*Proof.* A $\mathbb C$-linear map of $\mathbb C^2$ has real determinant $|\det_{\mathbb C}|^{2}$ (the determinant of the realification is the square of the modulus of the complex determinant); the zero set of $|4N|^{2}$ is $\{N=0\}$.

**Theorem (the critical set).** $\operatorname{Crit}F_C=\{N=0\}=\mathbb C\Pi_{\mathrm{id},++}\cup\mathbb C\Pi_{\mathrm{id},--}$: the critical set is the $N$-null cone, the union of the two idempotent lines; $F_C$ is a local biholomorphism exactly on the invertible elements.

*Proof.* $\det J_{\mathbb C}=4N$; $N=Q_+Q_-$ vanishes iff one coordinate vanishes, i.e. on the union of the two idempotent lines; the invertibility of $DF$ on the complement.

## The Local Inverse and the Critical Values

**Theorem (the local inverse).** At every invertible $\breve Q$ there is a neighbourhood on which $F_C$ is a biholomorphism onto a neighbourhood of $F_C(\breve Q)$ (the inverse function theorem for the holomorphic map); the local inverse is the branch of $\breve W\mapsto\breve W- C$ followed by a square root.

*Proof.* $\det J_{\mathbb C}=4N(\breve Q)\neq0$ off the null set; the holomorphic inverse function theorem.

**Theorem (the four branches).** On the invertible part, the equation $F_C(\breve Q)=\breve W$ has exactly the four solutions $Q_\pm=\pm\sqrt{W_\pm-c_\pm}$ (independent sign choices); $F_C$ is $4$-to-$1$ from the invertible part of the source onto the complement of the critical values.

*Proof.* $Q_\pm^{2}=W_\pm-c_\pm$ has two roots in $\mathbb C$ when $W_\pm\neq c_\pm$; the four combinations; the map is injective on each branch and its derivative is invertible there.

**Theorem (the critical values).** $F_C(\{Q_+=0\})=\{Q_+=c_1\}$ and $F_C(\{Q_-=0\})=\{Q_-=c_2\}$: the critical value set is the union of the two complex lines through $C$ parallel to the idempotent lines; on each critical line the map is the $2$-to-$1$ complex squaring, branched at the critical point $0$ (the origin of the line).

*Proof.* On $\{Q_+=0\}$: $F_C(0\Pi_{++}+Q_-\Pi_{--})=c_1\Pi_{++}+(Q_-^{2}+c_2)\Pi_{--}$; as $Q_-$ ranges over $\mathbb C$, $Q_-^{2}+c_2$ ranges over $\mathbb C$ twice (branched at $Q_-=0$); the two lines.

**Theorem (the null set and the squaring).** On the punctured idempotent line the map is $\lambda\Pi_{\mathrm{id},\pm\pm}\mapsto(\lambda^{2}+c_\pm)\Pi_{\mathrm{id},\pm\pm}$: the $2$-to-$1$ complex squaring on the line, branched at $\lambda=0$.

*Proof.* $(Q_+\Pi_{++})^{2}=Q_+^{2}\Pi_{++}$; the square of a complex number.

## The Critical Orbits

**Theorem (the orbit of the critical point).** The origin is critical; its orbit is $\breve Q_1=C$, $\breve Q_2=F_C(C)$, ..., i.e. the pair of the complex orbits of $0$ under $f_{c_1}$ and $f_{c_2}$; the orbit stays bounded iff the two coordinate orbits stay bounded.

*Proof.* $F_C(0)=C$; in the idempotent coordinates $F_C^{n}(0)=(f_{c_1}^{n}(0),f_{c_2}^{n}(0))$; boundedness coordinatewise.

**Theorem (the connectedness locus).** $K_C$ is connected iff $c_1\in\mathcal M$ and $c_2\in\mathcal M$: the connectedness locus of the reduced biquaternion family is $\mathcal M\times\mathcal M$.

*Proof.* $K_C=K_{c_1}\times K_{c_2}$ is connected iff both factors are connected (product of compact sets); the complex criterion $c\in\mathcal M$ iff the orbit of $0$ is bounded.

**Theorem (the postcritical set).** The postcritical set is $\bigcup_{n\ge0}F_C^{n}(\{N=0\})=\bigcup_{n\ge0}\bigl(\{Q_+=f_{c_1}^{\,n}(c_1)\}\cup\{Q_-=f_{c_2}^{\,n}(c_2)\}\bigr)$: a countable union of pairs of complex lines, the images of the two critical lines.

*Proof.* $F_C(\{Q_+=c_1\})=\{Q_+=f_{c_1}(c_1)\}$ and $F_C(\{Q_-=c_2\})=\{Q_-=f_{c_2}(c_2)\}$, iterated.

**Corollary (the bifurcation locus).** The bifurcation locus of the family is the product $\partial\mathcal M\times\partial\mathcal M$ together with the pairs with one coordinate on $\partial\mathcal M$; the hyperbolic parameters are those with both coordinates in hyperbolic components of $\mathcal M$.

*Proof.* The product structure and the complex criterion.

## The Fixed Points

**Theorem (the fixed points).** $\breve Q$ is fixed by $F_C$ iff $Q_\pm^{2}-Q_\pm+c_\pm=0$: four fixed points in the invertible stratum (two roots in each coordinate, distinct unless $c_\pm=1/4$).

*Proof.* $Q_\pm^{2}+c_\pm=Q_\pm$: a quadratic equation in each coordinate.

**Theorem (the multiplier).** The multiplier of a fixed point is the derivative $2\breve Q$, the pair $(2Q_+,2Q_-)$ of complex numbers; the fixed point is attracting iff $|2Q_\pm|<1$ in both coordinates.

*Proof.* The derivative is the multiplication by $2\breve Q$; the spectral radius in the product structure is $\max(|2Q_+|,|2Q_-|)$.

**Corollary (the attracting fixed points).** $Q_\pm$ is the root $Q_\pm=(1-\sqrt{1-4c_\pm})/2$ of smaller modulus for the attracting branch of the complex quadratic as long as $c_\pm$ lies in the corresponding hyperbolic component; the attracting fixed point of the algebra is the pair of the attracting coordinates.

*Proof.* The complex theory of the attracting fixed point $z=(1-\sqrt{1-4c})/2$ with $|z|<1/2$.

## The Julia Set and the Equilibrium Measure

**Theorem (the Julia set of the product).** $J_C=\partial K_C=(J_{c_1}\times K_{c_2})\cup(K_{c_1}\times J_{c_2})$.

*Proof.* For compact sets $A,B$: $\partial(A\times B)=(\partial A\times B)\cup(A\times\partial B)$; the Julia set is the boundary of the filled set.

**Theorem (the equilibrium measure).** Let $G$ be the reduced Green's function and $\mu_C=(dd^{c}G)^{2}$ the Monge–Ampère measure of $G$ in the complex coordinates $(Q_t,Q_r)$; then $\mu_C$ is a probability measure on $J_C$, it is the equilibrium measure of $K_C$, and
$$
\mu_C=\mu_{c_1}\otimes\mu_{c_2},
$$
the product of the complex equilibrium measures of $K_{c_1}$ and $K_{c_2}$, supported on $J_{c_1}\times J_{c_2}$.

*Proof.* $G=\max(G_{c_1}(Q_+),G_{c_2}(Q_-))$ is the pluricomplex Green function of $K_C=K_{c_1}\times K_{c_2}$ with pole at infinity; the equilibrium measure of a product of compact sets is the product of the equilibrium measures; the total mass $\mu_{c_1}(\mathbb C)\mu_{c_2}(\mathbb C)=1$; the support of the product is $J_{c_1}\times J_{c_2}$.

**Corollary (the capacity).** $\mathrm{cap}(K_C)=\mathrm{cap}(K_{c_1})\,\mathrm{cap}(K_{c_2})>0$: the filled Julia set is of positive capacity in $\mathbb C^2$, hence non-polar; it is the product of the capacities.

*Proof.* The capacity of a product of compact sets is the product of the capacities; the complex filled Julia set has capacity $\ge1$ (equal to $1$ for $c\in\mathcal M$).

## Summary

| object | value |
|---|---|
| complex structure | $J=$ multiplication by $i$, $J^{2}=-\mathrm{id}$; coordinates $(Q_t,Q_r)$ |
| derivative | $DF_{\breve Q}(H)=2\breve QH$ |
| complex Jacobian | $\det J_{\mathbb C}=4Q_+Q_-=4N$ |
| real Jacobian | $16|N|^{2}\ge0$ |
| critical set | $\{N=0\}=\mathbb C\Pi_{++}\cup\mathbb C\Pi_{--}$ |
| critical values | $\{Q_+=c_1\}\cup\{Q_-=c_2\}$ |
| map on the invertible part | $4$-to-$1$, branches $\pm\sqrt{W_\pm-c_\pm}$ |
| critical orbit | $0\mapsto C\mapsto F_C(C)\mapsto\cdots$, pair of complex orbits |
| connectedness locus | $\mathcal M\times\mathcal M$ |
| fixed points | $Q_\pm^{2}-Q_\pm+c_\pm=0$; multiplier $(2Q_+,2Q_-)$ |
| Julia set | $(J_{c_1}\times K_{c_2})\cup(K_{c_1}\times J_{c_2})$ |
| equilibrium measure | $\mu_C=\mu_{c_1}\otimes\mu_{c_2}$; mass $1$; support $J_{c_1}\times J_{c_2}$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $J$ | the complex structure (multiplication by $i$) | this article |
| $J_{\mathbb C}$ | the complex Jacobian matrix | this article |
| $N=Q_+Q_-$ | the algebraic norm | *Reduced Biquaternion Space* |
| $J_C,\ K_C$ | the Julia set and the filled Julia set | *The Reduced Biquaternion Quadratic Map and Its Julia Sets* |
| $\mu_C$ | the equilibrium measure $(dd^{c}G)^{2}$ | this article |
| $G$ | the reduced Green's function | *The Escape Radius and the Green's Function for the Reduced Biquaternions* |

## Further Reading

- John Milnor, *Dynamics in One Complex Variable* (Princeton University Press, third edition, 2006), for the complex quadratic dynamics.
- Eric Bedford and John Smillie, *Polynomial diffeomorphisms of $\mathbb C^2$* (Invent. Math. 87, 1987), for holomorphic dynamics in two complex variables.
- [The Reduced Biquaternion Quadratic Map and Its Julia Sets](the-reduced-biquaternion-quadratic-map-and-its-julia-sets.html), for the map and its filled Julia set.
- [The Escape Radius and the Green's Function for the Reduced Biquaternions](the-escape-radius-and-the-greens-function-for-the-reduced-biquaternions.html), for the Green's function.
- [The Reduced Biquaternion Mandelbrot Set and the Connectedness Locus](the-reduced-biquaternion-mandelbrot-set-and-the-connectedness-locus.html), for the connectedness locus.
- [Zero Divisors of the Algebra of the Reduced Biquaternions](zero-divisors-of-the-algebra-of-the-reduced-biquaternions.html), for the null cone.
- [Reduced Biquaternion Analysis](reduced-biquaternion-analysis.html), for the difference quotient and the differentiability.
