# __The Photon in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-photon-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The algebra owns the photon's transverse polarization plane, its indefinite four-dimensional form, its circular polarizations as $\mp i$ eigenvectors and its two helicities as the self-dual halves of $\tilde F$ — but it does not own the reduction from four polarizations to two, the ladder, or masslessness, so the photon is represented, not derived.

**Symbols:** $\tilde F=i\vec N=i(\vec E+i\vec B)$ the field strength; $\tilde A_\Phi=ia_t^{\prime}e_t+\vec A$ the potential; $\mathbb B_\Phi$ the material sector (anti-Hermitian elements) and $\mathbb B_\Psi$ the informational sector (Hermitian elements); $\vec u_\Phi$ the unit vector along $2\pi\vec\nu_\Phi$; $\varepsilon_{\mathrm{fop},1},\varepsilon_{\mathrm{fop},2}$ two real transverse polarizations and $\varepsilon_{\mathrm{fop},\pm}$ the circular ones; $\sigma_{\mathrm{met}}$ the Gupta–Bleuler metric signs; $\digamma_{\mathrm{hlc}}$ the helicity operator; $N_\gamma$ the photon number.

## The Load-Bearing Ideas

### 1. The polarization space is the material sector, and that is a derivation

The covariant quantization expands the potential in four polarizations with $\langle\epsilon^{(r)},\epsilon^{(s)}\rangle=\sigma_{\mathrm{met},r}\delta_{rs}$ and $\sigma_{\mathrm{met},0}=-1$, $\sigma_{\mathrm{met},k}=+1$. Writing a general element of $\mathbb B_\Phi$ as $\tilde Q=Q_te_t+\vec q$ with $Q_t=iq_t^{\prime}$ and $\vec q$ real, its biquaternion norm is $\langle\tilde Q\rangle_\natural=|\vec q|^2-{r_t^{\prime}}^2$, an indefinite quadratic form whose one minus sign is the square of the $i$ in $Q_t=iq_t^{\prime}$. The four directions $e_t,\vec e_x,\vec e_y,\vec e_z$ of $\mathbb B_\Phi$ are exactly the four polarization directions, so this is not an analogy: it is the same four-dimensional space with the same indefinite form that appears in the Gupta–Bleuler expansion. The physical polarizations are the two spatial directions orthogonal to $\vec u_\Phi$, with projector $P_{ij}=\delta_{ij}-\vec u_{\Phi,i}\vec u_{\Phi,j}=\sum_{r=1}^2\varepsilon_{\mathrm{fop},i}^{(r)}\varepsilon_{\mathrm{fop},j}^{(r)}$. The projector was checked on three directions, $\vec u_\Phi=(0,0,1)$, $(3,4,0)/5$ and $(1,2,2)/3$.

### 2. Circular polarization is the algebra's complex structure

The circular combinations $\varepsilon_{\mathrm{fop},\pm}=\frac{1}{\sqrt2}(\varepsilon_{\mathrm{fop},1}\pm i\varepsilon_{\mathrm{fop},2})$ are complex, so they lie not in $\mathbb B_\Phi$ but in its complexification, and their defining property is $\vec u_\Phi\varepsilon_{\mathrm{fop},\pm}=\mp i\varepsilon_{\mathrm{fop},\pm}$: they are the eigenvectors of left multiplication by the propagation direction, with eigenvalues $\mp i$. The algebra's scalar imaginary $i$ is the complex structure and $\vec u_\Phi$ is a real unit quaternion, so the phases are supplied by the algebra and not put in by hand. The circular basis is complete in the same plane, $\varepsilon_{\mathrm{fop},(+),i}\varepsilon_{\mathrm{fop},(-),j}+\varepsilon_{\mathrm{fop},(-),i}\varepsilon_{\mathrm{fop},(+),j}=\delta_{ij}-\vec u_{\Phi,i}\vec u_{\Phi,j}$ — the same transverse projector in the circular basis — with $\varepsilon_{\mathrm{fop},+}\cdot\varepsilon_{\mathrm{fop},-}=1$ and $\varepsilon_{\mathrm{fop},\pm}\cdot\varepsilon_{\mathrm{fop},\pm}=0$. Both relations were checked exactly on the same three directions in exact arithmetic over $\mathbb Q(\sqrt2)$.

