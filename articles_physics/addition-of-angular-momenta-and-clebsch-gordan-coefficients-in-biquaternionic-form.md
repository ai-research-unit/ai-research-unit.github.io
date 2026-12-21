# __Addition of Angular Momenta and Clebsch–Gordan Coefficients in Biquaternionic Form__

----> <a href="../articles_physics_simplified/addition-of-angular-momenta-and-clebsch-gordan-coefficients-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The angular-momentum algebra inside the biquaternion framework is fixed once and for all, and the first section below restates it in the algebra's notation: the commutation relations $[\tilde S_{\Psi,\mathrm{tot},i},\tilde S_{\Psi,\mathrm{tot},j}]=i\,\frac{1}{2\pi}\,\epsilon_{\imath\jmath\ell}\,\tilde{S}_{\Psi,\mathrm{tot},k}$, the Casimir $\tilde S_{\Psi,\mathrm{tot}}^2$, the ladder operators, the spin-$\tfrac12$ realisation $\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_{\imath}$ in $\mathbb{B}_{\Psi}$, and the observation that two spin-$\tfrac12$ degrees of freedom combine in the tensor-product algebra $\mathbb{B}\otimes_\mathbb{C}\mathbb{B}\cong M_4(\mathbb{C})$. The case that uses the machinery end to end is the one the relativistic hydrogen article needs — one spin-$\tfrac12$ coupled to an orbital angular momentum, with $L$ in the scalar slot and the total Casimir no longer a scalar — and that article states it in the form it uses, with the spin–orbit operator's eigenvalues. The coupling of two algebraic spin factors, recorded there only in passing, is the case this article takes up.

This article develops that remark into the general machinery. Its subject is the **addition of angular momenta and the Clebsch–Gordan coefficients** as they appear inside the biquaternion framework: the coupled operators, the coupled basis, the decomposition of a tensor product of rotation multiplets, and the explicit coefficients for the two cases the framework itself supports, $\tfrac12\otimes\tfrac12$ and $1\otimes1$.

The distinction between what is algebraic and what is imported runs through everything below and is worth stating at the outset. The Clebsch–Gordan coefficients are pure numbers; they belong to the representation theory of the rotation group and are independent of any particular realisation of the spin operators. What the biquaternion framework supplies is three things: the spin-$\tfrac12$ factor as the fundamental module of $\mathbb{B}$, with its operators $\tilde S_{\Psi,k}$ as elements of $\mathbb{B}_{\Psi}$; the two-factor arena $\mathbb{B}\otimes\mathbb{B}$, in which a composite of two fundamental systems lives; and the identification of the $s=1$ and $s=0$ coupled subspaces with the symmetric and antisymmetric parts of the tensor square, which are canonically defined subspaces of the algebra. What the framework does not supply is a module of any dimension other than two. The algebra $\mathbb{B}\cong M_2(\mathbb{C})$ has a unique simple module, so it realises $s=0$ and $s_{\mathrm{tot}}=\tfrac12$ as modules and reaches $s\ge1$ only through tensor products, symmetric powers, or the adjoint action. The coupling of two spin-$\tfrac12$ factors is therefore the central case, and the coupling of two spin-$1$ factors is available only because each spin-$1$ factor is itself built from two fundamental ones. The case that needs no tensor product at all is the algebra itself: $\mathbb{B}\cong V_{1/2}\otimes V_{1/2}=V_1\oplus V_0$, with the two projectors $\tfrac12(\mathrm{id}\pm\natural)$ built from the natural conjugation, and that split is stated and proved in the mathematics' *The Clebsch–Gordan Decomposition of the Biquaternion Algebra*. It is the case $\tfrac12\otimes\tfrac12$ read on the algebra rather than on the tensor square, and it is the one in which the coefficients cost nothing.

The article is organised as follows. The next section recalls the angular-momentum algebra and fixes the notation for the coupled problem. The section after that sets up two independent systems inside $\mathbb{B}\otimes\mathbb{B}$ and defines the total operators. Then the Clebsch–Gordan series is stated and its dimension count checked. The two cases are then worked out: $\tfrac12\otimes\tfrac12$, where the coupled idempotents are the symmetric and antisymmetric idempotents of the tensor square and the coefficients are obtained by a one-line ladder computation; and $1\otimes1$, where the coefficients are tabulated. The following section treats the Clebsch–Gordan transformation as an element of the algebra and identifies the sense in which it is not a product of one-factor transformations. The recursion relations satisfied by the coefficients and the Condon–Shortley phase convention are then recorded, and a closing section separates the algebraic content from the imported content.

## The Angular-Momentum Algebra in Biquaternion Form

The conventions are those of the companion articles: the algebra, the invertibles, the sectors and the conjugations are those of *Algebra and Element Conventions* and *Physics Units and Common Elements Conventions*, and none is restated here.

An angular momentum is a triple of Hermitian elements $\tilde S_{\Psi,\mathrm{tot},1},\tilde S_{\Psi,\mathrm{tot},2},\tilde S_{\Psi,\mathrm{tot},3}\in\mathbb{B}_{\Psi}$ satisfying

$$
[\tilde S_{\Psi,\mathrm{tot},i},\tilde S_{\Psi,\mathrm{tot},j}]=i\,\frac{1}{2\pi}\,\epsilon_{\imath\jmath\ell}\,\tilde{S}_{\Psi,\mathrm{tot},k}.
$$

The **Casimir** and the **ladder operators** are

$$
\tilde S_{\Psi,\mathrm{tot}}^2=\sum_{\imath\in\{x,y,z\}}\tilde S_{\Psi,\mathrm{tot},k}^2,\qquad
\tilde S_{\Psi,\mathrm{tot},\pm}=\tilde S_{\Psi,\mathrm{tot},1}\pm i\tilde S_{\Psi,\mathrm{tot},2} ,
$$

and they satisfy the standard relations

$$
[\tilde S_{\Psi,\mathrm{tot}}^2,\tilde S_{\Psi,\mathrm{tot},k}]=0,\qquad
[\tilde S_{\Psi,\mathrm{tot},3},\tilde S_{\Psi,\mathrm{tot},\pm}]=\pm \frac{1}{2\pi}\,\tilde{S}_{\Psi,\mathrm{tot},\pm},\qquad
[\tilde S_{\Psi,\mathrm{tot},+},\tilde S_{\Psi,\mathrm{tot},-}]=2\,\frac{1}{2\pi}\,\tilde{S}_{\Psi,\mathrm{tot},3}.
$$

