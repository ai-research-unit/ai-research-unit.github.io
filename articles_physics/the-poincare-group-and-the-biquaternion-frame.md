# __The Poincaré Group and the Biquaternion Frame__

----> <a href="../articles_physics_simplified/the-poincare-group-and-the-biquaternion-frame_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The biquaternion description of a Lorentz transformation is a description of the **homogeneous** part of relativistic kinematics: it reorients a frame and changes its state of motion, but it holds the origin fixed. A change of inertial frame also shifts the origin, and the group that contains both operations is the **Poincaré group**, the ten-parameter group of transformations
$$
x_{\imath} \;\longmapsto\; \sum_{\jmath}\Lambda_{\imath\jmath}x_{\jmath} + a_{\imath}
$$
of Minkowski space. The question this article answers is how much of that group the biquaternion algebra $\mathbb{B}$ contains.

The homogeneous factor is contained exactly. The unit-norm biquaternions are $SL(2,\mathbb{C})$, the double cover of the restricted Lorentz group $SO_{+}(1,3)$, and rotor conjugation by the Lorentz rotor $\tilde U_{\mathrm{lor}}$,
$$
\tilde{Q}\;\longmapsto\;\tilde U_{\mathrm{lor}}\,\tilde{Q}\,\tilde U_{\mathrm{lor}}{}^{*},
\qquad \tilde{Q}\in\mathbb{B}_{\Phi},\quad \tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural}=e_t,
$$
is that group's action on the material sector $\mathbb{B}_{\Phi}$. This is the content of the companion article *The Biquaternion Lorentz Group — Structure and Representations*, and it is recalled below rather than rederived.

The translation factor is **not** a rotation in this algebra. A rotor conjugation is linear in $\tilde{Q}$ and fixes $\tilde{Q}=0$; a shift $\tilde{Q}\mapsto\tilde{Q}+\tilde{R}_{\Phi,0}$ is affine and does not fix the origin unless $\tilde{R}_{\Phi,0}=0$. No unit-norm biquaternion generates a shift, and the obstruction is quantitative as well as qualitative: the restricted Poincaré group has real dimension ten, while the group of unit-norm biquaternions has real dimension six, so no assignment of a rotor to each Poincaré element can be faithful. The translation must be carried as an extra datum, an element $\tilde{R}_{\Phi,0}\in\mathbb{B}_{\Phi}$ placed beside the rotor. The group law on the resulting pairs is a **semidirect product**,
$$
\text{Poincaré}\;\cong\;SL(2,\mathbb{C})\ltimes\mathbb{R}^4,
\qquad \mathbb{R}^4\cong(\mathbb{B}_{\Phi},+),
$$
with the homogeneous factor acting on the translations by rotor conjugation. The algebra supplies the first factor and the vector representation by which it acts on the second; together these determine the semidirect product, but the second factor is not itself built from rotors.

Whether the translation can nonetheless be represented *inside* an algebra of the same kind — as an additive shift in a suitable module, or as a rotor after adjoining new generators, as the dual quaternions do for Euclidean rigid motions — is the open question. The article states it as open and does not resolve it.

The conventions are those of the companion articles. The biquaternion algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, the quaternion basis is $e_t=1,\vec e_x,\vec e_y,\vec e_z$ with $\vec e_{\imath}^2=-e_t$ and $\vec e_x\vec e_y=\vec e_z$, and the scalar imaginary is $i$, which commutes with the quaternion units. The anti-Hermitian and Hermitian subspaces are
$$
\mathbb{B}_{\Phi}=\{\tilde{Q}:\tilde{Q}^{*}=-\tilde{Q}\},\qquad
\mathbb{B}_{\Psi}=\{\tilde{Q}:\tilde{Q}^{*}=\tilde{Q}\},
$$
and $\mathbb{B}_{H}$ is the real-quaternion subspace, the fixed-point set of complex conjugation. The normalised Hermitian form of the informational sector, read as the reduction formula, for a state $\tilde{Ϛ}_{\Psi}$ and an observable $\tilde H_\Psi$, is $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi)=2\langle\tilde{Ϛ}_{\Psi},\tilde H_\Psi\rangle_{*} = 2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})$, the star being inert and the unstarred trace real. Throughout, $c=1/\sqrt{\epsilon\mu}$ denotes the speed of light in the medium and $c_0$ the vacuum speed of light.

## The Homogeneous Part, Recalled

