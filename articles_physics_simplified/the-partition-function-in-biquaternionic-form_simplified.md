# __The Partition Function in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-partition-function-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For a Hermitian Hamiltonian $\tilde H_{\Psi,\mathrm{ham}}\in\mathbb{B}_{\Psi}$ (the informational sector), the partition function $Z=2\,\mathrm{Sc}(\exp(-\beta\tilde H_{\Psi,\mathrm{ham}}))$ (twice the scalar part, replacing the matrix trace) is exactly the ordinary partition function — the algebra contributes a reading, not a rival object: twice the scalar part is the trace of the $2\times2$ image, the thermal operator is a scalar Boltzmann weight times a boost biquaternion in $\mathbb{B}_{\Psi}$, and $\beta$ measures a displacement along the imaginary-time axis of the material sector $\mathbb{B}_{\Phi}$; a genuine modification appears only if the generator is allowed a $\mathbb{B}_{\Phi}$ component (non-Hermitian), where $Z$ can become complex, and that is not forced by the framework.

The boost factor is the rotor of the rapidity, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$.

## The Load-Bearing Ideas

### 1. $Z$ as twice the scalar part — whose trace, on which module

$$
Z=2\,\mathrm{Sc}\bigl(\exp(-\beta\tilde H_{\Psi,\mathrm{ham}})\bigr),\qquad \tilde{Ϛ}_{\Psi}=\frac{1}{Z}\exp(-\beta\tilde H_{\Psi,\mathrm{ham}}),\qquad 2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})=1,
$$

the factor two being the trace of the identity on $\mathbb{C}^{2}$ (the algebra's own qubit), and the general statement being $Z=\mathrm{Tr}_{\mathcal{M}}\exp(-\beta\tilde H)$ with the pairing the rung supplies. Every display here is the two central rungs' column, where $\mathrm{Tr}_{\mathcal{M}}=2\,\mathrm{Sc}$; at the matrix rung the same formula is the trace on $\mathbb{C}^{4}$ and equals $4\,\mathrm{Sc}$ only in the case where the $4\times4$ is the algebra's $2\times2$ tensored with a two-dimensional copy index. A reader who carries $2\,\mathrm{Sc}$ to the matrix rung is off by the ratio of the modules' dimensions. The derived quantities: $F=-\frac{1}{\beta}\log Z$, $E=-\partial_\beta\log Z=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_{\Psi,\mathrm{ham}}^{*})$, $S=-2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\log\tilde{Ϛ}_{\Psi})$, and $\langle\tilde H_{\Psi,3}\rangle=\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_{\Psi,3}^{*})/\mathrm{Sc}(\tilde{Ϛ}_{\Psi})$.

Two elementary facts govern everything: $Z$ depends only on the spectrum, $Z=\sum_n\exp(-\beta E_n)$, and is invariant under any $*$-unitary change of basis. These are features of the scalar part, which is the matrix trace halved, not of the framework — the framework inherits them and adds two things: a definite home for Hamiltonian and state ($\mathbb{B}_{\Psi}$) and the scalar part as trace-carrier with the factor two written explicitly.

### 2. The scalar part is a scalar extraction: the $2\times2$ reading

With $\mathbb{B}\cong M_2(\mathbb{C})$ and $e_t\mapsto I_2$, $\vec e_x\mapsto-i\sigma_1$, $\vec e_y\mapsto-i\sigma_2$, $\vec e_z\mapsto-i\sigma_3$, $i\mapsto iI_2$, the scalar part of $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ ($Q_{\imath}\in\mathbb{C}$) is $\mathrm{Sc}(\tilde Q)=Q_t$ with

$$
2\,\mathrm{Sc}(\tilde Q)=\operatorname{tr}\mathsf{M}_2(\tilde Q),
$$

complex in general, real when $\tilde Q\in\mathbb{B}_{\Psi}$; it retains the $e_t$ coefficient and annihilates the three vector directions. For $\tilde H_{\Psi,i}=h_{t,i}e_t+i\vec h_{\Psi,i}$ ($h_{t,i}$ real scalars, $\vec h_{\Psi,i}$ real 3-vectors),