The ladder operators are not Hermitian and do not lie in $\mathbb{B}_{\Psi}$: they satisfy $\tilde S_{\Psi,\mathrm{tot},\pm}^{*}=\tilde S_{\Psi,\mathrm{tot},\mp}$, so that $\tilde S_{\Psi,\mathrm{tot},\pm}^{*}\ne\tilde S_{\Psi,\mathrm{tot},\pm}$ and $\tilde S_{\Psi,\mathrm{tot},\pm}$ lies in the full algebra. The Casimir may be written

$$
\tilde S_{\Psi,\mathrm{tot}}^2=\tilde S_{\Psi,\mathrm{tot},3}^2+\tfrac{1}{2}\left(\tilde S_{\Psi,\mathrm{tot},+}\tilde S_{\Psi,\mathrm{tot},-}+\tilde S_{\Psi,\mathrm{tot},-}\tilde S_{\Psi,\mathrm{tot},+}\right).
$$

The simultaneous weight module vectors $e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}$ of $\tilde S_{\Psi,\mathrm{tot}}^2$ and $\tilde S_{\Psi,\mathrm{tot},3}$ are defined by

$$
\tilde S_{\Psi,\mathrm{tot}}^2 e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}=\frac{1}{4\pi^{2}}\,s_{\mathrm{tot}}\,(s_{\mathrm{tot}}+1)e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}},\qquad
\tilde S_{\Psi,\mathrm{tot},3} e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}=\frac{1}{2\pi}\,s_{\mathrm{tot},z}e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}},\qquad  s_{\mathrm{tot},z}=-s_{\mathrm{tot}},-s_{\mathrm{tot}}+1,\dots,s_{\mathrm{tot}},
$$

and the ladder operators act by

$$
\tilde S_{\Psi,\mathrm{tot},\pm} e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}=\frac{1}{2\pi}\sqrt{(s_{\mathrm{tot}}\mp s_{\mathrm{tot},z})(s_{\mathrm{tot}}\pm s_{\mathrm{tot},z}+1)}\;e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}\pm1}  .
$$

For the fundamental case $s_{\mathrm{tot}}=\tfrac12$ the algebra supplies the operators as algebra elements,

$$
\tilde S_{\Psi,k}=\frac{1}{4\pi}\,i\vec e_{\imath}\in\mathbb{B}_{\Psi},
$$

with $[\tilde S_{\Psi,i},\tilde S_{\Psi,j}]=i\,\frac{1}{2\pi}\,\epsilon_{\imath\jmath\ell}\,\tilde{S}_{\Psi,k}$ following from the quaternion product rule $\vec e_{\imath} \vec e_{\jmath}=-\delta_{\imath\jmath}e_t+\sum_{\imath}\epsilon_{\imath\jmath k}\vec e_{\imath}$ together with $i^2=-1$. The ladder combinations are

$$
\tilde S_{\Psi,\pm}=\tilde S_{\Psi,1}\pm  i\tilde S_{\Psi,2}=\frac{1}{4\pi}\left(i\vec e_x\mp  \vec e_y\right),
$$

and they are **nilpotent and null in the biquaternion norm**,

$$
\tilde S_{\Psi,\pm}^2=0,\qquad \langle\tilde S_{\Psi,\pm}\rangle_{\natural}=\tilde S_{\Psi,\pm}\tilde S_{\Psi,\pm}^{\natural}=0 ,
$$

so the raising and lowering operators of the fundamental module are zero divisors of $\mathbb{B}$. The Casimir is the central element

$$
\tilde S_{\Psi}^2=\frac{3}{16\pi^{2}}e_t ,
$$

the value $\frac{1}{4\pi^{2}}\,s\,(s+1)$ with $s=\tfrac12$. The spin eigenstates are the idempotents $\tilde Q_{\mathrm{id}}(\pm\vec u)=\tfrac12(e_t\pm i\vec u)$, on which $\sum_{\imath\in\{x,y,z\}} \vec u_{\imath}\tilde S_{\Psi,k}$ has the eigenvalues $\pm\frac{1}{4\pi}$. Under the isomorphism $\mathsf{M}_2$ of the companion articles, $\mathsf{M}_2(e_t)=I_2$, $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$, and $\tilde S_{\Psi,k}$ maps to $\frac{1}{4\pi}\sigma_{\imath}$.

The material point for what follows is that the fundamental module of $\mathbb{B}$ is two-dimensional, so the operators above are the only spin operators the algebra carries internally. Composite angular momenta require more than one factor of the algebra.

## Coupling Two Independent Systems

Two independent systems are placed on the two factors of the tensor-product algebra

$$
\mathbb{B}\otimes_\mathbb{C}\mathbb{B}\cong M_4(\mathbb{C}),
$$

with the two factors acting on the separate slots,

$$
\tilde S_{\Psi,1,k}=\tilde S_{\Psi,k}\otimes e_t,\qquad
\tilde S_{\Psi,2,k}=e_t\otimes \tilde S_{\Psi,k} .
$$

Because the products act on different slots, the cross-commutators vanish,

$$
[\tilde S_{\Psi,1,i},\tilde S_{\Psi,2,j}]=0 ,
$$

and each factor satisfies its own commutation relations. The **total angular momentum** is the sum

$$
\tilde S_{\Psi,\mathrm{tot},k}=\tilde S_{\Psi,1,k}+\tilde S_{\Psi,2,k} ,
$$

which again satisfies $[\tilde S_{\Psi,\mathrm{tot},i},\tilde S_{\Psi,\mathrm{tot},j}]=i\,\frac{1}{2\pi}\,\epsilon_{\imath\jmath\ell}\,\tilde{S}_{\Psi,\mathrm{tot},k}$, as a direct computation using the vanishing of the cross-commutators shows. Its Casimir is

$$
\tilde S_{\Psi,\mathrm{tot}}^2=\tilde S_{\Psi,1}^2+\tilde S_{\Psi,2}^2+2\sum_{\imath\in\{x,y,z\}}\tilde S_{\Psi,1,k}\tilde S_{\Psi,2,k} ,
$$

where $\tilde S_{\Psi,a}^2=\sum_{\imath\in\{x,y,z\}}(\tilde S_{\Psi,a,k})^2$. The last term is the **coupling term**; it is the only term that is not a sum of one-factor operators.

The coupled weight module vectors $e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}$ are by definition the simultaneous weight vectors of $\tilde S_{\Psi,\mathrm{tot}}^2$ and $\tilde S_{\Psi,\mathrm{tot},3}$ in the tensor-product module. The product weight module vectors $e_{s_1,s_{1z}}\otimes e_{s_2,s_{2z}}$ are weight vectors of $\tilde S_{\Psi,\mathrm{tot},3}$ with eigenvalue $\frac{1}{2\pi}\,(s_{1z}+s_{2z})$, but not of $\tilde S_{\Psi,\mathrm{tot}}^2$ unless $s_1=0$ or $s_2=0$; the coupling term mixes them. The change from the product basis, in which $\tilde S_{\Psi,1,3}$ and $\tilde S_{\Psi,2,3}$ are diagonal, to the coupled basis, in which $\tilde S_{\Psi,\mathrm{tot}}^2$ and $\tilde S_{\Psi,\mathrm{tot},3}$ are diagonal, is the Clebsch–Gordan transformation.