Rotor conjugation restricted to $\mathbb{B}_{\Phi}$ is linear in $\tilde{Q}$, it preserves the subspace $\mathbb{B}_{\Phi}$, and it preserves the biquaternion norm, $\tilde{Q}_{\mathrm{Ad}}\tilde{Q}_{\mathrm{Ad}}^{\natural}=\tilde{Q}\tilde{Q}^{\natural}$; it is an inner automorphism of $\mathbb{B}$ in the $*$-unitary sector, where $\tilde u_{\mathrm r}^{*}=\tilde u_{\mathrm r}^{-1}$ and the map is conjugation, but a boost rotor is Hermitian, $\tilde U_{\Psi,\mathrm b}^{*}=\tilde U_{\Psi,\mathrm b}$, and acts by the twisted map $\tilde{Q}\mapsto\tilde U_{\Psi,\mathrm b}\tilde{Q}\tilde U_{\Psi,\mathrm b}$, which is linear but not multiplicative and so is not an algebra automorphism. The map
$$
\mathrm{Ad}:\ SL(2,\mathbb{C})\longrightarrow SO_{+}(1,3),\qquad
\mathrm{Ad}(\tilde U_{\mathrm{lor}}):\ \tilde{Q}\longmapsto\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}
$$
is a surjective two-to-one homomorphism with kernel $\{\pm e_t\}$; the two-to-one cover is the reason the biquaternion description of the Lorentz group is a description of $SL(2,\mathbb{C})$ and not of $SO_{+}(1,3)$ directly. The homomorphism property
$$
\mathrm{Ad}(\tilde U_{\mathrm{lor},2}\tilde U_{\mathrm{lor},1})=\mathrm{Ad}(\tilde U_{\mathrm{lor},2})\circ\mathrm{Ad}(\tilde U_{\mathrm{lor},1})
$$
is what makes the product of rotors compose Lorentz transformations, and it is the homogeneous half of the group law derived below.

Three families of rotors are distinguished by the subspace they occupy. A pure boost along the unit direction $\vec u_{\mathrm b}\in\mathbb{B}_{H}$ with rapidity $\theta_{\mathrm{rap}}$,
$$
\tilde U_{\Psi,\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\,\vec u_{\mathrm b},
$$
is Hermitian, hence lies in $\mathbb{B}_{\Psi}$, and is unit-norm. A pure spatial rotation about $\vec u_{\mathrm r}\in\mathbb{B}_{H}$ by angle $\theta_{\mathrm{rot}}$,
$$
\tilde u_{\mathrm r}=\cos\frac{\theta_{\mathrm{rot}}}{2}+\sin\frac{\theta_{\mathrm{rot}}}{2}\,\vec u_{\mathrm r},
$$
is a unit real quaternion, lying in $\mathbb{B}_{H}$. A general rotor has the Cartan decomposition $\tilde U_{\mathrm{lor}}=\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ into a boost and a rotation. The boosts are closed under inverse but not under multiplication: the product of two non-collinear boosts is a boost times a rotation, the Thomas–Wigner rotation, whose angle and axis are derived in the parent article. What matters here is only that all of these transformations are algebraic in the rotor and linear in the four-vector they act on.

## Pairs and the Group Law

A Poincaré transformation acts on the material sector by the affine map
$$
\tilde{Q}\;\longmapsto\;\tilde U_{\mathrm{lor}}\,\tilde{Q}\,\tilde U_{\mathrm{lor}}{}^{*}+\tilde{R}_{\Phi,0},
\qquad \tilde U_{\mathrm{lor}}\in SL(2,\mathbb{C}),\quad \tilde{R}_{\Phi,0}\in\mathbb{B}_{\Phi},
$$
and we write it as the pair $(\tilde U_{\mathrm{lor}},\tilde{R}_{\Phi,0})$. The displacement $\tilde{R}_{\Phi,0}$ is a four-vector and lives in the same subspace as the four-position, $\mathbb{B}_{\Phi}$; that is the only subspace available to it, and it is the additive data the rotor cannot supply.

Composing two such maps, applying $(\tilde U_{\mathrm{lor},1},\tilde{R}_{\Phi,0,1})$ first and $(\tilde U_{\mathrm{lor},2},\tilde{R}_{\Phi,0,2})$ second, gives
$$
\tilde U_{\mathrm{lor},2}\bigl(\tilde U_{\mathrm{lor},1}\tilde{Q}\tilde U_{\mathrm{lor},1}{}^{*}+\tilde{R}_{\Phi,0,1}\bigr)\tilde U_{\mathrm{lor},2}{}^{*}+\tilde{R}_{\Phi,0,2}
=\bigl(\tilde U_{\mathrm{lor},2}\tilde U_{\mathrm{lor},1}\bigr)\tilde{Q}\bigl(\tilde U_{\mathrm{lor},2}\tilde U_{\mathrm{lor},1}\bigr)^{*}
+\tilde U_{\mathrm{lor},2}\tilde{R}_{\Phi,0,1}\tilde U_{\mathrm{lor},2}{}^{*}+\tilde{R}_{\Phi,0,2} .
$$
The result is again a transformation of the same form, because $\tilde U_{\mathrm{lor},2}\tilde U_{\mathrm{lor},1}$ is unit-norm and $\tilde U_{\mathrm{lor},2}\tilde{R}_{\Phi,0,1}\tilde U_{\mathrm{lor},2}{}^{*}$ lies in $\mathbb{B}_{\Phi}$. The composition law is therefore
$$
\boxed{\ (\tilde U_{\mathrm{lor},2},\tilde{R}_{\Phi,0,2})\circ(\tilde U_{\mathrm{lor},1},\tilde{R}_{\Phi,0,1})
=\bigl(\tilde U_{\mathrm{lor},2}\tilde U_{\mathrm{lor},1},\ \tilde U_{\mathrm{lor},2}\tilde{R}_{\Phi,0,1}\tilde U_{\mathrm{lor},2}{}^{*}+\tilde{R}_{\Phi,0,2}\bigr)\ }
$$
with the right factor applied first. Several features of this law are worth isolating.

- **The rotors multiply.** The homogeneous slot composes by biquaternion multiplication, as in the parent article.
- **The translations are not simply added.** The first displacement is carried through the second rotor before the second displacement is added, so the translation slot of the product is $\mathrm{Ad}(\tilde U_{\mathrm{lor},2})\tilde{R}_{\Phi,0,1}+\tilde{R}_{\Phi,0,2}$, not $\tilde{R}_{\Phi,0,1}+\tilde{R}_{\Phi,0,2}$.
- **The identity** is $(e_t,0)$, and the **inverse** is
$$
(\tilde U_{\mathrm{lor}},\tilde{R}_{\Phi,0})^{-1}=\bigl(\tilde U_{\mathrm{lor}}{}^{\natural},\ -\tilde U_{\mathrm{lor}}{}^{\natural}\,\tilde{R}_{\Phi,0}\,\overline{\tilde U_{\mathrm{lor}}}\bigr),
$$
as one verifies directly: the inverse rotor is the quaternion conjugate, and the displacement is carried back through it.
- **Associativity** is inherited from composition of maps on $\mathbb{B}_{\Phi}$; it was also checked on concrete elements.

This law makes the set of pairs a group. It is a group of **pairs**, not a group of biquaternions: the first slot uses the algebra's multiplication and the second uses the vector-space addition. The algebra appears twice in different roles, and the group structure joins them.

## Translation Is Not a Rotation

It is not an accident of parametrisation that the translation is separated out. Three statements, of increasing strength, show that no multiplicative gadget in $\mathbb{B}$ can produce it.

**A rotor conjugation cannot shift.** Conjugation fixes the origin: $\tilde U_{\mathrm{lor}}\,0\,\tilde U_{\mathrm{lor}}{}^{*}=0$ for every rotor. A shift by $\tilde{R}_{\Phi,0}\ne0$ sends $0$ to $\tilde{R}_{\Phi,0}$. Since both maps are linear-plus-constant and they disagree at one point, no rotor conjugation equals a nonzero translation.

**Conjugation preserves the biquaternion norm pointwise; a shift does not.** For any rotor, $\langle\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}\rangle_{\natural}=\langle\tilde{Q}\rangle_{\natural}$. A shift changes the biquaternion norm of a single element:
$$
\langle\tilde{Q}+\tilde{R}_{\Phi,0}\rangle_{\natural}=\langle\tilde{Q}\rangle_{\natural}+\mathrm{Sc}\bigl(\tilde{Q}\tilde{R}_{\Phi,0}^{\natural}+\tilde{R}_{\Phi,0}\tilde{Q}^{\natural}\bigr)+\langle\tilde{R}_{\Phi,0}\rangle_{\natural},
$$
and the correction terms vanish for all $\tilde{Q}$ only when $\tilde{R}_{\Phi,0}=0$. The biquaternion norm of a four-vector is origin-dependent; only the biquaternion norm of a **difference** is intrinsic. This is why the affine map, and not a linear one, is the physically correct transformation: the interval $(\tilde{Q}_1-\tilde{Q}_2)(\tilde{Q}_1-\tilde{Q}_2)^{\natural}$ is unchanged by the shift, since the displacements cancel, and a Poincaré transformation preserves it.

