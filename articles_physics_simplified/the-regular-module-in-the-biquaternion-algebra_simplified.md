# __The Regular Module in the Biquaternion Algebra (simplified)__

----> <a href="../articles_physics/the-regular-module-in-the-biquaternion-algebra.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The algebra acts on itself, so the carrier of the physics is the algebra and not an external Hilbert space; the submodules are the ideals, there is exactly one simple module $S\cong\mathbb{C}^{2}$ up to isomorphism, the regular module is $S\oplus S$, and the whole module category is the linear algebra of $\mathbb{C}$ with every dimension doubled — which is why the biquaternion content of the corpus lives in the forms, norms, star and real structure, and not in the representations.

## The Load-Bearing Ideas

### 1. The regular module, and what simplicity says

$$
{}_{\mathbb{B}}\mathbb{B}:\mathbb{B}\times\mathbb{B}\to\mathbb{B},\qquad (\tilde Q_1,\tilde Q_2)\mapsto\tilde Q_1\tilde Q_2 .
$$

The module axioms are the ring axioms — distributivity, associativity, the unit law are already supplied by the algebra — so the regular module costs nothing new.

| Property | Value |
|---|---|
| Artinian | yes, the complex dimension is finite |
| semisimple | yes, the radical is $0$ |
| simple | yes, the two-sided ideals are $0$ and $\mathbb{B}$ |
| length as a left module over itself | $2$ |

Every left ideal is $0$, a minimal left ideal, or the algebra; every nonzero proper left ideal is minimal, of real dimension four; every minimal left ideal is also maximal. The endomorphisms of the regular module are the algebra — left multiplications give $\operatorname{End}_{\mathbb{B}}(\mathbb{B}_{\mathbb{B}})\cong\mathbb{B}$ — and the bimodule endomorphisms are the centre, $\operatorname{End}_{\mathbb{B}\text{-}\mathbb{B}}(\mathbb{B})\cong\mathbb{C}e_t$.

Left submodules are left ideals, right submodules right ideals, sub-bimodules two-sided ideals, with the identity map on subsets an isomorphism of lattices preserving inclusion, intersection and sum. Simplicity therefore says two things at once: as an algebra $\mathbb{B}$ has no proper nonzero two-sided ideal; as a bimodule it has no proper nonzero sub-bimodule. The base field does not matter: an additive subgroup closed under left multiplication is automatically a complex subspace, because multiplication by $i$ is left multiplication by the central element $ie_t$.

The annihilator of a zero divisor is computed. For a nonzero nilpotent $\vec P$ the ideal generated and the annihilator coincide, $\mathbb{B}\vec P=I_{\vec P}$; for every other zero divisor the two are distinct and complementary,

$$
\mathbb{B}=\mathbb{B}\tilde Q\oplus I_{\tilde Q}=\tilde Q\mathbb{B}\oplus J_{\tilde Q}.
$$

### 2. One simple module, and every dimension doubled

There is exactly one simple module up to isomorphism, and it is two complex dimensions.

$$
S=\mathbb{B}\tilde\Pi_{\mathrm{id},++}\cong\mathbb{C}^{2},\qquad \operatorname{End}_{\mathbb{B}}(S)=\mathbb{C},\qquad \dim_{\mathbb{C}}S=2,\qquad
M\cong S^{\oplus k},\qquad \dim_{\mathbb{C}}M=2k,\qquad {}_{\mathbb{B}}\mathbb{B}\cong S\oplus S .
$$

Every module is projective, and freeness has a parity:

$$
S^{\oplus k}\ \text{free}\iff 2\mid k\iff 4\mid\dim_{\mathbb{C}}S^{\oplus k},
$$

so $S$ itself is projective and not free — a two-dimensional complex module with no basis over the algebra. The same parity is the obstruction to a real structure: a module descends to a quaternionic module exactly when it is free, $W$ admits a real structure iff $W$ is a free $\mathbb{B}$-module, and the minimal counterexample is again $S$. Consequently

$$
\operatorname{Mod}(\mathbb{B})\simeq\operatorname{Mod}(\mathbb{C}),\qquad \dim_{\mathbb{C}}(S\otimes_{\mathbb{C}}W)=2\dim_{\mathbb{C}}W,
$$

