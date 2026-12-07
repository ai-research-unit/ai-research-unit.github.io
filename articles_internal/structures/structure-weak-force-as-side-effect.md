# __Rank Five From Three: A Doublet Index, Five Ranks From Three, and Two Theorems That Close the Sextet__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** Can the weak force be *created* by the transition that kills the primordial force, rather than being present from the first line? And if it can, what exactly plays the role of creator?

**The answer.**

$$
\boxed{\;
\text{the primordial force dies; the object that kills it carries a doublet index;}
\;}
$$
$$
\boxed{\;
\text{the doublet index is the weak force, born as a side effect of the death.}
\;}
$$

**Three statements carry it, and they have three different statuses.** The rank lemma is a theorem of linear algebra. The two closures of the sextet — one on charge, one on mass — are theorems of the model. **The doublet index is a postulate, and it is the only postulate in the construction.**

**What this note is.** The detailed treatment behind the migration plan's section 3, article 3. It fixes the mechanism, proves the two negative results that make the mechanism the only survivor, prices the postulate, and states what remains open. **What it is not** is a claim that the transition has been derived: it has been *characterised*, which is a smaller and more useful thing.

**Why the phrase "side effect" is the right one.** It is not a softening. **It is a statement about where a group can sit relative to another group**, and the rank lemma below makes it the only possibility.

## 1. The Rank Ledger: Three Is All There Is

**The account, with nothing in it but the corpus's own numbers.**

$$
\dim\mathfrak{su}(4)=15,\qquad \operatorname{rank}\mathfrak{su}(4)=3 .
$$

**The endpoint costs more than the opening balance.**

| item | rank cost |
| --- | --- |
| colour $\mathrm{SU}(3)_c$ | $2$ |
| the abelian factor $\mathrm{U}(1)$ | $1$ |
| $\mathrm{SU}(2)_L$ | $1$ |
| $\mathrm{SU}(2)_R$ | $1$ |
| **endpoint** | $2+1+1+1=\mathbf{5}$ |
| **opening balance** | $\mathbf{3}$ |

**So the endpoint costs five and the account holds three.** That is the whole of the difficulty, and it is one integer against another.

**The two maximal-rank readings spend the same three, which is why they exist.** That is the content of the branching table:

| subgroup | structure | rank | branching of the $\mathbf{15}$ |
| --- | --- | --- | --- |
| $\mathrm{U}(3)$ | one algebra, kernel of $\operatorname{ad}(iD)$ | $3$ | $\mathbf{9}_0\oplus\mathbf{3}_{+4}\oplus\bar{\mathbf{3}}_{-4}$ |
| $\mathrm{S}(\mathrm{U}(2)\times\mathrm{U}(2))$ | $\mathrm{SU}(2)\times\mathrm{SU}(2)\times\mathrm{U}(1)$ | $1+1+1=3$ | $(\mathbf3,\mathbf1)_0\oplus(\mathbf1,\mathbf3)_0\oplus(\mathbf1,\mathbf1)_0\oplus(\mathbf2,\mathbf2)_{\pm2}$ |

**Row one buys colour plus one abelian factor. Row two buys weak-times-weak plus one abelian factor. Neither buys colour *and* weak**, because colour needs $2$ and weak needs $2$, and four exceeds three. **Two ways to spend three ranks, not two halves of five.**

## 2. The Lemma: A Subalgebra Never Outranks Its Algebra

**The statement is one line and it is why the whole note exists.**

> **Lemma.** If $\mathfrak h\subseteq\mathfrak g$ then $\operatorname{rank}\mathfrak h\le\operatorname{rank}\mathfrak g$.

**Proof.** A maximal torus of $\mathfrak h$ is an abelian subalgebra of $\mathfrak g$ consisting of semisimple elements, hence it lies in a maximal torus of $\mathfrak g$. So its dimension is at most $\dim\mathfrak g$'s maximal torus. $\square$

**Consequence, applied twice.**

$$
\operatorname{rank}\mathfrak{su}(4)=3\ \Longrightarrow\ \text{every subalgebra has rank}\le3 ,
$$

**and therefore no chain of breakings, in any order, with any dynamics, from $\mathrm{SU}(4)$ can reach rank five.** Rank is not a dynamical quantity; it is the dimension of a torus, and a torus does not grow when a vacuum chooses a direction.

**The second application is the one that decides the model.** Colour $\times$ weak requires rank five, so **it is not a subalgebra of $\mathfrak{su}(4)$, and no amount of condensation will make it one.**

## 3. Why "Side Effect" Is the Only Reading Left

**The barrier has two readings and the migration takes the second.**

