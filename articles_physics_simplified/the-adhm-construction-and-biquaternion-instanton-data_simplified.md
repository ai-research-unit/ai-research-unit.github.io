# __The ADHM Construction and Biquaternion Instanton Data (simplified)__

----> <a href="../articles_physics/the-adhm-construction-and-biquaternion-instanton-data.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The ADHM construction parametrises all self-dual connections of charge $k$ on the Euclidean slice by finite matrices satisfying two algebraic equations — the vanishing of the real and complex parts of a quaternionic moment map, $\mu_{\mathbb{R}}=0$ and $\mu_{\mathbb{C}}=0$, modulo $\mathrm{U}(k)$ — and the framework's contribution is that this quaternionic language is the algebra's own, with the rank fixed at $N=2$ and the moduli space of dimension $8k$ (or $8k-3$ physically).

The problem this supplies: the companion article exhibited the BPST instanton by hand, but said nothing about where an instanton's *data* comes from, or why a first-order self-duality equation should have any solutions beyond the one written down.

And the ADHM construction is unusual in that its natural language is already the framework's: $\mathbb{R}^4$ is identified with the real-quaternion subspace $\mathbb{H}_{\mathbb{B}}$, the rotation group is $\mathrm{SU}(2)\times\mathrm{SU}(2)$ acting by left and right quaternion multiplication, and a self-dual curvature is one whose components are holomorphic with respect to the quaternionic structure — the moduli space is a quotient of a finite-dimensional quaternionic vector space by a $*$-unitary group, defined by the vanishing of a quaternionic moment map.

## The Load-Bearing Ideas

### 1. Self-duality as a quaternionic equation

On the Euclidean slice $\star^2=+1$ on two-forms, so every two-form splits,

$$
F=\underbrace{\tfrac12(F+\star F)}_{F_+}+\underbrace{\tfrac12(F-\star F)}_{F_-},\qquad \star F_\pm=\pm F_\pm,
$$

and self-duality is $F_-=0$, equivalently $F=\star F$, equivalently three conditions on the six independent components:

$$
F_{12}=F_{34},\qquad F_{13}=-F_{24},\qquad F_{14}=F_{23}.
$$

A solution of this first-order equation is automatically a solution of the second-order Yang–Mills equation by the Bianchi identity, and it saturates the Bogomolny bound $S\ge8\pi^2|\varrho|/g^2$; what this article adds is that the three conditions are the three components of one quaternionic statement.

The quaternionic structure: identify a point of $\mathbb{R}^4$ with a real quaternion,

$$
x=x_4e_t+x_1\vec e_x+x_2\vec e_y+x_3\vec e_z\in\mathbb{H}_{\mathbb{B}},
$$

or, grouping coordinates into two complex numbers by $z_1=x_2+ix_1$, $z_2=x_4+ix_3$, with a pair $(z_1,z_2)\in\mathbb{C}^2$. Multiplication of quaternions is complex-linear in the second factor of $\mathbb{B}=\mathbb{C}\otimes\mathbb{H}$, so it makes $\mathbb{C}^2$ into a quaternionic line: right multiplication by $\vec e_x,\vec e_y,\vec e_z$ generates an action of the quaternion units. The rotation group of the Euclidean slice factors as $\mathrm{SU}(2)_+\times\mathrm{SU}(2)_-$ up to a central $\mathbb{Z}_2$, with $\mathrm{SU}(2)_+$ acting on the self-dual two-forms as the triplet $\mathbf{3}$ and as singlets on the anti-self-dual ones, and $\mathrm{SU}(2)_-$ the other way round — so a self-dual two-form is exactly the component that transforms as the triplet of $\mathrm{SU}(2)_+$ and is a singlet of $\mathrm{SU}(2)_-$, its three independent components being the three components of that triplet.

The practical consequence: the data of a self-dual connection, being quaternionic, should be parametrised by quaternionic linear algebra — which is the content of the ADHM theorem.

### 2. The ADHM equations

