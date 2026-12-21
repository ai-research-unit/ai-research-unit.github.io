# __The Photon in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-photon-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

The photon is the quantum of the electromagnetic field: massless, chargeless, of spin one, with two transverse polarizations and helicities $\pm 1$, and its own antiparticle. In the biquaternion framework of this series the electromagnetic field is the **biquaternion Maxwell field** $\tilde{F} = i\vec E - \vec B$ of the companion article, in its vacuum form: a photon is a free field, the medium speed is the unit, and the $c$ the medium articles carry drops out *Maxwell's Equations in the Biquaternionic Formulation*, and its quantization is the Gupta–Bleuler construction of *Canonical Quantization of the Biquaternion Maxwell Field*. The photon is the one-particle state of that field.

A framework that reformulates known physics can be read generously or carefully. Read generously, every correct statement about light becomes a statement the framework "contains"; read carefully, most of them are properties of Maxwell's equations and of canonical quantization that the framework transcribes, and the specific facts attached to the photon must be supplied from outside. This article takes the second interpretation and asks the question that the quantization article leaves explicitly open: do the two transverse polarizations, and their helicities, have a native meaning in the algebra — for instance, in the vector part of the material sector?

The answer, stated at the outset, has three positive parts and four negative ones. The positive parts are these.

1. The polarization space is the material sector. The four polarization vectors of the covariant treatment are the four directions of $\mathbb{B}_{\Phi}$, and the indefinite form $\sigma_{\mathrm{met}}$ of Gupta–Bleuler, with $\sigma_{\mathrm{met},0}=-1$ and $\sigma_{\mathrm{met},k}=+1$, is the biquaternion norm $\sum_{\imath} Q_{\imath}^2$ of $\mathbb{B}_{\Phi}$ that the framework already carries, its one minus being the square of the $i$ in $Q_t=i q'_t$. The two physical polarizations are the plane in the vector part of $\mathbb{B}_{\Phi}$ orthogonal to the propagation direction $\vec u_\Phi$.
2. Circular polarization is the algebra's complex structure acting on the propagation direction. The two circular polarization vectors are the eigenvectors of left multiplication by $\vec u_\Phi$ with eigenvalues $\mp i$. The helicity operator is $\digamma_{\mathrm{hlc}} = \vec u_\Phi\cdot\vec S = i\,\mathrm{Vect}(\vec u_\Phi\,\cdot\,) = \tfrac{i}{2}\mathrm{ad}_{\vec u_\Phi}$, represented by the Hermitian element $i\vec u_\Phi$ of the informational sector $\mathbb{B}_{\Psi}$, with spectral values $\{+1,0,-1\}$. Its $\pm1$ eigenvectors are exactly the two physical polarizations, and its $0$ eigenvector is the longitudinal direction $\vec u_\Phi$, which the structure removes.
3. The two helicities are the two halves of the field strength. They are the self-dual and anti-self-dual parts of $\tilde{F}$, in the decomposition established in *The Field-Strength Biquaternion and Its Invariants*.

The negative parts are equally specific.

4. No ladder. There is no bosonic creation or annihilation operator in $\mathbb{B}$ (the scalar part of a commutator vanishes, while $2\,\mathrm{Sc}(e_t)=2$), so the photon number operator $N_\gamma$ is not an element of the algebra. The ladder algebra is imported, as *Fock Space and Creation/Annihilation Operators in Biquaternionic Form* records.
5. No principle that fixes the representative. The algebra offers no reason to prefer one representative to another, so although the transverse plane is native, the *reduction* from four polarizations to two is imposed from outside.
6. Masslessness is inserted. Nothing in the algebra fixes $m=0$. Masslessness is what makes helicity Lorentz invariant and what makes the third helicity unphysical; the framework represents the massive (Proca) alternative as readily as the massless one.
7. Interactions, and any empirical test that would distinguish the framework from standard electrodynamics, lie outside the free field treated here.

A second, less comfortable point belongs in the introduction. Almost every statement the framework makes about "the photon" is a statement about a general massless spin-one field. The algebra does not single the photon out; it describes a massless gluon in the abelian idealization, a massive Proca field if a mass is added, and any other spin-one field by the same objects.

