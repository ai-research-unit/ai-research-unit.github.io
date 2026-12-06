# __The Stabiliser of the Line: Why the Lepton Has No Flavour to Change, and What the $B-L$ Element Does Not Give__

*Status of this note.* Every claim carries one of seven tags. Two sections here are of different kinds and are separated deliberately: §1 to §8 are a mechanism, exact given one declaration, and §9 to §13 are the closing of a failed route to the closure.

| tag | meaning | weight |
|---|---|---|
| [MEASURED] | a number from experiment, independent of the corpus | usable |
| [PUBLISHED] | a claim already in the literature, attributed | usable |
| [ALGEBRA] | exact consequence of a definition, no physics assumed | usable, but often trivial |
| [ANSATZ] | an assumption made here, not derived | conditional |
| [SPECULATION] | a guess with no support beyond plausibility | none |
| [FAILED] | tried, computed, and it does not work | negative |
| [WITHDRAWN] | asserted in an earlier version, now retracted | negative |

This is the fourth of four notes that replace *Flavour Research: The Ladder Arithmetic*. The other three compute the shape of a closed tower of roots and take the rungs as given. None of them asks a different question, which this note does: **what turns one rung into another?** For the leptons the answer is nothing, and the reason is not dynamical. It is that the only rotation in the connection sector is a rotation of the spatial triple, and the lepton is the axis of that rotation and not a member of it.

## Introduction

Koide's relation relates three masses. A relation is not a mechanism, and a mechanism would have to say what moves a lepton from one rung to another. This note shows that in the frame nothing does, and that the statement is a computed property of a stabiliser rather than an absence of evidence.

The argument is short. The carrier is four-dimensional over $\mathbb C$, with one central real unit and three imaginary units that permute among themselves. Exactly one splitting of that carrier survives every inner derivation: the line spanned by the identity, and the three-dimensional complement. The subgroup of $\mathrm{SU}(4)$ that fixes the line is $\mathrm{SU}(3)$, which is colour. A group that fixes a line cannot rotate anything into it or out of it, so there is no generator that turns one lepton into another. **The lepton does not turn because it is what the others turn about.**

The second half of the note closes a route. The $B-L$ direction $D=\operatorname{diag}(-3,1,1,1)$ is the element the split produces, and the natural question is whether the four forms of the algebra, read against $D$, restate the closure. They do, twice and exactly, and both times the numeral comes from the element's own angle rather than from the masses. That is a negative result and it is recorded so that the route is not reopened.

## 1. The Split, and the One Declaration It Needs

**[ALGEBRA]** The carrier is four-dimensional over $\mathbb C$, spanned by the biquaternion units in the order $(e_t,\vec e_x,\vec e_y,\vec e_z)$. The algebra supplies exactly one canonical splitting into a line and a hyperplane:

$$
\mathbf 4=\mathbb C e_t\oplus B_V,
\qquad
B_V=\operatorname{span}\{\vec e_x,\vec e_y,\vec e_z\}.
$$

It is canonical because $e_t=1$ is the identity: it commutes with everything, so the line it spans is invariant under every inner derivation the algebra has, and its orthogonal complement is invariant with it. No other unit has that property — the three $\vec e_a$ square to $-e_t$ and permute among themselves, so no line they span survives the action.

**[ANSATZ]** The declaration is (A) of the corpus: the line is the lepton and the hyperplane is the three quark colours. Nothing in the algebra prefers this labelling; it is the adoption the model rests on, and it is tagged here for the same reason it is tagged in *The Primordial Model*.

**[ALGEBRA]** The two halves are not the same kind of object, and their asymmetry is the asymmetry between the scalar unit and the vector units. $e_t$ is real, central, and squares to $+1$. The $\vec e_a$ are imaginary, anticommuting, and square to $-e_t$. So the lepton direction is temporal and the three colour directions are spatial, and everything below is a consequence of that one difference.

## 2. Colour Is the Stabiliser of the Line

