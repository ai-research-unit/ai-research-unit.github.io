# __The Fifteen AXF Matrices of the Boson Rotors in Detail: Every Matrix, Every Boson, Its Entries, Its Role__

----> <a href="../articles_physics_simplified/the-15-axf-matrices-of-the-boson-rotors-in-detail-every-matrix-every-boson-its-entries-its-role_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [Construction of the AXF Matrices of the Rotors of the Fifteen Generators](construction-of-the-axf-matrices-of-the-rotors.html) gives one closed form per array and proves that the fifteen are elementary. **This article takes the fifteen one at a time, in the boson order, and asks of each what its matrix does**: which lines the array moves, which lines its rotor leaves alone, and what that makes the boson.

**The answer in one line.** A rotor of this model carries three kinds of nonzero entry and no more — a cosine that stays, a sine that moves, and a phase that multiplies — and **a boson's role is decided by which of the three its rotor carries and by which lines it leaves at $1$.**

**Four articles, four questions, and this is the fourth.** [The construction article](construction-of-the-axf-matrices-of-the-fifteen-generators.html) answers *what is the array*. [The rotors construction](construction-of-the-axf-matrices-of-the-rotors.html) answers *what is the closed form*. [The rotors article](the-rotors-of-the-fifteen-generators.html) answers *which space does the rotor turn, and why is none of them a boost*. [The bosons-in-detail article](the-15-axf-matrices-of-the-bosons-in-detail.html) answers *what is the spectrum and what is the mass*. **This article answers *what does the matrix do to the four lines, and what is the boson for*** — one section per boson, with the array and its rotor printed side by side.

**Why the rotor and not only the array, said once.** The array's entry is a vertex: it says which two lines a boson can join, and the Feynman rule reads it directly. **The rotor's entry is an amplitude**: it says how much of a line has become the other line after a finite parameter $\theta$, and it is the vertex summed to all orders. **The two are not the same object read twice**, and the distance between them is the mass — which is why the same $\sin\theta$ is an oscillation on the massless directions and a frozen amplitude on the heavy ones.

**Why "role" and not "fate".** A fate is what the vacuum does to a boson, and [the bosons-in-detail article](the-15-axf-matrices-of-the-bosons-in-detail.html) gives it in one column: $32v^{2}$ six times, zero nine times, **below $M_{\mathrm{VR}}$**; above $M_{\mathrm{VR}}$ the column is zero on all fifteen and there is no fate to state. **A role is what the boson does to the four lines**, and it is phase-free: the corner multiplies all four lines by phases, the octet leaves the lepton line untouched, and neither sentence needs the vacuum. **Two partitions of the same fifteen, and this article keeps them apart.**

## Conventions

**The frame, the order and the arrays are the corpus's, and only the reading is this article's.** The quartet is ordered $(t,x,y,z)$, $E_{jk}$ is the matrix unit in that order, $A_{jk}=E_{jk}-E_{kj}$ is the real plane, $iS_{jk}=i(E_{jk}+E_{kj})$ is the imaginary plane, $iD=i\operatorname{diag}(-3,1,1,1)$ is the corner, and $d_{2}=i\operatorname{diag}(0,1,-1,0)$, $d_{3}=i\operatorname{diag}(0,0,1,-1)$ are the two spatial diagonals. **Every array is anti-Hermitian and traceless**, and its rotor is

$$
R_{a}(\theta)=\exp\bigl(\theta\,G_{a}\bigr),
\qquad
\theta\ \text{real},
$$

**with the parameter written $\theta$ once and never $\omega t$**, since this article is about the matrix and not about the clock.

**The diagonal is written in the declared frame, and two of the sections below use the broken phase's names for it.** The three diagonal arrays of the fifteen are $iM_{j}=i(E_{jj}-E_{tt})$, $j=x,y,z$, and **the direction the vacuum is built from is their sum**, $iD=i(M_{x}+M_{y}+M_{z})$, which is printed here as the corner and is not a sixteenth array. **A basis that contains $iD$ is still a basis**: with $d_{2}$ and $d_{3}$ it spans the same three dimensions, the frame's pairwise differences being $M_{x}-M_{y}$ and $M_{y}-M_{z}$ and its sum being $D$. **No rotor below depends on that choice**, because a rotor is $\exp(\theta G)$ of a single array, and every array printed is either a plane or one diagonal direction. [The Symmetric Diagonal Frame](the-symmetric-diagonal-frame-of-the-fifteen.html) proves the frame, its orbit under the permutation of $x,y,z$, and why $\mathfrak{su}(3)$ cannot repeat it.

**The reading rule, and it is the only one used below.** The $j$-th column of $R_{a}(\theta)$ is the image of the $j$-th basis vector. **A $1$ on the diagonal is a line the rotor does not touch. A $\cos\theta$ on the diagonal is a line it touches without moving. A $\sin\theta$ off the diagonal is a line it moves to its partner. A $e^{\pm i\theta}$ or a $i\sin\theta$ is a line it touches with a phase and no motion.**

**Why $\theta$ and never a half angle.** None of the fifteen is half of another array, so none of the fifteen has a half angle in its rotor. **The $\tfrac12$ appears only when a composite is exponentiated**, and §*What the Rotor Entries Say That the Array Entries Do Not* says where the composites sit.

**One comparison decides the third reading of a role, and it is a commutator.** With $Ξ_{0}=vD$ the breaking direction, the rotor is a symmetry of the vacuum exactly when the array commutes with $D$ — and **the commutator is an algebraic fact whether or not a vacuum is put in front of it**:

$$
[A,D]=0
\quad\Longleftrightarrow\quad
R_{A}(\theta)\,Ξ_{0}\,R_{A}(\theta)^{-1}=Ξ_{0}.
$$