**No homomorphism into $SU(2)$ can be faithful.** Suppose one attempts to attach to every Poincaré element a unit-norm biquaternion, so that the Lorentz part of the action is rotor conjugation. Its homogeneous part is then a Lie-group homomorphism from the restricted Poincaré group into $SL(2,\mathbb{C})$. The restricted Poincaré group is connected of real dimension $10$; $SL(2,\mathbb{C})$, as a real Lie group, has dimension $6$ (equivalently $8$ for $\mathbb{B}^\times\cong GL(2,\mathbb{C})$). A Lie-group homomorphism from a connected group of dimension $10$ to a group of dimension $6$ has a kernel of dimension at least $4$. It therefore cannot be injective: a subgroup of dimension at least four acts trivially, and the ten parameters cannot all be distinguished. The group of unit-norm biquaternions is simply too small to hold the Poincaré group.

The infinitesimal statement should be distinguished from the finite one. The translation generators $P_{\imath}$ do belong to the Lie algebra of the Poincaré group, which is the semidirect sum
$$
\boxed{\;\mathrm{P}=\mathrm{SL}(2,\mathbb{C})_{\mathbb{R}}\ \ltimes\ \mathbb{R}^4,
\qquad [P_{\imath},P_{\jmath}]=0\;},
$$
with the Lorentz generators acting on $P_{\imath}$ through the vector representation and the boosts not closing among themselves. On fields, the finite translation is the Taylor operator $\exp(\sum_{\imath} a_{\imath}\partial/\partial R_{\imath})$, and on a plane wave it is multiplication by the central phase $\exp(i\theta_{\mathrm{pwp}})$. Writing $\tilde K_{\Phi}\in\mathbb{B}_{\Phi}$ for the four-wavevector of the wave, the translation angle is $\theta_{\mathrm{pwp}}=\mathrm{Sc}(\tilde K_{\Phi}\tilde{R}_{\Phi,0})$, real because the scalar part of a product is real, a unit-modulus scalar in the algebra and not a biquaternion factor multiplying the field. With the plane-wave convention $\tilde{\Xi}=\tilde{\Xi}_0\exp\!\bigl(i\,\mathrm{Sc}(\tilde K_{\Phi}\tilde{Q})\bigr)$ and shift $\tilde{Q}\mapsto\tilde{Q}+\tilde{R}_{\Phi,0}$, the multiplier is $\exp(\,i\,\mathrm{Sc}(\tilde K_{\Phi}\tilde{R}_{\Phi,0}))$; the shift in the opposite direction gives its conjugate. The pairing is $\mathrm{Sc}(\tilde P_{\Phi}\tilde{R}_{\Phi,0}) = \langle\tilde P_{\Phi},\tilde{R}_{\Phi,0}\rangle$, not $\mathrm{Sc}(\tilde P_{\Phi}\tilde{R}_{\Phi,0}^{\natural}) = \langle\tilde P_{\Phi},\tilde{R}_{\Phi,0}\rangle_{\natural}$: for $\tilde P_{\Phi},\tilde{R}_{\Phi,0}\in\mathbb{B}_{\Phi}$ the latter equals $-(p_0a_0)+\vec p\cdot\vec a$, which is real, so the factor $\exp(\mathrm{Sc}(\tilde P_{\Phi}\tilde{R}_{\Phi,0}^{\natural}))$ is a positive real number rather than a unit-modulus phase, and a translation multiplier must have unit modulus. So the translation is present in the infinitesimal algebra and acts finitely on field space, but it is not an element of the finite-dimensional $SU(2)$.