| reading | sentence | status |
| --- | --- | --- |
| the wall | the weak force is not inside $\mathrm{SU}(4)$ | true, and it is a dead end |
| the door | therefore the weak force must arrive from beside $\mathrm{SU}(4)$ | true, and it is a construction |

**Read as a wall, the lemma is a refutation of one sentence.** Read as a door, it is a *proof that any successful story must have the weak force arriving at the transition*, because arriving is the only thing left. **The word for a factor that arrives beside rather than emerging from within is "side effect", and that is the user's word.**

**This inversion is worth stating in the article, because it changes the argument's direction.** A defensive article says "the algebra forbids the naive reading, so we retreat to a postulate". **The correct article says "the algebra forbids the naive reading, therefore the weak force must be born at the transition, and here is the object that bears it".**

## 4. The Mechanism: The Condensate That Carries a Doublet

**The object that does the breaking, and the corpus already has it.**

$$
\Xi\in(\mathbf{4},\mathbf{1},\mathbf{2}),\qquad 4\cdot1\cdot2=8\ \text{complex},\qquad 16\ \text{real components}.
$$

**It has two indices, and each does one job.**

**The $\mathrm{SU}(4)$ index kills.** A vacuum along the lepton line, $\Xi\propto(1,0,0,0)$, breaks

$$
\mathrm{SU}(4)\ \longrightarrow\ \mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L},\qquad 15\to9,
$$

**and the six generators that leave are eaten.** They are the sextet, and the corpus proves it twice over: the adjoint mass matrix $M^2=2v^2[D,[D,\cdot]]$ puts $32v^2$ on the six planes through the lepton line and $0$ on the nine that avoid it, and

$$
\operatorname{ad}(iD):\quad 0^{9}\oplus(+4i)^{3}\oplus(-4i)^{3}
$$

**makes the kernel the nine and the sextet exactly the $\pm4i$ eigenspace.**

**The $\mathbf{2}$ index births.** A scalar that must be a doublet to do its job is a scalar whose condensation simultaneously announces a two-dimensional internal space. **That space is the weak factor**: it is not a fragment of the primordial force, it is a property of the object that killed it.

| what happens | where it lives | rank |
| --- | --- | --- |
| $\mathrm{SU}(4)$ condenses along the lepton line | the $\mathrm{SU}(4)$ index of $\Xi$ | $3$ |
| six leptoquarks eaten, colour and $B-L$ survive | the stabiliser of that line | $2+1$ |
| a two-dimensional internal space appears | the $\mathbf{2}$ index of $\Xi$ | $1$ |
| its chiral half is the second weak factor | the copy structure of the condensate | $1$ |
| **endpoint** | $\mathrm{SU}(3)_c\times\mathrm{U}(1)_{B-L}\times\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ | $\mathbf{3+1+1=5}$ |

**Note what the table does not say.** It does not say the sextet becomes anything. **The sextet is eaten and its mass goes up, not down** — §6 and §7 are the two independent reasons nothing else was possible.

## 5. The Ranks Add Because the Factors Are Independent

**This is the positive content of the construction, and it is the sentence to lead with.**

**Ranks add across independent factors and never across a subgroup relation.**

$$
\operatorname{rank}\bigl(\mathrm{SU}(3)\times\mathrm{U}(1)\times\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R\bigr)=2+1+1+1=5 ,
$$

**whereas for any $\mathfrak h\subseteq\mathfrak{su}(4)$ the same sum would be capped at three.**

**So the arithmetic $3+1+1=5$ is a certificate and not a loophole.** If the weak factors were pieces of the primordial force, five would be unreachable. That the endpoint reaches five is therefore *evidence* that the weak factors sit beside — **that they are separate factors, born with the transition.** "Born as a side effect" and "rank five from rank three" are the same statement in two vocabularies.

## 6. The First Closure: The Charge Theorem

**The temptation, stated in its strongest form.** The sextet is six generators and the weak pair is six generators, so perhaps the sextet recomposes into the pair. Six for six. **The dimension matches and nothing else does.**

$$
\mathfrak m=\mathbf{3}_{+4/3}\oplus\bar{\mathbf{3}}_{-4/3},\qquad Q=\pm\tfrac23\ \text{on every member} .
$$

**Every pair sums to one of three values and never to one.**

$$
Q\in\Bigl\{+\tfrac23,-\tfrac23\Bigr\}\ \Longrightarrow\ Q_{\text{pair}}\in\Bigl\{0,+\tfrac43,-\tfrac43\Bigr\} ,
$$

**so $Q=\pm1$ — the charge of $W^{\pm}$ — is unreachable by any number of sextet states.**

**The specific channel that looks most promising, computed.**

$$
\mathbf{3}_{+4/3}\otimes\bar{\mathbf{3}}_{-4/3}=\mathbf{1}_{0}\oplus\mathbf{8}_{0},
$$