**Nine arrays commute with $D$ and six do not.** Above $M_{\mathrm{VR}}$ that is a statement about commutators and nothing else; **below $M_{\mathrm{VR}}$ it becomes the mass split, and a massless boson is then a rotor that leaves the vacuum exactly where it was while a heavy one moves it.** That is the Higgs mechanism in the language of this article, and it is checked in the table at the end.

## The Ledger of the Fifteen, Read on the Rotors

**One row per boson, and the rotor's shape is the row's middle.**

| boson | array | the rotor | fixed lines | $m^{2}$ above $M_{\mathrm{VR}}$ | role |
| --- | --- | --- | --- | --- | --- |
| $B'$ | $iD$ | four phases, one at triple rate | none | $0$ | the vacuum direction, and the only rotor that reaches the centre |
| $\bar X_{r}$ | $A_{tx}$ | real turn of the lepton–red plane | $y$, $z$ | $0$ | lepton into red and back |
| $X_{r}$ | $iS_{tx}$ | the same plane, phased | $y$, $z$ | $0$ | the second amplitude of the same pair |
| $\bar X_{g}$ | $A_{ty}$ | real turn of the lepton–green plane | $x$, $z$ | $0$ | lepton into green and back |
| $X_{g}$ | $iS_{ty}$ | the same plane, phased | $x$, $z$ | $0$ | the second amplitude |
| $\bar X_{b}$ | $A_{tz}$ | real turn of the lepton–blue plane | $x$, $y$ | $0$ | lepton into blue and back |
| $X_{b}$ | $iS_{tz}$ | the same plane, phased | $x$, $y$ | $0$ | the second amplitude |
| $g_{1}$ | $A_{xy}$ | real turn of the red–green plane | $t$, $z$ | $0$ | group rotation |
| $g_{2}$ | $iS_{xy}$ | the same plane, phased | $t$, $z$ | $0$ | the second amplitude of the plane |
| $g_{4}$ | $A_{xz}$ | real turn of the red–blue plane | $t$, $y$ | $0$ | group rotation |
| $g_{5}$ | $iS_{xz}$ | the same plane, phased | $t$, $y$ | $0$ | the second amplitude of the plane |
| $g_{6}$ | $A_{yz}$ | real turn of the green–blue plane | $t$, $x$ | $0$ | group rotation |
| $g_{7}$ | $iS_{yz}$ | the same plane, phased | $t$, $x$ | $0$ | the second amplitude of the plane |
| $T_{c,3}$ | $d_{2}$ | two opposite phases | $t$, $z$ | $0$ | strong phase, red against green |
| $T_{c,8}$ | $d_{3}$ | two opposite phases | $t$, $x$ | $0$ | strong phase, green against blue |

**The fifth column is zero on every row, and that is the phase and not an omission.** Above $M_{\mathrm{VR}}$ there is no vacuum, so the spectrum of a rotor cannot depend on which array it is: **the fifteen are degenerate, and the column becomes informative only below $M_{\mathrm{VR}}$, where six rows take $32v^{2}$ and nine take $0$** — [The Restructuring of the Primordial Model](the-restructuring-of-the-primordial-model-and-the-mass-of-the-six-leptoquarks.html)'s computation.

**Fixed lines: fourteen rotors fix exactly two lines, and one fixes none.** The corner is the only rotor of the fifteen that touches all four lines, **and that is why it is the only one that can be central**: a rotor with a fixed line cannot be a multiple of the identity.

**The lepton line separates the fifteen into eight and seven.** Eight arrays annihilate $e_{t}$ — the six off-diagonal spatial arrays and the two spatial diagonals — and their rotors fix the lepton line for every $\theta$. **Those eight are the octet**, and they are the whole answer to "what the strong group is": the set of rotors that turn the three lines and leave the lepton alone. The other seven are the corner, which multiplies $e_{t}$ by a phase, and the six leptoquarks, which move it into a spatial line. **$8+7$ is the partition the ledger of the spectrum does not show.**

**Reality separates them into six and nine, and the split is the one the SU(4)–SO(4) note proves.** The six real planes give real matrices for every $\theta$; the nine complex arrays give complex matrices except at $\theta\in\pi\mathbb{Z}$. **At the half-turn the nine become real, and at $\theta=\pi$ every one of the fifteen is a diagonal of $\pm1$.**

## The Corner: $B'$, the Array the Vacuum Is Built From

$$
iD=i\begin{pmatrix}-3&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix},
\qquad
\exp\bigl(\theta\,iD\bigr)=
\begin{pmatrix}
e^{-3i\theta}&0&0&0\\
0&e^{i\theta}&0&0\\
0&0&e^{i\theta}&0\\
0&0&0&e^{i\theta}
\end{pmatrix}.
$$

**The entries.** Four phases, and the only rotor of the fifteen with no off-diagonal entry at all. **Three entries are $e^{i\theta}$ and one is $e^{-3i\theta}$**, and the corner cell is the one the array's $-3$ decides: the four exponents sum to zero, $(-3)+1+1+1=0$, which is the tracelessness of the array read on the rotor. **A rotor whose exponents sum to zero has determinant one**, and that is the whole of the reason the fifteen sit in $\mathrm{SU}(4)$.

**The reading.** The rotor multiplies the lepton line by a phase that runs three times as fast and backwards, and each spatial line by a phase that runs forwards. **In the frame where the strong phase is removed the lepton runs at four times the rate**, $\exp(\theta iD)=e^{i\theta}\operatorname{diag}(e^{-4i\theta},1,1,1)$, which is the display [the charge-quantisation article](charge-quantisation-from-the-fourth-line-one-trace-one-third.html) prints from a different starting point.

