# __Audit: The Generator Convention, Anti-Hermitian Mathematics and Hermitian Vertices__


*Conventions.* We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.
*Status of this file.* **The check was run and the patches made.** The question was whether the mathematics corpus and the physics block disagree about the Hermiticity of the generators of $\mathfrak{su}(4)$. They do not: the mathematics fixes the anti-Hermitian algebra, the physics prints the same fifteen arrays and writes its action in the Hermitian set obtained from them by $i$ and a rescaling. **Three sentences were wrong about that passage, one of them a false statement about the structure constants, and they are corrected here.**

## 1. What the Mathematics Says

| source | statement |
|---|---|
| *The Anti-Hermitian Derivations of $M_4(\mathbb{C})$ as $\mathfrak{su}(4)$* | the generators are $K$ with $K^{*}=-K$ and $\operatorname{tr}K=0$; bracket $[K_1,K_2]$ with no $i$; rotor $U=e^{K}$; split $15=6+9$ |
| the same article, on the split | six real antisymmetric (the words with one $t$ index) and nine imaginary (the nine $iN_{jk}$) |
| *The Generator Displays* (this directory) | "the fifteen are anti-Hermitian, traceless, of square $-\mathrm{I}_4$"; verified numerically |
| `ai-physics-review.md` | a Hermitian $K$ moves the Hermitian part of the operator algebra out of itself, "so it is not a generator" |

**The reason is structural and not stylistic.** The representative algebra is the derivation algebra of the Hermitian part, $S\mapsto KS-SK$; the derivation is a derivation only for anti-Hermitian $K$, and $\exp(K)$ is unitary exactly then.

## 2. What the Physics Says

**The printed arrays are the same fifteen, and they are anti-Hermitian.** $G_{a}^{\dagger}=-G_{a}$, $\operatorname{tr}G_{a}=0$, with $\operatorname{tr}(G_{a}^{\dagger}G_{a})=2$ for the fourteen and $12$ for the corner $iD$.

**The action is written in a second set.**

$$
t_{a}=\frac{iG_{a}}{\sqrt{2n_{a}}},\qquad
n_{a}:=\operatorname{tr}\bigl(G_{a}^{\dagger}G_{a}\bigr)=2\ (\text{the fourteen printed}),\ 12\ (\text{the corner}),\quad n_{c_{3}}=6\ \bigl(c_{3}=d_{2}-d_{3}\bigr),
\qquad
\operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab},\quad t_{a}^{\dagger}=t_{a}.
$$

**No new letter is spent on the factor.** The reserved-letter audit gives $\nu$ to the wave number and $\lambda$ to the wavelength, so the rescaling is written from the trace norm the article already prints, $n_{a}=\operatorname{tr}(G_{a}^{\dagger}G_{a})$, and the bracket relation follows from $t_{a}=iG_{a}/\sqrt{2n_{a}}$ in one line:

$$
F^{c}{}_{ab}=\sqrt{\frac{n_{c}}{2\,n_{a}n_{b}}}\;f^{c}{}_{ab}.
$$

**The covariant derivative carries the $i$ that Hermiticity buys**, $D_{\imath}=\partial_{\imath}-ig_4\sum_{a}A_{a,\imath}t_{a}$. In the anti-Hermitian set the same object is written $\partial_{\imath}-g_4\sum_{a}A_{a,\imath}G_{a}$, with no $i$. **Two conventions, one theory**, and the passage is one factor of $i$ and one rescaling, as *The Lagrangian and the Primordial Model*, §*Conventions*, states.

**Why the action needs the Hermitian set.** With an anti-Hermitian generator, the two orderings of the cross term in the scalar kinetic term have equal trace and cancel, and the cubic representative–scalar vertex vanishes identically; with $t_{a}$ it does not. This is stated in *The Lagrangian and the Scalar Matrix* and is the one place where a change of basis deletes an interaction.

## 3. What Was Wrong, and What It Cost