For the spin factors the two-factor space is the algebra $\mathbb{B}\otimes\mathbb{B}$ itself. Its trace is the product of the factor traces,

$$
\mathrm{Tr}\bigl(\mathsf M_2(x)\otimes\mathsf M_2(y)\bigr)=\mathrm{Tr}_\mathbb{B}\mathsf M_2(x)\,\mathrm{Tr}_\mathbb{B}\mathsf M_2(y),\qquad \mathrm{Tr}_\mathbb{B}\mathsf M_2(e_t)=2,\quad \mathrm{Tr}_\mathbb{B}\mathsf M_2(\vec e_{\imath})=0 ,
$$

so that $\mathrm{Tr}\bigl(\mathsf M_2(e_t)\otimes\mathsf M_2(e_t)\bigr)=4$. A product state is represented by the idempotent

$$
P_{\vec u_m}\otimes P_{\vec u}
=\tfrac14\left(e_t\otimes e_t+i\vec u_{m,\imath}\vec e_{\imath}\otimes e_t+i e_t\otimes\vec u_{\jmath}\vec e_{\jmath}-\vec u_{m,\imath}\vec u_{\jmath}\,\vec e_{\imath}\otimes\vec e_{\jmath}\right),
$$

which is Hermitian of trace one; the four product idempotents of the spin-$\tfrac12$ basis are $\tilde Q_{\mathrm{id}}(\pm\vec u_z)\otimes \tilde Q_{\mathrm{id}}(\pm\vec u_z)$.

One caution belongs here, because it is the reason the tensor product is an assumption rather than a theorem. For a non-commutative algebra, the tensor product of two left $\mathbb{B}$-modules is not naturally a left $\mathbb{B}$-module; the companion article *Modules over the Biquaternion Algebra* records the point. What does act on $\mathbb{B}\otimes\mathbb{B}$ is the algebra $\mathbb{B}\otimes\mathbb{B}$ itself, together with its diagonal subgroup. The total angular momenta $\tilde S_{\Psi,\mathrm{tot},k}=\tilde S_{\Psi,1,k}+\tilde S_{\Psi,2,k}$ generate the diagonal copy of the rotation algebra, and the coupled states are multiplets of that diagonal algebra. They are not elements of a $\mathbb{B}$-module. This is the structural reason that higher spins enter the framework through the group rather than through the algebra, and it is taken up again in the closing sections.

## The Clebsch–Gordan Series

Let $V_{s_{\mathrm{tot}}}$ denote the rotation multiplet of spin $s_{\mathrm{tot}}$, $s_{\mathrm{tot}}\in\tfrac12\mathbb{Z}_{\geq0}$, of complex dimension $2s_{\mathrm{tot}}+1$: the representation carried by the module weight vectors $e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}$ with $s_{\mathrm{tot},z}=-s_{\mathrm{tot}},\dots,s_{\mathrm{tot}}$, and the irreducible module of highest weight $2s_{\mathrm{tot}}$ in the labelling of the companion article *The Lorentz Group in Biquaternionic Form: Structure and Representations*. For the polynomial representations of the rotation group the decomposition of a tensor product — the **Clebsch–Gordan series** — is

$$
\boxed{\;V_{s_1}\otimes V_{s_2}\;\cong\;\bigoplus_{s_{\mathrm{tot}}=|s_1-s_2|}^{s_1+s_2}V_{s_{\mathrm{tot}}}\;},
$$

the coupled spin running in unit steps from $s_1+s_2$ down to $|s_1-s_2|$. The dimension count is the product of the factor dimensions,

$$
(2s_1+1)(2s_2+1)=\sum_{s_{\mathrm{tot}}=|s_1-s_2|}^{s_1+s_2}(2s_{\mathrm{tot}}+1),
$$

which is the standard sum of consecutive odd integers. For two fundamental multiplets and for two triplets,

$$
\tfrac12\otimes\tfrac12=1\oplus0,\qquad 4=3+1 ,
$$

$$
1\otimes1=2\oplus1\oplus0,\qquad 9=5+3+1 .
$$

This is the Clebsch–Gordan rule of the companion article *The Lorentz Group in Biquaternionic Form: Structure and Representations*, whose representations of the rotation algebra are the same $V_{s_{\mathrm{tot}}}$; in its polynomial form the rule is the statement that $V_{1/2}^{\otimes2}\cong V_1\oplus V_0$ and $V_{1/2}^{\otimes3}\cong V_{3/2}\oplus2V_{1/2}$.

The coupled states are the linear combinations

$$
e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}=\sum_{s_{1z}+s_{2z}=s_{\mathrm{tot},z}}C^{s_{\mathrm{tot}},s_{\mathrm{tot},z}}_{s_1,s_{1z};\,s_2,s_{2z}}\,e_{s_1,s_{1z}}\otimes e_{s_2,s_{2z}} ,
$$

where the symbol is the **Clebsch–Gordan coefficient**, an imported scalar number (it is written as the ordinary coefficient $C$ and is not a state-space pairing of this framework). The coefficients vanish unless $s_{\mathrm{tot},z}=s_{1z}+s_{2z}$ and $s_{\mathrm{tot}}$ lies in the range above. They are the matrix elements of the $*$-unitary change of basis between the product basis and the coupled basis, and therefore satisfy the orthogonality and completeness relations

$$
\sum_{s_{1z},s_{2z}}C^{s_{\mathrm{tot}},s_{\mathrm{tot},z}}_{s_1,s_{1z};\,s_2,s_{2z}}C^{s_{\mathrm{tot,II}},s_{\mathrm{tot,II},z}}_{s_1,s_{1z};\,s_2,s_{2z}}=\delta_{s_{\mathrm{tot}},s_{\mathrm{tot,II}}}\delta_{s_{\mathrm{tot},z},s_{\mathrm{tot,II},z}} ,
$$

$$
\sum_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}C^{s_{\mathrm{tot}},s_{\mathrm{tot},z}}_{s_1,s_{1z};\,s_2,s_{2z}}C^{s_{\mathrm{tot}},s_{\mathrm{tot},z}}_{s_1,s_{1z,\mathrm{II}};\,s_2,s_{2z,\mathrm{II}}}=\delta_{s_{1z},s_{1z,\mathrm{II}}}\delta_{s_{2z},s_{2z,\mathrm{II}}} .
$$

Both relations are statements about numbers; neither involves the biquaternion realisation. What the realisation supplies is the identification of the factor multiplets with the fundamental module and its tensor powers.

