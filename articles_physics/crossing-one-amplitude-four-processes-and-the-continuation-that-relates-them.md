# __Crossing: One Amplitude, Four Processes and the Continuation That Relates Them__

----> <a href="../articles_physics_simplified/crossing-one-amplitude-four-processes-and-the-continuation-that-relates-them_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The step that is missing.** The chain of [The Chain After the Action](the-chain-after-the-action-from-the-integral-to-the-cross-section.html) has, between the amplitude and the cross section, one statement of symmetry that turns one computation into four: **crossing**. The corpus's articles state it four times, in passing, at eight lines each — [Møller Scattering](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html) in a subsection called *Crossing symmetry is charge conjugation*, [Bhabha Scattering](crossing-one-amplitude-four-processes-and-the-continuation-that-relates-them.html) in a section called *Crossing Symmetry with Møller Scattering* — and it is absent from [The S-Matrix](the-s-matrix-in-biquaternionic-form.html) entirely, which is the article that ought to own it: the corpus contains no occurrence of the word in that article's body. A reader of the $S$-matrix article learns how an amplitude is computed and not how many processes one amplitude is.

**What the article states.** Five things, and the third is the article's whole contribution.

- **One amplitude is one analytic function of the Mandelstam variables**, defined off the physical regions and continued into each.
- **The antiparticle is the negative-energy leg**, and crossing is the continuation that moves a leg from the initial to the final state while reversing its momentum. Nothing new is computed; a variable is continued.
- **The corpus's three scattering articles are one amplitude read in three channels.** Møller, Bhabha and Compton are not three functions; they are one analytic object in three regions, and the corpus has already verified the identification numerically without saying what it had verified.
- **What crossing does not say**, and the limit is sharp: it is a statement about an analytic continuation and not about the existence of a second process, and it fails for any truncation that is not analytic in the Mandelstam variables.
- **The sheet is the dynamics.** The amplitude's value in each physical region is a boundary value, and which boundary is fixed by the $i\epsilon$ — which is the one element the algebra names and does not choose, as it did at every rung before this one.

**The standing.** Imported and labelled. Crossing is textbook, and so is the analytic structure it uses. The article's own content is the third bullet and the fourth, and the reader is told which sentences are which.

## The Kinematics, and the Three Variables

**Why three variables.** A four-point amplitude depends on four external momenta, constrained by four-momentum conservation and by the on-shell conditions. For $2\to2$ scattering the constraints leave two independent invariants, but the corpus's convention uses three,
$$
s=(p_1+p_2)^{2},\qquad t=(p_1-p_3)^{2},\qquad u=(p_1-p_4)^{2},
$$
with the identity
$$
s+t+u=\sum_{\imath}m_{i}^{2},
$$
which in the massless limit is $s+t+u=0$. The three are not independent, and the reason to use three anyway is that the amplitude is symmetric under relabelling the legs, and the relabelling is a permutation of $(s,t,u)$. **With two variables the symmetry is invisible; with three it is a permutation group**, and crossing is a member of that group.

**What each variable is.** $s$ is the square of the total initial momentum — the *annihilation* channel. $t$ is the square of the momentum transfer — the *exchange* channel. $u$ is the square of the crossed transfer, the momentum transferred between a particle and the antiparticle of its partner — the *exchange of identical or conjugate legs*. The names are channel names, and a process picks one of them as physical: in Møller scattering the $t$-channel and the $u$-channel are both open and the $s$-channel is not, and in Bhabha the $s$-channel and the $t$-channel are open.

**The physical regions.** The three variables cannot all be positive at once (their sum is fixed), and each process's kinematics selects a region: for $s$-channel scattering $s\ge4m^{2}$ and $t,u\le0$; for $t$-channel scattering $t\ge4m^{2}$ and $s,u\le0$. **The regions are disjoint, and they are the analytic function's different boundaries** — this is the sentence that makes crossing possible and it is worth separating from the arithmetic, because the arithmetic is elementary and the disjointness is the content.

