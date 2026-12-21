# __The Stern–Gerlach Experiment in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-stern-gerlach-experiment-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Stern–Gerlach two-spot pattern is the spectral decomposition of a single Hermitian element: in the algebra the magnetic Hamiltonian, the force operator and the measured observable are all $\tilde S_{\Psi,3}=\frac{1}{4\pi}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})-\frac{1}{4\pi}\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})$ in $\mathbb B_\Psi$, so the number of beams is the number of rank-one idempotents in that decomposition, the intensities are the Born pair $\frac12(1\pm r_3)$, and the measurement erases precisely the transverse coherence term $\frac12 i(r_1\vec e_x+r_2\vec e_y)$.

**Symbols:** $\vec\mu=\gamma\vec S$ the magnetic moment; $\gamma$ the gyromagnetic ratio; $\vec B=B(r_z)\vec u_{\mathrm r}$ the field with gradient $dB/dz$, the field supplying the axis so $\vec u_{\mathrm r}=\vec e_z$; $V_{\mathrm{pot}}=-\vec\mu\cdot\vec B$; $F_z=\gamma(dB/dz)S_z$ the force; $v$ the beam speed, $L$ the field length, $m$ the mass, $\delta z$ the deflection; $\tilde S_{\Psi,3}=\frac{1}{4\pi}i\vec e_z$; $\tilde\Pi_{\mathrm{id},++}(\vec u)=\frac12(e_t+ i\vec u),\quad \tilde\Pi_{\mathrm{id},--}(\vec u)=\frac12(e_t- i\vec u)$; $\tilde\varpi_\Psi=\frac12(e_t+i\vec s_\Psi)$ the state with Bloch vector $\vec s_\Psi$ and $r_3$ its $z$ component; $\tilde u(\theta)=\cos\frac{\theta}{2}e_t+\sin\frac{\theta}{2}\vec e_y$ the rotor; $\operatorname{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. The standard account: force, deflection and two spots

For $\vec B=B(r_z)\vec u_{\mathrm r}$ the potential is $V_{\mathrm{pot}}=-\gamma\vec S\cdot\vec B$ and the force is $F_z=-\partial V_{\mathrm{pot}}/\partial r_z=\gamma(dB/dz)S_z$; a longitudinal gradient must be accompanied by transverse components, since $\vec\nabla_\Phi\cdot\vec B=0$ forbids it alone. The force is an operator with eigenvalues $\pm\frac{1}{4\pi}\gamma(dB/dz)$, so a beam in an $S_z$ eigenstate is deflected by a definite amount: crossing a region of length $L$ at speed $v$ in time $r'_t=L/v$, $\delta z=\frac12a{r'_t}^{2}=\frac{\gamma(dB/dz)S_zL^{2}}{2mv^{2}}$. With $S_z=\pm\frac{1}{4\pi}$ the displacements are $\delta z_\pm=\pm\frac{\gamma BL^{2}}{8\pi mzv^{2}}$, so the two beams are separated by $\frac{\gamma BL^{2}}{4\pi mzv^{2}}$; a classical moment of arbitrary orientation would give a continuous band, and the two discrete spots are the evidence of quantisation. The force formula is classical in form; only the spectrum of $S_z$ is quantum, and the separation is proportional to $\frac{1}{2\pi}$.

### 2. Coupling in the informational sector, and the spectral decomposition

The Hamiltonian is $\tilde H_{\Psi,\mathrm{ham}}=-\gamma B(z)\tilde S_{\Psi,3}=-\frac{\gamma Bz}{4\pi}i\vec e_z\in\mathbb B_\Psi$, and the force operator is $\tilde F_3=-\partial\tilde H_{\Psi,\mathrm{ham}}/\partial r_z=\frac{\gamma B}{4\pi z}i\vec e_z$ — both Hermitian elements of the same subspace, so the field couples to the informational sector, not the material one. $\tilde F_3$ inherits the decomposition $\frac{\gamma B}{4\pi z}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})-\frac{\gamma B}{4\pi z}\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})$, each eigenspace one-dimensional, so each atom emerges in one of two beams: the number of beams is the number of terms in the spectral decomposition. Verification is direct: $\tilde S_{\Psi,3}\tilde\Pi_{\mathrm{id},++}=\frac{1}{8\pi}(i\vec e_z-\vec e_z^{2})=\frac{1}{8\pi}(i\vec e_z+e_t)=\frac{1}{4\pi}\tilde\Pi_{\mathrm{id},++}$, and with $\vec e_z\to-\vec e_z$ the eigenvalue $-\frac{1}{4\pi}$ follows.

### 3. The intensities, and why the resolution is not a mixture

