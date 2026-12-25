# __The Cartan Subalgebra, the Roots and the Real Forms of the Material Sector (simplified)__

----> <a href="../articles_physics/the-cartan-subalgebra-the-roots-and-the-real-forms-of-the-material-sector.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The material sector $\mathbb{B}_{\Phi}\cong\mathfrak u(2)$ has a rank-two Cartan subalgebra spanned by the central $ie_t$ and the material direction $\vec e_z$; its complexification is $\mathfrak{gl}_2(\mathbb C)$, its root system is $A_1$ with a two-dimensional zero weight space, its Killing form is negative semidefinite with radical the centre, and the noncompact real forms $\mathfrak u(1,1)$ and $\mathfrak{gl}_2(\mathbb R)$ are material sectors of other associative algebras or other involutions. The Lorentz algebra $\mathfrak{so}(1,3)$ is not a material sector of $\mathbb B$: its complexification is $\mathfrak{sl}_2(\mathbb C)\oplus\mathfrak{sl}_2(\mathbb C)$.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$; $\mathbb{B}_{\Phi}=\operatorname{span}_{\mathbb R}\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$; $[\vec e_a,\vec e_b]=2\varepsilon_{abc}\vec e_c$; $\mathfrak h=\operatorname{span}_{\mathbb R}\{ie_t,\vec e_z\}$; a root $\alpha$ acts by $\operatorname{ad}_H x=\alpha(H)x$ on a root vector $x$.

## The Load-Bearing Ideas

### 1. The Cartan subalgebra and the rank

The algebra is $\mathfrak u(2)=\mathfrak u(1)\oplus\mathfrak{su}(2)$: the line $i\mathbb R e_t$ is the centre and the vector part is $\mathfrak{su}(2)$. In the matrix model $\mathsf M_2(ie_t)=iI$ and $\mathsf M_2(\vec e_z)=-i\sigma_3$, so $\mathfrak h=\operatorname{span}_{\mathbb R}\{ie_t,\vec e_z\}$ is the full space of diagonal anti-Hermitian matrices, of dimension two; it is maximal abelian and self-normalising, so it is a Cartan subalgebra of rank two. The rank formula for a reductive algebra is $\operatorname{rank}\mathfrak g=\operatorname{rank}[\mathfrak g,\mathfrak g]+\dim\mathfrak z$, here $1+1=2$: the material direction carries the rank of $\mathfrak{su}(2)$ and the central direction lies in every Cartan. In the electroweak reading the Cartan is the neutral plane; the photon and the $Z$ are two orthogonal combinations of it and the Weinberg angle is a rotation of the plane that the algebra does not fix.

### 2. The complexification, the roots and the Weyl group

The complex span of $iI$ and $-i\sigma_a$ is all of $M_2(\mathbb C)$, so $\mathbb{B}_{\Phi}\otimes_{\mathbb R}\mathbb C\cong\mathfrak{gl}_2(\mathbb C)$, of complex dimension four, with $\mathfrak h_{\mathbb C}$ the diagonal matrices $\operatorname{diag}(a,d)$. On $H=\operatorname{diag}(a,d)$ the off-diagonal matrix units are eigenvectors with roots $\alpha_{12}(H)=a-d$ and $\alpha_{21}(H)=d-a$, and the diagonal matrices give a zero weight space of dimension two. In the basis $\{ie_t,\vec e_z\}$ the roots vanish on $ie_t$ and take the values $\mp2i$ on $\vec e_z$; the root vectors are proportional to $\vec e_x\pm i\vec e_y$. The root system is $A_1=\{\pm\alpha\}$, with Weyl group of order two acting as a sign on $\vec e_z$ and fixing $ie_t$. A root is a property of the complexification and is the same for every real form.

### 3. The Killing form on the Cartan

In the defining representation $K(\vec e_a,\vec e_b)=-16\delta_{ab}$, $K(i\vec e_a,i\vec e_b)=16\delta_{ab}$ and $K(ie_t,\cdot)=0$. On the material sector $K$ is negative semidefinite with radical $i\mathbb R e_t$, negative definite on $\mathfrak{su}(2)$ and blind to the centre. The centre therefore carries no root and no nondegenerate Killing pairing; a nondegenerate invariant form is a separate choice, and $-\operatorname{tr}(XY)$ is positive definite on all of $\mathfrak u(2)$ and a positive multiple of $K$ on $\mathfrak{su}(2)$.

### 4. The real forms and the material sectors that realize them

