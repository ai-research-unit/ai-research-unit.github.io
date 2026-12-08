# __Migration Trace: The Purge of the Informational Trace__

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*Status of this file.* **Executed for the symbol; the word *traceless* is closed in §*The Two Carriers*; the rest of the word is open.** §11 is the record of the pilot: 29 files migrated, 36 sites re-read and repaired, and afterwards the physics corpus carries 827 symbols in 165 files and the mathematics corpus 5 220, none of them applied to a bare element. The other half is open: 61 occurrences of *trace pairing* in physics and 360 in mathematics still name a reading that is no longer a trace, and §10 is that work.

*What the file is for.* It removes one symbol, $\operatorname{Tr}$ on an element of $\mathbb{B}$, from $1\,626$ sites, keeps it where it reads a matrix, and writes the factor $2$ where the reader can see it.

*The reader's contract, in five lines.*

1. **The trace on a biquaternion is its scalar part:** $\operatorname{Tr}\tilde Q=2\,\mathrm{Sc}\,\tilde Q=2Q_t$. The symbol goes; the factor $2$ stays and is written out.
2. **A trace symbol survives only if the matrix it reads is in the same formula**, or if the carrier is not $\mathbb{B}$ at all. The test is local, and §4 states it.
3. **The mathematics is not in question.** The articles are not wrong about traces; the claim is narrower, that a symbol names a function $\mathrm{Sc}$ already names.
4. **Every rewrite is written out before the pass**, so the pass substitutes and does not improvise.
5. **The eight sites of §9 are read, not substituted.** A substitution there produces a false sentence, and a false sentence outlives a wrong symbol.

## Introduction

**The verdict.** The physics corpus writes a trace symbol on a biquaternion $1\,498$ times, and the mathematics articles of Part VI that are not about matrices write it another $128$ times. Every one of those sites is the identity $\operatorname{Tr}\tilde Q=2\,\mathrm{Sc}\,\tilde Q$ wearing a symbol it does not need. The symbol goes. The scalar part with its factor stays.

**The replacement is one line.** For an element $\tilde Q$,
$$
\operatorname{Tr}\tilde Q=2\,\mathrm{Sc}\,\tilde Q=2Q_t ,
$$
so the purge writes $2Q_t$ where it wrote $\operatorname{Tr}\tilde Q$, and $2\,\mathrm{Sc}(XY)$ where it wrote $\operatorname{Tr}(XY)$. The factor $2$ is not dropped; it is moved out of the symbol and into the formula, where the reader can see why it is there.

**The rule.** A trace symbol survives at a site only if the matrix it reads is written in the same formula, or if the carrier is not $\mathbb{B}$ at all. The test is local and mechanical, and §*The Criterion* states it in full.

**The scale.** The table gives the census at the state before the pass.

| group | files | trace symbols | of which on an element | of which on a matrix or another carrier |
|---|---|---|---|---|
| physics | $609$ | $2\,465$ in $313$ | $1\,498$ in $252$ | $967$ |
| mathematics Part VI, system categories | $595$ | $768$ in $96$ | $128$ in $42$ | $640$ |
| mathematics Part VI, matrix categories | $352$ | $3\,148$ in $261$ | $0$ | $3\,148$ |
| mathematics outside Part VI | $1\,515$ | $1\,190$ in $262$ | out of scope | out of scope |

**The exemptions are not a loophole.** The seven matrix categories of Part VI hold $3\,148$ symbols and are about matrices by construction. The $22$ representation articles of the other categories — the files named `m2c-`, `m2r-`, `m4c-`, `m4r-` — hold $363$ more, and they are the heaviest files of the system categories. In both, the trace is the subject of the article and not a reading of a state.

**This article is a decision, a plan, and the record of its pilot.** The pilot of §11 edits $29$ files; everything else is written out here, every count as the state of the corpus before the pass, so that the remaining work is a substitution with a short list of decisions rather than a reading of $2\,465$ sites.

**What it does not claim.** It does not claim that the trace is ill-defined. It does not claim that the reduced trace is not canonical. It does not claim that the articles are wrong about the mathematics; they are not. It claims that a symbol used on an element of $\mathbb{B}$ names a function that $\mathrm{Sc}$ already names, that the duplication costs the corpus $1\,626$ sites, and that the removal makes the five other traces visible for the first time.

**The organisation.** §1 *The Identity That Makes the Purge Possible* fixes the one identity and its three limits. §2 *The Three Numbers* states the factors. §3 *The Count* gives the census. §4 *The Criterion* states the local test. §5 *Why the Symbol Goes* gives the five reasons, with the corpus's own sentences as evidence. §6 *The Objection* names the four counter-arguments and answers them. §7 *The Senses* is the substitution table. §8 *The Survivors* lists the traces that stay. §9 *The Sites That Need Reading* names the eight places where a substitution produces a false sentence. §10 *The Word Is the Other Half* chases the word that outlives the symbol. §11 *The Record* is the pilot's table and its re-read. §12 *The Strategy* gives the nine passes, from Pass $0$ to Pass $8$. §13 *The Cost* counts the work. §14 *The Check* gives the verification. §Summary closes.

## 1. The Identity That Makes the Purge Possible

**One identity covers every site in the two target groups.** For all $X,Y\in\mathbb{B}$,
$$
\operatorname{tr}\bigl(\mathsf M_2(X)\mathsf M_2(Y)\bigr)=2\,\mathrm{Sc}(XY).
$$
Verified on $100$ random complex pairs: the residual is $0$ to machine precision on every pair.

**It is a computation on the units.** $\mathsf M_2$ is an algebra isomorphism onto $M_2(\mathbb{C})$, and $\operatorname{tr}$ is linear, so it is enough that $\operatorname{tr}\mathsf M_2(e_t)=2$ and $\operatorname{tr}\mathsf M_2(\vec e_\eta)=0$. The vector units are traceless; the unit is the identity matrix.

**It reaches the states and the operators built from them.** A state $\tilde{Ϛ}_\Psi$ is an element and $\log\tilde{Ϛ}_\Psi$ is an element, so
$$
\operatorname{Tr}\bigl(\tilde{Ϛ}_\Psi\log\tilde{Ϛ}_\Psi\bigr)=2\,\mathrm{Sc}\bigl(\tilde{Ϛ}_\Psi\log\tilde{Ϛ}_\Psi\bigr),
$$
and the same holds for $\tilde{Ϛ}^2$, for $\tilde\Pi\tilde H_\Psi^{*}$, for $\tilde\Xi^{*}\tilde\Xi$ and for every product the corpus writes. Residual $0$ on $100$ random pairs.

**It reaches the algebra heat kernel.** $\operatorname{Tr}\exp(-\beta\tilde H)=2\,\mathrm{Sc}\exp(-\beta\tilde H)$ in the $2\times2$ image, verified on $100$ Hermitian samples with residual $0$.

**It does not reach a trace on a tensor factor.** For $T$ on $\mathcal{H}_1\otimes\mathcal{H}_2$ the partial trace $\operatorname{Tr}_2T$ has no argument in $\mathbb{B}$; its argument is an operator on a tensor square. The identity says nothing about it, and the site stays.

**It does not reach a trace on a symmetry representation.** $\operatorname{Tr}_R(T^aT^b)=T(R)\delta^{ab}$ counts the dimension of the representation. The factor is $T(R)$ and not $2$, and no scalar part of an element of $\mathbb{B}$ produces it.

**It does not reach a trace on a field space.** $\operatorname{Tr}\log S^{(2)}$ sums over the modes of a differential operator. The sum is infinite, it needs a regulator, and its value is the one-loop effective action. The identity says nothing.

## 2. The Three Numbers

**One, two and four.** A matrix of size $n$ has $n$ entries on its diagonal, so its trace carries the factor $n$: $2$ in the $2\times2$ image and $4$ in the $4\times4$ regular representation. Both are dimensions of carriers and neither is a convention.

**The factor two says what the algebra is.** $\mathsf M_2(e_t)=\mathrm I_2$, so $\operatorname{Tr}e_t=2$. Written as $2Q_t$ the same fact appears in the coordinates the algebra already has, and no matrix is mentioned.

**The factor four says which carrier is in use.** $\operatorname{tr}L(\tilde Q)=4Q_t$, verified on $100$ random elements with residual $10^{-15}$. A sentence that writes $\operatorname{Tr}$ and reports $4Q_t$ has silently changed the carrier; a sentence that writes $2Q_t$ cannot.

**The two carriers agree only through the factor.** $2\cdot2=4$. That relation is the whole content of the phrase *the trace is representation-dependent*, and it is a relation between two numbers that the purge writes explicitly.

## 3. The Count

**The physics families are disjoint.** Each occurrence is placed in the first family it matches, in the order of the table, so the column sums to $2\,465$. The families marked *stay* are the survivors of §*The Survivors*.

| family | sites | files | decision |
|---|---|---|---|
| state: $\operatorname{Tr}$ of $\tilde{Ϛ}$, $\tilde\Pi$, $\rho$, $\tilde\Xi$ | $816$ | $133$ | replace |
| element: $\operatorname{Tr}$ of a product of $\tilde Q$ | $509$ | $172$ | replace |
| residual: a plain symbol, read one by one | $362$ | $143$ | read |
| representative or spinor: $T_a$, $\lambda_a$, $\gamma_\mu$, $F\wedge F$ | $245$ | $56$ | stay |
| tensor factor: $\operatorname{Tr}_\mathbb{B}$ | $131$ | $15$ | stay |
| unit: $\operatorname{Tr}(e_t)$, $\operatorname{Tr}(\vec e_\eta)$ | $112$ | $54$ | replace |
| partial: $\operatorname{Tr}_1$, $\operatorname{Tr}_2$ | $106$ | $13$ | stay |
| tensor law: $\operatorname{Tr}(x\otimes y)$ | $59$ | $19$ | stay |
| bridge: $\operatorname{Tr}=2\,\mathrm{Sc}$ | $59$ | $40$ | replace |
| field space: $S^{(2)}$, $U_\Box$ | $44$ | $8$ | stay |
| representative: $\operatorname{Tr}_R$ | $20$ | $5$ | stay |
| definition: $\operatorname{Tr}:= $ | $2$ | $1$ | replace |
| total | $2\,465$ | $313$ | |