## The Semidirect Structure

Write $N$ for the set of pure translations,
$$
N=\{(e_t,\tilde{R}_{\Phi,0}):\tilde{R}_{\Phi,0}\in\mathbb{B}_{\Phi}\}\cong(\mathbb{B}_{\Phi},+)\cong\mathbb{R}^4 .
$$
$N$ is an abelian subgroup, and it is **normal**. To see the conjugation action, let $\tilde{R}_{\Phi,1}\in\mathbb{B}_{\Phi}$ and consider $g=(\tilde U_{\mathrm{lor}},\tilde{R}_{\Phi,1})$. Using the law and the inverse,
$$
(\tilde U_{\mathrm{lor}},\tilde{R}_{\Phi,1})\,(e_t,\tilde{R}_{\Phi,0})\,(\tilde U_{\mathrm{lor}},\tilde{R}_{\Phi,1})^{-1}
=\bigl(e_t,\ \tilde U_{\mathrm{lor}}\tilde{R}_{\Phi,0}\tilde U_{\mathrm{lor}}{}^{*}\bigr).
$$
The displacement slot returns to $e_t$: the residual translations $\tilde{R}_{\Phi,1}$ cancel, and what survives is exactly the rotor conjugation of $\tilde{R}_{\Phi,0}$. In other words, the homogeneous factor acts on the translation subgroup by the **vector representation** $\mathrm{Ad}$ on $\mathbb{B}_{\Phi}$ — the same action that defines four-vectors. The semidirect product is therefore
$$
\boxed{\;P_{+,\uparrow}\cong SL(2,\mathbb{C})\ltimes_{\mathrm{Ad}}\mathbb{R}^4\;},
$$
which is the double cover of the restricted Poincaré group $SO_{+}(1,3)\ltimes\mathbb{R}^4$. The whole structure is determined by data already present in $\mathbb{B}$: the group $SL(2,\mathbb{C})$ of unit-norm biquaternions, and the conjugation action $\mathrm{Ad}$ of that group on the subspace $\mathbb{B}_{\Phi}$. The algebra does not need to be told what a translation is; it needs only to be told that there is one, in the form of an additive copy of $\mathbb{B}_{\Phi}$.

The product is **not** direct. A translation and a homogeneous transformation fail to commute:
$$
(\tilde U_{\mathrm{lor}},0)\circ(e_t,\tilde{R}_{\Phi,0})=(\tilde U_{\mathrm{lor}},\tilde U_{\mathrm{lor}}\tilde{R}_{\Phi,0}\tilde U_{\mathrm{lor}}{}^{*}),
\qquad
(e_t,\tilde{R}_{\Phi,0})\circ(\tilde U_{\mathrm{lor}},0)=(\tilde U_{\mathrm{lor}},\tilde{R}_{\Phi,0}),
$$
and these agree only when $\tilde{R}_{\Phi,0}$ is fixed by $\mathrm{Ad}(\tilde U_{\mathrm{lor}})$. Equivalently, the commutator of a pure Lorentz transformation with a pure translation is the pure translation by $\mathrm{Ad}(\tilde U_{\mathrm{lor}})\tilde{R}_{\Phi,0}-\tilde{R}_{\Phi,0}$. For a boost and a displacement transverse to it this is nonzero whenever the displacement has a time component; for the boost $\tilde U_{\Psi,\mathrm b}$ along $\vec e_x$ with rapidity $\theta_{\mathrm{rap}}=0.9$ used below, a displacement $\tilde{R}_{\Phi,0}=0.4\,ie_t+0.25\vec e_x-0.35\vec e_y+0.15\vec e_z$ gives $\mathrm{Ad}(\tilde U_{\Psi,\mathrm b})\tilde{R}_{\Phi,0}-\tilde{R}_{\Phi,0}=-0.0834\,ie_t-0.3023\,\vec e_x$. The nonvanishing of this commutator is the group-theoretic content of the statement that translations are not merely added: a change of frame drags the origin with it.

