# __The Stern–Gerlach Experiment in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-stern-gerlach-experiment-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The Stern–Gerlach experiment passes a beam of neutral atoms through an inhomogeneous magnetic field and finds the beam split into a discrete number of components rather than smeared into a continuum. For a spin-1/2 atom the beam splits into exactly two, and the two deflections are equal and opposite. The experiment is the original demonstration of **space quantisation**, and it is the canonical physical realisation of a projective measurement of a spin component.

This article carries the experiment into the biquaternion algebra $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ of the companion articles. It is not an article about new physics: the Stern–Gerlach effect is standard and well established, and its two spot pattern is reproduced here exactly. The article is about **where** the experiment lives within the algebra, and which structural features of the framework its analysis exposes.

The findings are stated here in advance, so that the reader can hold them against the text.

1. **The field coupling is a Hermitian element of $\mathbb{B}_{\Psi}$.** The magnetic Hamiltonian $\tilde H_{\Psi,\mathrm{ham}} = -\gamma B_z\,\tilde{S}_{\Psi,3}$ is an element of the Hermitian subspace, as are the force operator and the observable whose measurement the apparatus performs. The field does not couple to the material sector directly; it couples to the informational sector, and the material sector carries only the resulting centre-of-mass motion.
2. **The two beams are the two idempotents of $\tilde{S}_{\Psi,3}$.** The spin part of the apparatus performs the spectral decomposition $\tilde{S}_{\Psi,3} =\frac{1}{4\pi}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}) -\frac{1}{4\pi}\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})$, and the two outgoing beams are the two idempotents, correlated with the two spatial directions of deflection. The force eigenvalues are the eigenvalues of $\tilde{S}_{\Psi,3}$, which is the algebraic content of space quantisation.
3. **The beam intensities are the Born pair.** For an incident state $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t + i\vec s_{\Psi})$, the two intensities are $\langle\tilde\Pi_{\mathrm{id},++},\tilde{Ϛ}_{\Psi}\rangle_{*}/\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}\tilde{Ϛ}_{\Psi}^{*})/\mathrm{Sc}(\tilde{Ϛ}_{\Psi})=\tfrac12(1+ r_3),\quad \langle\tilde\Pi_{\mathrm{id},--},\tilde{Ϛ}_{\Psi}\rangle_{*}/\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\mathrm{Sc}(\tilde\Pi_{\mathrm{id},--}\tilde{Ϛ}_{\Psi}^{*})/\mathrm{Sc}(\tilde{Ϛ}_{\Psi})=\tfrac12(1- r_3)$, the star being inert on $\mathbb{B}_{\Psi}$ and the scalar part of the product real and non-negative.
4. **The measurement destroys the transverse coherence.** The Stern–Gerlach apparatus entangles the spin with the centre-of-mass coordinate; tracing the position out leaves the spin state with its off-diagonal (transverse) Bloch components erased, $\vec s_{\Psi} = (0,0,r_3)$. The coherence that survives is exactly the component along the field, and the lost components are the ones the apparatus cannot read.
5. **A rotated apparatus gives the $\cos^2(\theta/2)$ law**, and the rotation that carries one analyser direction into another is a rotor in the real-quaternion subspace $\mathbb{B}_{H}$ acting by conjugation.

The article uses the read-list notation throughout. Throughout, the algebra is $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$, with basis $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ and $\vec e_{\imath}^2 = -e_t$, the scalar imaginary is $i$, the Hermitian and anti-Hermitian subspaces are $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$, the observables are $\tilde H_\Psi= h_t e_t + i\vec h_\Psi\in \mathbb{B}_{\Psi}$, the pure states are the two value projectors $\tfrac12(e_t \pm i\vec u)$ for a unit pure real quaternion $\vec u$, and the Born weight is $2\langle\tilde Q_{\mathrm{id}},\tilde H_\Psi\rangle_{*}=2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})$, with $2\,\mathrm{Sc}(e_t) = 2$.

The companion articles supply the pieces:
- Companion article *Spin-1/2 Quantum Physics in Biquaternionic Form*, for the spin operators, the idempotents and the Born rule.
- Companion article *Exercise: Measuring Spin Along an Arbitrary Direction*, for the rotated-analyser probabilities.
- Companion article *Exercise: Successive Measurements of Spin*, for the algebra of successive measurements.
- Companion article *States, Observables and the Born Weight*, for the Born weight and the pure-state idempotents.
- Companion article *The Measurement Problem in Algebraic Form*, for the projective rule and the fate of the coherence.

## The Experiment and the Standard Account