**the colour singlet is neutral identically**, so an $X\bar X$ bound state with $J=1$ has three spin states and **all three are $Q=0$**. Two chiralities give six neutral vectors and no charged one — **the exact opposite of four charged plus two neutral.**

**So the recomposition fails on charge, before any question of dynamics, coupling, or scale.** That is the first closure, and it is a theorem.

**A related check, kept because it is cheap.** If the six additive identities were read as the mixing itself,

$$
T^{L}_{x}=-\tfrac12\bigl(A_{tx}+A_{yz}\bigr),\qquad T^{R}_{x}=-\tfrac12\bigl(A_{tx}-A_{yz}\bigr),
$$

**the coefficients are $\pm\tfrac12$ with $\lvert A_{tx}\rvert=\lvert A_{yz}\rvert$, so $\cos=\sin=1/\sqrt2$ and**

$$
\sin^{2}\theta=0.5\qquad\text{against the observed}\qquad \sin^{2}\theta_W=0.23122 ,
$$

**a factor $2.16$.** The identities are the pair resolution — a canonical rotation inside a $2\times2$ block — and they hold in every basis with no reference to any dynamics. **A formula that is true regardless of what happens cannot encode what happens.**

**Both halves of this deserve print, and together they say one thing**: the identities are exact algebra and useful bookkeeping, and the birth of the weak force is the index, not the sum.

## 7. The Second Closure: The Mass Theorem

**A bound state weighs at least its confinement scale.**

$$
m_{\text{composite}}\ \gtrsim\ \Lambda_{\text{confine}} .
$$

**That is not a dynamical preference; it is what a bound state is.** In QCD the lightest vector is $2.5357\times10^{-20}$ and its constituents are $1.0783\times10^{-20}$ each, so $m_\rho/(2m_q)=1.18$: **the confinement scale is what the mass is made of.**

**In the $\mathrm{SU}(4)$-only model the confinement scale is fixed by experiment.** The sextet is bounded by $K_L\to\mu e$ — the corpus's number, and the corpus is explicit that proton decay does *not* bind this sector because $B$ moves in thirds and the leading operator is dimension nine:

$$
M_X=M_{\mathrm{VR}}\ \gtrsim\ 8.1564\times10^{-15}=8.169\times10^{-15}=8.169\times10^{-15} .
$$

**So any $\mathrm{SU}(4)$-bound object weighs some $10^{-16}$.** A $2.6272\times10^{-18}$ composite would need a confinement scale of order $2.6141\times10^{-18}$, and $\mathrm{SU}(4)$'s scale is already spoken for. **The composite route is short by three and a half decades at best, and the requirement is not "a new group" but "a new scale" — which in four dimensions is a new force.**

**Two independent closures, and they are why the sextet is not the parent of the weak force.** One is about charge, one about mass, and neither can be repaired without changing the particle content.

## 8. The Price: One Postulate, in the Corpus's Own Currency

**What is postulated.** That the transition's condensate is a $(\mathbf4,\mathbf1,\mathbf2)$. Nothing in the fifteen forces that representation.

**Why it is cheap in this corpus specifically.** The scalar sector article says it without hedging: *the corpus cannot derive the scalar content: the scalar sector is the one place in the frame with no algebraic guidance at all.* **So the postulate spends a currency the corpus already spends.** The migration does not open a new debt; it names an existing one as the birth certificate of the weak force.

**What is not postulated, and this is the important list.**

| object | needed? |
| --- | --- |
| a new symmetry group | **no** |
| a new scale $\Lambda$ | **no** |
| a new confining dynamics | **no** |
| a matching rule for $W^{3}_{L},W^{3}_{R}$ | **no** — they are the Cartans of factors that exist from the transition on |
| a new vacuum | **no** — $iD=\operatorname{diag}(-3,1,1,1)$ is the corpus's |

**So the construction adds one line to the ledger and removes a question that the corpus could not answer**: why the weak force exists at all.

## 9. The Mass Ledger: No Scale Conflict

**The weak bosons do not get their masses from $M_{\mathrm{VR}}$.** That was the composite route's error, and it is worth stating plainly because it is where the earlier version of this work went wrong.

$$
m_{W_R}\sim g_R v_C,\qquad m_{W}\sim g\,v,\qquad v=8.0383\times10^{-18},
$$

**with $v_C$ the transition's vacuum value and $v$ the electroweak one.** There is one threshold and not two:

$$
M_{\mathrm{VR}}\ \gg\ v ,
$$

**because the same vacuum of the same field does both jobs.** $\Xi$'s $\mathrm{SU}(4)$ index breaks the primordial force and its $\mathbf 2$ index breaks $\mathrm{SU}(2)_R$, in one event, so the right-handed bosons and the leptoquarks are heavy together.