$$
\mathbb{B}_{\Phi} = \{\tilde{Q} : \tilde{Q}^{*} = -\tilde{Q}\} = \mathrm{span}_\mathbb{R}\{i r'_t\,e_t, \vec e_x, \vec e_y, \vec e_z\},
\qquad
\mathbb{B}_{\Psi} = \{\tilde{Q} : \tilde{Q}^{*} = \tilde{Q}\} = \mathrm{span}_\mathbb{R}\{h_t\,e_t, i h'_{x}\,\vec e_x, i h'_{y}\,\vec e_y, i h'_{z}\,\vec e_z\},
$$

with $r'_t,h'_{x},h'_{y},h'_{z}$ real, $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ and $i\,\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$. The isomorphism with $M_2(\mathbb{C})$ is $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$, $\mathsf{M}_2(i\vec e_{\imath})=\sigma_{\imath}$, and the reduction formula is $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2) = 2\langle\tilde{Q}_1,\tilde{Q}_2\rangle$. The biquaternionic gradient is $\tilde\nabla_\Phi=e_t\partial/\partial R_t+\vec e_x\partial/\partial R_x+\vec e_y\partial/\partial R_y+\vec e_z\partial/\partial R_z$, the field strength is $\tilde{F}=i\vec E-\vec B$, and for the free field we set $\epsilon=\mu=1$ and write $\vec B=\vec H$, in which $c=1/\sqrt{\epsilon\mu}$ absorbs the medium constants and $\tilde{F}$ is a field strength, a dimensionless ratio in the Planck units. The Riemann–Silberstein vector is $\vec N=\vec E+i\vec B$, so that $\tilde{F}=i\vec N$. The material reading is $Q_t=i q'_t$ and $Q_{\imath}=q_{\imath}$.

## The Photon as the Quantum of the Biquaternion Maxwell Field

The classical theory is the single equation $\tilde\nabla_\Phi\tilde{F}=-Z\,\tilde{J}_{\Phi}$ for the field strength; the sources vanish for the free field, and the equation is then $\tilde\nabla_\Phi\tilde{F}=0$. A plane-wave solution with four-wavevector $\tilde P_{\Phi}=i\omega\,e_t+2\pi\vec\nu_\Phi$ and complex amplitude $\vec F$ has

$$
\omega = |2\pi\vec\nu_\Phi|, \qquad 2\pi\vec\nu_\Phi\cdot\vec F = 0,
$$

the first the massless dispersion and the second the transversality inherited from $\mathrm{div}\,\vec D=0$ and $\mathrm{div}\,\vec B=0$. The one-particle space at each momentum is the space of transverse amplitudes, and it is two-dimensional; the photon states are the vectors of this space.

The dictionary that places the photon's data in the algebra is the following.

| Photon datum | Biquaternion object |
|---|---|
| The field | $\tilde{F}=i\vec N\in\mathbb{B}$, vanishing scalar part, mixed real/imaginary vector part |
| Free equation | $\tilde\nabla_\Phi\tilde{F}=0$ |
| Potential | $\tilde{A}_{\Phi}=i\,a'_t\,e_t+\vec A\in\mathbb{B}_{\Phi}$ |
| Polarization directions | the four directions $e_t,\vec e_x,\vec e_y,\vec e_z$ of $\mathbb{B}_{\Phi}$, the time coefficient carrying $Q_t=i q'_t$ |
| Physical polarizations | the plane in $\mathrm{Vect}(\mathbb{B}_{\Phi})$ orthogonal to $\vec u_\Phi$ |
| Helicity states | the $\pm1$ eigenvectors $\varepsilon_{\mathrm{fop},\pm}$ of the $\mathbb{B}_{\Psi}$ element $i\vec u_\Phi$ |
| Helicity observable | $\digamma_{\mathrm{hlc}}=\tfrac{i}{2}\mathrm{ad}_{\vec u_\Phi}$, represented by the $\mathbb{B}_{\Psi}$ element $i\vec u_\Phi$ |
| Conserved energy–momentum | $\tilde\Sigma_{\Psi}=\tfrac{\epsilon}{2}\tilde{F}\tilde{F}^{*}=W+\tfrac{i}{c}\vec S\in\mathbb{B}_{\Psi}$, with $\vec S$ the Poynting vector |
| Photon number | $N_\gamma$ (transverse sum) — not in $\mathbb{B}$ |

Two structural observations follow from the table. The field-strength-like datum $\tilde{F}$ is in neither sector: it has vanishing scalar part and a vector part that is part electric (imaginary) and part magnetic (real), which is why it is not an element of $\mathbb{B}_{\Phi}$ even though it is built from the potentials. The polarization *directions*, by contrast, are real spatial vectors and do sit in the material sector; this is the observation that the quantization article invited, and the next section makes it precise.

## The Polarization Space Is the Material Sector

The covariant quantization expands the potential in four polarizations,

$$
A_{\imath}(x) = \int d^{3}\nu_{\Phi}A_{\mathrm{mode},m}\sum_{r=0}^{3}\Bigl(a_{\mathrm{fop},r}(2\pi\vec\nu_\Phi)\,\epsilon_{r,\imath}(2\pi\vec\nu_\Phi)\,\exp(-ik\cdot x) + a_{\mathrm{fop},r}^{\dagger}(2\pi\vec\nu_\Phi)\,\epsilon^{(r)*}_{\imath}(2\pi\vec\nu_\Phi)\,\exp(+ik\cdot x)\Bigr),
$$

where $A_{\mathrm{mode},m}^{2}=\frac{1}{2\omega_{\mathrm{mode},m}}$, a length: the mode amplitude is named through its square, because a root of a frequency is a half power of the base units.

with $\omega_{\mathrm{mode},m}=\lvert2\pi\vec\nu_\Phi\rvert$ an angular frequency, $k\cdot x=2\pi\vec\nu_\Phi\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)-\omega_{\mathrm{mode},m} r'_t$, and $\langle\epsilon^{(r)},\epsilon^{(s)}\rangle_{\natural}=\sigma_{\mathrm{met},r}\delta_{rs}$ with $\sigma_{\mathrm{met},0}=-1$, $\sigma_{\mathrm{met},k}=+1$, the one minus being the square of the $i$ that the time coefficient carries, $Q_t=i q'_t$; the natural form on the four units $e_t,\vec e_x,\vec e_y,\vec e_z$ is $\delta_{\imath\jmath}$. The vectors $\epsilon^{(1)},\epsilon^{(2)}$ are the two real spatial directions transverse to $\vec u_\Phi$, $\epsilon^{(3)}=\vec u_\Phi$ is longitudinal, and $\epsilon^{(0)}$ is timelike.

The point of the framework is that these four directions are already present in the algebra, in the material sector. Writing a general element of $\mathbb{B}_{\Phi}$ as $\tilde{Q}=Q_te_t+\vec q$ with $Q_t=i q'_t$ and $\vec q$ a real pure quaternion, its biquaternion norm is

$$
\langle\tilde{Q}\rangle_{\natural} = \sum_{\imath} Q_{\imath}^2 = |\vec q|^2 - {r'_{t}}^2 ,
$$

an indefinite quadratic form whose one minus is the square of the $i$ in $Q_t=i q'_t$. The four directions are $e_t$ (the timelike direction, matching $\epsilon^{(0)}$, with the coefficient $Q_t=i q'_t$) and $\vec e_x,\vec e_y,\vec e_z$ (the spatial directions, matching $\epsilon^{(1)},\epsilon^{(2)},\epsilon^{(3)}$). So:

> The polarization vectors of the covariant quantization are the four directions of the material sector $\mathbb{B}_{\Phi}$, and the indefinite form $\sigma_{\mathrm{met}}$, with $\sigma_{\mathrm{met},0}=-1$ and $\sigma_{\mathrm{met},k}=+1$, is the biquaternion norm of $\mathbb{B}_{\Phi}$, its one minus the square of the $i$ in $Q_t=i q'_t$.

This is the precise sense in which the polarization space is native. The framework does not merely "also have" an indefinite four-dimensional space; it is the same space, with the same indefinite form, that appears in the Gupta–Bleuler expansion.

The physical polarizations are the two spatial directions orthogonal to the propagation direction. Let $\vec u_\Phi$ be the unit vector along $\vec\nu_\Phi$, and let $\varepsilon_{\mathrm{fop},1},\varepsilon_{\mathrm{fop},2}$ be a right-handed orthonormal pair with $(\varepsilon_{\mathrm{fop},1},\varepsilon_{\mathrm{fop},2},\vec u_\Phi)$ a right-handed triad. Transversality is the statement that the physical amplitudes lie in the orthogonal complement of $\vec u_\Phi$ inside the vector part of $\mathbb{B}_{\Phi}$, whose projector is

$$
\boxed{\;P_{ij} = \delta_{ij} - \vec u_{\Phi,i} \vec u_{\Phi,j}, \qquad \sum_{r=1}^{2}\varepsilon_{\mathrm{fop},i}^{( r)} \varepsilon_{\mathrm{fop},j}^{(r)} = P_{ij}\;}.
$$