### The Inhomogeneous Field and the Magnetic Force

A neutral atom with magnetic moment $\vec\mu = \gamma\vec S$ placed in a magnetic field $\vec B$ has potential energy

$$
V_{\mathrm{pot}} = -\vec\mu\cdot\vec B = -\gamma\,\vec S\cdot\vec B,
$$

where $\gamma$ is the gyromagnetic ratio and $\vec S$ the spin operator. If the field is directed along $z$ with a gradient along the same direction,

$$
\vec B = B(r_z)\,\vec u_{\mathrm r}, \qquad \frac{dB}{dz}(r_z) = \frac{\partial B}{\partial r_z},
$$

then the force on the atom along $z$ is the negative gradient of the potential,

$$
F_z = -\frac{\partial V_{\mathrm{pot}}}{\partial r_z} = \gamma\,\frac{\partial B}{\partial r_z}\,S_z = \gamma (dB/dz)\,S_z .
$$

Strictly, a field of the form $\vec B = B(z)\vec u_{\mathrm r}$ alone is not a static magnetic field: $\vec\nabla_\Phi\cdot\vec B = 0$ requires $\partial B_z/\partial r_z = -\partial B_x/\partial r_x - \partial B_y/\partial r_y$, so a longitudinal gradient must be accompanied by transverse components, which make the direction of the local field depend on position. Across the width of the beam in the Stern–Gerlach geometry those components are small, and the standard treatment retains $F_z = \gamma (dB/dz) S_z$ for the deflection; the same idealisation is made here.

This is the standard result, and it is standard in a second sense: $S_z$ is an operator, so the force is an operator. Its eigenvalues are $\pm\frac{1}{4\pi}\gamma (dB/dz)$, and a beam with its spin in an eigenstate of $S_z$ is deflected by an amount proportional to that eigenvalue.

### Deflection and the Two Beams

For a beam of speed $v$ crossing a field region of length $L$, the atom spends a time $r'_t = L/v$ in the field, and the transverse displacement is

$$
\delta z = \frac{1}{2}\,a\,{r'_{t}}^2 =\frac{F_{z}}{2\,m}\left(\frac{L}{v}\right)^2 = \frac{\gamma (dB/dz) S_z L^2}{2 m v^2}.
$$

Here $\nu_m=m$ is the mass wave number, the inverse of the mass length.

With $S_z = \pm\frac{1}{4\pi}$ the two displacements are

$$
\delta z_\pm = \pm\frac{\gamma\,B\,L^{2}}{8\pi \,m\,z\,v^{2}},
$$

so the two beams are separated by $\frac{\gamma\,B\,L^{2}}{4\pi \,m\,z\,v^{2}}$. A classical magnetic moment of arbitrary orientation would give a continuous band of deflections; the observation of two discrete spots is the evidence of quantisation. The deflection is the same for every atom in one beam, so the experiment measures the eigenvalue of $S_z$ for each atom.

### Two Remarks on the Classical Limit

Two remarks on the classical limit clarify what is and is not quantum about the experiment. First, the force formula $F_z = \gamma (dB/dz) S_z$ is classical in form; only the spectrum of $S_z$ is quantum. Second, the separation of the two spots is proportional to $\frac{1}{2\pi}$, so the two beams coalesce in the formal limit $\varepsilon_{\mathrm{cls}}\to0$, when the quantum of action disappears. In the biquaternion framework this is the statement that the two idempotents $\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})$, whose difference produces the splitting, are constructed from the algebra's complex structure: the $\frac{1}{2\pi}$ enters only in the scale of the observable $\tilde{S}_{\Psi,3} =\frac{1}{4\pi} i \vec e_z$, and it is supplied to the framework from outside.

## The Field Coupling in the Informational Sector

### The Magnetic Hamiltonian

In the biquaternion framework the spin operators are the Hermitian elements

$$
\tilde{S}_{\Psi,k} =\frac{1}{4\pi}\,i \vec e_{\imath} \in  \mathbb{B}_{\Psi}, \qquad k=1,2,3,
$$

which under the isomorphism $e_t \mapsto I$, $\vec e_j \mapsto -i_{\mathrm{mat}}\sigma_j$ (where $i_{\mathrm{mat}}$ is the matrix imaginary, the image of the scalar imaginary $i$) map to $\frac{1}{4\pi}\sigma_{\imath}$. The Hamiltonian of the atom in the field $\vec B = B(z)\vec u_{\mathrm r}$ is the Hermitian element