**Finite-dimensional check, from the corpus.** [Bhabha Scattering](crossing-one-amplitude-four-processes-and-the-continuation-that-relates-them.html) verifies the invariants at $E=1$, $\theta=\pi/3$ in the massless limit: $s=4$, $t=-1$, $u=-3$, with $s+t+u=0$, and $t=-s(1-\cos\theta)/2=-4\cdot\tfrac{1}{2}/2=-1$ at $\cos\theta=\tfrac12$, i.e. $\theta=\pi/3$. Three invariants, one constraint, one angle: the numbers are the corpus's and are used in §*Four Processes, One Function*.

## The Antiparticle Is the Negative-Energy Leg

**The two halves of the mode expansion.** [Fock Space and Creation/Annihilation Operators](fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html) expands the field in modes of both signs of the frequency, and [The Spin–Statistics Theorem](the-spin-statistics-theorem-in-biquaternionic-form.html) fixes which sign is annihilated and which is created. The negative-frequency half is not a mathematical artifact to be discarded: it is the antiparticle, and the identification is the corpus's own statement that the algebra's mode expansion has both halves and that the second half is the conjugate carrier's.

**The consequence for an external leg.** An external leg is either an incoming particle, an outgoing particle, an incoming antiparticle or an outgoing antiparticle, and the four are *the same mode* with four combinations of the energy's sign and the leg's direction. Moving an incoming particle to the outgoing side and calling it an antiparticle reverses the sign of its four-momentum, and it does so without changing anything else about the leg. **The operation is a relabelling, and the relabelling is invertible**, so a statement about one process is a statement about the other — if the amplitude is analytic.

**Where the algebra says this and where it does not.** [Møller Scattering](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html)'s §*Crossing symmetry is charge conjugation* states it exactly: the operation is the **charge-conjugation real structure** $\mathcal C$ on the doubled module $\mathcal S_{\mathrm{rep}}=S\oplus\bar S$ of *Real Spinors and Reality Conditions with Inner Conjugation*, a particle line replaced by an antiparticle line, and the analytic continuation in the Mandelstam variables is "the momentum-space face of the same relabelling". That sentence is the algebra's whole contribution to crossing and it is a good one: the real structure that pairs the two halves of the doubled module is the same map that reverses the leg. **What the algebra does not supply is the analytic continuation itself** — that the amplitude is one analytic function is a property of the amplitude and not of the module, and §*What Crossing Does Not Say* is about the cases where it fails.

**A caution the corpus has earned.** The identification "negative-energy leg = antiparticle" is a statement about the *external* legs and the *asymptotic* states. It is not a statement about the internal lines of a diagram: an internal line's momentum is integrated over both signs, and the propagator's prescription — not the mode expansion — decides what it means. A reader who crosses an internal line has done something else, and the corpus's propagator articles state what.

## Four Processes, One Function

**The claim.** The corpus has three scattering articles and they compute three amplitudes:
$$
\begin{aligned}
\text{Møller: }&e^{-}e^{-}\to e^{-}e^{-}, && \text{$t$- and $u$-channel,}\\
\text{Bhabha: }&e^{+}e^{-}\to e^{+}e^{-}, && \text{$s$- and $t$-channel,}\\
\text{Compton: }&e^{-}\gamma\to e^{-}\gamma, && \text{$s$- and $u$-channel.}
\end{aligned}
$$
With pair annihilation $\gamma\gamma\to e^{+}e^{-}$ — the same function as Compton, read in the crossed channel — these are four processes and two amplitudes, and the two amplitudes are one function of $(s,t,u)$ continued into four regions.

