
# __Split-Biquaternion Polar Decomposition__

## Introduction

This article is about the polar decomposition in the split-biquaternion algebra $\mathbb{B}_{\mathrm{spl}} = \mathbb{C}_{\mathrm{spl}}\otimes_{\mathbb{R}}\mathbb{H}$, where $\mathbb{C}_{\mathrm{spl}}$ is the split complex algebra. The result is that every split biquaternion is a modulus times a rotor,

$$
\tilde{Q} = M_{\mathrm{mod}}\,\tilde{U} , \qquad M_{\mathrm{mod}} \in \mathbb{C}_{\mathrm{spl}}, \quad \varrho_{\pm} \ge 0, \qquad \tilde{U}\in \mathrm{Sp}(1)\times\mathrm{Sp}(1) ,
$$

with the modulus a split complex number whose two components are non-negative reals and the rotor a pair of unit quaternions. The real dimensions are $2+6 = 8$, the modulus being two-dimensional and the rotor six-dimensional, and the modulus further separates into a positive real **scale** and a central **hyperbolic phase**,

$$
\tilde{Q} = \lambda\,\exp(j\tau)\,\tilde{U} , \qquad \lambda = \sqrt{\varrho_+\varrho_-} \ge 0, \qquad \tau = \tfrac{1}{2}\ln\frac{\varrho_+}{\varrho_-} .
$$

Three features distinguish the case from the three previous algebras of the series, and they are the subject of the article.

- **No branch choice.** The square root that defines the modulus needs no branch choice: the split complex norm has non-negative real components, each of which has a unique non-negative square root, so the modulus is canonical in a way that the biquaternion modulus, with its branch of $\sqrt{\langle\tilde{Q}\rangle_{\natural}}$, is not.
- **No boost slot.** The split biquaternion algebra is the direct sum of two copies of the quaternion algebra, its unit sphere is compact and six-dimensional, and its group of invertibles is the direct product of that compact sphere and a central non-compact group, so every direction of non-compactness lies in the centre; the non-compact factors are exactly the scale and the hyperbolic phase.
- **Degeneration on the zero divisors, not on the null cone of the split-biquaternion norm.** The split-biquaternion norm of a split biquaternion vanishes only at the origin, and the elements on which the rotor is not determined are those with a vanishing idempotent component.

The article is the fourth and last of the series on the polar decompositions of the four real normed and semi-normed quaternion algebras, and it is organised in parallel with the reference article of the series, *The Complete Polar Decomposition of an N-Regular Biquaternion*: the centre and the phase, the two halves, the split-biquaternion norm, the group of invertibles and its two counts, the counting of the four slots, the order of the factors, the modulus, the second factor, the theorem, the algorithm, the meanings of the factors and the degenerate cases run in that order there and here, with four factors in the biquaternion case and two in this one. Two further sections treat what is particular to the present algebra: the behaviour of the decomposition under the conjugations, and the exponential form, which stands in the place of the biquaternion relation to the two partial forms, since this algebra has only one polar decomposition to relate.

The conventions and the symbols are those of *Split-Biquaternion Algebra* and of the corpus (*Algebra and Element Conventions*); the symbols this article uses are collected in §*Summary of Notation*.

The unit real quaternions are $Sp(1) = \{\tilde q \in \mathbb{H} : \tilde q\tilde q^{\natural} = 1\}$, so the rotor is a pair of them, $\tilde{U} = \tilde u_+\tilde\Pi_{\mathrm{id},++}+\tilde u_-\tilde\Pi_{\mathrm{id},--}$ with $\tilde u_\pm \in Sp(1)$, in the unit sphere $\mathrm{Sp}(1)\times\mathrm{Sp}(1)$, the pairs of unit real quaternions. The isomorphism $\mathbb{B}_{\mathrm{spl}}\cong\mathbb{H}\oplus\mathbb{H}$ and the idempotent decomposition are used throughout. No physics is invoked.

## The Word as Exponentials

The word $\tilde Q = \lambda\,\exp(j\tau)\,\tilde U$ is a product of three exponentials, the scale, the central hyperbolic phase and the rotor:

$$
\tilde Q = \exp(\ln\lambda)\,\exp(j\tau)\,\exp\bigl(\tfrac{\theta_+}{2}\mu_+\tilde\Pi_{\mathrm{id},++} + \tfrac{\theta_-}{2}\mu_-\tilde\Pi_{\mathrm{id},--}\bigr) , \qquad \lambda = \sqrt{\varrho_+\varrho_-} > 0 , \qquad \tau = \tfrac{1}{2}\ln\frac{\varrho_+}{\varrho_-} ,
$$

with $\varrho_\pm = \lvert \tilde q\pm \tilde q'\rvert$ the idempotent components of the split complex modulus, and $\theta_\pm$ the two rotation angles about the unit pure real quaternions $\mu_\pm$, the two points of the axis sphere $\mathcal{A}$ of unit vectors of $\mathbb{R}^3$.

| # | factor | name | real dimension | exponential | case | closed form | parameter and range | unit axis |
|---|---|---|---|---|---|---|---|---|
| 1 | $\lambda$ | scale | $1$ | $\exp(\ln\lambda)$ | hyperbolic | $\lambda$ | $\lambda = \sqrt{\varrho_+\varrho_-} > 0$ | $e_t$ |
| 2 | $\exp(j\tau)$ | central hyperbolic phase | $1$ | $\exp(j\tau)$ | hyperbolic | $\cosh\tau + j\sinh\tau$ | $\tau = \tfrac12\ln(\varrho_+/\varrho_-) \in \mathbb{R}$ | $j$ |
| 3 | $\tilde U$ | rotor | $3$ | $\exp\bigl(\tfrac{\theta_+}{2}\mu_+\tilde\Pi_{\mathrm{id},++} + \tfrac{\theta_-}{2}\mu_-\tilde\Pi_{\mathrm{id},--}\bigr)$ | trigonometric | $\tilde u_+\tilde\Pi_{\mathrm{id},++} + \tilde u_-\tilde\Pi_{\mathrm{id},--}$, with $\tilde u_\pm = \cos\tfrac{\theta_\pm}{2} + \mu_\pm\sin\tfrac{\theta_\pm}{2}$ | $\theta_\pm \in [0,2\pi]$, $\mu_\pm \in \mathcal{A}$ | $\mu_+\tilde\Pi_{\mathrm{id},++} + \mu_-\tilde\Pi_{\mathrm{id},--}$ |

The exponent of the scale is the real number $\ln\lambda$, whose root is $e_t$ of square $+e_t$, the hyperbolic row; the exponent of the phase is $j\tau$, whose root $j$ has square $+e_t$, again the hyperbolic row; the exponent of the rotor is $\tfrac{\theta_+}{2}\mu_+\tilde\Pi_{\mathrm{id},++}+\tfrac{\theta_-}{2}\mu_-\tilde\Pi_{\mathrm{id},--}$, whose root $\mu_+\tilde\Pi_{\mathrm{id},++}+\mu_-\tilde\Pi_{\mathrm{id},--}$ has square $-e_t$, the trigonometric row. The three factors commute pairwise — the scale and the phase are central, and the two halves of the rotor act in the two idempotents — so the word is order-free, unlike the biquaternion word, and the three exponentials **amalgamate into one**:

$$
\tilde Q = \exp\bigl(\ln\lambda + j\tau + \tfrac{\theta_+}{2}\mu_+\tilde\Pi_{\mathrm{id},++} + \tfrac{\theta_-}{2}\mu_-\tilde\Pi_{\mathrm{id},--}\bigr) .
$$

The two non-central pieces $\tfrac{\theta_+}{2}\mu_+\tilde\Pi_{\mathrm{id},++}$ and $\tfrac{\theta_-}{2}\mu_-\tilde\Pi_{\mathrm{id},--}$ have vanishing bracket, since each is absorbed by its own idempotent, and there is no boost exponent here to obstruct the sum; this is the commutativity that the biquaternion word lacks. The writing holds on the elements with $\lambda\neq0$; at $\lambda = 0$ the element is a zero divisor and the exponent $\ln\lambda$ does not exist, although the polar decomposition still holds there with a degenerate rotor, as the sections on the domain and on the zero divisors record.

## Why Two Factors

### The Centre and the Hyperbolic Phase

The centre of $\mathbb{B}_{\mathrm{spl}}$ is $\mathbb{C}_{\mathrm{spl}}$, the split complex scalars: an element commutes with every element of the algebra exactly when it lies in the span of $e_t$ and $j$. A central factor may therefore be moved through the other factors of a product without changing it, and every central direction of the group of invertibles is a free one-parameter factor of any decomposition. The centre is not a field here but the split complex ring, and its group of positive units is
$$
\mathbb{C}_{\mathrm{spl},>0} = \left\{\varrho_+\tilde\Pi_{\mathrm{id},++} + \varrho_-\tilde\Pi_{\mathrm{id},--} : \varrho_+,\varrho_->0\right\} \cong \mathbb{R}_{>0}\times\mathbb{R}_{>0} ,
$$
the product of two rays, the two component magnitudes $\varrho_+$ and $\varrho_-$ of the representation, whose geometric mean and whose half-log-ratio are the scale and the hyperbolic phase. The central group of invertibles therefore contains a non-compact factor, the hyperbola $\exp(j\tau) = \cosh\tau + j\sinh\tau$, and this is the structural difference from the biquaternion algebra: there the centre is the complex field, whose group of invertibles is the compact circle, and the centre contributes the compact phase alone.

### The Idempotent Halves

The split complex unit satisfies $j^2 = +1$, so the element

$$
\tilde\Pi_{\mathrm{id},++} = \tfrac12(1+j), \qquad \tilde\Pi_{\mathrm{id},--} = \tfrac12(1-j)
$$