**The role.** This is the array the vacuum is built from: $Ξ_{0}=vD$ with $D$ the same diagonal and $i$ removed, and $B-L=\tfrac13D$ on the quartet. **Its rotor is the only one of the fifteen that reaches the centre, and it reaches it four times a turn**:

$$
\exp\Bigl(k\tfrac{\pi}{2}\,iD\Bigr)=i^{k}\,\mathbb{1},
\qquad k=0,1,2,3,
$$

**so the statement that the corner is the one generator the first breaking leaves alone has a rotor form: the one rotor that can be a multiple of the identity is the one whose array the first vacuum is made of.** The lepton line is a different matter — there the corner acts as the phase $-3i$ and not as a multiple of the identity, which is why the doublet vev on that line breaks the charge the first vev preserves (*The Quantum Numbers Below the Restructuring*). No other rotor of the fifteen is ever central inside a turn: the twelve plane rotors and the two spatial diagonals are central only at $\theta\in2\pi\mathbb{Z}$, and the value there is $+1$.

## The Six Leptoquarks: The Rotors That Move the Lepton Line

**One plane, two amplitudes, and the same rotor up to a factor of $i$.** Each of the three spatial lines gives a plane with the lepton line, and each plane carries two arrays: the real one, whose rotor turns the plane by the full angle, and the imaginary one, whose rotor turns the same plane and multiplies the moved amplitude by $i$. **The first moves a real vector to a real vector; the second does not, and that is the whole difference between the two amplitudes of one complex field.**

### $\bar X_{r}$: $A_{tx}$, the real turn of the lepton–red plane

$$
A_{tx}=\begin{pmatrix}0&1&0&0\\-1&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix},
\qquad
\exp\bigl(\theta A_{tx}\bigr)=
\begin{pmatrix}
\cos\theta&\sin\theta&0&0\\
-\sin\theta&\cos\theta&0&0\\
0&0&1&0\\
0&0&0&1
\end{pmatrix}.
$$

**The entries.** Four nonzero entries and two fixed lines. **The $\cos\theta$ pair sits on the two lines the plane uses; the $\pm\sin\theta$ pair sits off the diagonal, with the $+$ at $(t,x)$ and the $-$ at $(x,t)$**; the $y$ and $z$ lines carry a $1$ and are untouched. **Real, with the off-diagonal pair antisymmetric, so the matrix is orthogonal**, and at $\theta=0.4$ the image of $e_{t}$ is $(0.9211,\,-0.3894,\,0,\,0)$.

**The reading.** The rotor takes the lepton line into the red line and keeps its length: **$\sin\theta$ is the amplitude that has become spatial after a finite parameter, and $\cos\theta$ is the amplitude that has stayed leptonic.** The two are one circle, and **the entry never exceeds one**, which is the difference between this rotor and a boost.

**The role.** $\bar X_{r}$ is the amplitude of the red plane: **the boson whose rotor moves the lepton line into the red line and back**, which is the definition read on the matrix rather than on the charges. **Mass $0$ above $M_{\mathrm{VR}}$.** **Below VR — a phase this article does not enter, and a value computed in *Biquaternion Universe Vacuum Restructuring (VR)* — it is heavy, $32v^{2}$, and the mass has a rotor form: it is one of the six rotors that do not commute with $D$**, since $[A_{tx},D]\ne0$ and the rotor conjugates $D$ into a different diagonal.

**The plane closes.** $[A_{tx},iS_{tx}]=2i(E_{tt}-E_{xx})=-\tfrac23\bigl(iD+2d_{2}+d_{3}\bigr)$, **so the plane's two rotors and one diagonal combination generate an $\mathfrak{su}(2)$** — which is why the two amplitudes are one doublet and why no third amplitude sits on the same plane.

### $X_{r}$: $iS_{tx}$, the same plane with a phase on the moved amplitude

$$
iS_{tx}=\begin{pmatrix}0&i&0&0\\i&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix},
\qquad
\exp\bigl(\theta\,iS_{tx}\bigr)=
\begin{pmatrix}
\cos\theta&i\sin\theta&0&0\\
i\sin\theta&\cos\theta&0&0\\
0&0&1&0\\
0&0&0&1
\end{pmatrix}.
$$

**The entries.** The same four cells and the same two fixed lines, with the off-diagonal pair now $+i\sin\theta$ on both sides. **Symmetric instead of antisymmetric, and imaginary instead of real**, so the matrix is unitary and not orthogonal: at $\theta=0.4$ the image of $e_{t}$ is $(0.9211,\,0.3894i,\,0,\,0)$.

**The reading.** The $\cos\theta$ entries are the same as the real plane's; **the difference is entirely in the off-diagonal pair, and it is one factor of $i$.** So the rotor does not turn the real plane — it rotates the *complexified* plane, and on the circular lines $e_{t}\pm ie_{x}$ it is a pure phase, $e^{\pm i\theta}$.

**The role.** $X_{r}$ is the second amplitude of the same complex leptoquark field. **Its rotor coincides with $\bar X_{r}$'s at exactly the half-turns**, $\exp(\pi iS_{tx})=\exp(\pi A_{tx})=\operatorname{diag}(-1,-1,1,1)$, because there $\sin\pi=0$ and the $i$ has nothing to multiply. **Away from those points the two rotors differ, and the difference is what makes the pair a complex field rather than two real ones.**

### $\bar X_{g}$: $A_{ty}$, the real turn of the lepton–green plane

