# __The Charge Theorem: The Sextet Cannot Be Recomposed Into the Weak Pair (simplified)__


----> <a href="../articles_physics/the-charge-theorem-the-sextet-cannot-be-recomposed-into-the-weak-pair.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The sextet fails twice over, on quantum numbers and on size: every member has $Q=\pm\tfrac23$, so any strong-singlet built from sextets has charge an even integer and $Q=\pm1$ is unreachable; and a bound state cannot be lighter than the scale that binds it, which is $M_{\mathrm{VR}}\gtrsim8.169\times10^{-15}$, so no $2.614\times10^{-18}$ composite exists.

$$
Q=\pm\tfrac23\ \text{on every member}\quad\Longrightarrow\quad \text{singlets have }Q\in2\mathbb{Z}\quad\Longrightarrow\quad Q=\pm1\text{ is unreachable}
$$

$$
m_{\text{composite}}\ \gtrsim\ \Lambda_{\text{confine}}=M_{\mathrm{VR}}\gtrsim8.169\times10^{-15}\quad\Longrightarrow\quad \text{no }2.614\times10^{-18}\text{ composite}
$$

The first failure needs no dynamics at all — it is a count on charges that stays true at every coupling; the second needs one line of dimensional analysis.

## The Load-Bearing Ideas

### 1. The charge theorem

Every generator of the sextet carries one lepton index and one index, so $B-L=\pm\tfrac43$ and $Q=\tfrac12(B-L)=\pm\tfrac23$.

> Theorem. Let $\lvert\Xi\rangle$ be any state with zero triality built from sextet states — in particular any singlet. Then $Q(\Xi)\in2\mathbb{Z}$.

Proof: suppose $\Xi$ contains $n$ sextet constituents of charge $+\tfrac23$ and $m$ of charge $-\tfrac23$, so its charge is $Q(\Xi)=\tfrac23(n-m)$. Strong-sector neutrality requires zero triality, and each sextet member carries triality $+1$ or $-1$, so $n-m\equiv0\pmod3$, say $n-m=3k$ — substituting,

$$
Q(\Xi)=\tfrac23\cdot3k=2k\in2\mathbb{Z} .
$$

The smallest non-zero charges available to a singlet built from sextets are $\pm2$, $\pm4$ and so on: the charge $\pm1$ is not merely difficult to reach, it is not in the arithmetic.

The same result by parity, which is shorter: a sum of $N$ terms each $\pm\tfrac23$ equals $\tfrac23(2j-N)$ for integer $j$, so it equals $\pm1$ only if $2(2j-N)=\pm3$ — an odd number equal to an even one — and no such $j$ exists. The two routes agree because singlet neutrality forces the count difference to be a multiple of three, and three is what turns the thirds into wholes. And this is a theorem of the model and not of the notation: the charges are fixed by the index structure — one lepton index at $B-L=-1$, one index at $+\tfrac13$ — and the triality condition is singlet neutrality, which any state that could be mistaken for a weak boson must satisfy; nothing depends on a coupling, a scale, a basis or a vacuum.

### 2. The best channel, computed

The most favourable configuration is a sextet member and an anti-member, since that pair can be a singlet:

$$
\mathbf{3}_{+4/3}\otimes\bar{\mathbf{3}}_{-4/3}=\mathbf{1}_0\oplus\mathbf{8}_0 .
$$

The singlet is neutral identically: its $B-L$ is $+\tfrac43-\tfrac43=0$, hence $Q=\tfrac12\cdot0=0$ — not by cancellation among constituents but because the two contributions are exactly opposite. Spin it: a $\mathbf{1}$ of the strong group with a vector bound state has $J=1$ and therefore three spin states, $m_J=+1,0,-1$, with $Q=0$ for all three — three neutral states from one channel, where the weak pair needs four charged and two neutral. Do it twice, once per value: the two values give six neutral vectors and no charged one — six for six, and the six are all neutral; the count matches and the charge is inverted.

And no other channel helps: a singlet needs equal numbers of $\mathbf3$ and $\bar{\mathbf3}$ in triality, hence $n-m\in3\mathbb{Z}$, hence charge $2k$ by the theorem — every channel is closed by the same argument at once, and there is no cleverer combination to find.

### 3. What the six identities do show