with the algebra recovered as $\operatorname{End}_{\mathbb{C}}(S)$: the module theory of the algebra is the linear algebra of the complex field, and no more. Every module statement is a complex-vector-space statement read through $S$, so the multiplicity, the dimension, the projectivity and the parity exhaust what the module structure carries.

### 3. The polarized module: spinor spaces, their split, and the two-rung ladder

With $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ a complete orthogonal pair of primitive idempotents, the two spinor spaces are $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$, with $\mathbb{B}=S_+\oplus S_-$ and $\dim_{\mathbb{C}}S_\pm=2$. Each splits canonically into a diagonal line and a mixed line,

$$
S_+=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{B}_{-+},\qquad S_-=\mathbb{B}_{+-}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--},
$$

so every positive spinor has a unique intrinsic form

$$
Ξ_{\mathrm{wfn},+}=a\tilde\Pi_{\mathrm{id},++}+\jmath_+,\qquad a\in\mathbb{C},\quad \jmath_+\in\mathbb{B}_{-+},
$$

and every negative spinor the mirror form; $a$ is the diagonal part and $\jmath_+$ the nilpotent part, both intrinsic, while the coordinate $\digamma_{-+}$ of $\jmath_+$ in a chosen basis is not. The ladder has two rungs:

$$
\vec\Pi_{\mathrm{nil},+-}Ξ_{\mathrm{wfn},+}=\digamma_{-+}\,\tilde\Pi_{\mathrm{id},++},\qquad \vec\Pi_{\mathrm{nil},-+}Ξ_{\mathrm{wfn},+}=a\,\vec\Pi_{\mathrm{nil},-+},
$$

so one nilpotent keeps the mixed part and kills the diagonal part, the other does the reverse; both are square-zero and the two composites are the projections onto the two lines. Why the cap is two is module-theoretic: a spinor space is two complex lines, a rung is a map between two lines, so there are two steps and a third would have to leave the carrier.

The representative acts on coordinates, not on the element: $a'=a$, $\digamma_{-+}'=t^{-1}\digamma_{-+}$, $b'=tb$, $d'=d$ for $t\in\mathbb{C}^{\times}$. The Hermitian norm, when the family is Hermitian and $|t|=1$, is

$$
\operatorname{Sc}(Ξ_{\mathrm{wfn},+}Ξ_{\mathrm{wfn},+}^{*})=\tfrac12\bigl(|a|^{2}+|\digamma_{-+}|^{2}\bigr),
$$

and it is invariant under the circle $|t|=1$ and not under the full $\mathbb{C}^{\times}$ — so the two entries of a column carry the two probabilities in the Hermitian representative, and in that representative only; in the general case there is no invariant norm and no probability. Right multiplication is the other action and does not respect the split (it preserves $S_+$ exactly when $\tilde\Pi_{\mathrm{id},++}\tilde Q\tilde\Pi_{\mathrm{id},--}=0$), and the star does not exchange the two spinor spaces: if the family is Hermitian, $S_+^{*}=\tilde\Pi_{\mathrm{id},++}\mathbb{B}$, the right row, which is not $S_-$ — the chirality operator belongs to the left grouping, the star groups by the right index.

### 4. The Pauli module: an invisible splitting is a frame splitting

In the Pauli display, $L_{\mathrm{pau}}(\tilde Q)=\mathrm{I}_2\otimes\mathsf{M}_2(\tilde Q)$ at the root $\vec Z=i\vec e_z$: the matrix acts on the second tensor factor only, so $V=(\mathbb{C}e_1\otimes\mathbb{C}^{2})\oplus(\mathbb{C}e_2\otimes\mathbb{C}^{2})$ is a splitting no left multiplication can see. That invisibility is the source of the illusion — a splitting invisible to the action looks like a property of the algebra, but it is a property of the display, since the first factor is the value index of the root $i\vec e_z$.

The two slots are copies and not chiralities: both summands are $S_+$ and $S_-$, copies of $S$. Chirality is the pair graded by the basis operator

$$
\mathsf{V}_{\mathrm{vol}}=-iR_{\vec e_z},\qquad (\mathsf{V}_{\mathrm{vol}})^{2}=I_4,
$$