The closed expression, Wigner's formula, is

$$
\begin{aligned}
C^{s_{\mathrm{tot}},s_{\mathrm{tot},z}}_{s_1,s_{1z};\,s_2,s_{2z}}
&=\delta_{s_{\mathrm{tot},z},\,s_{1z}+s_{2z}}\,
\sqrt{\frac{(2s_{\mathrm{tot}}+1)\,(s_1+s_2-s_{\mathrm{tot}})!\,(s_1-s_2+s_{\mathrm{tot}})!\,(-s_1+s_2+s_{\mathrm{tot}})!}{(s_1+s_2+s_{\mathrm{tot}}+1)!}}\\[4pt]
&\quad\times\sqrt{(s_1+s_{1z})!\,(s_1-s_{1z})!\,(s_2+s_{2z})!\,(s_2-s_{2z})!\,(s_{\mathrm{tot}}+s_{\mathrm{tot},z})!\,(s_{\mathrm{tot}}-s_{\mathrm{tot},z})!}\\[4pt]
&\quad\times\sum_{\imath\in\{x,y,z\}}\frac{(-1)^k}{k!\,(s_1+s_2-s_{\mathrm{tot}}-k)!\,(s_1-s_{1z}-k)!\,(s_2+s_{2z}-k)!\,(s_{\mathrm{tot}}-s_2+s_{1z}+k)!\,(s_{\mathrm{tot}}-s_1-s_{2z}+k)!},
\end{aligned}
$$

the sum running over all integers $k$ for which every factorial has a non-negative argument. The formula is quoted here as the standard closed form, not as a biquaternion result; it reproduces every entry of the tables below.

## The Coupling of Two Fundamental Systems

### The coupled states

Take $s_1=s_2=\tfrac12$, so that the product basis is

$$
e_{\uparrow\uparrow},\quad e_{\uparrow\downarrow},\quad e_{\downarrow\uparrow},\quad e_{\downarrow\downarrow},
$$

with $\tilde S_{\Psi,3}$ eigenvalues $+\frac{1}{2\pi},0,0,-\frac{1}{2\pi}$. The Clebsch–Gordan series gives a triplet $s_{\mathrm{tot}}=1$ and a singlet $s_{\mathrm{tot}}=0$,

$$
e_{1,1}=e_{\uparrow\uparrow},\qquad
e_{1,0}=\tfrac{1}{\sqrt2}\left(e_{\uparrow\downarrow}+e_{\downarrow\uparrow}\right),\qquad
e_{1,-1}=e_{\downarrow\downarrow},
$$

$$
e_{0,0}=\tfrac{1}{\sqrt2}\left(e_{\uparrow\downarrow}-e_{\downarrow\uparrow}\right).
$$

The coefficients $\pm\tfrac{1}{\sqrt2}$ are the whole of the $\tfrac12\otimes\tfrac12$ table.

The lowest triplet state is obtained from the highest by the ladder operator $\tilde S_{\Psi,-}=\tilde S_{\Psi,1,-}+\tilde S_{\Psi,2,-}$. In the biquaternion realisation $\tilde S_{\Psi,-}=\frac{1}{4\pi}(i\vec e_x+\vec e_y)$, and with $\mathsf{M}_2(\tilde S_{\Psi,-})=\frac{1}{2\pi}\,\sigma_{-}$ one has $\sigma_-e_\uparrow=e_\downarrow$ and $\sigma_-e_\downarrow=0$. Hence

$$
\tilde S_{\Psi,-}e_{1,1}=\frac{1}{2\pi}\left(e_{\downarrow\uparrow}+e_{\uparrow\downarrow}\right)=\sqrt{2}\,\frac{1}{2\pi}e_{1,0},
$$

which is the relation $\tilde S_{\Psi,-}e_{1,1}=\frac{1}{2\pi}\sqrt{(1+1)(1-1+1)}e_{1,0}$ read off from the general formula. The orthogonal combination is the singlet, and $\tilde S_{\Psi,\pm}e_{0,0}=0$ because the rotation-invariant (total-spin-zero) combination is annihilated by both ladder operators.

### The coupled idempotents

The two coupled subspaces are the symmetric and antisymmetric parts of the tensor square. In the algebra $\mathbb{B}\otimes\mathbb{B}$ they are the ranges of the two idempotents

$$
\boxed{\;\tilde\Pi_{\mathrm{id,sym}}=\tfrac{1}{4}\left(3\,e_t\otimes e_t-\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\otimes \vec e_{\imath}\right),\qquad
\tilde\Pi_{\mathrm{id,singlet}}=\tfrac{1}{4}\left(e_t\otimes e_t+\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\otimes \vec e_{\imath}\right)\;}.
$$

Both are Hermitian; both are idempotent; they are orthogonal and sum to the identity,

$$
\tilde\Pi_{\mathrm{id,sym}}^2=\tilde\Pi_{\mathrm{id,sym}},\qquad \tilde\Pi_{\mathrm{id,singlet}}^2=\tilde\Pi_{\mathrm{id,singlet}},\qquad \tilde\Pi_{\mathrm{id,sym}}\tilde\Pi_{\mathrm{id,singlet}}=0,\qquad \tilde\Pi_{\mathrm{id,sym}}+\tilde\Pi_{\mathrm{id,singlet}}=e_t\otimes e_t ,
$$

and their traces are $3$ and $1$, the dimensions of the triplet and the singlet:

$$
4\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id,sym}})=3,\qquad 4\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id,singlet}})=1 .
$$

The antisymmetric idempotent is the singlet idempotent of the companion article *The Bell Basis as the Idempotent Basis of $\mathbb{B}\otimes\mathbb{B}$*, written there as $\tilde\Pi_{\mathrm{id,singlet}}=\tfrac14(e_t\otimes e_t+\sum_{\imath\in\{x,y,z\}} \vec e_{\imath}\otimes \vec e_{\imath})$; the symmetric idempotent is its complement, of rank three. The two are the spectral projectors of the **exchange operator**

$$
F=\tfrac{1}{2}\left(e_t\otimes e_t-\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\otimes \vec e_{\imath}\right),
$$

which satisfies $F^2=e_t\otimes e_t$ and $F^{*}=F$, and which exchanges the two factors on the product idempotents. Indeed

$$
\tilde\Pi_{\mathrm{id,sym}}=\tfrac{1}{2}\left(e_t\otimes e_t+F\right),\qquad
\tilde\Pi_{\mathrm{id,singlet}}=\tfrac{1}{2}\left(e_t\otimes e_t-F\right),
$$