The real forms of $\mathfrak{sl}_2(\mathbb C)$ are the compact $\mathfrak{su}(2)$ and the split $\mathfrak{sl}_2(\mathbb R)\cong\mathfrak{su}(1,1)$; the real forms of $\mathfrak{gl}_2(\mathbb C)$ are $\mathfrak u(2)$ and $\mathfrak{gl}_2(\mathbb R)\cong\mathfrak u(1,1)$. They are reached as anti-fixed spaces $A^{-}$ of associative algebras with involution: conjugate transpose on $M_2(\mathbb C)$ gives the compact $\mathfrak u(2)$, of real rank $0$; an indefinite conjugate transpose of signature $(1,1)$ gives $\mathfrak u(1,1)\cong\mathfrak u(1)\oplus\mathfrak{sl}_2(\mathbb R)$, of real rank $1$; the exchange involution on $M_2(\mathbb R)\oplus M_2(\mathbb R)$ gives $\mathfrak{gl}_2(\mathbb R)$, of real rank $1$; quaternion conjugation on $\mathbb H$ gives $\mathfrak{su}(2)$, of rank $0$; the symplectic involution on the split quaternions gives $\mathfrak{sl}_2(\mathbb R)$, of rank $1$; and the transpose on $M_2(\mathbb R)$ gives $\mathfrak{so}(2)$, of rank $0$.

The real rank is zero exactly for the compact form; the biquaternion star is a positive involution, so it gives only the compact $\mathfrak u(2)$ and no noncompact form. The signature-$(1,3)$ Lorentz algebra is a material sector of $M_4(\mathbb R)$ with an indefinite transpose involution, of real rank one.

### 5. The comparison with the Lorentz algebra

$\mathbb{B}_{\Phi}$ has complexification $\mathfrak{gl}_2(\mathbb C)$, dimension four, root system $A_1$ and a one-dimensional centre. The Lorentz algebra $\mathfrak{so}(1,3)$ has complexification $\mathfrak{sl}_2(\mathbb C)\oplus\mathfrak{sl}_2(\mathbb C)$, dimension six, root system $A_1\times A_1$ and no centre. The two share only the rotation $A_1$; the extra $A_1$, the central $\mathfrak{gl}_1$ and the different real forms separate them. Two real forms of one complex algebra have the same root data, so the roots cannot decide compactness, the splitting of directions, the mass mixing or the parity lock.

## Five-Sentence Summary

1. The material sector $\mathfrak u(2)$ has a rank-two Cartan $\mathfrak h=\operatorname{span}_{\mathbb R}\{ie_t,\vec e_z\}$, the diagonal anti-Hermitian matrices, and its complexification is $\mathfrak{gl}_2(\mathbb C)$.
2. The roots are $\pm\alpha$ with $\alpha(ie_t)=0$ and $\alpha(\vec e_z)=\mp2i$, the root vectors are $\vec e_x\pm i\vec e_y$, the zero weight space is the Cartan of dimension two, and the Weyl group has order two.
3. The Killing form is negative semidefinite with radical the centre, negative definite on $\mathfrak{su}(2)$ and blind to $ie_t$; a nondegenerate invariant form is a choice of the trace form.
4. The compact $\mathfrak u(2)$ and the split $\mathfrak u(1,1)\cong\mathfrak{gl}_2(\mathbb R)$ are real forms of $\mathfrak{gl}_2(\mathbb C)$ reached as material sectors of different associative algebras with involution, and the biquaternion star reaches only the compact one.
5. The Lorentz algebra is not this algebra: its complexification has dimension six, root system $A_1\times A_1$ and no centre, while the real form, the real rank and the parity lock are data of the involution and of the group quotient, not of the roots.

## One-Sentence Version

The material sector has the rank-two Cartan $\{ie_t,\vec e_z\}$, root system $A_1$ with a double zero weight, a Killing form degenerate precisely on its centre, and compact and split real forms reached by different involutions, while the Lorentz algebra has a different complexification and root data.

## What This Simplification Omits

- The full introductions and companion lists, the detailed proofs of the real-form theorems, the row-by-row proof of the material-sector table, the electroweak neutral-plane paragraph, the failure-loci section, the summary, the notation table and the further reading.

Kept: the algebra, bracket and basis; the complexification and its proof; the Cartan and rank formula; both roots and their values; the root vectors, zero weight and Weyl group; the Killing form values and radical; both real-form statements; the material-sector table with real ranks; the comparison of the two complexifications; and the division between algebraic root data and the involution or group quotient.