| scale | what happens | who gets mass |
| --- | --- | --- |
| $M_{\mathrm{VR}}\gtrsim8.169\times10^{-15}$ | $\mathrm{SU}(4)$ dies, sextet eaten, weak factors born, $\mathrm{SU}(2)_R$ breaks | the six leptoquarks, $W_R$, $Z_R$ |
| $v=8.0383\times10^{-18}$ | electroweak breaking | $W$, $Z$ |

**The side effect births the group; the group's masses are supplied downstream.** No object is built from parts a thousand times heavier than itself.

## 10. What Remains Open

**Two questions, and both are honest rather than decorative.**

**Why a doublet.** Why does the condensate carry a two-dimensional index at all? The postulate is admissible, but a postulate that could be *reduced* — if the index were forced by the requirement that the breaking be possible, or by anomaly freedom, or by the fermion content — would be better. **This is the main debt.**

**Why chiral.** Why does the copy index split into $\mathrm{SU}(2)_L\times\mathrm{SU}(2)_R$ rather than giving a single $\mathrm{SU}(2)$? Parity violation requires the split and the group does not supply it. **The corpus has the split as a fact; the construction needs a reason.**

**And one phrasing to fix once, in the articles.** Does the index appear *with* the condensation, or is it *required by* it? "Born at the transition" and "needed by the transition" are different claims, and mixing them is how a characterisation silently becomes a derivation.

## Summary

**The weak force can be born at the transition, and the birth certificate is the doublet index of the object that kills the primordial force.**

**The rank lemma is why it must be so.** $\operatorname{rank}\mathfrak{su}(4)=3$, the endpoint costs $5$, and a subalgebra never outranks its algebra. **So the weak factors are not pieces of $\mathrm{SU}(4)$; they arrive beside it — which is what "side effect" means, and what $3+1+1=5$ certifies.**

**The mechanism is one object with two indices.** $\Xi\in(\mathbf4,\mathbf1,\mathbf2)$: the $\mathrm{SU}(4)$ index breaks and eats the sextet, the $\mathbf{2}$ index is the weak force. **The death and the birth are one event.**

**The sextet cannot do it, twice over.** Charge: $Q=\pm\tfrac23$ sums to $\{0,\pm\tfrac43\}$ and never to $\pm1$, and the colour singlet $X\bar X$ is neutral identically. Mass: a bound state weighs at least its confinement scale, and that scale is $8.169\times10^{-15}$. **Neither closure can be repaired by dynamics.**

**The price is one postulate, paid in a currency the corpus already spends**, and the mass ledger stays the corpus's: $M_{\mathrm{VR}}\gg v$, with the right-handed bosons from $v_C$ and the left-handed ones from $v$.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $\mathfrak{su}(4)$ | The primordial force, dimension $15$, rank $3$ |
| $\mathfrak m$ | The leptoquark sextet, $\mathbf3_{+4/3}\oplus\bar{\mathbf3}_{-4/3}$, $Q=\pm\frac23$ |
| $iD$ | The condensate $\operatorname{diag}(-3,1,1,1)$; $\operatorname{ad}(iD)$ has spectrum $0^{9},(\pm4i)^{3}$ |
| $\Xi$ | The transition's scalar, $(\mathbf4,\mathbf1,\mathbf2)$, $16$ real components |
| $M_{\mathrm{VR}}$ | The transition scale, $\gtrsim8.169\times10^{-15}$ from $K_L\to\mu e$; both breakings happen here |
| $v_C,v$ | The transition and electroweak vacuum values, $v=8.0383\times10^{-18}$ |
| $\sin^{2}\theta_W$ | The electroweak mixing, observed $0.23122$ |

## Further Reading

- [$\mathfrak{su}(4)$ as $\mathfrak{so}(4)$ and Nine More](structure-SU4-SO4-relations.html). The involution behind the twelve-and-nine split, and the dimension count that the first section reproduces.
- [The Adjoint Mass Matrix of the Fifteen: One Number per Plane](../../articles_physics/the-restructuring-of-the-primordial-model-and-the-mass-of-the-six-leptoquarks.html). The $32v^2$ against $0$ that makes the sextet exactly the eaten set.
- [The Leptoquarks: Six States, One Bound, and Why Proton Decay Does Not Bite](../../articles_physics/six-leptoquarks-above-m-c-quantum-numbers-mass-and-the-bound.html). The $8.169\times10^{-15}$ bound that closes the mass route.
- [The Weak Sector Below $M_{\mathrm{VR}}$](../../articles_physics/the-weak-sector-below-m-c-three-neutrals-of-rank-two-a-charged-pair-and-rho-equals-one.html). The three neutral fields that stand unchanged, because the factors exist from the transition on.