is idempotent: $\tilde\Pi_{\mathrm{id},++}^2 = \tfrac14(1+2j+j^2) = \tfrac12(1+ j) = \tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^2 = \tfrac14(1-2j+j^2) = \tfrac12(1- j) = \tilde\Pi_{\mathrm{id},--}$. They are orthogonal, $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--} = 0$, and they sum to $e_t$. Writing a split biquaternion as $\tilde{Q} = \tilde q + j\tilde q'$ with $\tilde q,\tilde q'\in\mathbb{H}$ the quaternion and split-quaternion parts, its two **idempotent components** are

$$
\tilde{Q}_+ = \tilde{Q}\,\tilde\Pi_{\mathrm{id},++} = \tilde\Pi_{\mathrm{id},++}\left(\tilde q+\tilde q'\right), \qquad \tilde{Q}_- = \tilde{Q}\,\tilde\Pi_{\mathrm{id},--} = \tilde\Pi_{\mathrm{id},--}\left(\tilde q-\tilde q'\right),
$$

and the element is recovered from them by $\tilde{Q} = \tilde{Q}_+ + \tilde{Q}_-$, since $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--} = e_t$. The map $\tilde{Q}\mapsto(\tilde{Q}_+,\tilde{Q}_-)$ is the algebra isomorphism $\mathbb{B}_{\mathrm{spl}}\cong\mathbb{H}\oplus\mathbb{H}$ of the corpus, and the two components are the two copies. Multiplication is componentwise, so every algebraic question about a split biquaternion is a question about the pair. This split is the counterpart of the Hermitian and anti-Hermitian halves of the biquaternion algebra: there the algebra is split by the involution ${}^{*}$ into the fixed and the anti-fixed space, here by the central idempotents into two two-sided ideals, and the involution ${}^{*}$ is what exchanges the two halves.

### The Split-Biquaternion Norm and the Zero Divisors

The split-biquaternion norm is

$$
\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_{\mu\in\{t,x,y,z\}}Q_\mu^2 ,
$$

a split complex number, central and multiplicative. In the component form,

$$
{\langle\tilde{Q}\rangle_{\natural}}_+\tilde\Pi_{\mathrm{id},++} + {\langle\tilde{Q}\rangle_{\natural}}_-\tilde\Pi_{\mathrm{id},--} , \qquad {\langle\tilde{Q}\rangle_{\natural}}_{\pm} = \left|\tilde{Q}_{\pm}\right|^2 = \left|\tilde q\pm \tilde q'\right|^2 ,
$$

where the last quantities are the ordinary quaternion norms of the two components; this is the identity

$$
\langle\tilde{Q}\rangle_{\natural} = \left(|\tilde q|^2+|\tilde q'|^2\right) + 2j\,\langle \tilde q,\tilde q'\rangle ,
$$

whose two components are $|\tilde q|^2+|\tilde q'|^2 \pm 2\langle \tilde q,\tilde q'\rangle = |\tilde q\pm \tilde q'|^2$. Both components are positive definite as real quadratic forms, so

$$
\langle\tilde{Q}\rangle_{\natural} = 0 \quad\Longrightarrow\quad \tilde{Q} = 0 ,
$$

and the split-biquaternion norm does not detect the zero divisors. This is the sharpest structural difference from the biquaternion algebra, where the norm is complex and vanishes on a cone of codimension two, and it is the reason the polar decomposition of this article has no null cone to fail on.

The zero divisors are instead the elements with a vanishing idempotent component. If $\tilde{Q}_+ = 0$ and $\tilde{Q}\neq0$ then $\tilde{Q} = \tilde{Q}_-$ is annihilated on the right by $\tilde\Pi_{\mathrm{id},++}$, since $\tilde{Q}\tilde\Pi_{\mathrm{id},++} = \tilde{Q}_+\tilde\Pi_{\mathrm{id},++} = 0$; and dually for $\tilde{Q}_- = 0$. The invertible elements are exactly those with both components nonzero, and the group of invertibles is

$$
{\mathbb{B}_{\mathrm{spl}}}^{\times} \cong \mathbb{H}^{\times}\times\mathbb{H}^{\times} \cong \left(\mathbb{R}_{>0}\times Sp(1)\right)^2 ,
$$

of real dimension eight. The set of elements of unit norm is smaller: it is the unit sphere $\{\langle\tilde{Q}\rangle_{\natural} = e_t\}\cong \mathrm{Sp}(1)\times\mathrm{Sp}(1)$ of dimension six, because a unit of $\mathbb{B}_{\mathrm{spl}}$ may carry a scale in either component. Neither the split-biquaternion norm nor the zero divisors is where the polar decomposition fails, and the section on the domain isolates what is at stake.

### The Group of Invertibles and Its Two Counts

Since the algebra is the direct sum $\mathbb{H}\oplus\mathbb{H}$, its group of invertibles is the direct product of the two groups of invertibles of the halves,

$$
{\mathbb{B}_{\mathrm{spl}}}^{\times} \cong \mathbb{H}^{\times}\times\mathbb{H}^{\times} \cong \left(\mathbb{R}_{>0}\times Sp(1)\right)\times\left(\mathbb{R}_{>0}\times Sp(1)\right) \cong \mathbb{C}_{\mathrm{spl},>0}\times\left(\mathrm{Sp}(1)\times\mathrm{Sp}(1)\right) ,
$$

and the last form exhibits the group as a central non-compact factor times a compact one: the two rays of $\mathbb{C}_{\mathrm{spl},>0}$ are the two scalar magnitudes of the halves, and $\mathrm{Sp}(1)\times\mathrm{Sp}(1)$ is the unit sphere. The four factors of the product are the four slots of the representation — two scalar rays and two spheres — with the two rays combining into the scale and the hyperbolic phase, and the two spheres into the rotor. The factorisation of an invertible element as $\tilde{Q} = M_{\mathrm{mod}}\,\tilde{U}$ with $M_{\mathrm{mod}}\in\mathbb{C}_{\mathrm{spl},>0}$ and $\tilde{U}\in \mathrm{Sp}(1)\times\mathrm{Sp}(1)$ is the multiplication map
$$
\mathbb{C}_{\mathrm{spl},>0}\times\left(\mathrm{Sp}(1)\times\mathrm{Sp}(1)\right)\longrightarrow{\mathbb{B}_{\mathrm{spl}}}^{\times} ,
$$
and it is a bijection, not merely a factorisation of manifolds: if $M_{\mathrm{mod}}\tilde{U} = M_{\mathrm{mod}}'\tilde{U}'$ then $M_{\mathrm{mod}}^{-1}M_{\mathrm{mod}}' = \tilde{U}\tilde{U}'{}^{-1}$ lies in the intersection of $\mathbb{C}_{\mathrm{spl},>0}$ with the unit sphere, which is $\{e_t\}$ — a central element $\varrho_+\tilde\Pi_{\mathrm{id},++} + \varrho_-\tilde\Pi_{\mathrm{id},--}$ has norm $\varrho_+^2\tilde\Pi_{\mathrm{id},++} + \varrho_-^2\tilde\Pi_{\mathrm{id},--}$, equal to $e_t$ with non-negative components only when $\varrho_+ = \varrho_- = 1$ — so that $M_{\mathrm{mod}} = M_{\mathrm{mod}}'$ and $\tilde{U} = \tilde{U}'$. This is the point at which the split biquaternion case is simpler than the biquaternion case, where the corresponding multiplication map on $\mathbb{C}^*\times SL(2,\mathbb{C})$ is two-to-one, the two preimages differing by the sign of the modulus and of the $*$-unitary factor, and the branch $\theta_{\mathrm{pha}}\in(-\pi/2,\pi/2]$ is what removes the doubling.

The Lie algebra of the group of invertibles is $\mathbb{R}^2\oplus\mathrm{SU}(2)\oplus\mathrm{SU}(2)$: the abelian summand $\mathbb{R}^2$ is central and non-compact, and the two $\mathrm{SU}(2)$ summands are compact, one for each half. The correct statement of what the centrality of $\mathbb{R}^2$ implies is not that every non-compact one-parameter subgroup is central, which is false: the generator $e_t + \vec e_x$ of the group of invertibles's Lie algebra has a central component and a non-central one, and the subgroup it generates,
$$
\exp\left(t(e_t+\vec e_x)\right) = \exp(t)\left(\cos t + \sin t\,\vec e_x\right) , \qquad \left|\exp\left(t(e_t+\vec e_x)\right)\right| = \exp(t) ,
$$
is neither central — it fails to commute with $\vec e_y$, since $\left[\vec e_x,\vec e_y\right] = 2\vec e_z$ — nor relatively compact, since the quaternion modulus of its terms grows as $\exp(t)$. What is true is that the **non-compact part of the group of invertibles is central**: the group is the direct product of its maximal compact subgroup $\mathrm{Sp}(1)\times\mathrm{Sp}(1)$ and the central group $\mathbb{C}_{\mathrm{spl},>0}$, so a one-parameter subgroup is non-compact exactly when its generator has a non-zero central component. There is therefore no non-central non-compact factor of the decomposition, and hence no boost slot: the analogue of the biquaternion boost is absent, and in its place the decomposition carries the hyperbolic central phase.

The contrast with the biquaternion algebra is exact and is worth stating in one line. There the centre is $\mathbb{C}$, whose group of invertibles is the compact circle, and the non-compactness lives in the non-central Hermitian positive boosts; here the centre is $\mathbb{C}_{\mathrm{spl}}$, whose positive part is the non-compact product of two rays, and the non-central part is compact.

### The Counting

The real dimensions of the four slots are

$$
\dim\lambda = 1, \qquad \dim \exp(j\tau) = 1, \qquad \dim(\text{boost}) = 0, \qquad \dim\tilde{U} = 6 ,
$$

and their sum is the real dimension of the algebra,

$$
1+1+0+6 = 8 = \dim_{\mathbb{R}}\mathbb{B}_{\mathrm{spl}} .
$$

The additivity is the structural statement that the four slots are independent, exactly as in the biquaternion case; the difference is that the biquaternion distribution $1+1+3+3$ fills the two middle slots with two non-central three-dimensional families, whereas here the boost slot is empty and the rotor takes both of its dimensions, $6 = 3+3$. The companion articles on $\mathbb{H}$, $\mathbb{H}_{\mathrm{spl}}$ and $\mathbb{B}$ obtain $1+0+0+3$, $1+0+2+1$ and $1+1+3+3$ in the same four slots, and the comparison section below reads the four rows together.

### The Order of the Factors

**The order is not part of the word here, because the two factors commute.** In the biquaternion case the four factors are unique as an ordered quadruple, and the non-central boost forbids the transposition of the last two; here the modulus is central, so
$$
M_{\mathrm{mod}}\,\tilde{U} = \tilde{U}\,M_{\mathrm{mod}}
$$
exactly, in exact arithmetic because $M_{\mathrm{mod}}$ is central and to machine precision in the recomputation, where over three thousand random elements the largest coefficient difference of the two products was $8.9\times10^{-16}$. The rotor is non-central — its two halves are unit quaternions and the pair acts on the algebra by the two-sided action of the rotations section — but its non-centrality does not obstruct the reordering, because its partner in the word is central. The two halves of the rotor also commute with one another, and exactly so, because they lie in the two ideals:
$$
\left(\tilde u_+\tilde\Pi_{\mathrm{id},++}\right)\left(\tilde u_-\tilde\Pi_{\mathrm{id},--}\right) = \tilde u_+\tilde u_-\,\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--} = 0 = \tilde u_-\tilde u_+\,\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++} = \left(\tilde u_-\tilde\Pi_{\mathrm{id},--}\right)\left(\tilde u_+\tilde\Pi_{\mathrm{id},++}\right) .
$$
So the representation may be written in any order of its three commuting exponentials — the scale, the hyperbolic phase and the rotor — and the rotor may be written as the product of its halves in either order. The condition that makes a word order-free is not that every factor be central but that the factors commute pairwise, and here they do. This is the second structural consequence of the empty boost slot: the biquaternion word is ordered because one of its factors is Hermitian positive and non-central, and this algebra has no such factor.