**[ALGEBRA]** Count the generators that annihilate $e_t$. Written on the quartet, the fifteen generators of $\mathfrak{su}(4)$ split by what they do to the line:

$$
\operatorname{Stab}_{\mathfrak{su}(4)}(\mathbb C e_t)=\mathfrak{su}(3),
\qquad
\dim=8 .
$$

These eight act on $B_V$ and give zero on the line. They are *the* colour group, and the identification is not a choice: the subgroup of $\mathrm{SU}(4)$ that fixes a line *is* $\mathrm{SU}(3)$, which is why the frame is $\mathrm{SU}(4)$ and not $\mathrm{SU}(3)\times\mathrm U(1)$.

The reading matters. The statement "the three colours turn into each other" is exactly the statement that eight generators rotate $B_V$ and leave $\mathbb C e_t$ alone. A rotation of the triple is a rotation about the line, and an axis of rotation does not move. The leptons are the axis.

## 3. The Other Seven: One Phase and Six Mixings

**[ALGEBRA]** The remaining seven generators do not fix the line, and they do not all do the same thing to it.

Of the other seven generators, one is the phase $iD$ with eigenvalues $(-3,1,1,1)$ — abelian, so it multiplies and never mixes — and six are the leptoquark directions, which take $e_t$ into $B_V$. So

$$
15=9+6 .
$$

| block | $\dim$ | what it does to $\mathbb C e_t$ | name |
|---|---|---|---|
| $\mathfrak{su}(3)$ | $8$ | annihilates it, acts on $B_V$ | colour |
| $iD$, $D=\operatorname{diag}(-3,1,1,1)$ | $1$ | multiplies it by a scalar | the phase; $B-L=D/3$ |
| $\mathfrak m$ | $6$ | sends it into $B_V$ | the leptoquark sextet |

The phase deserves its own line. $D$ is traceless, and normalised by $1/3$ it gives the eigenvalues $(-1,\tfrac13,\tfrac13,\tfrac13)$ on $(e_t,\vec e_x,\vec e_y,\vec e_z)$: the lepton-number eigenvalue $-1$ and the baryon-number eigenvalue $\tfrac13$ three times. A generator whose eigenvalues are all different does not mix two directions — it multiplies each by a different number. That is what makes it abelian on this quartet and what makes $B-L$ a charge rather than a rotation.

The six are the complement, $\mathfrak{su}(4)\ominus\left(\mathfrak{su}(3)\oplus\mathfrak u(1)\right)$, and they are the leptoquarks: $\dim\mathfrak{su}(4)=15$, and $15-8-1=6$, which is also the dimension of the antisymmetric pair of the triple, $\binom{3}{2}\cdot2=6$, and also the count $3+3$ of the $X$ and $\bar X$ of *Particle Classification*. Three independent counts, one number.

## 4. The Computation: No Generator Turns a Lepton into a Lepton

**[ALGEBRA]** The three blocks are exhaustive, so the statement follows without further work. I checked it directly anyway, because a claim of this kind is cheap to check and expensive to get wrong. Take the quartet in the order $(e_t,\vec e_x,\vec e_y,\vec e_z)$, write the fifteen generators as antihermitian traceless matrices, and apply each to $e_t=(1,0,0,0)$:

| family | count | image of $e_t$ |
|---|---|---|
| the eight of $\mathfrak{su}(3)$ | $8$ | $0$ |
| the diagonal $iD$, and only it | $1$ | a pure multiple of $e_t$, namely $-3ie_t$ |
| the off-diagonal $e_t$–$\vec e_a$ generators | $6$ | a vector with zero $e_t$ component |
| total | $15$ | — |

No generator returns a direction off the line other than a multiple of $e_t$, and none returns another point of the line in the sense of "another lepton". There is only one line. **So the group cannot rotate one lepton into another, because there is no second lepton direction to rotate into.**

## 5. Why That Kills "Flavour" as a Rotation