Let $k\ge1$ be the instanton number and $N$ the rank of the symmetry group, taken for the framework as $N=2$, and introduce

$$
B_1,B_2\in\operatorname{End}(\mathbb{C}^k),\qquad I\in\operatorname{Hom}(\mathbb{C}^N,\mathbb{C}^k),\qquad J\in\operatorname{Hom}(\mathbb{C}^k,\mathbb{C}^N),
$$

so $B_1,B_2$ are $k\times k$ complex matrices, $I$ is $k\times N$ and $J$ is $N\times k$. The ADHM equations are one real and one complex equation,

$$
\mu_{\mathbb{R}}=[B_1,B_1^{\dagger}]+[B_2,B_2^{\dagger}]+II^{\dagger}-J^{\dagger}J=0\quad\text{in }\mathfrak{u}(k),
$$

$$
\mu_{\mathbb{C}}=[B_1,B_2]+IJ=0\quad\text{in }M_k(\mathbb{C}),
$$

acted on by the $*$-unitary group $\mathrm{U}(k)$ as $B_a\mapsto gB_ag^{-1}$, $I\mapsto gI$, $J\mapsto Jg^{-1}$, under which both equations are equivariant, with the moduli space the quotient

$$
\mathcal{M}_k=\mu^{-1}(0)\big/\mathrm{U}(k),\qquad \mu=(\mu_{\mathbb{R}},\mu_{\mathbb{C}}).
$$

The three real components of $\mu_{\mathbb{R}}$ and the complex equation $\mu_{\mathbb{C}}$ together have $3k^2$ real components, which is the real dimension of $\mathrm{U}(k)\otimes\operatorname{Im}\mathbb{H}$ — which is why $\mu$ is the quaternionic moment map of the data. The quotient preserving $\mu=0$ is the hyperkähler quotient, and it is the statement that the four equations are the components of one quaternionic equation.

The theorem of Atiyah, Drinfeld, Hitchin and Manin is the bijection

$$
\{\text{self-dual connections on }\mathbb{R}^4\text{ of charge }k\}/\text{connection}\ \longleftrightarrow\ \mu^{-1}(0)/\mathrm{U}(k),
$$

realised by an explicit linear-algebra construction: from the data one forms a matrix $\mathcal{A}_{\mathrm{ADHM}}(x)$, linear in the quaternionic coordinate, whose kernel is the relevant space; a normalised basis $v(x)$ of that kernel gives the connection through

$$
\mathcal{A}_{\imath}=\bar v\,\partial v/\partial x_{\imath},
$$

a pure gradient-like expression in the $x$-dependent kernel, with self-duality of $\mathcal{A}$ a consequence of the two equations and the curvature $F_{\imath\jmath}=\bar v\tilde F_{\imath\jmath}v$, $\tilde F$ built from the data. The construction is standard and cited rather than re-derived; its algebraic content is the pair of equations and the quotient.

### 3. The dimension of the moduli space

Counting data, constraints and quotient: $4k^2+4kN$ real parameters, less $3k^2$ from the two equations, less $k^2$ from $\mathrm{U}(k)$, leaving $4kN$. This agrees with $\dim_{\mathbb{R}}\mathcal{M}=4kh^{\vee}$ for a simple group of dual Coxeter number $h^{\vee}$, since $h^{\vee}=N$ for $\mathrm{SU}(N)$. For $N=2$,

$$
\dim_{\mathbb{R}}\mathcal{M}=8k,\qquad \dim_{\mathbb{R}}\mathcal{M}_{\text{physical}}=8k-3,
$$

the second after removing the three-dimensional global $\mathrm{SU}(2)$ rotation that acts trivially on the physical configuration. So $k=1$ has the five moduli of BPST — four translations and one dilatation — and $k=2$ has thirteen.

The dimension count is a check on the construction, not a substitute for it: it says the data can locally parametrise a space of the right size, and it fixes the count of collective coordinates the semiclassical expansion integrates over. The moduli space is infinite-dimensional as a space of connections and finite-dimensional as a manifold, and the ADHM datum is what makes the finite description explicit — the metric on it is induced by the field-space metric, the ADHM coordinates make it computable, and the hyperkähler structure is visible in the quaternionic form of the equations; without the finite description there would be no measure to write, and the collective-coordinate integral would have no domain.

