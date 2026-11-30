# __The Fifteen AXF Matrices of the Boson Rotors in Detail: Every Matrix, Every Boson, Its Entries, Its Role (simplified)__

----> <a href="../articles_physics/the-15-axf-matrices-of-the-boson-rotors-in-detail-every-matrix-every-boson-its-entries-its-role.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A rotor of this model carries three kinds of nonzero entry and no more — a cosine that stays, a sine that moves, and a phase that multiplies — and a boson's role is decided by which of the three its rotor carries and by which lines it leaves at $1$.

## The Load-Bearing Ideas

### 1. The reading rule, and the one comparison that decides a role

The $j$-th column of $R_a(\theta)=\exp(\theta G_a)$ is the image of the $j$-th basis vector, and the reading rule is the only one used: a $1$ on the diagonal is a line the rotor does not touch; a $\cos\theta$ on the diagonal is a line it touches without moving; a $\sin\theta$ off the diagonal is a line it moves to its partner; an $e^{\pm i\theta}$ or an $i\sin\theta$ is a line it touches with a phase and no motion. The parameter is written $\theta$ once and never $\omega t$, and no rotor here has a half angle, because no array here is half of another.

The comparison that decides the third reading of a role is a commutator. With $\Xi_0=vD$ the breaking direction, the rotor is a symmetry of the vacuum exactly when the array commutes with $D$:

$$
[A,D]=0\quad\Longleftrightarrow\quad R_A(\theta)\,\Xi_0\,R_A(\theta)^{-1}=\Xi_0,
$$

and nine arrays commute with $D$ while six do not — above $M_{\mathrm{VR}}$ a statement about commutators and nothing else, below $M_{\mathrm{VR}}$ the mass split, where a massless boson is a rotor that leaves the vacuum where it was and a heavy one is a rotor that moves it.

### 2. The ledger, one row per boson

| boson | array | the rotor | fixed lines | $m^2$ above $M_{\mathrm{VR}}$ | role |
|---|---|---|---|---|---|
| $B'$ | $iD$ | four phases, one at triple rate | none | $0$ | the vacuum direction, the only rotor reaching the centre |
| $\bar X_{r}$, $X_{r}$ | $A_{tx}$, $iS_{tx}$ | real turn of the lepton–red plane; the same plane phased | $y$, $z$ | $0$ | lepton into red and back; the second amplitude |
| $\bar X_{g}$, $X_{g}$ | $A_{ty}$, $iS_{ty}$ | real turn of the lepton–green plane; phased | $x$, $z$ | $0$ | lepton into green and back; the second amplitude |
| $\bar X_{b}$, $X_{b}$ | $A_{tz}$, $iS_{tz}$ | real turn of the lepton–blue plane; phased | $x$, $y$ | $0$ | lepton into blue and back; the second amplitude |
| $g_{1}$, $g_{2}$ | $A_{xy}$, $iS_{xy}$ | real turn of the red–green plane; phased | $t$, $z$ | $0$ | group rotation; the second amplitude |
| $g_{4}$, $g_{5}$ | $A_{xz}$, $iS_{xz}$ | real turn of the red–blue plane; phased | $t$, $y$ | $0$ | group rotation; the second amplitude |
| $g_{6}$, $g_{7}$ | $A_{yz}$, $iS_{yz}$ | real turn of the green–blue plane; phased | $t$, $x$ | $0$ | group rotation; the second amplitude |
| $T_{c,3}$ | $d_2$ | two opposite phases | $t$, $z$ | $0$ | strong phase, red against green |
| $T_{c,8}$ | $d_3$ | two opposite phases | $t$, $x$ | $0$ | strong phase, green against blue |

The fifth column is zero on every row, and that is the phase and not an omission: above $M_{\mathrm{VR}}$ there is no vacuum, so the spectrum cannot depend on which array it is — the fifteen are degenerate, and the column becomes informative only below $M_{\mathrm{VR}}$, where six rows take $32v^2$ and nine take $0$.

### 3. Two partitions of the same fifteen, and neither is the spectrum's