**[ALGEBRA]** A rotation needs at least two members. $\mathrm{SU}(3)$ rotates the three colours because there are three of them of the same kind; that is what a fundamental representation of dimension three means. The lepton is one line, so its representation of the stabiliser is the trivial one, and the trivial representation has no rotation in it.

This is the mechanism, stated as a single sentence: **the lepton does not turn because it is what the others turn about.** Colour is a rotation group acting on a triplet; the lepton is a singlet of that group, and a singlet is a rotation-invariant object by definition.

It also explains why the word "flavour" may be the wrong word for leptons. Flavour, in the quark sector, names a position inside a multiplet that a group rotates. The lepton has no such position. What it has is a generation index, which the algebra does not touch at all, and a mass, which it does not explain either.

## 6. What the Generation Index Still Does

**[ALGEBRA]** The connection sector acts as the identity on the generation factor. So for each $a\in\{1,2,3\}$ there is a separate copy of the quartet, and the vector bosons couple to all three copies the same way. Nothing in $\mathfrak{su}(4)$ connects copy 1 to copy 2.

**[ANSATZ]** The ladder supplies the masses of the copies: the rungs are generations, and their spacing is the arithmetic of the companion notes. That arithmetic never moves a lepton from one rung to another; it only assigns a height to each rung.

**[SPECULATION]** So a lepton changes generation only if the Yukawa sector supplies a matrix acting on the generation factor, and the frame does not write it. Both outcomes are available: one bidoublet gives one Yukawa matrix and the identity, a second fermion-mass contribution splits the two matrices and gives something else. The corpus should not claim either.

## 7. The Two Facts the Mechanism Does Not Explain

**[ALGEBRA]** It does not explain why there are three generations. The stabiliser argument is about one quartet; the number three is a separate input, as *The Number of Generations and the Biquaternion Algebra* says.

**[ALGEBRA]** It does not explain why the neutrino mixes. Neutrino oscillation is real and is not a colour rotation: it is a misalignment between two mass matrices on the generation factor, which is the same object the charged-lepton sector leaves unwritten. The mechanism forbids a *representative* rotation among leptons; it says nothing about a *Yukawa* misalignment. Confusing the two is the error this note exists to prevent, and it is the error that the corpus's earlier lepton-flavour article was written to undo.

## 8. What Would Overturn It

**[ALGEBRA]** One observation: any charged-lepton transition mediated by a vector boson. A $\mu\to e\gamma$ or $K_L\to\mu e$ signal from the frame's own leptoquarks would say that the vertex carries a generation index, hence that the one-line-per-generation picture is incomplete, hence that the split of §1 is not the whole story. The mechanism is falsifiable in that single way, and no other.

Conversely, a null result confirms nothing: with no lepton-to-lepton direction in $\mathfrak{su}(4)$, the rate is zero at every mass, and zero is what a null measurement returns for free. That asymmetry — one signal kills it, no number of nulls establishes it — is the honest status of the claim.

## 9. The Four Forms, and the Collapse on Real Coefficients

**[ALGEBRA]** *Product and Form Conventions* names four forms, each the scalar part of one product:

$$
\langle \tilde q_1,\tilde q_2\rangle=\operatorname{Sc}\left(\tilde q_1\tilde q_2\right)=q_{1t}q_{2t}-\left(\vec q_1,\vec q_2\right),
$$

$$
\langle \tilde q_1,\tilde q_2\rangle_{\natural}=\operatorname{Sc}\left(\tilde q_1^{\natural}\tilde q_2\right)=q_{1t}q_{2t}+\left(\vec q_1,\vec q_2\right),
$$

$$
\langle \tilde q_1,\tilde q_2\rangle_{*}=\operatorname{Sc}\left(\tilde q_1\tilde q_2^{*}\right)=q_{1t}\overline{q_{2t}}+\left(\vec q_1,\overline{\vec q_2}\right),
\qquad
\langle \tilde q_1,\tilde q_2\rangle_{\natural*}=\operatorname{Sc}\left(\tilde q_1^{\natural}\tilde q_2^{*}\right)=q_{1t}\overline{q_{2t}}-\left(\vec q_1,\overline{\vec q_2}\right).
$$