## A Composition Checked Directly

The group law is verified here on a case chosen for the check, not on a case from which the law was read off. Take the two transformations
$$
g_1=(\tilde u_{\mathrm r},\tilde{R}_{\Phi,0,1}),\qquad g_2=(\tilde U_{\Psi,\mathrm b},\tilde{R}_{\Phi,0,2}),
$$
with
$$
\tilde u_{\mathrm r}=\cos(0.4)+\sin(0.4)\,\vec e_z,
\qquad
\tilde U_{\Psi,\mathrm b}=\cosh(0.45)+i\sinh(0.45)\,\vec e_x,
$$
a rotation about $\vec e_z$ by $\theta_{\mathrm{rot}}=0.8$ and a boost along $\vec e_x$ by rapidity $\theta_{\mathrm{rap}}=0.9$, and with displacements
$$
\tilde{R}_{\Phi,0,1}=0.5\,i\,e_t+0.7\,\vec e_x,\qquad
\tilde{R}_{\Phi,0,2}=-0.3\,i\,e_t+0.6\,\vec e_y .
$$
Thus $g_1$ is a rotation combined with a translation and $g_2$ is a boost combined with a translation in an independent spatial direction.

The composed law predicts the pair $g_2\circ g_1=(\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r},\ \tilde U_{\Psi,\mathrm b}\tilde{R}_{\Phi,0,1}\tilde U_{\Psi,\mathrm b}^{*}+\tilde{R}_{\Phi,0,2})$ with
$$
\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}=1.0159+0.4286\,i\vec e_x-0.1812\,i\vec e_y+0.4295\,\vec e_z,
$$
$$
\tilde U_{\Psi,\mathrm b}\tilde{R}_{\Phi,0,1}\tilde U_{\Psi,\mathrm b}^{*}+\tilde{R}_{\Phi,0,2}=-0.3020\,ie_t+0.4899\,\vec e_x+0.6000\,\vec e_y .
$$
Applying the two maps in turn to $\tilde{Q}=0.2\,ie_t+0.3\,\vec e_x+0.4\,\vec e_y+0.5\,\vec e_z$, and the composed map to the same point, gives identical results. Two features make the structure visible.

First, the boost acting on the displacement has changed both its time component and its spatial component: the pair $(0.5i,\,0.7,\,0,\,0)$ has become $(-0.0020i,\,0.4899,\,0,\,0)$. A shift of origin is itself a four-vector, and its components mix under a boost; this is the relativity of simultaneity appearing as a statement about the composition of frame transformations. The second displacement $\tilde{R}_{\Phi,0,2}$ is simply added afterwards, as the law requires.

Second, the rotor of the composite is not symmetric in the two factors. Reversing the order gives $\tilde u_{\mathrm r}\tilde U_{\Psi,\mathrm b}=1.0159+0.4286\,i\vec e_x+0.1812\,i\vec e_y+0.4295\,\vec e_z$: the same angle, but the opposite sign on the $i\vec e_y$ term. This is the Thomas–Wigner rotation of the parent article, entering here through the sign of one component of the composite rotor. The group law reproduces it without being told to.

## The Frame Reading

A biquaternion **frame** is the data of an orientation and a state of motion together with an origin: a rotor $\tilde U_{\mathrm{lor}}$ that carries the reference frame to the frame in question, and a displacement $\tilde{R}_{\Phi,0}$ that carries the reference origin to its origin. A Poincaré transformation is a change of frame, and the pair $(\tilde U_{\mathrm{lor}},\tilde{R}_{\Phi,0})$ is exactly that change. In this interpretation the two slots have distinct jobs: the rotor is a multiplicative object, an element of the group of unit-norm biquaternions, while the displacement is an additive object, an element of the vector space $\mathbb{B}_{\Phi}$. The group law says that frame changes compose in the familiar way — orientations compose multiplicatively, origins transform as four-vectors and then add.

The rotor attached to a frame is not independent of its state of motion. For a frame whose four-velocity is $\tilde{V}_{\Phi}=\gamma(i\,e_t+\vec v)$, the boost rotor that carries the rest frame to it is
$$
\tilde U_{\Psi,\mathrm b}=\sqrt{-\tfrac{i}{c}\tilde{V}_{\Phi}^{\natural}},
$$
the square root being multivalued by sign, with the branch selected by $\mathrm{Sc}(\tilde U_{\Psi,\mathrm b})>0$. This relation, established in *The Lorentz Transformation as a Biquaternionic Rotation*, populates the multiplicative slot from the material data; the additive slot is populated by the position of the origin. The limitation is felt here: the rotor is a biquaternion, the origin is not.

## What the Frame Captures, and What It Does Not

**Captured exactly.** The biquaternion algebra contains the connected, restricted Lorentz group: its unit-norm elements are $SL(2,\mathbb{C})$, its conjugation action on $\mathbb{B}_{\Phi}$ is the vector representation, and the covering homomorphism onto $SO_{+}(1,3)$ is two-to-one with kernel $\{\pm e_t\}$. The material sector $\mathbb{B}_{\Phi}$ carries the four-vectors, their interval, and the light cone as the zero-divisor set. Because the semidirect product is determined by $SL(2,\mathbb{C})$ together with the representation $\mathrm{Ad}$ on $\mathbb{B}_{\Phi}$, the biquaternion frame determines the full restricted Poincaré group once the translation factor is supplied; in that precise sense the group is a property of the algebra even though its elements are pairs rather than rotors.

