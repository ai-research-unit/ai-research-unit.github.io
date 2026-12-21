# __The Schwinger–Keldysh Formalism in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-schwinger-keldysh-formalism-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Schwinger–Keldysh (closed-time-path, *in-in*) formalism transcribes into biquaternionic form unchanged, with fields taking values in the algebra's module, and the framework's one clarification is that the branch doubling is not the algebra's doubling: the doubled field space is the tensor product $\mathcal{V}_{\mathrm{CTP}}=\mathcal{V}_{\mathrm{field}}\otimes\mathbb{C}^{2}_{\mathrm{br}}$ ($\mathcal{V}_{\mathrm{field}}$ the field's value space, $\mathbb{C}^{2}_{\mathrm{br}}$ the branch space), so the branch index is external to $\mathbb{B}$ and must not be identified with the algebra's $M_2(\mathbb{C})$ or with the material/informational split.

## The Load-Bearing Ideas

### 1. The contour, the doubled fields, and where the doubling sits

The closed-time path $\mathcal{C}$ runs along the real time axis from $-\infty$ to $+\infty$ and back, with a possible excursion into the imaginary direction; on the two legs $\mathcal{C}_+,\mathcal{C}_-$ the field is defined separately as $\tilde\Xi_\pm$. The generating functional is

$$
Z[\tilde J_{\Phi,+},\tilde J_{\Phi,-}]=\int\mathcal{D}\tilde\Xi_+\mathcal{D}\tilde\Xi_-\;\exp(i\theta_{\mathrm{act},+}-i\theta_{\mathrm{act},-}+i\theta_{\mathrm{sr}}),
$$

with branch actions $\theta_{\mathrm{act},\pm}=2\pi S[\tilde\Xi_\pm]$ and source angle $\theta_{\mathrm{sr}}=2\pi\int(\tilde J_{\Phi,+}\tilde\Xi_+-\tilde J_{\Phi,-}\tilde\Xi_-)$ — all real and dimensionless — the relative sign between branches being what makes the formalism genuinely *in-in*: the final state is summed over, not fixed.

The branch-indexed two-point functions $G_{ab}(x,y)=-i\langle T_{\mathcal{C}}\tilde\Xi_a(x)\tilde\Xi_b(y)\rangle$, $a,b\in\{+,-\}$, are not independent:

$$
G_{++}+G_{--}=G_{+-}+G_{-+}=G_{\mathrm{Kel}},\qquad G_{++}-G_{+-}=G_{R},\qquad G_{+-}-G_{--}=G_{A},
$$

defining the Keldysh $G_{\mathrm{Kel}}$, retarded $G_{R}$ and advanced $G_{A}$ functions. These identities are algebraic and are the skeleton of the whole formalism; they hold for biquaternion-valued fields as they stand, because they involve only the branch index. For the quadratic action with central operator $W_{\mathrm{kineti}}$ the branch matrix is block-diagonal, $\mathrm{diag}(W_{\mathrm{kineti}}{}^{-1},-W_{\mathrm{kineti}}{}^{-1})$, the free contour having no Keldysh component in the vacuum — a nonzero one appears only once the state is specified.

The separation, stated explicitly. The algebra's module is two-dimensional too ($\mathbb{B}\tilde Q_{\mathrm{id}}(\vec u)\cong\mathbb{C}^{2}$), so "two" appears twice. But the branch factor is external: it is a bookkeeping index carrying the two contour orientations, with no relation to the algebra's centre or minimal ideals. A rotation in branch space acts on $\mathbb{C}^{2}_{\mathrm{br}}$ and commutes with $\mathbb{B}$; a left or right multiplication by an algebra element acts on the module and commutes with the branch index. Conflating them would produce a spurious identification of the Keldysh rotation with an algebra element and of the Keldysh component with a chirality component; the separation is the framework's contribution to this formalism. What the framework does supply: the value space and its sector decomposition, and the material-direction imaginary time along which the contour may be deformed.

### 2. The Keldysh rotation, and the vanishing $qq$ entry

The classical and quantum combinations come from a rotation of branch space,