$$
\tilde H_{\Psi,\mathrm{ham}} = -\gamma B(z)\,\tilde{S}_{\Psi,3} = -\frac{\gamma Bz}{4\pi}\,i \vec e_z \in  \mathbb{B}_{\Psi} .
$$

That the Hamiltonian is an element of $\mathbb{B}_{\Psi}$ is the first structural fact of the article: the field couples to the **informational sector**, not to the material sector. The observable it multiplies, $\tilde{S}_{\Psi,3}$, is a Hermitian element of the same subspace, and its eigenvectors are idempotents. The centre-of-mass coordinate $z$, by contrast, is a real spatial coordinate, hence a component of the material sector $\mathbb{B}_{\Phi}$; the field gradient acts on the spin through $\mathbb{B}_{\Psi}$ and the deflection is read in $\mathbb{B}_{\Phi}$.

### The Force Operator

The force operator along $z$ is the negative gradient of the Hamiltonian with respect to the material coordinate,

$$
\tilde{F}_3 = -\frac{\partial \tilde H_{\Psi,\mathrm{ham}}}{\partial r_z} = \gamma\,\frac{\partial B}{\partial r_z}\,\tilde{S}_{\Psi,3} =\frac{\gamma B}{4\pi\,z}\,i \vec e_z .
$$

So the force is $\gamma (dB/dz)$ times the spin observable, exactly as in the standard account, and it is again a Hermitian element of $\mathbb{B}_{\Psi}$. Its spectral decomposition is inherited from that of $\tilde{S}_{\Psi,3}$:

$$
\tilde{F}_3 = \gamma (dB/dz)\,\tilde{S}_{\Psi,3} =\frac{\gamma B}{4\pi\,z}\,\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}) -\frac{\gamma B}{4\pi\,z}\,\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r}).
$$

Each of the two eigenspaces is one-dimensional (the two idempotents are rank one and complementary), so each atom emerges in one of the two beams with a definite deflection. This is the algebraic content of the two-spot pattern: the number of beams is the number of terms in the spectral decomposition, and their deflections are the eigenvalues.

## The Spectral Decomposition of $\tilde{S}_{\Psi,3}$

The direction is the apparatus's: the field is $\vec B=B(z)\vec e_z$, so the article's axis is $\vec u_{\mathrm r}=\vec e_z$, the third vector of the coordinate frame, and nothing below depends on the choice, since a rotation of $\vec u_{\mathrm r}$ is an automorphism. The observable $\tilde{S}_{\Psi,3} =\frac{1}{4\pi}i \vec e_z$ has the spectral decomposition

$$
\boxed{\;\tilde{S}_{\Psi,3} =\frac{1}{4\pi}\,\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}) -\frac{1}{4\pi}\,\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r}),
\qquad
\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}) = \tfrac12\left(e_t +  i \vec e_z\right)\;}.
,\qquad 
\boxed{\;\tilde{S}_{\Psi,3} =\frac{1}{4\pi}\,\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}) -\frac{1}{4\pi}\,\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r}),
\qquad
\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r}) = \tfrac12\left(e_t -  i \vec e_z\right)\;}.
$$

The verification is a direct multiplication. Using $\vec e_z^2 = -e_t$,

$$
\tilde{S}_{\Psi,3}\,\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}) =\frac{1}{8\pi}\,i \vec e_z\left(e_t + i \vec e_z\right)
=\frac{1}{8\pi}\left(i \vec e_z - \vec e_z^2\right)
=\frac{1}{8\pi}\left(i \vec e_z + e_t\right)
=\frac{1}{4\pi}\,\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}),
$$

and the same computation with $\vec e_z \to -\vec e_z$ gives $\tilde{S}_{\Psi,3}\tilde\Pi_{\mathrm{id},--} = -\frac{1}{4\pi}\tilde\Pi_{\mathrm{id},--}$. The idempotents are Hermitian, idempotent, and of trace one, as required of pure-state idempotents; their sum is $\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--} = e_t$ and their product vanishes, so they are the two complementary outcomes of the measurement.

### The General State and Its Resolution

An incident beam is in general not in an eigenstate of $\tilde{S}_{\Psi,3}$. Its spin state is a Hermitian, positive element of $\mathbb{B}_{\Psi}$ normalised by $\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\tfrac12$ (trace one in the $2\times2$ image),

$$
\tilde{Ϛ}_{\Psi} = \tfrac12\left(e_t + i\vec s_{\Psi}\right), \qquad \vec s_{\Psi}\in\mathbb{R}^3, \quad |\vec s_{\Psi}|\leq 1,
$$