whose eigenspaces are $S$ and $S_{\mathrm{c}}$, and those two are not isomorphic over $\mathbb{R}$. The test: replace $\vec e_z$ by a general real unit $\vec n$ — a statement about the value index survives with $\vec n$ in place of $\vec e_z$, a statement about the chirality operator does not change at all, because the grading is built from a right multiplier and anticommutes with the frame. A statement that silently changes its meaning is a statement about the frame.

Chirality is a real structure and not a slot: $S_+$ and $S_-$ are isomorphic over $\mathbb{C}$; $S$ and $S_{\mathrm{c}}$ are isomorphic over $\mathbb{C}$ but not over $\mathbb{R}$, and a label that survives a change of frame must be carried by a structure no frame can move. The algebra says this twice — no element of $\mathbb{B}$ acts as the central sign $\chi$, and a module descends to $\mathbb{H}$ only when $k$ is even, so a single copy of $S$ has no real structure. The smallest object with a real structure is two copies, which is the pairing a mass needs: the massive field is the pair, the field confined to one ideal a two-component Weyl field.

### 5. The unpolarized module: form and swap instead of a splitting

$V=\mathbb{B}$ with $L(\tilde Q)\tilde X=\tilde Q\tilde X$ and $R(\tilde Q)\tilde X=\tilde X\tilde Q$; the right action is the commutant of the left and is all of it, the double centraliser making the regular module a faithful bimodule with $\operatorname{End}_{\mathbb{B}}(V)=R(\mathbb{B})$. The rank-one idempotents $\Pi_u=\tfrac12(e_t+iu\cdot\vec e)$ with $u\in\mathbb{C}^{3}$, $u\cdot u=1$, form a complex surface, and $\mathbb{B}\Pi_u$ depends only on the kernel line of $\Pi_u$; two idempotents with distinct kernels give complementary ideals, so a splitting is an unordered pair of distinct points of $\mathbb{P}^{1}$ and none is canonical — the automorphisms (right multiplications by invertibles) move the pairs transitively, and the idempotent pair and the tensor split of the Pauli display are the same splitting written twice.

What is canonical instead is a form and a swap:

$$
\beta(\tilde X,\tilde Y)=\operatorname{Sc}(\tilde X\tilde Y),\qquad \operatorname{Gram}=\operatorname{diag}(1,-1,-1,-1),\qquad \sigma(L_aR_b)=L_bR_a .
$$

The form is symmetric, non-degenerate and indefinite, splitting the endomorphism algebra as $\operatorname{Sym}^{2}V\oplus\Lambda^{2}V$ of dimensions $10+6$; the swap is an involution and an anti-automorphism, the only canonical operation that refers to the two sides without choosing one. The conjugate pair is not a splitting of this module: $S_{\mathrm{c}}$ is a module for the conjugate algebra, isomorphic to $S$ over $\mathbb{C}$, and the grading that separates them is not an element of the algebra — the central sign $\chi$ satisfies $\chi^{2}=e_t$, is central, and lies outside $\mathbb{B}$.

### 6. The category: one projective line, Möbius action, no real chirality operator

The lattice is $0\subset\{\text{minimal left ideals}\}\subset\mathbb{B}$, the middle layer a projective line of pairwise incomparable ideals each minimal and maximal. The parameter is the kernel line, not the image line — left ideals are indexed by $\ker\tilde Q_{\mathrm{id}}$ and right ideals by $\operatorname{im}\tilde Q_{\mathrm{id}}$, and applying the image criterion to the left family is the standard error.

The invertibles act on the line by Möbius transformations:

$$
\tilde Q\cdot[\zeta]=[P\zeta],\qquad z'=\frac{az+b}{cz+d},\qquad \mathbb{B}^{\times}/\mathbb{C}^{\times}e_t\cong PGL_2(\mathbb{C})\cong\operatorname{Aut}_{\mathbb{C}}(\mathbb{B})\cong SO_{+}(1,3),
$$

transitively, and simply transitively on ordered triples of distinct points; in the chart of the standard family $\tilde\Pi_{\mathrm{id},++}$ sits at $z=0$ and $\tilde\Pi_{\mathrm{id},--}$ at $z=\infty$, and the stabiliser of a point is a Borel subgroup of complex dimension two. Coefficient conjugation has no fixed point on the family: it acts by $t\mapsto-1/\bar t$, so no minimal left ideal is stable under the real structure, and on the real subfamily $\mathbb{P}^{1}(\mathbb{R})$ it acts as the antipodal map — there is no real chirality operator in this algebra.