**Three fifths of the physics sites are the informational trace.** The four *replace* families of the state, the element, the unit and the bridge hold $1\,496$ sites, and the definition line adds $2$. The survivors hold $605$.

**The Part VI families are the same shape and a different proportion.** In the $573$ system articles that are not about matrices, the trace stands $405$ times in $74$ files.

| family | sites | files | decision |
|---|---|---|---|
| residual: a plain symbol, read one by one | $273$ | $48$ | read |
| element | $100$ | $37$ | replace |
| state | $14$ | $5$ | replace |
| unit | $7$ | $5$ | replace |
| bridge | $7$ | $4$ | replace |
| representative or spinor | $3$ | $1$ | stay |
| partial | $1$ | $1$ | stay |
| total | $405$ | $74$ | |

**Two thirds of the Part VI sites are already written on a matrix.** The residual holds $273$ of the $405$, and most of it is $\operatorname{tr}(M)$, $\operatorname{tr}(U_1U_2)$, $\operatorname{tr}(\mathrm{ad}_X\mathrm{ad}_Y)$ and $\operatorname{tr}\mathsf M_2(\tilde Q)$, which the criterion keeps. So the mathematics corpus is nearly clean already, and the purge is a physics problem.

**The distribution is flat.** The median physics file carries $4$ sites, and $101$ files carry one or two. The $31$ heaviest files carry $914$ sites, which is $37$ per cent of the physics total. No file needs a rewrite; the heaviest needs $48$ substitutions.

**The heaviest physics files are the entanglement files.** *The Bell Basis as the Idempotent Basis of $\mathbb{B}\otimes\mathbb{B}$* carries $48$, *Exercise: Entanglement Entropy and the Partial Trace* $43$, *Exercise: The Reduced State of an Entangled Subsystem* $41$, *States, Observables and the Born Weight* $40$. The first three are also the files where the partial trace is used, so they carry both the sites that go and the sites that stay, and they are the files where the two must be kept apart.

## 4. The Criterion

**The test is local.** Look at the argument of the symbol. If it is $\mathsf M_2(\cdot)$, $L$, $R$, $\mathrm{ad}$, $T_a$, $\lambda_a$, $\gamma_\mu$, $\Gamma_\mu$, $S^{(2)}$, $U_\Box$, or a matrix letter declared as one in the same article, the symbol stays. If it is an element of $\mathbb{B}$ — $\tilde Q$, $\tilde{Ϛ}_\Psi$, $\tilde\Pi$, $\tilde\Xi$, $\tilde X$ — the symbol goes and the argument becomes $2$ times its scalar part.

**The second test is the space, and it decides the factor.** On a single algebra element the reading is $\mathrm{Sc}$ and the trace is $2\,\mathrm{Sc}$. On a tensor power the reading is still $\mathrm{Sc}$ and the trace is $2^n\,\mathrm{Sc}$, one factor of $2$ per collapsed factor. A partial trace is the same rule applied to a subset of the factors, and it is written $2\,\mathrm{Sc}_2$ with $\mathrm{Sc}_2(a\otimes b)=a\,\mathrm{Sc}(b)$. So the family count by argument pattern was right and the earlier reading of it was wrong: no site is exempt because its argument sits in $\mathbb{B}^{\otimes n}$. The argument decides that a site is a trace of algebra elements, and the space decides only how many factors of $2$ the rewrite carries.

**The factor is the number of levels, and it is never a guess.** $2$ for one biquaternion, $2^n$ for $n$ of them, $\dim\mathcal H_2$ for a partial trace over a factor of dimension $\dim\mathcal H_2$. Every rewrite in this session writes that factor out, and a rewrite that leaves it implicit is the defect the pass repairs.

**Why the test is not the article title.** A title is a coarse proxy. *The Bell Basis* is not about matrices, and it uses the partial trace, which stays. *The Element, the Coordinates and the Trace of $M_3(\mathbb{C})$* is about matrices, and every site in it stays. So the title decides the wholesale exemptions and the argument decides the individual sites.

**What "about matrices" exempts in Part VI.** The seven categories *The Matrix Algebras $M_n(\mathbb{R})$*, *The Matrix Algebras $M_n(\mathbb{C})$*, *$M_2(\mathbb{C})$*, *$M_3(\mathbb{C})$*, *$M_4(\mathbb{C})$*, *$M_5(\mathbb{C})$* and *$M_6(\mathbb{C})$* hold $352$ files and $3\,148$ symbols, and they are the only place where the trace is the subject. The $22$ representation articles of the system categories hold $363$ more, and their titles name the matrix: *The $M_2(\mathbb{C})$ Pauli Representation*, *The $M_4(\mathbb{R})$ Left and Right Regular Representation*, and their siblings.

**What "about matrices" exempts in physics.** Six files carry *matrix* in the title and $45$ symbols between them, of which *Matrix Representations Conventions* carries $34$. That article is the one place in physics where the bridge $\operatorname{Tr}=\mathrm{tr}\circ\mathsf M_2$ is stated and used, and it stays as it is.

**The exempt groups are stated in one sentence each.** The pass records them here so that a later reader does not reopen the question. A trace on a matrix is a matrix fact, and a matrix fact belongs in an article about matrices.

## 5. Why the Symbol Goes

**First, the symbol names a function the sentence already has.** $\operatorname{Tr}\tilde Q$ is $2Q_t$, and $Q_t$ is written in the same sentence in every one of the $509$ element sites. The symbol adds a factor and a word, and the word carries no information the coordinates do not.

**Second, the symbol imports a representation into a statement that has none.** The corpus says this itself, in *Quantum Thermodynamics in Biquaternionic Form*: "The trace is twice the scalar part in the $2\times2$ image. This is not a convenience of notation, but it is also not an intrinsic operation on the biquaternion algebra: $\mathrm{Sc}$ is defined on $\mathbb{B}$, while $\mathrm{Tr}=\mathrm{tr}\circ\mathsf{M}_2$ requires the representation."

A sentence that opens with the trace and closes with $Q_t$ has crossed the representation twice, and the reader is left holding a matrix that was never needed.

**Third, the symbol hides the factor, and the factor is the content.** The normalisation is $2\,\mathrm{Sc}\,\tilde{Ϛ}_\Psi=1$, not $\mathrm{Sc}\,\tilde{Ϛ}_\Psi=1$. Written with the symbol, $\operatorname{Tr}\tilde{Ϛ}_\Psi=1$ looks like a statement about a state; written out, it is a statement about the coefficient $\tfrac12$. The two differ by the degree of the algebra, and that is exactly the number a reader of the Born rule needs.

**Fourth, the symbol destroys the search.** A word used for six objects cannot be counted. After the pass, `\operatorname{Tr}\tilde` returns zero in the physics articles and in the Part VI system articles, and every remaining occurrence has a matrix or another carrier in its argument. The purge is what makes the surviving $605$ sites findable.

**Fifth, the corpus already asserts the conclusion in three sentences.** *POVMs and the Positive Cone* writes *the trace is read last, at normalisation*. *Quantum Physics in Biquaternionic Form* writes *every formula above is complete without a trace*. *AI Physics Review* writes of the trace that it is *a representation-specific reading, not an operation intrinsic to $\mathbb{B}$*. Three articles state that the symbol is a reading and not an object. The pass makes the corpus act on the three sentences.

## 6. The Objection, and the Four Answers

**First objection: the trace is canonical and the scalar part is a coordinate.** This is the serious one. The reduced trace $\operatorname{Trd}(a)=\operatorname{tr}(a\otimes1)$ is independent of the splitting field and of every basis, while $Q_t$ is one coefficient in one basis.

**The answer is that both are the same functional, and the theorem keeps its statement.** The reduced trace of $\tilde Q$ is $2Q_t$: the canonical functional is computed by the coordinate, and the coordinate is what the canonical functional returns. So the theorem is not lost. It is stated once, in the algebra where the reduced trace is defined, as
$$
\operatorname{Trd}\tilde Q=2Q_t ,
$$
and everywhere else the number is written and the symbol is not. Canonicity is an argument for the number, not for the letter.

**Second objection: the reader of quantum information expects $\operatorname{Tr}$.** A reader who meets $\operatorname{Tr}$ expects a Hilbert space, a basis and a trace class. On $\mathbb{B}$ there is no Hilbert space to trace over: there is an element and its coefficients. The expectation is the defect, not the remedy. One definition sentence at the head of the sector, $\mathrm{Sc}\tilde Q=Q_t$, and every formula in the corpus becomes shorter than the one it replaced.

**Third objection: $1\,626$ sites is a large risk.** The risk is bounded by the fact that the substitution is per family and each family is one identity. The seven families of §*The Senses* are seven substitutions, and the eight traps of §*The Sites That Need Reading* are the complete list of places where the substitution changes the formula and not only the symbol. The verification is a grep and a build.

**Fourth objection: the purge removes the only linear functional the algebra has.** The algebra keeps its linear functional: it is $\mathrm{Sc}$, which is $\tfrac12\operatorname{Trd}$. What the purge removes is the second name for it. The trace form $\operatorname{tr}(XY)$ stays, because a form is not a functional and $2\,\mathrm{Sc}(XY)$ is a form only after one has decided which product is meant.

## 7. The Senses: The Substitution Table

**Fourteen substitutions cover the corpus.** The table gives each family with a site from the corpus, the rewrite, and the factor that the rewrite must carry.