with $\vec s_{\Psi}$ the Bloch vector. The probabilities of the two outcomes are the normalised Hermitian form,

$$
\boxed{\;p_+ = \frac{\langle\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}),\tilde{Ϛ}_{\Psi}\rangle_{*}}{\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}}
= \frac{\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})\tilde{Ϛ}_{\Psi}^{*})}{\mathrm{Sc}(\tilde{Ϛ}_{\Psi})}
= \frac{\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})\tilde{Ϛ}_{\Psi})}{\mathrm{Sc}(\tilde{Ϛ}_{\Psi})}
= \frac{2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})\tilde{Ϛ}_{\Psi})}{2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})}
= \tfrac12\left(1 + r_3\right)\;},
,\qquad 
\boxed{\;p_- = \frac{\langle\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r}),\tilde{Ϛ}_{\Psi}\rangle_{*}}{\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}}
= \frac{\mathrm{Sc}(\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})\tilde{Ϛ}_{\Psi}^{*})}{\mathrm{Sc}(\tilde{Ϛ}_{\Psi})}
= \frac{\mathrm{Sc}(\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})\tilde{Ϛ}_{\Psi})}{\mathrm{Sc}(\tilde{Ϛ}_{\Psi})}
= \frac{2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})\tilde{Ϛ}_{\Psi})}{2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})}
= \tfrac12\left(1 - r_3\right)\;},
$$

since $\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})\,\tilde{Ϛ}_{\Psi} = \tfrac14(e_t + i \vec e_z)(e_t + i\vec s_{\Psi}),\quad \tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})\,\tilde{Ϛ}_{\Psi} = \tfrac14(e_t - i \vec e_z)(e_t + i\vec s_{\Psi})$ has scalar part $\tfrac14(1 \pm r_3)$ — using $\mathrm{Sc}(\vec e_z\vec s_{\Psi}) = -\vec s_{\Psi}\cdot\vec u_{\mathrm r} = -r_3$ — and the doubled value $2\,\mathrm{Sc}(\cdot)$ is the matrix trace of the image. The two intensities sum to one, $p_+ + p_- = 1$, and they are equal for a beam polarised transversely to the field, as they must be by symmetry.

### Why the Resolution Is Not a Mixture

It is important to state what the spectral decomposition does **not** say. Writing $\tilde{Ϛ}_{\Psi} = p_+ \tilde\Pi_{\mathrm{id},++} + p_- \tilde\Pi_{\mathrm{id},--}$ is a decomposition of the *probabilities*, not of the *state*: the identity

$$
\tfrac12\left(e_t + i\vec s_{\Psi}\right)
= \tfrac{1+r_3}{2}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}) + \tfrac{1-r_3}{2}\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})
$$

holds **if and only if** $r_1 = r_2 = 0$. For a state with a transverse Bloch component, the right-hand side is not equal to $\tilde{Ϛ}_{\Psi}$: it is the diagonal part of $\tilde{Ϛ}_{\Psi}$ in the $\vec u_{\mathrm r}$ basis, and the difference

$$
\tilde{Ϛ}_{\Psi} - \left[p_+\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}) + p_-\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})\right] = \tfrac12 i\left(r_1 \vec e_x + r_2 \vec e_y\right)
$$

is the **coherence**. The apparatus separates the two diagonal components into two spatially distinct beams and makes no further use of the coherence; that is the physical meaning of the off-diagonal terms, and the next section states their fate precisely.

## The Two Beams and the Loss of Coherence

### Spin–Position Entanglement

The full state of an atom in the apparatus is not a spin state alone: the spin is correlated with the centre-of-mass coordinate $z$, which lives in the material sector. Write the initial state as a tensor product of a spin state and a spatial wavepacket, and let $\tilde{U}$ be the evolution through the field region. Because the Hamiltonian $\tilde H_{\Psi,\mathrm{ham}} = -\gamma B(z)\tilde{S}_{\Psi,3}$ is diagonal in the $\vec u_{\mathrm r}$ spin basis, the evolution acts on the two spin components with opposite phase gradients and displaces them in opposite directions:

$$
\left(c_+ v_{+z} + c_- v_{-z}\right)\otimes v_{\xi_{\mathrm{alt}}}
\;\longmapsto\;
c_+ v_{+z}\otimes v_{\xi_{\mathrm{alt}},+} + c_- v_{-z}\otimes v_{\xi_{\mathrm{alt}},-} ,
$$

with $v_{\xi_{\mathrm{alt}},\pm}$ wavepackets centred on the two deflections $\delta z_\pm$. This is the standard description of a Stern–Gerlach measurement as a **pre-measurement**: the apparatus has not yet been read, and the two components are still coherent.