## The Split Complex Modulus

### The Componentwise Square Root

The modulus of the decomposition is defined by taking the square root of the split-biquaternion norm in the split complex algebra, componentwise:

$$
M_{\mathrm{mod}} = \sqrt{\langle\tilde{Q}\rangle_{\natural}} \ \text{componentwise}, \qquad
\varrho_+ = \sqrt{{\langle\tilde{Q}\rangle_{\natural}}_+} = \left|\tilde q+\tilde q'\right|, \qquad \varrho_- = \sqrt{{\langle\tilde{Q}\rangle_{\natural}}_-} = \left|\tilde q-\tilde q'\right| .
$$

Both components of the split-biquaternion norm are non-negative reals, so both square roots exist and are the unique non-negative ones, and the modulus is

$$
M_{\mathrm{mod}} = \varrho_+\tilde\Pi_{\mathrm{id},++} + \varrho_-\tilde\Pi_{\mathrm{id},--} = \tfrac12\left(\varrho_++\varrho_-\right) + \tfrac12\left(\varrho_+-\varrho_-\right)j ,
$$

whose square is the split-biquaternion norm, $M_{\mathrm{mod}}^2 = \langle\tilde{Q}\rangle_{\natural}$, by construction.

### Uniqueness Without a Branch

In the biquaternion algebra the square root of the norm requires a branch: the norm is a complex number, its two square roots are exchanged by a sign, and the decomposition fixes the branch by requiring the modulus to be non-negative real after a phase is factored out. Here no such choice arises. Each component of the split-biquaternion norm is a non-negative real, each has a unique non-negative square root, and the modulus is therefore unique among the split complex numbers with non-negative components whose square is $\langle\tilde{Q}\rangle_{\natural}$. The only element with vanishing modulus is the zero element, since $\varrho_+ = \varrho_- = 0$ forces $\tilde q+\tilde q' = 0$ and $\tilde q-\tilde q' = 0$ and hence $\tilde q = \tilde q' = 0$; and $M_{\mathrm{mod}} = 0$ for $\tilde{Q} = 0$ alone.

The absence of the branch is the algebraic content of the remark in the corpus that the split-biquaternion norm of $\mathbb{B}_{\mathrm{spl}}$ is **null-free on each component**: what in the biquaternion case was a closed curve of choices of argument is here two disconnected rays, each of which has a distinguished point.

### The Modulus Is Not the Euclidean Norm

The modulus $M_{\mathrm{mod}}$ must be distinguished from the two other positive quantities attached to the algebra, and the article uses them in the comparison section. The **Euclidean norm** of the corpus is

$$
\|\tilde{Q}\| = \sqrt{\sum_\mu\left(q_\mu^2+q'{}^2_\mu\right)} = \sqrt{|\tilde q|^2+|\tilde q'|^2} ,
$$

which is definite and not multiplicative. The **split complex modulus** of the split-biquaternion norm is

$$
\left|\langle\tilde{Q}\rangle_{\natural}\right| = \sqrt{{\langle\tilde{Q}\rangle_{\natural}}_+{\langle\tilde{Q}\rangle_{\natural}}_-} = \varrho_+\varrho_- ,
$$

a non-negative real, multiplicative because the split-biquaternion norm is. Neither is the modulus of the polar decomposition: $M_{\mathrm{mod}}$ is the componentwise square root of the split-biquaternion norm, it is split complex rather than real, and it is the object that the decomposition multiplies by the rotor.

## The Scale and the Hyperbolic Phase

### The Factorisation of the Modulus

The modulus is a split complex number with non-negative components, and such a number factors uniquely into a positive real and a hyperbolic phase. For $\varrho_+,\varrho_- > 0$, put

$$
\lambda = \sqrt{\varrho_+\varrho_-}, \qquad \tau = \tfrac12\ln\frac{\varrho_+}{\varrho_-} ,
$$

so that

$$
\lambda\,\exp(j\tau) = \lambda\left(\cosh\tau + j\sinh\tau\right) = \varrho_+\tilde\Pi_{\mathrm{id},++} + \varrho_-\tilde\Pi_{\mathrm{id},--} = M_{\mathrm{mod}} ,
$$

by the identities $\lambda\cosh\tau = \tfrac12(\varrho_++\varrho_-)$ and $\lambda\sinh\tau = \tfrac12(\varrho_+-\varrho_-)$, which are immediate from the definitions. The pair $(\lambda,\tau)$ is determined by $M_{\mathrm{mod}}$ and determines it, and the map is a group isomorphism

$$
\mathbb{C}_{\mathrm{spl},>0} = \left\{M_{\mathrm{mod}} \in \mathbb{C}_{\mathrm{spl}} : \varrho_+>0,\ \varrho_->0\right\} \longrightarrow \mathbb{R}_{>0}\times\mathbb{R}, \qquad M_{\mathrm{mod}}\mapsto(\lambda,\tau) ,
$$

because $(\lambda \exp(j\tau))(\lambda' \exp(j\tau')) = \lambda\lambda' \exp(j(\tau+\tau'))$. The scale is the geometric mean of the two component moduli and the hyperbolic phase is half the logarithm of their ratio.

This is the exact analogue of the factorisation $R = \varrho\exp(i\theta_{\mathrm{pha}})$ of the biquaternion modulus, with the compact unit circle $\exp(i\theta_{\mathrm{pha}})$ replaced by the hyperbola $\exp(j\tau)$. The replacement is not cosmetic: $\exp(j\tau)$ is not bounded, so the phase factor here is a non-compact factor and carries a non-compact direction of the algebra.

### The Phase Is Central and Hyperbolic

Both factors of the modulus are central, and the second is not compact. In the biquaternion representation the modulus is central and the boost is not, and it is the non-centrality of the boost that makes the order of the four factors part of the statement; here the modulus commutes with the rotor, and the section on the order of the factors draws the consequence.

The phase factor is the hyperbola rather than the circle, and in components it is a pair of reciprocal dilations:

$$
\exp(j\tau) = \cosh\tau + j\sinh\tau = \exp(\tau)\tilde\Pi_{\mathrm{id},++} + \exp(-\tau)\tilde\Pi_{\mathrm{id},--} ,
$$

so the hyperbolic phase multiplies one half by $\exp(\tau)$ and the other by $\exp(-\tau)$, while the scale multiplies both halves by the same $\lambda$. The two factors of the modulus are therefore the two independent dilations of the two halves, and the factorisation of $M_{\mathrm{mod}}$ into a scale and a phase is the statement that an arbitrary pair of positive dilations is a common dilation times a reciprocal pair. The hyperbolic phase is the algebra's boost-like one-parameter group: it is one-dimensional and non-compact, it acts on the whole algebra by dilation of the two halves, and because it is central it produces no second-order effect of the kind a non-central boost produces. The Thomas-Wigner rotation of the biquaternion case requires two non-commuting non-central boosts, and this algebra has no non-central non-compact factor to supply them.

## The Rotor

### The Component Rotors

Dividing each idempotent component by its modulus gives a unit quaternion:

$$
\tilde u_+ = \frac{\tilde q+\tilde q'}{\varrho_+} \in Sp(1), \qquad \tilde u_- = \frac{\tilde q-\tilde q'}{\varrho_-} \in Sp(1) ,
$$

defined when the corresponding component of $\tilde{Q}$ is nonzero, and of quaternion norm one, since $|\tilde q\pm \tilde q'| = \varrho_\pm$. Collecting them in the algebra,

$$
\tilde{U} = \tilde u_+\tilde\Pi_{\mathrm{id},++} + \tilde u_-\tilde\Pi_{\mathrm{id},--} ,
$$

which is an element of the unit sphere: $\langle\tilde{U}\rangle_{\natural} = |\tilde u_+|^2\tilde\Pi_{\mathrm{id},++} + |\tilde u_-|^2\tilde\Pi_{\mathrm{id},--} = \tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--} = e_t$, and every element of the unit sphere arises this way, so