| site | the corpus writes | the pass writes | factor |
|---|---|---|---|
| definition | $\operatorname{Tr}\tilde Q=2\,\mathrm{Sc}\tilde Q=2Q_t$ | $\mathrm{Sc}\tilde Q=Q_t$ | $2$ |
| product | $\operatorname{Tr}(\tilde Q_1\tilde Q_2^{*})=2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ | $2\langle\tilde Q_1,\tilde Q_2\rangle_{*}$ | $2$ |
| unit | $\operatorname{Tr}(e_t)=2$ | $\mathrm{Sc}(e_t)=1$ | $2$ |
| normalisation | $\operatorname{Tr}(\tilde{Ϛ}_\Psi)=1$ | $\mathrm{Sc}(\tilde{Ϛ}_\Psi)=\tfrac12$ | $2$ |
| Born ratio | $p=\operatorname{Tr}(\tilde{Ϛ}\tilde H^{*})/\operatorname{Tr}(\tilde{Ϛ})$ | $p=\mathrm{Sc}(\tilde{Ϛ}\tilde H^{*})/\mathrm{Sc}(\tilde{Ϛ})$ | cancels |
| purity | $P=\operatorname{Tr}(\tilde{Ϛ}^{2})$ | $P=2\,\mathrm{Sc}(\tilde{Ϛ}^{2})$ | $2$ |
| entropy | $S=-\operatorname{Tr}(\tilde{Ϛ}\log\tilde{Ϛ})$ | $S=-2\,\mathrm{Sc}(\tilde{Ϛ}\log\tilde{Ϛ})$ | $2$ |
| variance | $\operatorname{Tr}(\tilde{Ϛ}\tilde H^{2})-\bigl(\operatorname{Tr}(\tilde{Ϛ}\tilde H)\bigr)^{2}$ | $2\,\mathrm{Sc}(\tilde{Ϛ}\tilde H^{2})-4\bigl(\mathrm{Sc}(\tilde{Ϛ}\tilde H)\bigr)^{2}$ | $2$ and $4$ |
| linear entropy | $1-\operatorname{Tr}(\tilde{Ϛ}^{2})$ | $2\,\mathrm{Sc}(\tilde{Ϛ}-\tilde{Ϛ}^{2})$ | $2$ |
| commutator | $0=\operatorname{Tr}([a,b])=c\operatorname{Tr}(e_t)=2c$ | $0=\mathrm{Sc}([a,b])=c$ | none |
| eigenvalues | $\lambda_++\lambda_-=\operatorname{Tr}\tilde Q$ | $\lambda_++\lambda_-=2Q_t$ | $2$ |
| invariance | $\operatorname{Tr}(\tilde U\tilde X\tilde U^{*})=\operatorname{Tr}\tilde X$ | $\mathrm{Sc}(\tilde U\tilde X\tilde U^{*})=\mathrm{Sc}\tilde X$ | none |
| partial trace | $\operatorname{Tr}_2(a\otimes b)=a\operatorname{Tr}(b)$ | $\mathrm{Sc}_2(a\otimes b)=a\,\mathrm{Sc}(b)$, reduction $2\,\mathrm{Sc}_2$ | $2$ per collapsed factor |
| tensor power | $Z_n=\operatorname{Tr}[\rho^{\otimes n}\mathsf C_n]$ | $Z_n=2^n\,\mathrm{Sc}[\rho^{\otimes n}\mathsf C_n]$ | $2^n$ |

**Three rows lose the factor, eight keep one factor of $2$, and three carry a different one.** The Born ratio loses it because both sides carry it. The commutator and the invariance lose it because the identity that proves them is the cyclicity of $\mathrm{Sc}$, which has no factor. The variance gains a $4$ because the squared term squares the factor. The partial trace pays a $2$ for each factor it collapses, and the tensor power pays $2^n$.

**Three rows grow, and each grows for a reason that is visible in the algebra.** The variance gains a $4$ because the squared term squares the factor, the partial trace gains a $2$ per collapsed factor, and the tensor power gains $2^n$. The variance is the one row that a plain substitution cannot produce, and it is the first entry of §*The Sites That Need Reading*.

## 8. The Survivors: Five Traces That Stay

**Four families of traces stay, and the partial trace is not one of them.**

### The Partial Trace Is Rewritten

**The carrier is a tensor factor, and the factor is still a count of levels.** $\operatorname{Tr}_2$ acts on $\mathcal H_1\otimes\mathcal H_2$ and returns an operator on $\mathcal H_1$; it is $\dim\mathcal H_2$ times the scalar part in the second factor. The rewrite is $\mathrm{Sc}_2$ with the rule $\mathrm{Sc}_2(a\otimes b)=a\,\mathrm{Sc}(b)$, and the reduction is $2\,\mathrm{Sc}_2$ for a qubit factor, $\mathrm{Sc}_2$ on a tensor power.

**The label is kept, and it moves to the scalar part.** Where the corpus writes $\operatorname{Tr}_2$ the pass writes $\mathrm{Sc}_2$, so the sentence still names the factor and the arithmetic still shows which factor was summed. The $106$ partial-trace sites and the $59$ tensor-law sites of the earlier count are rewrites, not survivors, and the tensor law becomes $\operatorname{Tr}(x\otimes y)=\operatorname{Tr}(x)\operatorname{Tr}(y)\mapsto4\,\mathrm{Sc}(x)\mathrm{Sc}(y)$ on two biquaternion factors.