$$
\mathrm{Sc}(\tilde H_{\Psi,1}\tilde H_{\Psi,2})=h_{t,1}h_{t,2}+\vec h_{\Psi,1}\cdot\vec h_{\Psi,2},\qquad 2\,\mathrm{Sc}(\tilde H_{\Psi,1}\tilde H_{\Psi,2}^{*})=2(h_{t,1}h_{t,2}+\vec h_{\Psi,1}\cdot\vec h_{\Psi,2})
$$

— bilinear, symmetric, real when both factors lie in $\mathbb{B}_{\Psi}$ — and the product need not stay in $\mathbb{B}_{\Psi}$ (it acquires a real vector part $-\vec h_{\Psi,1}\times\vec h_{\Psi,2}$) yet its scalar part is still given by the formula: the formula requires only the factors to lie in the sector.

A remark on the alternative: twice the scalar part is not the only natural scalar; the biquaternion norm $\langle\tilde Q\rangle_{\natural}$ gives $\langle\tilde H_{\Psi}\rangle_{\natural}=h_t^{2}-\lvert\vec h_{\Psi}\rvert^{2}$, of inertia $(1,3)$, and defines the state space's future cone — but it cannot serve as a partition function (see idea 6). The scalar part doubled is the scalar thermodynamics uses.

### 3. The thermal operator is a Boltzmann weight times a boost

With $\tilde H_{\Psi,\mathrm{ham}}=h_te_t+i\vec h_{\Psi}$ Hermitian, $(i\vec h_{\Psi})^{2}=i^{2}\vec h_{\Psi}^{2}=(-1)(-\lvert\vec h_{\Psi}\rvert^{2}e_t)=\lvert\vec h_{\Psi}\rvert^{2}e_t$ — the imaginary vector part behaves like a real number of square $+\lvert\vec h_{\Psi}\rvert^{2}$, a boost-type generator, not a phase — and it commutes with $h_te_t$, so

$$
\exp(-\beta H)=\exp(-\beta h_t)\bigl(\cosh(\beta\lvert\vec h_{\Psi}\rvert)e_t-i\sinh(\beta\lvert\vec h_{\Psi}\rvert)\vec u_{\Psi}\bigr),\qquad \vec u_{\Psi}=\frac{\vec h_{\Psi}}{\lvert\vec h_{\Psi}\rvert}.
$$

The thermal operator is Hermitian, hence in $\mathbb{B}_{\Psi}$ (real scalar part, imaginary vector part); it is $\exp(-\beta h_t)$ times a unit-norm boost biquaternion, the rapidity being $2\beta\lvert\vec h_{\Psi}\rvert$ with $\vec u=-\vec u_{\Psi}$. Then

$$
Z=2\,\mathrm{Sc}(\exp(-\beta H))=2\exp(-\beta h_t)\cosh(\beta\lvert\vec h_{\Psi}\rvert),
$$

the ordinary two-level partition function with energies $h_t\pm\lvert\vec h_{\Psi}\rvert$ (the eigenvalues of $\tilde H_{\Psi,\mathrm{ham}}$, matching $\tilde H_{\Psi,\mathrm{ham}}\mapsto h_tI+\vec h_{\Psi}\cdot\boldsymbol\sigma$). The state has the Bloch form

$$
\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi}),\qquad \vec s_{\Psi}=-\tanh(\beta\lvert\vec h_{\Psi}\rvert)\vec u_{\Psi},\qquad \lvert\vec s_{\Psi}\rvert=\tanh(\beta\lvert\vec h_{\Psi}\rvert)\le1,
$$

mixed for every finite $\beta$, approaching the pure ground state $\tilde Q_{\mathrm{id}}(-\vec u_{\Psi})=\tfrac12(e_t-i\vec u_{\Psi})$ only as $\beta\to\infty$, with $E=h_t- \lvert\vec h_{\Psi}\rvert\tanh(\beta\lvert\vec h_{\Psi}\rvert)$ agreeing with $-\partial_\beta\log Z$.