**On real coefficients the four are two.** Both conjugations act as the identity, so $\langle\cdot,\cdot\rangle_{*}$ equals $\langle\cdot,\cdot\rangle_{\natural}$ and $\langle\cdot,\cdot\rangle_{\natural*}$ equals $\langle\cdot,\cdot\rangle$. A real triple therefore separates two forms and no more, and every table below reports two columns with the other two attached.

**The bracket is written and the letters are not.** The corpus letters for the four are $P$, $N$, $H$ and $\mathrm{Kr}$, and the letter $N$ is the rung count in the companion notes. The collision is unavoidable here, so this note writes the brackets and never the letters.

## 10. The Element at Two Equal Arguments, and Two Halves of $2/3$

**[ALGEBRA]** Write $D=-3e_t+\vec D$ with $\vec D=(1,1,1)$, so $\operatorname{Sc}D=-3$, $\left(\vec D,\vec D\right)=3$ and $\lVert D\rVert^{2}=12$. The two real forms at two equal arguments are

$$
\langle D\rangle=9-3=6,
\qquad
\langle D\rangle_{\natural}=9+3=12 .
$$

Two ratios follow, and both are $2/3$ at three rungs:

$$
\frac{\langle D\rangle}{\left(\operatorname{Sc}D\right)^{2}}=\frac{9-3}{9}=1-\frac{1}{N}=\frac23,
\qquad
\frac{\langle D\rangle_{\natural}-\langle D\rangle}{\left(\operatorname{Sc}D\right)^{2}}=\frac{2\left(\vec D,\vec D\right)}{\left(\operatorname{Sc}D\right)^{2}}=\frac{2}{N}=\frac23 .
$$

The second ratio is $2/N$ at every count, because it is twice the ratio of the two norms. The first is $2/3$ only because $1-1/N=2/N$ has the single solution $N=3$, which is the midpoint identity of *Koide's Ratio* §2.5 read in the algebra instead of in the interval. **Both come from one number and neither involves a mass:** the angle between $D$ and $e_t$, fixed by $\cos^{2}=\left(\operatorname{Sc}D\right)^{2}/\lVert D\rVert^{2}=9/12=3/4$, so the angle is $150^{\circ}$ and $\tan^{2}=1/N$.

| $N$ | $1-1/N$ | $2/N$ | equal |
|---|---|---|---|
| $2$ | $0.500$ | $1.000$ | no |
| $3$ | $0.667$ | $0.667$ | **yes** |
| $4$ | $0.750$ | $0.500$ | no |
| $5$ | $0.800$ | $0.400$ | no |
| $6$ | $0.833$ | $0.333$ | no |

## 11. The Forms of $D$ Against the Masses

**[ALGEBRA]** Take the two pure elements, which carry the arrow by the rule that the arrow marks a pure element,

$$
\vec q_m=0\cdot e_t+\left(1,\rho_2,\rho_3\right),
\qquad
\vec q_r=0\cdot e_t+\vec r,
$$

with $\vec r=\left(1,\sqrt{\rho_2},\sqrt{\rho_3}\right)$ the root vector of *Two Coordinates of One Vector* §1. Their products with $\vec D$ are the two sums of the closure,

$$
\left(\vec D,\vec q_m\right)=1+\rho_2+\rho_3=W,
\qquad
\left(\vec D,\vec q_r\right)=1+\sqrt{\rho_2}+\sqrt{\rho_3}=S .
$$

The two letters are the numerator and the root sum of the closure: $W=\lVert\vec r\rVert^{2}$ and $S=\vec u\cdot\vec r$. The two live forms of $D$ against each element are opposite in sign:

$$
\langle D,\vec q_m\rangle=-W,
\quad
\langle D,\vec q_m\rangle_{\natural}=+W,
\quad
\langle D,\vec q_r\rangle=-S,
\quad
\langle D,\vec q_r\rangle_{\natural}=+S .
$$

**The $-3$ cancels in all four.** The scalar part of $D$ multiplies the vanishing scalar part of a pure element, so these are the numbers $(0,1,1,1)$ would give. The element's own content is §10's, and §10 contains no mass.

**[ALGEBRA, the hypothesis triple]** With $\delta=2/9$ and $k=1$, normalised so that $\sqrt{\rho_1}=1$: roots $(1,\ 14.379\,51,\ 58.970\,10)$, ratios $(1,\ 206.770\,32,\ 3477.472\,84)$, hence $W=3685.243\,153$, $S=74.349\,611$, $S^{2}=5527.864\,730$, and

$$
\frac{\langle D,\vec q_m\rangle_{\natural}}{\left[\langle D,\vec q_r\rangle_{\natural}\right]^{2}}=\frac{W}{S^{2}}=\frac{3685.243\,153}{5527.864\,730}=\frac23,
\qquad
-\frac{\langle D,\vec q_m\rangle}{\left[\langle D,\vec q_r\rangle_{\natural}\right]^{2}}=\frac23 .
$$

**One form gives the numerator and another gives the denominator, on two different elements.** That is the structure, and §13 draws the consequence.

## 12. The Scalar Slot, and the One Condition

**[ALGEBRA]** Give the mass element a scalar part, $\tilde q=\left(s,1,\rho_2,\rho_3\right)$; by the arrow rule it loses the arrow. Then

$$
\langle D,\tilde q\rangle=-3s-W,
\qquad
\langle D,\tilde q\rangle_{\natural}=-3s+W ,
$$

and the two quotients are

$$
\frac{\langle D,\tilde q\rangle_{\natural}}{\left[\langle D,\vec q_r\rangle_{\natural}\right]^{2}}=\frac{W-3s}{S^{2}},
\qquad
-\frac{\langle D,\tilde q\rangle}{\left[\langle D,\vec q_r\rangle_{\natural}\right]^{2}}=\frac{W+3s}{S^{2}} .
$$

**Two exact statements follow.**

1. **The hypothesis is equivalent to $W=4T$.** Write $T=\sqrt{\rho_2}+\sqrt{\rho_3}+\sqrt{\rho_2\rho_3}$, so that $S^{2}=W+2T$ by expansion. Then $W/S^{2}=2/3$ is $3W=2W+4T$, that is $W=4T$; and at $W=4T$ the denominator is $S^{2}=6T$, so the ratio is $4T/6T=2/3$ with $T$ cancelling. On the triple above, $4T=3685.243\,153$ and $W-4T=3.6\times10^{-12}$, and $W/S^{2}-2/3=3\times10^{-16}$. The identity is $T$-free, so it is a statement about the shape and not about the scale.
2. **The quotient is $2/3$ exactly when $s=0$.** Since
$$
    \frac{W-3s}{S^{2}}=\frac23-3\,\frac{s}{S^{2}},
$$
    any nonzero scalar part moves the answer, and the two forms move it in opposite directions. So the four-form reading of $2/3$ holds on the pure element only, where the biquaternion has degenerated to a quaternion and the forms have collapsed back to two.

| $s$ | $\langle D,\tilde q\rangle_{\natural}$ | ratio | $-\langle D,\tilde q\rangle$ | ratio |
|---|---|---|---|---|
| $0$ | $+3685.243\,153$ | $\mathbf{0.666\,666\,667}$ | $-3685.243\,153$ | $\mathbf{0.666\,666\,667}$ |
| $2/9$ | $+3684.576\,486$ | $0.666\,546\,066$ | $-3685.909\,820$ | $0.666\,787\,268$ |
| $1$ | $+3682.243\,153$ | $0.666\,123\,962$ | $-3688.243\,153$ | $0.667\,209\,372$ |
| $\mu=24.782\,489$ | $+3610.895\,686$ | $0.653\,217\,085$ | $-3759.590\,620$ | $0.680\,116\,248$ |
| $W/3$ | $0$ | $0$ | $-7370.486\,306$ | $1.333\,333\,333$ |