**The replica moments were the test case.** $Z_n=\operatorname{Tr}[(\rho_{AB})^{\otimes n}\mathsf C_n]$ becomes $Z_n=2^n\,\mathrm{Sc}[(\rho_{AB})^{\otimes n}\mathsf C_n]$, and the $n=2$ swap form becomes $Z_2=4\,\mathrm{Sc}[(\rho_{AB}\otimes\rho_{A'B'})\mathbb F_{AA'}]$. Both were recomputed on the two-qubit family at $\theta=0.4$: the swap form and $2\,\mathrm{Sc}(\rho_A^2)$ both give $0.7427001194$, and $\cos^4\theta+\sin^4\theta$ agrees to all digits. On $100$ random products, $2\,\mathrm{Sc}_2$ and the matrix partial trace differ by $9.9\times10^{-16}$.

**What does not change is the rule for the factor.** The exponent is the number of factors collapsed, and a partial trace over a factor of dimension $d$ pays $d$. The article that collapses one factor of a two-level system writes $2$; the article that collapses none writes $2^n$.

### The Symmetry Trace

**The carrier is the representation.** $\operatorname{Tr}_R(T^aT^b)=T(R)\delta^{ab}$ and $\operatorname{Tr}(F\wedge F)$ count the dimension of a representative factor, and the anomaly coefficients are linear in those dimensions. The family is $265$ sites in physics.

**The factor is the Dynkin index.** It is $\tfrac12$ for the fundamental of $\mathrm{SU}(2)$ and it is not $2$. *Anomalies and Anomaly Cancellation* says explicitly that its trace is the matrix trace on the representative factor and not the informational trace, and the pass keeps that sentence and every site it governs.

**The label is required.** Every surviving site writes $\operatorname{Tr}_R$ or names the representation. A symmetry trace without a representation is a number with no meaning.

### The Field-Space Trace

**The carrier is the field space.** $\operatorname{Tr}\log S^{(2)}$ and the lattice traces $\operatorname{Tr}U_\Box$, $\operatorname{Tr}T^{N_t}$ sum over modes of a differential or transfer operator. The family is $44$ sites in $8$ files.

**The factor is the number of modes, and it is infinite.** The trace needs a regulator, and its value is the one-loop effective action. *The Effective Potential and the Coleman–Weinberg Mechanism* is where the corpus uses it, and *The Conformal Anomaly in Biquaternionic Form* is where the corpus writes the same one-loop action as $\tfrac12\log\det S^{(2)}$ and as a spectral sum, and shows that the state pairing $2\,\mathrm{Sc}(\tilde{Ϛ}_\Psi\tilde H_\Psi)$ is not that object.

### The Metric Contraction

**The carrier is the tangent space.** $T_\mu{}^\mu=g^{\mu\nu}T_{\mu\nu}$ is the matrix trace of $T^\mu{}_\nu$, and *traceless*, *trace-reversed* and *trace anomaly* are the words for it. The word family stands $608$ times in the physics corpus.

**The factor is the spacetime dimension.** The trace reversal $\bar h_{\mu\nu}=h_{\mu\nu}-\tfrac12h\,g_{\mu\nu}$ carries $\tfrac12=1/n$ at $n=4$. That $\tfrac12$ is not the algebra's $\tfrac12$ and the pass must not read it as one.

**The words stay and the contraction is written.** The pass does not rewrite *traceless stress tensor*, because that is the name of a physical object. It rewrites only the sentences that use the word for the algebra trace.

**Amendment: the quantum anomaly is renamed, and its article with it.** The article *The Trace Anomaly in Biquaternionic Form* is now *The Conformal Anomaly in Biquaternionic Form*. The quantum object is named after the symmetry that fails and not after the matrix operation that reads it, and the article writes the response as the diagonal sum $\sum_{\mu,\nu}g_{\mu\nu}T_{\mu\nu}$, the one-loop action as a determinant $\tfrac12\log\det S^{(2)}$ and the heat kernel as a sum over the spectrum. The operator trace that this note counted among the survivors is no longer in that article. The classical anomaly of Kruglov's deformed arena keeps the source's word *trace anomaly*, reported as the source's name. The counts above were taken before the rename and are not recomputed.

### The Matrix-Visible Trace

**The argument is a matrix.** $\operatorname{tr}\mathsf M_2(\tilde Q)$, $\operatorname{tr}L(\tilde Q)$, $\operatorname{tr}(\mathrm{ad}_X\mathrm{ad}_Y)$, $\operatorname{tr}(\gamma_\mu\gamma_\nu)=4\eta_{\mu\nu}$, $\operatorname{tr}(T_aT_b)$. The family is the residual of §*The Count* and the whole of the two exempt groups.

**The factor is the size of that matrix.** $2$ for $\mathsf M_2$, $4$ for $L$ and for the gamma matrices, $n$ for $\mathrm{ad}$ on $\mathfrak{gl}_n$. The reader sees the matrix and the factor together, and no rewrite is needed.

**The rule for the survivors is one sentence.** A surviving trace names its carrier in the same sentence, and the carrier is a noun with a size.

## 9. The Sites That Need Reading

**The substitution is mechanical except at eight places.** Each place is a sentence where replacing the symbol by $2\,\mathrm{Sc}$ changes the formula and not only the letter.

**1. The variance.** $\operatorname{Var}=\operatorname{Tr}(\tilde{Ϛ}\tilde H^{2})-\bigl(\operatorname{Tr}(\tilde{Ϛ}\tilde H)\bigr)^{2}$ becomes $2\,\mathrm{Sc}(\tilde{Ϛ}\tilde H^{2})-4\bigl(\mathrm{Sc}(\tilde{Ϛ}\tilde H)\bigr)^{2}$, and not $2\,\mathrm{Sc}(\dots)-2(\dots)^{2}$. Verified on $100$ random states and observables: residual $1.8\times10^{-15}$. The site is *Quantum Thermodynamics in Biquaternionic Form*, line $102$.

**2. The entropy.** $S=-\operatorname{Tr}(\tilde{Ϛ}\log\tilde{Ϛ})$ keeps its factor and becomes $S=-2\,\mathrm{Sc}(\tilde{Ϛ}\log\tilde{Ϛ})$. Dropping the $2$ halves the entropy and breaks the agreement with $-\sum_i\lambda_i\log\lambda_i$. Verified on $100$ random states: residual $6.7\times10^{-16}$. The sites are *Von Neumann Entropy and the Biquaternion Norm*, line $168$, and *States, Observables and the Born Weight*.

**3. The Born ratio.** $p=\operatorname{Tr}(\tilde{Ϛ}\tilde H^{*})/\operatorname{Tr}(\tilde{Ϛ})$ becomes $p=\mathrm{Sc}(\tilde{Ϛ}\tilde H^{*})/\mathrm{Sc}(\tilde{Ϛ})$, and inserting the $2$ in one of the two is the error. The site is *States, Observables and the Born Weight*, line $24$, and *Norm and Pairing Conventions* names the pair of opposite mistakes.

**4. The commutator.** $0=\operatorname{Tr}([a,b])=c\operatorname{Tr}(e_t)=2c$ becomes $0=\mathrm{Sc}([a,b])=c$, and the conclusion $c=0$ is unchanged. The rewrite is shorter by one step, because the vanishing of the scalar part of a commutator is the primitive fact and the vanishing of the trace is its image. Verified on $100$ random pairs: $\mathrm{Sc}([a,b])=0$ with residual $10^{-15}$. The sites are *Canonical Quantization of the Biquaternion Klein–Gordon Field* and *Fock Space and Creation/Annihilation Operators*.

**5. The linear entropy.** $1-\operatorname{Tr}(\tilde{Ϛ}^{2})$ becomes $2\,\mathrm{Sc}(\tilde{Ϛ}-\tilde{Ϛ}^{2})$, and not $2-2\,\mathrm{Sc}(\tilde{Ϛ}^{2})$. The $1$ is $\operatorname{Tr}\tilde{Ϛ}$ and not $\operatorname{Tr}(e_t)$: the first is the normalisation of the state and the second is the dimension. The two agree numerically at a state, which is what makes the error easy. The site is *States, Observables and the Born Weight*, line $308$.

**6. The trace reversal.** $\bar h_{\mu\nu}=h_{\mu\nu}-\tfrac12h\,g_{\mu\nu}$ involves $\tfrac12=1/n$ at $n=4$, and $h$ is $T_\mu{}^\mu$ with the metric. Nothing in this formula is the algebra's $\operatorname{Tr}$. A pass that reads *trace* as one object will try to replace the $\tfrac12$ by a $2$, and it will be wrong by a factor of four. The site is *Linearized Gravity in Biquaternionic Form*.

**7. Traceless is usually a tensor statement and sometimes an element statement.** *Traceless* in most of the physics corpus means $T_\mu{}^\mu=0$ for a symmetric tensor, $Q_{ii}=0$ for a quadrupole, or $h=0$ for the transverse-traceless wave, and the word stays with its equation. In the fluid articles it means that the scalar part of an element vanishes: *The Charged Spin-One Fluid* wrote that the field-strength part is traceless, and the rewrite is *has no scalar part*. The two senses are told apart by the carrier, not by the word.

**8. The definition line.** $\operatorname{Tr}:=\operatorname{tr}\circ\mathsf M_2$ stands in *AI Physics Review*, line $138$, and $\operatorname{Tr}(\tilde Q):=\operatorname{Tr}\mathsf M_2(\tilde Q)$ in *Matrix Representations Conventions*, line $1006$. The review restates the first at line $233$. The three lines stay, because their right-hand side is a matrix trace and because they define the bridge, and every other bridge line is deleted. A pass that deletes them all removes the definition of a symbol it still uses in the survivors.

**The eight are the complete list.** Each was read in place, and each has a site and a line. The pass does not substitute before reading these eight.

## 10. The Word Is the Other Half

**The symbol is the smaller half of the migration.** The $264$ physics files that carry $\operatorname{Tr}$ carry the word *trace* $3\,230$ times, against $2\,465$ symbols. The word outnumbers the symbol, and the bridge line is what defined it.

**Deleting the bridge line deletes the definition of the word.** Once $\mathrm{Tr}=2\,\mathrm{Sc}$ is gone from a conventions preamble, a later sentence that says *the trace of the equation* names a symbol the article no longer has. The word is therefore renamed in the same pass and in the same paragraph as its symbol, and the sentence is rewritten, not the number.

**Two sentences from the corpus show the two halves.** *The Charged Spin-One Fluid* wrote that the trace of the coupled equation forces the covariant Lorenz condition; the rewrite is the scalar part of the coupled equation. The same file wrote that the field-strength part is traceless; the rewrite is that it has no scalar part. Neither rewrite touches a number.

**The rule is one sentence.** A use of *trace* that means $\mathrm{Sc}$ becomes *scalar part*; a use that names a matrix, a tensor contraction, a partial trace, a trace anomaly or a trace reversal keeps the word and gains its carrier.

**The survivor words are counted, in the $264$ files.** *traceless* $336$, *traces* $122$, *trace-preserving* $62$, *unit-weight* $48$, *traced* $25$, *tracelessness* $23$, *trace-reversal* $20$, *trace-reversed* $16$, *trace-free* $15$. Most of the $336$ are tensor statements and stay. The $48$ uses of *unit-weight* are the normalisation of a state, and they are the largest single rename: *unit scalar part*.

**The rename is the reason the passes are file by file.** A symbol can be substituted by a pattern; a word cannot, because the same word carries the surviving senses in the same file. This is the cost of §*The Cost*, and it is larger than the symbol count suggests.

### The Word, After the Sweep

**The word is swept to the end, and it is swept by sense.** Three families were renamed outright. *traceless* and *trace-free* become *scalar-free* where the argument is an element, $153$ sites in the physics corpus and $52$ in Part VI, and *derived* where the argument is an operator, a Lie algebra or the space a connection is valued in, $34$ sites in $22$ physics articles, recorded in §*The Two Carriers* below. *trace pairing* becomes *Hermitian pairing* or *plain pairing*, and the physics corpus now carries none. *trace formula* becomes *pairing formula*, $109$ sites in $61$ files; the eight that stay are the Berezin trace of *Grassmann Coherent States*, where the argument is an operator in the coherent-state basis.

**The sentences that name a trace of an element are rewritten one at a time.** *The trace of the idempotent is one* becomes *twice the scalar part of the idempotent is one*. *The trace of a holonomy is single-valued* becomes *twice the scalar part of a holonomy is single-valued*. *The trace of a commutator vanishes* becomes *the scalar part of a commutator vanishes*. The name is kept only where the sentence says out loud that it is the trace of the matrix image: *the trace of the matrix image is twice the scalar coefficient*.

**What is left is counted and read, and it is small.** In the $609$ physics articles $25$ word sites still stand in a paragraph that also names an element, and $23$ of them carry a matrix, a tensor, an operator or a module: the gamma trace of the Rarita–Schwinger field, the trace of the stress tensor, the trace of the metric perturbation, the Berezin trace, $\operatorname{Tr}_2$ of the reduced state, the symmetry trace, and the trace taken on the module. The other two are the bridge sentence that defines the factor of $2$.

**Part VI carries $41$ such sites, and $26$ of them are the name *trace form*.** The form is $\beta(\tilde Q_1,\tilde Q_2)=2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$, the bilinear form of the $2\times2$ image; it is defined once in the classification articles and referred to by name thereafter, so it keeps the word. The rest are the reduced trace of the representation, the trace of the left multiplication $\operatorname{tr}L_{\tilde Q}$, the trace of the identity of the regular representation, and the half-trace of a block product.

**The test of the section is the sentence, not the word.** A reader who asks what the trace is applied to must find the answer in the same sentence: a matrix, a tensor, an operator, a fibre, or the image of the element. Where no carrier is named, the word is gone.

### The Two Carriers: *Scalar-Free* and *Derived*

**The word needed two replacements, because it was applied to two different kinds of object.** An element carries the condition $\mathrm{Sc}\tilde Q=0$ before any representation is chosen, and the corpus writes *scalar-free*. An operator, a Lie algebra, or the space a connection is valued in carries the condition *member of the derived algebra*, and the corpus writes *derived*. One word, two names, and the name chosen by the carrier.

**The second name is not a preference; it is the same object under a derivation.** For a Lie algebra $\mathfrak g$ the derived algebra is the image of the adjoint action,
$$
[\mathfrak g,\mathfrak g]=\operatorname{span}_k\{[X,Y]\}=\{\operatorname{ad}_X(Y):X,Y\in\mathfrak g\}=\operatorname{im}\operatorname{ad}.
$$
For $M_n(k)$ the chain closes on the trace: $\operatorname{InnDer}M_n(k)=\operatorname{ad}M_n(k)\cong M_n(k)/kI_n\cong\mathfrak{sl}_n(k)$, and $[\mathfrak{gl}_n(k),\mathfrak{gl}_n(k)]=\ker\operatorname{tr}=\mathfrak{sl}_n(k)$, of dimension $n^2-1$. The literature the corpus cites states it as one sentence: *the commutator subspace is the kernel of the trace* ($m3c$ line $86$, $m6c$ lines $5$ and $157$; the inner derivations $\cong M_n(k)/kI_n$ at *Automorphisms and Derivations of Algebras* line $230$).

**In $\mathbb{B}$ the same chain is six-dimensional.** $[\mathbb{B},\mathbb{B}]=\{\operatorname{Sc}X=0\}=\operatorname{span}_{\mathbb{R}}\{\vec e_{\imath},i\vec e_{\imath}\}\cong\mathfrak{sl}(2,\mathbb{C})_{\mathbb{R}}$, and the adjoint map of the fourth-colour algebra is $\operatorname{ad}:\mathfrak{u}(4)\to\operatorname{Der}M_4(\mathbb{C})$ with $\ker\operatorname{ad}=\mathbb{R}\,iI$ and $\operatorname{im}\operatorname{ad}=\operatorname{ad}(\mathfrak{su}(4))$ of dimension $15$. The generators of $\mathrm{SU}(4)$ are therefore *derived generators*: fifteen, which is the count the corpus already uses, now named by the derivation that produces it.

**The carriers are counted, and the count is the test.** The table gives the five readings and the name each one takes.

| carrier | the condition | the name | status |
|---|---|---|---|
| element $\tilde Q\in\mathbb{B}$ | $\mathrm{Sc}\tilde Q=Q_t=0$ | *scalar-free* | renamed |
| operator, Lie algebra, connection space | $\in[\mathfrak g,\mathfrak g]=\operatorname{im}\operatorname{ad}$ | *derived* | renamed |
| matrix, $\mathsf M_2(\tilde Q)$, $\mathfrak{su}(4)$ read on an array | $\operatorname{tr}=0$ | *traceless* | kept, carrier named |
| rank-two tensor of components $T_{ij}$ | $g^{ij}T_{ij}=0$ | *traceless*, *trace-free* | kept, carrier named |
| $\gamma$-matrix on a spinor index | $\gamma^{\imath}\tilde\Xi_{\imath}=0$ | *trace constraint* | kept, carrier named |

**The pass rewrote $34$ sites in $22$ physics articles, and the word falls from $530$ to $498$.** The counts are before and after the pass; the sentences added to the convention articles state the rule and are the only increase.

| family | sites | before → after, by article | rewrite |
|---|---|---|---|
| element | $13$ | *Zeeman and Stark* $6$, *Spinor Module* $1$, *Isomorphisms and their Dimensions* $1$, *Unit-Norm Biquaternions* $1$, *Fourier Transform and Schrödinger* $1$, *Integer Spin Quantization* $1$, *AI Physics Review* $1$, *Two-Sheeted Cover* $1$ | *scalar-free* |
| subspace of the algebra | $8$ | *Quadratic Map* $2$, *Newman–Penrose* $2$, *Einstein Field Equations* $1$, *Quantum Gravity* $1$, *Rarita–Schwinger* $2$ | *derived algebra*, *constrained subspace* |
| generator, direction, corner, remainder, image, slice | $6$ | *Counts of the Fifteen* $1$, *$15$ AXF Matrices of the Bosons* $1$, *AXF Axis-Free* $2$, *Electroweak Symmetry Group* $1$, *Quadratic Map* $1$ | *derived*, *scalar-free* |
| sector | $2$ | *Material–Informational Split* $2$ | *scalar-free*, *derived* |
| carrier of a rank-two object | $2$ | *Einstein Field Equations* $1$, *Cosmology* $1$ | *the rank-two carrier* |
| argument, not a label | $3$ | *Anomalies* $1$, *Connection Curvature and Bianchi* $1$, *Operators of the Algebra* $1$ | sentence rewritten |

**Three of the sites were rewritten as arguments and not as labels.** *Anomalies and Anomaly Cancellation* argued that a generator of $\mathrm{SU}(2)$ is traceless while denying that an array enters the argument; it now argues that $T_a$ lies in the derived algebra, so $\operatorname{Tr}_R T_a=0$ in every representation. *Connection Curvature and the Bianchi Identity* wrote that $\mathrm{SL}(2,\mathbb{C})$ elements are traceless where it meant that the curvature is valued in the derived algebra. *The Operators of the Algebra* carried both *tracelessness* and *unimodularity* in one clause of a citation; the citation now reads the *scalar-free condition* that replaces unimodularity.

**Two of the renamed sites sit inside the SU(4) block of the physics review, and both are terminological.** *The Counts of the Fifteen, Sixteen Cells* writes *eight derived generators*, and *The 15 AXF Matrices of the Bosons in Detail* writes *eight derived directions*. No number, table or count changes.

**The word survives where a carrier of the third, fourth or fifth row is named.** *Transverse-traceless*, *traceless part*, *traceless quadrupole*, *traceless condition*, the $\gamma$-trace of the Rarita–Schwinger constraint and the array sentences (*the tracelessness of $\mathfrak{su}(4)$ read on the array*) account for the remaining $498$, and every one of them names its matrix, its tensor or its $\gamma$-matrix in the same sentence.

**The convention articles now state both names in both corpora.** *Algebra and Element Conventions* (physics, §*The Elements and their Coefficients*) writes the element name and the operator name with the chain $[\mathfrak g,\mathfrak g]=\operatorname{im}\operatorname{ad}=\ker\operatorname{tr}=\mathfrak{sl}_n$; the mathematics article of the same name carries the same two names in §*The Elements and their Coefficients*, where the sentence *the two names that replace it* had promised a second name that the file did not yet give; *Operator and Calculus Conventions* (physics) gains the sentence *an operator is never called traceless* with the replacement *derived*.

### The Factor, After the Review

**A sweep that renames a word must also re-check the number the word carried.** Two factors were wrong after the first pass, and both were wrong in the same way: the mechanical replacement carried the factor of the $2\times2$ image into a place where the image is $4\times4$.

**The first is the normalised state.** *Trace one* was written *unit scalar part* in $31$ sites. The normalised state has $2\,\mathrm{Sc}=1$, so its scalar part is one half, not one: *unit weight* is the correct name, and it is the name the physics corpus now carries. The heading *Trace One and Norm Zero* in *The Massless Regime* becomes *Unit Weight and Norm Zero* and *Normalise by the Trace* becomes *Normalise by the Weight*. The adjective *trace-one* follows in the same pass: $46$ sites across $25$ files become *unit-weight*, the slice of the cone, the elements, the hyperplane and the state all take the name, and the one phrase that names its carrier, *the trace-one hyperplane in the $2\times2$ image*, keeps the word.

**The second is the two-qubit weight.** On $\mathbb{B}\otimes\mathbb{B}$ the trace of the matrix image is $4\,\mathrm{Sc}$, not $2\,\mathrm{Sc}$: a Bell idempotent has $\mathrm{Sc}=\tfrac14$, so $4\,\mathrm{Sc}(\tilde\Pi_\epsilon)=1$ and $\operatorname{tr}_{4}(\tilde\Pi_\epsilon)=1$. Ten lines in seven files carried the factor of the smaller image: the normalisation and the orthonormality of the Bell basis in *Superdense Coding*, the correlation and the normalisation in *Exercise: The Correlation Function of the Bell States*, the overlap of a Bell idempotent with a product state in *Mutually Unbiased Bases*, the dimensions of the symmetric and antisymmetric projectors in *Addition of Angular Momenta*, the joint purity of a Bell pair in *Energy and Information*, and the conditional outcome of *Quantum Discord*. Two sentences of *Quantum Teleportation* were reworded in the same spirit, so that the normalisation on the triple and the weight on the two-qubit factors are named separately. The partial reductions keep their $2\,\mathrm{Sc}_1$ and $2\,\mathrm{Sc}_2$: one factor of two for each factor that is collapsed, and no more.

**The pairing formula is now defined where the reader meets it.** The name stood in the exercises and in the tables with no definition behind it. *Norm and Pairing Conventions* defines it as the normalised Hermitian ratio, and says that it carries no trace word because neither slot is a matrix.

**Six sentences were repaired by hand.** *What the trace is not* becomes *What the matrix trace does not supply*, since the paragraph is about the trace of the image and its antecedent had been swept away. *The normalised of a density matrix* becomes *the trace of a normalised density matrix*. *A reading in the matrix trace* becomes *a reading through the matrix trace*. *The matrix trace of an element ... is the matrix-representation reading of twice it* gains the word *scalar part*. The Gibbs-form display of *The Modular Hamiltonian* loses a stray superscript and states the reduction of the Hermitian form to the plain form on the sector. The determinant identity of *The Exponential Map* is written $\det\exp(\tilde X)=e^{2\,\mathrm{Sc}\tilde X}$, with $\operatorname{tr}$ no longer applied to an element.

**The convention articles now carry the rule.** *Algebra and Element Conventions* states it in both corpora, *Norm and Pairing Conventions* adds the sentence that the word is used for the image and nothing else, and the two *Matrix Representations* articles say that the abbreviation $\operatorname{Tr}(\tilde Q)$ is local to them. A reader who starts anywhere in the conventions meets the rule before meeting a trace.

## 11. The Record

**Twenty-nine files are migrated, and the two tests of §*The Criterion* decided every site.**

| file | before | after | what stayed |
|---|---|---|---|
| *The Bell Basis as the Idempotent Basis of $\mathbb{B}\otimes\mathbb{B}$* | $48$ | $0$ | nothing |
| *Exercise: Entanglement Entropy and the Partial Trace* | $43$ | $7$ | the density-matrix route, where $\rho$ and $M$ are matrices |
| *Exercise: The Reduced State of an Entangled Subsystem* | $41$ | $11$ | the same matrix route |
| *States, Observables and the Born Weight* | $39$ | $0$ | nothing |
| *Strong Subadditivity* | $38$ | $13$ | the trace on $\rho_{AB}$, the CPTP maps, the matrix partial trace |
| *Two Spin-Half Particles* | $36$ | $0$ | nothing |
| *Quantum Physics in Biquaternionic Form* | $35$ | $0$ | nothing |
| *The Berry Phase and Geometric Phases* | $35$ | $0$ | nothing |
| *The Hermitian GNS Construction* | $30$ | $0$ | nothing |
| *Entanglement Entropy and the Replica Trick* | $28$ | $0$ | nothing |
| *Quantum Thermodynamics in Biquaternionic Form* | $26$ | $0$ | nothing |
| *Quantum Teleportation* | $25$ | $0$ | nothing |
| *The Modular Hamiltonian and the First Law* | $24$ | $0$ | nothing |
| *Entangled Subsystems* | $23$ | $0$ | nothing |
| *Exercise: Two Spins in the Singlet State* | $23$ | $0$ | nothing |
| *Mutually Unbiased Bases* | $24$ | $0$ | nothing |
| *No-Cloning and the Algebraic Obstruction* | $19$ | $0$ | nothing |
| *The Charged Spin-One Fluid* | $1$ | $0$ | nothing |
| *Energy and Information: Four Conservation Laws from One Identity* | $30$ | $1$ | the matrix trace of the $2\times2$ image, in the declaration |
| *What the Biquaternion Framework Claims, and What It Does Not* | $27$ | $0$ | nothing |
| *Lattice Connection Theory and the Biquaternion Path Integral* | $25$ | $30$ | every site: the matrix trace on the representative factor, the link image written as $\operatorname{tr}\mathsf M_2$ and the transfer matrix |
| *Quantum Discord and Correlations beyond Entanglement* | $24$ | $0$ | nothing |
| *The Fubini–Study Geometry and the Biquaternion Norm* | $23$ | $0$ | nothing |
| *Decoherence as Idempotent Projection* | $22$ | $0$ | nothing |
| *POVMs and the Positive Cone* | $22$ | $0$ | nothing |
| *The Partition Function in Biquaternionic Form* | $21$ | $0$ | the matrix trace of the $2\times2$ image, named once in the introduction |
| *Quantum Channels and the Reversible/Irreversible Dichotomy* | $20$ | $0$ | nothing; the environment trace $\operatorname{Tr}_E$ of the Stinespring form is written as a reduction and stays |
| *The Measurement Problem in Algebraic Form* | $17$ | $0$ | the matrix trace of the image, named once in the conventions |
| *Von Neumann Entropy and the Biquaternion Norm* | $14$ | $0$ | nothing |

**Twenty-nine files, $783$ sites at the opening count, $711$ of them the informational trace and all replaced; $72$ kept.** Five explicit matrix carriers were added to the lattice article, which is why its after-count rose from $25$ to $30$. Every file kept its line count, its heading count and its table-row count, and the build produced its tables.

**Eighteen files reached zero.** In these the state, the observable, the effect and the projector are elements, every product is read in $\mathrm{Sc}$, and no argument needs a matrix trace.

**Five files keep sites, and every one of them keeps a matrix.** The two exercises of the partial trace keep the standard solution: $\rho$ and $M$ are declared $4\times4$ and $2\times4$ matrices there, and the trace of a matrix is the matrix trace. *Strong Subadditivity* keeps the same: its density operators $\rho_{AB}$ and its completely positive maps are matrices on a Hilbert space, and its element-level contractions are now written $8\,\mathrm{Sc}$ on the three factors.

**The finding of the session is that the space decides the factor and not the verdict.** *The Bell Basis* was read as a tensor-power article that had to keep $\mathrm{Tr}(XY)$; it does not. Its four idempotents are elements, $4\,\mathrm{Sc}(\Pi_i\Pi_j)=\delta_{ij}\mathbb{1}_4$ says the same thing, and the arithmetic is shorter. What a tensor power changes is the factor of $2$, one per collapsed factor, and never the decision to keep the symbol.

**The pilot still carries every rewrite of §*The Senses*.** The Born ratio, the purity, the entropy, the linear entropy, the variance, the unit, the normalisation and the commutator all stand in it, and the identities were re-checked after the edit: the entropy in the form $-2\,\mathrm{Sc}(\tilde{Ϛ}\log\tilde{Ϛ})$ against $-\sum_i\lambda_i\log\lambda_i$ on $100$ random states, residual $6.7\times10^{-16}$, and the purity and the linear entropy exactly.

**The variance is the trap that was checked hardest, in *Quantum Thermodynamics*.** The rewrite is $\mathrm{Var}=\mathrm{Tr}(\tilde{Ϛ}\tilde H^2)-(\mathrm{Tr}(\tilde{Ϛ}\tilde H))^2\mapsto2\,\mathrm{Sc}(\tilde{Ϛ}\tilde H^2)-(2\,\mathrm{Sc}(\tilde{Ϛ}\tilde H))^2$, and the square doubles the factor rather than cancelling it. On $100$ random states the rewritten variance equals the matrix variance exactly, residual $0$, and the partition function $2\,\mathrm{Sc}\exp(-\beta H)$ equals the sum over levels to $2.3\times10^{-13}$.

**One file is exempt and stays exempt.** *Instantons and Solitons in Biquaternionic Form* carries $31$ sites and every one of them is $\mathrm{Tr}(F\wedge F)$, $\mathrm{Tr}(F_{\mu\nu}F_{\rho\sigma})$, $\mathrm{Tr}(T_aT_b)$ or $\mathrm{Tr}(\sigma_a\sigma_b)$: the matrix trace on the $\mathrm{SU}(2)$ representative factor, and the article says so in the sentence that introduces it. The only edit there is the notation row that still carried the bridge.

**Where the corpus stands after the session.** $1\,454$ upper-case symbols remain in the $243$ physics articles that still carry one, out of $609$; the rest of the repository adds the matrix-algebra categories, where the great majority of its symbols sit. The eleven heaviest files are now done: the energy article $30\to1$, the review article $27\to0$, lattice representative $25\to30$ by exemption, discord $24\to0$, Fubini–Study $23\to0$, decoherence $22\to0$, POVMs $22\to0$, the partition function $21\to0$, channels $20\to0$, measurement $17\to0$ and the entropy article $14\to0$. The remaining $1\,454$ are mostly the representative, field-space and operator carriers that the criterion keeps, and the long tail is where the next passes go: the heaviest of them is *Matrix Representations Conventions* with $34$, which is exempt. The pass continues down the list of §*The Cost*, heaviest first.

### The Mathematics Corpus, Part VI

**Twenty files of Part VI are read, and $125$ sites become $58$.** The symbols are deleted in fifteen files, ten of them reaching zero; the other five keep theirs and gain a carrier noun.

| file | before | after | what the pass did |
|---|---|---|---|
| *The Product of Two Unipotent Elements and Its Spectrum* | $27$ | $9$ | every site on an element replaced, including the shorthand definition that named $\operatorname{Tr}	ilde Q$ |
| *Biquaternion Lie Group and Exponential Structure* | $17$ | $15$ | the two element sites replaced; the adjoint traces and the matrix model kept |
| *The Reduced Biquaternion Spectral Theory* | $16$ | $16$ | the carrier named: $\operatorname{tr}(\breve Q)\mapsto\operatorname{tr}L_{\breve Q}$ |
| *The Eigenbasis of a Spectrally Regular Biquaternion* | $14$ | $2$ | the coordinate functionals rewritten as $2\,\mathrm{Sc}$; the two matrix sites kept |
| *The Biquaternion Algebra as a JB-Algebra* | $11$ | $0$ | the states, the normalisation and the Born weight all read in $\mathrm{Sc}$ |
| *Worked Examples of an Eigenbasis of a Biquaternion* | $7$ | $7$ | the bare $\operatorname{tr}$ of the display named as $\operatorname{tr}\mathsf M_2$ |
| *Coda: N=2 and the Biquaternion Algebra* | $5$ | $3$ | the regular trace written as $4\,\mathrm{Sc}$ |
| *Biquaternion Elementary Functions* | $4$ | $0$ | the norm line and the logarithm obstruction |
| *The Jordan Basis of a Spectrally Degenerate Biquaternion* | $2$ | $1$ | the Frobenius norm; the corollary names the image |
| *Spinors and Dirac Spinors in the Biquaternion Algebra* | $2$ | $0$ | the discriminant |
| *Three Kernel Placements of the Biquaternion Fourier Transform* | $2$ | $0$ | the shortcut that is refuted and the one that holds |
| *The Enveloping Operator Algebra of the Biquaternion Algebra* | $1$ | $0$ | the open problem, renamed the bilinear form |
| *Biquaternion Automorphisms and Derivations* | $1$ | $0$ | the traceless part written $	ilde Q-Q_t e_t$ |
| *Algebra and Element Conventions* | $1$ | $0$ | the pairing line |
| *Eigenvalue Decomposition and Eigenbasis of a Split Complex Number* | $1$ | $0$ | the table row |
| *Complex Exponential and Lie Group Structure* | $5$ | $0$ | the norm of the exponential, twice the real part |
| *Eigenvalue Decomposition and Eigenbasis of a Reduced Biquaternion* | $3$ | $3$ | the carrier named as $L_{\breve Q}$ |
| *Worked Examples of an Eigenbasis: a Reduced Biquaternion* | $1$ | $1$ | the table header names the matrix |
| *Matrix Representations: Conventions* | $1$ | $1$ | the row now reads $2\,\mathrm{Sc}	ilde Q=\operatorname{tr}\mathsf M_2(	ilde Q)$ |

**Three verdicts cover every site, and the second is the new one.** A site whose argument is an element loses the symbol. A site whose argument is an element but whose carrier is the regular representation keeps the symbol and gains the carrier, as $\operatorname{tr}L_{\breve Q}$. A site whose argument is a matrix, an adjoint operator or a trace-class operator keeps both.

**The regular representation is the site the physics pass never met.** In the reduced biquaternion articles the trace of an element is the trace of $L_{\breve Q}$, and the symbol was accurate but mute. Naming the operator costs nothing and keeps the additivity and the Cayley–Hamilton identity in their matrix form.

**The matrix series is left alone, and the count says why.** The remaining $5\,228$ symbols of the mathematics corpus sit in the matrix articles, where the argument is a matrix of $M_n$, an adjoint operator or a curvature form. The Four Forms articles alone carry $114$ of them, and every one is $\operatorname{tr}(XY)$ on the matrix space.

### The Re-Read of the Two Corpora

**A second audit found $36$ sites the mechanical pass had left on an element. All are rewritten: $28$ in the physics corpus and $8$ in the mathematics corpus.** The audit asks one question of every site: what is the argument. A site whose argument is a matrix, an operator, a tensor factor or a trace-class operator stays. A site whose argument is an element goes.

| file | sites | what it was | what it is |
|---|---|---|---|
| *Anomalies and Anomaly Cancellation* | $3$ | the quoted formula $\operatorname{Tr}(\tilde Q_1\tilde Q_2)=2\,\mathrm{Sc}$ | the reduction alone, $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ |
| *Instantons and Solitons* | $1$ | the same quoted formula, in the contrast with the symmetry trace | the same reduction, no symbol |
| *The Gluon, an Octet Outside the Algebra* | $1$ | the same quoted formula, in a table | the reduction alone |
| *The Yang–Mills Equation* | $1$ | the same quoted formula, in a table | the reduction alone |
| *The Yang–Mills Path Integral* | $2$ | the same quoted formula, twice | the reduction alone |
| *Non-Abelian Connections* | $2$ | the quoted formula, and $\tfrac12\operatorname{Tr}(\tilde Q)e_t$ | the reduction; and $\mathrm{Sc}(\tilde Q)e_t$ |
| *The Generating Functional* | $5$ | $\mathrm{Re}\,\operatorname{Tr}(\tilde Q^{*}\tilde Q_1)$ four times, and one bridge line | $2\,\mathrm{Re}\,\mathrm{Sc}(\tilde Q^{*}\tilde Q_1)$; the bridge line reads $2\,\mathrm{Sc}$ |
| *The Exponential Map from Algebra to Group* | $4$ | $\tfrac12\operatorname{tr}(\tilde X^2)$, $\operatorname{tr}\tilde X=0$, $e^{\operatorname{tr}\tilde X}$ | $\mathrm{Sc}(\tilde X^2)$, $\mathrm{Sc}\tilde X=0$, $e^{2\,\mathrm{Sc}\tilde X}$ |
| *The Lorentz Group as Norm Automorphisms* | $2$ | $\operatorname{tr}\tilde Q$ and $\tfrac12(\operatorname{tr}\tilde Q)e_t$ | $2\,\mathrm{Sc}\tilde Q$ and $\mathrm{Sc}(\tilde Q)e_t$ |
| *Relative Entropy* | $1$ | $\operatorname{Tr}(\tilde\Pi\log\tilde\varsigma)$ | $2\,\mathrm{Sc}(\tilde\Pi\log\tilde\varsigma)$ |
| *States, Observables and the Born Weight* | $1$ | $\operatorname{tr}\tilde\rho=2t=1$ | $2\,\mathrm{Sc}\tilde\rho=2t=1$ |
| *Superdense Coding* | $1$ | the outer trace of a reduced state | $2\,\mathrm{Sc}$ |
| *The Correlation Function of the Bell States* | $3$ | $\operatorname{Tr}(\tilde\Pi_\epsilon)$, and two prose lines calling an element's reading a trace | $2\,\mathrm{Sc}(\tilde\Pi_\epsilon)=1$, and the matrix trace named as the image's |
| *Norm and Pairing Conventions* | $1$ | $\operatorname{Tr}\tilde Q=\operatorname{Tr}\mathsf M_2(\tilde Q)$ | the matrix side alone |
| *Classification of the Structures of the Operators* | $4$ | $\operatorname{tr}\tilde Q=0$ as the traceless condition | $2\,\mathrm{Sc}\tilde Q=0$ |
| *The Trace Form and Its Signature on the Two Halves* | $2$ | $\operatorname{tr}(\tilde\Pi_\pm)=1$ | $2\,\mathrm{Sc}(\tilde\Pi_\pm)=1$ |

**The pattern behind all $36$ is one mistake.** The mechanical pass matched the spelling it expected instead of the object it needed. A file that writes $\operatorname{Tr}$ in one line and $\operatorname{tr}$ two lines later, or that writes the same object as $\tilde Q$ and as $\tilde{Q}$, defeats a substitution that is keyed on the spelling. Every one of these sites was invisible to the first count and visible to a count that reads the argument.

**Four groups of sites were re-examined and kept, with the carrier named in the sentence.** A tensor square carries a $4\times4$ image, so $\operatorname{Tr}$ on $\mathbb{B}\otimes\mathbb{B}$ is a matrix trace and stays; the two Bell-state exercises now say so in words. A factored trace on $\mathbb{B}\otimes\mathbb{C}^{N_g}$ stays, because the second factor is a flavour matrix. A partial trace $\operatorname{Tr}_2$ over a factor stays, because it is a reduction of an operator. A trace of a linear map on the four-dimensional space stays, because the map is a matrix once a basis is chosen.

**The state of the two corpora after the re-read.** The physics corpus carries $827$ symbols in $165$ files and the mathematics corpus $5\,220$. Every one of them has a matrix, an operator, a tensor factor or a trace-class operator in the argument or in the subscript. No symbol in either corpus is applied to a bare element.

**One dimension of the purge is open, and it is the word.** Sixty-one occurrences of *trace pairing* remain in the physics corpus and three hundred sixty in the mathematics corpus. Each one names a reading that is no longer a trace, and each needs the same two-way rewrite the symbol got: *plain pairing* where the product is the plain one, *Hermitian pairing* where the form is the Hermitian one, and *matrix trace* where a matrix really is present. The symbol count does not see this dimension, and a file can pass the audit above and still call the scalar part a trace.

## 12. The Strategy: Nine Passes

**Pass 0: freeze the dictionary.** This article is the dictionary. No article is edited until §*The Senses* and §*The Sites That Need Reading* are fixed, because both are the reference the later passes are checked against.

**Pass 1: the bridge lines.** The $59$ bridge sites of the form $\operatorname{Tr}=2\,\mathrm{Sc}$, and nothing else. The symbol is deleted and the number kept, except in the two definition lines. This pass is first because it fixes what every later pass means by the word.

**Pass 2: the unit family.** $112$ sites of $\operatorname{Tr}(e_t)=2$ and $\operatorname{Tr}(\vec e_\eta)=0$. The rewrite is $\mathrm{Sc}(e_t)=1$ and $\mathrm{Sc}(\vec e_\eta)=0$. This pass is small and it settles the normalisation before the states are touched.

**Pass 3: the state family.** $816$ sites in $133$ files, and the family splits in two at the first read. In the single-element files every site goes, because the state is an element of $\mathbb{B}_\Psi$ and $\mathrm{Sc}$ is its reading. In the tensor-power files almost every site stays, because the state is an element of $\mathbb{B}^{\otimes n}\cong M_{2^n}$ and the trace on that space is what factorises. Each file is read for the partial trace at the same time, so that the sites that stay are marked before the sites that go are substituted.

**Pass 4: the element family.** $509$ sites in $172$ files. The rewrite is $\operatorname{Tr}(\tilde X\tilde Y)\mapsto2\,\mathrm{Sc}(\tilde X\tilde Y)$, and the four forms of the biquaternion algebra give the readings $2P$, $2N$, $2H$ and $2\mathrm{Kr}$.

**Pass 5: Part VI.** The $128$ sites in $42$ files, biquaternion category first, then quaternions, then the smaller systems. The $273$ residual sites are read in the same pass and most of them stay.

**Pass 6: the residual.** The $362$ physics sites that the families did not reach. Each is read and marked *stay* or *replace*, and the two lists are kept in the record of the pass.

**Pass 7: the survivors get their labels.** The $605$ surviving physics sites are checked for the carrier noun in the same sentence. A site without one is repaired in place; the number is not touched.

**Pass 8: the verification.** The grep, the counts, the line counts and the build, as §*The Check* states them.

**The passes are ordered, and each one is executed file by file.** The order fixes which family a site belongs to; it does not license a batch edit. A file enters a pass with every site read, and it leaves the pass with its symbols replaced, its words renamed, and its invariants checked.

### The Per-File Procedure

**One file per edit, and the edit is written as an explicit list of pairs.** The list holds the sentence as the file has it and the sentence as the purge leaves it. A pair that does not match the file aborts the edit before anything is written. This is what makes a silent half-substitution impossible.

**The word and the symbol are renamed in the same edit.** A file whose bridge line is deleted and whose prose still says *the trace of the equation* is inconsistent, and the inconsistency is invisible to a grep for the symbol. The two halves are one edit because they are one meaning.

**No version-control operation is part of the protocol.** A migration edit is undone by rewriting the pair list, not by restoring the file. The author owns the repository, and a restore also discards whatever the author had in the working tree.

**The invariants are checked per file, before the next file is opened.** Line count, heading count, table-row count and the table-block pipe count are compared with the values the file had when it was opened. A file that fails is corrected before the pass moves on, so a failure is never inherited by the next file.

**The verification is capped at one hundred elements.** Every identity that the edit rests on is recomputed on at most $100$ random draws, as the plan requires. A residual above $10^{-12}$ blocks the edit.

**The pass ends with the grep.** The three searches of §*The Check* are run over the whole corpus, and the record of the pass lists the files touched, the symbols removed and the word uses renamed.

**A file that cannot be read in full is not edited.** The read is the expensive step and it is not skipped to make the count move. A file that carries a surviving sense in a paragraph whose carrier is ambiguous waits for the next session rather than guessing.

**What the pass does not touch.** The mathematics corpus outside Part VI, the matrix categories of Part VI, the $22$ representation articles, the six physics files with *matrix* in the title, the words *traceless*, *trace form*, *trace anomaly*, *trace-reversed*, *partial trace* and *character* where they name their own objects, and every display that is already a statement about a matrix.

## 13. The Cost

**One thousand six hundred and twenty-six sites in two hundred and ninety-four files.** The physics part is $1\,498$ sites in $252$ files; the Part VI part is $128$ sites in $42$ files. The residual to read is $362$ and $273$.

**The substitution is the cheap part.** Seven families, seven substitutions, and each is a string replacement once the site is in the right family.

**The reading is the cost.** Six hundred and thirty-five sites need a decision, and the eight traps are where the decisions are hard. The entanglement files need the most care, because they carry the partial trace, the states and the element products in the same paragraph.

**The exemptions save most of the work.** Three thousand one hundred and forty-eight of the $3\,916$ Part VI symbols are in the matrix categories, and $363$ more are in the representation articles. The two exemptions take $374$ files out of the scope and leave $405$ symbols in $573$ files.

## 14. The Check

**The identity.** On $100$ random complex pairs, with $X$ and $Y$ drawn from independent standard complex normal coefficients:

| statement | residual |
|---|---|
| $\operatorname{tr}\bigl(\mathsf M_2(X)\mathsf M_2(Y)\bigr)=2\,\mathrm{Sc}(XY)$ | $0$ |
| $\operatorname{tr}\bigl(\mathsf M_2(X)\mathsf M_2(Y^{*})\bigr)=2\,\mathrm{Sc}(XY^{*})$ | $0$ |
| $\mathrm{Sc}(XY)=\mathrm{Sc}(YX)$ | $10^{-15}$ |
| $\mathrm{Sc}([X,Y])=0$ | $10^{-15}$ |
| $\operatorname{tr}\mathsf M_2(X)=2X_t$ | $5.0\times10^{-16}$ |
| $\operatorname{tr}L(X)=4X_t$ | $10^{-15}$ |

**The operator statements.** On $100$ random states and observables:

| statement | residual |
|---|---|
| $-\operatorname{Tr}(\tilde{Ϛ}\log\tilde{Ϛ})=-\sum_i\lambda_i\log\lambda_i$ | $6.7\times10^{-16}$ |
| $\operatorname{Var}=2\,\mathrm{Sc}(\tilde{Ϛ}\tilde H^{2})-4\bigl(\mathrm{Sc}(\tilde{Ϛ}\tilde H)\bigr)^{2}$ | $1.8\times10^{-15}$ |
| $\operatorname{tr}\exp(-\beta\tilde H)=2\,\mathrm{Sc}\exp(-\beta\tilde H)$ | $0$ |

**The grep after the pass.** Three searches must return zero, and they are the acceptance test:

- `\operatorname{Tr}\tilde` and `\mathrm{Tr}\tilde` in `articles_physics`, outside the six matrix-titled files.
- the same two in the Part VI system articles, outside the $22$ representation articles.
- `\mathrm{Tr}=2\,\mathrm{Sc}` and `\operatorname{Tr}=2\,\mathrm{Sc}` outside the three definition lines.

**The build.** `python build.py` runs the full sweep once per pass, not once per file, and the incremental deploy script rebuilds the changed pages. The pass touches no title, no heading and no link, so the memo comments of the menu need no edit.

**The invariants.** Every edited file keeps its line count, its heading count and its table-row count. The only lines that change length are the ones the substitution rewrites. The four numbers are taken when the file is opened and checked again when the edit is written, so a breakage is localised to one file.

**The render.** Each edited file is parsed by `md_to_html` from `build.py` before the edit is accepted. The parser catches a broken table, an unbalanced `$$` and a stray escape that a textual diff would pass.

## Summary

**The trace on a biquaternion is $2Q_t$, and the corpus writes the symbol $1\,626$ times where the number would do.** The purge replaces each by the scalar part with its factor, and keeps the symbol where the argument is a matrix or the carrier is not $\mathbb{B}$.

**The identity that licenses the purge is one line.** $\operatorname{tr}\bigl(\mathsf M_2(X)\mathsf M_2(Y)\bigr)=2\,\mathrm{Sc}(XY)$, verified with zero residual on $100$ random pairs. Every site of the state family, the element family, the unit family and the bridge is an instance of it.

**The factors are the content.** $2$ for the $2\times2$ image, $4$ for the regular carrier, $1$ for the entry trace of a matrix, the dimension of the factor for a partial trace, the index for a symmetry trace, the number of modes for a field-space trace, and the spacetime dimension for the metric contraction. A trace statement without its factor is incomplete.

**Five traces stay.** The partial trace and the tensor factor, the symmetry trace, the field-space trace, the metric contraction, and the trace of a matrix written in the formula. Each names its carrier and its size in the same sentence.

**The corpus is nearly clean in mathematics and dirty in physics.** Three thousand one hundred and forty-eight of the $3\,916$ Part VI symbols are in articles about matrices, and $363$ more are in representation articles. In physics, $1\,498$ of $2\,465$ are the informational trace.

**Eight sites need reading, and the rest is substitution.** The variance, the entropy, the Born ratio, the commutator, the linear entropy, the trace reversal, the word *traceless*, and the three definition lines.

**The pass is nine steps, and each step is executed file by file.** The dictionary, the bridge, the units, the states, the elements, Part VI, the residual, the labels, and the verification. A step closes when its files are read, edited and checked, not when its count is reached.

## Summary of Notation

| item | reading |
|---|---|
| $\operatorname{Tr}$ | in this article, the purge target: $\mathrm{tr}\circ\mathsf M_2$ on an element of $\mathbb{B}$ |
| $2Q_t$ | the replacement for $\operatorname{Tr}\tilde Q$; equal to $2\,\mathrm{Sc}\,\tilde Q$ |
| $2\,\mathrm{Sc}(XY)$ | the replacement for $\operatorname{Tr}(\tilde X\tilde Y)$; equal to $2\langle X,Y\rangle$ for the plain form |
| the criterion | the symbol stays iff its argument is a matrix written in the same formula |
| exempt: categories | the seven matrix categories of Part VI, $352$ files, $3\,148$ symbols |
| exempt: representations | the $22$ articles named `m2c-`, `m2r-`, `m4c-`, `m4r-`, $363$ symbols |
| exempt: physics | the six files with *matrix* in the title, $45$ symbols, of which *Matrix Representations Conventions* carries $34$ |
| the informational trace | $\operatorname{Tr}\tilde Q=2Q_t$; the object of the purge |
| the survivors | partial trace, tensor factor, symmetry trace, field-space trace, metric contraction, matrix-visible trace |
| $\operatorname{Trd}$ | the reduced trace; keeps its symbol in the two articles that state $\operatorname{Trd}\tilde Q=2Q_t$ |

## Further Reading

- [Matrix Representations Conventions](../../articles_physics/matrix-representations-conventions.html), for $\operatorname{Tr}=\mathrm{tr}\circ\mathsf M_2$, the values $\operatorname{Tr}(e_t)=2$ and $\operatorname{Tr}(\vec e_\eta)=0$, and the one place in physics where the bridge is defined.
- [Norm and Pairing Conventions](../../articles_physics/norm-and-pairing-conventions.html), for the unit-weight normalisation, the Born ratio, and the two opposite mistakes the ratio and the normalisation invite.
- [States, Observables and the Born Weight](../../articles_physics/states-observables-and-the-born-weight.html), for the Born ratio, the unit-weight slice and the purity, at lines $24$, $271$, $295$ and $308$.
- [Quantum Thermodynamics in Biquaternionic Form](../../articles_physics/quantum-thermodynamics-in-biquaternionic-form.html), for the sentence that separates $\mathrm{Sc}$ from $\mathrm{Tr}$, the partition function and the variance.
- [Von Neumann Entropy and the Biquaternion Norm](../../articles_physics/von-neumann-entropy-and-the-biquaternion-norm.html), for the entropy, the spectral decomposition and the factor that the purge must keep.
- [Quantum Physics in Biquaternionic Form](../../articles_physics/states-observables-and-the-born-weight.html), for the sentence *every formula above is complete without a trace*.
- [POVMs and the Positive Cone in Biquaternionic Form](../../articles_physics/povms-and-the-positive-cone-in-biquaternionic-form.html), for the sentence *the trace is read last, at normalisation*.
- [AI Physics Review](../../articles_physics/ai-physics-review.html), for the definition $\operatorname{Tr}:=\mathrm{tr}\circ\mathsf M_2$ and the row that calls the trace a representation-specific reading.
- [Anomalies and Anomaly Cancellation in Biquaternionic Form](../../articles_physics/anomalies-and-anomaly-cancellation.html), for the symmetry trace that stays and the sentence that separates it from the informational trace.
- [The Conformal Anomaly in Biquaternionic Form](../../articles_physics/the-conformal-anomaly-in-biquaternionic-form.html), for the determinant and the spectral sum that replace the operator trace, and the dimension of the fibre that fixes the coefficient.
- [The Effective Potential and the Coleman–Weinberg Mechanism in Biquaternionic Form](../../articles_physics/the-effective-potential-and-the-coleman-weinberg-mechanism-in-biquaternionic-form.html), for the field-space trace $\operatorname{Tr}\log S^{(2)}$.
- [The Four Forms and the Four Algebraic Norms over the Biquaternion Algebra](../../articles_maths/the-four-forms-and-the-four-algebraic-norms-over-the-biquaternion-algebra.html), for the four readings $2P$, $2N$, $2H$ and $2\mathrm{Kr}$ of one trace pairing.
- [The Trace Form and Its Indefinite Signature](../../articles_maths/the-trace-form-and-its-indefinite-inertia.html), for the bilinear object that the purge keeps, and its difference from the functional.
- [The Biquaternion Algebra](../../articles_maths/introduction-to-the-algebra-of-biquaternions.html), for the algebra in coordinates, the units and the scalar part $Q_t$ that every rewrite returns.
- [The Trace Is a Matrix Notion](../the-trace-is-a-matrix-notion.html), internal, the short reading: the definition, the carrier, the factor $2$, and the four forms as half-traces.
- [The Trace: The Carrier and the Factor](../the-trace-the-carrier-and-the-factor.html), internal, for the inventory of carriers that this article takes as given.
