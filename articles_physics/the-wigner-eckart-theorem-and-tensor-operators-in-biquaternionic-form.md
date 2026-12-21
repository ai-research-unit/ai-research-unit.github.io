# __The Wigner–Eckart Theorem and Tensor Operators in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-wigner-eckart-theorem-and-tensor-operators-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->
We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.


## Introduction

The coupling of two angular momenta, developed in the companion problem of the addition of angular momenta, is the kinematic half of the theory of rotations. The dynamic half is the classification of operators by how they transform, and the theorem that governs their matrix elements: the Wigner–Eckart theorem. A **tensor operator** of rank $k$ is a family of $2k+1$ operators that rotates as a multiplet of spin $k$; the theorem states that the matrix element of such an operator between two angular-momentum multiplets factorises into a Clebsch–Gordan coefficient, which carries all the dependence on the magnetic quantum numbers, and a single reduced matrix element, which carries all the dynamics.

This article presents that structure in the biquaternion framework. The framework has a distinctive contribution to make at the level of the simplest tensor operators. The **adjoint action** of the spin algebra on $\mathbb{B}$ — the map $x\mapsto[\tilde S_{\Psi,i},x]$ — is a derivation, and on the imaginary quaternion units it reproduces the three-dimensional rotation algebra exactly. The consequence is that the scalar-free Hermitian part of $\mathbb{B}$ is, under the adjoint action, an irreducible spin-$1$ multiplet: the algebra carries its own rank-$1$ tensor operator, and the split of a Hermitian element into scalar and vector parts is precisely its split into rank-$0$ and rank-$1$ pieces. The spherical components of that vector element turn out to be the ladder operators of the algebra itself.

The rest of the article is the standard theory, honestly labelled as such. The definition of a tensor operator, the Wigner–Eckart theorem, the selection rules, and the reduced-matrix-element technology are imported from the representation theory of the rotation group and are cited as standard. What the framework supplies is the arena — $\mathbb{B}$ and its tensor powers — the rank-$0$ and rank-$1$ tensor operators as algebra elements, the matrix realisation through $Ξ$, and the pairing formula that turns the reduced matrix elements into traces. The article therefore follows the pattern of the coupling article: it derives what is algebraic and transcribes what is standard, keeping the two separated.

The article is organised as follows. The next section defines tensor operators and fixes the spherical convention. The section after that works out the adjoint action and exhibits the algebra's own rank-$1$ tensor operator. The Wigner–Eckart theorem is then stated, with the selection rules and the reduced matrix element. Its content is verified explicitly in the coupled two-spin space, where the Clebsch–Gordan coefficients are known, and the reduced matrix elements of the one-particle and total spin operators are computed. Two families of examples follow: vector operators, including the corollary that within a multiplet a vector operator is proportional to the angular momentum, and rank-two operators, including the quadrupole built from the coupling of two vector operators. A short section records the trace form, and a closing section separates the algebraic from the imported content.

## Tensor Operators: Definition and Conventions

An **irreducible tensor operator of rank $k$** is a family $T_{k,\imath}$, $\mu=-k,-k+1,\dots,k$, of operators acting on the rotation multiplets, satisfying

$$
[\tilde S_{\Psi,\mathrm{tot},3},T_{k,\imath}]=\frac{1}{2\pi}\,\mu\,T_{\imath}^{(k)},\qquad
[\tilde S_{\Psi,\mathrm{tot},\pm},T_{k,\imath}]=\frac{1}{2\pi}\sqrt{(k\mp \mu)(k\pm \mu+1)}\;T_{k,\imath\pm1},
$$

with $\tilde S_{\Psi,\mathrm{tot},\pm}=\tilde S_{\Psi,\mathrm{tot},1}\pm i\tilde S_{\Psi,\mathrm{tot},2}$ and the square roots vanishing when the target index lies outside the range $-k,\dots,k$. The definition is equivalent to the rotation law

$$
\tilde U(R)\,T_{k,\imath}\,\tilde U(R)^\dagger
=\sum_{\imath_2=-k}^{k}\mathcal{D}^{(k)}_{\imath_2\imath}(R)\,T_{k,\imath_2},
\qquad
\tilde U(R)=\exp\!\left(-2\pi i\theta\,\vec u_\Phi\tilde S_{\Psi,\mathrm{tot},k}\right),
$$

where $\mathcal{D}^{(k)}$ is the $(2k+1)$-dimensional rotation matrix of spin $k$. A **scalar operator** is a rank-$0$ tensor operator, $[\tilde S_{\Psi,\mathrm{tot},k},T^{(0)}]=0$; a **vector operator** is a rank-$1$ tensor operator, with $[T_i,\tilde S_{\Psi,\mathrm{tot},j}]=i\,\frac{1}{2\pi}\,\epsilon_{\imath\jmath\ell}\,T_{\imath}$ as its defining relation.