**The Møller–Bhabha identification, as the corpus verified it.** In the massless limit the spin-averaged squared matrix elements are
$$
\overline{\lvert\mathcal M\rvert^{2}}_{\text{Møller}}=\frac{s^{2}+u^{2}}{t^{2}}+\frac{s^{2}+t^{2}}{u^{2}}+\frac{2s^{2}}{tu},
\qquad
\overline{\lvert\mathcal M\rvert^{2}}_{\text{Bhabha}}=\frac{s^{2}+u^{2}}{t^{2}}+\frac{t^{2}+u^{2}}{s^{2}}+\frac{2u^{2}}{st},
$$
up to the coupling's factor, and the two differ by the exchange $s\leftrightarrow u$. Each term maps into a term: the first is symmetric and maps to itself, the second becomes the third and conversely, and the interference term follows. **This is an identity of the two closed forms and not an approximation**, and the corpus's check is exact: at $(s,t,u)=(4,-1,-3)$ both brackets equal
$$
25+\tfrac{10}{16}-\tfrac{18}{4}=\tfrac{169}{8},
$$
the Bhabha bracket evaluated directly and the Møller bracket evaluated at the permuted triple $(-3,-1,4)$.

**What that check is a check of.** It is presented in both articles as arithmetic, and it is more: it is a verification that the two amplitudes are one analytic function, because the permuted triple lies in the other process's physical region. A function that merely *happened* to have two similar-looking closed forms at two points would not satisfy the identity term by term. **The article's reading of the corpus's own check is therefore that the corpus has already demonstrated crossing for its two fermionic processes and has described the demonstration as a coincidence of two formulas** — and the correction is the third bullet of the introduction.

**Compton, and the third channel.** The Compton amplitude's two diagrams are the $s$-channel and the $u$-channel of the same function — the two orderings of the photon's attachment — and crossing the $s$-channel electron line turns the process into pair annihilation. [Thomson and Compton Scattering](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html) computes the polarization algebra; the article cites it for the amplitude and adds only the reading: **the same exchange that maps Møller to Bhabha maps Compton to annihilation**, and the polarization sum's Klein–Nishina form is the $u$-channel's share of one function.

**The count, stated once.** Two amplitudes, four processes: the electron–electron family ($e^{-}e^{-}\to e^{-}e^{-}$, $e^{+}e^{-}\to e^{+}e^{-}$) and the electron–photon family ($e^{-}\gamma\to e^{-}\gamma$, $\gamma\gamma\to e^{+}e^{-}$). Crossing does not relate the two families — they have different external states and different couplings — and the article says so because "four processes, one amplitude" is true of each pair and false of the four together. **The precise statement is: two amplitudes, each read in two channels**, and the corpus's own three articles plus the annihilation process that it does not write are exactly the two pairs.

## What Crossing Does Not Say

**It does not say a second process exists.** The statement is about one amplitude's analytic continuation, and the continuation's existence presupposes that the amplitude *is* analytic in $(s,t,u)$ over a domain connecting the regions. For a theory whose amplitude is a finite sum of Feynman diagrams in perturbation theory, that is true at every order. For a theory defined only by a truncation — a fixed-order approximation that keeps some channels and drops others — it is not, and the failure is not a technicality.

**It does not survive a non-analytic truncation.** Three examples and the rule.

- **A channel truncation.** An approximation that keeps the $s$-channel and drops the $t$-channel has an amplitude that is not a function of $(s,t,u)$ but a function of $s$ alone; its crossed partner is a different approximation and not the continuation of the first. The corpus's tree-level truncations are of this kind when they keep one diagram, and the article's rule is that a one-channel truncation cannot be crossed.
- **A regulator that is not analytic.** A sharp momentum cutoff is a non-analytic function of the momenta, so a cutoff amplitude's continuation is not the continuation of the amplitude. This is one more entry in [The Regulator and the Subtraction](the-regulator-and-the-subtraction-what-a-divergence-is-and-what-removing-it-costs.html)'s table of costs — the cutoff breaks Lorentz invariance, and crossing is a Lorentz-invariance statement, so it breaks crossing with it.
- **A non-perturbative object that is not a function of the invariants.** A bound-state pole's residue is a function of the bound state's quantum numbers and not of $(s,t,u)$ in the same sense, and crossing an external leg into a bound state is a different operation — the article names it and does not develop it.

