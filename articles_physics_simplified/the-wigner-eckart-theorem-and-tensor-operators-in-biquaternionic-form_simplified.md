# __The Wigner–Eckart Theorem and Tensor Operators in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-wigner-eckart-theorem-and-tensor-operators-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The Wigner–Eckart theorem — that a tensor-operator matrix element factorises into a Clebsch–Gordan coefficient times one reduced matrix element — is imported standard theory, but the framework's own contribution sits at rank one: the adjoint action of the spin algebra on the traceless part makes the triple $i\vec e_{\imath}$ itself a vector operator, so a single factor of $\mathbb B$ carries only ranks $0$ and $1$ and rank $k\ge2$ needs a product.

**Symbols:** $T_{k,\imath}$ an irreducible tensor operator of rank $k$ with component index $\mu=-k,\dots,k$; $\tilde S_{\Psi,\mathrm{tot},k}$ the angular momentum and $\tilde S_{\Psi,\mathrm{tot},\pm}$ its ladders; $\mathcal D^{(k)}(R)$ the $(2k+1)$-dimensional rotation matrix; $\tilde H_\Psi=h_te_t+iv_{\imath}\vec e_{\imath}$ a Hermitian element; $\mathrm{ad}_{\tilde S_{\Psi,i}}$ the adjoint action; $\tilde U_{\mathrm{gen},k}=i\vec e_k$ the algebra's own vector operator; $\langle s_{\mathrm{fin}}\lVert T^{(k)}\rVert s_{\mathrm{tot}}\rangle$ the reduced matrix element; $W=\operatorname{span}_{\mathbb C}\{i\vec e_x,i\vec e_y,i\vec e_z\}$; $P_2$ the Legendre polynomial.

## The Load-Bearing Ideas

### 1. What a tensor operator is

An irreducible tensor operator of rank $k$ is a family $T_{k,\imath}$ acting on rotation multiplets with $[\tilde S_{\Psi,\mathrm{tot},3},T_{k,\imath}]=\frac{1}{2\pi}\mu T_{k,\imath}$ and $[\tilde S_{\Psi,\mathrm{tot},\pm},T_{k,\imath}]=\frac{1}{2\pi}\sqrt{(k\mp\mu)(k\pm\mu+1)}T_{k,\imath\pm1}$, equivalent to the rotation law $\tilde U(R)T_{k,\imath}\tilde U(R)^{\dagger}=\sum_{\imath_2}\mathcal D^{(k)}_{\imath_2\imath}(R)T_{k,\imath_2}$. A scalar is rank $0$ with vanishing commutators, a vector rank $1$; the spherical components of a vector are $T^{(1)}_0=T_3$ and $T^{(1)}_{\pm1}=\mp\frac{1}{\sqrt2}(T_1\pm iT_2)$, the Condon–Shortley phase in operator form. A tensor operator need not be an element of $\mathbb B$: the definition constrains only the commutators with the angular momenta, so any operator with the right transformation law qualifies.

### 2. The adjoint action is the algebra's own rank-one tensor operator

For $\tilde H_\Psi=h_te_t+iv_{\imath}\vec e_{\imath}$, the adjoint action $\mathrm{ad}_{\tilde S_{\Psi,i}}(x)=[\tilde S_{\Psi,i},x]=\frac{1}{4\pi}[i\vec e_i,x]$ is a derivation, not a left multiplication — the structural difference between the adjoint action and the module action. On the quaternion units, $[\tilde S_{\Psi,i},i\vec e_{\jmath}]=-\frac{1}{2\pi}\epsilon_{ij\ell}\vec e_\ell=i^{2}\frac{1}{2\pi}\epsilon_{ij\ell}\vec e_\ell$, which is the defining relation of the three-dimensional rotation representation: the triple $\tilde U_{\mathrm{gen},k}=i\vec e_k$ is a vector operator with components $(\tilde U_{\mathrm{gen}})^{(1)}_0=i\vec e_z$ and $(\tilde U_{\mathrm{gen}})^{(1)}_{\pm1}=\mp\frac{1}{\sqrt2}(i\vec e_x\pm i\vec e_y)$. It is built from the algebra's generators, so the algebra contains its own vector operator, and its spherical components are multiples of the ladders, $(\tilde U_{\mathrm{gen}})^{(1)}_{+1}=-2\pi\sqrt2\tilde S_{\Psi,+}$ and $(\tilde U_{\mathrm{gen}})^{(1)}_{-1}=+2\pi\sqrt2\tilde S_{\Psi,-}$. Hence $\tilde H_\Psi=h_te_t+iv_{\imath}\vec e_{\imath}$ decomposes into rank $0$ and rank $1$ and is invariant under the adjoint action, $\tilde H_\Psi\mapsto h_te_t+i(Rv)_{\imath}\vec e_{\imath}$ with $R\in SO(3)$. The consequence is a ceiling inside the algebra: the adjoint action contains only ranks $0$ and $1$, and a rank-$2$ operator that is an element of a single factor does not exist — rank $2$ requires a product of two vector operators.