The spherical components of a vector operator are fixed by

$$
T^{(1)}_0=T_3,\qquad
T^{(1)}_{\pm1}=\mp\tfrac{1}{\sqrt2}\left(T_1\pm iT_2\right),
$$

which satisfies the defining commutators with the minus sign convention displayed above; this is the Condon–Shortley phase convention in its operator form.

Two remarks on the framework belong here. First, a tensor operator need not be an element of $\mathbb{B}$: the definition constrains only the commutators with the angular momenta, and any operator with the right transformation law qualifies, whether it lives in the algebra, in a tensor power of it, or in the module. Second, the rank is not a property of a single operator but of a family; what is characteristic of the framework is how many ranks it can carry inside a single factor, and that question is answered by the adjoint action in the next section.

## The Adjoint Action: The Algebra's Own Tensor Operator

### The derivation

Write a general element of $\mathbb{B}$ in components, $\tilde Q=Q_te_t+Q_{\imath}\vec e_{\imath}$ with $Q_{\imath}\in\mathbb{C}$; a Hermitian element has $Q_t\in\mathbb{R}$ and $Q_{\imath}=i v_{\imath}$ with $v_{\imath}\in\mathbb{R}$, so that

$$
\tilde H_\Psi=h_t\,e_t+i v_{\imath}\vec e_{\imath},\qquad h_t,v_{\imath}\in\mathbb{R}.
$$

The **adjoint action** of the spin operators,

$$
\mathrm{ad}_{\tilde S_{\Psi,i}}(x)=[\tilde S_{\Psi,i},x]=\frac{1}{4\pi}\left[i \vec e_i,x\right],
$$

is a derivation of $\mathbb{B}$: $\mathrm{ad}_{\tilde S_{\Psi,i}}(xy)=[\tilde S_{\Psi,i},x]y+x[\tilde S_{\Psi,i},y]$. It is not a left multiplication, and this is the structural difference between the adjoint action and the module action: the algebra acts on its own elements as infinitesimal rotations, not as matrix multiplication on a column. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

On the quaternion units the derivation is computed once and for all. Using $[\vec e_i,\vec e_{\imath}]=2\epsilon_{i\imath l}\vec e_l$,

$$
[\tilde S_{\Psi,i},i\vec e_{\imath}]=\frac{1}{4\pi}\,i\,[\vec e_i,i\vec e_{\imath}]=\frac{1}{4\pi}\,i\cdot i\,[\vec e_i,\vec e_{\imath}]=-\frac{1}{2\pi}\,\epsilon_{i\imath l}\,\vec e_{l}=i^{2}\,\frac{1}{2\pi}\,\epsilon_{i\imath l}\,\vec e_{l},
$$

where the last step uses $\vec e_l=-i\,(i\vec e_l)$. In the basis of imaginary units $i\vec e_{\imath}$ of the traceless part this is the defining relation of the three-dimensional rotation representation.

### The rank-one tensor operator of the algebra

The last equation is the statement that the triple

$$
\tilde U_{\mathrm{gen},k}=i\vec e_{\imath},\qquad k=1,2,3,
$$

is a **vector operator** under the adjoint action, that is, a rank-$1$ irreducible tensor operator with components

$$
(\tilde U_{\mathrm{gen}})^{(1)}_0=i\vec e_z,\qquad
(\tilde U_{\mathrm{gen}})^{(1)}_{\pm1}=\mp\tfrac{1}{\sqrt2}\left(i\vec e_x\pm i\vec e_y\right).
$$

Two properties make this operator the natural carrier of the framework's tensor algebra. First, it is built from the generators of the algebra, so it is not an external object: the algebra contains its own vector operator. Second, its spherical components are multiples of the ladder operators,

$$
(\tilde U_{\mathrm{gen}})^{(1)}_{+1}=-2\pi \sqrt2\,\tilde S_{\Psi,+},\qquad
(\tilde U_{\mathrm{gen}})^{(1)}_{-1}=+2\pi \sqrt2\,\tilde S_{\Psi,-} ,
$$

so the raising and lowering of the adjoint multiplet are generated by the same elements $\tilde S_{\Psi,\pm}$ that raise and lower the fundamental module.

The decomposition of a Hermitian element now acquires its meaning,

$$
\tilde H_\Psi=\underbrace{h_t\,e_t}_{\text{rank }0}+\underbrace{i v_{\imath}\vec e_{\imath}}a_{\text{rank }1},
$$

