# __The Peirce Coordinates of a State: The Record on the Diagonal and the Coherence Off It (simplified)__

----> <a href="../articles_physics/the-peirce-coordinates-of-a-state-the-record-on-the-diagonal-and-the-coherence-off-it.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In the Peirce basis of a chosen axis, a Hermitian state has four complex coordinates. The two diagonal ones are real and equal to the Born weights; the two off-diagonal ones are a conjugate pair and are the coherence. The declared context is the **diagonal Peirce part** of a chosen basis, and the dephasing channel is the projection onto it.

**Symbols:** $Q_{\varsigma\varsigma'}$ the Peirce coordinates; $p_+=Q_{++}$, $p_-=Q_{--}$; $\Xi_{\vec u}$ the dephasing channel; $\tilde\Pi_\pm=\tilde\Pi_{\mathrm{id},\pm\pm}(\vec u_{\mathrm r})$.

## The Load-Bearing Ideas

### 1. Four coordinates: two record, two coherence

For a Hermitian state, conjugation preserves the two diagonal corners, exchanges the two mixed ones, and gives $Q_{++},Q_{--}\in\mathbb{R}$ and $Q_{-+}=\overline{Q_{+-}}$. The diagonal pair is the Born weight: $Q_{++}=p_+=2\,\mathrm{Sc}(\tilde\Pi_+\tilde\varpi)$, $Q_{--}=p_-$, $p_++p_-=1$. For the state $\tfrac12(e_t+i\vec s_\Psi)$, $Q_{++}=\tfrac12(1+\vec s_\Psi\cdot\vec u)$, $Q_{--}=\tfrac12(1-\vec s_\Psi\cdot\vec u)$ and $\lvert Q_{+-}\rvert$ is half the transverse radius. The off-diagonal pair is the coherence: its modulus is half the transverse radius of the Bloch vector and its phase the azimuth in the plane orthogonal to the axis.

### 2. The dephasing channel is the diagonal projection

$\Xi_{\vec u}(\tilde\varpi)=\tilde\Pi_+\tilde\varpi\tilde\Pi_++\tilde\Pi_-\tilde\varpi\tilde\Pi_-$ keeps the two diagonal coordinates and sets the off-diagonal pair to zero. Its image is the diagonal copy $\mathbb{A}_{\vec u}\cong\mathbb{B}_{\mathrm{red}}$: **the declared context is the diagonal Peirce part of a chosen basis.** The coherence is the off-diagonal block; its product with the conjugate block lands back on the diagonal (the Morita glue).

### 3. The conditional update

The conditional update onto $+$ sends the state to the vertex $\tilde\Pi_+$: $Q_{++}=1$ and the other three coordinates zero. The non-selective average keeps $(p_+,p_-)$ and zeros the coherence. The algebra carries the channel, the two updates and their average; the outcome index labels the conditional update.

### 4. Complementarity

Two non-parallel axes give non-commuting Peirce bases: the coordinates of one are linear combinations of the other's, coherence mixing with probability. The diagonal of one basis is the coherence of another; no state is diagonal in two non-parallel bases.

## What This Simplification Preserves

- The four coordinates and which are record and which are coherence.
- The dephasing channel as the diagonal projection and the declared context as the diagonal Peirce part.
- The conditional update and the absence of an outcome index.
- Complementarity as non-commutativity of two bases.

## What This Simplification Omits

- The article's full discussion of the Morita reading of the off-diagonal block, its *What This Article Does Not Claim* section and its Further Reading.

## Further Reading

- [The Classical Domain as a Declared Context: A Dictionary for Copenhagen's Formal Skeleton](the-classical-domain-as-a-declared-context-a-dictionary-for-copenhagens-formal-skeleton_simplified.html)
- [Decoherence as Idempotent Projection](decoherence-as-idempotent-projection_simplified.html)
- [States, Observables and the Born Weight](states-observables-and-the-born-weight_simplified.html)
