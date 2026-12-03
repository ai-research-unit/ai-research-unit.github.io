# __Two Spin-Half Particles in Biquaternionic Form__

----> <a href="../articles_physics_simplified/two-spin-half-particles-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Two spin-$\tfrac12$ particles form the simplest composite quantum system, and in the biquaternion framework it is also the only composite system that is built without leaving the algebra. Each particle is a fundamental module of $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$; the pair lives in the tensor-product algebra $\mathbb{B}\otimes_\mathbb{C}\mathbb{B}\cong M_4(\mathbb{C})$; and the spin operators of the pair are the sums of the one-particle operators, which are elements of $\mathbb{B}\otimes\mathbb{B}$. Everything the two-particle system does — the triplet and the singlet, the exchange splitting, the Heisenberg coupling, the reduced states — is a statement about elements of that algebra.

This article works out that system. It is the first application of the coupling machinery: the total spin operators, the four coupled states as idempotents of $\mathbb{B}\otimes\mathbb{B}$, the projectors onto the symmetric and antisymmetric subspaces, the exchange operator, the Heisenberg Hamiltonian as an algebra element with its spectrum, and the reductions of the coupled states. The companion article *Exercise: Two Spins in the Singlet State* computes the singlet alone; the companion article *The Bell Basis as the Idempotent Basis of $\mathbb{B}\otimes\mathbb{B}$* studies the four Bell idempotents; the companion article *Entangled Subsystems in the Biquaternion Framework* fixes the tensor-product arena and the reductions. This article presents the whole two-spin structure in one place and treats the coupled basis and the Bell basis as two idempotent bases of the same algebra, related by a change of basis.

The division between what is algebraic and what is imported is the same as in the addition of angular momenta. The tensor-product arena, the total operators, the coupled idempotents, the exchange operator, and the coupling term are elements of the algebra and follow from the quaternion product rule. The assumption that two particles are described by the tensor product of their state spaces is an assumption, not a theorem of the framework; it is the assumption that makes the rest possible, and it is stated as such. The identifications of the algebra with the standard Pauli-string description of two qubits are consequences of the isomorphism $\mathsf{M}_2$.

The article is organised as follows. The next section fixes the two-qubit algebra, its scalar part, and its reductions. Then the total spin operators and their Casimir are constructed, and the coupling term is evaluated in closed form. The four coupled states are exhibited as idempotents, with the projectors onto the symmetric and antisymmetric subspaces. The exchange operator is introduced, its commutation with the total spin proved, and the Heisenberg coupling solved. The reductions of the coupled states are then computed, and the coupled basis is related to the Bell basis. A closing section states what the composition assumption costs.

## The Two-Qubit Algebra

The arena is the tensor product taken over the complex scalars,

$$
\mathbb{B}\otimes_\mathbb{C}\mathbb{B}\cong M_4(\mathbb{C}),
$$

with the bilinear product $(x\otimes y)(x_2\otimes y_2)=x\,x_2\otimes y\,y_2$ and the scalar part

$$
\mathrm{Sc}(x\otimes y)=\mathrm{Sc}(x)\,\mathrm{Sc}(y),\qquad
\mathrm{Sc}(e_t)=1,\qquad \mathrm{Sc}(\vec e_{\imath})=0 ,
$$

so that $4\,\mathrm{Sc}(e_t\otimes e_t)=4$. Two elements act on different slots,

$$
\tilde S_{\Psi,k}^{(1)}=\tilde S_{\Psi,k}\otimes e_t,\qquad \tilde S_{\Psi,k}^{(2)}=e_t\otimes\tilde S_{\Psi,k} ,
$$

and therefore commute with one another,

$$
[\tilde S_{\Psi,i}^{(1)},\tilde S_{\Psi,j}^{(2)}]=0 .
$$

The isomorphism used throughout sends $e_{\imath}\otimes e_{\jmath}$ to $\mathsf{M}_2(e_{\imath})\otimes\mathsf{M}_2(e_{\jmath})$ with $\mathsf{M}_2(e_t)=I_2$ and $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$; under it $\tilde S_{\Psi,k}^{(a)}$ maps to $\frac{h}{4\pi}\sigma_{\imath}$ acting on the $a$-th factor, and the algebra $\mathbb{B}\otimes\mathbb{B}$ maps onto all of $M_4(\mathbb{C})$.

A state of the pair is a Hermitian, positive element of $\mathbb{B}\otimes\mathbb{B}$ with $\mathrm{Sc}=2^{-2}$ (unit weight, $4\,\mathrm{Sc}=1$ in the $4\times4$ image), and an observable is a Hermitian element. The pure product states are the idempotents

$$
\tilde\Pi_{\mathrm{id}}(\vec u_m)\otimes \tilde\Pi_{\mathrm{id}}(\vec u)=\tfrac{1}{4}\left(e_t\otimes e_t+i\vec u_{m,\imath}\vec e_{\imath}\otimes e_t+i e_t\otimes\vec u_le_l-\vec u_{m,\imath}\vec u_l\,\vec e_{\imath}\otimes e_l\right),
$$

where $\tilde\Pi_{\mathrm{id}}(\vec u_m)=\tfrac12(e_t+i\vec u_{m,\imath}\vec e_{\imath})$ is a one-particle idempotent. The **partial scalar parts** are

$$
\mathrm{Sc}_2(x\otimes y)=x\,\mathrm{Sc}(y),\qquad
\mathrm{Sc}_1(x\otimes y)=y\,\mathrm{Sc}(x),
$$

extended linearly; the reductions $2\,\mathrm{Sc}_2$ and $2\,\mathrm{Sc}_1$ give the reduced states of the two particles.

One structural remark belongs here. The tensor product is the composition rule the framework assumes, not one it derives; the companion articles on biquaternionic quantum physics record it among their open questions, and the companion article *Entangled Subsystems in the Biquaternion Framework* uses it directly. Everything below is a statement about $\mathbb{B}\otimes\mathbb{B}$ once that algebra is granted, and the closing section returns to the question.

## The Total Spin Operators

The total spin of the pair is the sum of the one-particle spins,

$$
\tilde S_{\Psi,\mathrm{tot},k}=\tilde S_{\Psi,k}^{(1)}+\tilde S_{\Psi,k}^{(2)}=\frac{h}{4\pi}\left(i\vec e_{\imath}\otimes e_t+e_t\otimes i\vec e_{\imath}\right),
$$