and it is invariant under the adjoint action: a rotation acts trivially on the scalar part and by the vector rotation on the vector part,

$$
\tilde H_\Psi\ \longmapsto\ h_t\,e_t+i\,(Rv)_{\imath}\,\vec e_{\imath} ,
$$

with $R\in SO(3)$ the rotation matrix associated with the unit quaternion. This is the same statement as the rotor realisation of rotations in the companion article *Angular Momentum and Spin in Biquaternionic Form*, read as a statement about tensor operators: the adjoint action on $\mathbb{B}$ is the direct sum of a rank-$0$ and a rank-$1$ representation, $\mathbb{B}=\mathbb{C}e_t\oplus W$ with $W\cong V_1$ spanned by $i\vec e_x,i\vec e_y,i\vec e_z$.

The immediate consequence is a **ceiling inside the algebra**. The adjoint action of the spin algebra on $\mathbb{B}$ contains only ranks $0$ and $1$. A tensor operator of rank $k\ge2$ that is an element of a single factor of $\mathbb{B}$ does not exist; rank-$2$ operators require a product of two vector operators, hence a tensor power of the algebra, and the construction is given below. This is the tensor-operator face of the module-theoretic statement that $\mathbb{B}$ has no irreducible representation of dimension greater than two.

## The Wigner–Eckart Theorem

Let $T_{k,\imath}$ be an irreducible tensor operator of rank $k$, and let $e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}$ be the angular-momentum module weight vectors of a rotation-invariant system. Then the **Wigner–Eckart theorem** states that

$$
\boxed{\;\langle e_{s_{\mathrm{fin}},s_{\mathrm{fin},z}},T_{k,\imath}e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}\rangle_{*}
=C^{s_{\mathrm{fin}},s_{\mathrm{fin},z}}_{s_{\mathrm{tot}},s_{\mathrm{tot},z};\,k,\imath}\;T^{(k)}_{\mathrm{red}}(s_{\mathrm{fin}},s_{\mathrm{tot}})\;},
$$

where the first factor is the Clebsch–Gordan coefficient of the coupling $e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}\otimes e_{kq}\to e_{s_{\mathrm{fin}},s_{\mathrm{fin},z}}$, written as the imported scalar coefficient $C$ (not a state-space bracket), and the second is the **reduced matrix element**, a number that depends on $s_{\mathrm{tot}},s_{\mathrm{fin}},k$ and on the operator but not on $s_{\mathrm{tot},z},s_{\mathrm{fin},z},\mu$. The conventions are those of the companion problem of the coupling: the Clebsch–Gordan coefficients satisfy the Condon–Shortley phase convention, and the reduced matrix element is defined by the equation above.

The content of the theorem is the factorisation. The dependence on the magnetic quantum numbers is carried entirely by the Clebsch–Gordan coefficient, which is pure geometry; all the dynamics of the operator is compressed into one number per triple $(s_{\mathrm{fin}},k,s_{\mathrm{tot}})$. Equivalently: **for fixed $s_{\mathrm{fin}},k,s_{\mathrm{tot}}$ the ratios**

$$
\frac{\langle e_{s_{\mathrm{fin}},s_{\mathrm{fin},z}},T_{k,\imath}e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}\rangle_{*}}{C^{s_{\mathrm{fin}},s_{\mathrm{fin},z}}_{s_{\mathrm{tot}},s_{\mathrm{tot},z};\,k,\imath}}
\quad\text{(denominator nonzero)}
$$

are equal for every choice of $(s_{\mathrm{tot},z},\mu,s_{\mathrm{fin},z})$ permitted by the selection rules.

The proof is standard and short. Both sides of the claimed identity satisfy the same recursion relation obtained by commuting the tensor operator with the ladder operators. The recursion determines all the matrix elements of a given $(s_{\mathrm{fin}},k,s_{\mathrm{tot}})$ from one of them, and the claimed form satisfies it by construction; the ratio is therefore the same for every allowed triple. Equivalently, the theorem is the statement of Schur's lemma for the intertwining operators of the rotation group. The result is imported here as standard, together with the formal proof; the citations at the end of the article give the derivation.

Two selection rules follow from the Clebsch–Gordan factor and hold independently of the dynamics:

$$
\boxed{\;s_{\mathrm{fin},z}=s_{\mathrm{tot},z}+\mu,\qquad
|s_{\mathrm{tot}}-k|\le s_{\mathrm{fin}}\le s_{\mathrm{tot}}+k\;},
$$

