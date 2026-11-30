# __Triality and the Ding Construction for the Dirac Spinor in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/triality-and-the-ding-construction-for-the-dirac-spinor-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Because the Lorentz-vector space $M$ and the two "description" spaces $S_1,S_2$ of the Dirac field all have real dimension four, the biquaternion algebra carries a triality of its own: a ding — an $\ell$-linear map built from the four generator basis operators — whose order-three case is the alternating trilinear form $\varepsilon(A,B,N)=2A_\imath E_{\jmath\imath k\sigma}k_\sigma B_\jmath N_\imath$, invariant under the cyclic map $J:A\mapsto B\mapsto N\mapsto A$, and whose order-four companions $q_x,q_y$ satisfy the braid relation and generate a group of order 24 — a symmetry of three descriptions, never a symmetry of the theory.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ the biquaternion algebra with $\vec e_\imath^{2}=-e_t$, $\vec e_x\vec e_y=\vec e_z$ cyclically, $\vec e_x\vec e_y\vec e_z=-e_t$; $\tilde U$ an invertible biquaternion (a Lorentz element) acting as $\Lambda(\tilde U):Q\mapsto\tilde UQ\tilde U^{*}$, $S_1(\tilde U):Q\mapsto\tilde UQ$, $S_2(\tilde U):Q\mapsto Q\tilde U$; $A_\imath$ a Lorentz vector, $B_\imath$ the first and $N_\imath$ the second four-vector, $\tilde B=\sum_\imath B_\imath a_\imath$, $\tilde N=\sum_\imath N_\imath a_\imath$ real quaternions, $a_\imath$ the units in the order $e_t,\vec e_x,\vec e_y,\vec e_z$; $G_\imath=B_\imath+iN_\imath$; the left units $a_0=e_t,a_\imath=\vec e_\imath$ and right units $b_0=\vec e_x,b_\imath=\vec e_y$; $C_\imath:Q\mapsto ia_\imath Qb_\imath$ the generators; $k_\sigma$ the timelike neutral vector with $k=(1,0,0,0)$ in its frame; $E_{\imath\jmath k\rho}$ the totally antisymmetric symbol with $E_{0123}=1$, $t_{\imath\jmath k\rho}$ the symmetric one from the generator traces, $\mathrm{Sc}$ the scalar part; $\varepsilon_\imath$ the sign tuple; $\varepsilon(A,B,N)$ the trilinear form, $C$ the cubic form; $J$ the order-three map, $q_x,q_y$ the order-four maps.

## The Load-Bearing Ideas

### 1. Three spaces of equal dimension and the generators

The construction lives on $M\times S_1\times S_2$, all of real dimension four, with the same invertible $\tilde U$ acting inequivalently on each by $\Lambda(\tilde U)$, $S_1(\tilde U)$, $S_2(\tilde U)$; the field is $\tilde\Xi=\tilde B+i\tilde N$ with $\tilde B,\tilde N$ real quaternions.

| Space | Name | Real dimension | Action of $\tilde U$ | Carrier |
| --- | --- | --- | --- | --- |
| $M$ | Lorentz-vector space | 4 | $\Lambda(\tilde U)$ | $A_\imath$ |
| $S_1$ | first four-vector space | 4 | $S_1(\tilde U)$ | $B_\imath$ |
| $S_2$ | second four-vector space | 4 | $S_2(\tilde U)$ | $N_\imath$ |

Each index carries a left and a right unit, and a generator is $C_\imath:Q\mapsto ia_\imath Qb_\imath$; the product is $C_\imath C_\jmath(Q)=i^{2}a_\imath a_\jmath Qb_\jmath b_\imath=-a_\imath a_\jmath Qb_\jmath b_\imath$, the minus being the whole of the double $i$, and the anticommutator $C_\imath C_\jmath(Q)+C_\jmath C_\imath(Q)=2\varepsilon_\imath\delta_{\imath\jmath}Q$ fixes their normalisation once the frame is chosen. A ding of order $\ell$ is an $\ell$-linear map on the product of the three spaces with values in $\mathbb C$, built from these generators and the neutral elements.

### 2. The trilinear form

The order-three ding is $\varepsilon(A,B,N)=2A_\imath E_{\jmath\imath k\sigma}k_\sigma B_\jmath N_\imath$, the contraction with the single vector $k$ making it a determinant; in the frame $k=(1,0,0,0)$ only the spatial parts survive and $\varepsilon(A,B,N)=2(\vec A\times\vec B)\cdot\vec N=-2\operatorname{Sc}(\vec A\vec B\vec N)$, vanishing whenever one argument is proportional to the neutral vector. It is alternating in its three arguments, which is why the cyclic map of idea 4 leaves it invariant; the interpretation is Cartan's, the four-dimensional analogue of the $\mathrm{Spin}(8)$ invariant on $8_v\times8_s\times8_c$.

### 3. The cubic form and the two quadratic forms