Fixed lines: fourteen rotors fix exactly two lines and one fixes none — the corner is the only rotor that touches all four lines, and that is why it is the only one that can be central, since a rotor with a fixed line cannot be a multiple of the identity. The lepton line separates the fifteen into eight and seven: eight arrays annihilate $e_t$ — the six off-diagonal spatial arrays and the two spatial diagonals — and their rotors fix the lepton line for every $\theta$; those eight are the octet, and they are the whole answer to what the strong group is. The other seven are the corner, which multiplies $e_t$ by a phase, and the six leptoquarks, which move it into a spatial line. $8+7$ is the partition the ledger of the spectrum does not show. And reality separates them into six and nine: the six real planes give real matrices for every $\theta$, the nine complex arrays give complex matrices except at $\theta\in\pi\mathbb{Z}$ — at the half-turn the nine become real, and at $\theta=\pi$ every one of the fifteen is a diagonal of $\pm1$.

### 4. The corner: four phases, no off-diagonal entry, and the only central rotor

$$
iD=i\begin{pmatrix}-3&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix},\qquad \exp(\theta iD)=\begin{pmatrix}e^{-3i\theta}&0&0&0\\0&e^{i\theta}&0&0\\0&0&e^{i\theta}&0\\0&0&0&e^{i\theta}\end{pmatrix}.
$$

Four phases, and the only rotor of the fifteen with no off-diagonal entry at all: three $e^{i\theta}$ and one $e^{-3i\theta}$, the corner cell being the one the array's $-3$ decides — the exponents sum to zero, $(-3)+1+1+1=0$, which is the tracelessness of the array read on the rotor, and a rotor whose exponents sum to zero has determinant one, which is the whole of why the fifteen sit in $\mathrm{SU}(4)$. The lepton line is multiplied by a phase running three times as fast and backwards, each spatial line by a phase running forwards; in the frame where the strong phase is removed the lepton runs at four times the rate, $\exp(\theta iD)=e^{i\theta}\operatorname{diag}(e^{-4i\theta},1,1,1)$.

This is the array the vacuum is built from — $\Xi_0=vD$ with $D$ the same diagonal and the $i$ removed, and $B-L=\tfrac13D$ on the quartet — and its rotor is the only one that reaches the centre, four times a turn, $\exp(k\tfrac{\pi}{2}iD)=i^k\mathbb{1}$, $k=0,1,2,3$: the statement that the corner is the one generator the first breaking leaves alone has the rotor form that the one rotor which can be a multiple of the identity is the one whose array the first vacuum is made of. The lepton line is a different matter — there the corner acts as the phase $-3i$ and not as a multiple of the identity, which is why the doublet vev on that line breaks the charge the first vev preserves. No other rotor is central inside a turn: the twelve plane rotors and the two spatial diagonals are central only at $\theta\in2\pi\mathbb{Z}$, with value $+1$.

### 5. The six leptoquarks and the six spatial planes: one plane, two amplitudes

Each of the three spatial lines gives a plane with the lepton line, and each plane carries two arrays: the real one, whose rotor turns the plane by the full angle, and the imaginary one, whose rotor turns the same plane and multiplies the moved amplitude by $i$ — the first moves a real vector to a real vector, the second does not, and that is the whole difference between the two amplitudes of one complex field. So the pair is one plane, one angle, and two phases of one field, not two bosons: the rotor of $iS_{jk}$ is the rotor of $A_{jk}$ with one factor of $i$ on the off-diagonal pair.

The spatial block is the same with the lepton line replaced by a spatial line: $A_{xy}$ turns red into green and fixes $t$ and $z$; $iS_{xy}$ does the same with the phase; and the two spatial diagonals give two opposite phases, $\exp(\theta d_2)=\operatorname{diag}(1,e^{i\theta},e^{-i\theta},1)$ and $\exp(\theta d_3)=\operatorname{diag}(1,1,e^{i\theta},e^{-i\theta})$. The count that follows is fifteen arrays and fifteen rotors — eight of them the spatial block, seven the corner and the six mixed planes — and the redundancy the corpus warns about is not in this list: the six composites are products of two of these rotors and not rotors of their own:

$$
\exp(\theta A_{ta})=\exp(-\theta T_{L,a})\exp(-\theta T_{R,a}),\qquad [T_{L,a},T_{R,b}]=0,
$$