the first from the vanishing of the Clebsch–Gordan coefficient unless the magnetic quantum numbers add, the second from the multiplet range of the coupling. For a scalar operator, $k=\mu=0$ and $C^{s_{\mathrm{fin}},s_{\mathrm{fin},z}}_{s_{\mathrm{tot}},s_{\mathrm{tot},z};\,0,0}=\delta_{s_{\mathrm{tot}} s_{\mathrm{fin}}}\delta_{m m_2}$, so the theorem reduces to the statement that a scalar operator is diagonal in the multiplets and has one reduced matrix element per $s_{\mathrm{tot}}$ — the content of Schur's lemma for the trivial representation. For a vector operator, $k=1$ and the selection rule is $\delta s_{\mathrm{tot}}\in\{-1,0,+1\}$ with $s_{\mathrm{fin},z}=s_{\mathrm{tot},z}+\mu$.

## Verification in the Coupled Two-Spin Space

The theorem can be checked against explicit matrices in the two-qubit space, where the coupled multiplets are the triplet $s_{\mathrm{tot}}=1$ and the singlet $s_{\mathrm{tot}}=0$ and the Clebsch–Gordan coefficients are known. The operator used is

$$
T^{(1)}_{\imath}=\tilde S_{\Psi,\imath}^{(1)} ,
$$

the one-particle spin of the first factor, which is a vector operator under the **total** spin because

$$
[\tilde S_{\Psi,i},\tilde S_{\Psi,j}^{(1)}]=[\tilde S_{\Psi,i}^{(1)},\tilde S_{\Psi,j}^{(1)}]=i\,\frac{1}{2\pi}\,\epsilon_{\imath\jmath\ell}\,\tilde{S}_{\Psi,k}^{(1)}.
$$

Its spherical components are those of the previous section applied to the first factor. Working in units of $\frac{1}{2\pi}$, forming the matrix elements in the coupled basis, and dividing by the Clebsch–Gordan coefficients, one finds the following.

| $(s_{\mathrm{fin}},s_{\mathrm{tot}})$ | permitted $(s_{\mathrm{tot},z},\mu,s_{\mathrm{fin},z})$ | number of nonzero matrix elements | common ratio | reduced matrix element |
|---|---|---|---|---|
| $(1,1)$ | $\mu=s_{\mathrm{fin},z}-s_{\mathrm{tot},z}$ | $6$ | $+1/\sqrt2$ | $\frac{1}{2\pi \sqrt2}$ |
| $(0,1)$ | $m+\mu=0$ | $3$ | $-\sqrt3/2$ | $-\sqrt\frac{3\,h}{4\pi}$ |
| $(1,0)$ | $\mu=s_{\mathrm{fin},z}$ | $3$ | $+1/2$ | $\frac{1}{4\pi}$ |

In every row the ratio is independent of $(s_{\mathrm{tot},z},\mu,s_{\mathrm{fin},z})$, which is the theorem. The third row uses the trivial coupling coefficient $C^{1,\mu}_{0,0;\,1,\imath}=1$.

The same computation for the **total** spin $T^{(1)}_{\imath}=\tilde S_{\Psi,\imath}$ gives a single reduced matrix element,

$$
(\tilde S_{\Psi})_{\mathrm{red}}(1,1)=\sqrt2\,\frac{1}{2\pi},
$$

whose ratio to the one-particle value $\frac{1}{2\pi \sqrt2}$ is $2$: the total spin is twice the symmetric part of the one-particle spin, exactly as $\tilde S_{\Psi,\imath}=\tilde S_{\Psi,\imath}^{(1)}+\tilde S_{\Psi,\imath}^{(2)}$ and the two terms contribute equally in the symmetric sector. All three columns are consistent with the theorem and would be impossible if the Clebsch–Gordan factorisation failed.

A last check of the theorem's content is the vanishing of matrix elements that the selection rules permit. For the one-particle operator the $(1,0)$ and $(0,1)$ entries above are nonzero, so no accidental vanishing occurs here; but a rank-$2$ operator built from the same material has no matrix element connecting $s_{\mathrm{fin}}=1$ to $s_{\mathrm{tot}}=0$, because the triangle condition $|1-2|\le s_{\mathrm{fin}}\le3$ excludes $s_{\mathrm{fin}}=0$. The selection rules, not the dynamics, decide which triples can be nonzero.

### A self-contained example: the adjoint multiplet

The two-qubit check uses the tensor product. There is also an example entirely inside a single factor, and it uses the vector operator of the previous section. On the traceless part $W=\mathrm{span}_\mathbb{C}\{i\vec e_x,i\vec e_y,i\vec e_z\}$ the adjoint action is itself the angular momentum of the adjoint representation,

$$
\mathrm{ad}_{\tilde S_{\Psi,k}}(i\vec e_l)=[\tilde S_{\Psi,k},i\vec e_l]=i\,\frac{1}{2\pi}\,\epsilon_{k l\,n_{\mathrm{idx}}}\,ie_{m},
$$