which is a Hermitian element of $\mathbb{B}_{\Psi}\otimes\mathbb{B}_{\Psi}$. Because the cross-commutators vanish, the total operators close on the same algebra as one-particle spin:

$$
[\tilde S_{\Psi,\mathrm{tot},i},\tilde S_{\Psi,\mathrm{tot},j}]=\frac{h^{2}}{16\pi^{2}}\left([ie_i,ie_j]\otimes e_t+e_t\otimes[ie_i,ie_j]\right)=i\,\frac{h}{2\pi}\,\epsilon_{\imath\jmath\ell}\,\tilde{S}_{\Psi,\mathrm{tot},k},
$$

using $[ie_i,ie_j]=2i\epsilon_{\imath\jmath\ell}\,i\vec e_{\imath}$, which follows from the quaternion product rule. The total ladder operators are

$$
\tilde S_{\Psi,\mathrm{tot},\pm}=\tilde S_{\Psi,\mathrm{tot},1}\pm  i\tilde S_{\Psi,\mathrm{tot},2}=\tilde S_{\Psi,\pm}^{(1)}+\tilde S_{\Psi,\pm}^{(2)},
\qquad
\tilde S_{\Psi,\pm}^{(a)}=\frac{h}{4\pi}\left(i\vec e_x\mp  \vec e_y\right)\ \text{on the }a\text{-th slot},
$$

and the total Casimir is

$$
\tilde S_{\Psi,\mathrm{tot}}^2=\sum_{\imath\in\{x,y,z\}}\tilde S_{\Psi,\mathrm{tot},k}^2
=\left(\tilde S_{\Psi}^{(1)}\right)^2+\left(\tilde S_{\Psi}^{(2)}\right)^2+2\sum_{\imath\in\{x,y,z\}}\tilde S_{\Psi,k}^{(1)}\tilde S_{\Psi,k}^{(2)} .
$$

The first two terms are central and known: $\left(\tilde S_{\Psi}^{(a)}\right)^2=\frac{3\,h^{2}}{16\pi^{2}}e_t\otimes e_t$. The third is the **coupling term**, and it is the only part of $\tilde S_{\Psi,\mathrm{tot}}^2$ that is not a sum of one-particle operators. It is evaluated in closed form in the next section; it turns out to be a linear combination of the identity and the exchange operator, which is what makes the two-spin system exactly solvable inside the algebra.

## The Coupling Term and the Coupled Idempotents

### The coupling term

Each summand of the coupling term factorises in the tensor product,

$$
\tilde S_{\Psi,k}^{(1)}\tilde S_{\Psi,k}^{(2)}=\frac{h^{2}}{16\pi^{2}}\,(i\vec e_{\imath})\otimes(i\vec e_{\imath})=-\frac{h^{2}}{16\pi^{2}}\,\vec e_{\imath}\otimes \vec e_{\imath} ,
$$

with no sum over $k$ on the right, because $i^2=-1$ implies $(i\vec e_{\imath})\otimes(i\vec e_{\imath})=i^2\,\vec e_{\imath}\otimes \vec e_{\imath}=-\vec e_{\imath}\otimes \vec e_{\imath}$. Summing,

$$
\sum_{\imath\in\{x,y,z\}}\tilde S_{\Psi,k}^{(1)}\tilde S_{\Psi,k}^{(2)}=-\frac{h^{2}}{16\pi^{2}}\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\otimes \vec e_{\imath} .
$$

The sum $\sum_{\imath\in\{x,y,z\}} \vec e_{\imath}\otimes \vec e_{\imath}$ is an element of the algebra that is not central but is diagonal in the tensor basis. Defining the **exchange operator**

$$
F=\tfrac{1}{2}\left(e_t\otimes e_t-\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\otimes \vec e_{\imath}\right),
$$

so that $\sum_{\imath\in\{x,y,z\}} \vec e_{\imath}\otimes \vec e_{\imath}=e_t\otimes e_t-2F$, the coupling term becomes

$$
\boxed{\;\sum_{\imath\in\{x,y,z\}}\tilde S_{\Psi,k}^{(1)}\tilde S_{\Psi,k}^{(2)}=\frac{h^{2}}{8\pi^{2}}\,F-\frac{h^{2}}{16\pi^{2}}\,e_t\otimes e_t\;}.
$$

The exchange operator is therefore the algebraic carrier of the interaction. Its properties are immediate:

$$
F^2=e_t\otimes e_t,\qquad F^{*}=F,\qquad 4\,\mathrm{Sc}(F)=2,\qquad F\ne \pm e_t\otimes e_t .
$$

The first follows from $(\vec e_{\imath}\otimes \vec e_{\imath})^2=\vec e_{\imath}^2\otimes \vec e_{\imath}^2=e_t\otimes e_t$ and the orthogonality of the contributions for distinct $k$; the second from $\vec e_{\imath}^{*}=-\vec e_{\imath}$; the third from $\mathrm{Sc}(\vec e_{\imath}\otimes \vec e_{\imath})=0$. Under $\mathsf{M}_2\otimes\mathsf{M}_2$ the exchange operator becomes $\tfrac12\left(I\otimes I+\sum_{\imath\in\{x,y,z\}}\sigma_{\imath}\otimes\sigma_{\imath}\right)$, the standard two-qubit swap.

### The coupled idempotents

Because $F$ is a Hermitian involution, its spectral projectors are

$$
\tilde\Pi_{\mathrm{id,sym}}=\tfrac{1}{2}\left(e_t\otimes e_t+F\right)=\tfrac{1}{4}\left(3\,e_t\otimes e_t-\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\otimes \vec e_{\imath}\right),
$$

$$
\tilde\Pi_{\mathrm{id,asym}}=\tfrac{1}{2}\left(e_t\otimes e_t-F\right)=\tfrac{1}{4}\left(e_t\otimes e_t+\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\otimes \vec e_{\imath}\right).
$$

They are Hermitian idempotents, orthogonal, and complete:

$$
\tilde\Pi_{\mathrm{id,sym}}^2=\tilde\Pi_{\mathrm{id,sym}},\quad \tilde\Pi_{\mathrm{id,asym}}^2=\tilde\Pi_{\mathrm{id,asym}},\quad
\tilde\Pi_{\mathrm{id,sym}}\tilde\Pi_{\mathrm{id,asym}}=0,\quad \tilde\Pi_{\mathrm{id,sym}}+\tilde\Pi_{\mathrm{id,asym}}=e_t\otimes e_t ,
$$

with $4\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id,sym}})=3$, $4\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id,asym}})=1$ and $4\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id,sym}}\tilde\Pi_{\mathrm{id,asym}})=0$. They are the projectors onto the symmetric and antisymmetric parts of the tensor square of the fundamental module, that is, onto the $s_{\mathrm{tot}}=1$ and $s_{\mathrm{tot}}=0$ coupled subspaces. The antisymmetric idempotent is the singlet idempotent of the companion article *Exercise: Two Spins in the Singlet State*, written there as $\tilde\Pi_{\mathrm{id,singlet}}$.

The total Casimir now follows in closed form. Substituting the coupling term,

$$
\boxed{\;\tilde S_{\Psi,\mathrm{tot}}^2=\frac{3\,h^{2}}{8\pi^{2}}\,e_t\otimes e_t+2\left(\frac{h^{2}}{8\pi^{2}}F-\frac{h^{2}}{16\pi^{2}}e_t\otimes e_t\right)
=\frac{h^{2}}{4\pi^{2}}\left(e_t\otimes e_t+F\right)\;},
$$

the central term being the sum of the two one-factor Casimirs $\left(\tilde S_{\Psi}^{(a)}\right)^2=\frac{3\,h^{2}}{16\pi^{2}}e_t\otimes e_t$; equivalently, since $e_t\otimes e_t+F=2\tilde\Pi_{\mathrm{id,sym}}$,

$$
\tilde S_{\Psi,\mathrm{tot}}^2=2\,\frac{h^{2}}{4\pi^{2}}\,\tilde\Pi_{\mathrm{id,sym}}+0\cdot \tilde\Pi_{\mathrm{id,asym}} .
$$

The coupled idempotents are exactly the spectral projectors of the total Casimir. This is why the coupling problem of two fundamental modules closes algebraically: the interaction term, the Casimir, and the idempotents are all functions of the single element $F$.

## The Four Coupled States as Idempotents

The spectral decomposition of $F$ has two eigenvalues, $+1$ on the triplet and $-1$ on the singlet. To separate the triplet into its three states one diagonalises $\tilde S_{\Psi,\mathrm{tot},3}$ within the symmetric subspace, whose spectral projectors are $\tilde\Pi_{\mathrm{id},+}\otimes \tilde\Pi_{\mathrm{id},+}$, $\tilde\Pi_{\mathrm{id},-}\otimes \tilde\Pi_{\mathrm{id},-}$, and their complement in $\tilde\Pi_{\mathrm{id,sym}}$. Here $i\vec e_z$ is a root of $+1$, $(i\vec e_z)^2=e_t$, and $\tilde\Pi_{\mathrm{id},+}$ and $\tilde\Pi_{\mathrm{id},-}$ are its two associated idempotents. With

$$
\tilde\Pi_{\mathrm{id},\pm}=\tfrac{1}{2}\left(e_t\pm i\vec e_z\right),
$$

the four coupled idempotents are

$$
\tilde\Pi_{\mathrm{id},1,1}=\tilde\Pi_{\mathrm{id},+}\otimes \tilde\Pi_{\mathrm{id},+},\qquad
\tilde\Pi_{\mathrm{id},1,-1}=\tilde\Pi_{\mathrm{id},-}\otimes \tilde\Pi_{\mathrm{id},-},\qquad
\tilde\Pi_{\mathrm{id},1,0}=\tilde\Pi_{\mathrm{id,sym}}-\tilde\Pi_{\mathrm{id},1,1}-\tilde\Pi_{\mathrm{id},1,-1},\qquad
\tilde\Pi_{\mathrm{id},0,0}=\tilde\Pi_{\mathrm{id,asym}} .
$$

Each is a Hermitian idempotent of unit weight, they are mutually orthogonal, and they resolve the identity:

$$
\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},r_z}}\tilde\Pi_{\mathrm{id},s'_{\mathrm{tot}},s'_{\mathrm{tot},r_z}}=\delta_{s_{\mathrm{tot}}s'_{\mathrm{tot}}}\delta_{s_{\mathrm{tot},r_z}s'_{\mathrm{tot},r_z}}\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},r_z}},\qquad
\sum_{s_{\mathrm{tot}},s_{\mathrm{tot},r_z}}\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},r_z}}=e_t\otimes e_t .
$$

Explicitly, in the tensor basis,

$$
\tilde\Pi_{\mathrm{id},1,1}=\tfrac14\left(e_t\otimes e_t+i\vec e_z\otimes e_t+ie_t\otimes \vec e_z-\vec e_z\otimes \vec e_z\right),
\qquad
\tilde\Pi_{\mathrm{id},1,-1}=\tfrac14\left(e_t\otimes e_t-i\vec e_z\otimes e_t-ie_t\otimes \vec e_z-\vec e_z\otimes \vec e_z\right),
$$

while the two remaining members are of diagonal form,

$$
\tilde\Pi_{\mathrm{id},1,0}=\tfrac{1}{4}\left(e_t\otimes e_t-\vec e_x\otimes \vec e_x-\vec e_y\otimes \vec e_y+\vec e_z\otimes \vec e_z\right),
$$

$$
\tilde\Pi_{\mathrm{id},0,0}=\tfrac{1}{4}\left(e_t\otimes e_t+\vec e_x\otimes \vec e_x+\vec e_y\otimes \vec e_y+\vec e_z\otimes \vec e_z\right).
$$

The two are of the diagonal form $\tfrac14\sum_{\imath}\epsilon_{\imath} e_{\imath}\otimes e_{\imath}$ with $\epsilon_0=1$ and $\epsilon_1\epsilon_2\epsilon_3=+1$: they are two of the four Bell idempotents of the companion article *The Bell Basis as the Idempotent Basis of $\mathbb{B}\otimes\mathbb{B}$*, namely those with $\epsilon=(-1,-1,+1)$ and $\epsilon=(+1,+1,+1)$. The states $\tilde\Pi_{\mathrm{id},1,\pm1}$ are single product idempotents and are not of diagonal form. The coupled basis and the Bell basis are two idempotent bases of the same algebra and are related by a Hadamard change of basis, discussed below.