**Not captured as rotors.** The translation is additive. It is not a conjugation and not a product of rotors, and no faithful homomorphism of the Poincaré group into $\mathbb{B}^\times$ exists at all; the dimension count settles this. The discrete inversions are also outside the connected $SU(2)$: the spatial inversion $r'_t\mapsto r'_t$, $(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)\mapsto-(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$ is implemented on $\mathbb{B}_{\Phi}$ by quaternion conjugation $\tilde{Q}\mapsto\tilde{Q}^{\natural}$, which is an algebra **anti**-automorphism, not an inner automorphism, and it is this that places spatial inversion outside $SL(2,\mathbb{C})$. The cover of the Lorentz group is therefore a cover of its connected part, and an extension of the group by spatial inversion requires that anti-automorphism as well.

**Beyond the finite-dimensional frame.** The biquaternion algebra is finite-dimensional, and its representations are the finite-dimensional ones; the biquaternion algebra itself carries the four-vector representation $(\tfrac12,\tfrac12)$. The physically realized $*$-unitary representations of the Poincaré group — Wigner's classification by mass and spin — are infinite-dimensional, and the finite-dimensional frame does not contain them. The informational sector uses the same algebra, with states in $\mathbb{B}_{\Psi}$ and expectation values $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})=2\langle\tilde{Ϛ}_{\Psi},\tilde H_\Psi\rangle_{*} = 2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})$, but that operator algebra is finite-dimensional too: it is the algebra of a single qubit, not of a field. The Poincaré action on the material sector and the Born rule of the informational sector are two uses of one algebra, and both stop at the finite-dimensional objects it contains.

## Translation as a Rotation: The Open Question

The remaining question is whether the translation can be made multiplicative after all, by changing the algebra or the interpretation. Several routes are visible, and none is decided here.

**The additive interpretation inside $\mathbb{B}$.** The plainest interpretation is the one used throughout: the displacement is an element of $\mathbb{B}_{\Phi}$, translations are addition, and the algebra supplies not the translation but the action by which the homogeneous part drags it. This is complete and internally consistent. Its cost is that the Poincaré group then does not embed as a Lie subgroup of $\mathbb{B}^\times$, so none of the rotor machinery — composition by multiplication, the double cover, the trace and biquaternion norms — applies to translations.

**A larger Clifford algebra.** The dual quaternions are the model for a different interpretation in the Euclidean case: adjoining a nilpotent element $\varepsilon$ with $\varepsilon^2=0$ to the quaternions makes translations multiplicative, and the Euclidean rigid motions become unit dual quaternions acting by a single product law. Whether a Lorentzian analogue exists, and what it costs, is not settled here. Any enlargement is forced: the restricted Poincaré group has ten real dimensions and the group of invertibles of $\mathbb{B}$ has six, so the new algebra must be strictly larger. Candidate settings in the literature include Clifford algebras with additional nilpotent or null generators, and conformal extensions in which translations appear as parabolic products of generalized inversions rather than as pure rotors. What such a construction would do to the two-sector structure $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$, and whether the enlarged objects still deserve to be called biquaternions, are exactly the questions that are open.

**Translation in field space.** In quantum theory the finite translation is already multiplicative on a different space: on momentum-space fields it is multiplication by the central phase $\exp(i\theta_{\mathrm{pwp}})$, and its generator is a derivation, not an inner derivation of $\mathbb{B}$. This realization lives on an infinite-dimensional representation, outside the finite-dimensional frame treated here.

The honest summary is that the biquaternion frame answers the homogeneous question exactly and the translation question not at all: the biquaternions supply the first factor of the semidirect product and the action on the second, and whether the second can be absorbed into a biquaternion-like algebra, and which one, is open. No choice among the candidates is made here.

## Covariance of the Biwave Equation

The frame's action on the algebra extends to the operators built from it, and it yields one theorem worth isolating, because it is what makes the differential equations of the series equations of *spacetime* rather than equations in a preferred frame. The equation to state it for is the first-order **biwave equation** $\tilde\nabla_\Phi\tilde{Ξ} = \tilde Q_{\mathrm{bws}}$, the corpus gradient acting on a biquaternion field $\tilde{Ξ}$, with a source $\tilde Q_{\mathrm{bws}}$; the second-order $\Box_\Phi$ and the $\kappa$-shifted operators of the companion d'Alembertian article inherit the statement, being built from the same gradient.

**The conjugated gradient is the gradient in the rotated basis.** The gradient is a material four-vector of operators, $\tilde\nabla_\Phi = \sum_{\imath} e_{\imath}\partial/\partial R_{\imath}$. Under the rotor action $\tilde{Q}\mapsto\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}$ of the section *The Frame Reading*, the derivative is untouched and the basis is transported, so the conjugated operator is the gradient written in the rotated basis,
$$
\tilde\nabla_{\mathrm{Ad},\Phi} := \sum_{\imath} \left(\tilde U_{\mathrm{lor}}\,e_{\imath}\,\tilde U_{\mathrm{lor}}{}^{-1}\right)\partial/\partial R_{\imath} .
$$
Conjugation by a constant rotor is an algebra automorphism and it commutes with the constant-coefficient derivatives, so for the field transformed with the basis,
$$
\boxed{\;\tilde\nabla_{\mathrm{Ad},\Phi}\left(\tilde U_{\mathrm{lor}}\tilde{Ξ}\tilde U_{\mathrm{lor}}{}^{*}\right) = \tilde U_{\mathrm{lor}}\left(\tilde\nabla_\Phi\tilde{Ξ}\right)\tilde U_{\mathrm{lor}}{}^{*}\;},
$$
which was checked on random rotors and random $\tilde{Ξ}$. The equation $\tilde\nabla_\Phi\tilde{Ξ} = \tilde Q_{\mathrm{bws}}$ therefore maps to $\tilde\nabla_{\mathrm{Ad},\Phi}\tilde{Ξ}_{\mathrm{Ad}} = \tilde Q_{\mathrm{bws},\mathrm{Ad}}$ with $\tilde{Ξ}_{\mathrm{Ad}} = \tilde U_{\mathrm{lor}}\tilde{Ξ}\tilde U_{\mathrm{lor}}{}^{*}$ and $\tilde Q_{\mathrm{bws},\mathrm{Ad}} = \tilde U_{\mathrm{lor}}\tilde Q_{\mathrm{bws}}\tilde U_{\mathrm{lor}}{}^{*}$: the equation is **form-invariant**, its form unchanged although its basis has moved.