### 4. The minimal datum and the BPST instanton

For $k=1$, $N=2$: $B_1$ and $B_2$ are scalars, $I$ is a row and $J$ a column, and with

$$
B_1=B_2=0,\qquad I=(\rho,\;0),\qquad J=\begin{pmatrix}0\\ \rho\end{pmatrix},\qquad \rho>0,
$$

the complex equation holds identically,

$$
\mu_{\mathbb{C}}=[B_1,B_2]+IJ=0+(\rho,\;0)\begin{pmatrix}0\\ \rho\end{pmatrix}=0,
$$

and the real equation holds because the two moduli are equal,

$$
\mu_{\mathbb{R}}=II^{\dagger}-J^{\dagger}J=|\rho|^2-|\rho|^2=0,
$$

both verified exactly, with the single real parameter $\rho$ the instanton scale. The construction applied to this datum yields the BPST configuration

$$
\mathcal{A}_{\imath a}(x)=2\sum_{\jmath}\varsigma_{\mathrm{thf},\imath\jmath a}\frac{x_{\jmath}}{r^2+\rho^2},
$$

which the companion article verified self-dual and a solution of the equation of motion. The five moduli of the physical $k=1$ solution are recovered as the four translations of the origin — which are not part of the ADHM data at all but appear in the reconstruction from $\mathcal{A}_{\mathrm{ADHM}}(x)$ — and the scale $\rho$, which is the datum; the three global $\mathrm{SU}(2)$ orientations are the quotient by the global symmetry.

For $k>1$ the matrices $B_1,B_2$ carry the relative positions and orientations of the individual instantons, and their non-commutativity $[B_1,B_2]$ is what the complex equation constrains.

This is where the ADHM data and the framework meet: the relative-position matrix $B_1+iB_2$ is a complex matrix, and its commutator $[B_1,B_2]$ — whose vanishing would make the data simultaneously diagonalisable and the instantons independent — is precisely the quantity a single quaternion cannot carry as a scalar. The complex equation $[B_1,B_2]+IJ=0$ is the statement that the obstruction to independence is cancelled by the boundary vectors $I$ and $J$, and it is the algebraic origin of the interaction between instantons. The biquaternion algebra accommodates the $k=1$ datum as a single $\rho$ and each $B_a$ as a complex number; the $k>1$ data require the matrix algebra $M_k(\mathbb{C})\subset M_k(\mathbb{B})$, the enlarged carrier.

### 5. The biquaternion reading, and what is imported

Three structures, and all three are the framework's.

The quaternionic line: $\mathbb{R}^4\cong\mathbb{H}_{\mathbb{B}}$ is the framework's Euclidean slice; the two complex coordinates $z_1,z_2$ are the two components of the defining module $S\cong\mathbb{C}^2$ of $\mathbb{B}\cong M_2(\mathbb{C})$, and the quaternion units act on $S$ by right multiplication — self-duality is the statement that the curvature is quaternionic-holomorphic, and the three self-dual components form the triplet $\mathrm{SU}(2)\subset\mathbb{B}_\Phi$.

The moment map: the ADHM equations are the vanishing of a moment map for the quaternionic action, with values in $\mathrm{U}(k)\otimes\operatorname{Im}\mathbb{H}_{\mathbb{B}}$ — and the imaginary quaternions are the pure-imaginary, anti-Hermitian part of $\mathbb{H}_{\mathbb{B}}$, exactly $\mathrm{SU}(2)\subset\mathbb{B}_\Phi$ in the decomposition $\mathbb{B}_\Phi=\mathbb{R}(ie_t)\oplus\mathrm{SU}(2)$, so the three real equations are $\mathrm{SU}(2)$-valued and the complex one is the complexified combination.

