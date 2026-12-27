# __The Null Four-Momentum: The Cone Derives the Unit Speed, the Mass Term Is Added (simplified)__

----> <a href="../articles_physics/the-null-four-momentum.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A massless particle's four-momentum is an element of vanishing biquaternion norm — a zero divisor — and the cone that carries it derives that the propagation speed is $1$ and that it is the same in every frame, the absence of a rest frame, and the identity of the null momentum with a scaled idempotent, but it does not derive the value $m=0$ or any mass scale at all.

**Symbols:** $\mathbb{B}_\Phi$ the material sector, $\mathbb{B}_\Psi$ the informational (Hermitian) sector; $\tilde P_\Phi=m\tilde V_\Phi=m\cosh\theta_{\mathrm{rap}}(i\,e_t+\vec v)=iEe_t+\vec p$ the four-momentum, with $\gamma=(1-\vec v^{2})^{-1/2}=\cosh\theta_{\mathrm{rap}}$, $\lvert\vec v\rvert=\tanh\theta_{\mathrm{rap}}$, $E=m\cosh\theta_{\mathrm{rap}}=m\cosh\theta_{\mathrm{rap}}$, $\vec p=m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}=m\sinh\theta_{\mathrm{rap}}\,\vec u_p$; $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}$ the biquaternion norm, also written $N$; $\tilde Q_{\mathrm{id}}(\vec u)=\frac12(e_t+i\vec u)$ the idempotent along the unit direction $\vec u$; $\tilde U$ a unit-norm rotor; $\alpha$ a scalar rescaling; $\Box_\Phi$ the d'Alembertian.

## The Load-Bearing Ideas

### 1. The four-momentum and the shell

$\tilde P_\Phi=m\tilde V_\Phi=m\cosh\theta_{\mathrm{rap}}(i\,e_t+\vec v)=iEe_t+\vec p$: the scalar part is purely imaginary and the vector part real, which is the defining shape of an element of $\mathbb{B}_\Phi$, and the norm is the shell, boxed in the companion as $\langle\tilde P_\Phi\rangle_{\natural}=-E^{2}+\vec p^{2}=-m^{2}$. Mass is the value of the invariant read backwards, $m^{2}=-\langle\tilde P_\Phi\rangle_{\natural}$.

### 2. The massless shell is the zero-divisor cone, and it is the only cone

Setting $m=0$ makes the condition $\langle\tilde P_\Phi\rangle_{\natural}=0$, i.e. $E=\lvert\vec p\rvert$, and vanishing norm on a nonzero element of $\mathbb{B}$ is precisely the degeneracy that makes the element a zero divisor. What the cone adds to the bare equation $E=\lvert\vec p\rvert$ is that the equation is not an accident of units but the statement that the four-momentum is not invertible in the algebra, the same non-invertibility that puts it on the zero-divisor cone. Uniqueness: among the level sets of the norm on $\mathbb{B}_\Phi$ the N-null set is the only cone; the set $N=-m^{2}$ with $m\ne0$ is a two-sheeted hyperboloid, disconnected, whereas the N-null set is a single connected cone through the origin.

### 3. The speed is 1 in every frame, by multiplicativity

For $\tilde P_\Phi=i\omega e_t+2\pi\vec\nu_\Phi$ the cone article's computation gives $\Box_\Phi f(\mathrm{Sc}(\tilde P_\Phi\tilde R_\Phi^{\natural}))=\langle\tilde P_\Phi\rangle_{\natural}\frac{d^{2}f}{ds^{2}}$, so a null wavevector gives a dispersionless wave at the unit speed. Why the same unit speed governs every frame: rotor conjugation $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ with $\langle\tilde U\rangle_{\natural}=1$ gives boxed $N(\tilde U\tilde Q\tilde U^{*})=\langle\tilde U\rangle_{\natural}\langle\tilde Q\rangle_{\natural}\langle\tilde U^{*}\rangle_{\natural}=\lvert\langle\tilde U\rangle_{\natural}\rvert^{2}\langle\tilde Q\rangle_{\natural}=\langle\tilde Q\rangle_{\natural}$, using $\langle\tilde U^{*}\rangle_{\natural}=\overline{\langle\tilde U\rangle_{\natural}}$. So the norm and its zero set are invariant, and a null four-momentum is null in every frame. The argument does real work: in the metric formulation the invariance of the light cone and the constancy of the speed are two statements whose agreement must be checked, whereas here one multiplicativity gives both.