### 3. Helicity is an observable of the informational sector

Helicity is the projection of spin along the momentum, and in the algebra the spin-one carrier is the imaginary quaternions under the adjoint action, so $\digamma_{\mathrm{hlc}}=\frac{i}{2}\operatorname{ad}_{\vec u_\Phi}=i\operatorname{Vect}(\vec u_\Phi\,\cdot\,)=\vec u_\Phi\cdot\vec S$, represented by the Hermitian element $i\vec u_\Phi\in\mathbb B_\Psi$. On the complexified vector part its spectrum is $\{+1,0,-1\}$, with $\digamma_{\mathrm{hlc}}\varepsilon_{\mathrm{fop},\pm}=\pm\varepsilon_{\mathrm{fop},\pm}$ and $\digamma_{\mathrm{hlc}}\vec u_\Phi=0$: the $\pm1$ eigenvectors are the circular polarizations and the zero eigenvector is the longitudinal direction $\vec u_\Phi$. This accounts for two facts at once: the two physical polarizations are exactly the two nonzero-helicity states and exactly the states surviving the transverse projector, and there is no physical helicity-zero photon, because for a massless field helicity is Lorentz invariant and only the $\pm1$ states are physical, the zero state being the longitudinal mode removed by the representative. The $\pm1$ relation and the vanishing on $\vec u_\Phi$ were checked exactly on the same three directions.

### 4. The two helicities are the two self-dual halves of $\tilde F$

For a plane wave Faraday's law gives $\vec B=\vec u_\Phi\times\vec E$; decomposing $\vec E=E_+\varepsilon_{\mathrm{fop},+}+E_-\varepsilon_{\mathrm{fop},-}$ and using $\vec u_\Phi\times\varepsilon_{\mathrm{fop},\pm}=\mp i\varepsilon_{\mathrm{fop},\pm}$ gives $\vec B=-iE_+\varepsilon_{\mathrm{fop},+}+iE_-\varepsilon_{\mathrm{fop},-}$, hence $\vec E+i\vec B=2E_+\varepsilon_{\mathrm{fop},+}$ and $\vec E-i\vec B=2E_-\varepsilon_{\mathrm{fop},-}$. So the two combinations separate helicity $+1$ from helicity $-1$: a positive-frequency wave of helicity $+1$ has its whole amplitude in the self-dual piece $\vec E+i\vec B$ and vanishing anti-self-dual piece. That is the algebraic content of "two helicity states and no third": a third would be a self-dual/anti-self-dual-neutral component along $\vec u_\Phi$, which is exactly the longitudinal mode, absent for the massless field. The algebra also contains the exponential of a nilpotent exactly, $\exp(h_t\vec Q_{\mathrm{nil}})=e_t+h_t\vec Q_{\mathrm{nil}}$ for $\vec Q_{\mathrm{nil}}^2=0$ — a unipotent element, the null translations of the little group — but a null translation shifts the potential along a redundant direction and adds no physical state; it is a pure nilpotent with vanishing scalar part, not the gradient $\tilde\nabla_\Phi\Gamma$ of a phase.

### 5. What the framework does not supply

No ladder. The photon operators obey $[a_{\mathrm{fop},r},a_{\mathrm{fop},s}^\dagger]=\sigma_{\mathrm{met},r}\delta_{rs}\delta^{(3)}(\vec\nu_\Phi-\vec\nu_2)$ — a bosonic relation — but there is no bosonic creation or annihilation operator in $\mathbb B$: the scalar part of a commutator vanishes while $2\operatorname{Sc}(e_t)=2$, so the photon number operator $N_\gamma$ is not an element of the algebra. No principle that fixes the representative. Although the transverse plane is native, the reduction from four polarizations to two is imposed from outside: the algebra gives no reason to prefer $S=\operatorname{Sc}((\tilde\nabla_\Phi)^\natural\tilde A_\Phi)=0$ to any other condition. Masslessness is inserted. Nothing in the algebra fixes $m=0$; masslessness is what makes helicity Lorentz invariant and removes the third helicity, and the framework represents the massive (Proca) alternative as readily. The operator-valued character of the field is also undecided, and interactions and any empirical discriminator lie outside the free field.