**It does not fix the value in a region; it fixes the relation between regions.** An amplitude's value in its own physical region is a computation, and crossing does not spare that computation: it says that the computation in one region determines the others, not that any one of them is free. **The economy is real and it is bounded** — one computation instead of four, given analyticity — and the article states the bound because "one amplitude" is often read as "one number".

**It does not say the cross sections are equal.** The cross section is the modulus squared, multiplied by the flux and the phase space, and the three factors differ between the regions: the flux depends on the initial state's relative velocity, the phase space on the masses, and the spin averaging on the external states' labels. **The amplitude is one function; four cross sections follow from it by four different kinematic factors**, and [The Chain After the Action](the-chain-after-the-action-from-the-integral-to-the-cross-section.html)'s row 8 is the factor's rung. A reader who expects $\sigma_{\text{Møller}}=\sigma_{\text{Bhabha}}$ has skipped the factors; the corpus's own comparison is of matrix elements and is careful to say so.

## The Sheet, and the $i\epsilon$

**The amplitude is multi-valued, and the physical values are boundary values.** The analytic function has branch points where a channel goes on shell — at $s=4m^{2}$ and its partners — and the value in a physical region is the limit approached from one side of the cut. **Which side is the dynamics**: the $+i\epsilon$ displacement of the propagator's pole chooses it, and the choice is what makes the amplitude a distribution rather than a formal symbol.

**What the corpus has said about it, and it applies verbatim.** [The Feynman Propagator](the-feynman-propagator-in-biquaternionic-form.html) and [The S-Matrix](the-s-matrix-in-biquaternionic-form.html) state the finding: the algebra supplies the complex plane and locates the deformation along the $i r'_{t}$ axis of $\mathbb{B}_{\Phi}$, and it does **not** select the orientation — Feynman versus anti-Feynman, and the in/out splitting — which is a boundary condition. Crossing uses the orientation: the continuation that moves a leg between regions must not cross a cut, and the prescription says which side of the cut the physical value sits. **So crossing inherits the propagator's gap**: the algebra names the axis, the analyst chooses the sheet, and the statement that the four processes are one function is a statement about the sheet's connectivity that the algebra does not by itself supply.

**Why that is not a defeat.** The gap is the same at every rung after the promotion, and it has been recorded four times. What the article adds is that crossing is *where the gap shows most sharply*, because crossing is the one step whose content is entirely analytic: a person can compute Møller without knowing about sheets, and cannot state crossing without them. **The corpus's examples are all in the region where the prescription is unambiguous**, which is why the three articles get away with eight lines each; a treatment of the thresholds would not.

**One statement the corpus can make.** The $\pm i\epsilon$ prescription is the same for every process, so the sheet is the *same sheet* in every region — which is exactly the statement that the four processes are one function and not four functions with a shared formula. **The unity of the amplitude is the unity of the prescription**, and this is the sharpest available form of the third bullet, stated in the corpus's own terms.

## What the Corpus Has

**Three articles, and their relation to this one.** [Møller](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html), [Bhabha](crossing-one-amplitude-four-processes-and-the-continuation-that-relates-them.html) and [Thomson and Compton](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html) compute three amplitudes with their spin sums, their cross sections, their limits and their biquaternion readings. Each states the crossing relation to one other, briefly and correctly. **None states the general statement, and none states the four-process count**, because each is a process article and the general statement is not a process's.