### 4. No rest frame, and the speed is 1 at every momentum

A rest frame is one where $\vec p=0$, and there $\langle\tilde P_\Phi\rangle_{\natural}=-E^{2}$, strictly negative for $E\ne0$; but the norm is invariant, so a null momentum has no frame in which it is timelike — a photon at rest would have a non-null momentum, which is a contradiction. With $E=(\vec p^{2}+m^{2})^{1/2}$ and $v=\lvert\vec p\rvert/E$, $v=\lvert\vec p\rvert/\sqrt{\vec p^{2}+m^{2}}$; at $m=0$ this is exactly $1$ for every $\lvert\vec p\rvert$ with no limiting procedure, while for $m>0$ it rises monotonically toward $1$: at $m/\lvert\vec p\rvert=1,0.5,0.1,0.01,0.001,0$ the values are $E/\lvert\vec p\rvert=1.414214,1.118034,1.004988,1.000050,1.000000,1.000000$, $v=0.707107,0.894427,0.995037,0.999950,0.999999,1.000000$, and $\langle\tilde P_\Phi\rangle_{\natural}/\lvert\vec p\rvert^{2}=-1.000000,-0.250000,-0.010000,-0.000100,-0.000001,0.000000$.

### 5. What the cone does not derive

Mass is a value, not a structure: the cone marks $m=0$ and only that value, distinguishing a value without supplying it — it says that if a particle is massless its momentum is a zero divisor, not that any particle is massless. The algebra has no mass scale, for a structural reason: the norm is homogeneous of degree two, boxed $\langle\alpha\tilde Q\rangle_{\natural}=\alpha^{2}\langle\tilde Q\rangle_{\natural}$, so the N-null set is invariant under every rescaling and the algebra cannot manufacture a scale; this is the cleanest statement of the article — the framework cannot fix the photon's mass because it cannot fix any mass. The choice of the null branch over the massive one is a physical selection the algebra does not make, so the honest statement is a conditional: *if* the field is massless, *then* the cone is its shell, its speed is $1$ in every frame, it has no rest frame, and its momentum is a zero divisor. The reduction from four polarisation directions to two is a separate input — transversality — which the cone says nothing about.

### 6. The null momentum is a scaled idempotent

For $\tilde P_\Phi=iEe_t+\vec p$ with $\vec u=\vec p/\lvert\vec p\rvert$, boxed $\tilde P_\Phi=2iE\tilde Q_{\mathrm{id}}(-\vec u)$ — an imaginary multiple of an idempotent of the informational sector, since $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$, Hermitian, of norm zero. This is what makes "the photon's four-momentum is a zero divisor" more than a restatement of $E=\lvert\vec p\rvert$: up to the factor $2iE$ the null momentum is a pure state of the informational sector. The spectrum makes the same point: the eigenvalues are $2Q_t=2iE$ and $0$, distinct, so the element is semisimple with two eigenprojections, the vanishing eigenvalue being the massless condition; and the group $\exp(s\tilde P_\Phi)$ multiplies one spectral component by $\exp(2iEs)$ and fixes the other — a phase action, not a rotation and not a spinor action. What this does not give is a dynamics: the idempotent describes a momentum, not an equation of motion, and identifying it with a quantum state is an interpretive step owned elsewhere.

### 7. The accounting

