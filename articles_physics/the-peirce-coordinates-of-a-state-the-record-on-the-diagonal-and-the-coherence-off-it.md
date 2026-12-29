# __The Peirce Coordinates of a State: The Record on the Diagonal and the Coherence Off It__

----> <a href="../articles_physics_simplified/the-peirce-coordinates-of-a-state-the-record-on-the-diagonal-and-the-coherence-off-it_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Given a chosen axis and the Peirce basis it generates, a Hermitian state $\tilde\varpi\in\mathbb{B}_\Psi$ has four complex coordinates $Q_{\varsigma\varsigma'}$ in the Peirce corners. Which of them is the record, which is the coherence, and which part of the state is the declared context?

**The answer.** On a Hermitian state the two diagonal coordinates are real and equal to the Born weights; the two off-diagonal coordinates are a complex-conjugate pair and are the coherence. **The declared context is the diagonal Peirce part of a chosen basis** — the copy of the reduced biquaternion algebra — and the dephasing channel is the projection onto it. The off-diagonal part is the quantal coherence; the Morita glue maps it back to the diagonal.

## 1. The Four Coordinates

**Read in the Peirce basis.** For an axis $\vec u_{\mathrm r}$ and its two projectors $\tilde\Pi_\pm:=\tilde\Pi_{\mathrm{id},\pm\pm}(\vec u_{\mathrm r})$, every element has a unique Peirce expansion
$$
\tilde\varpi=\sum_{\varsigma,\varsigma'\in\{+,-\}}Q_{\varsigma\varsigma'}\,\tilde\Pi_{\mathrm{id},\varsigma\varsigma'},\qquad Q_{\varsigma\varsigma'}\in\mathbb{C},
$$
with the four Peirce corners of article A1. For a Hermitian state ($\tilde\varpi=\tilde\varpi^{*}$, $\tilde\varpi\ge0$, $2\,\mathrm{Sc}\,\tilde\varpi=1$) the conjugation preserves the two diagonal corners, exchanges the two mixed ones, and gives
$$
Q_{++},Q_{--}\in\mathbb{R},\qquad Q_{-+}=\overline{Q_{+-}}.
$$
So the state's four Peirce coordinates involve three independent real parameters: the two diagonal probabilities (summing to one) and one complex off-diagonal number. **The two diagonal coordinates are the record; the two real components of the off-diagonal are the coherence.**

**The diagonal is the Born weight.** $Q_{++}=p_+=2\,\mathrm{Sc}(\tilde\Pi_+\tilde\varpi)$, $Q_{--}=p_-=2\,\mathrm{Sc}(\tilde\Pi_-\tilde\varpi)$, with $p_++p_-=1$. The diagonal pair $(p_+,p_-)$ is the Born weight, already stated in the dictionary and in [States, Observables and the Born Weight](states-observables-and-the-born-weight.html); this article does not re-derive it, it reads it as the diagonal Peirce part.

**The off-diagonal is the coherence.** $Q_{+-}$ is a complex combination of the two transverse components of the Bloch vector: its modulus is half the transverse radius and its phase is the azimuth in the plane orthogonal to $\vec u$. It is the part that a dephasing channel deletes. Under the Morita description (article A4) it is an element of the off-diagonal block, and its product with the conjugate block lands back on the diagonal: $Q_{+-}Q_{-+}$ is a diagonal contribution to the product. **The coherence is not a separate classical object; it is the block that the product ties to the record.**

**In coordinates.** For the general state $\tilde\varpi=\tfrac12(e_t+i\vec s_\Psi)$ with Bloch vector $\vec s_\Psi$,
$$
Q_{++}=\tfrac12\bigl(1+\vec s_\Psi\cdot\vec u\bigr),\qquad
Q_{--}=\tfrac12\bigl(1-\vec s_\Psi\cdot\vec u\bigr),\qquad
\lvert Q_{+-}\rvert=\tfrac12\sqrt{\lvert\vec s_\Psi\rvert^2-(\vec s_\Psi\cdot\vec u)^2}.
$$
The diagonal is the projection of the Bloch vector on the axis; the modulus of the coherence is half the transverse radius; the phase of $Q_{+-}$ is the azimuth in the oriented transverse plane of article A1, so it changes sign with the orientation bit (article A7). The map $\vec s_\Psi\mapsto(p_+,p_-)$ forgets the transverse radius and the azimuth.

## 2. The Dephasing Channel Is the Diagonal Projection