### The Reduced Spin State

If the two beams are separated and only one is retained (or if the position is simply discarded), the spin state is obtained by reducing over the spatial factor. Because the two wavepackets are orthogonal, $v_{\xi_{\mathrm{alt}},+}^{\dagger}v_{\xi_{\mathrm{alt}},-} = 0$, the cross terms drop and the reduced state is

$$
\boxed{\;\tilde{Ϛ}_{\Psi,\mathrm{spin}} = |c_+|^2 \tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}) + |c_-|^2 \tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})
= \tfrac12\left(e_t + i\,r_3 \vec e_z\right)\;},
\qquad r_3 = |c_+|^2 - |c_-|^2 .
$$

In biquaternion form the transverse components of the Bloch vector are erased, $\vec s_{\Psi} = (0,0,r_3)$. This is the **decoherence** induced by the measurement, and it is exactly the loss of the coherence term identified above. The framework expresses it without a separate postulate: the two idempotents are the two outcomes, the position states that label them are orthogonal, and the cross terms in the partial trace vanish.

### The Post-Measurement State

If instead the apparatus is read and one outcome is selected — say the upper beam — the spin state is updated by the projective rule

$$
\tilde{Ϛ}_{\Psi,2} = \frac{\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})\,\tilde{Ϛ}_{\Psi}\,\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})}{2\,\mathrm{Sc}\!\left(\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})\tilde{Ϛ}_{\Psi}\right)} = \tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}),
$$

where the last equality uses $\tilde\Pi_{\mathrm{id},++}\tilde{Ϛ}_{\Psi}\tilde\Pi_{\mathrm{id},++} = p_+\tilde\Pi_{\mathrm{id},++}$ for a rank-one idempotent, with $p_+ = \langle\tilde\Pi_{\mathrm{id},++},\tilde{Ϛ}_{\Psi}\rangle_{*}/\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}\tilde{Ϛ}_{\Psi}^{*})/\mathrm{Sc}(\tilde{Ϛ}_{\Psi})$, read through the trace only at normalisation. The post-measurement state is the idempotent itself. The Stern–Gerlach apparatus is therefore a physical realisation of the projective measurement rule of the informational sector: a Hermitian observable is resolved into its idempotents, and each outcome prepares the corresponding idempotent.

## Sequential Stern–Gerlach and the Rotation of the Analyser

### Rotating the Field Direction

Turn the analysing magnet so that its field lies in the $xz$-plane at an angle $\theta$ from the $z$-axis:

$$
\vec u = \sin\theta\, \vec e_x + \cos\theta\, \vec e_z .
$$

The observable measured by the rotated analyser is $\tilde{S}_{\Psi}(\vec u) = \sum_{\imath\in\{x,y,z\}}  \vec u_{\imath}\tilde{S}_{\Psi,k} =\frac{1}{4\pi} i\vec u$, whose eigenstates are the two value projectors $\tfrac12(e_t \pm i\vec u)$:

$$
\tilde{S}_{\Psi}(\vec u)\,\tilde\Pi_{\mathrm{id},++}(\vec u) = +\frac{1}{4\pi}\,\tilde\Pi_{\mathrm{id},++}(\vec u).
,\qquad 
\tilde{S}_{\Psi}(\vec u)\,\tilde\Pi_{\mathrm{id},--}(\vec u) = -\frac{1}{4\pi}\,\tilde\Pi_{\mathrm{id},--}(\vec u).
$$

The rotation that carries the $z$-direction into $\vec u$ is the real-quaternion rotor

$$
\tilde u(\theta) = \exp\!\left(\frac{\theta}{2}\vec e_y\right) = \cos\frac{\theta}{2}\,e_t + \sin\frac{\theta}{2}\,\vec e_y \in \mathbb{B}_{H},
$$

and it acts on the observables by conjugation. Direct multiplication gives

$$
\tilde u(\theta)\,\tilde{S}_{\Psi,3}\,\tilde u(\theta)^{*}
=\frac{1}{4\pi}\,i\left(\sin\theta\, \vec e_x + \cos\theta\, \vec e_z\right)
= \tilde{S}_{\Psi}(\vec u),
$$

and correspondingly $\tilde u\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})\tilde u^{*} = \tilde\Pi_{\mathrm{id},++}(\vec u)$. So the rotation of the analyser is an $SU(2)$ rotor conjugation, and the space of analyser directions is the sphere of unit vectors $\vec u\in S^2$, which is the Bloch sphere of the idempotents.