**Why it is a theorem and not a tautology.** Three facts carry the statement. The rotated elements $\tilde U_{\mathrm{lor}}e_{\imath}\tilde U_{\mathrm{lor}}{}^{-1}$ are again a basis with the same multiplication table, so the rotated equation is an equation of the same kind and not a different one; the map $\tilde U_{\mathrm{lor}}\mapsto\mathrm{Ad}$ is the two-to-one cover onto $SO_{+}(1,3)$ of the section *The Homogeneous Part, Recalled*, so the basis rotation is a Lorentz transformation of the frame; and a central shift or a central second-order factor is carried along unchanged, so the shift of the companion d'Alembertian article adds nothing to the argument. The translation completes it rather than complicating it: translations act additively on the argument, and an operator with constant coefficients is unchanged by a shift of its argument, so the full Poincaré statement is the semidirect extension of the homogeneous one — which is the source's Theorem 4.1 read in the corpus frame.

**The two restrictions.** The statement is about the **free** operator, and it needs the coefficients constant. It does not extend to the *coupled, nonlinear* systems of the electro-gravimagnetic programme, and that is exactly why the negative result of the companion article on that programme is compatible with it: there the charge–current conservation law of the coupled system fails to be invariant, while the free biwave operator here is invariant, and the two statements are about different operators. And it is a covariance, not a construction: it says that a solution transforms to a solution of the equation written in the new basis, which is what makes the equation well posed on Minkowski space, and it says nothing about which solutions exist.

## Summary

The Poincaré group is the ten-parameter group of affine isometries of Minkowski space, and its restricted connected form is the semidirect product $SO_{+}(1,3)\ltimes\mathbb{R}^4$; its double cover is $SL(2,\mathbb{C})\ltimes\mathbb{R}^4$. The biquaternion algebra $\mathbb{B}$ contains the homogeneous factor exactly: the unit-norm biquaternions are $SL(2,\mathbb{C})$, rotor conjugation $\tilde{Q}\mapsto\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}$ is the action on the material sector $\mathbb{B}_{\Phi}$, and $\mathrm{Ad}$ is the two-to-one covering map onto $SO_{+}(1,3)$.

Translation is not a rotation in this algebra. A rotor conjugation is linear and fixes the origin; a shift is affine and does not. Conjugation preserves the biquaternion norm pointwise while a shift preserves only the biquaternion norm of differences, which is why the interval survives translation; and no faithful assignment of rotors to Poincaré elements exists, because the group has ten real dimensions and $SU(2)$ six.

The correct object is the pair $(\tilde U_{\mathrm{lor}},\tilde{R}_{\Phi,0})$, with $\tilde{R}_{\Phi,0}\in\mathbb{B}_{\Phi}$, acting by $\tilde{Q}\mapsto\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}+\tilde{R}_{\Phi,0}$, and composing by
$$
(\tilde U_{\mathrm{lor},2},\tilde{R}_{\Phi,0,2})\circ(\tilde U_{\mathrm{lor},1},\tilde{R}_{\Phi,0,1})
=\bigl(\tilde U_{\mathrm{lor},2}\tilde U_{\mathrm{lor},1},\ \tilde U_{\mathrm{lor},2}\tilde{R}_{\Phi,0,1}\tilde U_{\mathrm{lor},2}{}^{*}+\tilde{R}_{\Phi,0,2}\bigr).
$$
The pure translations form a normal abelian subgroup, and conjugation by a homogeneous transformation acts on it by the vector representation $\mathrm{Ad}$, so the group is the semidirect product $SL(2,\mathbb{C})\ltimes_{\mathrm{Ad}}\mathbb{R}^4$. The group law was verified on a rotation, a boost, and two translations chosen for the check; the composite translation mixed as a four-vector under the boost, and the composite rotor showed the Thomas–Wigner asymmetry on reversal of the order.