**Remark.** The sign pattern $\epsilon=(-1,-1,+1)$ of $\tilde\Pi_{\mathrm{id},1,0}$ is also the pattern of an invertible element of the underlying quaternion order. The one-particle element

$$
Q=\tfrac12(e_t-\vec e_x-\vec e_y+\vec e_z)
$$

is invertible in the Hurwitz order and has order six, with $Q^2=-Q^*$ and $Q^3=-e_t$; the four patterns with $\epsilon_0=+1$ and $\epsilon_1\epsilon_2\epsilon_3=+1$ are four of the eight elements of order six in the binary tetrahedral group of invertibles. The groups of invertibles of the quaternion orders, their element orders and their cyclic subgroups are the subject of *Quaternion Orders and Finite Groups of Invertibles*, §*The Elements of Order Six*; the idempotent basis above uses none of that beyond the sign pattern.

The action of the total spin operators is the expected one. On the idempotents the diagonal operators act by multiplication,

$$
\tilde S_{\Psi,\mathrm{tot},3}\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},z}}=\frac{h}{2\pi}\,s_{\mathrm{tot},z}\,\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},z}},\qquad
\tilde S_{\Psi,\mathrm{tot}}^2\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},z}}=\frac{h^{2}}{4\pi^{2}}\,s_{\mathrm{tot}}\,(s_{\mathrm{tot}}+1)\,\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},z}},\qquad
\tilde S_{\Psi,\mathrm{tot},\pm} \tilde\Pi_{\mathrm{id,asym}}=0 ,
$$

while the ladder operators move between the states, $\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},z}}$ being the idempotent of $|s_{\mathrm{tot}},s_{\mathrm{tot},z}\rangle$:

$$
\tilde S_{\Psi,+}|1,-1\rangle=\frac{h}{2\pi}\sqrt2\,|1,0\rangle,\qquad
\tilde S_{\Psi,+}|1,0\rangle=\frac{h}{2\pi}\sqrt2\,|1,1\rangle,\qquad
\tilde S_{\Psi,+}|1,1\rangle=0,\qquad
\tilde S_{\Psi,\mathrm{tot},\pm}|0,0\rangle=0 ,
$$

which is the standard triplet ladder in algebraic form. The last relation is the algebraic statement that the singlet is annihilated by the total ladder operators.

## The Exchange Operator and the Antisymmetry of the Singlet

The exchange operator exchanges the two factors. On a product idempotent,

$$
F\,(\tilde\Pi_{\mathrm{id}}(\vec u_m)\otimes \tilde\Pi_{\mathrm{id}}(\vec u))F=\tilde\Pi_{\mathrm{id}}(\vec u)\otimes \tilde\Pi_{\mathrm{id}}(\vec u_m),
$$

and on the product basis vectors, under $\mathsf{M}_2\otimes\mathsf{M}_2$, it acts as the swap $|a\rangle|b\rangle\mapsto|b\rangle|a\rangle$. It therefore commutes with the total spin operators,

$$
[F,\tilde S_{\Psi,\mathrm{tot},k}]=0,\qquad k=1,2,3 ,
$$

which is immediate from the closed form of the coupling term and which can also be verified directly from $F=\tfrac12(e_t\otimes e_t-\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\otimes \vec e_{\imath})$ using the quaternion product rule. The exchange operator is thus a **central element of the coupled rotation algebra**: it commutes with $\tilde S_{\Psi,\mathrm{tot},1},\tilde S_{\Psi,\mathrm{tot},2},\tilde S_{\Psi,\mathrm{tot},3}$ and hence with every function of them, in particular with $\tilde S_{\Psi,\mathrm{tot}}^2$. The commutation is the algebraic reason that the exchange quantum number and the total spin are simultaneously diagonal.

The singlet is antisymmetric under exchange and the triplet members are symmetric:

$$
F\,\tilde\Pi_{\mathrm{id,asym}}=-\tilde\Pi_{\mathrm{id,asym}},\qquad F\,\tilde\Pi_{\mathrm{id,sym}}=+\tilde\Pi_{\mathrm{id,sym}},\qquad
F\,\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},z}}=(-1)^{1-s_{\mathrm{tot}}}\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},z}} .
$$

The factor $(-1)^{1-s_{\mathrm{tot}}}$ is the two-particle instance of the general rule $(-1)^{s_1+s_2-s_{\mathrm{tot}}}$ for the exchange symmetry of a coupled multiplet: for two spin-$\tfrac12$ objects the singlet is antisymmetric, and this is what makes it the unique state of vanishing total spin.

Two further algebraic properties of the coupled idempotents are worth recording, because they connect the exchange structure to the zero divisors of the algebra. The ladder operators are nilpotent, and the idempotents they connect are zero divisors of $\mathbb{B}\otimes\mathbb{B}$: for any two distinct coupled idempotents $\tilde\Pi_{\mathrm{id}},\tilde\Pi_{\mathrm{id,other}}$ one has $\tilde\Pi_{\mathrm{id}}\,\tilde\Pi_{\mathrm{id,other}}=0$ with both factors nonzero, so each is a zero divisor, and the singlet $\tilde\Pi_{\mathrm{id,asym}}$ in particular satisfies $\tilde\Pi_{\mathrm{id,asym}}(e_t\otimes e_t-\tilde\Pi_{\mathrm{id,asym}})=0$. The singlet is at once the antisymmetric idempotent, the state of vanishing total spin, and a zero divisor of the two-qubit algebra.

## The Heisenberg Coupling

The exchange structure determines the spectrum of any two-particle interaction built from the total spin. The **Heisenberg coupling** is

$$
\tilde H_\Psi=-J_{\mathrm{ex}}\sum_{\imath\in\{x,y,z\}}\tilde S_{\Psi,k}^{(1)}\tilde S_{\Psi,k}^{(2)},
\qquad J_{\mathrm{ex}}\ \text{the exchange constant},
$$

the standard isotropic exchange; written in the algebra, using the coupling term,

$$
\tilde H_\Psi=-J_{\mathrm{ex}}\left(\frac{h^{2}}{8\pi^{2}}F-\frac{h^{2}}{16\pi^{2}}e_t\otimes e_t\right)
=-\frac{h^{2}\,J_{\mathrm{ex}}}{8\pi^{2}}\,F+\frac{h^{2}\,J_{\mathrm{ex}}}{16\pi^{2}}\,e_t\otimes e_t .
$$