$$
A_{ty}=\begin{pmatrix}0&0&1&0\\0&0&0&0\\-1&0&0&0\\0&0&0&0\end{pmatrix},
\qquad
\exp\bigl(\theta A_{ty}\bigr)=
\begin{pmatrix}
\cos\theta&0&\sin\theta&0\\
0&1&0&0\\
-\sin\theta&0&\cos\theta&0\\
0&0&0&1
\end{pmatrix}.
$$

**The entries.** The same pattern one line over: $+\sin\theta$ at $(t,y)$, $-\sin\theta$ at $(y,t)$, $\cos\theta$ on the lepton and green lines, $1$ on $x$ and $z$. **The $y$ line is now turned where it was fixed before, and the $x$ line is now fixed where it was turned**, and that exchange is the whole difference from the red plane.

**The reading.** $\exp(\theta A_{ty})e_{t}=\cos\theta\,e_{t}-\sin\theta\,e_{y}$, **the same circle with a different partner.** The star carries the array to a spatial plane with a minus, $\star A_{ty}=-A_{xz}$, and **the minus is the orientation of the pair $(x,z)$ against the order of the quartet** — it reappears in the recombination $A_{xz}=+(T_{L,y}-T_{R,y})$, the one plus sign among the six.

**The role.** $\bar X_{g}$ is the green amplitude, with the same charge $-\tfrac23$ and the same mass: $0$ above $M_{\mathrm{VR}}$, and one common value below it. **That value is identical in the three spatial lines because the three eigenvalues of $D$ there are equal**: the rotor's $\cos$ and $\sin$ are the same functions of $\theta$ on all six mixed planes, and the line enters only through which one is named.

### $X_{g}$: $iS_{ty}$, the same plane with the phase

$$
iS_{ty}=\begin{pmatrix}0&0&i&0\\0&0&0&0\\i&0&0&0\\0&0&0&0\end{pmatrix},
\qquad
\exp\bigl(\theta\,iS_{ty}\bigr)=
\begin{pmatrix}
\cos\theta&0&i\sin\theta&0\\
0&1&0&0\\
i\sin\theta&0&\cos\theta&0\\
0&0&0&1
\end{pmatrix}.
$$

**The entries.** $+i\sin\theta$ at $(t,y)$ and $(y,t)$, $\cos\theta$ on the two turned lines, $1$ on the other two. **Unitary, not orthogonal; real at the half-turn and nowhere else in a turn.**

**The reading.** $\exp(\theta\,iS_{ty})e_{t}=\cos\theta\,e_{t}+i\sin\theta\,e_{y}$: **the moved amplitude has gained a quarter turn**, so the lepton line does not become green — it becomes green with a phase, and a real apparatus cannot see that direction.

**The role.** $X_{g}$ completes the green pair exactly as $X_{r}$ completes the red one. **The reading worth keeping is the negative one**: nothing in the rotor of $X_{g}$ is new relative to $X_{r}$ except the name of a line, **so the six leptoquark rotors are one rotor read on three planes and in two amplitudes**, and the model has one leptoquark mass and not six.

### $\bar X_{b}$: $A_{tz}$, the real turn of the lepton–blue plane

$$
A_{tz}=\begin{pmatrix}0&0&0&1\\0&0&0&0\\0&0&0&0\\-1&0&0&0\end{pmatrix},
\qquad
\exp\bigl(\theta A_{tz}\bigr)=
\begin{pmatrix}
\cos\theta&0&0&\sin\theta\\
0&1&0&0\\
0&0&1&0\\
-\sin\theta&0&0&\cos\theta
\end{pmatrix}.
$$

**The entries.** $+\sin\theta$ at $(t,z)$, $-\sin\theta$ at $(z,t)$, $\cos\theta$ on the lepton and blue lines, $1$ on $x$ and $y$. **The last of the three mixed planes, and its star image is the spatial plane that shares its label**, $\star A_{tz}=+A_{xy}$.

**The reading.** $\exp(\theta A_{tz})e_{t}=\cos\theta\,e_{t}-\sin\theta\,e_{z}$, with both spatial lines $x$ and $y$ fixed. **The rotor is a rotation of the pair (lepton, blue) and the identity on the other pair** — the sharpest single example of "a plane rotor is a rotation in two lines and nothing elsewhere".

**The role.** $\bar X_{b}$ is the blue amplitude, charge $-\tfrac23$, mass $0$ above $M_{\mathrm{VR}}$, and its plane's bracket closes the third way, $[A_{tz},iS_{tz}]=-\tfrac23 iD+\tfrac23 d_{2}+\tfrac43 d_{3}$. **The three closures are the three independent diagonal combinations of the corner and the two strong phases**, so each leptoquark plane closes with the diagonal sector and no leptoquark plane closes with another.

### $X_{b}$: $iS_{tz}$, the last of the six

$$
iS_{tz}=\begin{pmatrix}0&0&0&i\\0&0&0&0\\0&0&0&0\\i&0&0&0\end{pmatrix},
\qquad
\exp\bigl(\theta\,iS_{tz}\bigr)=
\begin{pmatrix}
\cos\theta&0&0&i\sin\theta\\
0&1&0&0\\
0&0&1&0\\
i\sin\theta&0&0&\cos\theta
\end{pmatrix}.
$$

**The entries.** $+i\sin\theta$ at $(t,z)$ and $(z,t)$, $\cos\theta$ on the turned pair, $1$ on the two spatial lines it does not use. **The sixth and last of the heavy rotors.**

**The reading.** $\exp(\theta\,iS_{tz})e_{t}=\cos\theta\,e_{t}+i\sin\theta\,e_{z}$. **With this rotor the six are complete and the count of heavy vectors is six**, and the count is the number of arrays that move the lepton line without being the corner.