The polarization sum that the parent article records is thus the statement that the physical polarization space is the $\vec u_\Phi$-orthogonal plane, an object defined by the algebra's own biquaternion norm.

The statement was checked on a direction that did not suggest it. On the axis $\vec u_\Phi=(0,0,1)$ the projector is $\mathrm{diag}(1,1,0)$; on the tilted rational direction $\vec u_\Phi=(3,4,0)/5$ and on $\vec u_\Phi=(1,2,2)/3$ the polarization sums reproduce $\delta_{ij}-\vec u_{\Phi,i}\vec u_{\Phi,j}$ exactly, with rational orthonormal frames chosen independently for each case (details in the companion).

## Circular Polarization and the Complex Structure of the Propagation Direction

The two linear polarizations are real; the two circular polarizations are the combinations

$$
\varepsilon_{\mathrm{fop},\pm} = \frac{1}{\sqrt 2}\bigl(\varepsilon_{\mathrm{fop},1} \pm i\,\varepsilon_{\mathrm{fop},2}\bigr),
$$

which are complex combinations and therefore do not lie in $\mathbb{B}_{\Phi}$ itself, but in its complexification, the vector part of $\mathbb{B}$. Their defining property is a statement about quaternion multiplication by the propagation direction. Using $\vec e_j \vec e_{\imath}=\epsilon_{j\imath l}\vec e_l$ for $j\neq k$ together with the definition of the circular combination, one computes

$$
\boxed{\;\vec u_\Phi\,\varepsilon_{\mathrm{fop},\pm} = \mp\, i\,\varepsilon_{\mathrm{fop},\pm}\;}.
$$

The two circular polarization vectors are the eigenvectors of left multiplication by $\vec u_\Phi$, with eigenvalues $\mp i$. Equivalently, left multiplication by the Hermitian element $i\vec u_\Phi$ acts on the complexified vector part as the identity on $\varepsilon_{\mathrm{fop},+}$, as minus the identity on $\varepsilon_{\mathrm{fop},-}$, and carries the longitudinal vector to the scalar direction: $i\vec u_\Phi\,\varepsilon_{\mathrm{fop},\pm}=\pm\varepsilon_{\mathrm{fop},\pm}$ and $i\vec u_\Phi\,\vec u_\Phi=-i\,e_t$. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

This is a native characterization of circular polarization, and it is worth naming what plays which role. The algebra's scalar imaginary $i$ is the complex structure; the propagation direction $\vec u_\Phi$ is a real unit quaternion, an element of the material sector; and left multiplication by $\vec u_\Phi$ is the operation whose $\pm i$ eigenvectors the circular polarizations are. The two signs are the two senses of rotation about the propagation axis, and they are the two helicities.

The circular basis is complete in the same plane. With $\varepsilon_{\mathrm{fop},+}\!\cdot\!\varepsilon_{\mathrm{fop},-}=1$ and $\varepsilon_{\mathrm{fop},\pm}\!\cdot\!\varepsilon_{\mathrm{fop},\pm}=0$ (the complex-bilinear dot product), one has

$$
\varepsilon_{\mathrm{fop},(+),i} \varepsilon_{\mathrm{fop},(-),j} + \varepsilon_{\mathrm{fop},(-),i} \varepsilon_{\mathrm{fop},(+),j} = \delta_{ij} - \vec u_{\Phi,i}\vec u_{\Phi,j} ,
$$

the same transverse projector as before, now written in the circular basis.

Both the eigenvalue relation and the circular completeness relation were checked exactly on three independent directions — $\vec u_\Phi=(0,0,1)$, $(3,4,0)/5$, and $(1,2,2)/3$ — in an exact arithmetic over $\mathbb{Q}(\sqrt2)$ so that the $\sqrt2$ of the circular combinations is kept exactly. The second and third directions were chosen after the relation was written down, not from the case that suggested it, and both hold.

## Helicity as an Observable in the Informational Sector

The helicity of a spin-one particle is the projection of its spin along the momentum. In the algebra, the spin-one carrier is the imaginary quaternions under the adjoint action, and its spin is $s=1$: the rotation generators are the real pure quaternions $\vec e_{\imath}\in\mathbb{B}_{\Phi}\cap\mathbb{B}_{H}$, acting by $\mathrm{ad}_{\vec e_k}a/2 = \vec e_{\imath}\times$ (the angular-momentum article normalizes the same generators as $g_{\imath}=-\tfrac12 \vec e_{\imath}$, so its generator is $-\vec e_{\imath}/2$ where this section uses $\vec e_{\imath}$), and the observable is $i$ times the generator, exactly as the spin-$\tfrac12$ observable is $\frac{1}{4\pi}i\vec e_{\imath}$ in the angular-momentum article. The helicity observable is therefore

$$
\digamma_{\mathrm{hlc}} = \frac{i}{2}\,\mathrm{ad}_{\vec u_\Phi} = i\,\mathrm{Vect}(\vec u_\Phi\,\cdot\,) = \vec u_\Phi\cdot\vec S,
$$

where $\vec S$ is the **spin** vector of the angular-momentum article (a different object from the Poynting vector $\vec S$ of the energy–momentum table above, which this auxiliary symbol unfortunately shares). On the complexified vector part, $\digamma_{\mathrm{hlc}}$ is the vector part of left multiplication by the Hermitian element $i\vec u_\Phi\in\mathbb{B}_{\Psi}$: $\digamma_{\mathrm{hlc}} = \mathrm{Vect}\circ(\text{left multiplication by } i\vec u_\Phi)$. Its action on the circular basis is diagonal:

$$
\boxed{\;\digamma_{\mathrm{hlc}}\,\varepsilon_{\mathrm{fop},\pm} = \pm\,\varepsilon_{\mathrm{fop},\pm}, \qquad \digamma_{\mathrm{hlc}}\,\vec u_\Phi = 0\;}.
$$

So the helicity operator has spectrum $\{+1,0,-1\}$ on the complexified vector part. The $\pm1$ eigenvectors are the two circular polarizations; the $0$ eigenvector is the longitudinal direction $\vec u_\Phi$ itself.

This gives a clean algebraic account of the two facts that distinguish the photon's spin from a generic spin-one.

First, the two physical polarizations are the two nonzero-helicity states, and they are exactly the states that survive the transverse projector of the previous section. The longitudinal state $\vec u_\Phi$ has helicity zero and is the state the structure removes.