Evaluated on the field, the same generators give the cubic form $C=(\sum_\imath A_\imath u_\imath)\operatorname{Sc}(\tilde B^{2}+\tilde N^{2})+\varepsilon(A,B,N)=A_\imath t_{\imath\jmath k}(B_\jmath B_\imath+N_\jmath N_\imath)+2A_\imath E_{\jmath\imath k}B_\jmath N_\imath$, with $t_{\imath\jmath k}=t_{\imath\jmath k\sigma}k_\sigma$ and $E_{\jmath\imath k}=E_{\jmath\imath k\sigma}k_\sigma$ carrying three indices only for brevity. The four-index tensors are read off the generators, $t_{\imath\jmath k\rho}=\operatorname{Sc}(a_\imath a_\jmath a_\imath a_\rho)\operatorname{Sc}(b_\rho b_\imath b_\jmath b_\imath)$ and $E_{\imath\jmath k\rho}=\operatorname{Sc}(a_\imath a_\jmath a_\imath a_\rho)\operatorname{Sc}(b_\rho b_\imath b_\jmath b_\imath\vec e_z)$, the right multiplier $\vec e_z$ being the one place where a single unit is singled out, and the choice is declared there. The quadratic forms are the two parts of one scalar: $\operatorname{Sc}(\tilde\Xi^{2})=\sum_\imath\varepsilon_\imath G_\imath G_\imath=\sum_\imath\varepsilon_\imath(B_\imath B_\imath-N_\imath N_\imath)+2i\sum_\imath\varepsilon_\imath B_\imath N_\imath$, so $\sum_\imath\varepsilon_\imath(N_\imath N_\imath-B_\imath B_\imath)=-\operatorname{Re}\operatorname{Sc}(\tilde\Xi^{2})$ and $-2i\sum_\imath\varepsilon_\imath B_\imath N_\imath=-i\operatorname{Im}\operatorname{Sc}(\tilde\Xi^{2})$; the quadratic form is real and of indefinite sign, the pseudoscalar purely imaginary.

### 4. The order-three map and the braid group

The cyclic map $J:A\mapsto B$, $B\mapsto N$, $N\mapsto A$ permutes the three spaces and leaves the trilinear form invariant, $\varepsilon(J(A,B,N))=\varepsilon(B,N,A)=\varepsilon(A,B,N)$, because a cyclic permutation of three arguments is even; $J$ has order three, $J^{3}=1$. The order-four maps $q_x:(A,B,N)\mapsto(-B,A,N)$ and $q_y:(A,B,N)\mapsto(A,-N,B)$ satisfy $q_x^{4}=1$, $q_y^{4}=1$, with the involutions $q_x^{2}:(A,B,N)\mapsto(-A,-B,N)$ and $q_y^{2}:(A,B,N)\mapsto(A,-B,-N)$, and the braid relation $q_xq_yq_x=q_yq_xq_y$, so they represent the braid group $B_3$ and generate a group of order 24. The families are not independent: $q_xq_y:(A,B,N)\mapsto(N,A,B)=J^{2}$, so the order-three and order-four moves are two elements of one group, and the word $q_xq_yq_yq_x=q_y^{2}$ leaves the cubic form $C$ invariant term by term, the two four-vectors being reversed together. The contrast with Cartan is that there the triality automorphisms have order three and the braid promotion appears in the octonionic description.

### 5. What the ding is and is not

It is a genuine order-three symmetry of the invariant trilinear form on the triple, and every identity above — the determinant form, the cubic decomposition with its two three-index symbols, the two quadratic forms, the invariance under $J$, the orders of $q_x$ and $q_y$, the braid relation, $q_xq_y=J^{2}$ and the invariance of $C$ — was recomputed on the corpus's convention and holds. It is not a symmetry of the theory: the ding maps one description of the theory to another description of the same theory, not a transformation of physical fields; a symmetry would act on a single field configuration and leave the action invariant, whereas $J$ permutes three spaces each of which is the same field in a different representation — the same distinction the corpus draws for the $\mathrm{Spin}(8)$ triality. It is not the octonionic triality: the algebra is associative and has zero divisors, whereas the Cartan case is octonionic and non-associative; what they share is the normed condition, possible by Hurwitz's theorem only in dimensions $1,2,4,8$, the four-dimensional case being the complexified quaternions and supporting a spin-triality on three four-real-dimensional spaces, not the $\mathrm{Spin}(8)$ triality on three eight-dimensional ones.

## Five-Sentence Summary

1. Three inequivalent four-dimensional spaces — the Lorentz vectors and the two description spaces of the Dirac field — are acted on by the same invertible biquaternion.
2. A ding built from the four generators $C_\imath:Q\mapsto ia_\imath Qb_\imath$ gives, at order three, the alternating trilinear form $\varepsilon(A,B,N)=2A_\imath E_{\jmath\imath k\sigma}k_\sigma B_\jmath N_\imath$, a determinant in the neutral frame.
3. Evaluated on the field it yields the cubic form with the symmetric and antisymmetric three-index symbols, and the two quadratic forms are the real and imaginary parts of $\operatorname{Sc}(\tilde\Xi^{2})$.
4. The cyclic map $J$ leaves $\varepsilon$ invariant, and the order-four maps $q_x,q_y$ satisfy the braid relation, their product being $J^{2}$, so all live in one group of order 24.
5. The ding is a symmetry of the triple, not of the theory, and it belongs to the associative biquaternion algebra rather than the octonions — the $4$ and the $8$ of Hurwitz's list.

## One-Sentence Version

The biquaternion algebra supports a four-dimensional triality whose invariant is the alternating trilinear form on vector, first four-vector and second four-vector, cyclically permuted by an order-three map and braided by order-four maps generating a group of order 24 — a symmetry of descriptions, not of the theory.

## What This Simplification Omits

- The explicit proof that the trilinear form is twice a determinant, the derivation of the quartic invariances, the open questions including whether $J$ is induced by an algebra automorphism, the legacy Pauli gamma section, the notation table and the further-reading list.

Kept: the claim; the symbol list; the three-space table; the generator algebra; the trilinear, cubic and quadratic forms with their symbols; the $J$ and braid relations with the group's order; and the three "is / is not" statements.