$$
T_{L,x}=-\tfrac12\bigl(A_{tx}+A_{yz}\bigr),\qquad T_{R,x}=-\tfrac12\bigl(A_{tx}-A_{yz}\bigr),
$$
$$
T_{L,y}=-\tfrac12\bigl(A_{ty}-A_{xz}\bigr),\qquad T_{R,y}=-\tfrac12\bigl(A_{ty}+A_{xz}\bigr),
$$
$$
T_{L,z}=-\tfrac12\bigl(A_{tz}+A_{xy}\bigr),\qquad T_{R,z}=-\tfrac12\bigl(A_{tz}-A_{xy}\bigr).
$$

Three things follow, and all three are worth having. First, the six halves are in $\mathfrak{su}(4)$: each is a sum of two plane generators of the fifteen, so $\mathfrak{so}(4)$, spanned by the six arrays, is a real subalgebra of $\mathfrak{su}(4)$ — this is true and it is not the obstruction, and a reader who thinks the identities prove the weak pair is a fragment of the primordial force has confused *the arrays are in the algebra* with *the pairs are the sextet*. Second, every identity is one leptoquark plane and one spatial plane, in equal halves — in this basis each half is half primordial and half strong, and a vector built on it would be a coherence between a leptoquark direction and a adjoint direction. Third, the identities are the pair resolution: a canonical rotation inside each $2\times2$ block, holding in every basis with no reference to any dynamics — which is exactly why they cannot encode the mixing, since a statement that is true whatever happens cannot say what happens.

### 4. The mass table, which is the point

| array | the two halves | $m^2$ of each half | mass eigenstate? |
| --- | --- | --- | --- |
| $T_{L,x}$ | $A_{tx}$ and $A_{yz}$ | $32v^2$ and $0$ | no |
| $T_{R,x}$ | $A_{tx}$ and $A_{yz}$ | $32v^2$ and $0$ | no |
| $T_{L,y},T_{R,y}$ | $A_{ty}$ and $A_{xz}$ | $32v^2$ and $0$ | no |
| $T_{L,z},T_{R,z}$ | $A_{tz}$ and $A_{xy}$ | $32v^2$ and $0$ | no |

Every half is a sum of a state at $32v^2$ and a state at $0$: a sum of a heavy and a massless state is a coherence, it has no mass of its own, and it is not a particle.

In the pair basis the mass matrix is visible: since $A_{tx}=-(T_{L,x}+T_{R,x})$ and $A_{yz}=-(T_{L,x}-T_{R,x})$, the block reads

$$
M^2=32v^2\begin{pmatrix}1&1\\[2pt]1&1\end{pmatrix},\qquad\text{matrix eigenvalues in the unnormalized pair basis }64v^2,0,
$$

with the heavy eigenvector $T_{L,x}+T_{R,x}$, which is $-A_{tx}$, a leptoquark plane, and the massless one $T_{L,x}-T_{R,x}$, which is $-A_{yz}$, a spatial plane — the physical states are the leptoquark and the adjoint direction, and the halves are the $45^\circ$ rotated basis. Since $\operatorname{tr}(T_{L}^{2})=\operatorname{tr}(T_{R}^{2})=\tfrac14$ in this unnormalized basis, $64v^{2}$ is a basis-norm artifact, not a physical mass: the physical masses are $32v^{2}$ and $0$ (in the orthonormal basis the block is $16v^{2}\begin{pmatrix}1&1\\1&1\end{pmatrix}$ with eigenvalues $32v^{2},0$).

What a mixing angle needs, and what is missing: mass mixing requires degeneracy — $W_{3}$ and $B$ mix into $Z$ and $\gamma$ because both are massless before the breaking — while here the two halves are split $32v^2$ against $0$, maximally non-degenerate, so there is nothing for them to mix with; the condensate destroys degeneracy by design, and that is what makes the identities bookkeeping rather than dynamics.

### 5. The $45^\circ$, and the factor $2.16$

The coefficients are $\pm\tfrac12$ with equal magnitudes, so the rotation between the plane basis and the pair basis is exactly $45^\circ$, $\cos\theta=\sin\theta=1/\sqrt2$, $\sin^2\theta=0.5$. The measured value is $\sin^2\theta_W=0.23122$, and $0.5/0.23122=2.16$ — a factor of $2.16$ that cannot be adjusted, because the $45^\circ$ comes from the $\tfrac12$ in the identities, which comes from the normalisation of the six halves, which comes from the algebra: any change that moves the angle also breaks the algebra.