Second, **there is no physical helicity-zero photon**. For a massless field the helicity is Lorentz invariant, and only the $\pm1$ states are physical; the helicity-zero state is the longitudinal mode removed by the representative. The algebra exhibits the third eigenvector — it is the propagation direction — but the algebra does not, by itself, remove it. That removal is the fixing the representative step that the canonical-quantization article identifies as unavailable from inside the algebra. The contrast is sharpened by the massive alternative: for a Proca field the redundancy is absent and the longitudinal, helicity-zero polarization becomes physical, with helicity no longer Lorentz invariant. The framework writes both cases equally well; masslessness, which selects the two-state spectrum, is an input.

A structural observation about *where* the objects sit. For spin-$\tfrac12$ the states are idempotents of $\mathbb{B}_{\Psi}$ and the observables are Hermitian elements of $\mathbb{B}_{\Psi}$; state and observable live in the same sector. For the photon the helicity observable has its representative in $\mathbb{B}_{\Psi}$, but the polarization states $\varepsilon_{\mathrm{fop},\pm}$ are not idempotents and are not in $\mathbb{B}_{\Psi}$: the linear polarizations are in the vector part of $\mathbb{B}_{\Phi}$ and the circular combinations in its complexification. The reason is that the spin-one representation appears in the biquaternion framework as the **adjoint action** on the imaginary quaternions, which is not a module over $\mathbb{B}$, whereas the spin-$\tfrac12$ representation is the fundamental module. The angular-momentum article states this distinction; here it has a concrete face: the photon's "state" space and its "observable" space are not the same subspace, and the familiar spin-$\tfrac12$ state/observable dictionary does not transfer. I record this as a structural finding, and I flag that it is not a defect of the polarization description but a property of the representation.

All of the helicity statements were checked exactly on the same three independent directions as the circular basis. On each, $\digamma_{\mathrm{hlc}}\varepsilon_{\mathrm{fop},\pm}=\pm\varepsilon_{\mathrm{fop},\pm}$, $\digamma_{\mathrm{hlc}}\vec u_\Phi=0$, and the identity $\digamma_{\mathrm{hlc}}=\tfrac{i}{2}\mathrm{ad}_{\vec u_\Phi}$ hold as exact algebraic identities, not merely on the axis.

## Helicity and the Self-Dual Split of the Field Strength

The field-strength article establishes that the Riemann–Silberstein vector $\vec N=\vec E+i\vec B$ is the self-dual half of the field: under the Hodge decomposition $\star(\vec E,\vec B)=(\vec B,-\vec E)$ with $\star^2=-1$, the combination $F+i\star F$ corresponds to $\vec N$ and $F-i\star F$ to its complex conjugate $\vec N^*$; the two pieces are the two three-dimensional complex representations of the Lorentz group. The helicity of the plane wave is exactly the label of these two pieces.

For a plane wave, Faraday's law gives $\vec B=\vec u_\Phi\times\vec E$. Decompose the complex transverse amplitude as $\vec E=E_+\varepsilon_{\mathrm{fop},+} + E_-\varepsilon_{\mathrm{fop},-}$. Using $\vec u_\Phi\times\varepsilon_{\mathrm{fop},\pm}=\mp i\varepsilon_{\mathrm{fop},\pm}$,

$$
\boxed{\;\vec B = -iE_+\varepsilon_{\mathrm{fop},+} + iE_-\varepsilon_{\mathrm{fop},-}, \qquad\text{so}\qquad
\vec E+i\vec B = 2E_+\varepsilon_{\mathrm{fop},+}, \qquad \vec E-i\vec B = 2E_-\varepsilon_{\mathrm{fop},-}\;}.
$$

The two combinations $\vec E\pm i\vec B$ therefore separate the helicity $+1$ from the helicity $-1$ amplitude: the first contains only $E_+$, the second only $E_-$. Since $\tilde{F}=i\vec N=i\,(\vec E+i\vec B)$, the field-strength biquaternion of a definite-helicity plane wave is supported on the corresponding self-dual or anti-self-dual component.

> The two helicities are the two self-dual halves of the field strength. A positive-frequency plane wave of helicity $+1$ has its amplitude in the self-dual piece $\vec E+i\vec B$ and vanishing anti-self-dual piece $\vec E-i\vec B$; helicity $-1$ reverses the roles.

This is the algebraic content of "the photon has two helicity states and no third": the third would be a self-dual/anti-self-dual-neutral component along $\vec u_\Phi$, which is exactly the longitudinal mode, and it is absent for the massless field because transversality forces the amplitude into the two values. The statement was checked on two independent directions, $(3,4,0)/5$ and $(1,2,2)/3$, in the same exact arithmetic; on each, $\vec E\propto\varepsilon_{\mathrm{fop},+}$ gives $\vec E+i\vec B=2\vec E$ and $\vec E-i\vec B=0$, and $\vec E\propto\varepsilon_{\mathrm{fop},-}$ gives the reverse, never both.

### The Null Translation Is a Redundant Direction

The algebra also contains the exponential of a nilpotent, and it is exact. For a pure nilpotent $\vec Q_{\mathrm{nil}}$ with $\vec Q_{\mathrm{nil}}^2=0$,

$$
\exp(h_t\vec Q_{\mathrm{nil}})=e_t+h_t\vec Q_{\mathrm{nil}},
$$

a unipotent element. In $SL(2,\mathbb{C})$ these are the null rotations. In the little group of a null direction they are the null translations, the abelian factor that accompanies the helicity $\mathrm{U}(1)$ in $E(2)$. The algebra therefore supplies the one-parameter null translations exactly (*Biquaternion Elementary Functions*, §*The Exponential*).

The distinction from a polarization is the point. A null translation shifts the potential along a pure redundant direction. It does not add a physical state. The two physical polarizations are the $\pm1$ helicity states, and the longitudinal direction is removed by the subsidiary condition. The null translation is the algebraic form of the **motion along the orbit**, not a third transverse state and not a replacement for the choice of representative principle. The algebra supplies the translations and not the choice of representative, and the representative gap stands as stated below.

The two null objects are not the same element. The little-group translation is generated by a pure nilpotent, $\vec Q_{\mathrm{nil}}^{2}=0$ with vanishing scalar part. A phase shift is generated by the gradient $\tilde\nabla_\Phi\Gamma$ of a real phase function; on a plane-wave mode it is $iK$, where $K$ is the mode's null wavevector with $K_t\neq0$. This is null with a non-vanishing scalar part, so it is of the idempotent type rather than nilpotent. The two correspond as a transformation and the phase shift it induces, not as one algebra element.