### The $\cos^2(\theta/2)$ Law

An atom prepared spin-up along $z$ and passed through an analyser at angle $\theta$ is found spin-up along $\vec u$ with probability

$$
p_+ = \frac{\langle\tilde\Pi_{\mathrm{id},++}(\vec u),\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})\rangle_{*}}{\langle\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}),e_t\rangle_{*}}
= \frac{\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}(\vec u)\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}))}{\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}))}
= \frac{2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}(\vec u)\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}))}{2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}))}
= 2\,\mathrm{Sc}\!\left(\tilde\Pi_{\mathrm{id},++}(\vec u)\,\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})\right).
$$

Computing the product with $\vec u = \sin\theta\, \vec e_x + \cos\theta\, \vec e_z$, $\vec e_x \vec e_z = -\vec e_y$, $\vec e_z^2 = -e_t$,

$$
\tilde\Pi_{\mathrm{id},++}(\vec u)\,\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})
= \tfrac14\left(e_t + i\vec u\right)\left(e_t + i\vec e_z\right)
= \tfrac14\left[e_t + i\vec e_z + i\vec u - \vec u \vec e_z\right]
= \tfrac14\left[(1+\cos\theta)e_t + i\vec e_z + i\vec u + \sin\theta\, \vec e_y\right],
$$

whose scalar part is $\tfrac14(1+\cos\theta)$. Hence

$$
\boxed{\;p_+ = \tfrac12\left(1+\cos\theta\right) = \cos^2\frac{\theta}{2}\;},
$$

in agreement with the companion exercise *Exercise: Measuring Spin Along an Arbitrary Direction*. The result depends on the analyser direction only through $\vec u\cdot \vec e_z = \cos\theta$, which is the geometric content: the probability is a function of the angle between the preparation axis and the analysis axis, and of nothing else.

### Three Analysers and the Role of the Intermediate Measurement

The classic sequence $z$–$x$–$z$ shows the difference between a measurement and a rotation. With the middle analyser in place, the joint probability of "up" at both the first and the last stage is

$$
p(+,+) = 2\,\mathrm{Sc}\!\left(\tilde\Pi_{\mathrm{id},++}(\vec u_x)\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})\right)\cdot 2\,\mathrm{Sc}\!\left(\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})\tilde\Pi_{\mathrm{id},++}(\vec u_x)\right)
= \tfrac12\cdot\tfrac12 = \tfrac14,
$$

so the last analyser finds "up" and "down" with equal probability: the intermediate $x$-measurement has scrambled the $z$-information. If the middle analyser is removed, the sequence is a single rotation, the two $z$-stages are perfectly correlated, and the joint probability is $1$. In the algebra the difference is the insertion of the idempotent $\tilde\Pi_{\mathrm{id},++}(\vec u_x)$, which projects and destroys the coherence, versus the insertion of a rotor $\tilde u$, which does not. This is the same contrast the companion exercises draw between measurement and evolution; the Stern–Gerlach arrangement is its physical realisation.

## What the Algebra Adds and What It Does Not

**Standard physics, transcribed.** The magnetic coupling $V_{\mathrm{pot}} = -\vec\mu\cdot\vec B$, the force $F_z = \mu_z (dB/dz)$, the deflection formula, the two-spot pattern, the $\cos^2(\theta/2)$ law and the three-magnet coherence experiment are all standard. None of them depends on the biquaternion structure beyond the identification of the spin observable with a Hermitian element of $\mathbb{B}_{\Psi}$.

**What the biquaternion notation provides.**

- **A single home for the field coupling and the measurement.** The Hamiltonian, the force operator, and the observable that the apparatus reads are all elements of the same subspace $\mathbb{B}_{\Psi}$; the states are the idempotents of that subspace; and the outcome probabilities are the normalised Hermitian form. The experiment does not require an object outside the algebra, except for the centre-of-mass coordinate that carries the deflection and the mass $m$ that enters the deflection formula.
- **Space quantisation as a spectral decomposition.** The finite number of beams is the finite number of terms in the spectral decomposition of the observable, and the deflection of each beam is the corresponding eigenvalue. In the algebra this is a statement about the rank-one idempotents of $\mathbb{B}_{\Psi}$, which are automatically complete and orthogonal.
- **Decoherence as a reduction over orthogonal labels.** The loss of the transverse Bloch components is the vanishing of the cross terms between two orthogonal spatial wavepackets. The algebra makes it visible that what is destroyed is exactly the coherence term $\tfrac12 i(r_1\vec e_x+r_2\vec e_y)$, and that the surviving component is the one along the field.
- **The rotation of the apparatus is a rotor.** The analyser direction is the axis $\vec u$ of the idempotent, and the passage from one axis to another is conjugation by a unit real quaternion. The analyser's parameter space is the Bloch sphere, the same sphere on which the states live.

