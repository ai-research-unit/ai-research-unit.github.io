# __The Spin–Statistics Theorem in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-spin-statistics-theorem-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The spin of a field and the bracket that quantizes it are not independent — locality, positivity and Lorentz invariance together force commutators for integer spin and anticommutators for half-integer spin — and in the biquaternion framework the spin half of that statement is recomputed exactly inside $\mathbb{B}$: the rotor through $2\pi$ is $-e_{t}$, so the half-integer representations (odd tensor powers of the defining module) are double-valued and the integer ones (the material sector $\mathbb{B}_{\Phi}$ and even powers) descend, while the bracket half is imposed rather than derived, with the one-mode coincidence $\vec\Pi_{\mathrm{nil},+-}=2\pi\tilde S_{\Psi,+}$ and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_{t}$ the algebra's own instance of fermionic statistics.

## The Load-Bearing Ideas

### 1. Three inputs, and which the algebra supplies

The theorem has three independent inputs: the Lorentz representation — spin as the label $s$ of the $SU(2)$ little group with $S^{2}=\tfrac{h^{2}}{4\pi^{2}}s(s+1)$ and $S_{z}=\tfrac{h}{2\pi}m_{s}$, carried by a representation of the double cover $\mathrm{SL}(2,\mathbb{C})$ whose covering homomorphism has kernel $\{\pm e_{t}\}$, so a representation either descends to $SO_{+}(1,3)$ or is genuinely two-valued; locality, since observables at spacelike separation must commute and the field's bilinears, not the field, are the observables; and positivity, the inner product being positive definite and the Hamiltonian bounded below. The third is what makes the theorem non-trivial: because $\tilde\Xi$ and $-\tilde\Xi$ are physically indistinguishable, the sign separating commuting from anticommuting quantization is invisible in the classical field and must be recovered from the bilinear norm. The framework supplies the first geometrically and the third only at the level of the finite single-mode algebra, and transcribes the second with the parents' plane-wave fields.

### 2. Spin as representation: the $2\pi$ sign

Rotations act by rotor conjugation, $\tilde u(\theta_{\mathrm{rat}},\vec u)=\cos\tfrac{\theta_{\mathrm{rat}}}{2}e_{t}+\sin\tfrac{\theta_{\mathrm{rat}}}{2}\sum_{\imath}\vec u_{\imath}\vec e_{\imath}\in\mathbb{B}_{H}$ with $\tilde u\tilde u^{*}=e_{t}$, equal to $\exp(-i\theta_{\mathrm{rat}}\sum_{\imath}2\pi\vec u_{\imath}\tilde S_{\Psi,k})$ because $\tilde S_{\Psi,k}=\tfrac{h}{4\pi}i\vec e_{\imath}$ makes $-2\pi i\tilde S_{\Psi,k}=\tfrac12\vec e_{\imath}$ — the two imaginary units cancelling by $i^{2}=-1$; the map $\tilde Q\mapsto\tilde u\tilde Q\tilde u^{*}$ on $\mathbb{B}_{\Phi}$ has kernel $\{\pm e_{t}\}$ and is the covering onto the rotation group. Evaluating at $2\pi$ and $4\pi$,

$$
\tilde u(2\pi,\vec u)=\cos\pi\,e_{t}=-e_{t},\qquad \tilde u(4\pi,\vec u)=\cos2\pi\,e_{t}=e_{t},
$$

the $2\pi$ rotor being the nontrivial element of the kernel whatever the axis. On a four-vector $\tilde Q\in\mathbb{B}_{\Phi}$ conjugation by $-e_{t}$ is trivial, $(-e_{t})\tilde Q(-e_{t})^{*}=\tilde Q$, so the vector representation is single-valued; on an element $X$ read as a left module, $2\pi$ means left multiplication by $-e_{t}$, hence $X\mapsto-X$, so the left action is double-valued and only $4\pi$ returns the element to itself. The sign is not a basis artefact: it is the image of the nontrivial element of $\pi_{1}(SO_{+}(1,3))\cong\mathbb{Z}/2$ under the covering homomorphism. Read as a left module over itself, $\mathbb{B}\cong M_{2}(\mathbb{C})$ is simple and affords only $s=\tfrac12$, two copies of the defining module $S$, with $-e_{t}$ acting as $-\mathrm{id}$; the integer-spin carriers are not modules but the centre under conjugation ($s=0$), the adjoint action on the three vector units ($s=1$), and the even tensor powers — the $n$-fold power splitting into spins $s=\tfrac{n}{2},\tfrac{n}{2}-1,\dots$ with $-e_{t}$ acting as $(-1)^{n}$ — so the dichotomy is the parity of the power, and on a representation of spin $s$ the kernel element acts as $(-1)^{2s}$.