**The role.** $X_{b}$ is the blue amplitude, and **the six it completes are the only set that moves the lepton line**: six rotors, one mass, three spatial lines, two amplitudes, and six charges that sum to zero. **Above $M_{\mathrm{VR}}$ that mass is zero, like the other nine.** **The rotor language adds one fact to the ledger's**: all six have the same $\cos$ and the same $\sin$, so the six are degenerate by the shape of the rotor and not by a symmetry of any potential.

## The Six Spatial-Plane Rotors: The Rotors That Leave the Lepton Line Alone

**The six below are the cells of the $3\times3$ block, and above $M_{\mathrm{VR}}$ they are directions of one group and no particles.** **The word *gluon* is the broken phase's name for them**, available once $\mathrm{SU}(3)$ is a local factor; the rotors do not change with the name.

**The complement of the previous section, and its statement is negative and exact: these six rotors fix $e_{t}$ for every $\theta$, and $e_{t}$ is the one line they all leave alone.** Each turns a spatial plane; each has a real and an imaginary amplitude; **none of them moves the lepton line, which is what "the strong group is the stabiliser" means when it is written on a rotor.**

### $g_{1}$: $A_{xy}$, the real turn of the red–green plane

$$
A_{xy}=\begin{pmatrix}0&0&0&0\\0&0&1&0\\0&-1&0&0\\0&0&0&0\end{pmatrix},
\qquad
\exp\bigl(\theta A_{xy}\bigr)=
\begin{pmatrix}
1&0&0&0\\
0&\cos\theta&\sin\theta&0\\
0&-\sin\theta&\cos\theta&0\\
0&0&0&1
\end{pmatrix}.
$$

**The entries.** Two $1$s on the lines outside the plane, the $\cos\theta$ pair on red and green, and the $\pm\sin\theta$ pair between them. **The lepton line carries a $1$ and so does the blue line**, and those two $1$s are the article's statement that the strong group leaves the lepton alone.

**The reading.** $\exp(\theta A_{xy})e_{x}=\cos\theta\,e_{x}-\sin\theta\,e_{y}$ with $e_{t}=e_{t}$ and $e_{z}=e_{z}$: **a rotation of the three lines read inside the quartet.** At $\theta=\pi$ the rotor is the sign flip on the red–green plane, $\operatorname{diag}(1,-1,-1,1)$, **which is an involution of the group and not only a rotation of a plane: applied twice it gives the identity, and it is the element of order two a reader meets again at the centre.**

**The role.** $g_{1}$ is a cell of the red–green plane, and its rotor is a symmetry of the vacuum in the exact sense of the comparison above: $[A_{xy},D]=0$, so $R_{A_{xy}}(\theta)Ξ_{0}R_{A_{xy}}(\theta)^{-1}=Ξ_{0}$ for every $\theta$. **The rotor is the local transformation of the unbroken strong group**, and the zero mass is that sentence and not a separate computation.

### $g_{2}$: $iS_{xy}$, the same plane with the phase

$$
iS_{xy}=\begin{pmatrix}0&0&0&0\\0&0&i&0\\0&i&0&0\\0&0&0&0\end{pmatrix},
\qquad
\exp\bigl(\theta\,iS_{xy}\bigr)=
\begin{pmatrix}
1&0&0&0\\
0&\cos\theta&i\sin\theta&0\\
0&i\sin\theta&\cos\theta&0\\
0&0&0&1
\end{pmatrix}.
$$

**The entries.** The same four cells, one $i$ on each off-diagonal entry, and the same two $1$s. **Unitary and complex; real at the half-turns, where it equals $g_{1}$'s rotor.**

**The reading.** $\exp(\theta\,iS_{xy})e_{x}=\cos\theta\,e_{x}+i\sin\theta\,e_{y}$: **the same rotation with the moved amplitude phased**, and the circular lines $e_{x}\pm ie_{y}$ are multiplied by $e^{\mp i\theta}$.

**The role.** $g_{2}$ is the second cell of the red–green plane, and **the pair $\{g_{1},g_{2}\}$ is one complex strong field**: the two rotors differ by the $i$ on the off-diagonal pair, which is the statement that the two arrays are the two amplitudes of one cell pair. **A spatial plane contributes one complex field and not two real ones**, which is why the six off-diagonal spatial arrays carry three complex strong fields, one per plane.

### $g_{4}$: $A_{xz}$, the real turn of the red–blue plane

$$
A_{xz}=\begin{pmatrix}0&0&0&0\\0&0&0&1\\0&0&0&0\\0&-1&0&0\end{pmatrix},
\qquad
\exp\bigl(\theta A_{xz}\bigr)=
\begin{pmatrix}
1&0&0&0\\
0&\cos\theta&0&\sin\theta\\
0&0&1&0\\
0&-\sin\theta&0&\cos\theta
\end{pmatrix}.
$$

**The entries.** $+\sin\theta$ at $(x,z)$, $-\sin\theta$ at $(z,x)$, $\cos\theta$ on red and blue, $1$ on the lepton and green lines. **The middle of the three spatial planes, and the one whose star carries the minus**, $\star A_{xz}=-A_{ty}$.

**The reading.** $\exp(\theta A_{xz})e_{x}=\cos\theta\,e_{x}-\sin\theta\,e_{z}$ with the lepton and green lines fixed. **At $\theta=0.4$ the image of $e_{x}$ is $(0,\,0.9211,\,0,\,-0.3894)$**, real, orthogonal, and confined to the spatial block.

**The role.** $g_{4}$, the real cell of the red–blue plane, massless by the same commutator. **Its bracket with its own imaginary partner gives a difference of two frame directions and not a single one**, $[A_{xz},iS_{xz}]=2i(E_{xx}-E_{zz})=2i(M_{x}-M_{z})$: **the middle spatial plane sees both directions of the spatial block's Cartan**, which is why the spatial block's three brackets are $2i(M_{x}-M_{y})$, $2i(M_{x}-M_{z})$ and $2i(M_{y}-M_{z})$ and not three copies of one.