This is a Hermitian element of $\mathbb{B}_{\Psi}\otimes\mathbb{B}_{\Psi}$ — a legitimate observable — and its spectral decomposition is immediate from that of $F$, on using $F=\tilde\Pi_{\mathrm{id,sym}}-\tilde\Pi_{\mathrm{id,asym}}$ and $e_t\otimes e_t=\tilde\Pi_{\mathrm{id,sym}}+\tilde\Pi_{\mathrm{id,asym}}$:

$$
\tilde H_\Psi=-\frac{h^{2}\,J_{\mathrm{ex}}}{8\pi^{2}}\left(\tilde\Pi_{\mathrm{id,sym}}-\tilde\Pi_{\mathrm{id,asym}}\right)+\frac{h^{2}\,J_{\mathrm{ex}}}{16\pi^{2}}\left(\tilde\Pi_{\mathrm{id,sym}}+\tilde\Pi_{\mathrm{id,asym}}\right)
=-\frac{h^{2}\,J_{\mathrm{ex}}}{16\pi^{2}}\,\tilde\Pi_{\mathrm{id,sym}}+\frac{3\,h^{2}\,J_{\mathrm{ex}}}{16\pi^{2}}\,\tilde\Pi_{\mathrm{id,asym}} .
$$

The eigenvalues are therefore

$$
E_{\text{triplet}}=-\frac{h^{2}\,J_{\mathrm{ex}}}{16\pi^{2}}\quad\text{(multiplicity 3)},\qquad
E_{\text{singlet}}=+\frac{3\,h^{2}\,J_{\mathrm{ex}}}{16\pi^{2}}\quad\text{(multiplicity 1)},
$$

with the **singlet–triplet splitting**

$$
\boxed{\;\delta E=E_{\text{singlet}}-E_{\text{triplet}}=\frac{h^{2}}{4\pi^{2}}\,J_{\mathrm{ex}}}.
$$

For $J_{\mathrm{ex}}>0$ the ferromagnetic case the triplet lies lower; for $J_{\mathrm{ex}}<0$ the antiferromagnetic case the singlet lies lower. Both signs are realised in nature — the triplet lies below in the two-electron system of an $s$-band ferromagnet, the singlet below in a molecular antiferromagnet — and the framework's contribution is only to express the Hamiltonian and its spectrum as algebra elements; the sign of $J_{\mathrm{ex}}$ is dynamical input.

The result can be checked without the idempotent machinery. The eigenvector equation in the form

$$
\tilde S_{\Psi,\mathrm{tot}}^2=\left(\tilde S_{\Psi}^{(1)}+\tilde S_{\Psi}^{(2)}\right)^2
=2\sum_{\imath\in\{x,y,z\}}\tilde S_{\Psi,k}^{(1)}\tilde S_{\Psi,k}^{(2)}+\frac{3\,h^{2}}{8\pi^{2}}e_t\otimes e_t
$$

gives $\sum_{\imath\in\{x,y,z\}}\tilde S_{\Psi,k}^{(1)}\tilde S_{\Psi,k}^{(2)}=\tfrac12\left(\tilde S_{\Psi,\mathrm{tot}}^2-\frac{3\,h^{2}}{8\pi^{2}}e_t\otimes e_t\right)$, so that $\tilde H_\Psi=-\tfrac{J_{\mathrm{ex}}}{2}\left(\tilde S_{\Psi,\mathrm{tot}}^2-\frac{3\,h^{2}}{8\pi^{2}}e_t\otimes e_t\right)$ and the eigenvalues are $-\tfrac{J_{\mathrm{ex}}}{2}\left(2\,\frac{h^{2}}{4\pi^{2}}-\frac{3\,h^{2}}{8\pi^{2}}\right)=-\frac{h^{2}\,J_{\mathrm{ex}}}{16\pi^{2}}$ on the triplet and $-\tfrac{J_{\mathrm{ex}}}{2}\left(0-\frac{3\,h^{2}}{8\pi^{2}}\right)=+\frac{3\,h^{2}\,J_{\mathrm{ex}}}{16\pi^{2}}$ on the singlet. The two routes agree.

## The Reductions and the Reduced States

The coupled states are not all of the same kind, and the reduction makes the distinction algebraic. For the two outer triplet members, which are product idempotents,

$$
2\,\mathrm{Sc}_2\!\left(\tilde\Pi_{\mathrm{id},1,1}\right)=2\,\mathrm{Sc}_2\!\left(\tilde\Pi_{\mathrm{id},+}\otimes \tilde\Pi_{\mathrm{id},+}\right)=\tilde\Pi_{\mathrm{id},+}\,2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},+})=\tilde\Pi_{\mathrm{id},+} ,
$$

since $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},\pm})=\mathrm{Sc}(e_t)=\tfrac12\cdot2=1$. So the reduced state of $\tilde\Pi_{\mathrm{id},1,1}$ is the pure state $\tilde\Pi_{\mathrm{id},+}$; the same holds for $\tilde\Pi_{\mathrm{id},1,-1}$ with $\tilde\Pi_{\mathrm{id},-}$.

For the two diagonal-form idempotents the computation is a single line. Because $\tilde\Pi_{\mathrm{id},1,0}$ and $\tilde\Pi_{\mathrm{id},0,0}$ are sums of diagonal tensor terms,

$$
2\,\mathrm{Sc}_2\!\left(\tilde\Pi_{\mathrm{id},1,0}\right)=\tfrac{1}{4}\left(2\,\mathrm{Sc}(e_t)e_t+\sum_{\imath\in\{x,y,z\}}\epsilon_{\imath}\,2\,\mathrm{Sc}(\vec e_{\imath})\vec e_{\imath}\right)=\tfrac{1}{4}\cdot 2\,e_t=\tfrac{1}{2}\,e_t ,
$$