The independent check: $h_t=0.7$, $\vec h_{\Psi}=(0.3,-0.5,0.8)$, $\beta=1.2$, so $\lvert\vec h_{\Psi}\rvert^{2}=0.98$, $\lvert\vec h_{\Psi}\rvert=0.98995$; the formula gives $Z=2\exp(-0.84)\cosh(1.18794)=1.547753$, summing the eigenvalues gives $\exp(-2.02794)+\exp(0.34794)=1.547753$, and the $2\times2$ matrix exponential agrees to machine precision; $\tanh(1.18794)=0.829939$ and $E=-0.121597=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_{\Psi}^{*})$.

### 4. What the trace discards — coherence, not the material sector

The scalar part keeps $\exp(-\beta h_t)\cosh(\beta\lvert\vec h_{\Psi}\rvert)$ and annihilates the coefficient $\exp(-\beta h_t)\sinh(\beta\lvert\vec h_{\Psi}\rvert)$ along $-\vec u_{\Psi}$. Three consequences:

The discarded part is the coherence — it encodes the *orientation* of the thermal polarization, fixed by the same $\beta\lvert\vec h_{\Psi}\rvert$ as the Bloch vector. $Z$ is blind to that orientation: it depends on $h_t$ and $\lvert\vec h_{\Psi}\rvert$ but not on $\vec u_{\Psi}$, equivalently it is invariant under $\tilde H_{\Psi,\mathrm{ham}}\mapsto\tilde Q\tilde H_{\Psi,\mathrm{ham}}\tilde Q^{*}$ by any $*$-unitary; the state's dependence on the Hamiltonian's axis appears only in $\tilde{Ϛ}_{\Psi}$ and in expectation values.

The discarded part is not lost — it is retained by the correlation functions, $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_{\Psi,3})$ and, in the field setting, the KMS correlators. $Z$ is the crudest $*$-unitary invariant of the thermal operator, everything else delegated to the correlators.

The discarded part is not the material sector: since $\tilde H_{\Psi,\mathrm{ham}}\in\mathbb{B}_{\Psi}$ implies $\exp(-\beta H)\in\mathbb{B}_{\Psi}$, the thermal operator has no $\mathbb{B}_{\Phi}$ component at all — the tempting statement that doubling "projects away $\mathbb{B}_{\Phi}$" is, read literally, incorrect for a Hermitian Hamiltonian. The correct division is between scalar (energy-like, spectral) content, which $Z$ keeps, and coherence content, which it discards; the material sector enters elsewhere, through imaginary time.

### 5. Imaginary time: where the material sector enters

$$
Z=2\,\mathrm{Sc}\,\tilde Q(-i\beta),\qquad \tilde Q(t')=\exp(-i\tilde H_{\Psi,\mathrm{ham}}t'),
$$

the analytic continuation $t'\to-i\beta$ of real-time evolution — not a convenience of the framework but the standard relationship between thermal weight and imaginary time, the same continuation that makes Matsubara formalism work. Here $\mathbb{B}_{\Phi}$ genuinely enters: the material sector's time coordinate is $i t'$, imaginary by construction, so the continuation is a displacement along that direction; the Minkowski time moves to $i t'=\beta$, and the thermal circle of circumference $\beta$ lies along the time axis of $\mathbb{B}_{\Phi}$. The KMS companion's point accompanies this: the complexified time direction is the sum of $\mathbb{B}_{\Phi}$'s imaginary time and $\mathbb{B}_{\Psi}$'s real time, so $\mathbb{B}_{\Phi}\oplus i\mathbb{B}_{\Phi}=\mathbb{B}$.

Two facts tie $Z$ to that structure, consistent with the KMS article rather than additional to it: the normalisation makes the modular Hamiltonian Hermitian,