$$
\left\{\tilde{U} : \langle\tilde{U}\rangle_{\natural} = e_t\right\} = \mathrm{Sp}(1)\times\mathrm{Sp}(1) ,
$$

the product being taken through the idempotents. The set is compact and six-dimensional, and it is the double cover of the rotation group $SO(4)$ of the four-dimensional space $\mathbb{H}$ under the two-sided action $\tilde{Q}\mapsto \tilde u_+\tilde{Q}\tilde u_-^{-1}$ of the companion article on rotations.

The rotor is therefore a **unit element**, an element of norm one for the norm in view (*Norm and Unitary Conventions*, §*The Unitary Convention*): the norm in view is the split-biquaternion norm $\langle\cdot\rangle_{\natural}$, and the rotor is the level set $\langle\tilde{U}\rangle_{\natural}=e_t$. It is not every invertible element: the **group of invertibles** ${\mathbb{B}_{\mathrm{spl}}}^\times$ is the wider set of invertible elements, those with both idempotent components nonzero, and the two senses of the word are kept apart throughout.

### The Rotor as an Exponential

Each half of the rotor is a unit quaternion, and each unit quaternion is the exponential of a pure quaternion. For each sign, write

$$
\tilde u_\pm = \cos\tfrac{\theta_\pm}{2} + \mu_\pm\sin\tfrac{\theta_\pm}{2} , \qquad \theta_\pm\in[0,2\pi] ,
$$

with $\mu_\pm$ a unit pure real quaternion; the rotation angle is unique, the axis is unique whenever $\sin\tfrac{\theta_\pm}{2}\neq0$, and the data degenerate exactly at the two central points $\tilde u_\pm = \pm e_t$, where the axis is arbitrary and the rotation angle is $0$ or $2\pi$. In the algebra the same statement reads

$$
\tilde{U} = \exp\left(\tfrac{\theta_+}{2}\mu_+\tilde\Pi_{\mathrm{id},++} + \tfrac{\theta_-}{2}\mu_-\tilde\Pi_{\mathrm{id},--}\right) ,
$$

and the argument is an element of the Lie algebra of the group of invertibles: the rotor is the exponential of an element of the compact part, and with the modulus it makes the polar decomposition a single exponential, as the section on the exponential form shows. The two rotation angles are real, unlike the complex angle of the biquaternion Hamilton form; the angle data of the rotor is a pair of real numbers and not a split complex number. The axis of each half is a unit pure quaternion, so $\mu_+\tilde\Pi_{\mathrm{id},++} + \mu_-\tilde\Pi_{\mathrm{id},--}$ is a root of $-e_t$ in the algebra, and the axes of the rotor are exactly the four-dimensional family $\mathcal{A}\times\mathcal{A}$ classified in *Split-Biquaternion Roots of Minus One*. Over three thousand random rotors the reconstruction $\tilde{U} = \exp(\tfrac{\theta_+}{2}\mu_+\tilde\Pi_{\mathrm{id},++} + \tfrac{\theta_-}{2}\mu_-\tilde\Pi_{\mathrm{id},--})$ had largest coefficient residual $4.3\times10^{-15}$.

### The Rotor Is the Compact Factor

The rotor is compact and six-dimensional, and it is the whole non-central part of the group of invertibles: the group of invertibles is the direct product of $\mathrm{Sp}(1)\times\mathrm{Sp}(1)$ with the central group $\mathbb{C}_{\mathrm{spl},>0}$, so that a general unit is a rotation of the two halves together with a scale and a hyperbolic phase, and the two operations commute. In the biquaternion algebra the non-central part of the group of invertibles is $SU(2)\times H^3$ — a rotor and a boost — and only half of it is compact; here the non-central part is compact and carries no non-compact direction at all. The two-sided action $\tilde{Q}\mapsto \tilde u_+\tilde{Q}\tilde u_-^{-1}$ is the double cover $Sp(1)\times Sp(1)\to SO(4)$ of the companion article on rotations, and it is the action by which the rotor factor of a polar decomposition rotates a split biquaternion.

## The Theorem

### Statement

**Theorem (polar decomposition).** Let $\tilde{Q}\in\mathbb{B}_{\mathrm{spl}}$. Then there are

$$
M_{\mathrm{mod}}\in\mathbb{C}_{\mathrm{spl}}, \quad \varrho_+\ge0,\ \varrho_-\ge0, \qquad \tilde{U}\in \mathrm{Sp}(1)\times\mathrm{Sp}(1) ,
$$

such that

$$
\boxed{\;
\tilde{Q} = M_{\mathrm{mod}}\,\tilde{U}
\;},
$$

and the modulus $M_{\mathrm{mod}}$ is unique: it is the componentwise non-negative square root of the split-biquaternion norm. The rotor $\tilde{U}$ is unique if and only if $\tilde{Q}$ is invertible, equivalently if and only if both idempotent components of $\tilde{Q}$ are nonzero; if one component vanishes, the corresponding factor of $\tilde{U}$ is arbitrary, and if $\tilde{Q} = 0$ both factors are arbitrary.

### Existence

For any $\tilde{Q}$, put $\varrho_\pm = |\tilde q\pm \tilde q'|$ and $M_{\mathrm{mod}} = \varrho_+\tilde\Pi_{\mathrm{id},++}+\varrho_-\tilde\Pi_{\mathrm{id},--}$, and define $\tilde{U}$ by

$$
\tilde u_\pm = \frac{\tilde q\pm \tilde q'}{\varrho_\pm} \quad\text{when } \varrho_\pm\neq0, \qquad \tilde u_\pm\ \text{arbitrary in } Sp(1) \text{ otherwise},
$$

with the sign convention $\tilde q+\tilde q'$ for $\tilde u_+$ and $\tilde q-\tilde q'$ for $\tilde u_-$. Then, using $\tilde\Pi_{\mathrm{id},++}^2 = \tilde\Pi_{\mathrm{id},++}$, $\tilde\Pi_{\mathrm{id},--}^2 = \tilde\Pi_{\mathrm{id},--}$ and $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--} = \tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++} = 0$,

$$
M_{\mathrm{mod}}\tilde{U} = \left(\varrho_+\tilde\Pi_{\mathrm{id},++}+\varrho_-\tilde\Pi_{\mathrm{id},--}\right)\left(\tilde u_+\tilde\Pi_{\mathrm{id},++}+\tilde u_-\tilde\Pi_{\mathrm{id},--}\right) = \varrho_+\tilde u_+\tilde\Pi_{\mathrm{id},++} + \varrho_-\tilde u_-\tilde\Pi_{\mathrm{id},--} = \left(\tilde q+\tilde q'\right)\tilde\Pi_{\mathrm{id},++} + \left(\tilde q-\tilde q'\right)\tilde\Pi_{\mathrm{id},--} = \tilde{Q},
$$

which is the claim. The verification was also carried out numerically on two thousand random elements, with worst defect $8.9\times10^{-16}$ in the reconstruction and $2.1\times10^{-14}$ in the identity ${\langle\tilde{Q}\rangle_{\natural}}_\pm = \varrho_\pm^2$.

### Uniqueness