so the half angle of a composite is the full angle of the plane it is half of, and the rank of the fifteen as $4\times4$ matrices is fifteen.

### 6. What the rotor entries say that the array entries do not

- A vertex is not an amplitude: the array's entry is $1$ or $i$ and says which two lines the boson can join; the rotor's entry is $\sin\theta$ and says how much of one line has become the other after a finite parameter. Above $M_{\mathrm{VR}}$ the two agree in the only way they can — the vertex unsuppressed and the amplitude a circle; below $M_{\mathrm{VR}}$ six directions are heavy and their circle is no longer free: $\theta$ is then a field and not a symmetry parameter, the vacuum sits at one value, and the oscillation about that value is the $32v^2$.
- The rotor carries a split that the vacuum turns into a mass: nine rotors commute with $D$ and six do not, the six exactly the mixed planes — so "massless" and "the rotor is a symmetry of the vacuum" are one statement and not two; the corner is in the nine and fixes no line, the octet is in the nine and fixes the lepton line, which is why the ledger of the mass and the ledger of what the rotors do are two different partitions.
- The two amplitudes of a plane are not two bosons: one plane, one angle, two phases of one field.
- No rotor in the article has a half angle: the fifteen are independent and none is half of another.

Check numbers kept: the closed forms against the eigen-decomposition at $\theta=0.37$, $0.4$, $1.1$, $2.3$, maximum deviation $2.2\times10^{-16}$; the period $\lVert R(2\pi)-\mathbb{1}\rVert\le7.4\times10^{-16}$ on all fifteen; the reality test giving $2.1\times10^{-17}$ on the six and $0.93$ on the nine; the vacuum comparison displacing $\Xi_0$ by $1.13$ at $\theta=0.3$ for the six and not for the nine; the masses $\operatorname{tr}([G,\Xi_0]^{\dagger}[G,\Xi_0])$ equal to $32$ six times and $0$ nine times with $v=1$; and $\operatorname{tr}(d_2d_3)=+1$, the only nonzero off-diagonal entry of the fifteen.

## Five-Sentence Summary

1. A rotor's entries are read off its columns, and the four readings are: $1$ untouched, $\cos\theta$ touched but unmoved, $\sin\theta$ moved to a partner, and $e^{\pm i\theta}$ or $i\sin\theta$ a phase with no motion.
2. One row per boson gives the corner at four phases with no fixed line, six leptoquarks fixing two spatial lines and moving the lepton line, six spatial planes fixing the lepton line and one spatial line, and two spatial diagonals with opposite phases — all with $m^2=0$ above $M_{\mathrm{VR}}$ because there is no vacuum there.
3. Fourteen rotors fix two lines and one fixes none, so the corner is the only one that can be central; eight arrays annihilate $e_t$ and are the octet, seven do not, and six are real against nine complex, real at the half-turn where all fifteen become diagonals of $\pm1$.
4. The corner's exponents sum to zero, $(-3)+1+1+1=0$, which is tracelessness and determinant one, and it is central four times a turn with values $i^k$, the vacuum direction $B-L=\tfrac13D$ being the array it is made from.
5. The commutator $[A,D]=0$ for nine arrays and not six is what becomes the mass split $32v^2$ against $0$, so a vertex is not an amplitude and the two amplitudes of a plane are one field, with no half angle anywhere in the fifteen.

## One-Sentence Version

Reading each of the fifteen rotors by its entries — a cosine that stays, a sine that moves, a phase that multiplies, and a one that leaves a line alone — gives each boson its role, with the corner the only rotor touching all four lines and reaching the centre and the octet exactly the eight rotors that never touch the lepton line.

## What This Simplification Omits

- The per-boson sections printing every $4\times4$ array and its rotor one at a time, the fourteen rows of the ledger's per-boson detail, the sixteen-row checks table, and the summary, notation table and further reading.

Kept: the reading rule; the commutator equivalence with nine against six; the full ledger with fixed lines, masses and roles; the $8+7$, six-and-nine and two-fixed-lines partitions; the corner's matrix, exponent sum, centrality and vacuum reading; the one-plane-two-amplitudes argument with the composite rotor identity; all four "what the rotor says" statements; and every numerical tolerance quoted.