$$
H_{\mathrm{modular}}=-\log\tilde{Ϛ}_{\Psi}=\beta\tilde H_{\Psi,\mathrm{ham}}+(\log Z)e_t,
$$

$\log Z$ being precisely the additive real scalar that makes this true for the Gibbs state; and the KMS boundary relation $F_{AB}(t'+i\beta)=F_{BA}(-t')$ is the imaginary-time statement whose finite-dimensional shadow is the Gibbs form used here — the partition function presupposes it and changes nothing in it. So the material sector enters as the direction and period of the thermal weight, not as a component of the thermal operator.

### 6. No modification in the Hermitian case; and the biquaternion norm cannot be $Z$

Hermitian Hamiltonian: no modification. $Z$ is exactly the ordinary partition function; the algebra's contribution is an interpretation with three components — twice the scalar part is the $2\times2$ trace, the thermal operator is a Boltzmann weight times a boost biquaternion, $\beta$ measures a displacement along $\mathbb{B}_{\Phi}$'s imaginary-time axis — no second partition function arises, and none is required; if the framework has content here beyond notation, it is of this interpretive kind.

The rival scalar fails: the biquaternion norm of the thermal operator is

$$
N(\exp(-\beta H))=\exp(-2\beta h_t)\bigl(\cosh^{2}(\beta\lvert\vec h_{\Psi}\rvert)-\sinh^{2}(\beta\lvert\vec h_{\Psi}\rvert)\bigr)e_t=\exp(-2\beta h_t)e_t,
$$

independent of $\lvert\vec h_{\Psi}\rvert$ — blind to the level splitting, its logarithm linear in $\beta$, giving a free energy independent of $\beta$ with no thermal population of the excited level. Twice the scalar part is what thermodynamics requires; the norm is not a candidate.

### 7. The non-Hermitian extension: a complex partition function

The one place the sector split changes the answer: let the generator leave $\mathbb{B}_{\Psi}$,

$$
\tilde H_{\Psi,\mathrm{ham}}=ia_0e_t-\vec a\qquad(a_0\in\mathbb{R},\ \vec a\in\mathbb{R}^{3}),
$$

an element of $\mathbb{B}_{\Phi}$. With $\vec a$ a pure real quaternion, $\exp(\beta\vec a)=\cos(\beta\lvert\vec a\rvert)e_t+\sin(\beta\lvert\vec a\rvert)a_{\mathrm{fop}}$, so

$$
\exp(-\beta H)=\exp(-i\theta_{\mathrm{mat}})\bigl(\cos(\beta\lvert\vec a\rvert)e_t+\sin(\beta\lvert\vec a\rvert)a_{\mathrm{fop}}\bigr),\qquad Z=2\exp(-i\theta_{\mathrm{mat}})\cos(\beta\lvert\vec a\rvert),
$$

with the Matsubara angle $\theta_{\mathrm{mat}}=\beta a_0$ real. $Z$ is complex, modulus $2\lvert\cos(\beta\lvert\vec a\rvert)\rvert$, phase $-\beta a_0$: the imaginary scalar part $ia_0e_t$ produces the phase, the real vector part $-\vec a$ the real oscillatory factor. With $a_0=0.9$, $\vec a=(0.4,0.2,-0.3)$, $\beta=1.2$: $Z=0.752585-1.408250\,i$, modulus $1.596732$, phase $-1.08=-\beta a_0$. Even with $a_0=0$, $2\cos(\beta\lvert\vec a\rvert)$ becomes negative for some $\beta$, so the "state" is not positive — the non-Hermitian generator does not define a thermal state at all in the ordinary sense.

This is a genuine modification but is not forced: observables are defined to be Hermitian elements of $\mathbb{B}_{\Psi}$. It connects to two standard ideas without deriving either — complex temperature (continuing $\beta\to\beta+i\theta_{\mathrm{evo}}$) and the imaginary chemical potential of finite-density lattice studies — and whether a $\mathbb{B}_{\Phi}$-valued generator is physically meaningful here, and whether the complex free energy means more than these known techniques, is open.