The quotient: the hyperkähler quotient by $\mathrm{U}(k)$ is the quotient by the compact group the framework identifies as the maximal compact subgroup of the algebra of $k\times k$ biquaternion matrices — for $k=1$ the $\mathrm{U}(1)$ of the centre, for $k>1$ the $*$-unitary group of the enlarged carrier.

What is standard and imported: the ADHM theorem itself — existence and completeness, the bijection between the quotient and the self-dual connections, the freeness of the $\mathrm{U}(k)$ action on irreducible data, and the smoothness of the moduli space away from the reducible locus — is a theorem of analysis and algebraic geometry, cited and not re-derived; the explicit form of $\mathcal{A}_{\mathrm{ADHM}}(x)$ and the proof that the reconstructed connection is self-dual are likewise standard; and the physical identification of the instanton number with a tunnelling amplitude belongs to the semiclassical-expansion article.

## Five-Sentence Summary

1. Self-duality on the Euclidean slice is one quaternionic condition, whose three real components $F_{12}=F_{34}$, $F_{13}=-F_{24}$, $F_{14}=F_{23}$ are the triplet of $\mathrm{SU}(2)_+$ and singlets of $\mathrm{SU}(2)_-$.
2. All self-dual connections of charge $k$ are the quotient $\mu^{-1}(0)/\mathrm{U}(k)$ of the ADHM data $B_1,B_2,I,J$ by the real and complex moment-map equations.
3. Counting $4k^2+4kN$ data, less $3k^2$ of constraints and $k^2$ of gauge, leaves $4kN$: dimension $8k$ for $N=2$, or $8k-3$ physically, so $k=1$ has five and $k=2$ thirteen.
4. The minimal datum is $B_1=B_2=0$, $I=(\rho,0)$, $J=(0,\rho)^{\mathsf{T}}$, which satisfies both equations exactly and reconstructs the BPST solution with $\rho$ as its scale.
5. The construction's three structures — quaternionic line, moment map, hyperkähler quotient — are the framework's own, while the theorem itself is imported analysis.

## One-Sentence Version

The ADHM construction turns self-duality into one quaternionic moment-map equation whose quotient $\mu^{-1}(0)/\mathrm{U}(k)$ parametrises all charge-$k$ instantons, with $8k$ moduli for $N=2$ and the minimal datum being a single scale $\rho$ that rebuilds BPST.

## What This Simplification Omits

- The summary, the notation table, further reading and the companion-article list; the derivation of the index-theorem zero-mode count; the semiclassical use of the moduli; and the reducible-locus discussion.

Kept: the claim with both equations, the quotient, $N=2$ and $8k$; the problem the article answers; the quaternionic-language paragraph; the $F_\pm$ split with $\star^2=+1$; the three component conditions; the Bianchi and Bogomolny references with $8\pi^2|\varrho|/g^2$; the quaternion coordinate and the $(z_1,z_2)$ pairing with $z_1=x_2+ix_1$, $z_2=x_4+ix_3$; the complex-linearity remark; the $\mathrm{SU}(2)_+\times\mathrm{SU}(2)_-$ factorisation with the $\mathbf{3}$ and singlet assignments; the data display with $B_1,B_2,I,J$; both boxed equations; the $\mathrm{U}(k)$ action and the quotient display; the $3k^2$ count and moment map; the bijection display; the reconstruction with $\mathcal{A}_{\mathrm{ADHM}}(x)$, $v(x)$ and $\mathcal{A}_{\imath}=\bar v\partial v/\partial x_{\imath}$; the $4k^2+4kN-3k^2-k^2$ count and $4kh^{\vee}$; both dimension results; the five and thirteen moduli; the measure remark; the minimal datum with $\rho$, both verifications and the BPST display; the origin translations versus $\rho$; the $[B_1,B_2]$ interaction argument; the enlarged carrier $M_k(\mathbb{C})\subset M_k(\mathbb{B})$; all three reading paragraphs including $\mathbb{B}_\Phi=\mathbb{R}(ie_t)\oplus\mathrm{SU}(2)$; and the list of imported theorems.