and likewise $2\,\mathrm{Sc}_2(\tilde\Pi_{\mathrm{id},0,0})=2\,\mathrm{Sc}_1(\tilde\Pi_{\mathrm{id},0,0})=\tfrac12 e_t$ and $2\,\mathrm{Sc}_1(\tilde\Pi_{\mathrm{id},1,0})=\tfrac12 e_t$. The reduced state of both $\tilde\Pi_{\mathrm{id},1,0}$ and $\tilde\Pi_{\mathrm{id},0,0}$ is the **maximally mixed** state of the one-particle system, the centre of the Bloch ball, of purity

$$
2\,\mathrm{Sc}\!\left(\tfrac{1}{2}e_t\cdot\tfrac{1}{2}e_t\right)=\tfrac{1}{4}\,2\,\mathrm{Sc}(e_t)=\tfrac12 .
$$

The three triplet members therefore fall into two classes: $\tilde\Pi_{\mathrm{id},1,\pm1}$ are product states with pure reduced states, while $\tilde\Pi_{\mathrm{id},1,0}$ is a correlated state with maximally mixed reduced states, exactly like the singlet $\tilde\Pi_{\mathrm{id},0,0}$. The middle triplet state and the singlet share the same reduced data and differ only in their correlations; this is the algebraic content of the statement that the reduced density matrix does not determine the state of a composite. The informational interpretation of these correlations — their entropy, their discord, their use as a resource — belongs to the informational subcategory and is not taken up here.

## Relation to the Bell Basis

The coupled idempotents and the four Bell idempotents are two orthogonal families of minimal idempotents resolving the identity of $\mathbb{B}\otimes\mathbb{B}$; they are two idempotent bases in the sense of the companion article *The Bell Basis as the Idempotent Basis of $\mathbb{B}\otimes\mathbb{B}$*, related by a $*$-unitary change of basis.

The singlet belongs to both bases: $\tilde\Pi_{\mathrm{id},0,0}=\tilde\Pi_{\mathrm{id},\epsilon}$ with $\epsilon=(+1,+1,+1)$, which is the singlet idempotent $\tilde\Pi_{\mathrm{id,singlet}}$ of the companion articles. The middle triplet member $\tilde\Pi_{\mathrm{id},1,0}$ is the Bell idempotent with $\epsilon=(-1,-1,+1)$, the state $|\tilde{Ξ}_\rangle$. The two remaining Bell idempotents are the idempotents associated with the states $\tfrac{1}{\sqrt2}\left(|\!\uparrow\uparrow\rangle\pm|\!\downarrow\downarrow\rangle\right)$, they involve off-diagonal matrix units linking the extreme product states, and are not members of the coupled multiplet.

The two bases are distinguished by what they diagonalise. The coupled basis diagonalises the total Casimir $\tilde S_{\Psi,\mathrm{tot}}^2$ and the total $\tilde S_{\Psi,\mathrm{tot},3}$. The Bell basis diagonalises the two commuting involutions

$$
\sigma_1\otimes\sigma_1,\qquad \sigma_3\otimes\sigma_3 ,
$$

whose four eigenvalue pairs $(s_1,s_3)\in\{\pm1\}^2$ label the four Bell states: $(+,+)$ for $\tfrac{1}{\sqrt2}(|\!\uparrow\uparrow\rangle+|\!\downarrow\downarrow\rangle)$, $(+,-)$ for $\tfrac{1}{\sqrt2}(|\!\uparrow\downarrow\rangle+|\!\downarrow\uparrow\rangle)$, $(-,+)$ for $\tfrac{1}{\sqrt2}(|\!\uparrow\uparrow\rangle-|\!\downarrow\downarrow\rangle)$, and $(-,-)$ for the singlet. Both are complete sets of commuting observables, and they are related by a fixed $*$-unitary rotation — the Hadamard transformation on the pair of outer states — which is not a product of one-particle operations, since it maps a product state to a Bell state. The two-spin system therefore carries, already at this level, two inequivalent physical questions — "what is the total spin" and "which Bell state is it" — whose answers are bases of the same algebra.

## Why $\mathbb{B}\otimes\mathbb{B}$ Is Not a Biquaternion Algebra

**The tensor product of two biquaternion algebras is sixteen real dimensional, and sixteen is not a division algebra.** As an algebra

$$
\mathbb{B}\otimes_{\mathbb R}\mathbb{B}\ \cong\ M_{4}(\mathbb R)\ \cong\ M_{2}(\mathbb H),
$$

so the product has zero divisors that neither factor has: a product of two elements can vanish with neither factor vanishing. **The composition of two one-particle descriptions is therefore not itself a one-particle description**, and no relabelling inside $\mathbb{B}$ repairs it.

**The multi-qubit boundary is exactly this failure.** $n$ qubits need $(\mathbb C^{2})^{\otimes n}$, whose operator algebra is $M_{2^{n}}(\mathbb C)$; the biquaternion algebra supplies the case $n=1$ and nothing beyond it. **The obstruction is dimensional rather than interpretive**, which is why this section's assumption of composition has to be an assumption: the algebra does not contain the tensor product, and the coupling term is written by hand in the product space rather than derived inside the factor.

## The Assumption of Composition

Everything above rests on one assumption that the framework does not derive: that two spin-$\tfrac12$ particles are described by the tensor product $\mathbb{B}\otimes\mathbb{B}$ of their algebras. The algebra is available; the state space $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$ with its scalar part is well defined; the reductions are natural. But whether the composition of two fundamental systems is *forced* by the structure of $\mathbb{B}$, or is a further postulate, is one of the open questions recorded by the companion articles on biquaternionic quantum physics. Nothing in this article depends on the answer, and every statement is a statement about the algebra $\mathbb{B}\otimes\mathbb{B}$ once granted.

Two consequences of the assumption are worth naming because they are structural rather than dynamical. First, the composition rule doubles the module dimension: two fundamental modules give a four-dimensional space, and $n$ of them give $2^n$. The framework therefore composes into powers of two and into nothing else; a three-level system cannot be built from fundamental modules, which is the algebraic ceiling examined in the companion problem of the third level. Second, the local operations — the elements $\tilde U_1\otimes\tilde U_2$ — form a proper subgroup of the unitaries of the composite algebra, so the composite carries a notion of locality that the algebra alone does not supply. Both facts are consequences of the tensor-product assumption as much as of the algebra.

## The Singlet Is Not a Single Quaternion

Because the framework composes into $\mathbb{B}\otimes\mathbb{B}$ and not into $\mathbb{B}$, a single element of $\mathbb{B}$ can never be an entangled pair. It is worth stating this explicitly, because a source in the literature (Obojska, *Journal of Physics Communications* **2** (2018) 085021) presents the unit quaternion