### $g_{5}$: $iS_{xz}$, the same plane with the phase

$$
iS_{xz}=\begin{pmatrix}0&0&0&0\\0&0&0&i\\0&0&0&0\\0&i&0&0\end{pmatrix},
\qquad
\exp\bigl(\theta\,iS_{xz}\bigr)=
\begin{pmatrix}
1&0&0&0\\
0&\cos\theta&0&i\sin\theta\\
0&0&1&0\\
0&i\sin\theta&0&\cos\theta
\end{pmatrix}.
$$

**The entries.** $+i\sin\theta$ at $(x,z)$ and $(z,x)$, $\cos\theta$ on the two turned lines, $1$ on the lepton and green lines. **Unitary, and real at $\theta=\pi$.**

**The reading.** $\exp(\theta\,iS_{xz})e_{x}=\cos\theta\,e_{x}+i\sin\theta\,e_{z}$: **the phasing of the red–blue plane**, and the second of the three complex group rotations.

**The role.** $g_{5}$ is the second cell of the red–blue plane, massless and unbroken. **The spatial block's rotor content is therefore three real rotations, three complex rotations and two diagonal phases**, and only the first three are rotations of the quartet — **a reader who expects eight rotation angles finds six turns and two phases.**

### $g_{6}$: $A_{yz}$, the real turn of the green–blue plane

$$
A_{yz}=\begin{pmatrix}0&0&0&0\\0&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix},
\qquad
\exp\bigl(\theta A_{yz}\bigr)=
\begin{pmatrix}
1&0&0&0\\
0&1&0&0\\
0&0&\cos\theta&\sin\theta\\
0&0&-\sin\theta&\cos\theta
\end{pmatrix}.
$$

**The entries.** $+\sin\theta$ at $(y,z)$, $-\sin\theta$ at $(z,y)$, $\cos\theta$ on green and blue, and the $1$s on the lepton and red lines. **The only plane of the six that leaves the red line and the lepton line as $1$s**, and $\star A_{yz}=+A_{tx}$.

**The reading.** $\exp(\theta A_{yz})e_{y}=\cos\theta\,e_{y}-\sin\theta\,e_{z}$. **The rotor is a rotation of the last pair of indices**, and its half-turn is the sign flip on that pair.

**The role.** $g_{6}$, the real cell of the green–blue plane, massless. **Its bracket with its partner is the third of the three differences**, $[A_{yz},iS_{yz}]=2i(E_{yy}-E_{zz})=2i(M_{y}-M_{z})$, and **the three brackets together are the whole diagonal content of the spatial block.**

### $g_{7}$: $iS_{yz}$, the last of the octet

$$
iS_{yz}=\begin{pmatrix}0&0&0&0\\0&0&0&0\\0&0&0&i\\0&0&i&0\end{pmatrix},
\qquad
\exp\bigl(\theta\,iS_{yz}\bigr)=
\begin{pmatrix}
1&0&0&0\\
0&1&0&0\\
0&0&\cos\theta&i\sin\theta\\
0&0&i\sin\theta&\cos\theta
\end{pmatrix}.
$$

**The entries.** $+i\sin\theta$ at $(y,z)$ and $(z,y)$, $\cos\theta$ on green and blue, $1$ on the lepton and red lines. **The sixth and last off-diagonal spatial rotor.**

**The reading.** $\exp(\theta\,iS_{yz})e_{y}=\cos\theta\,e_{y}+i\sin\theta\,e_{z}$. **With it the six off-diagonal spatial rotors are complete**, three planes and two amplitudes each, and the count is the nine cells of the spatial block minus the trace.

**The role.** $g_{7}$ is a cell of the green–blue plane, and **the six off-diagonal rotors plus the two diagonals below are the eight**: eight rotors, each fixing the lepton line, each commuting with $D$, each massless at every step of the chain. **Below $M_{\mathrm{VR}}$ the eight are the connections of an unbroken $\mathrm{SU}(3)$; above it they are a set of directions and no group is local.**

## The Two Spatial Diagonals: The Rotors That Phase Two Spatial Lines

### $T_{c,3}$: $d_{2}$, red against green

$$
d_{2}=i\begin{pmatrix}0&0&0&0\\0&1&0&0\\0&0&-1&0\\0&0&0&0\end{pmatrix},
\qquad
\exp\bigl(\theta d_{2}\bigr)=
\begin{pmatrix}
1&0&0&0\\
0&e^{i\theta}&0&0\\
0&0&e^{-i\theta}&0\\
0&0&0&1
\end{pmatrix}.
$$

**The entries.** Four diagonal entries and no off-diagonal entry: **two $1$s, one $e^{i\theta}$ and one $e^{-i\theta}$.** The two phases are opposite, and their product is one, so the determinant is one.

**The reading.** Nothing moves; **two lines are multiplied by opposite phases and two are left alone.** The rotor is diagonal, so it commutes with every diagonal rotor, and **that is the whole reason the Cartan of the octet is abelian**.

**The role.** $T_{c,3}$ is one of the two Cartan directions of the strong group, massless and unbroken because $[d_{2},D]=0$. **It is one of the eight rotors that fix the lepton line**, and among the eight it is one of the two that turn nothing: it fixes blue, and multiplies red and green by opposite phases.

### $T_{c,8}$: $d_{3}$, green against blue