### 8. The norm's logarithm as a chemical potential (labelled interpretation)

The thermal weight is a scale whose logarithm is a free energy in the scalar sector; read on the biquaternion norm it has a chemical-potential form: with $V$ a central scalar external potential,

$$
\mu_{\mathrm{tot}}=\log\lvert N\rvert+V,
$$

a configurational term plus an external one — $\log\lvert N\rvert$ as chemical potential, the norm as density, $\mu_{\mathrm{tot}}$ as the grand-canonical potential. The interpretation is labelled: the article's own content is the scalar part and the thermal operator, and this joins two other corpus readings of the norm's logarithm, the dilation potential and the Weyl factor.

## What the Article Does Not Claim

- It does not claim a second partition function for a Hermitian Hamiltonian: the algebra contributes a reading, and a "biquaternionic $Z$" distinct from $Z$ is not needed.
- It does not claim the doubling projects away $\mathbb{B}_{\Phi}$: the thermal operator has no $\mathbb{B}_{\Phi}$ component; what is discarded is the coherence inside $\mathbb{B}_{\Psi}$.
- It does not claim the biquaternion norm is a partition function: it is blind to the level splitting.
- It does not claim the complex-$Z$ extension is required: it is what one gets by allowing a non-Hermitian generator, and it is recorded as a boundary of the interpretation, not a result.
- It does not claim the chemical-potential reading is derived: it is an interpretation, labelled as such.

## Five-Sentence Summary

1. $Z=2\,\mathrm{Sc}(\exp(-\beta\tilde H_{\Psi,\mathrm{ham}}))$ is twice the scalar part, the trace of the $2\times2$ image, and it is exactly the ordinary partition function of the two-level spectrum $h_t\pm\lvert\vec h_{\Psi}\rvert$.
2. The thermal operator is $\exp(-\beta h_t)$ times a boost biquaternion in $\mathbb{B}_{\Psi}$, checked independently at $h_t=0.7$, $\vec h_{\Psi}=(0.3,-0.5,0.8)$, $\beta=1.2$ giving $Z=1.547753$ and $E=-0.121597$.
3. The scalar part discards the coherence — the orientation $\vec u_{\Psi}$ — which survives in the state and the correlators, and it discards no material-sector component, the thermal operator being entirely in $\mathbb{B}_{\Psi}$.
4. The material sector enters through imaginary time, $Z=2\,\mathrm{Sc}\,\tilde Q(-i\beta)$, with $\log Z$ the additive scalar making $H_{\mathrm{modular}}=\beta\tilde H_{\Psi,\mathrm{ham}}+(\log Z)e_t$ Hermitian.
5. A non-Hermitian $\mathbb{B}_{\Phi}$ generator makes $Z$ complex — $0.752585-1.408250\,i$ at $a_0=0.9$, $\vec a=(0.4,0.2,-0.3)$, $\beta=1.2$ — a modification not forced by the framework.

## One-Sentence Version

For a Hermitian biquaternion Hamiltonian the partition function is exactly the ordinary one, read as twice the scalar part of a thermal operator that is a Boltzmann weight times a boost, with the material sector entering only as the imaginary-time direction — a genuine complex-$Z$ modification arising solely from an unforced non-Hermitian generator.

## What This Simplification Omits

- The introduction's module discussion beyond the $2\,\mathrm{Sc}$ column, the derivation of the scalar-part formula (deferred to the Born-rule companion), and the summary, notation table and further reading.

Kept: the definition and thermodynamics; the trace-as-scalar-part with the module warning; the thermal operator and $Z$ with the independent numerical check; the three-fold account of what is discarded; the imaginary-time entry with the modular-Hamiltonian normalisation; the norm's failure as a partition function; the non-Hermitian complex $Z$ with its numbers and caveats; and the labelled chemical-potential reading.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the Hamiltonian's eigenbasis, and the projection read is the Boltzmann weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