## What the Framework Does Not Supply

Two things are conspicuously absent, and both were established by the parent articles rather than by this one.

**The ladder.** The photon creation and annihilation operators satisfy $[a_{\mathrm{fop},r},a_{\mathrm{fop},s}^{\dagger}]=\sigma_{\mathrm{met},r}\delta_{rs}\delta^{(3)}(\vec\nu_\Phi-\vec\nu_2)$, a bosonic canonical relation. The Fock article proves that no pair $a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}\in\mathbb{B}$ satisfies $[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=e_t$: a commutator has vanishing scalar part, while $2\,\mathrm{Sc}(e_t)=2$, so the only relation of the form $[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=c\,e_t$ that can hold in $\mathbb{B}$ has $c=0$. The photon's ladder algebra is therefore not native. It is not even a finite-dimensional object: the physical photon number is the transverse sum $N_\gamma=\sum_{r=1}^{2}\int a_{\mathrm{fop},r}^{\dagger}a_{\mathrm{fop},r}$, acting on the symmetric algebra of the transverse polarization module, which is infinite-dimensional. What the algebra supplies here is the module — the transverse polarization plane of the previous sections — and nothing algebraic on top of it. This is a sharper negative than the spin-$\tfrac12$ case, where the algebra carries the one-mode fermionic relation exactly.

**The choice of representative.** The canonical-quantization article proves that the algebra gives no reason to prefer the Lorenz fixing condition $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})=0$ to any other. The reduction from the four polarization directions of $\mathbb{B}_{\Phi}$ to the two transverse physical directions is performed by a subsidiary condition, and the subsidiary condition is imported. So the framework's role is asymmetric: it *owns* the space in which the reduction happens (the material sector and its indefinite norm), and it *does not own* the principle by which the reduction is made. I regard this as the central unclosed gap of the article, and it is not closed by the polarization results above.

A third imported ingredient is the operator-valued character of the field. The parent articles leave undecided whether the quantized field should be $\mathbb{B}$-valued or valued in a complex-vector module; the polarization results here are indifferent to that choice, because they concern the classical polarization vectors, which are the same either way.

## Derived, Represented, Outside: An Accounting

| Feature of the photon | Status in the framework | Where it comes from |
|---|---|---|
| The transverse polarization plane (the space of the two physical polarizations) | Derived | the $\vec u_\Phi$-orthogonal plane in the vector part of $\mathbb{B}_{\Phi}$ |
| Polarization space and its indefinite form | Derived | $\mathbb{B}_{\Phi}$ and its biquaternion norm, $\sigma_{\mathrm{met},0}=-1$ and $\sigma_{\mathrm{met},k}=+1$ |
| Circular polarizations as $\pm i$ eigenstates | Derived | left multiplication by $\vec u_{\imath}$; $\vec e_j \vec e_{\imath}=\epsilon_{j\imath l}\vec e_l$ |
| Helicity operator $\digamma_{\mathrm{hlc}}=\tfrac{i}{2}\mathrm{ad}_{\vec u_\Phi}$, spectral values $\{+1,0,-1\}$ | Derived | adjoint action on imaginary quaternions; representative $i\vec u_\Phi\in\mathbb{B}_{\Psi}$; $i$ as sector exchange |
| Two helicities = self-dual/anti-self-dual halves | Derived (from the field-strength article) | $\vec B=\vec u_\Phi\times\vec E$; $\vec u_\Phi\times\varepsilon_{\mathrm{fop},\pm}=\mp i\varepsilon_{\mathrm{fop},\pm}$ |
| Transverse polarization sum $\delta_{ij}-\vec u_{\Phi,i}\vec u_{\Phi,j}$ | Derived | orthogonality in the material sector |
| Mode expansion, commutators, Fock space | Transcribed | standard canonical quantization on a module |
| Indefinite-form sign $\sigma_{\mathrm{met},0}=-1$ | Derived | the square of the $i$ in $Q_t=i q'_t$ |
| Subsidiary condition, physical-subspace quotient | Imported | Gupta–Bleuler; no algebraic principle selects it |
| Photon ladder and number operator | Not available | no bosonic mode in $\mathbb{B}$ |
| Masslessness $m=0$ | Represented | an input; the Proca alternative is equally writable |
| Unit $1/(2\pi)$ | Represented | normalisation of the mode operators |
| Photon as the one-particle state | Represented | identification of the quantum, not derived |
| Photon is its own antiparticle | Represented | neutrality (reality of $\tilde{A}_{\Phi}$); not derived |
| Helicity states related by parity, not by $C$ | Represented | standard discrete symmetries, transcribed |
| Interactions, radiative corrections | Outside | free-field treatment only |
| Any empirical discriminator | Outside | none is visible at this level |

Two rows of the table are short statements of one division, and the division is worth one sentence. The
algebra **owns** the transverse polarization plane, the two-dimensional space in the vector part of
$\mathbb{B}_{\Phi}$ orthogonal to $\vec u_\Phi$, together with its indefinite form; the algebra does
**not own** the reduction that selects that plane out of the four polarization directions. The plane is
*Derived*, and the reduction is *Imported*, the subsidiary condition of the connection row. The same division, an
object the algebra owns against a value it only represents, is the whole content of *The Null Four-Momentum: The Cone Derives $c$, the Mass Term Is Added* for the massless shell and the rank, and it is
read across the twelve structures in *The Zero-Divisor Cone and the Massless Spectrum*.

## The Gaps, Named

The gaps are of three kinds, and none is closed by better notation.

**Algebraic gaps.** There is no bosonic ladder in $\mathbb{B}$; the photon number operator is not an element of the algebra; and the principle that fixes the representative is absent. The first two are finite-dimensionality statements and are inherited from the Fock article. The third is the one the polarization results most nearly touch and do not reach: the algebra supplies the transverse plane and the longitudinal direction that must be removed, but not the rule for removing it.

**Represented quantities.** Masslessness is the sharpest. The photon is defined by $m=0$, and $m=0$ is what makes helicity Lorentz invariant and what removes the helicity-zero state; the framework represents $m=0$ and $m\neq0$ on the same footing and does not prefer either. The reason is structural rather than bookkeeping: the norm is homogeneous, so the cone is scale-invariant and the algebra carries no preferred scale with which to fix $m$. *The Null Four-Momentum: The Cone Derives $c$, the Mass Term Is Added* gives that argument, and gathers what the cone nevertheless derives — the massless shell as the zero-divisor cone, the frame-independence of $c$ from the multiplicativity of the norm, the absence of a rest frame for a null four-momentum, and the motion at $c$ for every momentum. The neutrality that makes the photon its own antiparticle is likewise an input. The unit $1/(2\pi)$ and the identification of the one-particle states as photons are inputs.