so that $\tilde S_{\Psi,\mathrm{adj},k}=\mathrm{ad}_{\tilde S_{\Psi,k}}$ on $W$ is a spin-$1$ angular momentum. The vector element $i\vec e_{\imath}$ acts on $W$ by its own adjoint action, and

$$
\mathrm{ad}_{i\vec e_k}a(i\vec e_l)=[i\vec e_{\imath},i\vec e_l]=i^2[\vec e_{\imath},\vec e_l]=-2\epsilon_{k l\,n_{\mathrm{idx}}}e_m=2i\,\epsilon_{k l\,n_{\mathrm{idx}}}(ie_m)
=4\pi\,\tilde S_{\Psi,\mathrm{adj},k}(i\vec e_l),
$$

that is, $\mathrm{ad}_{i\vec e_k}a=4\pi\tilde S_{\Psi,\mathrm{adj},k}$ as operators on $W$. The vector element $i\vec e_{\imath}$ is therefore a rank-$1$ tensor operator on $W$, proportional to the angular momentum, and the Wigner–Eckart theorem gives its reduced matrix element with no further input:

$$
(\mathrm{ad}_{ie})_{\mathrm{red}}(1,1)=4\pi\,(\tilde S_{\Psi,\mathrm{adj}})_{\mathrm{red}}(1,1)=4\pi\sqrt2 .
$$

A direct evaluation in the basis of eigenvectors of $\mathrm{ad}_{\tilde S_{\Psi,3}}$, with the spherical components $(\tilde U_{\mathrm{gen}})^{(1)}_{\imath}$ of the previous section and the $1\otimes1$ Clebsch–Gordan coefficients, confirms that the ratio of every matrix element to its Clebsch–Gordan coefficient takes the constant value $2\sqrt2$ in the Condon–Shortley $m$-basis of the adjoint multiplet; a different phase convention for the weight module vector $e_{n_{\mathrm{mag}}}$ would flip signs while leaving the modulus fixed. This is the framework's own worked example of the theorem: the operator and the multiplet lie inside the algebra and its adjoint action, and only the Clebsch–Gordan coefficients are imported.

## Examples

### Vector operators and the angular-momentum corollary

The simplest vector operator in the framework is the spin itself. On the triplet of the two-spin system the reduced matrix element is $\sqrt2\,\frac{1}{2\pi}$, computed above; on the fundamental module of a single factor, $\tilde S_{\Psi,\imath}^{(1)}$ has reduced element $\frac{1}{2\pi \sqrt2}$ when regarded as an operator on the coupled space.

A corollary of the theorem covers all vector operators at once. For $k=1$ and $s_{\mathrm{fin}}=s_{\mathrm{tot}}$, the matrix elements of any two vector operators are proportional to the same Clebsch–Gordan coefficients, so their matrix elements are proportional to one another:

$$
\langle e_{s_{\mathrm{fin}},s_{\mathrm{fin},z}},\tilde U_{\mathrm{gen},\imath}e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}\rangle_{*}
=c_{s_{\mathrm{tot}}}\,\langle e_{s_{\mathrm{fin}},s_{\mathrm{fin},z}},\tilde S_{\Psi,\mathrm{tot},\imath}e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}\rangle_{*},
\qquad
c_{s_{\mathrm{tot}}}=\frac{(\tilde U_{\mathrm{gen}})_{\mathrm{red}}(s_{\mathrm{tot}},s_{\mathrm{tot}})}{(\tilde S_{\Psi,\mathrm{tot}})_{\mathrm{red}}(s_{\mathrm{tot}},s_{\mathrm{tot}})},
$$

with $c_{s_{\mathrm{tot}}}=(\tilde U_{\mathrm{gen}})_{\mathrm{red}}(s_{\mathrm{tot}},s_{\mathrm{tot}})/(\tilde S_{\Psi,\mathrm{tot}})_{\mathrm{red}}(s_{\mathrm{tot}},s_{\mathrm{tot}})$, where the reduced matrix element of the angular momentum is $\sqrt2\,\frac{1}{2\pi}$ on the triplet in the convention used here. This is the operator form of the vector model of the atom: within a multiplet, only the component of a vector operator along $\tilde S_{\Psi,\mathrm{tot}}$ is effective. For the two-spin system it gives the familiar statement that on the triplet the one-particle spin contributes half of the total, with the transverse components projecting onto $\tilde S_{\Psi}$.

### Rank-two operators and the quadrupole

Rank-$2$ tensor operators are built by coupling two rank-$1$ operators with the Clebsch–Gordan coefficients of the coupling $1\otimes1\to2$:

$$
T^{(2)}_{\imath}=\sum_{\imath_1+\imath_2=\imath}C^{2,\mu}_{1,\imath_1;\,1,\imath_2}\,\tilde A_{\Phi,\imath_1}\tilde Q_{1,\imath_2} .
$$

Because the coupling coefficients satisfy the same recursions as the states, the resulting family satisfies the rank-$2$ commutation relations. This was checked explicitly: with $\tilde A_{\Phi}=\tilde S_{\Psi}^{(1)}$ (the one-particle spherical vector on the two-spin space) and with the $1\otimes1$ coefficients of the companion problem, the five operators $T^{(2)}_{\imath}$, $\mu=-2,\dots,2$, satisfy

$$
[\tilde S_{\Psi,3},T^{(2)}_{\imath}]=\frac{1}{2\pi}\,\mu\,T_{\imath}^{(2)},\qquad
[\tilde S_{\Psi,\pm},T^{(2)}_{\imath}]=\frac{1}{2\pi}\sqrt{(2\mp \mu)(2\pm \mu+1)}\,T^{(2)}_{\imath\pm1},
$$

as required. The same construction with the total spin $\tilde S_{\Psi}$ gives the **quadrupole operator**, whose $\mu=0$ component is

$$
\boxed{\;T^{(2)}_0=\tfrac{1}{\sqrt6}\left(2\tilde S_{\Psi,0}\tilde S_{\Psi,0}+\tilde S_{\Psi,+1}\tilde S_{\Psi,-1}+\tilde S_{\Psi,-1}\tilde S_{\Psi,+1}\right)
=\tfrac{1}{\sqrt6}\left(3\tilde S_{\Psi,3}^2-\tilde S_{\Psi}^2\right)\;},
$$

using $\tilde S_{\Psi,+1}\tilde S_{\Psi,-1}+\tilde S_{\Psi,-1}\tilde S_{\Psi,+1}=-(\tilde S_{\Psi,1}^2+\tilde S_{\Psi,2}^2)$ and $\tilde S_{\Psi,1}^2+\tilde S_{\Psi,2}^2=\tilde S_{\Psi}^2-\tilde S_{\Psi,3}^2$, where $\tilde S_{\Psi,\imath}$ denotes the spherical component of order $\mu$ and $\tilde S_{\Psi,k}$ the Cartesian component along axis $k$. On a coherent state pointing at polar angle $\theta$ — an eigenstate of the adjoint rotation with $\langle\vec S\rangle=\vec u$ — its expectation is

$$
2\,\mathrm{Sc}\!\left(\tilde Q_{\mathrm{id}}(\vec u)\,\tfrac{1}{\sqrt6}\left(3\tilde S_{\Psi,3}^2-\tilde S_{\Psi}^2\right)\right)
=\tfrac{1}{\sqrt6}\,P_2(\cos\theta),\qquad
P_2(x)=\tfrac12\left(3x^2-1\right),
$$

which was verified numerically at $\theta=0,\pi/4,\pi/3,\pi/2$ (in units of $\frac{1}{2\pi}$, where the factor $\frac{1}{4\pi^{2}}$ multiplies the expectation). This is the algebraic origin of the quadrupole deformation of a spin-$1$ system: the operator that measures it is the $\mu=0$ member of the rank-$2$ multiplet built from the spin itself, and its angular dependence is the Legendre polynomial of degree two. The same object reappears as the order parameter of a spin-$1$ condensate.

The general lesson is the one the counting predicts: the product of two rank-$1$ operators decomposes into ranks $2$, $1$ and $0$ according to $1\otimes1=2\oplus1\oplus0$, so the antisymmetric combination gives a rank-$1$ operator and the trace gives a rank-$0$ operator. Higher ranks require longer products; each factor of the product costs one more factor of the algebra, since a single factor carries only ranks $0$ and $1$.

## The Pairing and the Born Rule

The matrix elements of a tensor operator can be extracted from traces, which is the form in which the framework's Born rule is stated. For a state idempotent $\tilde Q_{\mathrm{id}}$ and an observable $\tilde H_\Psi$,

$$
2\,\mathrm{Sc}\left(\tilde Q_{\mathrm{id}}\tilde H_\Psi\right),
$$

the pairing formula of the companion articles. A matrix element $\langle e_{s_{\mathrm{fin}},s_{\mathrm{fin},z}},T_{k,\imath}e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}\rangle_{*}$ is the trace of $T_{k,\imath}$ against the matrix unit $e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}e_{s_{\mathrm{fin}},s_{\mathrm{fin},z}}^{*}$, and the reduced matrix element is therefore a trace once a normalisation is chosen. The orthogonality and completeness of the Clebsch–Gordan coefficients used in the theorem are the trace-orthogonality of the coupled idempotents of the two-spin problem, written in components.