### 3. The theorem, and its two selection rules

For an irreducible tensor operator and angular-momentum multiplets, $\langle s_{\mathrm{fin}},s_{\mathrm{fin},z}\lvert T_{k,\imath}\rvert s_{\mathrm{tot}},s_{\mathrm{tot},z}\rangle=\langle s_{\mathrm{tot}},s_{\mathrm{tot},z};k,\mu\lvert s_{\mathrm{fin}},s_{\mathrm{fin},z}\rangle\langle s_{\mathrm{fin}}\lVert T^{(k)}\rVert s_{\mathrm{tot}}\rangle$: all dependence on magnetic quantum numbers is in the Clebsch–Gordan coefficient, which is pure geometry, and all the dynamics is compressed into one number per triple $(s_{\mathrm{fin}},k,s_{\mathrm{tot}})$. Equivalently, the ratios of matrix elements to their Clebsch–Gordan coefficients are equal for every permitted $(s_{\mathrm{tot},z},\mu,s_{\mathrm{fin},z})$. The proof is short: both sides satisfy the same recursion from commuting the operator with the ladders, which fixes all matrix elements from one. Two selection rules follow and hold independently of the dynamics: $s_{\mathrm{fin},z}=s_{\mathrm{tot},z}+\mu$ and $\lvert s_{\mathrm{tot}}-k\rvert\le s_{\mathrm{fin}}\le s_{\mathrm{tot}}+k$.

### 4. The verification in the coupled two-spin space

With the one-particle spin $T^{(1)}_{\imath}=\tilde S_{\Psi,\imath}^{(1)}$ as the vector operator — a vector under the total spin because $[\tilde S_{\Psi,i},\tilde S_{\Psi,j}^{(1)}]=[\tilde S_{\Psi,i}^{(1)},\tilde S_{\Psi,j}^{(1)}]=i\frac{1}{2\pi}\epsilon_{ij\ell}\tilde S_{\Psi,\ell}^{(1)}$ — the coupled-basis matrix elements divided by their Clebsch–Gordan coefficients give:

| $(s_{\mathrm{fin}},s_{\mathrm{tot}})$ | permitted $(s_{\mathrm{tot},z},\mu,s_{\mathrm{fin},z})$ | nonzero elements | common ratio | reduced matrix element |
| --- | --- | --- | --- | --- |
| $(1,1)$ | $\mu=s_{\mathrm{fin},z}-s_{\mathrm{tot},z}$ | $6$ | $+1/\sqrt2$ | $\frac{1}{2\pi\sqrt2}$ |
| $(0,1)$ | $m+\mu=0$ | $3$ | $-\sqrt3/2$ | $-\sqrt\frac{3h}{4\pi}$ |
| $(1,0)$ | $\mu=s_{\mathrm{fin},z}$ | $3$ | $+1/2$ | $\frac{1}{4\pi}$ |

In every row the ratio is independent of $(s_{\mathrm{tot},z},\mu,s_{\mathrm{fin},z})$, which is the theorem; the third row uses $\langle0,0;1,\mu\lvert1,\mu\rangle=1$. For the total spin the single reduced matrix element is $\langle1\lVert\tilde S_\Psi\rVert1\rangle=\sqrt2\frac{1}{2\pi}$, twice the one-particle value $\frac{1}{2\pi\sqrt2}$, exactly as the two terms contribute equally in the symmetric sector. A self-contained example inside one factor: on $W$ the adjoint action $\mathrm{ad}_{\tilde S_{\Psi,k}}(i\vec e_l)=i\frac{1}{2\pi}\epsilon_{kln}ie_m$ is a spin-$1$ angular momentum, and $\mathrm{ad}_{i\vec e_k}=4\pi\tilde S_{\Psi,\mathrm{adj},k}$ as operators on $W$, giving $\langle1\lVert\mathrm{ad}_{ie}\rVert1\rangle=4\pi\sqrt2$, confirmed by direct evaluation with the $1\otimes1$ coefficients. The pairing formula $2\operatorname{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi)$ extracts a matrix element as a trace, so the $m$-independent reduced element can be read from any single nonzero entry without fixing a basis.

