# __The Group Theory the Coefficient Needs: Casimirs, Indices, and the Adjoint Trace__

----> <a href="../articles_physics_simplified/the-group-theory-the-coefficient-needs-casimirs-indices-and-the-adjoint-trace_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** Of the whole of Lie theory, the one-loop coefficient uses four numbers: the adjoint Casimir $C_A$, the matter index $T_R$, the fermion multiplicity $N_f$, and the summed scalar index $T_Sn_s$. This article defines them, derives the one identity among them that the scalar term depends on — $T(\text{adjoint})=C_A$ — and tabulates them at the ranks the corpus uses. After this article there is no group theory left in the computation.

**The standing.** Standard theory. The article's only claim to a place in the corpus is that the index is the number that enters a beta function while the dimension is the number that enters a counting, and the two are confused often enough — including once in the first draft of this section's scalar term — to warrant a page that separates them.

**What "the group's contribution" means.** A gauge theory's dynamics is fixed by its Lagrangian; the group enters that Lagrangian through the generators in the covariant derivative and through the trace that normalises the kinetic term. Both are linear or quadratic in the generators, and a trace of two generators in a representation is, by Schur's lemma, a number times the identity of that representation. That number is the index. The whole group-theoretic content of the one-loop coefficient is that number and the analogous number for the adjoint.

## Generators, Structure Constants, and the Normalisation

**The two objects.** A compact simple group of dimension $d_A$ has $d_A$ generators $t_a$ obeying

$$
[t_a,t_b]=i f_{abc}t_c ,
$$

with $f_{abc}$ totally antisymmetric. The adjoint representation is the algebra acting on itself, $(t_a^{\text{adj}})_{bc}=-if_{abc}$, and it is real and $d_A$-dimensional.

**The index.** For an irreducible representation $R$,

$$
\operatorname{tr}_R(t_at_b)=T(R)\,\delta_{ab},
\qquad
T(R)\ \text{called the index (or the Dynkin index) of }R.
$$

**The normalisation is a convention, and it is the corpus's.** Rescaling $t_a\to\lambda t_a$ rescales $T(R)\to\lambda^{2}T(R)$ and $C_A\to\lambda^{2}C_A$ for every $R$, so only ratios of indices are convention-free. The corpus uses the standard particle-physics normalisation

$$
T(\text{fundamental of }\mathrm{SU}(N))=\tfrac12 ,
$$

under which the QCD article's $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$ holds and the gluon's self-coupling comes out as $C_A=N$. Every number in this section is quoted in that normalisation; [the several-factors article](several-factors-one-coefficient-per-group-and-no-mixing-at-one-loop.html) shows what happens to an Abelian factor, where no convention is canonical.

**The two Casimirs.** The quadratic Casimir of $R$ is the number $C_2(R)$ in

$$
\sum_{a=1}^{d_A}t_a t_a=C_2(R)\,\mathbb 1_R ,
$$

and the adjoint's is written $C_A$:

$$
f_{acd}f_{bcd}=C_A\,\delta_{ab},
\qquad
C_A\equiv C_2(\text{adjoint}).
$$

## The One Identity: $T(\text{adjoint})=C_A$

**The derivation, in three lines.** Take the trace of $\sum_at_at_a=C_2(R)\mathbb 1$ in $R$:

$$
\sum_{a}\operatorname{tr}_R(t_at_a)=C_2(R)\dim R .
$$

The left side is $\sum_aT(R)=d_A\,T(R)$, because each term is $T(R)\delta_{aa}$ summed over $a$ with $\delta_{aa}=1$. Hence

$$
\boxed{\;T(R)\,d_A=C_2(R)\dim R\;}
\qquad\Longrightarrow\qquad
T(\text{adjoint})=\frac{C_A\dim(\text{adjoint})}{\dim(\text{adjoint})}=C_A .
$$

**Why this is the identity the scalar term needs.** The one-loop scalar contribution is $-\frac16T_Sn_s$ with $T_Sn_s$ the summed index over real scalars. A reader who uses the *dimension* instead of the index gets, for the corpus's Hermitian $4\times4$, $-\frac16\cdot16=-\frac83$ in place of $-\frac16\cdot4=-\frac23$: a factor of four on the scalar term, which would take $b_0$ from $\frac{34}{3}$ to $\frac{28}{3}$. The two numbers are different questions — sixteen modes, index four — and the identity above is why the adjoint's sixteen-component scalar carries index four and not sixteen.

**The same identity at the ranks the corpus uses.** For the adjoint of $\mathrm{SU}(N)$: $\dim=N^{2}-1$ and $T=C_A=N$, so $T\,d_A=N(N^{2}-1)$ and $C_2\dim=N(N^{2}-1)$: equal, as it must be.

## The Values, at the Corpus's Ranks

**Fundamental and adjoint.** With $T_R=\tfrac12$ for the fundamental,