## 13. What the Route Gives

**[ALGEBRA]** Three sentences, in order of strength.

1. **The four forms do not contain the closure.** The quotient needs $W$ over $S^{2}$, that is the form of $D$ against one element built from the ratios and the form against another built from their roots. No single element carries both sums, so no choice of form on $\tilde q$ alone produces it.
2. **$D$ does produce $2/3$, twice and exactly, and neither time from a mass.** Both are $2/N$ at $N=3$, which is the count of three restated. The numeral is therefore natural to the element and to the rung count, and says nothing about the lepton spectrum. That is worth recording precisely because it is the kind of agreement that gets mistaken for a derivation.
3. **The one contact with the data is a consistency check.** On the hypothesis triple the route returns $2/3$ to machine precision. On the measured triple it returns the number of the closure, and the repair needs $s=-0.011\,341$, which is a one-parameter fit; *Koide's Ratio* §13 counts what fits at this resolution are worth.

**Verdict.** The route is closed and recorded so that it is not reopened. What alone would reopen it: a scalar slot fixed by the algebra rather than fitted, and a reason for the two elements of §11 to be one. Neither exists in the corpus.

## Summary

Exactly one splitting of the four-dimensional carrier survives every inner derivation: the line spanned by $e_t$ and the three-dimensional complement $B_V$. The subgroup of $\mathrm{SU}(4)$ that fixes the line is $\mathrm{U}(3)$, and the fifteen split as $15=9+6$: nine that do not move the line, and six that send it into the hyperplane. **The nine is one object**; the octet that annihilates the line and the abelian phase are its frame's partition, not a decomposition of the fifteen.

No generator returns a lepton direction other than a multiple of $e_t$, so no representative rotation turns one lepton into another. That is the mechanism, and it rests on one declaration: the line is the lepton and the hyperplane is colour. Given the declaration the result is exact and computed, not inferred from a null measurement.

The mechanism forbids a representative rotation among leptons and says nothing about a Yukawa misalignment, which is why neutrino mixing is untouched. It does not explain why there are three generations, and the generation index is carried by the algebra without being touched by it. One observation would overturn it: a connection-mediated charged-lepton transition. No number of null results would establish it.

The second half closes a route. Read against the $B-L$ element $D=\operatorname{diag}(-3,1,1,1)$, the four forms produce $2/3$ twice and exactly, from $1-1/N$ and $2/N$ at $N=3$. Both come from the angle between $D$ and $e_t$, which is $150^{\circ}$, and neither involves a mass. The closure itself needs one form on the ratios and another on the roots, so no single element carries it, and the one contact with data requires a fitted scalar slot. The route is closed.

## Summary of Notation

| symbol | meaning |
|---|---|
| $e_t,\vec e_a$ | the biquaternion units, $e_t=1$ and $\vec e_a^{2}=-e_t$ |
| $B_V$ | the spatial triple $\operatorname{span}\{\vec e_x,\vec e_y,\vec e_z\}$ |
| $\mathfrak{su}(3)$, $\mathfrak m$ | the stabiliser of the line, and the six leptoquark directions |
| $D$ | $\operatorname{diag}(-3,1,1,1)$, the Cartan direction of $B-L$ |
| $\langle\cdot,\cdot\rangle$, $\langle\cdot,\cdot\rangle_{\natural}$ | the two live forms on real coefficients, and the two conjugates |
| $\vec q_m$, $\vec q_r$ | the pure mass and root elements, $(0,1,\rho_2,\rho_3)$ and $(0,1,\sqrt{\rho_2},\sqrt{\rho_3})$ |
| $W$, $S$, $T$ | $1+\rho_2+\rho_3$, $1+\sqrt{\rho_2}+\sqrt{\rho_3}$, and $\sqrt{\rho_2}+\sqrt{\rho_3}+\sqrt{\rho_2\rho_3}$ |
| $s$ | the scalar part of the mass element |