### 3. The algebra's own one fermionic mode

The spin ladder operators of the algebra and the truncated mode ladders of the Fock article are the same elements, both carried at the mode's declared axis $\vec u_{\mathrm r}$ with its completion $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$: with $\tilde S_{\Psi,\pm}=\tfrac{1}{4\pi}(i\vec u_{\mathrm r1}\mp\vec u_{\mathrm r2})$ and $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2})$, $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ — the spin convention's $i\vec e_{x}\mp\vec e_{y}$ form being the same pair at $\vec u_{\mathrm r1}=\vec e_{x}$, $\vec u_{\mathrm r2}=\vec e_{y}$,

$$
\vec\Pi_{\mathrm{nil},+-}=2\pi\tilde S_{\Psi,+},\quad \vec\Pi_{\mathrm{nil},-+}=2\pi\tilde S_{\Psi,-},\qquad
\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad (\vec\Pi_{\mathrm{nil},-+})^{2}=0,\quad
\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_{t},\quad
[\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}]=i\vec u_{\mathrm r}\ne e_{t},
$$

so the truncated ladder satisfies the fermionic canonical anticommutation relations exactly, with no truncation error, while its commutator fails the bosonic relation by a nonzero non-central element. The number operator and parity element are $\tilde\Pi_{\mathrm{id},--}=\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tfrac12(e_{t}-i\vec u_{\mathrm r})$ with $\tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--}$ and spectrum $\{0,1\}$, and $(-1)^{F}=e_{t}-2\tilde\Pi_{\mathrm{id},--}=i\vec u_{\mathrm r}=2\pi\,2\tilde S_{\Psi,\mathrm r}$ — the axis itself, Hermitian, squaring to $e_{t}$, and giving the $\mathbb{Z}/2$ grading by inner automorphism, $(-1)^{F}\vec\Pi_{\mathrm{nil},+-}(-1)^{F}=-\vec\Pi_{\mathrm{nil},+-}$ and $(-1)^{F}\tilde\Pi_{\mathrm{id},--}(-1)^{F}=\tilde\Pi_{\mathrm{id},--}$. For one mode the grading the KMS article calls missing is not missing at all: it is realized *inside* $\mathbb{B}$ as conjugation by a Hermitian involution of the informational sector, whose odd subspace is the two-complex-dimensional span of the two ladders — whereas what the KMS article requires for a field is a grading on the operator algebra of all modes, which is not an element of $\mathbb{B}$ by the dimension count; the two statements are compatible, algebraic for one mode and external for the field. The bosonic counterpart fails by a trace identity: a canonical commutator would have to be central, $[\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}]=c\,e_{t}$ with $c\in\mathbb{C}$, since the centre is $\mathbb{C}e_{t}$; the computed $i\vec u_{\mathrm r}$ anticommutes with $\vec u_{\mathrm r1}$ and $\vec u_{\mathrm r2}$ and so lies outside the centre, and independently $0=\mathrm{Sc}([\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}])=c$ because the scalar part annihilates every commutator while $\mathrm{Sc}(c\,e_{t})=c$, hence $c=0$ — no pair in $\mathbb{B}$ realizes the Heisenberg relation, and the deciding identity is $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=e_{t}-\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}$. The dimension count says the same: $\dim_{\mathbb{C}}M_{2}(\mathbb{C})=4=\dim_{\mathbb{C}}\mathbb{B}$, and $e_{t}$, the two ladders and $\tilde\Pi_{\mathrm{id},++}$ span the algebra, one mode saturating it, while $m$ fermionic modes generate $M_{2^{m}}(\mathbb{C})$ of dimension $4^{m}$, exceeding four as soon as $m\ge2$; whether the framework selects the fermionic structure or merely has room for one instance is not decided.

### 4. Microcausality: which bracket gives a delta