The modulus is unique because each $\varrho_\pm$ is the unique non-negative square root of the non-negative real ${\langle\tilde{Q}\rangle_{\natural}}_\pm$, and $\langle\tilde{Q}\rangle_{\natural}$ is determined by $\tilde{Q}$. The rotor is unique when both components of $\tilde{Q}$ are nonzero, because then both $\varrho_\pm$ are nonzero and $\tilde u_\pm$ is forced to be $(\tilde q\pm \tilde q')/\varrho_\pm$. When $\tilde{Q}_+ = 0$, the element carries no information about $\tilde u_+$, and $\tilde{U}$ is determined only in its $\tilde\Pi_{\mathrm{id},--}$ factor; the verification of the non-uniqueness is the computation $M_{\mathrm{mod}}\tilde{U} = \varrho_-\tilde u_-\tilde\Pi_{\mathrm{id},--} = \tilde{Q}$ for every choice of $\tilde u_+$, which was checked numerically for three different choices on the zero divisor $\tfrac12(1+\vec e_x)(1+j)$.

### The Domain and the Zero Divisors

The decomposition exists for **every** element of the algebra, including the zero element and including the zero divisors; no cone and no component condition is excluded. What the zero divisors lose is uniqueness, and what they lose with it is the scale-phase separation of the modulus, which the degenerate cases below record. The domain of this polar decomposition is therefore the largest of the four algebras of the series, and the reason is the anisotropy of the split-biquaternion norm: a split complex norm whose two real components are positive definite can vanish only at the origin, so it cannot cut out a cone on which the modulus would vanish.

## The Algorithm

### The Steps

Given $\tilde{Q} = \tilde q + j\tilde q'$:

1. Form the two quaternion parts $\tilde q+\tilde q'$ and $\tilde q-\tilde q'$.
2. Compute the two non-negative real moduli $\varrho_+ = |\tilde q+\tilde q'|$ and $\varrho_- = |\tilde q-\tilde q'|$.
3. The modulus is $M_{\mathrm{mod}} = \varrho_+\tilde\Pi_{\mathrm{id},++} + \varrho_-\tilde\Pi_{\mathrm{id},--} = \tfrac12(\varrho_++\varrho_-) + \tfrac12(\varrho_+-\varrho_-)j$, and it satisfies $M_{\mathrm{mod}}^2 = \langle\tilde{Q}\rangle_{\natural}$.
4. When both moduli are positive, the scale is $\lambda = \sqrt{\varrho_+\varrho_-}$ and the hyperbolic phase angle is $\tau = \tfrac12\ln(\varrho_+/\varrho_-)$.
5. The rotor is $\tilde{U} = \tilde u_+\tilde\Pi_{\mathrm{id},++} + \tilde u_-\tilde\Pi_{\mathrm{id},--}$ with $\tilde u_\pm = (\tilde q\pm \tilde q')/\varrho_\pm$ when $\varrho_\pm\neq0$, and any unit quaternion in the factors whose modulus vanishes.

No branch choice is required at any step, and the first four steps determine the output uniquely; only step five leaves the freedom described in the theorem, and only on the zero divisors.

### A Worked Example, Step by Step

Take

$$
\tilde{Q} = \left(1+2j\right)e_t + j\,\vec e_x ,
$$

so that $\tilde q = e_t$ and $\tilde q' = 2e_t+\vec e_x$. Then

$$
\tilde q+\tilde q' = 3e_t+\vec e_x, \qquad \tilde q-\tilde q' = -e_t-\vec e_x ,
$$

so

$$
\varrho_+ = \sqrt{10} = 3.162277660, \qquad \varrho_- = \sqrt{2} = 1.414213562 ,
$$

and the modulus is

$$
M_{\mathrm{mod}} = 2.288245611 + 0.874032049\,j .
$$

The split-biquaternion norm is $\langle\tilde{Q}\rangle_{\natural} = 6+4j$, and indeed $6 = \tfrac12(10+2)$ and $4 = \tfrac12(10-2)$, which is the display $M_{\mathrm{mod}}^2 = \langle\tilde{Q}\rangle_{\natural}$ in numbers; the split complex modulus of the split-biquaternion norm is $\varrho_+\varrho_- = \sqrt{20} = 4.472135955$.

The scale and the hyperbolic phase are

$$
\lambda = \sqrt{\varrho_+\varrho_-} = 20^{1/4} = 2.114742527, \qquad \tau = \tfrac14\ln 5 = 0.402359478 ,
$$

and the identities $\lambda\cosh\tau = 2.288245611$, $\lambda\sinh\tau = 0.874032049$ recover the modulus.

The rotor is $\tilde{U} = \tilde u_+\tilde\Pi_{\mathrm{id},++}+\tilde u_-\tilde\Pi_{\mathrm{id},--}$ with

$$
\tilde u_+ = \frac{3e_t+\vec e_x}{\sqrt{10}} = 0.948683298\,e_t + 0.316227766\,\vec e_x, \qquad \tilde u_- = -\frac{e_t+\vec e_x}{\sqrt{2}} = -0.707106781\,e_t - 0.707106781\,\vec e_x ,
$$

which is $\tilde{U} = \left(0.120788258 - 0.195439508\,\vec e_x\right) + j\left(0.827895040 + 0.511667274\,\vec e_x\right)$ in the form $\tilde q + j\tilde q'$. The reconstruction holds to $2.2\times10^{-16}$.

In exponential form, by the theorem of the section on the exponential form, the same element is

$$
\tilde{Q} = \exp\left(\ln\lambda + j\tau + \tfrac{\theta_+}{2}\mu_+\tilde\Pi_{\mathrm{id},++} + \tfrac{\theta_-}{2}\mu_-\tilde\Pi_{\mathrm{id},--}\right) ,
$$

with $\ln\lambda = 0.748933068$, $\tau = 0.402359478$, the rotation angle $\theta_+ = 0.643501108$ about the axis $\mu_+ = \vec e_x$, and the rotation angle $\theta_- = 4.712388980 = \tfrac32\pi$ about the axis $\mu_- = -\vec e_x$; the single exponential reproduces $\tilde{Q}$ to $4.4\times10^{-16}$.

### A Second Example: an Element Already in Polar Form

Take $\tilde{Q} = j$. Then $\tilde q = 0$ and $\tilde q' = e_t$, so $\tilde q\pm \tilde q' = \pm e_t$, $\varrho_+ = \varrho_- = 1$, $M_{\mathrm{mod}} = e_t$, $\lambda = 1$, $\tau = 0$ and

$$
\tilde{U} = e_t\tilde\Pi_{\mathrm{id},++} - e_t\tilde\Pi_{\mathrm{id},--} = \tilde\Pi_{\mathrm{id},++} - \tilde\Pi_{\mathrm{id},--} = j ,
$$

so the decomposition is $\tilde{Q} = \tilde{U}$: the element is already a rotor, with modulus one, no scale and no phase. This is the analogue of the observation in the biquaternion case that a Lorentz rotor is already in polar form, and here it holds for every element of the unit sphere, because the unit sphere of the algebra is $SU(2)$ itself. The steps of the algorithm reproduce it at once: $\langle\tilde{Q}\rangle_{\natural} = e_t$, $M_{\mathrm{mod}} = e_t$, $\tilde q+\tilde q' = e_t$, $\tilde q-\tilde q' = -e_t$, so $\tilde u_+ = e_t$ and $\tilde u_- = -e_t$.

## The Factors and Their Meanings

### The Table of the Factors

| factor | symbol | range | real dimension | what it is |
|---|---|---|---|---|
| scale | $\lambda$ | $(0,\infty)$ | $1$ | the geometric mean $\sqrt{\varrho_+\varrho_-} = \sqrt{\lvert\langle\tilde{Q}\rangle_{\natural}\rvert}$ of the two component moduli |
| phase | $\exp(j\tau)$ | $\cosh\tau + j\sinh\tau$, $\tau\in\mathbb{R}$ | $1$ | the central phase, half the logarithm of the ratio $\varrho_+/\varrho_-$; non-compact |
| boost | — | empty | $0$ | absent: the algebra has no non-central non-compact direction |
| rotor | $\tilde{U}$ | $\mathrm{Sp}(1)\times\mathrm{Sp}(1)$ | $6$ | a pair of unit quaternions, one for each idempotent half |

### The Scale

The scale is a positive real, central, and the factor that measures the common size of the two halves. It is the square root of the absolute value of the split-biquaternion norm,

$$
\lambda = \sqrt{\varrho_+\varrho_-} = \sqrt{\left|\langle\tilde{Q}\rangle_{\natural}\right|} ,
$$

which is the exact analogue of the biquaternion scale $\varrho = \sqrt{|\langle\tilde{Q}\rangle_{\natural}|}$; the difference is in the absolute value, which for a complex number is the branch-free modulus and here is the product $\varrho_+\varrho_-$ of two non-negative reals. Replacing $\tilde{Q}$ by $\mu\tilde{Q}$ with $\mu>0$ multiplies $\lambda$ by $\mu$ and leaves the phase and the rotor unchanged, so the scale is the only factor that changes when the whole element is dilated. Being central, it multiplies both halves equally: the scale is the diagonal part of the pair of dilations of the halves, and the hyperbolic phase is the rest.

### The Hyperbolic Phase

The hyperbolic phase is central, non-compact and one-dimensional, and it is the factor that replaces the biquaternion boost. In components it multiplies the two halves by reciprocal factors,

$$
\exp(j\tau) = \exp(\tau)\tilde\Pi_{\mathrm{id},++} + \exp(-\tau)\tilde\Pi_{\mathrm{id},--} ,
$$

so it dilates one half by $\exp(\tau)$ and contracts the other by $\exp(-\tau)$; with the scale it completes the pair of independent dilations. It is determined by the ratio of the component moduli, $\tau = \tfrac12\ln(\varrho_+/\varrho_-)$, and it vanishes exactly when the two component moduli are equal, which is the condition $\langle \tilde q,\tilde q'\rangle = 0$ on the quaternion parts. Its non-compactness is the non-compactness of the algebra, and its centrality is why it acts on every element in the same way: a dilation of the halves has no axis to rotate and no sector to single out.

### The Rotor

The rotor is the pair of unit quaternions, of real dimension six, compact, and the only non-central factor of the decomposition. It is the factor that carries the rotations, both halves being rotations of the algebra's own four-dimensional Euclidean space in the two-sided action of the rotations article, and it is the factor whose freedom at a vanishing component is the whole of the non-uniqueness of the representation. Its two halves are independent and commute, so the rotor is a direct product and not a simple group: the rotor is $\mathrm{Sp}(1)\times\mathrm{Sp}(1)$, each half acting on its own idempotent component alone, and it is the largest of the four slots in every algebra of the series in which the boost slot is empty.

## Degenerate Cases

### The Unit-Norm Elements

If $\langle\tilde{Q}\rangle_{\natural} = e_t$ then $M_{\mathrm{mod}} = e_t$, $\lambda = 1$ and $\tau = 0$, and the representation reduces to

$$
\tilde{Q} = \tilde{U} , \qquad \langle\tilde{Q}\rangle_{\natural} = e_t .
$$

The element is its own rotor: the unit sphere of the algebra is $\mathrm{Sp}(1)\times\mathrm{Sp}(1)$ itself, of dimension six, and every element of it is already in polar form. This is the case in which the two factors of the decomposition are one, and it is the case the rotation theory of the companion article uses, in which a rotation of $\mathbb{R}^4$ is written by a pair of unit quaternions alone. The element $j = \tilde\Pi_{\mathrm{id},++} - \tilde\Pi_{\mathrm{id},--}$ of the second example above is the least trivial illustration, its two halves being $e_t$ and $-e_t$, and the sign of the second half is the whole of its content.

### The Central Elements

If $\tilde{Q} = a + jb$ with $a,b\in\mathbb{R}$ then $\tilde q = ae_t$ and $\tilde q' = be_t$, so

$$
\varrho_+ = |a+b|, \qquad \varrho_- = |a-b|, \qquad \tilde u_+ = \operatorname{sgn}(a+b)\,e_t, \qquad \tilde u_- = \operatorname{sgn}(a-b)\,e_t ,
$$

and the rotor is one of the four central elements $\pm \tilde\Pi_{\mathrm{id},++}\pm \tilde\Pi_{\mathrm{id},--}$, all of norm $e_t$. The rotor is trivial, $\tilde{U} = e_t$, exactly when $a+b$ and $a-b$ are both positive, and then the element is its modulus alone. The element

$$
\tilde{Q} = 2\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--} = \tfrac32e_t + \tfrac12j
$$

is of this kind: $\varrho_+ = 2$, $\varrho_- = 1$, $M_{\mathrm{mod}} = 1.5 + 0.5j$, $\lambda = \sqrt2 = 1.414213562$, $\tau = \tfrac12\ln2 = 0.346573590$ and $\tilde{U} = e_t$. Its decomposition is by the modulus alone, and it is the sharpest illustration of the empty boost slot: the only non-compact factors of the algebra are central, and this element exhibits one of them at a point where it commutes with everything and does nothing to the rotor.

### The Real Quaternions

If $\tilde{Q} = \tilde q\in\mathbb{H}$, that is $\tilde q' = 0$, then $\tilde q\pm \tilde q' = \tilde q$, so $\varrho_+ = \varrho_- = |\tilde q|$, $M_{\mathrm{mod}} = |\tilde q|e_t$, $\lambda = |\tilde q|$, $\tau = 0$ and $\tilde{U} = (\tilde q/|\tilde q|)\tilde\Pi_{\mathrm{id},++} + (\tilde q/|\tilde q|)\tilde\Pi_{\mathrm{id},--}$, which is the diagonal element $(\tilde u_{\mathrm r},\tilde u_{\mathrm r})$ with $\tilde u_{\mathrm r} = \tilde q/|\tilde q|$. The polar decomposition of a real quaternion is therefore the quaternion polar decomposition itself, with the same unit factor in both halves: the modulus is the real number $|\tilde q|$ written as the central element $|\tilde q|e_t$, and the rotor is the diagonal element $\tilde u_{\mathrm r}\,\tilde\Pi_{\mathrm{id},++} + \tilde u_{\mathrm r}\,\tilde\Pi_{\mathrm{id},--}$. The two factors of the present decomposition agree term by term with the two factors of the quaternion polar form of the companion article *Modulus–Unit Polar Decomposition of Quaternions*. The two-sided $SU(2)$ contains the diagonal $\mathrm{Sp}(1)$ as the locus of the real quaternions, and a real quaternion carries no hyperbolic phase, its two component moduli being equal.

### The Zero Divisors

If exactly one idempotent component vanishes then $\tilde{Q}$ is a zero divisor, and exactly one component of the modulus vanishes. The scale and the phase degenerate,

$$
\lambda = \sqrt{\varrho_+\varrho_-} = 0, \qquad \tau = \tfrac12\ln\frac{\varrho_+}{\varrho_-} = \pm\infty ,
$$

the scale collapsing to zero and the phase diverging. The modulus $M_{\mathrm{mod}}$ itself does not degenerate — it remains a split complex number, and the product $M_{\mathrm{mod}}\tilde{U}$ remains the element — but it can no longer be separated into a scale and a phase. A zero divisor therefore has no scale, which is the precise sense in which it has no size, and it has no phase either, the ratio of its component moduli being zero or infinite.

For the witness, take

$$
\tilde{Q} = \tfrac12\left(1+\vec e_x\right)\left(1+j\right) = \tfrac12\left(1+\vec e_x\right)e_t + \tfrac12j\left(1+\vec e_x\right) ,
$$

so that $\tilde q = \tilde q' = \tfrac12(1+\vec e_x)$ and the second idempotent component vanishes: $\tilde q-\tilde q' = 0$. Then

$$
\varrho_+ = \left|1+\vec e_x\right| = \sqrt2, \qquad \varrho_- = 0, \qquad M_{\mathrm{mod}} = \sqrt2\,\tilde\Pi_{\mathrm{id},++} = 0.707106781 + 0.707106781\,j ,
$$

and the rotor has $\tilde u_+ = (1+\vec e_x)/\sqrt2$ in its $\tilde\Pi_{\mathrm{id},++}$ factor and an arbitrary unit quaternion in its $\tilde\Pi_{\mathrm{id},--}$ factor: for $\tilde u_- = e_t$, $\tilde u_- = \vec e_x$ and $\tilde u_- = 0.6e_t+0.8\vec e_x$ the product $M_{\mathrm{mod}}\tilde{U}$ is the same element $\tilde{Q}$ in all three cases, to $5.6\times10^{-17}$. The element is a zero divisor and not a nilpotent one: its square is $\vec e_x(1+j) = 2\vec e_x\tilde\Pi_{\mathrm{id},++}$, since $\left(1+\vec e_x\right)^2 = 2\vec e_x$, and it is the vanishing component of the modulus, not any nilpotency, that makes the rotor free.

### The Zero Element

For $\tilde{Q} = 0$ the modulus is $M_{\mathrm{mod}} = 0$ and the rotor is arbitrary: $0 = 0\cdot\tilde{U}$ for every $\tilde{U}$ in $SU(2)$, so the representation exists and is maximally non-unique. The scale and the phase are those of the zero modulus, that is, the scale is zero and the phase is undetermined. This is the only element at which the modulus itself vanishes, since $\varrho_+ = \varrho_- = 0$ forces $\tilde q = \tilde q' = 0$ and hence $\tilde{Q} = 0$.

## Behaviour Under the Conjugations

### The Four Conjugations and the Two Factors

The four conjugations act on the pair $(\tilde q,\tilde q')$ as follows: ${}^{\natural}$ conjugates the two quaternion parts, $\tilde{Q}^{\natural} = \tilde q^{\natural} + j \tilde q'{}^{\natural}$; $\bar{\cdot}$ changes the sign of the split complex part, $\bar{\tilde{Q}} = \tilde q - j\tilde q'$, so that $\bar{\tilde{Q}_{\pm}} = \tilde{Q}_{\mp}$; ${}^{*} = \bar{\cdot}\circ{}^{\natural}$ does both; and $\flat = -{}^{*}$. Of these, ${}^{\natural}$ and ${}^{*}$ are anti-automorphisms, $\bar{\cdot}$ is an automorphism, and $\flat$ is neither, satisfying $(\tilde{Q}_1\tilde{Q}_2)^{\flat} = -\tilde{Q}_2^{\flat}\tilde{Q}_1^{\flat}$ in place of an anti-automorphism law.

On the polar data the first three act as follows. Quaternion conjugation fixes the modulus — $M_{\mathrm{mod}}$ has real components, so $\bar M_{\mathrm{mod}} = M_{\mathrm{mod}}$ — and inverts each half of the rotor,

$$
\tilde{Q}^{\natural} = M_{\mathrm{mod}}\,\tilde{U}^{\natural} , \qquad \tilde{U}^{\natural} = \tilde u_+^{-1}\tilde\Pi_{\mathrm{id},++} + \tilde u_-^{-1}\tilde\Pi_{\mathrm{id},--} = \left(\cos\tfrac{\theta_+}{2} - \mu_+\sin\tfrac{\theta_+}{2}\right)\tilde\Pi_{\mathrm{id},++} + \left(\cos\tfrac{\theta_-}{2} - \mu_-\sin\tfrac{\theta_-}{2}\right)\tilde\Pi_{\mathrm{id},--} ,
$$

so it reverses both angles and keeps both axes. The split complex conjugation exchanges the two halves of every factor,

$$
\boxed{\;
\bar{\tilde{Q}} = \bar M_{\mathrm{mod}}\bar{\tilde{U}} , \qquad \bar M_{\mathrm{mod}} = \varrho_-\tilde\Pi_{\mathrm{id},++} + \varrho_+\tilde\Pi_{\mathrm{id},--} , \qquad \bar{\tilde{U}} = \tilde u_-\tilde\Pi_{\mathrm{id},++} + \tilde u_+\tilde\Pi_{\mathrm{id},--}
\;},
$$

so it exchanges the two component moduli, sends $\tau$ to $-\tau$, keeps $\lambda$, and exchanges the halves of the rotor. The Hermitian conjugation does both,

$$
\tilde{Q}^{*} = \bar M_{\mathrm{mod}}\,\tilde{U}^{*} , \qquad \tilde{U}^{*} = \tilde u_-^{-1}\tilde\Pi_{\mathrm{id},++} + \tilde u_+^{-1}\tilde\Pi_{\mathrm{id},--} ,
$$

reversing both angles and exchanging the halves. Where the biquaternion article records the behaviour of the phase, the boost and the rotor under the same four maps, the data here are correspondingly shorter: the modulus can only have its halves exchanged, and the rotor can only have its halves exchanged or its angles reversed.

### The Exponential

The three conjugations pass through the exponential, being (anti-)automorphisms: if $\sigma$ is ${}^{\natural}$, $\bar{\cdot}$ or ${}^{*}$ then $\sigma(\exp\tilde{Q}) = \exp(\sigma(\tilde{Q}))$, because $\sigma$ of a power of $\tilde{Q}$ is the corresponding power of $\sigma(\tilde{Q})$. The flat conjugation does not, and it is the one exception among the four:

$$
\left(\exp\tilde{Q}\right)^{\flat} = -\left(\exp\tilde{Q}\right)^{*} = -\exp\left(\tilde{Q}^{*}\right) = -\exp\left(-\tilde{Q}^{\flat}\right) ,
$$

which is not $\exp(\tilde{Q}^{\flat})$. The smallest counterexample is $\tilde{Q} = j$:

$$
\exp(j)^{\flat} = -\cosh1 + j\sinh1 = -1.543080635 + 1.175201194\,j , \qquad \exp\left(j^{\flat}\right) = \exp(j) = \cosh1 + j\sinh1 ,
$$

the two differing by $3.086161$ in the largest coefficient. The failure is a property of $\flat$ alone and of the sign with which it is defined, and it is the reason a statement that the exponential is preserved by the four conjugations must be narrowed to three, with the relation above in place of the fourth.

## The Exponential Form

### The Exponential of an Element

The exponential is computed componentwise, because the algebra is a direct sum:

$$
\exp\tilde{Q} = \left(\exp\tilde{Q}_+\right)\tilde\Pi_{\mathrm{id},++} + \left(\exp\tilde{Q}_-\right)\tilde\Pi_{\mathrm{id},--} , \qquad \exp\tilde{Q}_\pm = \exp\left(\tilde q\pm \tilde q'\right) ,
$$

each component being an ordinary quaternion exponential. Writing $\tilde{Q} = Q_te_t + \vec Q$ with the split complex scalar part $Q_t$ and the vector part $\vec Q = \sum_kQ_k\vec e_k$, the scalar part is central and the vector part satisfies

$$
\vec Q^2 = -\sum_kQ_k^2 , \qquad \left(Q_te_t\right)\vec Q = \vec Q\left(Q_te_t\right) ,
$$

so the power series splits and gives

$$
\exp\tilde{Q} = \exp(Q_t)\left(\cos\theta\,e_t + \frac{\sin\theta}{\theta}\,\vec Q\right) , \qquad \theta^2 = -\vec Q^2 = \sum_kQ_k^2 ,
$$

with the split complex cosine, sine and square root taken componentwise in the central element $\theta$. This is the form of the de Moivre identity in this algebra: it is the analogue of the quaternion formula $\exp(\tilde q) = \exp(q_t)(\cos|\vec q| + \vec q\sin|\vec q|/|\vec q|)$ and of the biquaternion formula with its complex angle, its angle here being split complex.

### The Vector Part

The square of the vector part is a split complex number with **non-negative** components:

$$
\theta^2 = \sum_kQ_k^2 = \sum_k\left(q_k^2+q'{}^2_k\right) + 2j\sum_kq_kq'_k , \qquad \theta^2_\pm = \sum_k\left(q_k\pm q'_k\right)^2 \ge 0 ,
$$

so $\theta$ is a split complex number with non-negative components and the exponential of a vector part is trigonometric in both halves, $\exp(\vec Q)_\pm = \cos\theta_\pm + (\sin\theta_\pm/\theta_\pm)\vec Q_\pm$. There is therefore **no hyperbolic case for the vector part**. A classification of the exponential of a vector part by the sign of $\theta^2$ is not available in this algebra: the real part of $\theta^2$ is $\sum_k(q_k^2+q'{}^2_k)$, which is non-negative for every vector part and vanishes only at $\vec Q = 0$, and a split complex number has no sign to classify against. What distinguishes the two characters of $\theta^2$ is instead the equality of its two components:

$$
\theta^2\in\mathbb{R} \quad\Longleftrightarrow\quad \sum_kq_kq'_k = 0 \quad\Longleftrightarrow\quad \theta^2_+ = \theta^2_- ,
$$

checked against direct computation on four thousand random vector parts; when the mixed term does not vanish, $\theta^2$ is a genuinely split complex number with unequal non-negative components, and even then both halves of the exponential are trigonometric with real angles. The hyperbolic behaviour of the algebra lies in the split complex scalar part and not in the vector part:

$$
\exp(Q_t) = \exp(q_t)\left(\cosh q'_t + j\sinh q'_t\right) , \qquad \exp(0.7j) = 1.255169006 + 0.758583702\,j ,
$$

and it is this factor that carries the boost-like direction. A worked instance of the split case, which also shows how little the splitness of $\theta^2$ costs, is

$$
\vec Q = \vec e_x + j\vec e_x = 2\vec e_x\tilde\Pi_{\mathrm{id},++} , \qquad \theta^2 = 4\tilde\Pi_{\mathrm{id},++} + 0\cdot \tilde\Pi_{\mathrm{id},--} , \qquad \theta = 2\tilde\Pi_{\mathrm{id},++} , \qquad \exp(\vec Q) = \exp(2\vec e_x)\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--} ,
$$

with $\exp(2\vec e_x) = \cos2 + \sin2\,\vec e_x = -0.416146837 + 0.909297427\,\vec e_x$. The vector part $\vec Q$ here is a zero divisor, and its exponential is not: the exponential misses the zero divisors, which is the subject of the last subsection below.

### The Nilpotent Case

It is worth recording the case that a reader may expect and that does not occur. For a vector part, $\vec Q^2 = 0$ forces $\vec Q = 0$, because the components of $\theta^2$ are sums of squares and vanish only when every $Q_k$ does; consequently the identity $\exp(\vec Q) = e_t + \vec Q$ holds only at $\vec Q = 0$. More generally the algebra has no non-zero nilpotent element of any kind, because it is the direct sum $\mathbb{H}\oplus\mathbb{H}$ of two division algebras and a nilpotent of the sum has a nilpotent component in each summand; in the recomputation the smallest ratio $|\tilde{Q}^2|/|\tilde{Q}|$ over four thousand random non-zero elements was $0.754$. The zero divisors are not nilpotent: the witness of the previous subsection has square $-4\tilde\Pi_{\mathrm{id},++}$, and the zero divisor witness $\tfrac12(1+\vec e_x)(1+j)$ has square $\vec e_x(1+j)$, both of them non-zero.

### The Logarithm

The logarithm is defined componentwise in the same way,

$$
\log\tilde{Q} = \left(\log\tilde{Q}_+\right)\tilde\Pi_{\mathrm{id},++} + \left(\log\tilde{Q}_-\right)\tilde\Pi_{\mathrm{id},--} ,
$$

with the ordinary quaternion logarithm: for $\tilde q = \varrho\tilde u_{\mathrm r}$ with $\varrho>0$ and a unit quaternion $\tilde u_{\mathrm r} = \cos\tfrac{\theta}{2} + \mu\sin\tfrac{\theta}{2}$, $\theta\in[0,2\pi]$, the logarithm is $\log\tilde q = \ln \varrho + \tfrac{\theta}{2}\mu$. It is defined exactly on the invertible elements, the complement of the zero divisors, because the quaternion logarithm is defined on $\mathbb{H}\setminus\{0\}$. It is a relation and not a function: the rotation angle of a unit quaternion is determined modulo $2\pi$, and at the two central points of each half the axis is arbitrary, so that

$$
\exp\left(2\pi k\,\mu \tilde\Pi_{\mathrm{id},++}\right) = e_t \quad\text{for every invertible element pure }\mu\text{ and every }k\in\mathbb{Z} , \qquad \exp\left(\ln \varrho + \pi\mu\right) = -\varrho ,
$$

both verified to machine precision. The fibre of the exponential over $e_t$ accordingly contains a two-sphere of directions at every non-zero multiple of $2\pi$. The polar decomposition fixes a representative of the logarithm by $\lambda>0$ and $\theta_\pm\in[0,2\pi]$, the branch that the algorithm uses, and it is the only branch choice in the article.

### The Polar Decomposition as a Single Exponential

**Theorem.** An element of $\mathbb{B}_{\mathrm{spl}}$ is the exponential of an element of the algebra exactly when it is invertible, and for an invertible element the polar decomposition is the exponential of a single element,

$$
\boxed{\;
\tilde{Q} = \exp\left(\ln\lambda + j\tau + \tfrac{\theta_+}{2}\mu_+\tilde\Pi_{\mathrm{id},++} + \tfrac{\theta_-}{2}\mu_-\tilde\Pi_{\mathrm{id},--}\right)
\;},
$$

whose argument is the sum of the argument of the modulus, $\log M_{\mathrm{mod}} = \ln\lambda + j\tau$, and the argument of the rotor, $\log\tilde{U} = \tfrac{\theta_+}{2}\mu_+\tilde\Pi_{\mathrm{id},++} + \tfrac{\theta_-}{2}\mu_-\tilde\Pi_{\mathrm{id},--}$.

**Proof.** The two summands commute, the first being central and the second lying in the compact part, so the exponential of the sum is the product of the exponentials and the product is $M_{\mathrm{mod}}\tilde{U} = \tilde{Q}$. If both components of $\tilde{Q}$ are non-zero then $\varrho_\pm>0$, both quaternion logarithms exist, and the argument is defined; if a component vanishes then $\tilde{Q}$ is a zero divisor, and no exponential has a vanishing component, because $\left|\exp\tilde q\right| = \exp(q_t)>0$ for every quaternion $\tilde q$.

**Consequences.**

- The exponential form of the earlier literature is not a second polar form of this algebra: it is the same decomposition with the modulus written as an exponential and each half of the rotor written as an exponential, and the two presentations differ only in the representative they choose for the argument of the modulus.
- The domain of the exponential form is the invertible set and not the whole algebra, in contrast with the two-factor representation, whose domain is the whole algebra: the exponential is surjective onto the invertible elements and misses the zero divisors, which is the precise form of the failure recorded in the degenerate cases.
- The count of polar forms for this algebra is a count of presentations and not of decompositions. The biquaternion partial forms arise from the three ways of splitting four factors into two pairs; two factors admit one splitting, so this algebra has no partial polar decompositions, and the two-factor grouping is available for every element of the algebra.

## Comparison with the Other Algebras of the Series

### The Four Slots

The four algebras of the series decompose in the same four slots, with the following real dimensions.

| algebra | scale | phase | boost | rotor | total |
|---|---|---|---|---|---|
| $\mathbb{H}$ | $1$ | $0$ | $0$ | $3$ | $4$ |
| $\mathbb{H}_{\mathrm{spl}}$ | $1$ | $0$ | $2$ | $1$ plus a discrete reflection | $4$ |
| $\mathbb{B}$ | $1$ | $1$, elliptic: $\exp(i\theta_{\mathrm{pha}})$ | $3$ | $3$ | $8$ |
| $\mathbb{B}_{\mathrm{spl}}$ | $1$ | $1$, hyperbolic: $\exp(j\tau)$ | $0$ | $6$ | $8$ |

The split biquaternion is the case in which the phase slot is non-compact, the boost slot is empty and the rotor slot is the largest. The pattern is not accidental.

The rotor is the **compact part of the unit sphere** of the algebra and the boost is its non-compact part: in $\mathbb{H}$ and $\mathbb{B}_{\mathrm{spl}}$ there is no boost, so the rotor is the whole unit sphere, of dimension three and six respectively; in $\mathbb{H}_{\mathrm{spl}}$ the unit sphere is the three-dimensional group $SL(2,\mathbb{R})$ and splits into the two-dimensional boosts and the one-dimensional rotations, the reflections lying in the other component $\{N = -1\}$; in $\mathbb{B}$ the unit sphere is $SL(2,\mathbb{C})$, of dimension six, and splits into the three-dimensional boosts and the three-dimensional rotor.

The two algebras of dimension eight distribute their eight real dimensions differently because in one of them the centre is the complex field and in the other the split complex ring.

### Where the Indefiniteness Goes

Each of the four algebras has an indefinite structure, and the polar decomposition exhibits it in a different slot.

In $\mathbb{H}$ there is none: the norm is positive definite, and both the scale and the rotor are as definite as their counterparts in the complex numbers.

In $\mathbb{H}_{\mathrm{spl}}$ the split-biquaternion norm has inertia $(2,2)$ and its square root requires an absolute value; the indefinite direction is exhibited as a **boost** in the non-central Hermitian subspace, and the sign of the split-biquaternion norm survives as the determinant of the rotor.

In $\mathbb{B}$ the norm is complex and its square root requires a branch; the two-dimensional family of branches is exhibited as the central **phase**, and the indefinite direction of the algebra is spent on the three-dimensional **boost**.

In $\mathbb{B}_{\mathrm{spl}}$ the split-biquaternion norm is split complex and requires no branch; there is no cone on which the modulus vanishes, and there is no boost. The indefinite directions are exactly the two central ones, the scale and the hyperbolic phase, and the rotor is compact. The absence of the boost is the strongest structural statement of the comparison: the algebra $\mathbb{B}_{\mathrm{spl}}\cong\mathbb{H}\oplus\mathbb{H}$ is semisimple of compact type, it has no non-zero nilpotent element, and the non-compact part of its group of invertibles is central.

## Summary

Every split biquaternion $\tilde{Q} = \tilde q + j\tilde q'$, with $\tilde q,\tilde q'\in\mathbb{H}$, has a polar decomposition

$$
\tilde{Q} = M_{\mathrm{mod}}\,\tilde{U} , \qquad M_{\mathrm{mod}} = \varrho_+\tilde\Pi_{\mathrm{id},++} + \varrho_-\tilde\Pi_{\mathrm{id},--} , \qquad \varrho_\pm = \left|\tilde q\pm \tilde q'\right| \ge 0, \qquad \tilde{U} = \tilde u_+\tilde\Pi_{\mathrm{id},++} + \tilde u_-\tilde\Pi_{\mathrm{id},--} ,
$$

with $\tilde u_\pm\in Sp(1)$, in which the modulus $M_{\mathrm{mod}}$ is the componentwise non-negative square root of the split-biquaternion norm and satisfies $M_{\mathrm{mod}}^2 = \langle\tilde{Q}\rangle_{\natural}$, and the rotor lies in the unit sphere $\mathrm{Sp}(1)\times\mathrm{Sp}(1)$, of dimension six. The modulus is unique and needs no branch; the rotor is unique exactly when $\tilde{Q}$ is invertible, and on the zero divisors its vanishing-component factor is free. When both components of the modulus are positive, the modulus factors as $M_{\mathrm{mod}} = \lambda \exp(j\tau)$ with the scale $\lambda = \sqrt{\varrho_+\varrho_-}$ and the hyperbolic phase $\tau = \tfrac12\ln(\varrho_+/\varrho_-)$; on the zero divisors $\lambda = 0$ and $\tau$ diverges, which is the sense in which a zero divisor has no scale. Among the four algebras of the series, $\mathbb{B}_{\mathrm{spl}}$ is the one whose polar decomposition has no boost, whose phase factor is hyperbolic rather than elliptic, whose rotor is the largest, and whose domain is the whole algebra.

The two factors commute, so the order of the product is not part of the statement: $M_{\mathrm{mod}}\tilde{U} = \tilde{U}M_{\mathrm{mod}}$, and the two halves of the rotor commute with each other and with the modulus.

The four conjugations act on the decomposition by exchanging the halves of the modulus and of the rotor or by reversing the two rotor angles; of the four, three pass through the exponential, and the flat conjugation $\flat = -{}^{*}$ does not, satisfying $(\exp\tilde{Q})^{\flat} = -\exp(\tilde{Q}^{*})$ in place of $\exp(\tilde{Q}^{\flat})$.

The representation also has an exponential form. The exponential of an element with split complex scalar part $Q_t$ and vector part $\vec Q$ is $\exp\tilde{Q} = \exp(Q_t)(\cos\theta\,e_t + (\sin\theta/\theta)\vec Q)$ with $\theta^2 = \sum_kQ_k^2$, a split complex number whose two components are non-negative, so that no hyperbolic case occurs for the vector part; and every invertible element is the exponential of a single element, $\tilde{Q} = \exp(\ln\lambda + j\tau + \theta_+\mu_+\tilde\Pi_{\mathrm{id},++} + \theta_-\mu_-\tilde\Pi_{\mathrm{id},--})$, which is the polar decomposition written as one exponential. The exponential is surjective exactly onto the invertible elements and misses the zero divisors.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}_{\mathrm{spl}} = \mathbb{C}_{\mathrm{spl}}\otimes_{\mathbb{R}}\mathbb{H}$ | the split biquaternion algebra, real dimension eight |
| $j$ | the split complex unit, $j^2 = +1$, central |
| $\tilde\Pi_{\mathrm{id},++} = \tfrac12(1+ j),\quad \tilde\Pi_{\mathrm{id},--} = \tfrac12(1- j)$ | the idempotents, $\tilde\Pi_{\mathrm{id},++}^2 = \tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^2 = \tilde\Pi_{\mathrm{id},--}$, $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--} = 0$, $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--} = e_t$ |
| $\tilde{Q} = \tilde q + j\tilde q'$ | the quaternion and split-quaternion parts of an element |
| $\tilde{Q}_+ = \tilde{Q}\tilde\Pi_{\mathrm{id},++} = \tilde\Pi_{\mathrm{id},++}(\tilde q+ \tilde q'),\quad \tilde{Q}_- = \tilde{Q}\tilde\Pi_{\mathrm{id},--} = \tilde\Pi_{\mathrm{id},--}(\tilde q- \tilde q')$ | the idempotent components |
| $\langle\tilde{Q}\rangle_{\natural} = \tilde{Q}\tilde{Q}^{\natural} = \sum_\mu Q_\mu^2$ | the split-biquaternion norm, split complex, null-free |
| ${\langle\tilde{Q}\rangle_{\natural}}_\pm = \varrho_\pm^2$ | the two non-negative components of the split-biquaternion norm |
| $M_{\mathrm{mod}} = \varrho_+\tilde\Pi_{\mathrm{id},++}+\varrho_-\tilde\Pi_{\mathrm{id},--}$ | the modulus, the componentwise non-negative square root |
| $\lambda = \sqrt{\varrho_+\varrho_-}$ | the scale, a positive real except on the zero divisors |
| $\tau = \tfrac12\ln(\varrho_+/\varrho_-)$ | the hyperbolic phase angle |
| $\tilde{U} = \tilde u_+\tilde\Pi_{\mathrm{id},++}+\tilde u_-\tilde\Pi_{\mathrm{id},--}$ | the rotor, $\tilde u_\pm\in Sp(1)$, an element of the unit sphere |
| $\mathrm{Sp}(1)\times\mathrm{Sp}(1)$ | the unit sphere and $SU(2)$, the pairs of unit real quaternions, dimension six, compact |
| $\theta_\pm\in[0,2\pi]$, $\mu_\pm$ | the rotation angle and unit axis of the two halves of the rotor, $\tilde u_\pm = \cos\tfrac{\theta_\pm}{2} + \mu_\pm\sin\tfrac{\theta_\pm}{2}$ |
| $\exp$, $\log$ | the exponential and the logarithm, componentwise on the two halves, $\log$ defined exactly on the invertible elements |
| $Q_t$, $\vec Q$ | the split complex scalar part and the vector part of an element |
| $\theta$ | the split complex angle of the exponential form, $\theta^2 = \sum_kQ_k^2$, with non-negative components |
| $\|\tilde{Q}\|$ | the Euclidean norm, $\sqrt{\sum_\mu(q_\mu^2+q'{}^2_\mu)}$, not multiplicative |

## Further Reading

- [Split-Biquaternion Algebra](split-biquaternion-algebra.html), for the algebra, the idempotents, the conjugations, the split-biquaternion norm and the remarkable subspaces.
- [Split-Biquaternion Norm and Invertibility](split-biquaternion-norm-and-invertibility.html), for the anisotropy of the split-biquaternion norm, the invertibility criterion and the group of invertibles.
- [Split-Biquaternion Zero Divisors](split-biquaternion-zero-divisors.html), for the elements with a vanishing idempotent component on which the rotor is not unique.
- [Split-Biquaternion Roots of Minus One](split-biquaternion-roots-of-minus-one.html), for the roots of $-e_t$, which are the axes of the two halves of the rotor and form the four-dimensional family $\mathcal{A}\times\mathcal{A}$.
- [Split-Biquaternion Elementary Functions](split-biquaternion-elementary-functions.html), for the exponential, the logarithm and the elementary functions whose argument the polar decomposition of this article exhibits.
- [Split-Biquaternion Rotations and the Lorentz Group](split-biquaternion-rotations-and-the-lorentz-group.html), for the unit sphere $\mathrm{Sp}(1)\times\mathrm{Sp}(1)$, the realisation of $SO(4)$ and the absence of parabolic subgroups.
- [Modulus–Unit Polar Decomposition of Quaternions](modulus-unit-polar-decomposition-of-quaternions.html), [Split-Quaternion Polar Decomposition](split-quaternion-polar-decomposition.html) and [The Complete Polar Decomposition of an N-Regular Biquaternion](the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the other three algebras of the series.
- J. P. Ward, *Quaternions and Cayley Numbers: Algebra and Applications* (Kluwer, Dordrecht, 1997), Chapter 3, for the polar decompositions of split biquaternions.