$$
d_{3}=i\begin{pmatrix}0&0&0&0\\0&0&0&0\\0&0&1&0\\0&0&0&-1\end{pmatrix},
\qquad
\exp\bigl(\theta d_{3}\bigr)=
\begin{pmatrix}
1&0&0&0\\
0&1&0&0\\
0&0&e^{i\theta}&0\\
0&0&0&e^{-i\theta}
\end{pmatrix}.
$$

**The entries.** One $e^{i\theta}$ on green, one $e^{-i\theta}$ on blue, and $1$ on the lepton and red lines. **The second and last strong phase.**

**The reading.** $\exp(\theta d_{3})$ fixes the lepton line and the red line, **so the two spatial diagonals fix the lepton line and one spatial line each** — $d_{2}$ fixes blue, $d_{3}$ fixes red — and between them they give the two independent strong phase directions, with the third spatial line playing the role of the trace.

**The role.** $T_{c,8}$ is the second Cartan direction, massless, and **its one exceptional property is the trace form**: $\operatorname{tr}(d_{2}d_{3})=+1$, so the two diagonals are not orthogonal. **That is a statement about the basis and not about the group** — any two independent combinations of the two phases would serve — **and it is the only pair of the $105$ whose Gram entry is nonzero.** The rotors still commute, and the two parameters compose into a two-angle torus with no correction:

$$
\exp\bigl(\beta d_{2}+\gamma d_{3}\bigr)
=\operatorname{diag}\bigl(1,\,e^{i\beta},\,e^{-i\beta+i\gamma},\,e^{-i\gamma}\bigr),
$$

**and the corner can be added to it**, because it commutes with both:

$$
\exp\bigl(\alpha iD+\beta d_{2}+\gamma d_{3}\bigr)
=\operatorname{diag}\Bigl(e^{-3i\alpha},\,e^{i(\alpha+\beta)},\,e^{i(\alpha-\beta+\gamma)},\,e^{i(\alpha-\gamma)}\Bigr),
$$

**four phases with one relation among them, which is rank three.** That is the only multi-parameter rotor of the model written in closed form, and it is closed for the reason the Cartan is abelian.

## What the Rotor Entries Say That the Array Entries Do Not

**Three statements, and each is a comparison of the two matrices in one subsection.**

**First, a vertex is not an amplitude.** The array's entry is $1$ or $i$ and says which two lines the boson can join; **the rotor's entry is $\sin\theta$ and says how much of one line has become the other after a finite parameter.** Above $M_{\mathrm{VR}}$ every direction is massless and the two agree in the only way they can: the vertex is unsuppressed and the amplitude is a circle. **Below $M_{\mathrm{VR}}$ six directions are heavy and their circle is no longer free — $\theta$ is then a field and not a symmetry parameter, the vacuum sits at one value of it, and the oscillation about that value is the $32v^{2}$.**

**Second, the rotor carries a split that the vacuum turns into a mass.** Nine rotors commute with $D$ and six do not, and the six are exactly the six mixed planes. **Above $M_{\mathrm{VR}}$ that is a statement about $D$ and nothing about mass**; below $M_{\mathrm{VR}}$ it is the mass split, $32v^{2}$ against $0$:

$$
[A,D]=0\ \text{for the nine}\ \Longleftrightarrow\ R_{A}(\theta)Ξ_{0}R_{A}(\theta)^{-1}=Ξ_{0},
$$

**so "massless" and "the rotor is a symmetry of the vacuum" are one statement and not two.** **The corner is in the nine and fixes no line; the octet is in the nine and fixes the lepton line** — which is why the ledger of the mass and the ledger of what the rotors do are two different partitions of the same fifteen.

**Third, the two amplitudes of a plane are not two bosons.** The rotor of $iS_{jk}$ is the rotor of $A_{jk}$ with one factor of $i$ on the off-diagonal pair, **so the pair is one plane, one angle, and two phases of one field.** The count that follows is the corpus's: **fifteen arrays and fifteen rotors, eight of them the spatial block and seven the corner and the six mixed planes** — and the redundancy the corpus warns about is not in this list: the six composites are products of two of these rotors and not rotors of their own.

**And the composites, said once so that they are not smuggled in.** $T_{L,a}$ and $T_{R,a}$ are halves of sums and differences of the plane arrays, so their rotors are products of the rotors printed here, at half the parameter:

$$
\exp\bigl(\theta A_{ta}\bigr)=\exp\bigl(-\theta T_{L,a}\bigr)\exp\bigl(-\theta T_{R,a}\bigr),
\qquad
\bigl[T_{L,a},T_{R,b}\bigr]=0 ,
$$

**and the half angle of a composite is the full angle of the plane it is half of.** **No rotor in this article has a half angle**, because no array in this article is half of another; the fifteen are independent, and the rank of the fifteen as $4\times4$ matrices is fifteen.

## The Checks

Sixteen recomputations, with the quartet ordered $(t,x,y,z)$ and $\theta$ one real parameter.