Two readings of this: a polarization is a null direction, since a Lorentz transformation moves the line of a minimal left ideal by a Möbius map, so the family of spin frames is the whole celestial sphere and not a discrete set, with the stabiliser the little group of the choice; and there is no Hilbert space outside the algebra, because the regular module is faithful — every element is a distinct operator on the carrier and every element of the carrier is a vector the algebra acts on, so there is nowhere else for either to live. The archive's "two components" is exactly the multiplicity: two copies of one simple module, exchangeable by an isomorphism that changes no physics.

## What the Article Does Not Claim

- It states the module structure and not the norms: which modules carry a mass, a causal sign or positivity are norm questions belonging to later entries.
- Two assignments are labelled and not proved: that the left action carries the dynamics and the right action the frame, and the identification of the line of polarizations with the sphere of null directions (via $PGL_2(\mathbb{C})\cong SO_{+}(1,3)$ as real groups).
- Fock space and the infinite-dimensional Hilbert space of a quantum field are not this carrier: the regular module is finite and eight-real-dimensional, and an infinite direct sum of copies is not in this section.
- The Dirac module $\Delta_\Phi=S\oplus S_{\mathrm{c}}$ is not $S\oplus S$: there the summands are related by a real structure and are not isomorphic over $\mathbb{R}$.
- The ladder reading is kinematics, not dynamics: it does not say when a step is taken and supplies no operator that takes it.

## Five-Sentence Summary

1. The algebra is a module over itself with submodules the ideals, it is Artinian, semisimple and simple with length two, and its endomorphisms are the algebra itself with the centre as bimodule endomorphisms.
2. There is one simple module $S\cong\mathbb{C}^{2}$, every module is a direct sum of copies, and every dimension is doubled, so the module category is that of $\mathbb{C}$ and carries no biquaternion content.
3. Freeness, and with it the descent to a quaternionic module, holds exactly when the number of copies is even, so a single value has no real structure and the smallest real object is a pair.
4. Each spinor space splits intrinsically into a diagonal line and a mixed line, the ladder has exactly two square-zero rungs, and the representative moves only the mixed coordinates while the Hermitian norm is invariant only on the circle $|t|=1$.
5. The splitting visible in the Pauli display is the value index of a chosen root and not the chirality operator, the operator being the $\mathbb{R}$-inequivalent pair $(S,S_{\mathrm{c}})$ graded by $-iR_{\vec e_z}$, while the minimal left ideals form a projective line on which the invertibles act as $PGL_2(\mathbb{C})\cong SO_{+}(1,3)$ with no fixed point under conjugation.

## One-Sentence Version

The algebra acting on itself gives one simple two-complex-dimensional module repeated twice, a projective line of polarizations with a Lorentz action, and a module category that is the complex one doubled — so all biquaternion physics must live in what the module cannot see.

## What This Simplification Omits

- The readings I.4.f (composition and probability as two structures), I.4.g (the operator acts on one side), I.4.i's coordinate discussion and I.4.k in full; the detailed $\beta|_S$ matrix; the Summary of Notation and Further Reading.

Kept: the regular-module table with Artinian, semisimple, simple and length; the endomorphism and bimodule-endomorphism statements; the ideal lattice with the real-dimension-four minimal ideals; the base-field-independence argument; the annihilator statement for nilpotent and non-nilpotent zero divisors; the simple module with $\dim_{\mathbb{C}}S=2$, the free-iff-even parity, the real-structure criterion and the Morita equivalence with doubled dimensions; the spinor split, the intrinsic form, the two rungs with their cap reason, the representative action with $a'=a$, $\digamma_{-+}'=t^{-1}\digamma_{-+}$ and the norm $\tfrac12(|a|^{2}+|\digamma_{-+}|^{2})$ under $|t|=1$; the star's right-index grouping; the invisible Pauli splitting with the $\vec n$ test and the grading $-iR_{\vec e_z}$; the unpolarized form, Gram matrix, $10+6$ split and swap; and the projective-line category with its Möbius action, Borel stabiliser, the $t\mapsto-1/\bar t$ no-fixed-point result and the celestial-sphere boundary.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the module's own decomposition, and the projection read is the carrier.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