so the coupled idempotents of the fundamental coupling are the $\pm1$ spectral projectors of the exchange operator. Under $\mathsf{M}_2\otimes\mathsf{M}_2$ the exchange operator maps to the standard swap, $F\mapsto\tfrac12(I\otimes I+\sum_{\imath\in\{x,y,z\}}\sigma_{\imath}\otimes\sigma_{\imath})$, whose action on a product module basis vector is $e_a\otimes e_b\mapsto e_b\otimes e_a$.

### The Casimir and the coupling term

The coupling term of the total Casimir can be evaluated in closed form. With $\tilde S_{\Psi,k}^{(1)}\tilde S_{\Psi,k}^{(2)}=\frac{1}{16\pi^{2}}(i\vec e_{\imath})\otimes(i\vec e_{\imath})=-\frac{1}{16\pi^{2}}\,\vec e_{\imath}\otimes \vec e_{\imath}$ and no sum over $k$ on the right,

$$
\sum_{\imath\in\{x,y,z\}}\tilde S_{\Psi,k}^{(1)}\tilde S_{\Psi,k}^{(2)}=-\frac{1}{16\pi^{2}}\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\otimes \vec e_{\imath}
=\frac{1}{8\pi^{2}}F-\frac{1}{16\pi^{2}}\,e_t\otimes e_t ,
$$

using $\sum_{\imath\in\{x,y,z\}} \vec e_{\imath}\otimes \vec e_{\imath}=e_t\otimes e_t-2F$. The coupling term is therefore a **linear combination of the identity and the exchange operator**, which is the algebraic reason that the exchange operator commutes with the total angular momentum:

$$
[\tilde S_{\Psi,k},F]=0,\qquad k=1,2,3 .
$$

The total Casimir is

$$
\tilde S_{\Psi}^2=\frac{3}{8\pi^{2}}e_t\otimes e_t+2\left(\frac{1}{8\pi^{2}}F-\frac{1}{16\pi^{2}}e_t\otimes e_t\right)
=\frac{1}{4\pi^{2}}\left(e_t\otimes e_t+F\right),
$$

where the central term is the sum of the two one-factor Casimirs, $\frac{3}{16\pi^{2}}e_t\otimes e_t$ from each factor. Its eigenvalues on the two coupled subspaces follow from the eigenvalues of $F$:

$$
\tilde S_{\Psi}^2\big|_{s_{\mathrm{tot}}=1}=2\,\frac{1}{4\pi^{2}},\qquad  \tilde S_{\Psi}^2\big|_{s_{\mathrm{tot}}=0}=0 ,
$$

that is, $\frac{1}{4\pi^{2}}\,s_{\mathrm{tot}}\,(s_{\mathrm{tot}}+1)$ with $s_{\mathrm{tot}}=1$ and $s_{\mathrm{tot}}=0$. The same result is obtained more directly by writing $\tilde S_{\Psi}^2=\tfrac12(\tilde S_{\Psi,+}\tilde S_{\Psi,-}+\tilde S_{\Psi,-}\tilde S_{\Psi,+})+\tilde S_{\Psi,3}^2$ and acting on the four product states; the two computations agree. In the form of a spectral decomposition,

$$
\boxed{\;\tilde S_{\Psi}^2=2\,\frac{1}{4\pi^{2}}\,\tilde\Pi_{\mathrm{id,sym}}+0\cdot \tilde\Pi_{\mathrm{id,singlet}}\;},
$$

which exhibits the coupled idempotents as the spectral projectors of the total Casimir and shows that the Clebsch–Gordan transformation is exactly the transformation that diagonalises $\tilde S_{\Psi}^2$ and $\tilde S_{\Psi,3}$ simultaneously.

## The Clebsch–Gordan Transformation Inside the Algebra

Ordering the product basis as $\left(e_{\uparrow\uparrow},e_{\uparrow\downarrow},e_{\downarrow\uparrow},e_{\downarrow\downarrow}\right)$ and the coupled basis as $\left(e_{1,1},e_{1,0},e_{1,-1},e_{0,0}\right)$, the coefficients of the previous section assemble into the matrix

$$
U=\begin{pmatrix}
1&0&0&0\\[2pt]
0&\tfrac{1}{\sqrt2}&\tfrac{1}{\sqrt2}&0\\[2pt]
0&0&0&1\\[2pt]
0&\tfrac{1}{\sqrt2}&-\tfrac{1}{\sqrt2}&0
\end{pmatrix},
\qquad
U^\dagger U=UU^\dagger=I_4 ,
$$

whose rows are the coupled states and whose columns are the product states. As an element of $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$ it is $*$-unitary in the matrix sense, $U U^\dagger=e_t\otimes e_t$, and it is a legitimate element of the two-qubit algebra: every $4\times 4$ matrix is.

Two properties of $U$ are worth recording, because they are the algebraic face of the entanglement of the coupled basis.

First, **$U$ is not a product of one-factor unitaries.** The entanglement is visible in its rows: the fourth row is the singlet

$$
e_{0,0}=\tfrac{1}{\sqrt2}\left(e_{\uparrow\downarrow}-e_{\downarrow\uparrow}\right),
$$

which is maximally entangled in the product basis and is therefore not a product vector, while the rows of a product $*$-unitary $\tilde Q_1\otimes\tilde Q_2$ are the tensor products of the rows of $\tilde Q_1$ and of $\tilde Q_2$, hence product vectors in every row. No product $*$-unitary can have the singlet among its rows, so $U\neq\tilde Q_1\otimes\tilde Q_2$. Equivalently, the idempotents $\tilde\Pi_{\mathrm{id,sym}}$ and $\tilde\Pi_{\mathrm{id,singlet}}$ are not of product form. The Clebsch–Gordan transformation of two fundamental systems is therefore not a rotation of one factor; it is a genuinely two-factor transformation.

Second, the local transformations form a proper subgroup. The elements $\tilde Q_1\otimes\tilde Q_2$ with $\tilde Q_a\in\mathbb{B}$ $*$-unitary constitute $\mathrm{U}(2)\times \mathrm{U}(2)$, of real dimension $8$, inside the $\mathrm{U}(4)$ of the two-qubit algebra, of real dimension $16$. The Clebsch–Gordan transformation lies in the complement of the local subgroup, in the sense that it changes the entanglement of the basis while preserving the total angular momentum.

The transformation is not unique as a matrix. Only the coupled *idempotents* are canonical: the decomposition $\mathbb{C}^4=\mathrm{sym}^2\oplus\Lambda^2$ is canonical, and within each summand the diagonalisation of $\tilde S_{\Psi,3}$ is canonical once the axis is fixed. What remains free is the phase of each coupled state, and it is fixed below by the Condon–Shortley convention. This is the same freedom that appears for any multiplet in the framework: a state is defined up to a central phase $\exp(i\theta_{\mathrm{pha}})e_t$, and the relative phases of a multiplet are a convention.