The pairing has one practical consequence worth stating. Because the reduced matrix element is $m$-independent, it can be extracted from any single nonzero matrix element; the pairing formula then gives it as a trace, avoiding the need to fix a basis of the multiplet. In the framework this is the natural way to state the theorem, since the trace of the image and the scalar part carry the same invariant pairing, differing by the dimension, and it keeps the reduction on the algebraic side of the ledger. The price is that the Clebsch–Gordan coefficients remain imported: the trace gives the reduced element, but the geometric factor is still the rotation group's.

## What Is Algebraic and What Is Imported


**Imported.** The definition of an irreducible tensor operator and its equivalence to the rotation law; the Wigner–Eckart theorem and its proof; the selection rules; the reduced-matrix-element technology; the vector-model corollary; and the Clebsch–Gordan coefficients used to build rank-$2$ operators. These are standard results of the representation theory of the rotation group and are cited as such.

**Neither.** The identification of a physical operator — a magnetic moment, a quadrupole moment, a condensate order parameter — with a particular tensor operator is a modelling choice. The framework supplies the algebra element and the transformation law; which physical quantity it represents is input from the physics.

The pattern is the same as in the two companion problems of coupling and of two spins: the kinematics of the framework is algebraic, the representation theory of the rotation group is imported, and the two meet in the tensor operators that are elements of $\mathbb{B}$ — the scalar and the vector part of a Hermitian element.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the quantisation axis of the tensor operator, and the projection read is the magnetic weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The Wigner–Eckart theorem in the biquaternion framework is the standard factorisation of the matrix elements of an irreducible tensor operator into a Clebsch–Gordan coefficient and a reduced matrix element, applied to operators that may be elements of $\mathbb{B}$, of its tensor powers, or of the module.

The article established the following.