What the frame captures is the connected homogeneous group and its action; what it does not capture as a rotor is the translation. Whether an enlarged algebra can absorb the translation multiplicatively, as dual quaternions do in the Euclidean case, is stated as open.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$, $\vec e_x\vec e_y=\vec e_z$ |
| $i$ | Scalar imaginary, $i^2=-1$ |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian subspace (material sector), home of four-vectors and displacements |
| $\mathbb{B}_{\Psi}$ | Hermitian subspace (informational sector), home of boost rotors |
| $\mathbb{B}_{H}$ | Real-quaternion subspace, home of rotation rotors |
| $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural}=\tilde{Q}\tilde{Q}^{\natural}$ | Biquaternion norm |
| $\tilde U_{\mathrm{lor}}\in SL(2,\mathbb{C})$ | Unit-norm biquaternion (Lorentz rotor) |
| $\tilde{Q}\mapsto\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}$ | Rotor conjugation (four-vector action) |
| $\mathrm{Ad}:SL(2,\mathbb{C})\to SO_{+}(1,3)$ | Two-to-one covering homomorphism, kernel $\{\pm e_t\}$ |
| $\tilde U_{\Psi,\mathrm b}=\cosh\frac{\theta_{\mathrm{rap}}}{2}+i\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ | Boost rotor (Hermitian, in $\mathbb{B}_{\Psi}$) |
| $\tilde u_{\mathrm r}=\cos\frac{\theta_{\mathrm{rot}}}{2}+\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ | Rotation rotor (unit real quaternion) |
| $\tilde{V}_{\Phi}=\gamma(i\,e_t+\vec v)$, $\tilde U_{\Psi,\mathrm b}=\sqrt{-\frac{i}{c}\tilde{V}_{\Phi}^{\natural}}$ | Four-velocity and its frame rotor |
| $\tilde{R}_{\Phi,0}\in\mathbb{B}_{\Phi}$ | Translation (displacement) |
| $(\tilde U_{\mathrm{lor}},\tilde{R}_{\Phi,0})$ | Poincaré transformation, acting by $\tilde{Q}\mapsto\tilde U_{\mathrm{lor}}\tilde{Q}\tilde U_{\mathrm{lor}}{}^{*}+\tilde{R}_{\Phi,0}$ |
| $(\tilde U_{\mathrm{lor},2},\tilde{R}_{\Phi,0,2})\circ(\tilde U_{\mathrm{lor},1},\tilde{R}_{\Phi,0,1})=(\tilde U_{\mathrm{lor},2}\tilde U_{\mathrm{lor},1},\tilde U_{\mathrm{lor},2}\tilde{R}_{\Phi,0,1}\tilde U_{\mathrm{lor},2}{}^{*}+\tilde{R}_{\Phi,0,2})$ | Poincaré group law |
| $SL(2,\mathbb{C})\ltimes_{\mathrm{Ad}}\mathbb{R}^4$ | Semidirect structure of the (covering) restricted Poincaré group |
| $\tilde\nabla_\Phi = \sum_{\imath} e_{\imath}\partial/\partial R_{\imath}$ | Biquaternionic gradient (material four-vector of operators) |
| $\tilde\nabla_{\mathrm{Ad},\Phi} = \sum_{\imath}(\tilde U_{\mathrm{lor}}e_{\imath}\tilde U_{\mathrm{lor}}{}^{-1})\partial/\partial R_{\imath}$ | Conjugated gradient, the gradient in the rotated basis |
| $\tilde\nabla_\Phi\tilde{Ξ} = \tilde Q_{\mathrm{bws}}$ | Biwave equation; form-invariant under the rotor action |
| $c=1/\sqrt{\epsilon\mu}$, $c_0$ | Speed of light in the medium; in vacuum |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- E. P. Wigner, "On Unitary Representations of the Inhomogeneous Lorentz Group," *Annals of Mathematics* **40** (1939) 149–204, for the Poincaré group and its $*$-unitary representations.
- Steven Weinberg, *The Quantum Theory of Fields*, Vol. 1 (Cambridge, 1995), for the Poincaré group, its Lie algebra, and the semidirect structure.
- Wu-Ki Tung, *Group Theory in Physics* (World Scientific, 1985), for the inhomogeneous Lorentz group and its representations.
- Brian C. Hall, *Lie Groups, Lie Algebras, and Representations* (Springer, 2015), for semidirect products of Lie groups and the dimension argument for homomorphisms.
- Roger Penrose and Wolfgang Rindler, *Spinors and Space-Time*, Vol. 1 (Cambridge, 1984), for the two-component spinor description of the Lorentz and Poincaré groups.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for rotors, the conformal extension, and translations as generators in a larger algebra.
- David Hestenes, *Space-Time Algebra* (Gordon and Breach, 1966), for the geometric algebra formulation of the Lorentz group and spacetime transformations.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the Clifford-algebraic framework and the double cover of the Lorentz group.
- Ben Kenwright, "A Beginner's Guide to Dual-Quaternions" (2012), for the Euclidean analogue in which translations become multiplicative.
- L. A. Alexeyeva, "Biquaternions algebra and its applications by solving of some theoretical physics equations", *Clifford Analysis, Clifford Algebras and Their Applications* **7** (2012), 19–39 (arXiv:1302.0523), for the invariance of the biwave equation under the Lorentz–Poincaré group (Theorem 4.1).