With the mode expansion $\tilde\Xi_{\mathrm{fop}}(X,r'_{t})=\int\tfrac{d^{3}p}{h^{3}}A_{\vec p}\sum_{r}[a_{\mathrm{fop},r}(\vec p)\tilde\Xi_{+}^{(r)}(\vec p)e^{-i\theta_{\mathrm{pwp}}}+b_{\mathrm{fop},r}^{\dagger}(\vec p)\tilde\Xi_{-}^{(r)}(\vec p)e^{+i\theta_{\mathrm{pwp}}}]$ and $A_{\vec p}^{2}=1/(4\pi E_{\vec p})$, the field equation of one value per part is carried on a single element by the two-sided operator $\mathcal{D}:\tilde X\mapsto-\partial\tilde X/\partial r'_{t}\,\vec e_{x}-\sum_{\imath}\vec e_{\imath}\partial\tilde X/\partial R_{\imath}\,\vec e_{y}$, whose plane-wave symbol satisfies $\mathcal{D}_{p}^{2}=p_{0}^{2}-\lvert\vec p\rvert^{2}=m^{2}$ (verified at random momenta with $N=-p_{0}^{2}+\lvert\vec p\rvert^{2}$, $\mathcal{D}_{p}^{2}+NI$ to $2.7\times10^{-15}$) — the time term a single right multiplication by $\vec e_{x}$ because $e_{t}$ is the unit, the spatial part genuinely two-sided. The parents' spin sums are the completeness identities $\sum_{r}\tilde\Xi_{+}^{(r)}\mathrm{Sc}(\tilde\Xi_{+}^{(r)*}\tilde\Xi)=(\mathcal{D}_{p}+m)(\tilde\Xi\,i\vec e_{x})$ and the same with $\mathcal{D}_{p}-m$ and $\tilde\Xi_{-}$, verified with the covariant normalizations $\langle\tilde\Xi_{\pm}^{(r)},\tilde\Xi_{\pm}^{(s)}\rangle_{\mathrm D}=\pm2m\delta_{rs}$ at random momenta to $1.8\times10^{-15}$ and the identities to $2.1\times10^{-14}$. With the *Fermi choice* $\{a_{\mathrm{fop},r}(\vec p),a_{\mathrm{fop},s}^{\dagger}(\vec p^{\,\prime})\}=h^{3}\delta_{rs}\delta^{(3)}(\vec p-\vec p^{\,\prime})$ (and likewise for $b$) the equal-time combination gives $2\cos\theta_{\mathrm{pwp}}\mathcal{D}_{p}(\tilde\Xi i\vec e_{x})+2im\sin\theta_{\mathrm{pwp}}(\tilde\Xi i\vec e_{x})$ with $\theta_{\mathrm{pwp}}=\vec p\cdot\vec r_{12}$; the time part of $\mathcal{D}_{p}$ is even in $\vec p$ — giving $E_{\vec p}\tilde\Xi$ because $i\vec e_{x}i\vec e_{x}=i^{2}\vec e_{x}^{2}=e_{t}$ — and so is $\cos\theta_{\mathrm{pwp}}$, while the spatial part and the mass term are odd and vanish under symmetric integration, so

$$
\{\tilde\Xi_{\mathrm{fop},\imath}(X,r'_{t}),\tilde\Xi_{\mathrm{fop},\jmath}^{\dagger}(Y,r'_{t})\}=\delta_{\imath\jmath}\delta^{(3)}(\vec r_{12}),
$$

local, with $\vec r_{12}=X-Y$. Replacing the plus between branches by a minus (the *Bose choice* for the same field) leaves only a Bessel kernel that is nonzero at every spatial separation: the would-be commutator does not vanish at spacelike separation, so that choice fails microcausality.

### 5. Energy, norm, and the sign that decides both

With the mode expansion the free Hamiltonian is $H=\sum_{r}\int\tfrac{d^{3}p}{h^{3}}E_{\vec p}(a_{\mathrm{fop},r}^{\dagger}a_{\mathrm{fop},r}-b_{\mathrm{fop},r}b_{\mathrm{fop},r}^{\dagger})$, and the sign of the antiparticle term is decided by the bracket: under the *Fermi choice* $bb^{\dagger}=1-b^{\dagger}b$ and normal ordering gives $H=\sum_{r}\int\tfrac{d^{3}p}{h^{3}}E_{\vec p}(a^{\dagger}a+b^{\dagger}b)+E_{0}$, non-negative up to the removed constant, with a positive-definite norm; under the *Bose choice* $bb^{\dagger}=1+b^{\dagger}b$ and the antiparticle term enters with the opposite sign, so the energy is unbounded below as antiparticle number grows and the vacuum is unstable, with an indefinite metric. The finite algebra shows the identity in miniature: $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=e_{t}-\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}$ makes the normal-ordered one-mode Hamiltonian $f_{\mathrm{frq}}\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}\ge0$ with spectrum $\{0,f_{\mathrm{frq}}\}$ because $\tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--}$, while the bosonic partner would need $[\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}]=e_{t}$, which the trace identity excludes — positivity of the energy and the fermionic bracket being the same statement about the sign in $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=e_{t}\mp\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}$.

### 6. Four pairings, two survivors

