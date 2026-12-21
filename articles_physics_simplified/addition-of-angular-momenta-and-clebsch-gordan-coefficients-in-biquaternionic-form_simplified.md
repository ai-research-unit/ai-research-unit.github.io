# __Addition of Angular Momenta and Clebsch–Gordan Coefficients in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/addition-of-angular-momenta-and-clebsch-gordan-coefficients-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Addition of angular momenta in the biquaternion framework is the standard coupling of rotation multiplets carried out on the two factors of $\mathbb B\otimes_{\mathbb C}\mathbb B\cong M_4(\mathbb C)$: the algebra supplies the total operators, the symmetric and antisymmetric coupled idempotents and the exchange operator that diagonalises the total Casimir, while the Clebsch–Gordan coefficients themselves, their recursions and their Condon–Shortley phase are imported from the representation theory of the rotation group.

**Symbols:** $\tilde S_{\Psi,\mathrm{tot},k}$ the total angular momentum, Hermitian elements of $\mathbb B_\Psi$ with $[\tilde S_{\Psi,\mathrm{tot},i},\tilde S_{\Psi,\mathrm{tot},j}]=i\frac{1}{2\pi}\epsilon_{ij\ell}\tilde S_{\Psi,\mathrm{tot},\ell}$; $\tilde S_{\Psi,\mathrm{tot}}^{2}$ the Casimir; $\tilde S_{\Psi,\mathrm{tot},\pm}=\tilde S_{\Psi,\mathrm{tot},1}\pm i\tilde S_{\Psi,\mathrm{tot},2}$ the ladders; $s_{\mathrm{tot}},s_{\mathrm{tot},z}$ total spin and its projection; $V_{s}$ the multiplet of dimension $2s+1$; $\tilde\Pi_{\mathrm{id,sym}}$, $\tilde\Pi_{\mathrm{id,singlet}}$ the triplet and singlet idempotents; $F=\frac12(e_t\otimes e_t-\sum_{\imath}\vec e_{\imath}\otimes\vec e_{\imath})$ the exchange operator; $U$ the Clebsch–Gordan matrix.

## The Load-Bearing Ideas

### 1. Two independent systems, total operators and the coupling term

With $\tilde S_{\Psi,1,k}=\tilde S_{\Psi,k}\otimes e_t$ and $\tilde S_{\Psi,2,k}=e_t\otimes\tilde S_{\Psi,k}$ acting on separate slots, the cross-commutators vanish, $[\tilde S_{\Psi,1,i},\tilde S_{\Psi,2,j}]=0$, and the total $\tilde S_{\Psi,\mathrm{tot},k}=\tilde S_{\Psi,1,k}+\tilde S_{\Psi,2,k}$ again satisfies the angular-momentum algebra. Its Casimir is $\tilde S_{\Psi,\mathrm{tot}}^{2}=\tilde S_{\Psi,1}^{2}+\tilde S_{\Psi,2}^{2}+2\sum_{\imath}\tilde S_{\Psi,1,\imath}\tilde S_{\Psi,2,\imath}$, and the last term is the coupling term — the only term that is not a sum of one-factor operators. One caution: for a non-commutative algebra the tensor product of two left $\mathbb B$-modules is not naturally a left $\mathbb B$-module, so the tensor product is an assumption of the two-qubit description, not a theorem. The fundamental ladder operators are nilpotent and null in the biquaternion norm, $\tilde S_{\Psi,\pm}^{2}=0$ and $\langle\tilde S_{\Psi,\pm}\rangle_\natural=0$, so the raising and lowering operators of the fundamental module are zero divisors; since that module is two-dimensional, composite angular momenta require more than one factor of the algebra.

### 2. The Clebsch–Gordan series

$V_{s_1}\otimes V_{s_2}\cong\bigoplus_{s_{\mathrm{tot}}=\lvert s_1-s_2\rvert}^{s_1+s_2}V_{s_{\mathrm{tot}}}$, with the dimension count $(2s_1+1)(2s_2+1)=\sum_{s_{\mathrm{tot}}}(2s_{\mathrm{tot}}+1)$, the sum of consecutive odd integers; in particular $\frac12\otimes\frac12=1\oplus0$ with $4=3+1$, and $1\otimes1=2\oplus1\oplus0$ with $9=5+3+1$. The coupled states $|s_{\mathrm{tot}},s_{\mathrm{tot},z}\rangle=\sum_{s_{1z}+s_{2z}=s_{\mathrm{tot},z}}\langle s_1,s_{1z};s_2,s_{2z}|s_{\mathrm{tot}},s_{\mathrm{tot},z}\rangle|s_1,s_{1z}\rangle|s_2,s_{2z}\rangle$ are the matrix elements of a $*$-unitary change of basis, satisfying orthogonality and completeness as statements about numbers that involve no biquaternion realisation; Wigner's closed formula reproduces every entry, and what the realisation supplies is the identification of the factor multiplets with the fundamental module and its tensor powers.

