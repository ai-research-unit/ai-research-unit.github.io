# __The Nilpotent Pair: One Mode, Two Rungs and the Cap__

----> <a href="../articles_physics_simplified/the-nilpotent-pair-one-mode-two-rungs-and-the-cap_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** Once the axis is completed by an ordered transverse pair, the two nilpotents $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ are named (article A1). What do they do on a carrier, and what do they refuse to do?

**The answer.** On one carrier they are a **two-rung ladder with a cap**. Acting on the vacuum $v_0$ of the carrier they raise it to $v_1$ and lower it back; acting on the wrong end they annihilate. **The ladder has two rungs because the nilpotents are nilpotent**: the algebra gives one mode and stops.

## 1. The Ladder

**On a carrier.** Take the carrier $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ and the two elements $v_0:=\tilde\Pi_{\mathrm{id},++}$ (the vacuum, the projector itself) and $v_1:=\vec\Pi_{\mathrm{nil},-+}$ (the one-particle vector). Then
$$
\vec\Pi_{\mathrm{nil},-+}v_0=v_1,\qquad \vec\Pi_{\mathrm{nil},+-}v_1=v_0,
$$
and the two ends are annihilated:
$$
\vec\Pi_{\mathrm{nil},+-}v_0=0,\qquad \vec\Pi_{\mathrm{nil},-+}v_1=0.
$$
**The two nilpotents are raising and lowering on a carrier of length two.** The identities follow from the four relations of the carrier (article A3): right multiplication by the idempotent is the identity, and the square of each nilpotent is zero.

**The anticommutator.** $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$: the sum of the two pairings is the identity. The two orders of composition are the two pairings: $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ takes $v_1$ back to $v_0$, and $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$ is the composition in the other order, an element of the other corner. **The ladder is a single mode.**

## 2. The Cap Is the Nilpotence

**Why the ladder stops.** $\vec\Pi_{\mathrm{nil},-+}^2=0$ and $\vec\Pi_{\mathrm{nil},+-}^2=0$: there is no second application. A bosonic ladder would need $[a,a^{\dagger}]=e_t$ with $a$ not nilpotent; the two nilpotents here satisfy the anticommutator $\{a,a^{\dagger}\}=e_t$ and $a^2=0$ — the fermionic pair — so the ladder stops after one rung. **The cap at one particle is the nilpotence**: the carrier has complex dimension two, so it is a qubit, one mode, two rungs.

**What one mode is.** One mode is one qubit: $n$ modes are $n$ carriers, and the multimode Fock space needs the tensor product of $n$ contexts (article A10). The algebra does not build a second mode inside one carrier, and it does not build a continuum of modes.

## 3. The Orientation Bit and the Ladder

**The exchange.** The reversal $\vec u_{\mathrm r2}\mapsto-\vec u_{\mathrm r2}$ keeps the two projectors and exchanges the two nilpotents (article A7). On the ladder this is the exchange of the raising and lowering operators while the two rungs (the projectors) stay fixed: the same algebra read in the reflected orientation. **The one discrete datum of the completion is the exchange of the rungs.**

**The scope of the ladder.** It supplies the one-mode ladder and its cap. The multimode Fock space is the tensor product of contexts, developed in the Fock-space articles; this article states the one-mode cap.

## 4. What This Article Does Not Claim

It does not claim that the two nilpotents generate a bosonic algebra, a second mode, or a Fock space on their own. It does not claim an occupation-number operator beyond the rung projector. It does not claim that the ladder selects an outcome or supplies a time.

## Summary

- On one carrier the two nilpotents act as raising and lowering on two rungs: $\vec\Pi_{\mathrm{nil},-+}v_0=v_1$, $\vec\Pi_{\mathrm{nil},+-}v_1=v_0$, annihilating both ends.
- The anticommutator is the identity, $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$, and each nilpotent squares to zero: the ladder is fermionic and has a cap at one particle.
- One mode is one qubit: a carrier has complex dimension two, so the ladder has two rungs.
- The orientation bit of the completion keeps the rungs (the projectors) and exchanges the two nilpotents (raising and lowering).
- One carrier holds one mode; the multimode Fock space is the tensor product of contexts.

## Summary of Notation

| symbol | meaning |
|---|---|
| $v_0=\tilde\Pi_{\mathrm{id},++}$ | the vacuum rung on $S_+$ |
| $v_1=\vec\Pi_{\mathrm{nil},-+}$ | the one-particle rung |
| $\vec\Pi_{\mathrm{nil},-+}$, $\vec\Pi_{\mathrm{nil},+-}$ | raising and lowering |
| $\tilde\Pi_{\mathrm{id},\pm\pm}$ | the projectors onto empty and filled |

## Further Reading

- [The Particular Spatial Direction: From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences](../articles_maths/the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html)
- [The Duo-Complex Carrier: A Spinor Space and Its Algebra](the-duo-complex-carrier-a-spinor-space-and-its-algebra.html)
- [The Orientation Bit: The One Discrete Datum of the Frame](the-orientation-bit-the-one-discrete-datum-of-a-frame.html)
- [The Fock Space of Electrodynamics: Two Statistics and Two Transverse Polarizations](the-fock-space-of-electrodynamics-two-statistics-and-two-transverse-polarisations.html)
- [The Nilpotent Pair and the Orientation Bit](../articles_maths/the-nilpotent-pair-and-the-orientation-bit.html), the algebraic counterpart.