| where | the sentence | what is true |
|---|---|---|
| *The Scalar Content*, §*The Field* | "the traceless Hermitian $4\times4$ **is exactly that algebra**" | the dimension is the algebra's ($15$); the space is not. The traceless Hermitian matrices are $i\mathfrak{su}(4)$, the carrier. **The count $15+1=16$ is unaffected** |
| *The Scalars: Two Colour Indices and the Count Sixteen* | the same identification | the same correction, in one clause |
| *The Lagrangian and the Primordial Model*, §*Conventions* | "in the Hermitian basis, $[t_{a},t_{b}]=i\sum_{c}f^{c}{}_{ab}t_{c}$ **with the same real coefficients**" | the coefficients differ: $F^{c}{}_{ab}=\sqrt{n_{c}/2n_{a}n_{b}}\,f^{c}{}_{ab}$ |
| the same paragraph | "**that factor of $i$ is the whole difference** between the two bases" | the $i$ is one difference; the trace-norm rescaling is the other, and the article's own first sentence said so |
| *The Feynman Rules*, §*The Three-Connection Vertex* | the six printed brackets tabulated beside "**$29$** distinct triples" | the printed brackets give $31$; $29$ is the orthonormal count. Both are now stated |
| *The Feynman Rules*, §*Conventions* and notation | a third symbol, $T_{a}=iG_{a}$ "up to normalisation" | the block has two symbols, $G_{a}$ and $t_{a}$; $T_{a}$ is removed |
| *The Rotors of the Fifteen Generators* | "$T_{a}=iG_{a}$ hermitian" | the same third symbol; rewritten as "the hermitian generator $iG_{a}$, unnormalised" |
| *The $\mathrm{SU}(4)$ Instanton* | $\mathbb{F}=\sum_{a}F_{a}T_{a}$, $\operatorname{tr}(T_{a}T_{b})$ | $t_{a}$, the block's symbol |
| *The Primordial Coupling*, §*Conventions* | $\operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab}$ with no statement that $t_{a}$ is Hermitian | "$t_{a}$ Hermitian", plus the one line that says where the passage is made |

## 4. The Arithmetic, Recomputed

**All fifteen arrays were built and the brackets expanded in both bases.** No quantity in the physics block was trusted to the prose.

| check | computed | expected |
|---|---|---|
| $\operatorname{tr}(G_{a}^{\dagger}G_{a})$ | fourteen at $2$, the corner at $12$ | the article's two values |
| $\operatorname{tr}(t_{a}t_{b})$ | $\tfrac12\delta_{ab}$ | $\tfrac12\delta_{ab}$ |
| $G_{a}^{\dagger}=-G_{a}$, all fifteen | true | true |
| nonzero brackets, of $\binom{15}{2}=105$ | $80$ in the printed basis, $80$ in the orthonormal one | $80$ |
| distinct index triples | $31$ printed, $29$ orthonormal | $31$ and $29$ |
| $F^{c}{}_{ab}=\sqrt{n_{c}/2n_{a}n_{b}}\,f^{c}{}_{ab}$ | **worst error $0$, zero violations, every applicable bracket** | exact |
| $\operatorname{tr}(d_{2}d_{3})$ | $+1$, the one nonzero off-diagonal Gram entry | $+1$ |
| the positive Gram $\operatorname{tr}(A^{\dagger}B)$ | block diagonal: twelve planes at $2$, the $(d_{2},d_{3})$ block at $1$ and $3$, the corner at $12$ | eigenvalues $1$, twelve at $2$, $3$, $12$ |

**Two instances, printed in the article so that a reader can check them without the script.** $[A_{tx},A_{ty}]=-A_{xy}$: $f=-1$, $F=-\tfrac12$, factor $\sqrt{2/8}=\tfrac12$. $[iD,A_{tx}]=-4iS_{tx}$: $f=-4$, $F=-4/\sqrt{24}=-0.8165$, factor $\sqrt{2/48}=1/\sqrt{24}$.

**The $29$ against $31$ is a real basis dependence and not a slip.** The rotation $d_{2},d_{3}\mapsto c_{2},c_{3}$ mixes two Cartan directions, and two triples that were separate in the printed basis stand on one triple in the orthonormal one. The bracket count $80$ is the same in both.

## 5. What Is Not Affected

**Every number in the coupling block.** $b_0=\tfrac{26}{3}$ is a physical coefficient; it does not depend on Hermiticity, only on the normalisation $\operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab}$ being the one the canonical kinetic term fixes. $C_{A}=4$, $T_{R}=\tfrac12$, $T_{S}=4$, $\alpha_4(M_X)=0.058$, $\alpha_4(M_P)=0.0165$, the pole at $2.8918\times10^{-20}$, the instanton action $8\pi^{2}/g_4^{2}=108.2$ — all unchanged. **The correction is to the language of the passage, and to one false arithmetic claim about the structure constants.**

**The scalar count is unaffected for the same reason.** $15+1=16$ counts *real* parameters, and the two spaces have the same real dimension; the error was to say the space itself is the algebra.

## 6. What This Does Not Decide

**The reality class of the connection is a separate open question.** In the biquaternion copy the alternative is between an anti-Hermitian connection in $\mathbb{B}_{\Phi}$ and a Hermitian one in $\mathbb{B}_{\Psi}$, and the lattice article records that $\exp(ia\kappa\mathcal{A})$ is $*$-unitary only for the Hermitian assignment. **That question is about the real form of the algebra, not about which generating set writes the $\mathrm{SU}(4)$ action**, and the two must not be conflated: the $\mathrm{SU}(4)$ block is written on $4\times4$ matrices with a definite Hermiticity for each of the two bases, and no choice is left open there.