For an incident state $\tilde\varpi_\Psi=\frac12(e_t+i\vec s_\Psi)$ with $\lvert\vec s_\Psi\rvert\le1$, the probabilities are $p_+=\langle\tilde\Pi_{\mathrm{id},++},\tilde\varpi_\Psi\rangle_*/\langle\tilde\varpi_\Psi,e_t\rangle_*=\frac12(1+ r_3),\quad p_-=\langle\tilde\Pi_{\mathrm{id},--},\tilde\varpi_\Psi\rangle_*/\langle\tilde\varpi_\Psi,e_t\rangle_*=\frac12(1- r_3)$, since $\tilde\Pi_{\mathrm{id},++}\tilde\varpi_\Psi,\quad \tilde\Pi_{\mathrm{id},--}\tilde\varpi_\Psi$ has scalar part $\frac14(1\pm r_3)$ using $\operatorname{Sc}(\vec e_z\vec s_\Psi)=-r_3$. Writing $\tilde\varpi_\Psi=p_+\tilde\Pi_{\mathrm{id},++}+p_-\tilde\Pi_{\mathrm{id},--}$ holds if and only if $r_1=r_2=0$: otherwise the right side is only the diagonal part, and the difference $\tilde\varpi_\Psi-[p_+\tilde\Pi_{\mathrm{id},++}+p_-\tilde\Pi_{\mathrm{id},--}]=\frac12 i(r_1\vec e_x+r_2\vec e_y)$ is the coherence. The decomposition is of the probabilities, not of the state; the apparatus separates the diagonal components into two beams and makes no further use of the coherence.

### 4. Entanglement, decoherence, and the update

The full state is spin correlated with the centre-of-mass coordinate: $(c_+\lvert+z\rangle+c_-\lvert-z\rangle)\otimes\lvert\xi_{\mathrm{alt}}\rangle\mapsto c_+\lvert+z\rangle\otimes\lvert\xi_{\mathrm{alt},+}\rangle+c_-\lvert-z\rangle\otimes\lvert\xi_{\mathrm{alt},-}\rangle$, a pre-measurement with the components still coherent. Reducing over orthogonal wavepackets, $\langle\xi_{\mathrm{alt},+}\lvert\xi_{\mathrm{alt},-}\rangle=0$, gives $\tilde\varpi_{\Psi,\mathrm{spin}}=\lvert c_+\rvert^{2}\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})+\lvert c_-\rvert^{2}\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})=\frac12(e_t+ir_3\vec e_z)$ with $r_3=\lvert c_+\rvert^{2}-\lvert c_-\rvert^{2}$: the transverse Bloch components are erased, which is exactly the loss of the coherence term. If instead one outcome is selected, $\tilde\varpi_{\Psi,2}=\tilde\Pi_{\mathrm{id},++}\tilde\varpi_\Psi\tilde\Pi_{\mathrm{id},++}/(2\operatorname{Sc}(\tilde\Pi_{\mathrm{id},++}\tilde\varpi_\Psi))=\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})$, the projective update.

### 5. Rotating the analyser: the cosine law and the three-magnet sequence

For an analyser at $\vec u=\sin\theta\vec e_x+\cos\theta\vec e_z$ the measured observable is $\frac{1}{4\pi}i\vec u$ with eigen-idempotents $\frac12(e_t\pm i\vec u)$, reached by the rotor $\tilde u(\theta)=\exp(\frac{\theta}{2}\vec e_y)$ acting by conjugation, $\tilde u\tilde S_{\Psi,3}\tilde u^{*}=\frac{1}{4\pi}i(\sin\theta\vec e_x+\cos\theta\vec e_z)$ and $\tilde u\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})\tilde u^{*}=\tilde\Pi_{\mathrm{id},++}(\vec u)$. An atom prepared up along $z$ is found up along $\vec u$ with $p_+=2\operatorname{Sc}(\tilde\Pi_{\mathrm{id},++}(\vec u)\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}))=\frac14(1+\cos\theta)$ doubled, i.e. $\frac12(1+\cos\theta)=\cos^{2}\frac{\theta}{2}$, depending on the direction only through $\vec u\cdot\vec e_z=\cos\theta$. For the $z$–$x$–$z$ sequence with the middle analyser present, $p(+,+)=\frac12\cdot\frac12=\frac14$, so the last analyser finds up and down equally: the intermediate measurement has scrambled the $z$-information, whereas without it the sequence is a single rotation and the two $z$ stages are perfectly correlated. Not claimed: the deflection formula contains $m$, $v$ and $L$ — properties of the centre-of-mass motion and the apparatus, not of the informational sector; and the reformulation predicts exactly what the standard account predicts.

## Five-Sentence Summary

1. The force $F_z=\gamma(dB/dz)S_z$ is an operator, giving displacements $\pm\frac{\gamma BL^{2}}{8\pi mzv^{2}}$ and two separated beams.
2. The Hamiltonian, force operator and measured observable are all Hermitian elements of $\mathbb B_\Psi$, and the spin observable decomposes into two rank-one idempotents.
3. The intensities are $p_\pm=\frac12(1\pm r_3)$, and the decomposition is of probabilities, not of the state, the remainder being the coherence term.
4. Entanglement with the position and reduction over orthogonal wavepackets erases the transverse Bloch components, leaving $\frac12(e_t+ir_3\vec e_z)$.
5. A rotated analyser, reached by rotor conjugation, gives the $\cos^{2}(\theta/2)$ law, and the $z$–$x$–$z$ sequence gives $\frac14$.

## One-Sentence Version

The Stern–Gerlach apparatus reads one algebraic spectral decomposition: two rank-one idempotents give two beams, their Born weights give the intensities, and the measurement destroys the coherence between them.

## What This Simplification Omits

- The introduction's advance list; the open questions; the detailed does/does-not inventory; the notation table and further reading.

Kept: the claim; the symbol list; the force and deflection with both formulas; the coupling and spectral decomposition; the intensities and non-mixture caveat; the decoherence and update rules; and the rotor, cosine law and three-magnet result with the external-data caveat.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