**Representation-theoretic caveats.** The spin-one representation appears as the adjoint action on the imaginary quaternions, not as a module over $\mathbb{B}$; the consequent separation of the photon's state space (material-sector vector part) from its observable space ($\mathbb{B}_{\Psi}$) is a real structural feature, but whether the state/observable pairing of the adjoint representation can be given a probability interpretation analogous to $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})=2\langle\tilde{Ϛ}_{\Psi},\tilde H_\Psi\rangle_{*} = 2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})$ is not settled here. The transverse polarization states are not idempotents, so the Born rule of the informational sector does not apply to them directly.

**Empirical gap.** As with every article in this series, none of the framework's statements distinguishes it from standard electrodynamics. The photon is represented, not explained.

A conflicting claim from the electro-gravimagnetic programme. One external programme disputes precisely the step this section calls a gap. In the biquaternionic Maxwell thread of L. A. Alexeyeva — recorded in *The Electro-Gravimagnetic Field and the Magnetic-Charge–Mass Hypothesis* — the modified biquaternionic system is claimed to admit **longitudinal electromagnetic waves of different polarization**, with named solutions (a longitudinal magnetic wave, a longitudinal electric wave, Tesla's wave, and a torsion wave), and the paper states that such waves are *observed* but are not described by classical electrodynamics. This article's analysis is that the algebra supplies the longitudinal direction and *not* the rule that removes it: the longitudinal direction is the helicity-zero eigenvector, and its removal is an imported fixing condition. The two accounts therefore agree on the algebra and disagree on whether the physical solutions must be purely transverse. The physics that could decide between them is not in dispute and is not in the framework: free electromagnetic waves in vacuum are transverse, while longitudinal electromagnetic modes are established in **media** — plasma oscillations and modes in anisotropic or nonlinear media — which is where *Electromagnetism in Media: The Local Complex Structure at Work* and the plasma section of *Shock Electromagnetic Waves* operate. The open question the corpus records is therefore not which account is right but whether the biquaternionic modification is doing the work a material medium does: if the longitudinal solutions require an implicit medium, the modification is a material model in disguise, and the corpus's medium article is their test. The claim is recorded, not adopted.

## Boundaries

- The subject is the photon as a quantum field. This article owns the polarisation space and its indefinite form, circular polarisation as the algebra's complex structure, the helicity operator, the self-dual split of the field strength, the absence of a bosonic ladder in $\mathbb{B}$, the representative gap, and the accounting of the photon's derived, represented and outside features.
- The null four-momentum is *The Null Four-Momentum: The Cone Derives $c$, the Mass Term Is Added*'s to define. The mass shell as a norm condition, mass as the value of the invariant, the absence of a rest frame, the frame-independence of $c$, the scale-invariance argument and the verdict that the cone marks but does not choose masslessness are stated there, and this article states them as far as its masslessness row needs them; the owner is a pointer and not a prohibition on restating.
- The cone across the products is *The Zero-Divisor Cone and the Massless Spectrum*'s to define. The cone's two jobs in the two bands, the rank of the left multiplication across the twelve rows, the nilpotent index and the roster of massless particles are stated there, and this article quotes them where it needs them.
- The classical and mode-level objects are elsewhere. The field-strength biquaternion and its invariants are *The Field-Strength Biquaternion and Its Invariants*; the Maxwell equation and the potential are *Maxwell's Equations in the Biquaternionic Formulation*; the mode expansion, the commutators and the Fock space are *Canonical Quantization of the Biquaternion Maxwell Field* and *Fock Space and Creation/Annihilation Operators in Biquaternionic Form*.
- Not claimed. No dynamics, no interactions, no radiative corrections and no empirical discriminator. Masslessness and neutrality are represented, not derived; the identification of the one-particle states as photons is not derived here.

## Checks

1. **The sector dimensions.** $\mathbb{B}_\Phi=\mathrm{span}_\mathbb{R}\{i r'_t\,e_t,\vec e_x,\vec e_y,\vec e_z\}$ and $\mathbb{B}_\Psi=\mathrm{span}_\mathbb{R}\{h_t\,e_t,i h'_{x}\,\vec e_x,i h'_{y}\,\vec e_y,i h'_{z}\,\vec e_z\}$ are four real directions each; $\mathbb{B}=\mathbb{B}_\Psi\oplus\mathbb{B}_\Phi$ and $i\,\mathbb{B}_\Psi=\mathbb{B}_\Phi$.
2. **The material norm.** $\langle\tilde Q\rangle_\natural=\sum_{\imath}Q_{\imath}^2=|\vec q|^2-{r'_t}^2$ with $Q_t=i q'_t$: the one minus is the square of the $i$ in the time coefficient.
3. **The indefinite form.** $\sigma_{\mathrm{met},0}=-1$ and $\sigma_{\mathrm{met},k}=+1$ on the four directions $e_t,\vec e_x,\vec e_y,\vec e_z$ reproduce $\langle\tilde Q\rangle_\natural$ term by term, which is the identity of the Gupta–Bleuler form with the biquaternion norm.
4. **The dispersion and transversality.** $\omega=|2\pi\vec\nu_\Phi|$ and $2\pi\vec\nu_\Phi\cdot\vec F=0$ leave a two-dimensional transverse amplitude space at each momentum.
5. **The projector.** $P_{ij}=\delta_{ij}-\vec u_{\Phi,i}\vec u_{\Phi,j}$ and $\sum_{r=1}^2\varepsilon_{\mathrm{fop},i}^{(r)}\varepsilon_{\mathrm{fop},j}^{(r)}=P_{ij}$; on $\vec u_\Phi=(0,0,1)$ the projector is $\mathrm{diag}(1,1,0)$.
6. **The tilted checks.** On $\vec u_\Phi=(3,4,0)/5$ and $\vec u_\Phi=(1,2,2)/3$ the polarization sums reproduce $\delta_{ij}-\vec u_{\Phi,i}\vec u_{\Phi,j}$ exactly, with independently chosen rational orthonormal frames.
7. **The circular eigenvalues.** $\vec u_\Phi\,\varepsilon_{\mathrm{fop},\pm}=\mp i\,\varepsilon_{\mathrm{fop},\pm}$, equivalently $i\vec u_\Phi\,\varepsilon_{\mathrm{fop},\pm}=\pm\varepsilon_{\mathrm{fop},\pm}$ and $i\vec u_\Phi\,\vec u_\Phi=-i\,e_t$.
8. **The circular completeness.** $\varepsilon_{\mathrm{fop},(+),i}\varepsilon_{\mathrm{fop},(-),j}+\varepsilon_{\mathrm{fop},(-),i}\varepsilon_{\mathrm{fop},(+),j}=\delta_{ij}-\vec u_{\Phi,i}\vec u_{\Phi,j}$, with $\varepsilon_{\mathrm{fop},+}\cdot\varepsilon_{\mathrm{fop},-}=1$ and $\varepsilon_{\mathrm{fop},\pm}\cdot\varepsilon_{\mathrm{fop},\pm}=0$.
9. **The helicity spectrum.** $\digamma_{\mathrm{hlc}}=\tfrac{i}{2}\mathrm{ad}_{\vec u_\Phi}=i\,\mathrm{Vect}(\vec u_\Phi\,\cdot\,)=\vec u_\Phi\cdot\vec S$ has $\digamma_{\mathrm{hlc}}\varepsilon_{\mathrm{fop},\pm}=\pm\varepsilon_{\mathrm{fop},\pm}$ and $\digamma_{\mathrm{hlc}}\vec u_\Phi=0$: the spectrum is $\{+1,0,-1\}$.
10. **The helicity count.** Two $\pm1$ eigenvectors plus the one $0$ eigenvector exhaust the three complex dimensions of the complexified vector part; for $m=0$ the $0$ state is the longitudinal direction the representative removes.
11. **The self-dual split.** $\vec B=\vec u_\Phi\times\vec E$ with $\vec u_\Phi\times\varepsilon_{\mathrm{fop},\pm}=\mp i\varepsilon_{\mathrm{fop},\pm}$ gives $\vec B=-iE_+\varepsilon_{\mathrm{fop},+}+iE_-\varepsilon_{\mathrm{fop},-}$, hence $\vec E+i\vec B=2E_+\varepsilon_{\mathrm{fop},+}$ and $\vec E-i\vec B=2E_-\varepsilon_{\mathrm{fop},-}$: never both.
12. **The ladder obstruction.** A relation $[a_{\mathrm{fop}},a_{\mathrm{fop}}^\dagger]=c\,e_t$ requires $2\,\mathrm{Sc}(e_t)=2$ of a commutator whose scalar part vanishes, so $c=0$: no bosonic ladder is native to $\mathbb{B}$.
13. **The Proca contrast.** For $m=0$ only the two helicity $\pm1$ states are physical and helicity is Lorentz invariant; for $m\neq0$ the helicity-zero longitudinal mode is physical and helicity is not invariant.
14. **The null translation.** $\vec Q_{\mathrm{nil}}^2=0$ gives $\exp(h_t\vec Q_{\mathrm{nil}})=e_t+h_t\vec Q_{\mathrm{nil}}$, truncating at the linear term; it is a pure nilpotent, whereas a phase shift is $iK$ with $K_t\neq0$, of idempotent type.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the propagation direction, which is null, and the projection read is the helicity. The two future rays along that axis are the null elements $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r})$, with vanishing natural norm; the massless momentum is the ray $\tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}$ up to the energy, so the axis names one ray and its opposite is the other projector. The identity of the two rays with the two projectors is derived in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names.html).

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The photon is the one-particle state of the biquaternion Maxwell field $\tilde\nabla_\Phi\tilde{F}=0$, and its two transverse polarizations have a native meaning in the algebra. The four polarization vectors of the covariant quantization are the four directions of the material sector $\mathbb{B}_{\Phi}$, and the indefinite form $\sigma_{\mathrm{met}}$, with $\sigma_{\mathrm{met},0}=-1$ and $\sigma_{\mathrm{met},k}=+1$, is the biquaternion norm $\langle\tilde{Q}\rangle_{\natural}=\sum_{\imath} Q_{\imath}^2=|\vec q|^2-{r'_{t}}^2$ of that sector, its one minus the square of the $i$ in $Q_t=i q'_t$. The two physical polarizations are the plane in the vector part of $\mathbb{B}_{\Phi}$ orthogonal to the propagation direction, with polarization sum $\sum_{r=1}^{2}\varepsilon_{\mathrm{fop},i}^{(r)}\varepsilon_{\mathrm{fop},j}^{(r)}=\delta_{ij}-\vec u_{\Phi,i}\vec u_{\Phi,j}$.

Circular polarization is the algebra's complex structure acting on the propagation direction: the circular vectors $\varepsilon_{\mathrm{fop},\pm}=\tfrac{1}{\sqrt2}(\varepsilon_{\mathrm{fop},1}\pm i\varepsilon_{\mathrm{fop},2})$ are the eigenvectors of left multiplication by $\vec u_\Phi$, with $\vec u_\Phi\varepsilon_{\mathrm{fop},\pm}=\mp i\varepsilon_{\mathrm{fop},\pm}$. The helicity operator is $\digamma_{\mathrm{hlc}}=\vec u_\Phi\cdot\vec S=\tfrac{i}{2}\mathrm{ad}_{\vec u_\Phi}=i\,\mathrm{Vect}(\vec u_\Phi\,\cdot\,)$, the vector part of left multiplication by the Hermitian element $i\vec u_\Phi\in\mathbb{B}_{\Psi}$, with spectral values $\{+1,0,-1\}$; its $\pm1$ eigenvectors are the two physical polarizations and its $0$ eigenvector is the longitudinal direction $\vec u_\Phi$. The two helicities are the self-dual and anti-self-dual halves of the field strength: a definite-helicity plane wave is supported on $\vec E+i\vec B$ or on $\vec E-i\vec B$, never both.

What the framework does not supply is the ladder and the representative. There is no bosonic creation or annihilation operator in $\mathbb{B}$, so the photon number operator is imported; and nothing in the algebra selects a representative, so the reduction from four polarizations to two is imposed from outside even though the space in which it happens is native. Masslessness, the neutrality that makes the photon its own antiparticle, the unit $1/(2\pi)$, and the identification of the states as photons are all inputs. The photon is therefore represented in the biquaternion framework with a genuinely native polarization and helicity structure, but not derived, and the fixing the representative gap remains open.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$, $\vec e_j \vec e_{\imath}=\epsilon_{j\imath l}\vec e_l$ $(j\neq k)$ |
| $i$ | Central scalar imaginary, $i^2=-1$ |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian (material) sector, $\mathrm{span}_\mathbb{R}\{i r'_t\,e_t,\vec e_x,\vec e_y,\vec e_z\}$ |
| $\mathbb{B}_{\Psi}$ | Hermitian (informational) sector, $\mathrm{span}_\mathbb{R}\{h_t\,e_t,i h'_{x}\,\vec e_x,i h'_{y}\,\vec e_y,i h'_{z}\,\vec e_z\}$ |
| $\mathbb{B}_{H}$ | Real quaternion subspace |
| $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$, $\mathsf{M}_2(i\vec e_{\imath})=\sigma_{\imath}$ | Isomorphism with $M_2(\mathbb{C})$ |
| $\tilde\nabla_\Phi=e_t\partial/\partial R_t+\sum_{\imath}\,\vec e_{\imath}\partial/\partial R_{\imath}$ | Biquaternionic gradient |
| $\tilde{A}_{\Phi}=i\,a'_t\,e_t+\vec A$ | Potential biquaternion, in $\mathbb{B}_{\Phi}$ |
| $\tilde{F}=i\vec E-\vec B=i\vec N$ | Field-strength biquaternion (vanishing scalar part), vacuum form |
| $\vec N=\vec E+i\vec B$, $\vec B=\vec H$ | Riemann–Silberstein vector; $\tilde{F}=i\vec N$; vacuum, so $\mu=1$ |
| $\vec u_\Phi$ | Unit propagation direction (pure real quaternion) |
| $\varepsilon_{\mathrm{fop},1},\varepsilon_{\mathrm{fop},2}$; $\varepsilon_{\mathrm{fop},\pm}$ | Linear and circular polarization vectors |
| $\sigma_{\mathrm{met},0}=-1$, $\sigma_{\mathrm{met},k}=+1$ | Indefinite form of Gupta–Bleuler; the biquaternion norm of $\mathbb{B}_{\Phi}$, its one minus the square of the $i$ in $Q_t=i q'_t$ |
| $\digamma_{\mathrm{hlc}}=\vec u_\Phi\cdot\vec S=\tfrac{i}{2}\mathrm{ad}_{\vec u_\Phi}$ | Helicity operator; representative $i\vec u_\Phi\in\mathbb{B}_{\Psi}$ |
| $\vec S$ (in $\tilde\Sigma_{\Psi}=W+\tfrac{i}{c}\vec S$) | Poynting vector (Maxwell article) |
| $\vec S$ (in $\digamma_{\mathrm{hlc}}=\vec u_\Phi\cdot\vec S$) | Spin vector (angular-momentum article) |
| $g_{\imath}=-\tfrac12 \vec e_{\imath}$ | Rotation generators in the angular-momentum article; this article writes the same generators as $\vec e_{\imath}$ |
| $\epsilon_{r,\imath}$, $a_{\mathrm{fop},r},a_{\mathrm{fop},r}^{\dagger}$ | Polarization vectors and mode operators (imported) |
| $N_\gamma=\sum_{r=1}^{2}\int a_{\mathrm{fop},r}^{\dagger}a_{\mathrm{fop},r}$ | Photon number (transverse sum), not in $\mathbb{B}$ |
| $c=1/\sqrt{\epsilon\mu}$ | Speed of light in the medium |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}$ | the general quaternionic bilinear form, $\mathrm{Sc}(\tilde{Q}_1^{\natural}\tilde{Q}_2)$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{\natural}=\langle\tilde{Q}_2\rangle_{\natural}$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- [Biquaternion Elementary Functions](../articles_maths/biquaternion-elementary-functions.html), for the exponential of a nilpotent and the one-parameter null translations.
- S. N. Gupta, "Theory of longitudinal photons in quantum electrodynamics," *Proceedings of the Physical Society A* 63 (1950) 681–691, and K. Bleuler, "Eine neue Methode zur Behandlung der longitudinalen und skalaren Photonen," *Helvetica Physica Acta* 23 (1950) 567–586, for the indefinite-metric quantization and the subsidiary condition.
- J. D. Bjorken and S. D. Drell, *Relativistic Quantum Fields* (McGraw-Hill, 1965), and C. Itzykson and J.-B. Zuber, *Quantum Field Theory* (McGraw-Hill, 1980), for the canonical quantization of the electromagnetic field and the polarization vectors.
- M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), and S. Weinberg, *The Quantum Theory of Fields*, Vol. 1 (Cambridge, 1995), for the Gupta–Bleuler construction, the physical-state condition, and the helicity of the massless vector field.
- J. D. Jackson, *Classical Electrodynamics* (Wiley, 1998), for the polarization of plane waves, the Riemann–Silberstein construction, and the Stokes parameters.
- V. B. Berestetskii, E. M. Lifshitz, and L. P. Pitaevskii, *Quantum Electrodynamics* (Pergamon, 1982), and L. H. Ryder, *Quantum Field Theory* (Cambridge, 1996), for the photon, its helicity, and the spin-one representations of the Lorentz group.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the realization of $SU(2)$ and the vector representation in quaternion and Clifford algebras.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the geometric-algebra treatment of circular polarization and self-duality.
- L. A. Alexeyeva, "Maxwell Equations, Their Hamiltonian and Biquaternionic Forms and Properties of Their Solutions", *Mathematical Journal* 16(2) (2016) 90–103, for the claim that the modified biquaternionic system admits longitudinal electromagnetic waves and for the named Tesla and torsion waves; recorded as a conflicting claim in *The Gaps, Named* above.
- The companion articles of this series: [Maxwell's Equations in the Biquaternionic Formulation](maxwells-equations-in-the-biquaternionic-formulation.html); [The Field-Strength Biquaternion and Its Invariants](the-field-strength-biquaternion-and-its-invariants.html); [Canonical Quantization of the Biquaternion Maxwell Field](the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html); [Fock Space and Creation/Annihilation Operators in Biquaternionic Form](fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html); [The Electron in Biquaternionic Form](the-electron-in-biquaternionic-form.html); [Angular Momentum and Spin in Biquaternionic Form](addition-of-angular-momenta-and-clebsch-gordan-coefficients-in-biquaternionic-form.html); [Four-Vectors and the Interval](four-vectors-and-the-interval.html); [States, Observables and the Born Weight](states-observables-and-the-born-weight.html); [The Null Four-Momentum: The Cone Derives $c$, the Mass Term Is Added](the-null-four-momentum.html); [Relations between the N Norm and the Regular and Radial Strata: The Group of Invertibles, the Cone and the Orders](relations-between-the-n-norm-and-the-regular-and-radial-strata-the-group-of-invertibles.html); [Introduction to the Biquaternion Universe](introduction-to-the-biquaternion-universe.html); [Thomson and Compton Scattering: The Biquaternion Polarization Algebra](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html).