$$
Q=\tfrac{1}{2}(1-\vec e_x-\vec e_y+\vec e_z)
$$

as one particle of a singlet, reading the pair $\{Q,Q^*\}$ as one singlet and $\{-Q,-Q^*\}$ as another, and saying that each generator "contains complete information about the whole system". The quaternion itself is exactly what the source says it is. Its powers are $Q^2=-Q^*$, $Q^3=-e_t$, $Q^4=-Q$, $Q^5=Q^*$, $Q^6=e_t$, so $Q$ generates a cyclic group of order six in $Sp(1)$ — the preimage of the order-three rotation group — and the rotation angle is $2\pi/3$ for both $Q$ and $Q^*$, with a common axis line and opposite senses. That group-theoretic content belongs to *Quaternion Orders and Finite Groups of Invertibles*. What fails is the identification with a state. Read as a two-qubit vector in the basis order $|00\rangle,|01\rangle,|10\rangle,|11\rangle$, the quaternion has components $(c_1,c_2,c_3,c_4)=\tfrac12(1,-1,-1,1)$, and the product-state test $c_1c_4=c_2c_3$ holds: $\tfrac12\cdot\tfrac12=\tfrac14=(-\tfrac12)(-\tfrac12)$. Its concurrence is zero, and it represents the product state $\tfrac12(|\!\uparrow\rangle-|\!\downarrow\rangle)\otimes(|\!\uparrow\rangle-|\!\downarrow\rangle)$, not the antisymmetric singlet $\tilde\Pi_{\mathrm{id},0,0}$ of this article. The $4\times4$ matrix argument of the source is the left regular representation of the quaternion — its action on $\mathbb{H}\cong\mathbb{R}^4$ — and its non-factorisation is a property of the multiplication operator, not of the Schmidt rank of the vector. The contrast between a state vector in $\mathbb{C}^4\cong\mathbb{B}$ and a state operator in $\mathbb{B}\otimes\mathbb{B}$ is set out in *The Bell Basis as the Idempotent Basis of $\mathbb{B}\otimes\mathbb{B}$*.

## Summary

Two spin-$\tfrac12$ particles in the biquaternion framework are described by the tensor-product algebra $\mathbb{B}\otimes_\mathbb{C}\mathbb{B}\cong M_4(\mathbb{C})$, with total spin operators $\tilde S_{\Psi,\mathrm{tot},k}=\tilde S_{\Psi,k}^{(1)}+\tilde S_{\Psi,k}^{(2)}$ and the reductions $2\,\mathrm{Sc}_1,2\,\mathrm{Sc}_2$.

The article established the following.

- **Total spin and its Casimir.** $[\tilde S_{\Psi,\mathrm{tot},i},\tilde S_{\Psi,\mathrm{tot},j}]=i\,\frac{h}{2\pi}\,\epsilon_{\imath\jmath\ell}\,\tilde{S}_{\Psi,\mathrm{tot},k}$, and
  $$\tilde S_{\Psi,\mathrm{tot}}^2=\frac{h^{2}}{4\pi^{2}}\left(e_t\otimes e_t+F\right)=2\,\frac{h^{2}}{4\pi^{2}}\,\tilde\Pi_{\mathrm{id,sym}},$$
  where $F=\tfrac12(e_t\otimes e_t-\sum_{\imath\in\{x,y,z\}} \vec e_{\imath}\otimes \vec e_{\imath})$ is the exchange operator.
- **The coupling term.** $\sum_{\imath\in\{x,y,z\}}\tilde S_{\Psi,k}^{(1)}\tilde S_{\Psi,k}^{(2)}=\frac{h^{2}}{8\pi^{2}}F-\frac{h^{2}}{16\pi^{2}}e_t\otimes e_t$, so the interaction between the two spins is carried by the exchange operator; equivalently $[F,\tilde S_{\Psi,\mathrm{tot},k}]=0$, whence $F$ is central in the coupled rotation algebra.
- **The coupled idempotents.** $\tilde\Pi_{\mathrm{id,sym}}=\tfrac14(3e_t\otimes e_t-\sum_{\imath\in\{x,y,z\}} \vec e_{\imath}\otimes \vec e_{\imath})$ of $4\,\mathrm{Sc}=3$ and $\tilde\Pi_{\mathrm{id,asym}}=\tfrac14(e_t\otimes e_t+\sum_{\imath\in\{x,y,z\}} \vec e_{\imath}\otimes \vec e_{\imath})$ of $4\,\mathrm{Sc}=1$, Hermitian, orthogonal, complete; they are the $\pm1$ spectral projectors of $F$ and the spectral projectors of $\tilde S_{\Psi,\mathrm{tot}}^2$, with $\tilde S_{\Psi,\mathrm{tot}}^2=2\,\frac{h^{2}}{4\pi^{2}}\,\tilde\Pi_{\mathrm{id,sym}}$.
- **The four coupled idempotents.** $\tilde\Pi_{\mathrm{id},1,\pm1}=\tilde\Pi_{\mathrm{id},\pm}\otimes \tilde\Pi_{\mathrm{id},\pm}$, $\tilde\Pi_{\mathrm{id},1,0}=\tilde\Pi_{\mathrm{id,sym}}-\tilde\Pi_{\mathrm{id},1,1}-\tilde\Pi_{\mathrm{id},1,-1}$, $\tilde\Pi_{\mathrm{id},0,0}=\tilde\Pi_{\mathrm{id,asym}}$; they are minimal Hermitian idempotents of unit weight resolving the identity, and the total spin acts on them by $\tilde S_{\Psi,\mathrm{tot},3}\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},z}}=\frac{h}{2\pi}\,s_{\mathrm{tot},z}\,\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},z}}$, $\tilde S_{\Psi,\mathrm{tot}}^2\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},z}}=\frac{h^{2}}{4\pi^{2}}\,s_{\mathrm{tot}}\,(s_{\mathrm{tot}}+1)\,\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},z}}$, $\tilde S_{\Psi,\mathrm{tot},\pm} \tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},z}}=\frac{h}{2\pi}\sqrt{(s_{\mathrm{tot}}\mp s_{\mathrm{tot},z})(s_{\mathrm{tot}}\pm s_{\mathrm{tot},z}+1)}\,|s_{\mathrm{tot}},s_{\mathrm{tot},z}\pm1\rangle\langle  s_{\mathrm{tot}},s_{\mathrm{tot},z}|$.
- **Exchange symmetry.** $F \tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},z}}=(-1)^{1-s_{\mathrm{tot}}}\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},z}}$: the singlet is antisymmetric, the triplet symmetric; the singlet is annihilated by the total ladder operators and is a zero divisor of the two-qubit algebra.
- **The Heisenberg coupling.** For $\tilde H_\Psi=-J_{\mathrm{ex}}\sum_{\imath\in\{x,y,z\}}\tilde S_{\Psi,k}^{(1)}\tilde S_{\Psi,k}^{(2)}$, the eigenvalues are $-\frac{h^{2}\,J_{\mathrm{ex}}}{16\pi^{2}}$ on the triplet and $+\frac{3\,h^{2}\,J_{\mathrm{ex}}}{16\pi^{2}}$ on the singlet, with splitting $\frac{h^{2}}{4\pi^{2}}\,J_{\mathrm{ex}}$; the Hamiltonian is the algebra element $\tilde H_\Psi=-\frac{h^{2}\,J_{\mathrm{ex}}}{8\pi^{2}}F+\frac{h^{2}\,J_{\mathrm{ex}}}{16\pi^{2}}e_t\otimes e_t$.
- **Reduced states.** $2\,\mathrm{Sc}_2(\tilde\Pi_{\mathrm{id},1,\pm1})=\tilde\Pi_{\mathrm{id},\pm}$ are pure; $2\,\mathrm{Sc}_2(\tilde\Pi_{\mathrm{id},1,0})=2\,\mathrm{Sc}_2(\tilde\Pi_{\mathrm{id},0,0})=\tfrac12 e_t$ are maximally mixed. The middle triplet member and the singlet are indistinguishable by their reduced states.
- **Two idempotent bases.** The coupled basis and the Bell basis are two orthogonal families of minimal idempotents of the same algebra, sharing the singlet and related by a Hadamard rotation.