### 3. The fundamental coupling: two idempotents and the exchange operator

For $s_1=s_2=\frac12$ the coefficients $\pm\frac{1}{\sqrt2}$ are the whole table: $|1,1\rangle=\lvert\uparrow\uparrow\rangle$, $|1,0\rangle=\frac{1}{\sqrt2}(\lvert\uparrow\downarrow\rangle+\lvert\downarrow\uparrow\rangle)$, $|1,-1\rangle=\lvert\downarrow\downarrow\rangle$, $|0,0\rangle=\frac{1}{\sqrt2}(\lvert\uparrow\downarrow\rangle-\lvert\downarrow\uparrow\rangle)$, and $\tilde S_{\Psi,-}|1,1\rangle=\frac{1}{2\pi}(\lvert\downarrow\uparrow\rangle+\lvert\uparrow\downarrow\rangle)=\sqrt2\frac{1}{2\pi}|1,0\rangle$. The two coupled subspaces are the ranges of $\tilde\Pi_{\mathrm{id,sym}}=\frac14(3e_t\otimes e_t-\sum_{\imath}\vec e_{\imath}\otimes\vec e_{\imath})$ and $\tilde\Pi_{\mathrm{id,singlet}}=\frac14(e_t\otimes e_t+\sum_{\imath}\vec e_{\imath}\otimes\vec e_{\imath})$, Hermitian, idempotent, orthogonal, summing to $e_t\otimes e_t$, with traces $3$ and $1$ — the dimensions of triplet and singlet. They are the $\pm1$ spectral projectors of the exchange operator $F$, which satisfies $F^{2}=e_t\otimes e_t$ and exchanges the factors: $\tilde\Pi_{\mathrm{id,sym}}=\frac12(e_t\otimes e_t+F)$, $\tilde\Pi_{\mathrm{id,singlet}}=\frac12(e_t\otimes e_t-F)$.

### 4. The Casimir is algebraic in $F$, and the Clebsch–Gordan matrix is entangled

With $\sum_{\imath}\tilde S_{\Psi,\imath}^{(1)}\tilde S_{\Psi,\imath}^{(2)}=\frac{1}{8\pi^{2}}F-\frac{1}{16\pi^{2}}e_t\otimes e_t$, the coupling term is a linear combination of the identity and $F$, which is the algebraic reason $[F,\tilde S_{\Psi,k}]=0$: the exchange operator is central in the coupled rotation algebra. The total Casimir is $\tilde S_{\Psi}^{2}=\frac{1}{4\pi^{2}}(e_t\otimes e_t+F)=2\frac{1}{4\pi^{2}}\tilde\Pi_{\mathrm{id,sym}}+0\cdot\tilde\Pi_{\mathrm{id,singlet}}$, with eigenvalues $2\frac{1}{4\pi^{2}}$ on the triplet and $0$ on the singlet — $\frac{1}{4\pi^{2}}s_{\mathrm{tot}}(s_{\mathrm{tot}}+1)$ for $s_{\mathrm{tot}}=1,0$ — so the coupled idempotents are the spectral projectors of the total Casimir and the Clebsch–Gordan transformation is exactly the one that diagonalises $\tilde S_{\Psi}^{2}$ and $\tilde S_{\Psi,3}$ together. Ordering the bases, $U=\begin{pmatrix}1&0&0&0\\0&\frac{1}{\sqrt2}&\frac{1}{\sqrt2}&0\\0&0&0&1\\0&\frac{1}{\sqrt2}&-\frac{1}{\sqrt2}&0\end{pmatrix}$ with $U^{\dagger}U=UU^{\dagger}=I_4$; it is not a product of one-factor unitaries, since its fourth row is the maximally entangled singlet, and the local transformations $\tilde Q_1\otimes\tilde Q_2$ form $\mathrm U(2)\times\mathrm U(2)$ of real dimension $8$ inside the $\mathrm U(4)$ of real dimension $16$. Only the coupled idempotents are canonical; within each summand the diagonalisation of $\tilde S_{\Psi,3}$ is canonical once the axis is fixed, and a central phase $\exp(i\theta_{\mathrm{pha}})e_t$ remains free.