## Further Reading

- [Lepton Flavour in the Primordial Model: Nothing Turns the Lepton, and the Matrix That Would Have To](../articles_physics/lepton-flavour-in-the-primordial-model.html). The public statement of §1 to §8, and what a lepton-to-lepton transition would look like if the mechanism were wrong.
- [The Primordial Model: Four Lines, Fifteen Generators, Rank Three](../articles_physics/the-primordial-model-four-lines-fifteen-generators-one-declaration.html). Where declaration (A) is made, and the $15=9+6$ decomposition with its consequences.
- [The Fermions of One Generation](../articles_physics/classification-of-the-fermions-in-the-primordial-model-eight-weyl-fields-closed-under-c-and-cp.html). One generation, and the module the ladder multiplies.
- [The Number of Generations and the Biquaternion Algebra](../articles_physics/the-number-of-generations-and-the-biquaternion-algebra.html). Why the algebra cannot count rungs.
- [Koide's Ratio: The Bound, the Purity, and the Fourth Rung](../articles_internal/flavour-the-ladder-arithmetic.html). The measurement, the midpoint identity, and the count of what fits are worth.
- [Two Coordinates of One Vector](../articles_internal/flavour-two-coordinates-of-one-vector.html). The root vector, the angle, and the phase.

## Appendix. Checks

| claim | check | result |
|---|---|---|
| the split is canonical | $e_t=1$ central, $\vec e_a^{2}=-e_t$ | only $\mathbb C e_t$ is invariant |
| $\dim\mathfrak{su}(4)$ | $\binom{4}{2}\cdot2$ | $15$ |
| the stabiliser | generators annihilating $e_t$, explicit matrices | $8$, and it is $\mathfrak{su}(3)$ |
| the phase count | traceless diagonal, rank $3$ | one abelian direction, so $15=9+6$ |
| the sextet count | $\binom{3}{2}\cdot2$, and $15-9$ | $6$ and $6$ |
| $B-L$ eigenvalues | $D/3$ | $(-1,\tfrac13,\tfrac13,\tfrac13)$ |
| nothing turns a lepton | image of $e_t$ under all fifteen | $0$ (eight), $-3ie_t$ (one), in $B_V$ (six) |
| the trace of $D$ | $-3+1+1+1$ | $0$ |
| the four forms on real coefficients | two conjugate pairs | identical, so two are live |
| the norms of $D$ | $9-3$ and $9+3$ | $6$ and $12$ |
| the first half of $2/3$ | $\langle D\rangle/\left(\operatorname{Sc}D\right)^{2}$ | $0.666\,667$ |
| the second half of $2/3$ | $\left(\langle D\rangle_{\natural}-\langle D\rangle\right)/\left(\operatorname{Sc}D\right)^{2}$ | $0.666\,667$ |
| the uniqueness of the count | $1-1/N=2/N$ | $N=3$ only |
| the angle | $\arccos\left(-3/\sqrt{12}\right)$, $\tan^{2}=3/9$ | $150.0000^{\circ}$, $1/3$ |
| the expansion of the denominator | $S^{2}=W+2T$ | $5527.864\,730$ by both routes |
| the hypothesis in one identity | $W=4T$ on the triple | $3.6\times10^{-12}$ |
| the closure on the triple | $W/S^{2}$ | $0.666\,666\,666\,667$ |
| the $-3$ drops out | forms of $D$ and of $(0,1,1,1)$ against $\vec q_m$ | identical, $\pm W$ |
| the repair of the measured triple | $s=\left(W-\tfrac23S^{2}\right)/3$ | $-0.011\,341$ |
