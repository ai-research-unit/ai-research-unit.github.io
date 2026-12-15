# __Crossing: One Amplitude, Four Processes and the Continuation That Relates Them (simplified)__

----> <a href="../articles_physics/crossing-one-amplitude-four-processes-and-the-continuation-that-relates-them.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** One amplitude is one analytic function of the Mandelstam variables $s,t,u$; the antiparticle is the mode expansion's negative-energy leg; and crossing is the continuation that moves a leg from the initial to the final state, reversing its momentum. The corpus's three scattering articles are therefore not three functions: they are one object in three regions — Møller and Bhabha differing by $s\leftrightarrow u$, Compton crossing to pair annihilation — so the section holds **two amplitudes and four processes**.

## The Load-Bearing Ideas

### 1. Three variables, so that the symmetry is a permutation

$$
s=(p_1+p_2)^2,\qquad t=(p_1-p_3)^2,\qquad u=(p_1-p_4)^2,\qquad s+t+u=\sum_i m_i^2 .
$$

Two invariants suffice for $2\to2$, and three are used because with two the relabelling of the legs is invisible and with three it is a permutation group — and crossing is a member of that group. The three cannot all be positive; each process's kinematics picks a region, and **the regions are disjoint, which is what makes them boundaries of one function** rather than three answers.

### 2. The antiparticle is the negative-energy leg

The mode expansion has two halves and the second half is the conjugate carrier. An external leg is one mode with four combinations of energy sign and leg direction, so moving a particle to the outgoing side and calling it an antiparticle is a **relabelling with a reversed four-momentum** — nothing else about the leg changes. [Møller](../articles_physics/the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html) identifies the operation with the charge-conjugation real structure $\mathcal C$ on $S\oplus\bar S$: the analytic continuation is "the momentum-space face of the same relabelling". That is the algebra's whole share; the analyticity is the amplitude's, not the module's.

Caution: this is a statement about external, asymptotic legs. An internal line's momentum runs over both signs and the propagator's prescription — not the mode expansion — decides what it means.

### 3. Four processes, two amplitudes

| process | channels |
|---|---|
| $e_{-}e_{-}\to e_{-}e_{-}$ (Møller) | $t$, $u$ |
| $e_{+}e_{-}\to e_{+}e_{-}$ (Bhabha) | $s$, $t$ |
| $e_{-}\gamma\to e_{-}\gamma$ (Compton) | $s$, $u$ |
| $\gamma\gamma\to e_{+}e_{-}$ (annihilation) | the same function as Compton, crossed |

In the massless limit the spin-averaged squares differ by $s\leftrightarrow u$:
$$
\overline{\lvert\mathcal M\rvert^2}_{\text{Møller}}=\frac{s^2+u^2}{t^2}+\frac{s^2+t^2}{u^2}+\frac{2s^2}{tu},
\qquad
\overline{\lvert\mathcal M\rvert^2}_{\text{Bhabha}}=\frac{s^2+u^2}{t^2}+\frac{t^2+u^2}{s^2}+\frac{2u^2}{st},
$$
and the corpus's own check is exact: at $(4,-1,-3)$ both brackets give $25+\frac{10}{16}-\frac{18}{4}=\frac{169}{8}$, the Bhabha one directly and the Møller one at the permuted triple $(-3,-1,4)$. **A coincidence of formulas would not satisfy an identity term by term**: the corpus has already demonstrated crossing and described it as arithmetic.

Crossing relates each pair and not the two pairs: two amplitudes, each in two channels.

### 4. What crossing does not say

- **Not that a second process exists** — only that one amplitude continues.
- **It fails for a channel truncation**: a one-channel approximation is not a function of $(s,t,u)$ and its "crossed partner" is a different approximation.
- **It fails for a non-analytic regulator**: a sharp cutoff breaks Lorentz invariance, and crossing is a Lorentz-invariance statement.
- **It fails across a bound state**: the residue is a function of quantum numbers, not of the invariants.
- **It does not make cross sections equal**: flux, phase space and spin averaging differ between regions, so four cross sections follow from one matrix element.

### 5. The sheet is the dynamics

The amplitude has cuts where a channel goes on shell, and the physical value is a boundary value. Which side is fixed by the $i\epsilon$ — the one element that [The Feynman Propagator](../articles_physics/the-feynman-propagator-in-biquaternionic-form.html) and [The S-Matrix](../articles_physics/the-s-matrix-in-biquaternionic-form.html) show the algebra *names* and does not *choose*. Crossing inherits that gap, and it shows most sharply here because crossing's entire content is analytic. The unity of the amplitude is the unity of the prescription: the same sheet in every region.

## What the Article Does Not Claim

- It does not recompute any of the three amplitudes; each stays in its process article.
- It does not derive analyticity in the Mandelstam variables.
- It does not claim crossing relates the electron–electron family to the electron–photon family.
- It does not claim the algebra selects the sheet.
- It does not claim crossing spares the computation — it replaces four by one, given analyticity.

## Five-Sentence Summary

1. One amplitude is one analytic function of $s,t,u$, continued into each process's physical region.
2. The antiparticle is the negative-energy leg, so crossing is a relabelling with a reversed momentum, and the algebra's name for it is the real structure $\mathcal C$.
3. The corpus's Møller, Bhabha and Compton amplitudes are one function in three channels — verified exactly at $\frac{169}{8}$ — plus the annihilation process they cross to.
4. Crossing fails for a channel truncation, a non-analytic regulator and a bound state, and it does not make cross sections equal.
5. Which sheet the continuation uses is the $i\epsilon$ prescription's, which the algebra names but does not choose.

## One-Sentence Version

One analytic function of the Mandelstam variables is four processes, related by a continuation that the charge-conjugation real structure names and the $i\epsilon$ prescription makes well defined.

## What This Simplification Omits

- The kinematics of the physical regions at its full length.
- The derivation of the Møller and Bhabha closed forms and of the interference term.
- The Compton polarization algebra, which the corpus's own article owns.
- The discussion of the thresholds and of what a treatment of them would require.
- The summary-of-notation table and the further reading.