- **Tensor operators.** An irreducible tensor operator of rank $k$ is a family $T_{k,\imath}$, $\mu=-k,\dots,k$, with $[\tilde S_{\Psi,\mathrm{tot},3},T_{k,\imath}]=\frac{1}{2\pi}\,\mu\,T_{\imath}^{(k)}$ and $[\tilde S_{\Psi,\mathrm{tot},\pm},T_{k,\imath}]=\frac{1}{2\pi}\sqrt{(k\mp \mu)(k\pm \mu+1)}T_{k,\imath\pm1}$; a vector operator is the case $k=1$, with spherical components $T^{(1)}_0=T_3$, $T^{(1)}_{\pm1}=\mp\tfrac{1}{\sqrt2}(T_1\pm iT_2)$.
- **The algebra's own tensor operator.** The adjoint action $x\mapsto[\tilde S_{\Psi,i},x]$ is a derivation; on the imaginary units $[\tilde S_{\Psi,i},i\vec e_{\imath}]=i^{2}\,\frac{1}{2\pi}\,\epsilon_{i\imath l}\,\vec e_{l}$, so $\tilde U_{\mathrm{gen},k}=i\vec e_{\imath}$ is a rank-$1$ tensor operator with $(\tilde U_{\mathrm{gen}})^{(1)}_{\pm1}=\mp2\pi \sqrt2\tilde S_{\Psi,\pm}$. A Hermitian element splits as $\tilde H_\Psi=h_t\,e_t+iv_{\imath}\vec e_{\imath}$, a rank-$0$ plus a rank-$1$ piece, and $\mathbb{B}=\mathbb{C}e_t\oplus W$ with $W\cong V_1$ under the adjoint action.
- **The ceiling.** A single factor of $\mathbb{B}$ carries only tensor operators of ranks $0$ and $1$; rank $k\ge2$ requires a product of $k$ vector operators, hence a tensor power of the algebra.
- **The theorem.** $\langle e_{s_{\mathrm{fin}},s_{\mathrm{fin},z}},T_{k,\imath}e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}\rangle_{*}=C^{s_{\mathrm{fin}},s_{\mathrm{fin},z}}_{s_{\mathrm{tot}},s_{\mathrm{tot},z};\,k,\imath}T^{(k)}_{\mathrm{red}}(s_{\mathrm{fin}},s_{\mathrm{tot}})$, with selection rules $s_{\mathrm{fin},z}=s_{\mathrm{tot},z}+\mu$ and $|s_{\mathrm{tot}}-k|\le s_{\mathrm{fin}}\le s_{\mathrm{tot}}+k$; for $k=0$ it reduces to Schur's lemma for the trivial representation.
- **Verification.** For the one-particle spin as a vector operator under the total spin, the ratios of matrix elements to Clebsch–Gordan coefficients are $+1/\sqrt2$, $-\sqrt3/2$ and $+1/2$ for $(s_{\mathrm{fin}},s_{\mathrm{tot}})=(1,1),(0,1),(1,0)$ in units of $\frac{1}{2\pi}$, independent of $(s_{\mathrm{tot},z},\mu,s_{\mathrm{fin},z})$ in each case; for the total spin on the triplet the reduced matrix element is $\sqrt2\,\frac{1}{2\pi}$. For the algebra's own vector operator $i\vec e_{\imath}$ acting on the adjoint multiplet $W$, $\mathrm{ad}_{i\vec e_k}a=4\pi\tilde S_{\Psi,\mathrm{adj},k}$ and the reduced matrix element is $2\sqrt2$ in units of $\frac{1}{2\pi}$.
- **Examples.** Within a multiplet a vector operator is proportional to $\tilde S_{\Psi,\mathrm{tot}}$, with the constant fixed by the ratio of reduced matrix elements; coupling two vector operators by the $1\otimes1\to2$ coefficients produces a rank-$2$ tensor operator, whose $\mu=0$ member for the spin is the quadrupole $\tfrac{1}{\sqrt6}(3\tilde S_{\Psi,3}^2-\tilde S_{\Psi}^2)$, with coherent-state expectation $\tfrac{1}{\sqrt6}P_2(\cos\theta)$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $T_{k,\imath}$ | Irreducible tensor operator of rank $k$, component $\mu$ |
| $T^{(0)}$ | Scalar operator |
| $\tilde U_{\mathrm{gen},\imath}=T^{(1)}_{\imath}$ | Vector operator and its spherical components |
| $[\tilde S_{\Psi,\mathrm{tot},3},T_{k,\imath}]=\frac{1}{2\pi}\,\mu\,T_{\imath}^{(k)}$ | Weight condition |
| $[\tilde S_{\Psi,\mathrm{tot},\pm},T_{k,\imath}]=\frac{1}{2\pi}\sqrt{(k\mp \mu)(k\pm \mu+1)}T_{k,\imath\pm1}$ | Ladder condition |
| $\mathcal{D}^{(k)}_{\imath_2\imath}(R)$ | Rotation matrix of spin $k$ |
| $\mathrm{ad}_{\tilde S_{\Psi,i}}(x)=[\tilde S_{\Psi,i},x]$ | Adjoint action (a derivation) |
| $\tilde U_{\mathrm{gen},k}=i\vec e_{\imath}$ | The algebra's rank-$1$ tensor operator |
| $(\tilde U_{\mathrm{gen}})^{(1)}_{\pm1}=\mp2\pi \sqrt2\tilde S_{\Psi,\pm}$ | Its spherical components |
| $\langle e_{s_{\mathrm{fin}},s_{\mathrm{fin},z}},T_{k,\imath}e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}\rangle_{*}$ | Matrix element as module-vector pairing |
| $T^{(k)}_{\mathrm{red}}(s_{\mathrm{fin}},s_{\mathrm{tot}})$ | Reduced matrix element |
| $C^{s_{\mathrm{fin}},s_{\mathrm{fin},z}}_{s_{\mathrm{tot}},s_{\mathrm{tot},z};\,k,\imath}$ | Imported scalar Clebsch–Gordan coefficient (Condon–Shortley), not a state-space bracket |
| $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})=2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi)=2\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})$ | Scalar-part reading at normalisation (Born rule) |

## Further Reading

- E. P. Wigner, *Group Theory and Its Application to the Quantum Mechanics of Atomic Spectra* (Academic Press, 1959), for the original statement of the theorem and its representation-theoretic basis.
- M. E. Rose, *Elementary Theory of Angular Momentum* (Wiley, 1957), for tensor operators, the reduced matrix element, and the vector-model corollary.
- A. R. Edmonds, *Angular Momentum in Quantum Mechanics* (Princeton University Press, 1957), for the formal proof of the Wigner–Eckart theorem and the selection rules.
- L. C. Biedenharn and J. D. Louck, *Angular Momentum in Quantum Physics* (Addison-Wesley, 1981), for the general theory of tensor operators and the coupling of operators.
- U. Fano and G. Racah, *Irreducible Tensorial Sets* (Academic Press, 1959), for the systematic treatment of irreducible tensor sets and their matrix elements.
- J. J. Sakurai and Jim Napolitano, *Modern Quantum Mechanics* (Pearson, 2017), for the Wigner–Eckart theorem in the form used in atomic and nuclear spectroscopy.
- Albert Messiah, *Quantum Mechanics* (North-Holland, 1961), for tensor operators, the projection theorem, and the applications to multiplets.