**What the article needs from them and does not repeat.** The amplitudes themselves (Møller's two diagrams and its relative sign; Bhabha's two and their interference; Compton's two and its polarization sum), the spin sums, the cross sections, the weak corrections, and the biquaternion readings of the individual processes. All are cited. The article takes from them exactly two things: the crossing identity's arithmetic, and the identification of the operation with the real structure $\mathcal C$.

**The relation to [The S-Matrix](the-s-matrix-in-biquaternionic-form.html).** That article's subject is the operator $S$ and the Dyson series; crossing is a property of a matrix *element* of it, and the article's silence about crossing is an omission of scope rather than an error. **This article is the section's last entry because it is the statement that turns the section's amplitudes into a set**, and the section reads: the method [The Lagrangian Method](the-lagrangian-method-from-a-truncated-effective-lagrangian-to-the-feynman-diagram.html), the input [The Action as Input](the-action-as-input-the-quadratic-part-the-interaction-part-and-the-truncation.html), the rules [The Feynman Rules](the-feynman-rules-and-the-diagram-expansion-from-the-gaussian-to-the-amputated-amplitude.html), the tree [The Leading-Order Tree Diagrams](the-leading-order-tree-diagrams-as-the-stationary-phase-and-the-ladder-to-the-observables.html), the operator [The S-Matrix](the-s-matrix-in-biquaternionic-form.html), the reduction [LSZ](the-lsz-reduction-formula-in-biquaternionic-form.html), and here the symmetry among the results.

## What Is Established and What Is Interpretation

**Established.** The three-variable kinematics and the permutation group that acts on it; the identification of the antiparticle with the negative-energy leg and of crossing with the relabelling; the identity of the Møller and Bhabha matrix elements under $s\leftrightarrow u$, checked at $\frac{169}{8}$; the four-process, two-amplitude count; the failure of crossing for a channel truncation, for a non-analytic regulator, and for a bound state; the distinction between the matrix element and the cross section; and the inheritance of the propagator's $i\epsilon$ gap.

**Imported and labelled.** Analyticity in the Mandelstam variables, the dispersion-theoretic reading of the amplitude, the analytic structure of the thresholds, and the crossing relation itself. The corpus contributes the identification with $\mathcal C$ and the observation about its own three articles; everything else is standard.

**Interpretation.** The reading of the corpus's own arithmetic check as a demonstration of crossing rather than a coincidence of formulas, and the reading of the sheet's unity as the sharpest form of the amplitude's unity. Both are readings of results that the corpus already had.

## Summary

One amplitude is one analytic function of the Mandelstam variables, and crossing is the continuation that moves a leg from the initial to the final state, reversing its momentum and turning a particle into an antiparticle. The antiparticle is the mode expansion's negative-energy half, and the algebra's statement of the operation is the charge-conjugation real structure on the doubled module. The corpus's three scattering articles are one function in three regions — Møller and Bhabha differing by $s\leftrightarrow u$, verified exactly at $\frac{169}{8}$, and Compton crossing to pair annihilation — so the section holds two amplitudes and four processes, not three. What crossing does not say is that a second process exists, and it fails for a channel truncation, for a non-analytic regulator, and across a bound state; and the cross sections are four different kinematic factors multiplying one matrix element. The sheet is the dynamics, and the prescription that fixes it is the propagator's, so crossing inherits the one gap that has been recorded at every rung since the promotion.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $s,t,u$ | the Mandelstam variables, with $s+t+u=\sum m_i^{2}$ |
| $\overline{\lvert\mathcal M\rvert^{2}}$ | the spin-averaged squared matrix element |
| $\mathcal C$ | the charge-conjugation real structure on $S\oplus\bar S$ |
| $\mathcal S_{\mathrm{rep}}$ | the doubled module $S\oplus\bar S$ |
| $i\epsilon$ | the displacement that fixes the sheet of the continuation |

## Further Reading

- [Møller Scattering in Biquaternionic Form](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html), for the $t$- and $u$-channel amplitude and the $\mathcal C$ reading.
- [Bhabha Scattering in Biquaternionic Form](crossing-one-amplitude-four-processes-and-the-continuation-that-relates-them.html), for the $s$-channel, the interference, and the exact $\frac{169}{8}$ check.
- [Thomson and Compton Scattering: The Biquaternion Polarization Algebra](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html), for the third channel.
- [The S-Matrix in Biquaternionic Form](the-s-matrix-in-biquaternionic-form.html), for the operator whose element this article continues.