Here $\theta_{\mathrm{pha}}$ is the phase of the polar form: it is the argument of the central complex scalar, a real angle taken modulo a full turn, and the exponential that carries it is $\exp(i\theta_{\mathrm{pha}})$.

## The Coupling of Two Triplets

The second case the framework supports explicitly is $1\otimes1$, where each factor is itself a composite of two fundamental modules. The coupled states therefore live in the four-fold tensor power of the spinor module, on which $\mathbb{B}^{\otimes4}$ acts; equivalently, in the tensor product of the two symmetric squares of the two-qubit subalgebras. The coupled module vectors in the product basis $e_{m_1}\otimes e_{m_2}$, $m_a\in\{1,0,-1\}$, are (with $e_m$ the one-factor spin-$1$ weight vector)

*Reading of the symbol.* $\mathbb{B}^{\otimes4}$ is the tensor power over $\mathbb{C}$, isomorphic to $M_{16}(\mathbb{C})$ on $S^{\otimes4}=\mathbb{C}^{16}$; the reading of the register is fixed in [Tensor Products of Biquaternion Algebras: Real Splitting, Matrix Algebras of Degree $2^{n}$ and Subsystem Cuts](../articles_maths/tensor-products-of-biquaternion-algebras-real-splitting-matrix-algebras-of-degree-2n-and-subsystem-cuts.html).

$$
e_{2,2}=e_1\otimes e_1 ,
$$

$$
e_{2,1}=\tfrac{1}{\sqrt2}\left(e_1\otimes e_0+e_0\otimes e_1\right),
$$

$$
e_{2,0}=\tfrac{1}{\sqrt6}\left(e_1\otimes e_{-1}+2\,e_0\otimes e_0+e_{-1}\otimes e_1\right),
$$

$$
e_{1,1}=\tfrac{1}{\sqrt2}\left(e_1\otimes e_0-e_0\otimes e_1\right),\qquad
e_{1,0}=\tfrac{1}{\sqrt2}\left(e_1\otimes e_{-1}-e_{-1}\otimes e_1\right),
$$

$$
e_{1,-1}=\tfrac{1}{\sqrt2}\left(e_0\otimes e_{-1}-e_{-1}\otimes e_0\right),\qquad
e_{0,0}=\tfrac{1}{\sqrt3}\left(e_1\otimes e_{-1}-e_0\otimes e_0+e_{-1}\otimes e_1\right),
$$

and the states with $m<0$ in the quintet follow by the symmetry $m\to-m$ with the standard phase. The states are simultaneous eigenvectors of the total Casimir and $\tilde S_{\Psi,3}$: the quintet carries $s_{\mathrm{tot}}(s_{\mathrm{tot}}+1)=6$, the triplet $2$, the singlet $0$, in units of $\frac{1}{4\pi^{2}}$. This is the content of the decomposition $1\otimes1=2\oplus1\oplus0$.

Three features of the table are worth naming. First, the **quintet and the singlet are symmetric** under the exchange of the two factors and the **triplet is antisymmetric**; the symmetry is $(-1)^{s_1+s_2-s_{\mathrm{tot}}}$, so the $s_{\mathrm{tot}}=1$ multiplet obtained from $1\otimes1$ is precisely the antisymmetric combination of the two vector factors, $\Lambda^2V_1\cong V_1$. Second, the singlet is the invariant $\epsilon_{s_{1z}s_{2z}}e_{s_{1z}}\otimes e_{s_{2z}}$ of the rotation group, and its coefficients are the entries of the alternating form; the same form appears in the two-qubit coupling of the previous section, with the alternating structure realised there by the idempotent $\tilde\Pi_{\mathrm{id,singlet}}$. Third, the phases are the Condon–Shortley ones: in every row the coefficient of the largest $s_{1z}$ is positive.

The same construction iterates. In the biquaternion framework a multiplet of spin $s$ is obtained from the $2s$-fold tensor power of the fundamental module as the totally symmetric part, $V_{s}\cong\mathrm{sym}^{2s}V_{1/2}$, of complex dimension $2s+1$; the completely symmetric projection of $V_{1/2}^{\otimes 2s}$ is the sum of the $2s+1$ totally symmetric idempotents of $(\mathbb{B}\otimes\mathbb{B})^{\otimes s}$, and the coupled states are obtained from the product states by the appropriate coefficients. This is the constructive meaning of the observation that higher spins are reached through symmetric powers rather than as modules.

## The Recursion Relations and the Condon–Shortley Phase

The coefficients are not independent. Applying the raising operator to the definition of $e_{s_{\mathrm{tot}},s_{\mathrm{tot},z}}$ and reading off the coefficient of $e_{s_1,s_{1z}}\otimes e_{s_2,s_{2z}}$ with $s_{1z}+s_{2z}=s_{\mathrm{tot},z}$ gives, for every $s_{\mathrm{tot}}$ in the range,

$$
\sqrt{(s_{\mathrm{tot}}-s_{\mathrm{tot},z}+1)(s_{\mathrm{tot}}+s_{\mathrm{tot},z})}\;C^{s_{\mathrm{tot}},s_{\mathrm{tot},z}}_{s_1,s_{1z};\,s_2,s_{2z}}
=\sqrt{(s_1-s_{1z}+1)(s_1+s_{1z})}\;C^{s_{\mathrm{tot}},s_{\mathrm{tot},z}-1}_{s_1,s_{1z}-1;\,s_2,s_{2z}}
$$
$$
+\sqrt{(s_2-s_{2z}+1)(s_2+s_{2z})}\;C^{s_{\mathrm{tot}},s_{\mathrm{tot},z}-1}_{s_1,s_{1z};\,s_2,s_{2z}-1} ,
$$

and applying the lowering operator gives the mirror relation

$$
\sqrt{(s_{\mathrm{tot}}+s_{\mathrm{tot},z}+1)(s_{\mathrm{tot}}-s_{\mathrm{tot},z})}\;C^{s_{\mathrm{tot}},s_{\mathrm{tot},z}}_{s_1,s_{1z};\,s_2,s_{2z}}
=\sqrt{(s_1+s_{1z}+1)(s_1-s_{1z})}\;C^{s_{\mathrm{tot}},s_{\mathrm{tot},z}+1}_{s_1,s_{1z}+1;\,s_2,s_{2z}}
$$
$$
+\sqrt{(s_2+s_{2z}+1)(s_2-s_{2z})}\;C^{s_{\mathrm{tot}},s_{\mathrm{tot},z}+1}_{s_1,s_{1z};\,s_2,s_{2z}+1} .
$$

These are the standard recursion relations of the Clebsch–Gordan coefficients, and they are exactly the statement that the coupled states are eigenvectors of the total ladder operators. They determine the whole table once the phase of one state in each multiplet is fixed, which is what makes a phase convention necessary.