### 5. Two triplets, the recursion, and the division of labour

For $1\otimes1$ the states live in the four-fold tensor power of the spinor module: $|2,2\rangle=|1\rangle|1\rangle$, $|2,1\rangle=\frac{1}{\sqrt2}(|1\rangle|0\rangle+|0\rangle|1\rangle)$, $|2,0\rangle=\frac{1}{\sqrt6}(|1\rangle|\!-\!1\rangle+2|0\rangle|0\rangle+|\!-\!1\rangle|1\rangle)$, $|1,1\rangle=\frac{1}{\sqrt2}(|1\rangle|0\rangle-|0\rangle|1\rangle)$, $|1,0\rangle=\frac{1}{\sqrt2}(|1\rangle|\!-\!1\rangle-|\!-\!1\rangle|1\rangle)$, $|1,-1\rangle=\frac{1}{\sqrt2}(|0\rangle|\!-\!1\rangle-|\!-\!1\rangle|0\rangle)$, $|0,0\rangle=\frac{1}{\sqrt3}(|1\rangle|\!-\!1\rangle-|0\rangle|0\rangle+|\!-\!1\rangle|1\rangle)$; the quintet carries $s_{\mathrm{tot}}(s_{\mathrm{tot}}+1)=6$, the triplet $2$, the singlet $0$, in units of $\frac{1}{4\pi^{2}}$, with exchange symmetry $(-1)^{s_1+s_2-s_{\mathrm{tot}}}$: quintet and singlet symmetric, triplet antisymmetric. The coefficients satisfy raising and lowering recursions — the statement that coupled states are eigenvectors of the total ladders — which fix the whole table once one phase per multiplet is chosen; the Condon–Shortley convention takes real coefficients with the coefficient of the largest $s_{1z}$ non-negative, giving $\langle\frac12,\frac12;\frac12,-\frac12|0,0\rangle=+\frac{1}{\sqrt2}$, $\langle1,1;1,0|1,1\rangle=+\frac{1}{\sqrt2}$, $\langle1,1;1,-1|0,0\rangle=+\frac{1}{\sqrt3}$, and the recursion reproduces Wigner's formula for $s_1=s_2=1$ in all nine product entries. Not claimed as algebraic: the coefficients, their numerical values, orthogonality, completeness, recursions and phase convention are imported representation theory; neither algebraic nor theorem is the identification of $\mathbb C^{4}$ with two spin-$\frac12$ systems, which presupposes the tensor product as the description of a composite.

## Five-Sentence Summary

1. Two independent systems sit on the factors of $\mathbb B\otimes\mathbb B\cong M_4(\mathbb C)$, with vanishing cross-commutators and a total operator plus a coupling term.
2. The Clebsch–Gordan series gives $\frac12\otimes\frac12=1\oplus0$ and $1\otimes1=2\oplus1\oplus0$, with dimensions $4=3+1$ and $9=5+3+1$.
3. The coupled subspaces are the symmetric and antisymmetric idempotents of traces $3$ and $1$, the $\pm1$ projectors of the exchange operator.
4. The total Casimir is $\frac{1}{4\pi^{2}}(e_t\otimes e_t+F)$, so the exchange operator is central and the Clebsch–Gordan matrix is the entangled $*$-unitary that diagonalises it.
5. The coefficients and their recursions are imported, while the operators, idempotents and exchange operator are algebraic.

## One-Sentence Version

The framework generates the coupling — the total operators, the symmetric and antisymmetric idempotents and the central exchange operator whose projectors are the coupled subspaces — while the Clebsch–Gordan numbers themselves remain imported representation theory.

## What This Simplification Omits

- The conventions recap; the derivation of the fundamental ladder nilpotency; Wigner's closed formula in full; the open questions on canonicity of the tensor product; the notation table and further reading.

Kept: the claim; the symbol list; the two-factor construction and coupling term; the series with dimensions; the fundamental table with its idempotents and exchange operator; the Casimir eigenvalues and properties of $U$; and the $1\otimes1$ states with the recursion and Condon–Shortley convention.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