| $N$ | $C_A=N$ | $T_R$ | $C_F=\dfrac{N^{2}-1}{2N}$ | $T(\text{adjoint})=N$ | $\dim(\text{adjoint})=N^{2}-1$ |
| --- | --- | --- | --- | --- | --- |
| $2$ | $2$ | $\tfrac12$ | $\tfrac34=0.75$ | $2$ | $3$ |
| $3$ | $3$ | $\tfrac12$ | $\tfrac43=1.3333$ | $3$ | $8$ |
| $4$ | $4$ | $\tfrac12$ | $\tfrac{15}{8}=1.875$ | $4$ | $15$ |
| $5$ | $5$ | $\tfrac12$ | $\tfrac{12}{5}=2.4$ | $5$ | $24$ |
| $6$ | $6$ | $\tfrac12$ | $\tfrac{35}{12}=2.9167$ | $6$ | $35$ |
| $10$ | $10$ | $\tfrac12$ | $\tfrac{99}{20}=4.95$ | $10$ | $99$ |

**The ratio that decides asymptotic freedom.** $C_A/T_R=2N$: the adjoint outweighs one fundamental by $6$ at $\mathrm{SU}(3)$ and by $8$ at $\mathrm{SU}(4)$. The QCD article's $C_A/C_F=9/4$ is a different ratio — two Casimirs, neither of which is a beta-function input — and it belongs to the force, not to the coefficient.

**The three numbers in the primordial row.** $C_A=4$, $T_R=\tfrac12$, $T_Sn_s=T(\mathbf{15})+T(\mathbf1)=4+0=4$. The singlet contributes nothing; the fifteen contributes its Casimir. That coincidence — the adjoint's index equalling the adjoint's Casimir — is the identity of the previous section, and it is why the primordial scalar's whole effect is $-\frac23$ rather than a number involving sixteen.

**Other representations, for completeness.** The antisymmetric two-index tensor $\mathbf{N(N-1)/2}$ has index $(N-2)/2$ — so $T(\mathbf6)=1$ at $\mathrm{SU}(4)$ and $T(\mathbf{10})=\tfrac32$ at $\mathrm{SU}(5)$ — and the symmetric two-index tensor $\mathbf{N(N+1)/2}$ has index $(N+2)/2$, so $T(\mathbf{10})=3$ at $\mathrm{SU}(4)$ and $T(\mathbf{15})=\tfrac72$ at $\mathrm{SU}(5)$. The adjoint has $N$ and the singlet $0$. None of these appears in the corpus's phase; they are listed so that a reader extending the ledger does not have to derive them.

**The degenerate rank.** At $\mathrm{SU}(1)$ there are no generators: $d_A=0$, no gauge field, and no matter but singlets, whose index is zero. Hence $b_0=0$ from the field content. The formulas $C_A=N$ and $T(\text{adjoint})=N$ are identities for $N\ge2$ and return $1$ at $N=1$, where no such field exists; the two statements therefore differ at the degenerate point, and the first is the physical one. [The $\mathrm{SU}(n)$ article](the-coefficient-across-su-n-a-table-at-seven-group-ranks.html) keeps that row visible rather than dropping it, because a formula that disagrees with its own content only at the degenerate point tells you which of its entries are structural.

## Real, Complex and Pseudo-Real: the Scalar Count

**The rule.** $T_Sn_s\equiv\sum_{\text{real scalars }i}T(R_i)$. A complex scalar counts as two real scalars, so a complex scalar in $R$ contributes $2T(R)$ and a real scalar in $R$ contributes $T(R)$. A pseudo-real representation is real as a real representation (its conjugate is equivalent), so it counts once, per real irreducible component.

**Three worked cases.**

| scalar content | $T_Sn_s$ | scalar term $-\frac16T_Sn_s$ |
| --- | --- | --- |
| one Hermitian $4\times4$ of $\mathrm{SU}(4)$, i.e. $\mathbf{15}\oplus\mathbf1$ | $4+0=4$ | $-\tfrac23$ |
| one complex doublet of $\mathrm{SU}(2)$ (the Standard Model Higgs) | $2\cdot\tfrac12=1$ | $-\tfrac16$ |
| one real adjoint of $\mathrm{SU}(2)$, i.e. $\mathbf3$ | $T(\mathbf3)=2$ | $-\tfrac13$ |

**The doublet is the case to get right.** A complex doublet is four real components, and since the fundamental of $\mathrm{SU}(2)$ is pseudo-real they form two real doublets, each of real dimension two and index $T=\tfrac12$: hence $T_Sn_s=2\cdot\tfrac12=1$. It is neither $2$ (four real components, each taken to carry index $\tfrac12$) nor $\tfrac12$ (the complex doublet taken as a single real field). The arithmetic that verifies it is the Standard Model's $\mathrm{SU}(2)$ coefficient, $\frac{19}{6}$, which comes out only with $T_Sn_s=1$; [the fermion-and-scalar article](the-fermion-and-scalar-loops-weyl-dirac-majorana-and-the-count-of-states.html) closes that loop.

**Why the singlet is invisible and not merely small.** $T(\mathbf1)=0$ exactly, because the generator of a one-dimensional representation is zero. The corpus's trace mode therefore contributes nothing to $b_0$ while contributing to the mass spectrum and the potential: a field can matter to the dynamics and not to the running, and this is the corpus's cleanest instance.