The convention used here and throughout the series is the **Condon–Shortley** one: the coefficients are real, and the coefficient of the largest $s_{1z}$ in a coupled state is non-negative. In the two cases above this gives

$$
C^{0,0}_{\tfrac12,\tfrac12;\,\tfrac12,-\tfrac12}=+\tfrac{1}{\sqrt2},\qquad
C^{1,1}_{1,1;\,1,0}=+\tfrac{1}{\sqrt2},\qquad
C^{0,0}_{1,1;\,1,-1}=+\tfrac{1}{\sqrt3},
$$

and the signs of the remaining entries follow. The convention has a biquaternion interpretation: the states of a multiplet are defined up to a central phase $\exp(i\theta_{\mathrm{pha}})e_t$, and the Condon–Shortley choice is one representative of that phase freedom. The relative signs within a multiplet are then fixed by the requirement that the ladder operators, which are the elements $\tilde S_{\Psi,\pm}$ of the algebra, act with the positive square-root coefficients above.

Two consistency checks are worth recording. First, the recursion relations reproduce the closed form of Wigner's formula for $s_1=s_2=1$ in all nine product entries. Second, the recursion is compatible with the orthogonality and completeness relations, as it must be: the recursion is the ladder action in the coupled basis, and the ladder operators are Hermitian conjugates of one another.

## What Is Algebraic and What Is Imported

It is worth stating the accounting explicitly, because the two-spin case is where the framework's reach and its limit are both visible.

**Algebraic.** The two-factor arena $\mathbb{B}\otimes_\mathbb{C}\mathbb{B}\cong M_4(\mathbb{C})$ and its trace; the total operators $\tilde S_{\Psi,1,k}+\tilde S_{\Psi,2,k}$ and the total Casimir; the coupled idempotents $\tilde\Pi_{\mathrm{id,sym}}$ and $\tilde\Pi_{\mathrm{id,singlet}}$ as elements of the algebra; the exchange operator $F$ and its relation to the coupling term; the identity of the coupled idempotents with the spectral projectors of $\tilde S_{\Psi}^2$; the spin-$\tfrac12$ factor with its operators $\tilde S_{\Psi,k}\in\mathbb{B}_{\Psi}$ and the nilpotency $\tilde S_{\Psi,\pm}^2=0$. All of these are statements about elements of $\mathbb{B}$ and $\mathbb{B}\otimes\mathbb{B}$ and are consequences of the quaternion product rule, $\vec e_{\imath}^2=-e_t$ and $i^2=-1$.

**Imported.** The Clebsch–Gordan coefficients themselves, including their numerical values, their orthogonality and completeness, the recursion relations, the closed Wigner formula, and the Condon–Shortley phase convention. These belong to the representation theory of the rotation group. The framework changes nothing about them; it supplies the objects on which they act.

**Neither.** The identification of $\mathbb{C}^4$ with two spin-$\tfrac12$ systems is an application, not a theorem, of the framework: it presupposes that the tensor product of two fundamental modules is the right description of a composite system, which is the assumption the companion articles leave open. The coupled basis is canonical once that assumption is granted.

The result is a division that is stable across the whole series. Every coefficient of angular-momentum recoupling is imported; every operator that generates the coupling is algebraic; and the structural facts that make the coupling possible — the two-dimensional module, the symmetric and antisymmetric idempotents, the exchange operator, the nilpotent ladder operators — are consequences of the algebra.

## Open Questions

Two questions are raised by the accounting above and are not resolved here.

The first is whether the tensor product is canonical for the framework. The two-qubit algebra is used throughout this article, and the coupled idempotents are canonical relative to it; but whether the passage from one fundamental module to two is forced by the structure of $\mathbb{B}$, or is one construction among several, is the question the companion articles leave open. A Clebsch–Gordan transformation of two *algebraic* factors would be an additional structural assumption if the tensor product is not natural.

The second is whether a biquaternion construction of the $(2s+1)$-dimensional multiplet exists that is more intrinsic than the symmetric power of the fundamental module. The symmetric power is available and explicit, but it produces a multiplet inside a tensor power of the algebra, not an object of the algebra. Whether the adjoint action, the symmetric powers, and the tensor powers are the only routes to $s\ge1$ inside this framework is precisely the question taken up in the companion problem of the third level, and it is left open here.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit, and reversing the pair is the only discrete freedom. Here the declared axis is the quantisation axis of the coupled pair, and the projection read is the total weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The addition of angular momenta in the biquaternion framework is the standard coupling of rotation multiplets, carried out on the factors of the tensor-product algebra $\mathbb{B}\otimes_\mathbb{C}\mathbb{B}\cong M_4(\mathbb{C})$.

The article established the following.

- **Coupling of two systems.** With $\tilde S_{\Psi,1,k}=\tilde S_{\Psi,k}\otimes e_t$ and $\tilde S_{\Psi,2,k}=e_t\otimes\tilde S_{\Psi,k}$, the cross-commutators vanish, the total operator $\tilde S_{\Psi,\mathrm{tot},k}=\tilde S_{\Psi,1,k}+\tilde S_{\Psi,2,k}$ satisfies the angular-momentum algebra, and the total Casimir is $\tilde S_{\Psi,\mathrm{tot}}^2=\tilde S_{\Psi,1}^2+\tilde S_{\Psi,2}^2+2\sum_{\imath\in\{x,y,z\}}\tilde S_{\Psi,1,k}\tilde S_{\Psi,2,k}$.
- **Clebsch–Gordan series.** $V_{s_1}\otimes V_{s_2}\cong\bigoplus_{s_{\mathrm{tot}}=|s_1-s_2|}^{s_1+s_2}V_{s_{\mathrm{tot}}}$, with $(2s_1+1)(2s_2+1)=\sum_{s_{\mathrm{tot}}}(2s_{\mathrm{tot}}+1)$; in particular $\tfrac12\otimes\tfrac12=1\oplus0$ and $1\otimes1=2\oplus1\oplus0$.
- **The fundamental coupling.** The coupled idempotents are the symmetric and antisymmetric idempotents of the tensor square,
  $$\tilde\Pi_{\mathrm{id,sym}}=\tfrac14\left(3e_t\otimes e_t-\sum_{\imath\in\{x,y,z\}} \vec e_{\imath}\otimes \vec e_{\imath}\right),\qquad \tilde\Pi_{\mathrm{id,singlet}}=\tfrac14\left(e_t\otimes e_t+\sum_{\imath\in\{x,y,z\}} \vec e_{\imath}\otimes \vec e_{\imath}\right),$$
  of traces $3$ and $1$; they are the $\pm1$ spectral projectors of the exchange operator $F=\tfrac12(e_t\otimes e_t-\sum_{\imath\in\{x,y,z\}} \vec e_{\imath}\otimes \vec e_{\imath})$, and the total Casimir is $\tilde S_{\Psi}^2=\frac{1}{4\pi^{2}}\,(e_t\otimes e_t+F)=2\,\frac{1}{4\pi^{2}}\,\tilde\Pi_{\mathrm{id,sym}}$.