All of this is a statement about $\mathbb{B}\otimes\mathbb{B}$; it presupposes the tensor-product composition rule, which the framework assumes rather than derives.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}\otimes_\mathbb{C}\mathbb{B}\cong M_4(\mathbb{C})$ | Two-qubit algebra |
| $\mathrm{Sc}(x\otimes y)=\mathrm{Sc}(x)\mathrm{Sc}(y)$ | Scalar part on the tensor product; a full contraction pays $4$ |
| $\mathrm{Sc}_1,\mathrm{Sc}_2$ | Partial scalar parts; the reductions are $2\,\mathrm{Sc}_1$ and $2\,\mathrm{Sc}_2$ |
| $\tilde S_{\Psi,k}=\frac{h}{4\pi}i\vec e_{\imath}$ | One-particle spin operators |
| $\tilde S_{\Psi,k}^{(1)}=\tilde S_{\Psi,k}\otimes e_t,\ \tilde S_{\Psi,k}^{(2)}=e_t\otimes\tilde S_{\Psi,k}$ | Factor spin operators |
| $\tilde S_{\Psi,\mathrm{tot},k}=\tilde S_{\Psi,k}^{(1)}+\tilde S_{\Psi,k}^{(2)}$ | Total spin |
| $\tilde S_{\Psi,\mathrm{tot},\pm}=\tilde S_{\Psi,\mathrm{tot},1}\pm i\tilde S_{\Psi,\mathrm{tot},2}$ | Total ladder operators |
| $\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec e_z)$ | One-particle idempotents |
| $F=\tfrac12(e_t\otimes e_t-\sum_{\imath\in\{x,y,z\}} \vec e_{\imath}\otimes \vec e_{\imath})$ | Exchange operator |
| $\tilde\Pi_{\mathrm{id,sym}},\tilde\Pi_{\mathrm{id,asym}}$ | Triplet and singlet idempotents |
| $\tilde\Pi_{\mathrm{id},s_{\mathrm{tot}},s_{\mathrm{tot},z}}$ | Coupled idempotents, $s_{\mathrm{tot}}\in\{1,0\}$ |
| $\tilde H_\Psi=-J_{\mathrm{ex}}\sum_{\imath\in\{x,y,z\}}\tilde S_{\Psi,k}^{(1)}\tilde S_{\Psi,k}^{(2)}$ | Heisenberg coupling |
| $J_{\mathrm{ex}}$ | Exchange constant (ferromagnetic $J_{\mathrm{ex}}>0$) |
| $\mathsf{M}_2(e_t)=I_2,\ \mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$ | Matrix isomorphism |

## Further Reading

- J. J. Sakurai and Jim Napolitano, *Modern Quantum Mechanics* (Pearson, 2017), for the addition of two spin-$\tfrac12$ systems, the triplet and singlet states, and the exchange interaction.
- Albert Messiah, *Quantum Mechanics* (North-Holland, 1961), for the two-spin system, the singlet–triplet structure, and the spin-exchange operator.
- Claude Cohen-Tannoudji, Bernard Diu, and Franck Laloë, *Quantum Mechanics* (Wiley, 1977), for the two-spin problem, the coupled basis, and the exchange interaction in the two-electron atom.
- Asher Peres, *Quantum Theory: Concepts and Methods* (Kluwer, 1995), for the density-matrix formalism, partial traces, and the reduced states of a composite system.
- Daniel C. Mattis, *The Theory of Magnetism Made Simple* (World Scientific, 2006), for the Heisenberg exchange Hamiltonian, its spectrum, and the ferromagnetic–antiferromagnetic dichotomy.
- Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information* (Cambridge University Press, 2000), for the two-qubit algebra, the swap operator, and the standard idempotent bases of the two-qubit space.
- R. P. Feynman, R. B. Leighton, and M. Sands, *The Feynman Lectures on Physics*, Vol. III (Addison-Wesley, 1965), for the two-spin system, the exchange splitting, and the algebraic treatment of the singlet and triplet.
- Lidia Obojska, "Bi-particle entanglement and its quaternion representation," *Journal of Physics Communications* **2** (2018) 085021, for the unit quaternion whose product-state defect is recorded in *The Singlet Is Not a Single Quaternion*.