### 5. Examples: the vector corollary and the quadrupole

For $k=1$ and $s_{\mathrm{fin}}=s_{\mathrm{tot}}$, any two vector operators have proportional matrix elements, with $c_{s_{\mathrm{tot}}}=\langle s_{\mathrm{tot}}\lVert\tilde U_{\mathrm{gen}}\rVert s_{\mathrm{tot}}\rangle/\langle s_{\mathrm{tot}}\lVert\tilde S_{\Psi,\mathrm{tot}}\rVert s_{\mathrm{tot}}\rangle$ and the angular-momentum reduced element $\sqrt2\frac{1}{2\pi}$ on the triplet. Rank-two operators are built by coupling two rank-one operators, $T^{(2)}_{\imath}=\sum_{\imath_1+\imath_2=\imath}\langle1,\mu_1;1,\mu_2\lvert2,\mu\rangle\tilde A_{\Phi,\imath_1}\tilde Q_{1,\imath_2}$, and satisfy the rank-two commutators, checked explicitly. The quadrupole operator's $\mu=0$ component is $T^{(2)}_0=\frac{1}{\sqrt6}(3\tilde S_{\Psi,3}^{2}-\tilde S_{\Psi}^{2})$, whose expectation on a coherent state is $\frac{1}{\sqrt6}P_2(\cos\theta)$ with $P_2(x)=\frac12(3x^{2}-1)$, verified numerically at $\theta=0,\pi/4,\pi/3,\pi/2$ in units of $\frac{1}{2\pi}$. The lesson is the counting: $1\otimes1=2\oplus1\oplus0$, so two rank-one operators give ranks $2$, $1$ and $0$, and higher ranks require longer products. Not claimed: the definition, the theorem, its proof, the selection rules, the reduced-matrix technology and the coefficients are imported; and identifying a physical operator such as a magnetic or quadrupole moment with a particular tensor operator is a modelling choice, not an algebraic result.

## Five-Sentence Summary

1. A rank-$k$ tensor operator is defined by its commutators with the angular momenta, equivalently by its rotation law with the $(2k+1)$-dimensional rotation matrices.
2. The adjoint action makes the generators $i\vec e_{\imath}$ themselves a vector operator, so the algebra contains its own rank-one tensor and only ranks $0$ and $1$.
3. The Wigner–Eckart theorem factorises each matrix element into a Clebsch–Gordan coefficient and one reduced matrix element, with selection rules $s_{\mathrm{fin},z}=s_{\mathrm{tot},z}+\mu$ and $\lvert s_{\mathrm{tot}}-k\rvert\le s_{\mathrm{fin}}\le s_{\mathrm{tot}}+k$.
4. The coupled two-spin verification gives common ratios $+1/\sqrt2$, $-\sqrt3/2$ and $+1/2$ with reduced elements $\frac{1}{2\pi\sqrt2}$, $-\sqrt{\frac{3}{4\pi}}$ and $\frac{1}{4\pi}$, and the total spin has $\sqrt2\frac{1}{2\pi}$.
5. Rank-two operators are coupled products, the quadrupole being $\frac{1}{\sqrt6}(3\tilde S_{\Psi,3}^{2}-\tilde S_{\Psi}^{2})$ with $P_2$ expectation, while the theorem and its coefficients remain imported.

## One-Sentence Version

The Wigner–Eckart factorisation is imported, but the framework supplies its own rank-one tensor operator through the adjoint action, which is why a single factor of the algebra carries only ranks zero and one.

## What This Simplification Omits

- The introduction's framing; the derivation of the rotation law; the general analysis of what is algebraic and imported; the summary of notation and further reading.

Kept: the claim; the symbol list; the tensor-operator definition and spherical convention; the adjoint derivation and the rank ceiling; the theorem with selection rules; the verification table with the $12.57\sqrt2$ adjoint example; the pairing extraction; and the vector corollary and quadrupole with numerical checks.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the quantisation axis of the tensor operator, and the projection read is the magnetic weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