$$
\begin{pmatrix}\tilde\Xi_{cl}\\ \tilde\Xi_q\end{pmatrix}=R\begin{pmatrix}\tilde\Xi_+\\ \tilde\Xi_-\end{pmatrix},\qquad R=\frac{1}{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad R^{T}R=I_2,\quad \det R=-1,\quad R^{2}=I_2,
$$

so $R\in O(2)=\mathrm{U}(1)\rtimes\mathbb{Z}_2$, its $\mathbb{Z}_2$ the exchange of the two branches, i.e. the reversal of the contour's orientation (the same $O(2)$ that governs the one-mode Bogoliubov transformations, there with the $\mathbb{Z}_2$ as particle–hole exchange — the same group, not an identification of the two physical operations). Rotating $\mathcal{G}=RGR^{T}$ and using the sum rules,

$$
\mathcal{G}=\begin{pmatrix}G_{\mathrm{Kel}}&G_{R}\\ G_{A}&0\end{pmatrix},
$$

the $qq$ entry vanishing identically — a general algebraic identity, not an approximation. The verification with the consistent real set $G_{++}=2.5$, $G_{+-}=1$, $G_{-+}=3$, $G_{--}=1.5$ (so $G_{++}+G_{--}=G_{+-}+G_{-+}=4$) gives

$$
\mathcal{G}=\begin{pmatrix}4&1.5\\ -0.5&0\end{pmatrix},\qquad G_{R}=1.5,\quad G_{A}=-0.5,\quad G_{\mathrm{Kel}}=4,
$$

the $qq$ entry exactly $0$ to machine precision and the off-diagonal entries exactly $G_{R}$ and $G_{A}$. The two off-diagonal entries are transposes in the matrix-valued (spinor) case, where they are not central; for a scalar biquaternion field they are central scalars. Each entry is a module object: for a scalar field, central scalars times the identity on the module, the matrix the standard one taken twice (the sector copies); for a spinor field, $\mathsf{M}_2$-valued. The vanishing of $qq$ is a branch-space fact and holds in both cases; the module structure multiplies it entrywise.

### 3. Equilibrium: the fluctuation–dissipation relation, with a central thermal factor

In frequency space $G_{R/A}(\omega)=G(\omega\pm i\epsilon)$ are boundary values of one analytic function, with $G_{R}-G_{A}=iA$, $A\ge0$ the spectral function. At inverse temperature $\beta$ the Keldysh component is

$$
G_{\mathrm{Kel}}(\omega)=\coth\frac{\beta\omega}{2}\bigl(G_{R}(\omega)-G_{A}(\omega)\bigr)=\bigl(1+2n_{\mathrm B}(\omega)\bigr)\bigl(G_{R}(\omega)-G_{A}(\omega)\bigr),
$$

the fluctuation–dissipation relation, $n_{\mathrm B}$ the Bose occupation. Checked with the model $G_{R/A}(\omega)=1/(\omega-E\pm i\gamma)$, $E=1.1$, $\gamma=0.3$, $\beta=2$: the two forms of the coefficient — $\coth(\beta\omega/2)$ and $1+2n_{\mathrm B}(\omega)$ — agree identically and both reproduce $G_{\mathrm{Kel}}$ at $\omega=0.2$, $1.1$, $2.5$, the identity $\coth(\beta\omega/2)=1+2n_{\mathrm B}(\omega)$ holding to machine precision.

Centrality is the framework's point: $\coth(\beta\omega/2)$ is a central scalar, so the relation multiplies every component of the module structure identically — it is diagonal in the module and in the sector index; for a scalar biquaternion field the equilibrium CTP structure therefore factorizes into the two sectors, each carrying the same thermal factor, while for a spinor field the factor is still central but $G_{R}-G_{A}$ is a matrix, making the relation a matrix proportionality rather than a scalar one.

Where the thermal factor comes from — the state, not the algebra: the KMS condition at inverse temperature $\beta$ — analyticity of $G$ in the strip $0<\mathrm{Im}\,t'<\beta$ and the boundary relation $G(t'+i\beta)=G(-t')$ — is what forces the coefficient to be $\coth(\beta\omega/2)$. The framework houses the strip as the complexified material direction; the value of $\beta$ is an input, exactly as in the Matsubara article.

### 4. Equivalence with Matsubara, and the thermal states of the companions

At equilibrium the Keldysh function is determined by the spectral function and the thermal factor, and the Matsubara function by the same data; the relation is the analytic continuation

$$
G(i\omega_n)\ \longleftrightarrow\ G_{R}(\omega)\ \longleftrightarrow\ G_{\mathrm{Kel}}(\omega),
$$

the grid, the real axis, and the Keldysh function through fluctuation–dissipation — standard and cited. The framework's interpretation is that the continuation is a movement within the complexified material time, the grid and the cut being the same analytic function sampled on the circle and on the cut. The Unruh and Hawking states are equilibrium states at $\beta=2\pi/a$ and $\beta=2\pi/\kappa$ ($a$ the acceleration, $\kappa$ the surface gravity): their CTP description is the equilibrium one above, the Keldysh component carrying the thermal factor and $G_{R}$, $G_{A}$ the causal response. The framework adds no new ingredient: the imaginary material time is intrinsic, which is why the KMS strip has a preferred direction, and the temperature is the input the Unruh and Hawking articles state it to be. The modular Hamiltonian $K=-\log\rho$ ($\rho$ the state) is a Hermitian element of $\mathbb{B}_{\Psi}$ in the finite-dimensional setting, and for a Gibbs state $\rho=\exp(-\beta H)/Z$ the two agree — with the same caveat as in the Matsubara article: the field-algebra modular operator is not constructed in the framework.

### 5. Away from equilibrium the Keldysh component is independent, and Kadanoff–Baym is the dynamics

For a non-thermal state there is no KMS strip and no fluctuation–dissipation relation: $G_{\mathrm{Kel}}$ must be computed from the state's initial correlations and evolved, and $G_{R}$, $G_{A}$, $G_{\mathrm{Kel}}$ (equivalently the four branch functions subject to the sum rules) are the dynamical data — the real-time in-in formalism is built for exactly this situation, and the framework's role is the same as at equilibrium: it supplies the module on which each entry is a value and the material direction in which the contour may be deformed, and nothing about the state. The contour deformation into the imaginary direction is available because the material time has an intrinsic imaginary part; it picks up the state's initial correlations and is the route by which the thermal state is recovered as a special case — the algebra supplies the complex structure, not the contour.

The dynamics is the matrix Dyson equation $G^{-1}=G_0^{-1}-\Sigma$, equivalently $G=G_0+G_0\Sigma G$, a $2\times2$ equation in branch space ($G_0$ the free propagator, $\Sigma$ the self-energy). In the rotated basis it splits into a retarded/advanced equation fixing the spectral function and a kinetic equation for $G_{\mathrm{Kel}}$ — the quantum Boltzmann equation, whose collision term is built from $\Sigma$; at equilibrium the kinetic equation is satisfied by the fluctuation–dissipation form, so that relation is its solution rather than an independent input. Each entry of $G$ and $\Sigma$ is a module object: when the self-energy is central the Dyson equation is a set of scalar equations taken twice over the sectors; when it is not — a spinor self-energy coupling chiralities — the entries are matrices in the spinor module and the products are module products. The branch index is external throughout, so the matrix structure and the module structure never mix: the Dyson equation is the tensor product of a $2\times2$ branch algebra with the module algebra, and the framework's contribution is the identification of the second factor. The kinetic limit (gradient expansion) turns $G_{\mathrm{Kel}}$ into the distribution function and $G_{R}$ into the spectral density; the framework adds its module-valued distribution function, whose sector decomposition is the two-species structure — the transport equation itself is standard. The largest-time equation, from invariance under contour deformation, ties the $G_{ab}$ by the contour's closure and expresses causality; in the framework it is a relation among module-valued functions with a central thermal factor at equilibrium and none away from it — the algebra contributes the value space, nothing to the causal relation itself.

## What the Article Does Not Claim

- It does not identify the branch doubling with the algebra's $M_2(\mathbb{C})$ or with the material/informational decomposition: that identification would be a genuine error.
- It does not derive the CTP construction: the statement that the branch doubling is external is a clarification of the formalism, not a new result; no independent derivation is offered or claimed.
- It does not determine the state, at equilibrium or away from it: the state is an input.
- It does not construct the general modular operator of a field algebra; the equilibrium CTP function is the standard one.
- It does not derive the temperature: $\beta$ is an input, as in the Matsubara, Unruh and Hawking articles.

## Five-Sentence Summary

1. The closed-time-path contour doubles every field into a plus and a minus branch, with the relative sign making the formalism in-in, and the doubled space is the field module tensored with a two-dimensional branch space.
2. The branch index is external to the algebra and commutes with it, so identifying the branch doubling with the algebra's $M_2(\mathbb{C})$ would be a spurious identification.
3. The Keldysh rotation $R\in O(2)$ with $\det R=-1$ and $R^{2}=I_2$ brings the branch matrix to $\mathcal{G}$ with vanishing $qq$ entry, checked exactly on $G_{++}=2.5$, $G_{+-}=1$, $G_{-+}=3$, $G_{--}=1.5$ giving $G_{\mathrm{Kel}}=4$, $G_{R}=1.5$, $G_{A}=-0.5$.
4. At equilibrium $G_{\mathrm{Kel}}=\coth(\beta\omega/2)(G_{R}-G_{A})=(1+2n_{\mathrm B})(G_{R}-G_{A})$ with a central thermal factor, the coefficient forced by the KMS strip and $\beta$ supplied as input.
5. Away from equilibrium the Keldysh component becomes independent dynamical data governed by the Kadanoff–Baym kinetic equation, whose equilibrium solution is exactly the fluctuation–dissipation form.

## One-Sentence Version

Schwinger–Keldysh transcribes into biquaternionic form with the branch index kept strictly external to the algebra, its rotation giving a matrix with vanishing $qq$ entry and its equilibrium Keldysh component fixed by a central thermal factor from the KMS strip, while away from equilibrium that component becomes independent data.

## What This Simplification Omits

- The introduction's survey, the derivation of the two-branch action's Gaussian, the contour generating functional and CTP Feynman rules beyond their statement, and the summary, notation table and further reading.

Kept: the contour and doubled fields with the sum rules and the vacuum block-diagonal form; the external-branch separation with its commuting argument; the rotation with all its properties and both numerical checks; the fluctuation–dissipation relation with its model check and centrality; the Matsubara continuation and the Unruh/Hawking temperatures; the non-equilibrium independence, the Dyson and kinetic equations, the largest-time equation; and all five "does not claim" qualifications.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis that separates the two branches, and the projection read is the branch.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