| Statement | Status | Where it comes from |
| --- | --- | --- |
| The four-momentum is an element of $\mathbb{B}_\Phi$ | Derived | the sector's definition |
| The mass shell is the level set $N=-m^{2}$ | Derived | the norm of the four-momentum |
| Mass is $m^{2}=-\langle\tilde P_\Phi\rangle_{\natural}$ | Derived | the shell read backwards |
| The massless shell is the zero-divisor cone | Derived | the norm's vanishing set |
| The null shell is the only shell that is a cone | Derived | scaling invariance |
| The propagation speed is $1$ | Given | the cone article's $\Box_\Phi$ computation |
| The speed is frame-independent | Derived | multiplicativity, verified on 100 rotors |
| A null momentum has no rest frame | Derived | invariance and the sign of the norm at rest |
| The massless particle moves at the unit speed for every $\lvert\vec p\rvert$ | Derived | the null shell, verified on 100 momenta |
| The null momentum is a scaled idempotent of $\mathbb{B}_\Psi$ | Derived | the idempotent form of the real cone |
| The value $m=0$, any mass scale, the null branch | Inserted | not fixed by the algebra |
| Two transverse polarisations | Inserted | the subsidiary fixing condition |
| Quantisation, the ladder, the number operator | Outside | the photon article |

The difference between the derived rows and the inserted ones is the difference between a structure and a value: the cone is a structure, and the masslessness of a particle is a value that the structure distinguishes but does not supply.

## What the Article Does Not Claim

No dynamics: the idempotent describes a momentum, not an equation of motion. No derivation of $m=0$, of any mass scale, or of the choice of the null branch. The unit speed is taken from the cone article's $\Box_\Phi$ computation rather than re-derived. The cone as a set, and the quantum photon's polarisation space, helicity and ladder, are other articles' to define; the reduction to two polarisations is theirs, not this one's. The flagpole identity — that the null direction and the idempotent are two faces of one object — is stated elsewhere.

## Five-Sentence Summary

1. The four-momentum is an element of $\mathbb{B}_\Phi$ whose norm is $-m^{2}$, so mass is the value of the invariant.
2. Setting $m=0$ puts the momentum on the zero-divisor cone, the only level set of the norm that is a cone.
3. Multiplicativity of the norm makes the N-null set frame-independent, so every frame shares the same unit speed.
4. A null momentum has no rest frame and moves at the unit speed for every momentum, exactly rather than in a limit.
5. The null momentum is $2i\frac Ec$ times an idempotent, which is a description of momentum and not a dynamics.

## One-Sentence Version

The cone derives the unit speed, its frame-independence, the absence of a rest frame, and the idempotent identity of the null momentum, while the value $m=0$ and every mass scale are inserted rather than derived.

## What This Simplification Omits

- The boundary statements parcelling the subject among companion articles; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the momentum and shell; the uniqueness of the cone; the multiplicativity proof and the metric-comparison remark; the rest-frame argument and the full six-row numerical progression; all four non-derivations; the idempotent identity, the spectrum and the phase action; the accounting table with every row and its status.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the null direction of the momentum, and the projection read is the helicity. The two future rays along that axis are the N-null elements $\tilde{\mathcal L}_{\Phi,+}=i\tilde\Pi_{\mathrm{id},++}=\tfrac12(i e_t-\vec u_{\mathrm r}),\quad \tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}=\tfrac12(i e_t+\vec u_{\mathrm r})$, with vanishing natural norm; the momentum $\tilde P_\Phi=2iE\tilde Q_{\mathrm{id}}(-\vec u_{\mathrm r})$ is the ray $\tilde{\mathcal L}_{\Phi,-}=i\tilde\Pi_{\mathrm{id},--}$ up to the scale $E$, and the index of the projector is the sign of the ray. The identity of the two rays with the two projectors is derived in [the particular null direction](the-particular-null-direction-one-declared-axis-its-idempotent-and-the-light-ray-it-names_simplified.html).

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