**The projection.** The dephasing channel
$$
\Xi_{\vec u}(\tilde\varpi)=\tilde\Pi_+\tilde\varpi\tilde\Pi_++\tilde\Pi_-\tilde\varpi\tilde\Pi_-
$$
keeps $Q_{++},Q_{--}$ and sets $Q_{+-}=Q_{-+}=0$. It is the projection onto the diagonal Peirce part of the state — the Peirce corner $A_{++}\oplus A_{--}$ — and its image is the copy of the reduced biquaternion algebra in the state space. **The declared context is the diagonal Peirce part of a chosen basis.** The dephasing is not a physical process with a time parameter here; it is the conditional expectation of the finite algebra ([Decoherence as Idempotent Projection](decoherence-as-idempotent-projection.html)).

**The diagonal copy.** With the diagonal coordinates only, the state is $p_+\tilde\Pi_++p_-\tilde\Pi_-$, an element of the diagonal copy $\mathbb{A}_{\vec u}\cong\mathbb{B}_{\mathrm{red}}$ (article A2). The reduced layer supplies the two Peirce coordinates $(p_+,p_-)$ and the definite form; it does not supply the off-diagonal coherence, which is what the general state has and the declared context does not.

## 3. What the Conditional Update Does to the Coordinates

**The update.** For the outcome $+$, $\tilde\varpi\mapsto\tilde\Pi_+\tilde\varpi\tilde\Pi_+/(2\,\mathrm{Sc}(\tilde\Pi_+\tilde\varpi))$. In the Peirce coordinates the update sets $Q_{++}=1$, $Q_{--}=0$, and $Q_{+-}=Q_{-+}=0$: the conditional state is the vertex $\tilde\Pi_+$, all four coordinates fixed. The non-selective average keeps $(p_+,p_-)$ and sets the coherence to zero.

**What the coordinates carry.** The algebra holds the channel, the two updates and their average. The coordinates show what each outcome would do; the outcome index $\pm$ labels the conditional update.

## 4. Complementarity in Coordinates

For two non-parallel axes $\vec u,\vec v$ the bases do not commute: the four coordinates in the $\vec v$-basis are linear combinations of the four in the $\vec u$-basis, with the off-diagonal coherence mixing the diagonal probabilities. **Complementarity is the non-commutativity of two coordinate systems**: a state cannot have its coherence zero in both non-parallel bases. The diagonal of one basis is the coherence of another; the algebra says so by the change of Peirce basis.

## 5. What This Article Does Not Claim

It does not claim that a measurement selects the diagonal coordinate. It does not call the diagonal the "classical world": it is the diagonal Peirce part of a chosen basis. It does not re-derive the Born weight. It does not claim that the coherence is lost by a dynamics: the dephasing is the channel; the dynamics is imported.

## Summary

- A Hermitian state has four Peirce coordinates: two real diagonal Born weights and one complex-conjugate off-diagonal pair, the coherence.
- The diagonal Peirce part is the declared context — the copy of the reduced biquaternion algebra; the dephasing channel is the projection onto it.
- The off-diagonal block is the quantal coherence; the Morita glue maps its product back to the diagonal.
- The conditional update sends the state to a vertex and sets the other three coordinates to zero; the non-selective average zeros the coherence. The algebra carries the channel and the conditional updates; the index labels the update.
- Complementarity is the non-commutativity of two Peirce bases: the diagonal of one is the coherence of another.

## Summary of Notation

| symbol | meaning |
|---|---|
| $Q_{\varsigma\varsigma'}$ | the four Peirce coordinates of an element |
| $Q_{++}=p_+$, $Q_{--}=p_-$ | the diagonal real Born weights |
| $Q_{+-}$, $Q_{-+}=\overline{Q_{+-}}$ | the off-diagonal coherence pair |
| $\Xi_{\vec u}$ | the dephasing channel, projection onto the diagonal Peirce part |
| $\tilde\Pi_\pm$ | the projectors $\tilde\Pi_{\mathrm{id},\pm\pm}(\vec u_{\mathrm r})$ |

## Further Reading

- [The Classical Domain as a Declared Context: A Dictionary for Copenhagen's Formal Skeleton](the-classical-domain-as-a-declared-context-a-dictionary-for-copenhagens-formal-skeleton.html)
- [The Peirce Basis of the Biquaternion Algebra](../articles_maths/the-peirce-basis-of-the-biquaternion-algebra.html)
- [Decoherence as Idempotent Projection](decoherence-as-idempotent-projection.html)
- [The Switch and the Corners: How Multiplication by $i$ Meets a Peirce Basis](the-switch-and-the-corners-multiplication-by-i-and-the-peirce-basis.html)
- [States, Observables and the Born Weight](states-observables-and-the-born-weight.html)
- [States and the Born Weight on a Declared Context](../articles_maths/states-and-the-born-weight-on-a-declared-context.html) and [The Diagonal Projection of a State: Dephasing as Conditional Expectation](../articles_maths/the-diagonal-projection-of-a-state-dephasing-as-conditional-expectation.html), the algebraic counterparts.