## One Factor, One Coupling, One Coefficient

**Schur's lemma, applied.** For a simple group the only invariant bilinear form on the algebra is the Killing form, so there is exactly one independent trace $\operatorname{tr}(t_at_b)$ up to normalisation. Consequently there is exactly one gauge coupling, exactly one $C_A$, and exactly one $b_0$. A group with two simple factors has two of each and no mixing at one loop, which is [the several-factors article](several-factors-one-coefficient-per-group-and-no-mixing-at-one-loop.html)'s subject.

**What would break the uniqueness.** An Abelian factor: there the "index" of a field is its charge squared, the charge can be rescaled field by field, and no canonical normalisation exists. That is not a technicality — it is the reason the Standard Model's hypercharge coefficient is quoted in a stated normalisation and the reason a $\mathrm{U}(1)$ number without its normalisation is meaningless.

**What the corpus's phase looks like here.** One simple factor, $\mathrm{SU}(4)$; one coupling; one adjoint; matter in the fundamental only. The group-theoretic content of the whole phase is the row $N=4$ of the table, and the rest of the table exists so that the row can be checked against rows whose answers are known.

## Checks

1. **The index of the fundamental.** $\operatorname{tr}(t_at_b)=\tfrac12\delta_{ab}$ at $\mathrm{SU}(N)$, hence $T_R=\tfrac12$ at every $N$ — the one entry of the table that is $N$-independent.
2. **The Casimir from the index.** $C_2(R)=T(R)d_A/\dim R$: at $\mathrm{SU}(4)$, $T(\mathbf{15})=4\cdot15/15=4$ ✓.
3. **The adjoint identity.** $T(\text{adjoint})=C_A$: $4$ at $\mathrm{SU}(4)$, $2$ at $\mathrm{SU}(2)$, $10$ at $\mathrm{SU}(10)$.
4. **The fundamental Casimir.** $C_F=\frac{N^{2}-1}{2N}$: $\tfrac34$, $\tfrac43$, $\tfrac{15}{8}$ at $N=2,3,4$; the ratio $C_A/C_F=\frac{2N^{2}}{N^{2}-1}=\tfrac94$ at $N=3$, the QCD article's $2.25$ ✓.
5. **The scalar table.** $4$, $1$, $2$ for the three contents above, each recomputed from its real components and its representation's index.
6. **The one-factor statement.** $\mathrm{SU}(4)$ is simple; its Killing form is the only invariant bilinear; one coupling, one coefficient.

## Summary

The coefficient consumes four numbers: $C_A$, $T_R$, $N_f$, $T_Sn_s$. The index is a trace of two generators and is not the dimension of anything; the identity $T(R)d_A=C_2(R)\dim R$ converts between them, and its adjoint case $T(\text{adjoint})=C_A$ is what makes the primordial scalar's contribution $-\frac23$ and not $-\frac83$.

At $\mathrm{SU}(N)$ with the corpus's normalisation: $C_A=N$, $T_R=\tfrac12$, $C_F=\frac{N^{2}-1}{2N}$, and the adjoint carries index $N$. The primordial row is $4$, $\tfrac12$, $4$, and the whole of the model's group theory is that row.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $t_a$ | the generators, $\operatorname{tr}(t_at_b)=T(R)\delta_{ab}$ |
| $f_{abc}$ | the structure constants, $[t_a,t_b]=if_{abc}t_c$ |
| $T(R)$ | the index of $R$; $\tfrac12$ for the fundamental |
| $C_2(R)$ | the quadratic Casimir, $\sum_at_at_a=C_2(R)\mathbb 1$ |
| $C_A$ | $C_2(\text{adjoint})=T(\text{adjoint})$; equals $N$ at $\mathrm{SU}(N)$ |
| $C_F$ | $C_2(\text{fundamental})=\frac{N^{2}-1}{2N}$ |
| $d_A$ | $\dim(\text{adjoint})=N^{2}-1$ |
| $T_Sn_s$ | $\sum_{\text{real scalars}}T(R_i)$ |

## Further Reading

- [The One-Loop Coefficient](the-one-loop-coefficient-one-formula-four-inputs-and-the-groups-it-serves.html). Where the four inputs enter.
- [The Content Above $M_{\mathrm{VR}}$](the-content-above-m-c-fifteen-connections-eight-weyl-fields-and-one-hermitian-scalar.html). The corpus's scalar, and why it is $\mathbf{15}\oplus\mathbf1$.
- [The Lagrangian and Quantum Chromodynamics](the-lagrangian-and-quantum-chromodynamics-the-triplet-the-octet-and-the-feynman-rules.html). $C_A$, $C_F$ and $T_R$ at $N=3$, in the force's own context.
- [Several Factors](several-factors-one-coefficient-per-group-and-no-mixing-at-one-loop.html). Why one factor gives one coefficient.
- [The Coefficient Across $\mathrm{SU}(n)$](the-coefficient-across-su-n-a-table-at-seven-group-ranks.html). The table these values fill.