| feature | status | source |
| --- | --- | --- |
| transverse polarization plane | derived | $\vec u_\Phi$-orthogonal plane in $\mathrm{Vect}(\mathbb B_\Phi)$ |
| polarization space and its indefinite form | derived | $\mathbb B_\Phi$ and its norm, $\sigma_{\mathrm{met},0}=-1$, $\sigma_{\mathrm{met},k}=+1$ |
| circular polarizations as $\mp i$ eigenstates | derived | left multiplication by $\vec u_\Phi$ |
| helicity operator, spectrum $\{+1,0,-1\}$ | derived | $\frac{i}{2}\operatorname{ad}_{\vec u_\Phi}$ on imaginary quaternions |
| two helicities = self-dual halves | derived | $\vec B=\vec u_\Phi\times\vec E$ and the $\mp i$ eigenvalues |
| subsidiary condition and quotient | imported | Gupta–Bleuler; no algebraic principle selects it |
| ladder and $N_\gamma$ | not available | no bosonic mode in $\mathbb B$ |
| $m=0$ | represented | an input; Proca equally writable |
| photon as one-particle state, its own antiparticle | represented | identification, neutrality; not derived |
| any empirical discriminator | outside | none visible at this level |

## What the Article Does Not Claim

- It does not supply a bosonic ladder in $\mathbb{B}$.
- It does not own the principle that fixes the representative.
- It does not derive masslessness or neutrality.
- It does not treat interactions, radiative corrections or an empirical discriminator.

## Five-Sentence Summary

1. The four polarization directions with their $\sigma_{\mathrm{met},0}=-1$ form are literally the four directions of the material sector and its biquaternion norm.
2. Circular polarization is left multiplication by the propagation direction, whose eigenvectors are $\varepsilon_{\mathrm{fop},\pm}$ with eigenvalues $\mp i$.
3. Helicity is the adjoint action $\frac{i}{2}\operatorname{ad}_{\vec u_\Phi}$ with spectrum $\{+1,0,-1\}$, the zero eigenvector being the longitudinal mode.
4. The two helicities are the self-dual and anti-self-dual halves of $\tilde F$, and the missing third is the longitudinal mode that masslessness removes.
5. The algebra owns the transverse plane but not the reduction to it, not a bosonic ladder, and not $m=0$, so the photon is represented rather than explained.

## One-Sentence Version

The biquaternion algebra derives the photon's transverse polarization plane, its indefinite form, its circular polarizations and its two helicities, and imports or merely represents the reduction from four polarizations to two, the ladder and masslessness.

## What This Simplification Omits

- The dictionary table of photon data, the boundaries section, the gap taxonomy including the algebraic, represented, representation-theoretic and empirical gaps and the external electro-gravimagnetic dispute, and the summary, notation table and further reading.

Kept: the claim; the symbol list; the covariant expansion data, the indefinite norm and its single minus, the four directions, the projector and its three test directions; the circular combinations, the eigenvalue relation, the circular completeness and the exact-arithmetic check; the helicity operator, its representative, its spectrum and both consequences; the Faraday decomposition, the two self-dual halves, the absent third helicity and the null-translation distinction; the absence of the ladder with $2\operatorname{Sc}(e_t)=2$, the representative problem, the inserted masslessness; and the ten-row accounting table.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the propagation direction, which is null, and the projection read is the helicity. The two future rays along that axis are the N-null elements $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r})$, with vanishing natural norm; the massless momentum is the ray $\tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}$ up to the energy, so the axis names one ray and its opposite is the other projector. The identity of the two rays with the two projectors is derived in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names_simplified.html).

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