What this falsifies and what it does not: it falsifies the reading that the six identities are the electroweak mixing; it does not falsify the identities, which remain exact, and it does not falsify the companion construction, which never uses the identities as a mixing — the correct mixing is three neutral fields, two vacua, rank two, one null direction, computed where the $Z$ and the photon actually are.

### 6. The second closure: confinement scale

A bound state weighs at least the scale that binds it, $m_{\text{composite}}\gtrsim\Lambda_{\text{confine}}$; this is not a dynamical preference but what a bound state is — in QCD the lightest vector is $2.530\times10^{-20}$ against constituents of about $1.082\times10^{-20}$ each, a ratio of $1.18$, the confinement scale being what the mass is made of.

In this model the confinement scale is fixed by experiment: the sextet's own bound is

$$
M_X\ \gtrsim8.169\times10^{-15},
$$

from $K_L\to\mu e$ and not from proton decay, because $B$ moves in thirds and the leading operator is dimension nine. So any $\mathrm{SU}(4)$-bound object weighs hundreds of Planck energies, while a $2.627\times10^{-18}$ composite would need a confinement scale of order $2.614\times10^{-18}$ — this model's is above that by at least three and a half decades, and it is not a parameter that can be dialled, since lowering it would put the sextet inside the reach of a kaon decay that has not been seen.

| where $M_{\mathrm{VR}}$ sits | $M_{\mathrm{VR}}/M_W$ | decades |
| --- | --- | --- |
| the flavour floor, $8.169\times10^{-15}$ | $3.1\times10^{3}$ | $3.49$ |
| the unification preference, $\sim3.268\times10^{-7}$ | $1.2\times10^{11}$ | $11.1$ |

Both close the route, and the floor is the number quoted above, because the floor holds whatever one believes about unification; twenty-two is sometimes quoted, from a $3.268\times10^{-5}$ proton-decay bound that this sector does not carry.

## Five-Sentence Summary

1. Every sextet member has $Q=\pm\tfrac23$, so a zero-triality state built from them has $n-m=3k$ and charge $2k$, an even integer.
2. Hence the weakest channel, $\mathbf3\otimes\bar{\mathbf3}=\mathbf1_0\oplus\mathbf8_0$, gives six neutral vectors from the two values and no charged one.
3. The six exact identities are a $45^\circ$ basis rotation of exact algebra, whose halves each mix a $32v^2$ state with a $0$ state, so they are not mass eigenstates.
4. Reading them as the electroweak mixing would fix $\sin^2\theta=0.5$ against the measured $0.23122$, wrong by a factor $2.16$.
5. The confinement scale is at least $8.169\times10^{-15}$, so a bound state above it cannot be a $2.627\times10^{-18}$ composite.

## One-Sentence Version

The sextet fails as a weak pair both arithmetically, since singlets it builds carry even charge and never $\pm1$, and dimensionally, since any bound state of it weighs at least $8.169\times10^{-15}$.

## What This Simplification Omits

- The checks table, the "distinctions easy to lose" list, the summary, the notation table and further reading; the position paragraphs.

Kept: both boxed closures; the index-structure origin of the charges; the theorem with the $n-m=3k$ proof; the parity argument; the independence from coupling, scale, basis and vacuum; the $\mathbf3\otimes\bar{\mathbf3}$ channel; the identically neutral singlet; the three spin states; the two-value six-neutral count; the all-channels-closed argument; all six identity displays; the three consequences including the $\mathfrak{so}(4)$ remark; the mass table with $32v^2$ and $0$; the $2\times2$ mass matrix with unnormalized-basis matrix eigenvalues $64v^2$ and $0$ (physical $32v^2$, $0$); the degenerate-mixing argument; the $45^\circ$ with $0.5$ and $2.16$ against $0.23122$; the falsified reading; the bound-state argument with QCD's $2.535\times10^{-20}$ and $1.0785\times10^{-20}$; the $8.169\times10^{-15}$ bound from $K_L\to\mu e$ with dimension nine; the $2.627\times10^{-18}$ comparison; and the two-row decades table with twenty-two's provenance.