**What the algebra does not provide.** The deflection formula contains the mass $m$, the beam speed $v$ and the field length $L$; these are properties of the centre-of-mass motion in the material sector and of the apparatus, not of the informational sector. The framework labels the material coordinate in which the deflection is measured but does not supply the deflection itself. Similarly, the scale $\frac{1}{2\pi}$ of the observable $\tilde{S}_{\Psi,3}$ is supplied to the framework from outside; the algebra fixes the form of the observable but not the value of the quantum of action. The Stern–Gerlach experiment, like the rest of non-relativistic quantum physics in this series, is a transcription into the algebra and not a new prediction.

## Open Questions

1. **The continuous Stern–Gerlach effect.** When the field is not perfectly aligned and the beam is not perfectly collimated, the two spots acquire a small asymmetry and the measurement is weak rather than projective. Does the algebra's description of the weak-measurement limit — a partial entanglement with the position — have structural content beyond the partial trace used above?

2. **The spatial wavepacket as a material-sector object.** The deflection lives in the spatial part of $\mathbb{B}_{\Phi}$, while the spin lives in $\mathbb{B}_{\Psi}$. Is there a formulation in which the spin–position entanglement is written as an element of a single algebra, rather than as a tensor product of an informational and a material factor? The companion article *Introduction to the Biquaternion Universe* leaves the coupling between the sectors open, and the Stern–Gerlach entanglement is a concrete instance of it.

3. **The role of the field gradient in the algebra.** The coupling $\tilde H_{\Psi,\mathrm{ham}} = -\gamma B(z)\tilde{S}_{\Psi,3}$ uses the material coordinate $z$ as a parameter multiplying an informational observable. Is there an algebraic object that generates this parameter dependence, or is the gradient an external field in the strict sense?

4. **Time-of-flight and the phase.** A Stern–Gerlach interferometer recombines the two beams after they have acquired different phases. The relative phase depends on the field integral and on the trajectory. Which of these phases are geometric and which dynamical is a distinction the algebra is able to draw, since the geometric part is the holonomy of a rotor and the dynamical part is generated by the central $ie_t$; the interferometric Stern–Gerlach arrangement is a natural place to look for it.

5. **Empirical contact.** As everywhere in the series, the reformulation predicts exactly what the standard account predicts; whether the framework's additional structure implies any deviation is open. Nothing in this article changes that.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit, and reversing the pair is the only discrete freedom. Here the declared axis is the field axis of the apparatus, and the projection read is the two spots.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The Stern–Gerlach experiment passes a beam of spin-1/2 atoms through an inhomogeneous magnetic field and finds it split into two. In the biquaternion framework the magnetic coupling is the Hermitian element $\tilde H_{\Psi,\mathrm{ham}} = -\gamma B(z)\tilde{S}_{\Psi,3} \in \mathbb{B}_{\Psi}$, with $\tilde{S}_{\Psi,3} =\frac{1}{4\pi}i\vec e_z$; the force is $\tilde{F}_3 = \gamma (dB/dz)\tilde{S}_{\Psi,3}$; and the two beams are the two idempotents in the spectral decomposition

$$
\tilde{S}_{\Psi,3} =\frac{1}{4\pi}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}) -\frac{1}{4\pi}\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r}),
\qquad
\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}) = \tfrac12\left(e_t +  i\vec e_z\right).
,\qquad 
\tilde{S}_{\Psi,3} =\frac{1}{4\pi}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}) -\frac{1}{4\pi}\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r}),
\qquad
\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r}) = \tfrac12\left(e_t -  i\vec e_z\right).
$$

The deflection of each beam is the corresponding eigenvalue, $\pm\frac{\gamma\,B\,L^{2}}{8\pi \,m\,z\,v^{2}}$, so the number of beams and their separation are the spectral data of a Hermitian element of the informational sector. For an incident state $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t+i\vec s_{\Psi})$ the intensities are the plain-form readings $p_\pm = \tfrac12(1\pm r_3)$, and the two intensities sum to one.

The apparatus entangles the spin with the centre-of-mass coordinate, which lives in the material sector. When the position factor is reduced over, the orthogonal spatial wavepackets erase the cross terms and the reduced spin state is $\tfrac12(e_t + ir_3\vec e_z)$: the transverse Bloch components are lost, and only the component along the field survives. The coherence that is destroyed is the term $\tfrac12 i(r_1\vec e_x + r_2\vec e_y)$; the biquaternion form of the measurement shows this without an additional decoherence postulate.