| Spin class | Bracket | Representation of the cover | Outcome |
|---|---|---|---|
| Integer | Commutator | descends, $-e_{t}\mapsto+1$ | consistent: scalar field, Maxwell field |
| Half-integer | Anticommutator | genuine two-valued, $-e_{t}\mapsto-1$ | consistent: Dirac field, positive norm, bounded energy |
| Half-integer | Commutator | genuine two-valued | fails microcausality (Bessel kernel) and has unbounded energy |
| Integer | Anticommutator | descends | fails microcausality: the field itself is an observable, so its commutator must vanish at spacelike separation, but under anticommutation it is no longer the $c$-number antisymmetric Pauli–Jordan kernel and does not vanish |

The integer-spin row is the parents' case: the biquaternion Maxwell field lives in $\mathbb{B}_{\Phi}$, the vector representation, on which $-e_{t}$ acts trivially, and is quantized with commutators, while the Klein–Gordon commutator is the antisymmetric Pauli–Jordan kernel that vanishes at spacelike separation whereas its symmetric kernel does not. The two surviving pairings are exactly the two inequivalent structures the algebra carries: the double-valued module with anticommutators and the single-valued material sector with commutators. The *spin class* column is algebraic — integer versus half-integer is the descent condition and the $2\pi$ sign is the action of $-e_{t}$, both recomputed in $\mathbb{B}$ — while the *bracket* column is transcribed from field theory; the columns are tied only through the theorem, which is why the one-mode coincidence exhibits one entry of the table and says nothing about the other three.

## What the Article Does Not Claim

- It does not derive spin–statistics from the biquaternion algebra: the spin dichotomy is algebraic, the bracket pairing is imposed, and the one-mode coincidence is exact but finite-dimensional while the field algebra is infinite-dimensional, where exterior and symmetric algebras are available on the same footing.
- It does not prove that no other structure evades the theorem: it exhibits the failure of the wrong choices.
- It does not address the matrix rung, where the bracket to be promoted is a Dirac bracket on a constrained surface and the spin label is a frame's — the two surviving pairings are not a statement about all four columns.
- It does not establish higher spin: the $s=1$ carrier is the adjoint action, not a module, and spins above one need tensor products.
- It does not decide whether the framework selects the fermionic structure or merely has room for exactly one instance of it.

## Five-Sentence Summary

1. Spin is the label of a representation of the double cover, and the rotor through $2\pi$ is $-e_{t}$, which is $-\mathrm{id}$ on the defining module and $+\mathrm{id}$ on the material sector, so half-integer and integer spins are separated by the parity of the tensor power.
2. The truncated ladders of the algebra are the spin ladders at the mode's declared axis, and they satisfy the fermionic anticommutator exactly while their commutator is the non-central $i\vec u_{\mathrm r}$.
3. The trace identity $\mathrm{Sc}([X,Y])=0$ against $\mathrm{Sc}(c\,e_{t})=c$ excludes any bosonic mode, so the finite algebra hosts one fermionic mode and no bosonic one, with the parity grading realized by $(-1)^{F}=i\vec u_{\mathrm r}$ at the mode's axis.
4. For the free spin-$\tfrac12$ field the equal-time anticommutator is $\delta_{\imath\jmath}\delta^{(3)}(\vec r_{12})$ because only the even time part of the symbol survives, while the commutator leaves a nonzero kernel at every separation.
5. Positivity of the energy and the fermionic bracket are the same sign statement, and of the four spin–bracket pairings only integer-with-commutator and half-integer-with-anticommutator survive.

## One-Sentence Version

The biquaternion algebra recomputes the spin half of the spin–statistics theorem — the $2\pi$ rotor is $-e_{t}$, so half-integer representations are double-valued and integer ones descend — and exhibits one exact fermionic mode inside $\mathbb{B}$ where anticommutators give a local delta and bounded energy, but the pairing of bracket to spin is imported from field theory, not derived.

## What This Simplification Omits

- The introduction's account of the three forward references, the detailed derivation of the equal-time commutator's Bessel kernel, the section separating established from transcribed results, the open questions, the summary, the summary of notation, and the further reading.

Kept: the three inputs and the $S^{2}$, $S_{z}$ labels; the rotor with its exponential identity and both $2\pi$/$4\pi$ values; the module and tensor-power dichotomy with $(-1)^{2s}$; the one-mode ladders with both brackets, the number operator, the parity element and its inner automorphism, and the trace and dimension arguments; the mode expansion with $A_{\vec p}^{2}$, the two-sided operator and symbol with $\mathcal{D}_{p}^{2}=m^{2}$ and the $2.7\times10^{-15}$ check; the completeness identities with $1.8\times10^{-15}$ and $2.1\times10^{-14}$; the antisymmetrized result $\delta_{\imath\jmath}\delta^{(3)}(\vec r_{12})$ and the Bessel-kernel failure; the Hamiltonian sign argument with the one-mode miniature; and the four-pairing table.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis whose two-pi rotation is read, and the projection read is the sign of the exchange.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