| check | computation | result |
| --- | --- | --- |
| the closed forms | each rotor against the eigen-decomposition at $\theta=0.37$, $0.4$, $1.1$, $2.3$ | maximum deviation $2.2\times10^{-16}$ |
| the determinant | $\exp(\theta\operatorname{tr}G)$, all fifteen traceless | $1$ on all fifteen |
| real for every $\theta$ | $\max\lvert\operatorname{Im}R\rvert$ at three parameters | $6$ arrays at $2.1\times10^{-17}$, $9$ arrays at $0.93$ |
| real at the half-turn | $R(\pi)$ for the nine complex arrays | real, a diagonal of $\pm1$, on all nine |
| the period | $\lVert R(2\pi)-\mathbb{1}\rVert$ | $\le 7.4\times10^{-16}$ on all fifteen |
| the half-turn of a plane | $R_{A_{jk}}(\pi)$, $R_{iS_{jk}}(\pi)$ | the sign flip on the plane, $+1$ elsewhere; the two agree |
| the corner at the quarter turns | $\exp(k\tfrac{\pi}{2}iD)$ | $i^{k}\mathbb{1}$, $k=0,1,2,3$ |
| centrality | the parameter at which $R$ is a multiple of $\mathbb{1}$ | $k\tfrac{\pi}{2}$ for the corner only; $2\pi$ for the fourteen |
| the fixed lines | $\dim\ker(R-\mathbb{1})$ | $2$ for fourteen rotors, $0$ for $iD$ |
| the lepton line | arrays with $G e_{t}=0$ | $8$: the six spatial planes and the two diagonals |
| the moved lepton line | arrays with $G e_{t}\ne0$ | $7$: the corner and the six leptoquarks |
| the vacuum comparison | $R_{A}Ξ_{0}R_{A}^{-1}$ against $Ξ_{0}$ | equal for the nine, displaced by $1.13$ at $\theta=0.3$ for the six |
| the masses | $\operatorname{tr}([G,Ξ_{0}]^{\dagger}[G,Ξ_{0}])$ with $v=1$ | $32$ six times, $0$ nine times |
| the plane brackets | $[A_{jk},iS_{jk}]$ | $2d_{2}$, $2(d_{2}+d_{3})$, $2d_{3}$, and one diagonal combination per leptoquark plane |
| the Gram of the diagonals | $\operatorname{tr}(d_{2}d_{3})$ | $+1$, the only nonzero off-diagonal entry of the fifteen |
| the torus | $\exp(\alpha iD+\beta d_{2}+\gamma d_{3})$ | four phases, one relation, no correction term |

## Summary

**Fifteen matrices, fifteen rotors, one per boson, and every rotor is elementary because every array squares to a diagonal.** One corner direction that is the sum of three, six leptoquarks, six spatial planes and three frame directions.

**Three kinds of nonzero entry and no more.** A cosine that stays, a sine that moves, a phase that multiplies. **The six real planes carry the first two and are real for every $\theta$; the six imaginary planes carry the same pair with an $i$ and are real only at the half-turns; the corner and the two diagonals carry phases and no motion.**

**The role of a boson is read off its rotor in two comparisons.** Eight rotors fix the lepton line and are the octet; seven do not, and they are the corner, which phases it, and the six mixed planes, which move it. **Nine rotors commute with $D$ and six do not** — a statement about the algebra above $M_{\mathrm{VR}}$, and the mass split, $0$ against $32v^{2}$, only below it.

**The corner is the only rotor that reaches the centre**, four times a turn with values $i^{k}$, and it is the only one that can be central because it is the only one with no fixed line. **That is the rotor form of "$B-L$'s eigenvalue is fixed at every scale", and it is one line: the array the vacuum is made of is the array whose rotor can be a multiple of the identity.** The charge itself is a different statement, and it goes at the restructuring ([The Quantum Numbers Below the Restructuring](the-quantum-numbers-below-the-breaking-the-strong-group-b-l-weak-isospin-and-the-electric-charge.html)).

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $R_{a}(\theta)$ | $\exp(\theta G_{a})$, the rotor of the array $G_{a}$ |
| $A_{jk}$ | the real plane $E_{jk}-E_{kj}$ |
| $iS_{jk}$ | the imaginary plane $i(E_{jk}+E_{kj})$ |
| $iD$ | the corner $i\operatorname{diag}(-3,1,1,1)$ |
| $d_{2}$, $d_{3}$ | the two spatial diagonals |
| $Ξ_{0}=vD$ | the breaking direction, with $D=\operatorname{diag}(-3,1,1,1)$ |
| fixed line | a line whose column in the rotor is that line itself, a $1$ on the diagonal |
| role | what the rotor does to the four lines: which it fixes, which it moves, and whether it leaves the vacuum alone |
| $8+7$ | rotors that fix the lepton line, and rotors that do not |
| $9+6$ | rotors that leave the vacuum alone, and rotors that move it |

## Further Reading

- [Construction of the AXF Matrices of the Rotors of the Fifteen Generators](construction-of-the-axf-matrices-of-the-rotors.html). The fifteen closed forms this article reads entry by entry.
- [The Fifteen AXF Matrices of the Bosons in Detail](the-15-axf-matrices-of-the-bosons-in-detail.html). The same fifteen as arrays: the spectrum, the mass, the Hodge star and the fate.
- [Construction of the AXF Matrices of the Fifteen Generators](construction-of-the-axf-matrices-of-the-fifteen-generators.html). Where the fifteen come from, in three steps.
- [The Rotors of the Fifteen Generators](the-rotors-of-the-fifteen-generators.html). Which space each rotor turns, and the proofs that none of them is a boost.
- [The Commutation Table of the Fifteen Generators](the-commutation-table-of-the-fifteen-generators-225-entries-105-independent-80-nonzero-and-five-rules.html). Every bracket quoted in the sections above, with its five rules.
- [Classification of the Bosons in the Primordial Model](classification-of-the-bosons-in-the-primordial-model-one-grid-fifteen-generators-nine-massless-six-heavy.html). The grid that names the cells, and the ledger the rows above are written in.
- [Charge Quantisation from the Fourth Line](charge-quantisation-from-the-fourth-line-one-trace-one-third.html). The corner's relative phase, which the first section's display reproduces.
- [The Restructuring of the Primordial Model](the-restructuring-of-the-primordial-model-and-the-mass-of-the-six-leptoquarks.html). The mass form, the nine zeros, and the vacuum that decides which rotors are symmetries.