A rotated analyser measures $\tilde{S}_{\Psi}(\vec u) =\frac{1}{4\pi}i\vec u$ for $\vec u = \sin\theta\,\vec e_x + \cos\theta\,\vec e_z$, and the rotation from the $z$-axis to $\vec u$ is the real-quaternion rotor $\tilde u(\theta) = \exp(\theta \vec e_y/2)$ acting by conjugation, $\tilde u\tilde{S}_{\Psi,3}\tilde u^{*} = \tilde{S}_{\Psi}(\vec u)$. The single-beam probability is $\cos^2(\theta/2)$, and the intermediate measurement in the $z$–$x$–$z$ sequence destroys the coherence and reduces the joint probability to $1/4$, whereas a rotation without an intermediate measurement leaves it at $1$. The experiment is a physical realisation of the two primitive operations of the algebraic formalism: projective measurement onto an idempotent, and reversible evolution by a rotor.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Scalar imaginary, central, $i^2 = -1$ |
| $\mathbb{B}_{\Psi}$ | Hermitian (informational) subspace: observables, states, Hamiltonians |
| $\mathbb{B}_{\Phi}$ | Anti-Hermitian (material) subspace: the centre-of-mass coordinate |
| $\mathbb{B}_{H}$ | Real-quaternion subspace; home of the rotation rotors |
| $\tilde{S}_{\Psi,k} =\frac{1}{4\pi}i\vec e_{\imath}$ | Spin observable along $\vec e_{\imath}$ |
| $\tilde H_{\Psi,\mathrm{ham}} = -\gamma B(z)\tilde{S}_{\Psi,3}$ | Magnetic Hamiltonian in the field $\vec B = B\vec u_{\mathrm r}$ |
| $\tilde{F}_3 = \gamma (dB/dz)\tilde{S}_{\Psi,3}$ | Stern–Gerlach force operator |
| $\tilde\Pi_{\mathrm{id},++}(\vec u) = \tfrac12(e_t + i\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u) = \tfrac12(e_t - i\vec u)$ | Pure-state idempotent |
| $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t + i\vec s_{\Psi})$ | General (mixed) spin state; $\vec s_{\Psi}$ the Bloch vector |
| $p_+ = 2\langle\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}),\tilde{Ϛ}_{\Psi}\rangle_{*} = \tfrac12(1+ r_3),\quad p_- = 2\langle\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r}),\tilde{Ϛ}_{\Psi}\rangle_{*} = \tfrac12(1- r_3)$ | Beam intensities (Born rule) |
|| $2\langle\tilde Q_{\mathrm{id}},\tilde H_\Psi\rangle_{*} = 2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde H_\Psi^{*})$ | Born weight |
 $\vec u = \sin\theta\,\vec e_x + \cos\theta\,\vec e_z$ | Rotated analyser direction |
| $\tilde u(\theta) = \exp(\tfrac{\theta}{2}\vec e_y)$ | Rotor carrying $\vec u_{\mathrm r}$ to $\vec u$ |
| $\delta z_\pm = \pm\frac{\gamma\,B\,L^{2}}{8\pi \,m\,z\,v^{2}}$ | Deflections of the two beams |
| $\cos^2(\theta/2)$ | Probability of "up" at the rotated analyser |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- W. Gerlach and O. Stern, "Der experimentelle Nachweis der Richtungsquantelung im Magnetfeld," *Zeitschrift für Physik* **9** (1922) 349–352, for the original experiment.
- W. Gerlach and O. Stern, "Das magnetische Moment des Silberatoms," *Zeitschrift für Physik* **9** (1922) 353–355, for the magnetic moment determination.
- D. Bohm, *Quantum Theory* (Prentice-Hall, 1951), for the wave-packet treatment of the Stern–Gerlach measurement and its criticism of the naive trajectory picture.
- J. J. Sakurai and Jim Napolitano, *Modern Quantum Mechanics* (Pearson, 2017), for the standard treatment of spin-1/2, the Stern–Gerlach experiment, and successive measurements.
- M. O. Scully, B.-G. Englert, and H. Walther, "Quantum optical tests of complementarity," *Nature* **351** (1991) 111–116, for the which-path and coherence experiments with rotated analysers.
- Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for the Bloch sphere, projective measurement, and the partial trace.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for idempotents and the spin-1/2 representation.