- **The coupling term.** $\sum_{\imath\in\{x,y,z\}}\tilde S_{\Psi,k}^{(1)}\tilde S_{\Psi,k}^{(2)}=\frac{1}{8\pi^{2}}F-\frac{1}{16\pi^{2}}e_t\otimes e_t$, whence $[F,\tilde S_{\Psi,k}]=0$: the exchange operator is central in the coupled rotation algebra, which is why it is simultaneously diagonal with the coupled Casimir.
- **The transformation.** The Clebsch–Gordan transformation is the $*$-unitary element $U$ of $\mathbb{B}\otimes\mathbb{B}$ that diagonalises $\tilde S_{\Psi}^2$ and $\tilde S_{\Psi,3}$; it is not a product of one-factor unitaries, since it maps product states to entangled states.
- **The triplet coupling.** For $1\otimes1$ the coupled states carry $s_{\mathrm{tot}}(s_{\mathrm{tot}}+1)=6,2,0$; the quintet is totally symmetric, the singlet totally antisymmetric, and the triplet antisymmetric in the two vector factors.
- **Recursions and phase.** The coefficients satisfy the standard raising and lowering recursions, and the phase is fixed by the Condon–Shortley convention, in which the coefficient of the largest $s_{1z}$ is positive.
- **Division of labour.** The coefficients, their recursion, and their phase convention are imported from the representation theory of the rotation group; the operators that generate the coupling, the idempotents, and the exchange operator are elements of the biquaternion algebra and its tensor square.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$, cyclic products |
| $i$ | Scalar imaginary, $i^2=-1$ |
| $\mathbb{B}_{\Psi}$ | Hermitian subspace (observables, states) |
| $\tilde S_{\Psi,\mathrm{tot},k}$ | Angular-momentum operators, $[\tilde S_{\Psi,\mathrm{tot},i},\tilde S_{\Psi,\mathrm{tot},j}]=i\,\frac{1}{2\pi}\,\epsilon_{\imath\jmath\ell}\,\tilde{S}_{\Psi,\mathrm{tot},k}$ |
| $\tilde S_{\Psi,\mathrm{tot},\pm}=\tilde S_{\Psi,\mathrm{tot},1}\pm i\tilde S_{\Psi,\mathrm{tot},2}$ | Ladder operators |
| $\tilde S_{\Psi,\mathrm{tot}}^2=\sum_{\imath\in\{x,y,z\}}\tilde S_{\Psi,\mathrm{tot},k}^2$ | Casimir |
| $\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_{\imath}$ | Spin-$\tfrac12$ operators in $\mathbb{B}_{\Psi}$ |
| $\tilde S_{\Psi,\pm}=\frac{1}{4\pi}(i\vec e_x\mp \vec e_y)$ | Spin ladder operators, $\tilde S_{\Psi,\pm}^2=0$ |
| $\mathbb{B}\otimes_\mathbb{C}\mathbb{B}\cong M_4(\mathbb{C})$ | Two-factor algebra |
| $\tilde S_{\Psi,1,k}=\tilde S_{\Psi,k}\otimes e_t,\ \tilde S_{\Psi,2,k}=e_t\otimes\tilde S_{\Psi,k}$ | Factor operators |
| $\mathrm{Tr}\bigl(\mathsf M_2(x)\otimes\mathsf M_2(y)\bigr)=\mathrm{Tr}_\mathbb{B}\mathsf M_2(x)\mathrm{Tr}_\mathbb{B}\mathsf M_2(y)$ | Trace on the tensor product |
| $V_{s_{\mathrm{tot}}}$ | Rotation multiplet of spin $s_{\mathrm{tot}}$, highest weight $2s_{\mathrm{tot}}$, $\dim_{\mathbb{C}}V_{s_{\mathrm{tot}}}=2s_{\mathrm{tot}}+1$ |
| $C^{s_{\mathrm{tot}},s_{\mathrm{tot},z}}_{s_1,s_{1z};\,s_2,s_{2z}}$ | Imported scalar Clebsch–Gordan coefficient (Condon–Shortley phase), not a state-space bracket |
| $\tilde\Pi_{\mathrm{id,sym}},\tilde\Pi_{\mathrm{id,singlet}}$ | Coupled idempotents for $\tfrac12\otimes\tfrac12$ |
| $F=\tfrac12(e_t\otimes e_t-\sum_{\imath\in\{x,y,z\}} \vec e_{\imath}\otimes \vec e_{\imath})$ | Exchange operator, $F^2=e_t\otimes e_t$ |
| $U$ | Clebsch–Gordan transformation matrix |

## Further Reading

- [The Clebsch–Gordan Decomposition of the Biquaternion Algebra](../articles_maths/the-clebsch-gordan-decomposition-of-the-biquaternion-algebra.html), for the series read on the algebra itself, $\mathbb{B}\cong V_1\oplus V_0$, with the two projectors $\tfrac12(\mathrm{id}\pm\natural)$ and no coefficient table
- M. E. Rose, *Elementary Theory of Angular Momentum* (Wiley, 1957), for the Clebsch–Gordan coefficients, their recursion relations, and the Condon–Shortley phase convention.
- A. R. Edmonds, *Angular Momentum in Quantum Mechanics* (Princeton University Press, 1957), for the coupling of angular momenta and the $3j$ formalism.
- E. P. Wigner, *Group Theory and Its Application to the Quantum Mechanics of Atomic Spectra* (Academic Press, 1959), for the closed expression for the Clebsch–Gordan coefficients and the representation-theoretic setting.
- J. J. Sakurai and Jim Napolitano, *Modern Quantum Mechanics* (Pearson, 2017), for the addition of two spin-$\tfrac12$ systems and the standard derivation of the triplet and singlet states.
- Albert Messiah, *Quantum Mechanics* (North-Holland, 1961), for the addition of angular momenta and the transformation between the product and coupled bases.
- William Fulton and Joe Harris, *Representation Theory: A First Course* (Springer, 1991), for the Clebsch–Gordan decomposition of $\mathrm{SL}(2,\mathbb{C})$ representations and the symmetric powers of the defining representation.
- L. C. Biedenharn and J. D. Louck, *Angular Momentum in Quantum Physics* (Addison-Wesley, 1981), for the recoupling theory, the phase conventions, and the general theory of tensor operators.
